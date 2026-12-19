# Q.1 Write a program to accept year from user and check if it is a leap year or not.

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

# Q.2 Write a program to accept 3 digit number. If first digit is double of second digit and half of third digit then display “Yes, you have done it”, otherwise display “Please try next time”.Eg : - 428 , 214 etc.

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

# Q.3 A farmer has a field which is half in circle share and rest rectangle. He needs to do fencing for entire field using barbed wire 5 times. Circular section has radius 20m and rectangle length is 50 m and breadth is 40m. If cost of barbed wire is 35Rs/m then calculate the total cost of fencing the field.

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

#Q.4 Write a program to calculate the total cost of painting. The interior of building with four equal sized walls.

length = int(input("Enter length of one wall: "))
height = int(input("Enter height of one wall: "))
rate = int(input("Enter painting cost per sq. m: "))

area_of_one_wall = length * height
total_area = 4 * length * height
total_cost = total_area * rate

print("Total painting area:", total_area)
print("Total cost of painting:", total_cost)

# Q.5 A man goes for shopping. He buys 5 products. Accept the price of all products and display the total bill after adding 18% GST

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
