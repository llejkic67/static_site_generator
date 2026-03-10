import os
import shutil


def copy_function(source,public):
    if not os.path.exists(public):
        os.mkdir(public)
    items = os.listdir(source)
    for item in items:
        source_path = os.path.join(source,item)
        public_path = os.path.join(public,item)
        if os.path.isfile(source_path):
            print(source_path)
            shutil.copy(source_path,public_path)
        else:
            copy_function(source_path,public_path)
