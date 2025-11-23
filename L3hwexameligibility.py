total = int(input("total working days "))
absent =  int(input("days absent "))
attendance = total - absent
percentageattended = (attendance / total) * 100

if percentageattended > 75:
    print("your are eligible to attend the exam")
else:
    print("sorry you are not eligible to attend the exam")


































