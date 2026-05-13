import requests
URL="https://www.google.com/recaptcha/api.js"
res= requests.get(URL)
datos=res.json
print(datos)