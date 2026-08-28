def solution(A):
    left = 0
    right = len(A) - 1
    count = 0
    last = None

    while left <= right:
        left_abs = abs(A[left])
        right_abs = abs(A[right])

        if left_abs > right_abs:
            current = left_abs
            left += 1
        elif left_abs < right_abs:
            current = right_abs
            right -= 1
        else:
            current = left_abs
            left += 1
            right -= 1

        if current != last:
            count += 1
            last = current

    return count

   # test case
A = [-5, -3, -1, 0, 3, 6]

print("Array:", A)
print("Absolute distinct count:", solution(A))