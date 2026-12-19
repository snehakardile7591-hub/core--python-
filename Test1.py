#1. Write a program to find the area and perimeter of following figure (Accept the length, breadth and radius from user:)

pi = 3.14
length = int(input('Enter length:' ))
breadth = int(input('Enter breadth: '))
radius = int(input('Enter radius: '))

area = (length * breadth) + (0.5 * pi * radius * radius)
perimeter = (2 * length) + breadth + (pi * radius)

print("Area of figure:", area)
print("Perimeter of figure:", perimeter)

#2. Write a program to calculate simple interest based on Principal, Rate and Time (SI = P*R*T/100)

p = int(input("Enter Principal: "))
r = int(input("Enter Rate of interest: "))
t = int(input("Enter Time: "))

si = (p * r * t) / 100

print("Simple Interest:", si)

#3.Write a program to accept distance in km and convert it into meters and centimeters both.
distance = float(input("Enter distance in km: "))

meters = distance * 1000
centimeters = distance * 100000

print("Meters:", meters)
print("Centimeters:", centimeters)

#4.Calculate the cost of painting the following building’s walls (both interior and exterior). You need to accept area (one wall) and cost of both interior and exterior wall.
#(Note: 1. Below diagram is of two joint rooms. 2. It is upper view of building.)

wall_area = float(input("Enter area of one wall: "))
interior_rate = int(input("Enter painting cost for interior wall: "))
exterior_rate = int(input("Enter painting cost for exterior wall: "))

total_walls = 7
total_area = wall_area * total_walls

interior_cost = total_area * interior_rate
exterior_cost = total_area * exterior_rate
total_cost = interior_cost + exterior_cost

print("Total area of 8 walls:", total_area)
print("Interior painting cost:", interior_cost)
print("Exterior painting cost:", exterior_cost)
print("Total painting cost:", total_cost)
