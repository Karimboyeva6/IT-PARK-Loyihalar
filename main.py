import datetime
from colorama import Fore,init
init(autoreset=True)
vazifalar =[]
while True:
    sana = input("bugungi sanani kiriting")
    print(sana)
    print("=" * 35)
    print(Fore.GREEN + "Kun Tartibim:".center(35))
    print("Jami vazifalar:",len(vazifalar))

    print("=" * 35)
    print("1. Vazifa qo'shish")
    print("2. Vazifalarni ko'rish")
    print("3. Dasturni tugatish")
    tanlov = input("Tanlang:")
    if tanlov =="1":
        nomi = input("Vazifani kiriting:")
        vazifa = {"nomi":nomi,"holati": "Bajarilmagan"}

        vazifalar.append(vazifa)
        print(vazifa)
        print("Vazifalar qo'shildi")
    elif tanlov == "2":
        print("Vazifalar ro'yxati")
        for vazifa in vazifalar:
                print(vazifa["nomi"],"-",vazifa["holati"])
    elif tanlov == "3":
        print("dastur ochirildi")
        ochirish = input("vazifani o'chiring")
        vazifalar.remove(ochirish)
    elif tanlov == "4":
         nom = input("qaysi vazifani bajardingiz:")
         topildi = False
         for vazifa in vazifalar:
              if vazifa["nomi"]==nom:
                   vazifa["holati"]="Bajarildi"
                   topildi =True
                   print("Vazifa bajarildi")
         if not topildi:
              print("bunday vazifa topilmadi")




