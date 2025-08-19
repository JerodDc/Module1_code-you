def find_max(numbers):
    # Step 1: start by assuming the first number is the largest
    current_max = numbers[0]

    # Step 2: go through the rest of the list
    for num in numbers:
        # If we find a number bigger than current_max, update it
        if num > current_max:
            current_max = num

    # Step 3: return the largest number we found
    return current_max


#output
print(find_max([3, 7, 2, 9, 5]))   # 9
print(find_max([-10, -3, -50, -1])) # -1
print(find_max([2.5, 7.8, 7.7, 6])) # 7.8
