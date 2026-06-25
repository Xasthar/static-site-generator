import os, shutil

def static_to_public():
    if os.path.exists("public"):
        shutil.rmtree("public")

    os.mkdir("public")
    
    def copy_data(path, dest_path):
        current_path = path
        current_items = os.listdir(current_path)
        for item in current_items:
            current_path = os.path.join(path, item)
            dest_path_lvl = os.path.join(dest_path, item)
            if os.path.isfile(current_path):
                shutil.copy(current_path, dest_path_lvl)
            else:
                os.mkdir(dest_path_lvl)
                copy_data(current_path, dest_path_lvl)

        return path, dest_path
    
    copy_data("static", "public")