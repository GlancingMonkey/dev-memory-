# 어려운 코드 — 재귀 · 탐색 · 정렬 알고리즘


def factorial(n):
    """n! 을 재귀로 구한다."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n, memo=None):
    """n번째 피보나치 수를 메모이제이션으로 빠르게 구한다."""
    if memo is None:
        memo = {}
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


def binary_search(sorted_list, target):
    """정렬된 리스트에서 값의 위치를 이진 탐색으로 찾는다. 없으면 -1."""
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def merge_sort(nums):
    """병합 정렬: 반으로 나눠 정렬한 뒤 합친다."""
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


def flatten(nested):
    """여러 겹으로 중첩된 리스트를 한 줄로 편다."""
    flat = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat


def top_students(scores, k):
    """점수가 높은 학생 k명의 이름을 순서대로 돌려준다."""
    ranked = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)
    return [name for name, _ in ranked[:k]]


def is_palindrome(text):
    """앞뒤로 읽어도 같은 문장인지 확인한다 (공백 · 대소문자 무시)."""
    chars = [c.lower() for c in text if c.isalnum()]
    left, right = 0, len(chars) - 1
    while left < right:
        if chars[left] != chars[right]:
            return False
        left += 1
        right -= 1
    return True
