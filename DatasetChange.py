import os, shutil, glob

root = r"C:\Users\Vova\Downloads\archive\dataset"

images_root = os.path.join(root, "images")
labels_root = os.path.join(root, "labels")
os.makedirs(labels_root, exist_ok=True)

for split in ["train", "valid", "test"]:
    img_dir = os.path.join(images_root, split)
    lab_dir = os.path.join(labels_root, split)
    os.makedirs(lab_dir, exist_ok=True)
    for txt_path in glob.glob(os.path.join(img_dir, "*.txt")):
        base = os.path.basename(txt_path)
        dst = os.path.join(lab_dir, base)
        shutil.move(txt_path, dst)