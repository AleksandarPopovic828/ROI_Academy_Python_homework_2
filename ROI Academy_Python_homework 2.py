#Задача 1:Со помош на for циклус испечати ја табелицата за множење на бројот 7
for i in range(1,11):
    print(f"7 x {i} = {7*i}")

#Задача 2:Со for циклус итерирај во броевите од 1 до 50 и испечати ги само броевите кои се деливи 
# со 3 и 5.
for i in range(1,51):
    if i%3==0 and i%5==0:
        print(i)
# Задача 3:Побарај од корисникот да внесе неколку броеви (внесот завршува кога ќе внесе -1) 
# и пресметај го нивниот просек.(Користи while loop)
suma=0
y=0
prosek=1
while True:
    x=int(input("Vnesete broj "))
    suma=suma+x
    y=y+1
    prosek=suma/y
    if x==-1:
        break
suma=suma+1
y=y-1
print(f"Prosekot na vnesenite broevi e {round(suma/y,2)}")

#Задача 4: Напиши функција multiplication_table(n) која печати табела за множење од 1 до n.
n=int(input("Vnesete broj za koj treba tablica mnozenje "))
for i in range(1,n+1):
    print(f"{n} x {i} = {n*i}")

# Задача 5:Напиши функција sum_odd(n) која ќе го врати збирот на сите непарни броеви од 1 до n.
sumn=0
np=int(input("Vnesi broj za koj ke se soberat site neparni broevi pomali od nego "))
for i in range (0,np):
    if i%2!=0:
        sumn=sumn+i
    i+=1
print(sumn)

# Задача 6:Напиши функција која ќе генерира и испечати n први броеви од Фибоначи низата.
# Првите елементи на Фибоначи се 0, 1, 1, 2, 3, 5, 8, ..., секој нареден се добива 
# како сума од претходните две броеви).
sumf=0
list=[0,1]
nf=int(input("Vnesete broj za koj sakate da se isprinta Fibonaci nizata   "))
for i in range (0,nf+1):
    sumf=list[i] + list[i+1]
    list.append(sumf)
print(list)