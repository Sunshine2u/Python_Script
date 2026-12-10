from rapidfuzz import fuzz
from pricing import calculate_net_amount

customer_name = "Somchai"
target_name = "Somchai S."
score = fuzz.ratio(customer_name, target_name)

net = calculate_net_amount(1500, 0.10)
print(f"ยอดสุทธิ: {net:,.2f} บาท | ความคล้ายชื่อลูกค้า: {score:.1f}%")