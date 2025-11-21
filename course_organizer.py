import os
import shutil
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox, ttk
import threading

# --- THE CORE LOGIC ---
def process_course_folder(user_selected_path, log_func, progress_func, status_func):
    # 1. Normalize Path for Windows
    raw_path = os.path.normpath(user_selected_path)
    long_path_prefix = "\\\\?\\"

    if os.name == 'nt' and not raw_path.startswith(long_path_prefix):
        main_folder = long_path_prefix + raw_path
    else:
        main_folder = raw_path

    delete_extensions = ['.vtt', '.srt', '.db', '.ini']
    count = 1
    
    log_func(f"--- TARGET: {raw_path} ---\n")
    status_func("Status: Scanning folders...")

    try:
        # 2. Get Subfolders
        try:
            subfolders = [f for f in os.listdir(main_folder) if os.path.isdir(os.path.join(main_folder, f))]
        except OSError as e:
            status_func("Status: Error Accessing Folder")
            messagebox.showerror("Error", f"Could not access path:\n{e}")
            return

        # Sort numerically
        def folder_sort_key(name):
            try:
                return int(name.split('.')[0])
            except ValueError:
                return float('inf')
        subfolders.sort(key=folder_sort_key)

        # 3. COUNT TOTAL FILES (For Progress Bar)
        total_files_to_process = 0
        for subfolder in subfolders:
            sub_path = os.path.join(main_folder, subfolder)
            try:
                files = [f for f in os.listdir(sub_path) if os.path.isfile(os.path.join(sub_path, f))]
                total_files_to_process += len(files)
            except OSError:
                continue

        if total_files_to_process == 0:
            progress_func(100)
            status_func("Status: Nothing to move (Folder empty?)")
            log_func("No files found in subfolders.\n")
            return

        log_func(f"Found {total_files_to_process} files to process.\n")
        status_func("Status: Organizing...")

        # 4. PROCESS FILES
        processed_count = 0
        
        for subfolder in subfolders:
            subfolder_path = os.path.join(main_folder, subfolder)
            
            try:
                files = [f for f in os.listdir(subfolder_path) if os.path.isfile(os.path.join(subfolder_path, f))]
            except OSError:
                continue
            
            # Filter files
            files_to_keep = []
            for f in files:
                # Update progress for every file looked at
                processed_count += 1
                percentage = int((processed_count / total_files_to_process) * 100)
                progress_func(percentage)

                ext = os.path.splitext(f)[1].lower()
                file_path = os.path.join(subfolder_path, f)

                # Delete Junk
                if ext in delete_extensions or f.lower() == 'thumbs.db':
                    try:
                        os.remove(file_path)
                    except OSError:
                        pass 
                else:
                    files_to_keep.append(f)
            
            files_to_keep.sort()
            
            # Move Files
            for f in files_to_keep:
                old_path = os.path.join(subfolder_path, f)
                new_name = f"{str(count).zfill(3)}_{f}"
                new_path = os.path.join(main_folder, new_name)
                
                try:
                    if not os.path.exists(new_path):
                        shutil.move(old_path, new_path)
                        log_func(f"[{percentage}%] Moved: {new_name}\n")
                    else:
                        log_func(f"[{percentage}%] Exists: {new_name}\n")
                except OSError as e:
                    log_func(f"Error moving {f}: {e}\n")
                    
                count += 1
            
            # Delete Empty Subfolder
            remaining = os.listdir(subfolder_path)
            if not remaining:
                try:
                    os.rmdir(subfolder_path)
                except OSError:
                    pass

        # 5. FINISH
        progress_func(100)
        status_func("Status: Completed")
        log_func("--- COMPLETED ---\n")
        messagebox.showinfo("Success", "Organization Completed Successfully!")

    except Exception as e:
        status_func("Status: Critical Error")
        log_func(f"CRITICAL ERROR: {e}\n")
        messagebox.showerror("Critical Error", f"An unexpected error occurred:\n{e}")

# --- GUI HELPERS ---
def select_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        # Reset GUI
        btn_select.config(state=tk.DISABLED, text="Running...")
        progress_bar['value'] = 0
        lbl_status.config(text="Status: Starting...", fg="blue")
        text_log.delete(1.0, tk.END)
        
        # Run Thread
        thread = threading.Thread(target=run_thread, args=(folder_selected,))
        thread.start()

def run_thread(folder):
    process_course_folder(folder, update_log, update_progress, update_status)
    # Re-enable button when done
    btn_select.config(state=tk.NORMAL, text="Select Course Folder")

def update_log(message):
    text_log.insert(tk.END, message)
    text_log.see(tk.END)

def update_progress(val):
    progress_bar['value'] = val
    root.update_idletasks() # Force GUI refresh

def update_status(msg):
    lbl_status.config(text=msg)
    if "Error" in msg:
        lbl_status.config(fg="red")
    elif "Completed" in msg:
        lbl_status.config(fg="green")
    else:
        lbl_status.config(fg="blue")

# --- GUI LAYOUT ---
root = tk.Tk()
root.title("File Course Organizer")
root.geometry("600x500")

# Header
tk.Label(root, text="File Course Organizer", font=("Arial", 16, "bold")).pack(pady=(15, 5))
tk.Label(root, text="Select a course folder to flatten and organize.", font=("Arial", 10)).pack(pady=5)

# Button
btn_select = tk.Button(root, text="Select Course Folder", command=select_folder, height=2, width=25, bg="#0078D7", fg="white", font=("Arial", 11, "bold"))
btn_select.pack(pady=15)

# Status Label
lbl_status = tk.Label(root, text="Status: Waiting for input...", font=("Arial", 11, "bold"), fg="gray")
lbl_status.pack(pady=5)

# Progress Bar
progress_bar = ttk.Progressbar(root, orient="horizontal", length=500, mode="determinate")
progress_bar.pack(pady=10)

# Log
text_log = scrolledtext.ScrolledText(root, height=12, width=70, font=("Consolas", 9))
text_log.pack(padx=10, pady=10)

root.mainloop()