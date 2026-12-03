# 쉬운 코드 — 처음 배울 때 보는 기본 함수들


def add(a, b):
    """두 수를 더한다."""
    return a + b


def is_even(n):
    """짝수인지 확인한다."""
    return n % 2 == 0


def max_of_three(a, b, c):
    """세 수 중 가장 큰 값을 찾는다."""
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


def celsius_to_fahrenheit(c):
    """섭씨 온도를 화씨로 바꾼다."""
    return c * 9 / 5 + 32


def count_vowels(text):
    """문자열에 모음(a, e, i, o, u)이 몇 개 있는지 센다."""
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count


def sum_list(nums):
    """리스트의 숫자를 모두 더한다."""
    total = 0
    for n in nums:
        total += n
    return total
