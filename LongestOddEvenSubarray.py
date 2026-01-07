def longest_odd_even_subarray(arr):
    max_length = 1
    current_length = 1

    for i in range(1, len(arr)):
        if (arr[i] % 2 == 0 and arr[i - 1] % 2 != 0) or (arr[i] % 2 != 0 and arr[i - 1] % 2 == 0):
            current_length += 1
            max_length = max(max_length, current_length)
        else:
            current_length = 1

    return max_length

print("enter the size of the array")
n = int(input())
print("enter the elements of the array")
arr = list(map(int, input().split()))
result = longest_odd_even_subarray(arr)
print("The length of the longest odd-even/even-odd subarray is:", result)