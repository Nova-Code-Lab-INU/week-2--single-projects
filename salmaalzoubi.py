# week-2--single-projects




start = int(input("Enter the start number: "))

end = int(input("Enter the end number: "))

if start > end:
    start, end = end, start

total = sum(range(start, end + 1)) 

print(f"The sum of all numbers from {start} to {end} is: {total}")