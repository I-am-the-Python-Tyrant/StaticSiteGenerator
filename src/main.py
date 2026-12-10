#./main.sh
# hello world

from textnode import TextType, TextNode
from htmlnode import *
from markdown import *
import os
import shutil
from pathlib import Path
import sys




def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    dummy = TextNode("Pootis McFlootis", TextType.ITALIC, "https://www.boot.dev")
    print(repr(dummy))
    copy_directory("static", "docs")
    #generate_page("content/index.md", "template.html", "public/index.html")
    generate_pages_recursive("./content", "template.html", "./docs", basepath)
    #for path in ["static/images/tolkien.png", "public/images/tolkien.png"]:
    #    if os.path.isdir(path):
    #        print(f"{path}: DIRECTORY (should be a file)")
    #    elif os.path.isfile(path):
    #        with open(path, "rb") as f:
    #            header = f.read(8)
    #        print(f"{path}: {os.path.getsize(path)} bytes, header={header!r}")
    #    else:
    #        print(f"{path}: MISSING")
    
def copy_directory(source: str, destination: str):
    if os.path.exists(destination):
        shutil.rmtree(destination)
        os.mkdir(destination)
    else:
        os.mkdir(destination)
        
    for item in os.listdir(source):
        sourcepath = os.path.join(source, item)
        destpath = os.path.join(destination, item)
        if os.path.isfile(sourcepath):
            print(f"Copying file: {sourcepath} -> {destpath}")
            #os.mkdir(destpath)
            shutil.copy(sourcepath, destpath)
        else:
            #os.mkdir(destpath)
            copy_directory(sourcepath, destpath)
            

def extract_title(markdown):
    lines = markdown.split("\n")
    h1 = ""
    for line in lines:
        if line.startswith("# "):
            h1 = line
            break
            
    if h1 == "":
        raise Exception("No h1 header found")
    else:
        h1 = h1.strip("#")
        h1 = h1.strip()
        return h1
        
def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    from_content = Path(from_path).read_text(encoding="utf-8")
    temp_content = Path(template_path).read_text(encoding="utf-8")
    markdown_node = markdown_to_html_node(from_content)
    markdown_html = markdown_node.to_html()
    
    title = extract_title(from_content)
    temp_content = temp_content.replace("{{ Title }}", title)
    temp_content = temp_content.replace("{{ Content }}", markdown_html)
    temp_content = temp_content.replace('href="/', f'href="{basepath}')
    final_content = temp_content.replace('src="/', f'src="{basepath}')
    if os.path.exists(dest_path):
        #shutil.rmtree(dest_path)
        os.mkdir(dest_path)
    else:
        Path(dest_path).parent.mkdir(parents = True, exist_ok = True)
        #os.mkdir(dest_path)
        Path(dest_path).write_text(final_content, encoding = "utf-8")
    
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    #content = Path(dir_path_content)
    #for entry in content.rglob("*.md"):
    for entry in os.listdir(dir_path_content):
        source_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)
        if os.path.isfile(source_path):
            #print("POOTIS", entry)
            dest_html = Path(dest_path).with_suffix(".html")
            generate_page(source_path, template_path, dest_html, basepath)
        else:
            generate_pages_recursive(source_path, template_path, dest_path, basepath)
    

    
if __name__ == "__main__":
    main()