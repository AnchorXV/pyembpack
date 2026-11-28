import xml.etree.ElementTree as ET
from typing import List, Tuple

def write_manifest(filepath: str, version: str, debug_have_names: bool, files_data: List[Tuple[str, str]]):
    root = ET.Element("EMB")
    root.set("version", version)
    root.set("debugHaveNames", "true" if debug_have_names else "false")

    for i, (orig_name, saved_filename) in enumerate(files_data):
        root.append(ET.Comment(f"index:{i}"))
        
        file_node = ET.SubElement(root, "File")
        file_node.set("name", orig_name)
        file_node.set("filename", saved_filename)

    tree = ET.ElementTree(root)
    
    ET.indent(tree, space="  ")
    
    tree.write(filepath, encoding="utf-8", xml_declaration=True)


def read_manifest(filepath: str) -> Tuple[str, List[Tuple[str, str]]]:
    tree = ET.parse(filepath)
    root = tree.getroot()

    version = root.get("version", "0")
    files_list = []

    for file_node in root.findall("File"):
        name = file_node.get("name", "")
        filename = file_node.get("filename", name)
        
        if name:
            files_list.append((name, filename))

    return version, files_list