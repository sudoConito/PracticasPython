#!/usr/bin/env python3
import subprocess
import shutil
import socket
import ipaddress
import xml.etree.ElementTree as ET
import json
from datetime import datetime

# Comprueba que nmap esté instalado
def ensure_nmap_installed():
    return shutil.which("nmap") is not None

# Obtiene IP local (para sugerir rango)
def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

# Ejecuta un comando y devuelve stdout y returncode
def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.stdout, proc.returncode

# Escaneo rápido para descubrir hosts vivos y obtener MAC/vendor si está disponible
def discover_hosts(network_cidr):
    cmd = ["nmap", "-sn", network_cidr]
    out, code = run(cmd)
    if code != 0:
        raise RuntimeError("nmap returned non-zero: " + out)
    hosts = []
    lines = out.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("Nmap scan report for"):
            part = line[len("Nmap scan report for "):].strip()
            if "(" in part and part.endswith(")"):
                name, ip = part.rsplit("(", 1)
                ip = ip[:-1]
                name = name.strip()
            else:
                name = None
                ip = part
            mac = None
            vendor = None
            for j in range(i+1, min(i+6, len(lines))):
                l2 = lines[j].strip()
                if l2.startswith("MAC Address:"):
                    rest = l2[len("MAC Address:"):].strip()
                    if "(" in rest and rest.endswith(")"):
                        mac, vend = rest.split("(", 1)
                        mac = mac.strip()
                        vendor = vend[:-1].strip()
                    else:
                        mac = rest
                    break
            hosts.append({"ip": ip, "hostname": name, "mac": mac, "vendor": vendor})
        i += 1
    return hosts

# Escanea un host individualmente con más detalle (incluye puertos)
def detailed_scan_host(ip, ports="1-1024", use_os_detection=True):
    # argumentos: -sV detecta servicios, -O detecta SO (opcional), -p para rango de puertos
    scripts = "upnp-info,ssdp-info,http-headers"
    args = ["nmap", "-sV", "-p", ports, "--script", scripts, "-oX", "-", ip]
    if use_os_detection:
        args.insert(1, "-O")  # añade -O después del comando nmap
    out, code = run(args)
    # En ocasiones nmap devuelve salida aun con código != 0; intentamos parsear el XML si existe
    if not out.strip():
        raise RuntimeError(f"nmap no devolvió salida para {ip} (exit {code}).")
    try:
        root = ET.fromstring(out)
    except ET.ParseError:
        return {"ip": ip, "error": "No se pudo parsear XML de nmap", "raw": out}

    host_info = {"ip": ip, "hostnames": [], "mac": None, "vendor": None, "os": [], "ports": [], "scripts": {}}

    host_elem = root.find("host")
    if host_elem is None:
        return host_info

    # Direcciones
    for addr in host_elem.findall("address"):
        addrtype = addr.get("addrtype")
        addrval = addr.get("addr")
        if addrtype == "mac":
            host_info["mac"] = addrval
            host_info["vendor"] = addr.get("vendor")
        elif addrtype == "ipv4":
            host_info["ip"] = addrval

    # Hostnames
    hn = host_elem.find("hostnames")
    if hn is not None:
        for h in hn.findall("hostname"):
            host_info["hostnames"].append(h.get("name"))

    # OS matches
    os_elem = host_elem.find("os")
    if os_elem is not None:
        for m in os_elem.findall("osmatch"):
            host_info["os"].append({"name": m.get("name"), "accuracy": m.get("accuracy")})

    # Ports and services
    ports_elem = host_elem.find("ports")
    if ports_elem is not None:
        for p in ports_elem.findall("port"):
            portid = p.get("portid")
            protocol = p.get("protocol")
            state_elem = p.find("state")
            state = state_elem.get("state") if state_elem is not None else None
            service_elem = p.find("service")
            service = {}
            if service_elem is not None:
                service = {
                    "name": service_elem.get("name"),
                    "product": service_elem.get("product"),
                    "version": service_elem.get("version"),
                    "extrainfo": service_elem.get("extrainfo"),
                    "servicefp": service_elem.get("servicefp"),
                }
            port_info = {
                "port": int(portid),
                "protocol": protocol,
                "state": state,
                "service": service
            }
            # scripts atados al puerto
            for script in p.findall("script"):
                sname = script.get("id")
                port_info.setdefault("scripts", {}).setdefault(sname, []).append(script.get("output"))

            host_info["ports"].append(port_info)

    # host level scripts
    for script in host_elem.findall("script"):
        sname = script.get("id")
        host_info["scripts"].setdefault(sname, []).append(script.get("output"))

    return host_info

