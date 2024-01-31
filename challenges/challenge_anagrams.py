def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    left_idx = right_idx = 0

    while left_idx < len(left) and right_idx < len(right):
        if left[left_idx] < right[right_idx]:
            result.append(left[left_idx])
            left_idx += 1
        else:
            result.append(right[right_idx])
            right_idx += 1

    result.extend(left[left_idx:])
    result.extend(right[right_idx:])
    return result


def is_anagram(st, st2):
    if not st or not st2:
        return st, st2, False

    st = st.lower()
    st2 = st2.lower()

    sorted_st = merge_sort(list(st))
    sorted_st2 = merge_sort(list(st2))

    return "".join(sorted_st), "".join(sorted_st2), sorted_st == sorted_st2
