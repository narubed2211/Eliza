import re

def eliza_response(user_input):
    rules = [
        # กฎข้อ 1: ดักจับการถามไซส์รองเท้า (รองรับตัวเลขทศนิยม เช่น 9.5)
        (
            re.compile(r".*\bsize\s+(\d+(\.\d+)?)\b.*", re.IGNORECASE),
            lambda m: f"Let me check our warehouse if we still have size {m.group(1)} US in stock."
        ),
        
        # กฎข้อ 2: ดักจับการถามราคา โดยต้องมีคีย์เวิร์ดคำว่า price คู่กับรุ่นรองเท้า
        (
            re.compile(r".*\b(price|how much)\b.*\b(travis|jordan)\b.*", re.IGNORECASE),
            lambda m: "The Travis Scott Jordans are highly exclusive and market-priced. Are you looking for the Highs or Lows?"
        ),
        
        # กฎข้อ 3: ดักจับความกังวลเรื่องของแท้/ของปลอม
        (
            re.compile(r".*\b(authentic|legit|fake)\b.*", re.IGNORECASE),
            lambda m: "Don't worry! Every pair in our store is 100% authentic and verified."
        ),
        
        # กฎข้อ 4: ดักจับคำว่ากำลังตามหารุ่นไหนอยู่ (Catch-all เฉพาะบริบทการหาของ)
        (
            re.compile(r".*\blooking for\s+(.+)", re.IGNORECASE),
            # .title() จะทำให้อักษรตัวแรกของแต่ละคำเป็นตัวพิมพ์ใหญ่ (เช่น air jordan -> Air Jordan)
            lambda m: f"Ah, {m.group(1).title()}! That's a great choice. Let me find that for you."
        )
    ]

    for pattern, response in rules:
        match = pattern.match(user_input)
        if match:
            return response(match)

    # Fallback กรณีที่ลูกค้าพิมพ์เรื่องอื่นที่ไม่เกี่ยวกับเงื่อนไขด้านบน
    return "Welcome to the store! What sneakers are you looking for today?"


def main():
    print("========================================")
    print("      Cactus Jack Sneaker Store Bot     ")
    print(" Type 'quit' to exit the program")
    print("========================================")

    while True:
        user = input("\nCustomer : ")

        if user.lower() == "quit":
            print("Bot : Thanks for visiting. See you next time!")
            break

        print("Bot :", eliza_response(user))


if __name__ == "__main__":
    main()