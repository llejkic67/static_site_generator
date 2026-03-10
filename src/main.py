import os
import shutil
import sys
from copystatic import copy_function
from gencontent import generate_pages_recursive


dir_path_static = "./static"
dir_path_docs = "./docs"
dir_path_content = "./content"
template_path = "./template.html"

def main():
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)
    copy_function(dir_path_static,dir_path_docs)

    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]


    generate_pages_recursive(dir_path_content, template_path, dir_path_docs, basepath)

main()