# if - else
a = int(input("กรุณากรอกตัวเลข : "))

try:
    if a > 10 :
        print ("มากกว่า 10")
    else :
        print ("น้อยกว่า 10")
except ValueError:
    print ("มี Error นะ")