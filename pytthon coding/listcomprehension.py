num = int(input("Enter a number: "))
odd_numbers = [x for x in range(1, num) if x % 2 != 0]  
odd_numbers_copy = [x for x in range(1, num) if x % 2!= 0]
fruits = ["apple", "banana", "cherry", "date", "fig"]
fruits_capitalized = [fruit.capitalize() for fruit in fruits]  
updated_list = odd_numbers + fruits_capitalized
print("Odd numbers under", num, ":", odd_numbers)
print("Odd numbers copy:", odd_numbers_copy)
print("Fruits:", fruits)
print("Capitalized fruits:", fruits_capitalized)
print("Updated list:", updated_list)