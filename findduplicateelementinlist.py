numbers=[235,345,2456,2356,4353,44,454,22,33,44,44,36,33,33,22,56,56,5362]
duplicates=[]
for num in numbers:
    if numbers.count(num)>1 and num not in duplicates:
        duplicates.append(num)
print("Duplicate Elements: ", duplicates)
