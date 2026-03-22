import threading
import time
from queue import Queue

spooler = Queue()

def user(id):
    print(f"[USER {id}] ➜ Job submitted 📄")
    spooler.put(id)
    time.sleep(1)

def printer():
    while True:
        job = spooler.get()
        print(f"\n[PRINTER] 🖨️ Starting Job {job}...")
        for i in range(1, 4):
            print(f"   Printing page {i}...")
            time.sleep(1)
        print(f"[PRINTER] ✅ Job {job} Completed!\n")
        spooler.task_done()

# Start printer thread
printer_thread = threading.Thread(target=printer, daemon=True)
printer_thread.start()

# Create user threads
threads = []
for i in range(1, 4):
    t = threading.Thread(target=user, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

spooler.join()

print("🎉 All print jobs completed successfully!")