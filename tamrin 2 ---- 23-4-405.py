sum = 0
print(" شروع شد (اگه میخوای برنامه تموم شه 0 رو وارد کن )")
while True:
    number = int(input("یک عدد وارد کنید "))
    if number ==0:
        print("have nice Day ! - روز خوبی داشته باشید ")
        break
    sum += number
    print("جمع اعداد برابر است با", sum)