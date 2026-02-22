# Name: Praveen Kumar S
# Roll Number: 2602865
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here

high_temp = temperatures[0]
low_temp = temperatures[0]
for temp in temperatures:
    if temp > high_temp:
        high_temp = temp
    if temp < low_temp:
        low_temp = temp

print(f"Highest Temperature: {high_temp}°C")
print(f"Lowest Temperature: {low_temp}°C")

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
hot_day_count = 0
for temp in temperatures:
    if temp <= 30:
        continue
    elif temp > 30:
        hot_day_count += 1
print(f"Hot days (>30°C): {hot_day_count}")


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
# Write your code here
hot_day_count = 0
for i, temp in enumerate(temperatures, 1):
    if temp > 30 and temp < 40:
        hot_day_count += 1
    if temp >= 40:
        print(f"Hot Days before alert: {hot_day_count}")
        print(f"Alert! Extreme temperature {temp}°C detected on Day {i}")
        break