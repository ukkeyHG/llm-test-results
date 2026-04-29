"""1から1000までのフィボナッチ数列の中から素数だけを抽出するスクリプト."""


def is_prime(n: int) -> bool:
    """nが素数かどうかを判定する.

    2と3はそのままTrue. 2または3で割り切れたらFalse.
    6k±1形式のみで割ることでO(sqrt(n))に抑える.
    """
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def generate_fibonacci(max_value: int):
    """max_value以下のフィボナッチ数列を生成する.

    初期値 F(1)=1, F(2)=1 から始めて,
    次の項が max_value を超えるまで列挙する.
    """
    a, b = 1, 1
    while a <= max_value:
        yield a
        a, b = b, a + b


def main():
    MAX_VALUE = 1000

    # フィボナッチ数列を生成
    fib_numbers = list(generate_fibonacci(MAX_VALUE))

    # その中から素数だけをフィルタリング
    fib_primes = [n for n in fib_numbers if is_prime(n)]

    # 結果を出力
    print(f"Fibonacci numbers (1-{MAX_VALUE}): {fib_numbers}")
    print(f"Primes among them: {fib_primes}")


if __name__ == "__main__":
    main()
