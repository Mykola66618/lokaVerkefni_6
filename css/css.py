import os

base_dir = os.path.dirname(__file__)

files_names = [
   "adapt",
   "body",
   "buttopandcop",
   "color",
   "foot",
   "grid",
   "hender",
   "kvikun",
   "modal",
   "Quick_Menu",
   "re",
   "Schedules",
   "vibe"
]

data = ""

for file_name in files_names:
    path = os.path.join(base_dir, file_name + ".css")
    with open(path, "r", encoding="utf-8") as file_handle:
        data += file_handle.read() + "\n"

with open(os.path.join(base_dir, "styles.min.css"), "w", encoding="utf-8") as file_handle:
    file_handle.write(data)