project_name = "Python Learning"
version = 1
price_per_item = 125.50
is_ready = True

print (project_name,type(project_name))
print (version,type(version))
print (price_per_item,type(price_per_item))
print (is_ready,type(is_ready))

qty_text = "3"
total = int(qty_text) * price_per_item
print (f"{qty_text} ชิ้น | ยอดรวม {total:.2f} บาท")

score = 82

if score >= 80:
    grade = "A"
elif score >= 70:
    grade = "B"
elif score >= 60:
    grade = "C"

else:
    grade = "D"

print(f"คะแนน {score} ได้เกรด {grade}")

amount = 1500
is_member = True

if is_member and amount >= 1000:
    discount_rate = 0.10
elif amount >= 2000:
    discount_rate = 0.05
else:
    discount_rate = 0.0

net_amount = amount * (1 - discount_rate)
print(f"ยอดตั้งต้น: {amount:.2f} | ส่วนลด: {discount_rate*100:.0f}% | สุทธิ: {net_amount:.2f}")

print(f"คะแนน {score} ได้เกรด {grade}")

shipping_fee = 0 if total >= 1000 else 50
grand_total = total + shipping_fee
print(f"ค่าส่ง: {shipping_fee} บาท | รวมจ่ายจริง: {grand_total:.2f} บาท")