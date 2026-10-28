"""
x = int(input("Koks x?"))
y = int(input("Koks y?"))

# if x < y:
#     print("x yra maziau uz y")
# if x > y:
#     print("y yra maziau uz x")
# if x==y:
#     print("abu skai2iai veinodi")
# elif padaro kad jeigu praeitas if grazina true programa uzbaigia
# if x<y or y>x:
if x !=y:
    print("x nelygusu y")
else:
    print("x = y")"""
'''
score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("super")
elif score >=80 and score <90:
    print("gerai")
elif score >=70 and score <80:
    print("meh ")
elif score >=60 and score <70:
    print("prastai")
else:
    print("gg")'''
def main():
    x = int(input("koks x"))
    if is_even(x):
        print("lygu")
    else:
        print("nelygu")


def is_even(n):
    if n%2 == 0:
        return True
    else:
        return False
main()
    
