from copystatic import static_to_public
from gencontent import generate_page, generate_pages_recursive

def main():
    static_to_public()
    generate_pages_recursive("content", "template.html", "public")

main()