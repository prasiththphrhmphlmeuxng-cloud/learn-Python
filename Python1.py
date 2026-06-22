#ternary operator (การเขียนเงื่อนไขบรรทัดเดียว)
#number = int(input("number = ")) 
#print("your number is = ",number)
#pass คือ การข้ามบรรทัดนั้นไปเลย ใช้กับ if else 
#print("เป็นเลขคู่") if number /2 == 0  else print("เป็นเลขคี่") 


'''
ตัวดำเนินการทางคณิตศาสตร์
+ บวก 
- ลบ
* คูณ
/ หาร
% หารเอาแค่เศษ
// หารไม่เอาเศษ
** ยกกำลัง

ตัวดำเนินการทางตรรกศาสตร์
and และ (ต้องเป็นจริงทั้งหมดถึงจะเป็นจริง)
or หรือ (ต้องเป็นเท็จทั้งหมดถึงจะเป็นเท็จ)
not นิเสธ (ผลลัพธ์ตรงข้าม)

'''

#ตัวอย่างระบบ log in 
#Username = input("your name = ")
#password = input("your password ")
#print("welcome") if Username == "admin" and password == "1234" else print("not correct") 



#Nested if 
username = input("Your name : ")
password = input("your password : ")

if username == "Joke" and password == "1234" :
    print("sucsess")
    service = input("choose 1 or 2 :")
    if service == "1" :
        print("history")
    elif service == "2" :
        print("math")
    else :
        print("error")
else :
    print("not correct") 


#match statement : คล้ายๆกับ if statement แต่ระบุเงื่อนไขหรือทางเลือกได้หลากหลายโดยนำค่าในตัวแปลเป็นตัวเลือกผ่านคำสั่ง case พร้อมระบุค่าที่ต้องการตรวจสอบ
