import os
import time
import shutil
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class InboxHandler(FileSystemEventHandler):
    def __init__(self, inbox_folder, needs_action_folder):
        self.inbox_folder = inbox_folder
        self.needs_action_folder = needs_action_folder

    def on_created(self, event):
        if event.is_directory:
            return

        # Wait a moment to ensure file is fully written
        time.sleep(0.5)

        if os.path.exists(event.src_path):
            self.process_new_file(event.src_path)

    def on_moved(self, event):
        if event.is_directory:
            return

        # Handle files that are moved into the inbox
        if os.path.dirname(event.dest_path) == self.inbox_folder:
            # Wait a moment to ensure file is fully written
            time.sleep(0.5)

            if os.path.exists(event.dest_path):
                self.process_new_file(event.dest_path)

    def process_new_file(self, file_path):
        try:
            filename = os.path.basename(file_path)
            name, ext = os.path.splitext(filename)

            # Generate timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            # Create new filename with timestamp
            new_filename = f"{timestamp}_{filename}"
            new_file_path = os.path.join(self.needs_action_folder, new_filename)

            # Move the file to Needs_Action
            shutil.move(file_path, new_file_path)

            print(f"File detected and moved: {filename} -> {new_filename}")

            # Create metadata .md file alongside the moved file
            md_filename = f"{timestamp}_{name}.md"
            md_file_path = os.path.join(self.needs_action_folder, md_filename)

            # Create frontmatter and suggested actions
            frontmatter = f"""---
type: inbox_import
priority: normal
status: pending
original_filename: "{filename}"
import_timestamp: "{datetime.now().isoformat()}"
---

## Task: Process Imported File

File: [[{new_filename}]]

## Suggested Actions
- [ ] Review content and categorize
- [ ] Assign priority level
- [ ] Determine next steps
- [ ] Update status when completed

## Notes
"""

            with open(md_file_path, 'w', encoding='utf-8') as md_file:
                md_file.write(frontmatter)

            print(f"Metadata file created: {md_filename}")

        except Exception as e:
            print(f"Error processing file {file_path}: {str(e)}")


def main():
    # Define folder paths
    base_folder = os.path.dirname(os.path.abspath(__file__))  # Root of vault
    inbox_folder = os.path.join(base_folder, "Inbox")
    needs_action_folder = os.path.join(base_folder, "Needs_Action")
    plans_folder = os.path.join(base_folder, "Plans")
    pending_approval_folder = os.path.join(base_folder, "Pending_Approval")
    done_folder = os.path.join(base_folder, "Done")
    logs_folder = os.path.join(base_folder, "Logs")

    # Create folders if they don't exist
    for folder in (inbox_folder, needs_action_folder, plans_folder,
                   pending_approval_folder, done_folder, logs_folder):
        os.makedirs(folder, exist_ok=True)

    print(f"Watching Inbox folder: {inbox_folder}")
    print(f"Moving files to: {needs_action_folder}")
    print("Press Ctrl+C to stop the watcher...")

    # Create event handler and observer
    event_handler = InboxHandler(inbox_folder, needs_action_folder)
    observer = Observer()
    observer.schedule(event_handler, inbox_folder, recursive=False)

    # Start the observer
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\\nFile watcher stopped by user.")

    observer.join()


if __name__ == "__main__":
    main()