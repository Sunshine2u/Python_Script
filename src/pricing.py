def calculate_net_amount(amount: float, discount_rate: float = 0.0) -> float:
    """คำนวณยอดสุทธิหลังหักส่วนลด"""
    if amount < 0:
        raise ValueError("ยอดเงินต้องไม่ติดลบ")
    return round(amount * (1 - discount_rate), 2)