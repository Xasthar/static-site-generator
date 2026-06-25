from copystatic import static_to_public
from gencontent import generate_page, generate_pages_recursive
import sys

def main():

    if len(sys.argv) == 1:
        basepath = "/"
    else:
        basepath = sys.argv[1]

    static_to_public()
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()