import string
import random

print("✨ Welcome to Ishop website! ✨")
print("🌟 Just wish and we will bring your wishes to life! 🌟")
print("🚚 Here you can choose anything you want and we will do the shopping for you and we will get your item delivered to your home safe! 🏠")

name = input("🤝 May we have the pleasure of knowing your name? ")
name = name.strip().translate(str.maketrans('', '', string.punctuation))
print(f"👋 Welcome, {name}! It's great to have you here. 😊")

while True:
    code = input("🆕 Is this is your first time here? (yes/no) ").strip().lower()
    if code == "yes":
        print("🎉 Great, it's your lucky day! Here is a discount code for you: 🎁 20% off your first order")
        discount_code = random.randint(1000, 999999)
        print(f"🎫 Your discount code is: {discount_code}")
        break
    elif code == "no":
        print("💖 Welcome back! Since we love having you, here is a discount code for you: 🎁 10% off your order")
        discount_code = random.randint(1000, 999999)
        print(f"🎫 Your discount code is: {discount_code}")
        break
    else:
        print("⚠️ Invalid input. Please answer with 'yes' or 'no'.")

while True:
    greeting = input("🛒 Would you like to make a purchase? (yes/no) ").strip().lower()
    if greeting == "yes":
        print("\n🌈 Great! What type of product are you looking for?")
        print("1️⃣ - Electronics 💻")
        print("2️⃣ - Cosmetics 💄")
        print("3️⃣ - Sports equipment ⚽")
        print("4️⃣ - Home appliances 🏠")
        
        product = input("🔢 Please enter the number corresponding to your choice (1-4): ").strip()
        if product == "1":
            print("💻 You have selected Electronics. We have a wide range of electronics available for you.")
            ask1 = input("🔍 What type of electronics are you looking for? (e.g. phones, laptops, cameras) ")
            print(f"🚀 Great! We will have {ask1} available for you as fast as possible!")
            break
        elif product == "2":
            print("💄 You have selected Cosmetics. We have a wide range of cosmetics available for you.")
            ask2 = input("🔍 What type of cosmetics are you looking for? (e.g. makeup, skincare, haircare) ")
            print(f"🚀 Great! We will have {ask2} available for you as fast as possible!")
            break
        elif product == "3":
            print("⚽ You have selected Sports equipment. We have a wide range of sports equipment available for you.")
            ask3 = input("🔍 What type of sports equipment are you looking for? (e.g. balls, rackets, fitness equipment) ")
            print(f"🚀 Great! We will have {ask3} available for you as fast as possible!")
            break
        elif product == "4":
            print("🏠 You have selected Home appliances. We have a wide range of home appliances available for you.")
            ask4 = input("🔍 What type of home appliances are you looking for? (e.g. kitchen appliances, cleaning appliances) ")
            print(f"🚀 Great! We will have {ask4} available for you as fast as possible!")
            break
        else:
            print("⚠️ Invalid input. Please enter a number between 1 and 4.")
    else:
        print("👋 Thank you for visiting our website! See you soon!")
        exit()

# تعديل بسيط هنا عشان الكود كان فيه غلطة في تعريف المتغيرات
items = input("\n📝 Please enter the items you would like to purchase (separated by commas): ").strip()
items_list = [item.strip() for item in items.split(",") if item.strip()]

print(f"🛍️ Thank you for your order, {name}! We will process: {', '.join(items_list)}.")
print("💰 We will now ask for the budget of each item.")

costs = []
for item in items_list:
    while True:
        try:
            cost = float(input(f"💵 Please enter your budget for [{item}]: ").strip())
            costs.append(cost)
            break
        except ValueError:
            print("⚠️ Invalid input. Please enter a valid number.")

total_cost = sum(costs)
input("\n⌨️ Press Enter to see the total cost of your order...")
print(f"📊 The total cost of your order is: ${total_cost:.2f}")

confirmation = input("\n➕ Do you want to add more items to your order? (yes/no) ").strip().lower()
if confirmation == "yes":
    additional_items = input("📝 Please enter the additional items: ").strip()
    additional_items_list = [item.strip() for item in additional_items.split(",") if item.strip()]
    items_list.extend(additional_items_list)
    
    print(f"✅ Items added! Total items: {', '.join(items_list)}.")
    for item in additional_items_list:
        while True:
            try:
                cost = float(input(f"💵 Budget for [{item}]: ").strip())
                costs.append(cost)
                break
            except ValueError:
                print("⚠️ Invalid input.")
    total_cost = sum(costs)
    print(f"📊 The updated total cost is: ${total_cost:.2f}")

input("\n⌨️ Please press enter to check your final order summary...")
print(f"📋 Your order: {', '.join(items_list)}")
print(f"💰 Total Budget: ${total_cost:.2f}")

while True:  # بنبدأ حلقة تكرار مش هتقف غير لما نختار صح
    payment_method = input("💳 Please choose your payment method (Credit Card, PayPal, Cash on Delivery): ").strip().lower()
    
    if payment_method == "credit card":
        card_number = input("💳 Please enter your credit card number: ").strip()
        
        # التأكد إن الرقم 16 رقم بالظبط وكلهم أرقام
        if len(card_number) != 16 or not card_number.isdigit():
            print("⚠️ Invalid credit card number. Please enter a valid 16-digit number.")
            continue
            
        print(f"✅ Payment method selected: Credit Card ending with {card_number[-4:]}")
        break  # بنخرج من اللوب لو الاختيار صح
        
    elif payment_method == "paypal":
        paypal_email = input("📧 Please enter your PayPal email: ").strip()
        if "@" not in paypal_email or "." not in paypal_email:
            print("⚠️ Invalid email address. Please enter a valid PayPal email.")
            continue
        
        print(f"✅ Payment method selected: PayPal ({paypal_email})")
        break  # بنخرج من اللوب لو الاختيار صح
    
    elif payment_method.lower() == "cash on delivery" or payment_method.lower() == "cash":
        print("❌ Sorry we don't accept cash on delivery at the moment. Please choose another payment method.")
        # هنا مش بنعمل break فبيرجع يعيد الـ input تاني
        
    else:
        print("⚠️ Invalid choice. Please choose from Credit Card, PayPal, or Cash on Delivery.")
    


print("\n📞 We need your contact information to reach you.")
contact_info = input("📝 Enter (Name, Phone, and Email): ").strip()
adress = input("🏠 Enter your delivery address: ").strip()
print(f"📬 Thank you! We will deliver your order to: {adress}")

while True:
    confirmation_info = input(f"✅ Is this correct? [{contact_info}] (yes/no): ").strip().lower()
    if confirmation_info == "yes":
        print("🙏 Thank you for confirming!")
        break
    elif confirmation_info == "no":
        contact_info = input("📝 Please re-enter your contact information: ").strip()
    else:
        print("⚠️ Please enter 'yes' or 'no'.")

comment = input("\n💬 Any special requests or comments? ").strip()
print(f"💌 Thank you! Your request: '{comment}' has been received. We'll get to work! 🚀")
print("Remember, there is a discount code and will be applied once your order price is confirmed! 🎁")
print("👋 Thank you for choosing Ishop! Have a wonderful day! ✨")