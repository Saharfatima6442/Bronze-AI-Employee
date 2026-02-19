import time
import subprocess
from watchdog.observers.polling import PollingObserver as Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path

VAULT_INBOX = Path(__file__).parent / "AI_Employee_Vault" / "Inbox"

class InboxHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith(".md"):
            print(f"New file: {event.src_path}")
            subprocess.run([
                "claude", "-p",
                f"Read Skills/inbox_processor_SKILL.md then process this file: {event.src_path}. Update Dashboard.md with action taken.",
                "--allowedTools", "Read,Write,Edit,Bash"
            ])

if __name__ == "__main__":
    VAULT_INBOX.mkdir(parents=True, exist_ok=True)

    print(f"Watching: {VAULT_INBOX}")
    observer = Observer()
    observer.schedule(InboxHandler(), str(VAULT_INBOX), recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
