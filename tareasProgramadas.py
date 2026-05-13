import schedule
import time
import threading
from datetime import datetime

def tarea():
    print(f"{datetime.now()}: Tu tarea")

def tarea_threaded():
    task_thread = threading.Thread(target=tarea)
    task_thread.start()

schedule.every(10).minutes.do(tarea_threaded)

while True:
    schedule.run_pending()
    time.sleep(1)