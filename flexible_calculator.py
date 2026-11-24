#benjamin maddux ms larose p2 comuter programing
import statistics
def calc(*args, op="sum"):
    if op == "sum":
        return sum(args)
    elif op == "average":
        return statistics.mean(args)
    elif op == "max":
        return max(args)
    elif op == "min":
        return min(args)
    elif op == "product":
        tot = 1
        for num in args:
            tot = tot * num
        return tot
    else:
        return "thats not right"
print("this is a calculator")
while True:
    print("what do you want to do: sum, average, max, min, product")
    op = input("(sum, average, max, min, product): ").lower().strip()
    while op not in ["sum", "average", "max", "min", "product"]:
        print("wrong operation")
        op = input("try again: ").lower().strip()
    num = []
    print("Enter num (type done when finished):")
    while True:
        val = input("number: ")
        if val.lower() == "done":
            break
        try:
            num.append(float(val))
        except ValueError:
            print("wrong")
    if len(num) == 0:
        print("one number")
        continue
    print(f"calc {op} of:", ", ".join(map(str, num)))
    res = calc(*num, op=op)
    print("result:", res)
    again = input("do you wanna try again (yes/no): ").lower().strip()
    if again == "yes":
        continue
    else:
        break
print("bye")