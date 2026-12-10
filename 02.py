# 1. List: รายการที่เรียงลำดับและแก้ไขได้
tasks = ["ตรวจไฟล์ PDF", "แปลงไฟล์ XTR", "อัปโหลดขึ้น GitHub"]
print("รายการทั้งหมด:", tasks)
print("รายการแรก (index 0):", tasks[0])

tasks.append("เขียนคู่มือใช้งาน")  # เพิ่มข้อมูลต่อท้าย List
print("หลังเพิ่มรายการ:", tasks)
print("จำนวนรายการทั้งหมด:", len(tasks))

# 2. Dictionary: เก็บข้อมูลเป็นคู่ key: value
order = {
    "order_id": "ORD-001",
    "customer": "Somchai",
    "amount": 1500,
    "paid": True,
}
print("ชื่อลูกค้า:", order["customer"])
print("ยอดเงิน:", order.get("amount", 0))

# 3. For loop: วนอ่านข้อมูลทีละตัวใน List
print("\n\n--- รายการงานที่ต้องทำ ---")
for index, item in enumerate(tasks, start=1):
    print(f"{index}. {item}")

order = {
    "order_id": "ORD-001",
    "customer": "Somchai",
    "amount": 1500,
}

for key, value in order.items():
    print(f"{key} -> {value}")



# 4. List of Dictionaries: รูปแบบข้อมูลยอดนิยม (คล้ายตาราง/JSON)
orders = [
    {"id": "ORD-001", "amount": 1500},
    {"id": "ORD-002", "amount": 800},
    {"id": "ORD-003", "amount": 2200},
]

total_sales = 0
for row in orders:
    total_sales += row["amount"]

print(f"\nยอดขายรวมทั้งหมด: {total_sales:,.2f} บาท")