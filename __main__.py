import threading
import uvicorn
import time
from win10toast import ToastNotifier
from jarvis.web.app import monitor

def start_presence_monitor():
    monitor.run()

def show_notification():
    try:
        toaster = ToastNotifier()
        toaster.show_toast(
            "J.A.R.V.I.S.",
            "All systems online. Jarvis is now running in the background.",
            duration=5,
            threaded=True
        )
    except Exception as e:
        print(f"[Notification Error] {e}")

if __name__ == "__main__":
    print("Booting J.A.R.V.I.S. OS...")
    
    # Show the Windows notification
    show_notification()
    
    # Start the background watchdog thread
    monitor_thread = threading.Thread(target=start_presence_monitor, daemon=True)
    monitor_thread.start()

    # Start the FastAPI web server
    try:
        uvicorn.run("jarvis.web.app:app", host="127.0.0.1", port=8000, reload=False)
    except KeyboardInterrupt:
        print("Shutting down Jarvis...")