import csv
import json
from pathlib import Path

# 1. Function: แพ็กตรรกะที่ต้องใช้ซ้ำให้เป็นสัดส่วน
def calculate_net_amount(amount: float, discount_rate: float = 0.0) -> float:
    """คำนวณยอดสุทธิหลังหักส่วนลด (discount_rate เช่น 0.1 = ลด 10%)"""
    if amount < 0:
        raise ValueError("ยอดเงินต้องไม่ติดลบ")
    return amount * (1 - discount_rate)


orders = [
    {"id": "ORD-001", "customer": "Somchai", "amount": 1500, "discount": 0.10},
    {"id": "ORD-002", "customer": "Suda", "amount": 800, "discount": 0.0},
    {"id": "ORD-003", "customer": "Anan", "amount": 2200, "discount": 0.05},
]

# คำนวณยอดสุทธิของแต่ละรายการผ่าน Function
processed_orders = []
for row in orders:
    net = calculate_net_amount(row["amount"], row["discount"])
    processed_orders.append({
        "id": row["id"],
        "customer": row["customer"],
        "net_amount": round(net, 2),
    })

# 2. เขียนไฟล์ JSON (เหมาะกับข้อมูลโครงสร้างซ้อน / API)
json_path = Path("orders_summary.json")
with json_path.open("w", encoding="utf-8") as f:
    json.dump(processed_orders, f, ensure_ascii=False, indent=2)

# เขียนไฟล์ CSV (เหมาะกับเปิดต่อใน Excel / Power Query)
csv_path = Path("orders_summary.csv")
with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "customer", "net_amount"])
    writer.writeheader()
    writer.writerows(processed_orders)

print(f"บันทึกไฟล์ {json_path} และ {csv_path} เรียบร้อยแล้ว")

# 3. อ่านไฟล์กลับ + ดัก Error ด้วย try / except
try:
    with json_path.open("r", encoding="utf-8") as f:
        loaded_data = json.load(f)
    print(f"อ่านข้อมูลจาก JSON ได้ {len(loaded_data)} รายการ:")
    for item in loaded_data:
        print(f"  - {item['id']} ({item['customer']}): {item['net_amount']:,.2f} บาท")
except FileNotFoundError:
    print("ไม่พบไฟล์ JSON ที่ต้องการอ่าน")
except json.JSONDecodeError:
    print("รูปแบบข้อมูลในไฟล์ JSON ไม่ถูกต้อง")