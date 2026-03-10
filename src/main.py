import os
import shutil
from copystatic import copy_function
from gencontent import generate_pages_recursive


dir_path_static = "./static"
dir_path_public = "./public"

def main():
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)
    copy_function(dir_path_static,dir_path_public)

    from_path = "content"
    template_path = "template.html"
    dest_path = "public"

    generate_pages_recursive(from_path, template_path, dest_path)

main()