import json
from pathlib import Path
import xml.etree.ElementTree as ET

# กำหนด Path ของ Directory ที่เก็บไฟล์ .xtr
TARGET_DIR = Path(r"C:\+Test Environment\++XTR")


def read_xtr_content(file_path: Path) -> str:
    """อ่านไฟล์ .xtr โดยรองรับทั้ง UTF-8 และ WINDOWS-874 (cp874)"""
    raw = file_path.read_bytes()
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp874")


def extract_field_widths(skeleton_el: ET.Element | None) -> dict[str, int]:
    """ดึงข้อมูลความยาวฟิลด์ (WIDTH) จากส่วน <Skeleton>"""
    widths = {}
    if skeleton_el is None or not skeleton_el.text:
        return widths

    try:
        skel_root = ET.fromstring(skeleton_el.text.strip())
        for fld in skel_root.findall(".//FIELD"):
            name = fld.attrib.get("attrname")
            width = fld.attrib.get("WIDTH")
            if name and width and width.isdigit():
                widths[name] = int(width)
    except ET.ParseError:
        pass
    return widths


def build_field_obj(select_el: ET.Element, field_widths: dict[str, int]) -> dict:
    """สร้าง dictionary สำหรับฟิลด์เดี่ยว (<Select>)"""
    target_name = select_el.attrib.get("dest", "").lstrip("@")
    field_info = {
        "target": target_name,
        "source": select_el.attrib.get("from", ""),
        "type": "string"
    }
    if target_name in field_widths:
        field_info["maxLength"] = field_widths[target_name]
    return field_info


def parse_collection(select_each_el: ET.Element, field_widths: dict[str, int]) -> dict:
    """แปลง <SelectEach> เป็นโครงสร้าง collection พร้อมรองรับ nestedCollections"""
    dest = select_each_el.attrib.get("dest", "")
    # ดึงชื่อหลักของ collection จาก dest เช่น "PRPMT\ROWPRPMT" -> "PRPMT"
    collection_name = dest.split("\\")[0] if dest else ""

    fields = []
    nested_collections = []

    for child in select_each_el:
        if child.tag == "Select":
            fields.append(build_field_obj(child, field_widths))
        elif child.tag == "SelectEach":
            nested_collections.append(parse_collection(child, field_widths))

    collection_obj = {
        "name": collection_name,
        "source": select_each_el.attrib.get("from", ""),
        "target": dest,
        "fields": fields
    }
    if nested_collections:
        collection_obj["nestedCollections"] = nested_collections

    return collection_obj


def convert_xtr_to_json(xtr_path: Path) -> Path:
    """แปลงไฟล์ .xtr 1 ไฟล์ เป็น .json โดยแยก header fields และ collections"""
    xml_text = read_xtr_content(xtr_path)
    root = ET.fromstring(xml_text)

    transform_el = root.find("Transform")
    if transform_el is None:
        raise ValueError("ไม่พบแท็ก <Transform> ในไฟล์")

    skeleton_el = root.find("Skeleton")
    field_widths = extract_field_widths(skeleton_el)

    root_select_each = transform_el.find("SelectEach")
    if root_select_each is None:
        raise ValueError("ไม่พบแท็ก <SelectEach> ระดับ Root")

    header_fields = []
    collections = []

    for child in root_select_each:
        if child.tag == "Select":
            header_fields.append(build_field_obj(child, field_widths))
        elif child.tag == "SelectEach":
            collections.append(parse_collection(child, field_widths))

    result = {
        "templateName": xtr_path.stem,
        "version": root.attrib.get("Version", "1.0"),
        "direction": transform_el.attrib.get("Direction", ""),
        "sourceEncoding": transform_el.attrib.get("DataEncoding", ""),
        "root": {
            "sourcePath": root_select_each.attrib.get("from", ""),
            "targetPath": root_select_each.attrib.get("dest", "")
        },
        "fields": header_fields,
        "collections": collections
    }

    output_path = xtr_path.with_suffix(".json")
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    return output_path


def batch_convert_directory(directory: Path):
    if not directory.exists() or not directory.is_dir():
        print(f"ไม่พบ Directory: {directory}")
        return

    xtr_files = [
        p for p in directory.iterdir()
        if p.is_file() and p.suffix.lower() == ".xtr"
    ]

    if not xtr_files:
        print(f"ไม่พบไฟล์ .xtr ใน {directory}")
        return

    print(f"พบไฟล์ .xtr จำนวน {len(xtr_files)} ไฟล์ กำลังเริ่มแปลง...\n")
    success_count = 0

    for xtr_file in xtr_files:
        try:
            json_file = convert_xtr_to_json(xtr_file)
            print(f"[สำเร็จ] {xtr_file.name} -> {json_file.name}")
            success_count += 1
        except Exception as e:
            print(f"[ผิดพลาด] {xtr_file.name}: {e}")

    print(f"\nเสร็จสิ้น: แปลงสำเร็จ {success_count}/{len(xtr_files)} ไฟล์")


if __name__ == "__main__":
    batch_convert_directory(TARGET_DIR)