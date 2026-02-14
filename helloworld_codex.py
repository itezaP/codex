def bubble_sort(arr):
    a = arr[:]  # 元の配列を壊さない
    n = len(a)

    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break  # 既に整列済みなら終了

    return a


# 使用例
nums = [5, 1, 4, 2, 8]
print(bubble_sort(nums))  # [1, 2, 4, 5, 8]
