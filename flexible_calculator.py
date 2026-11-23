#benjamin maddux ms larose p2 comuter programing
while True:
    fav1=list(input("please input all the numbers you want(input done to input all the numbers): "))
    if fav1 == "done":
        break
def multi(*fav1):
    for i in range(len(fav1) - 1):
        fav1.append(fav1[i] * fav1[i + 1])
def all(*fav1):
    return sum(fav1)
print(all)
print(multi)