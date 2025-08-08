Math = float(input("Enter Math Marks: "))
English =float(input("Enter English Marks: "))
Swahili =float(input("Enter Swahili Marks: "))
Biology =float(input("Enter Biology Marks: "))
Physics =float(input("Enter Physics Marks: "))

Average = (Math + English + Swahili + Biology + Physics)/5
print(Average)
if Average >=0 and Average <50:
    print("Fail")
elif Average >=50 and Average <=59:
    print("D")
elif Average >=60 and Average <=69:
    print("C")
elif Average >=70 and Average <=79:
    print("B")
elif Average >=80 and Average <=100:
    print("A")