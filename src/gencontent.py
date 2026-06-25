import os
from markdown_blocks import markdown_to_html_node

def extract_title(markdown):
    lines_list = markdown.split("\n")
    for line in lines_list:
        if line.startswith("# "):
            return line[2:].strip()
    raise Exception("No Header!")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    markdown = open(from_path).read()
    template = open(template_path).read()
    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    open(dest_path, "w").write(template.replace("{{ Title }}", title).replace("{{ Content }}", html).replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}'))

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    entries_list = os.listdir(dir_path_content)
    for entry in entries_list:
        current_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)
        if os.path.isfile(current_path) and current_path.endswith(".md"):
            root, _ = os.path.splitext(dest_path)
            html_path = root + ".html"
            generate_page(current_path, template_path, html_path, basepath)
        elif os.path.isdir(current_path):
            os.makedirs(dest_path, exist_ok=True)
            generate_pages_recursive(current_path, template_path, dest_path, basepath)