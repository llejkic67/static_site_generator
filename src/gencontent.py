from markdown_blocks import markdown_to_html_node
from htmlnode import HTMLNode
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

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path,basepath):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    items = os.listdir(dir_path_content)
    for item in items:
        source_path = os.path.join(dir_path_content,item)
        public_path = os.path.join(dest_dir_path,item)
        if os.path.isfile(source_path):
            if(source_path.endswith(".md")):
                print(f"Generating {source_path} to {public_path}...")
                generate_page(source_path,template_path,public_path.replace(".md", ".html"),basepath)
            else:
                print(f"Generating {source_path} to {public_path}...")
                generate_page(source_path,template_path,public_path,basepath)
        else:
            generate_pages_recursive(source_path,template_path,public_path,basepath)

def extract_title(markdown):
    lines = markdown.split("\n")
    title = ""
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip()
            return title
    
    raise Exception("No title")

def generate_page(from_path, template_path, dest_path,basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    from_content = ""
    temp_content = ""
    with open(from_path,"r") as f:
        from_content = f.read()
    with open(template_path,"r") as f:
        temp_content = f.read()

    from_html_string = markdown_to_html_node(from_content).to_html()
    title = extract_title(from_content)
    
    final_html = temp_content.replace("{{ Title }}", title).replace("{{ Content }}", from_html_string).replace("href=\"/",f"href=\"{basepath}").replace("src=\"/",f"src=\"{basepath}")

    dest_dir_path = os.path.dirname(dest_path)
    if dest_dir_path != "":
        os.makedirs(dest_dir_path, exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(final_html)
    
