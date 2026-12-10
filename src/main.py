
import os
import shutil
import sys
from block_markdown import markdown_to_html_node


if len(sys.argv) >= 2:
    basepath = sys.argv[1]
else:
    basepath = "/"

def copy_directory(source: str, destination: str) -> None:
        if not os.path.exists(destination):
           os.makedirs(destination)
        for item in os.listdir(source):
            s = os.path.join(source, item)
            d = os.path.join(destination, item)
            if os.path.isdir(s):
                copy_directory(s, d)
            else:
                print(f"Copying file {s} -> {d}")
                shutil.copy2(s, d)

def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
            line = line[2:]
            line = line.strip()
            return line
        
    raise Exception("No title found in markdown")

def generate_page(from_path, template_path, dest_path,basepath):
    print(f"Generating page from {from_path} to {dest_path} using  {template_path}")
    with open(from_path, "r", encoding="utf-8") as f:
        content = f.read()
    title = extract_title(content)
    html_content = markdown_to_html_node(content).to_html()
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()
    page = template.replace("{{ Title }}", title).replace("{{ Content }}", html_content)
    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')
    dest_dir = os.path.dirname(dest_path)
    if dest_dir and not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(page)
        
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for item in os.listdir(dir_path_content):
        s = os.path.join(dir_path_content, item)
        d = os.path.join(dest_dir_path, item)
        if os.path.isdir(s):
            generate_pages_recursive(s, template_path, d, basepath)
        elif os.path.splitext(s)[1] == ".md":
            generate_page(s, template_path, os.path.splitext(d)[0] + ".html", basepath)



def main():
    if os.path.exists("docs"):
        shutil.rmtree("docs")
    copy_directory("static", "docs")
    generate_pages_recursive("content", "template.html", "docs",basepath)




if __name__ == "__main__":
    main()