# Guardar resultados en JSON
def save_results(results):
    fname = f"scan_detailed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    return fname

def main():
    if not ensure_nmap_installed():
        print("ERROR: nmap no está instalado o no está en el PATH.")
        return

    local_ip = get_local_ip()
    default_range = str(ipaddress.ip_network(local_ip + "/24", strict=False))
    print("IP local detectada:", local_ip)
    print("Rango sugerido:", default_range)
    chosen = input(f"Usar este rango? (ENTER para sí / escribe otro CIDR, e.g. 192.168.0.0/24): ").strip()
    if chosen:
        network = chosen
    else:
        network = default_range

    # Pregunta por rango de puertos
    print("\nRango de puertos a escanear (recomendado '1-1024').")
    print("Si quieres TODOS los puertos usa '-p-' (tarda mucho).")
    ports = input("Ingresa rango de puertos (ENTER para '1-1024'): ").strip() or "1-1024"

    # ¿Usar detección de SO?
    use_os = input("Usar detección de SO con -O? (ENTER para sí / 'n' para no): ").strip().lower() != "n"

    print("\nDescubriendo hosts en", network, "...")
    hosts = discover_hosts(network)
    if not hosts:
        print("No se encontraron hosts.")
        return

    print(f"Se encontraron {len(hosts)} hosts. Escaneando información detallada (esto puede tardar)...")
    detailed = []
    for i, h in enumerate(hosts, start=1):
        ip = h["ip"]
        print(f"[{i}/{len(hosts)}] Escaneando {ip} ...")
        try:
            info = detailed_scan_host(ip, ports=ports, use_os_detection=use_os)
            # combina lo descubierto por discover_hosts (MAC/vendor) con el detalle
            if h.get("mac") and not info.get("mac"):
                info["mac"] = h.get("mac")
                info["vendor"] = h.get("vendor")
            detailed.append(info)
        except Exception as e:
            print("  Error escaneando", ip, ":", e)
            detailed.append({"ip": ip, "error": str(e)})

    # Mostrar resultados resumidos enumerados (con puertos abiertos y servicios)
    print("\n=== RESULTADOS RESUMIDOS ===")
    for idx, d in enumerate(detailed, start=1):
        ip = d.get("ip")
        hostn = ", ".join(d.get("hostnames") or []) or "-"
        mac = d.get("mac") or "-"
        vendor = d.get("vendor") or "-"
        os_guess = d.get("os") or []
        os_txt = os_guess[0]["name"] + f" ({os_guess[0]['accuracy']}%)" if os_guess else "-"
        open_ports_info = []
        for p in d.get("ports", []):
            if p.get("state") == "open":
                svc = p.get("service") or {}
                svc_name = svc.get("name") or "-"
                svc_prod = svc.get("product") or ""
                svc_ver = svc.get("version") or ""
                svc_extra = svc.get("extrainfo") or ""
                details = " ".join(part for part in [svc_prod, svc_ver, svc_extra] if part)
                if details:
                    open_ports_info.append(f"{p['port']}/{p['protocol']} -> {svc_name} ({details})")
                else:
                    open_ports_info.append(f"{p['port']}/{p['protocol']} -> {svc_name}")
        open_ports_txt = "\n      ".join(open_ports_info) if open_ports_info else "-"

        scripts_found = ", ".join(d.get("scripts", {}).keys()) or "-"

        print(f"{idx}. IP: {ip}  Hostname: {hostn}\n   MAC: {mac}  Vendor: {vendor}\n   OS guess: {os_txt}\n   Puertos abiertos:\n      {open_ports_txt}\n   Scripts encontrados: {scripts_found}\n")

    fname = save_results(detailed)
    print("Resultados detallados guardados en:", fname)
    print("Fin.")

if __name__ == "__main__":
    main()
