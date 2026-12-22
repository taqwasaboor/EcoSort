import os  # lets Python work with folders and files

root = os.path.join("..", "datasets", "raw")  # path to datasets\raw (one level up from the python folder)
exts = (".jpg", ".jpeg", ".png")  # file endings that count as images

if not os.path.isdir(root):  # check that the datasets\raw folder exists
    raise SystemExit(f"Folder not found: {os.path.abspath(root)}")  # stop and show where Python looked

for dataset in sorted(os.listdir(root)):  # go through each dataset folder (trashnet, realwaste, ...) in A-Z order
    print(f"\n{dataset}")  # print the dataset name (with an empty line before it)
    for dirpath, dirs, files in os.walk(os.path.join(root, dataset)):  # visit this folder and every sub-folder inside it
        n = sum(f.lower().endswith(exts) for f in files)  # count the files here that end with .jpg/.jpeg/.png
        if n:  # only print folders that contain at least one image
            print(f"  {os.path.basename(dirpath):25s} {n}")  # print the folder name, then the image count