import os, shutil
dest_dir = './test/'
os.makedirs(dest_dir, exist_ok=True)

TEXT = """\
Lorem ipsum dolor sit amet consectetur adipisicing elit.
Molestiae, sed repellat expedita cumque distinctio suscipit doloremque quo reprehenderit deserunt perferendis
dolore dicta vel nihil illo nam dolor nostrum fugiat dolorem?
Lorem ipsum dolor sit amet consectetur adipisicing elit.
Recusandae nisi cupiditate praesentium non deserunt ipsam, dicta, quisquam adipisci totam, alias vel!
Repudiandae, eaque pariatur. Voluptatibus ullam aspernatur ipsa dolorum corporis!
"""

file_names = ["file1.txt", "file2.txt"]

for file_name in file_names:
    with open(dest_dir + file_name, "w", encoding="utf-8") as f:
        f.write(TEXT)

shutil.copy("./savings/photo.jpg", dest_dir)
shutil.copy("./savings/video.mp4", dest_dir)
shutil.copy("./savings/ransom.py", dest_dir)