import random
def play_game():
    print("بازي سنگ ءکاغذءقيچي")
    print("1.سنگ")
    print("2.کاغذ")
    print("3.قيچي")

    user_choice = input("(1ء2يا3)انتخاب شما:")
    if user_choice not in["1","2","3"]:
        print("ورودي نامعتبر.لطفا عدد 1ء2يا3را وارد کنيد.")
        return

    if user_choice == "1":
        user_choice = "سنگ"
    elif user_choice == "2":
        user_choice ="کاغذ"
    elif user_choice == "3":
        user_choice = "قيچي"

    computer_choice = random.choice(["قيچي","سنگ","کاغذ"])
    print(f"n/انتخاب شما:{user_choice}")
    print(f"انتخاب کامپيوتر:{computer_choice}")

    if user_choice == computer_choice:
        print("مساوي.هيچکدام برنده نشديد.")
    elif(user_choice == "سنگ" and computer_choice == "قيچي")or \
        (user_choice == "کاغذ" and computer_choice == "سنگ")or\
        (user_choice == "قيچي" and computer_choice == "کاغذ"):
        print("شما برنده شديد.")
    else:
        print("کامپيوتر برنده شد")
    
play_game()
