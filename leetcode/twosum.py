import random

def oyin():
    variantlar = ["tosh", "qaychi", "qog'oz"]
    
    print("=== Tosh, Qaychi, Qog'oz o'yiniga xush kelibsiz! ===")
    print("O'yinni tugatish uchun 'chiqish' deb yozing.\n")

    while True:
       
        foydalanuvchi = input("Tanlang (tosh, qaychi, qog'oz): ").lower().strip()
        
        if foydalanuvchi == "chiqish":
            print("O'yin tugadi. Xayr!")
            break
            
        if foydalanuvchi not in variantlar:
            print("Xato kiritdingiz! Iltimos, faqat 'tosh', 'qaychi' yoki 'qog'oz' deb yozing.\n")
            continue
           
        kompyuter = random.choice(variantlar)
        print("Kompyuter tanlovi:", kompyuter)
        
        if foydalanuvchi == kompyuter:
            print("Durang! Ikkalangiz ham bir xil tanladingiz.\n")
        elif (foydalanuvchi == "tosh" and kompyuter == "qaychi") or \
             (foydalanuvchi == "qaychi" and kompyuter == "qog'oz") or \
             (foydalanuvchi == "qog'oz" and kompyuter == "tosh"):
            print("Siz yutdingiz! 🎉\n")
        else:
            print("Kompyuter yutdi! 🤖\n")

oyin()

 