# 중간 난이도 — 리스트 · 딕셔너리 · 예외 처리


def even_numbers(values):
    """리스트에서 짝수만 골라 새 리스트로 돌려준다."""
    return [n for n in values if n % 2 == 0]


def word_count(sentence):
    """문장에 나온 단어별 등장 횟수를 센다."""
    counts = {}
    for word in sentence.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def reverse_words(sentence):
    """문장의 단어 순서를 거꾸로 뒤집는다."""
    return " ".join(sentence.split()[::-1])


def fizzbuzz(n):
    """1부터 n까지 3의 배수는 Fizz, 5의 배수는 Buzz, 둘 다면 FizzBuzz."""
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def remove_duplicates(items):
    """순서는 유지하면서 중복된 값을 없앤다."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def safe_divide(a, b):
    """0으로 나누면 오류 대신 None 을 돌려준다."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def average_score(scores):
    """점수 딕셔너리에서 평균을 소수 둘째 자리까지 구한다."""
    if not scores:
        return 0
    return round(sum(scores.values()) / len(scores), 2)
