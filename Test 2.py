# Q.1

year = int(input("Enter a year: "))
if (year % 4 == 0):
    if (year % 100 == 0):
        if (year % 400 == 0):
            print("Leap Year")
        else:
            print("NOT a Leap year")
    else:
        print("Leap Year")
else:
    print("NOT a Leap year")

# Q.2

num = int(input("Enter a 3-digit number: "))

d1 = num % 10
num = num // 10
d2 = num // 10
num = num // 10
d3 = num % 10
num = num // 10

if (d1 == 2 * d2 and d1 == d3 / 2):
    print("Yes, you have done it")
else:
    print("Please try next time")

# Q.3

radius = 20
length = 50
breadth = 40
rounds = 5
cost_per_meter = 35

perimeter = (3.14 * radius) + (2 * length) + breadth

total_wire = perimeter * 5
total_cost = total_wire * 35

print("Total perimeter:", perimeter)
print("Total cost of fencing:", total_cost)

#Q.4

length = int(input("Enter length of one wall: "))
height = int(input("Enter height of one wall: "))
rate = int(input("Enter painting cost per sq. m: "))

area_of_one_wall = length * height
total_area = 4 * length * height
total_cost = total_area * rate

print("Total painting area:", total_area)
print("Total cost of painting:", total_cost)

# Q.5

p1 = int(input("Enter price of product 1: "))
p2 = int(input("Enter price of product 2: "))
p3 = int(input("Enter price of product 3: "))
p4 = int(input("Enter price of product 4: "))
p5 = int(input("Enter price of product 5: "))

total = p1 + p2 + p3 + p4 + p5
gst = total * 0.18
total_bill = total + gst

print("total:", total)
print("GST (18%): ", gst)
print("Total Bill: ", total_bill)