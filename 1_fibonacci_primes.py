import math

def generate_fibonacci_up_to(limit):
    """
    指定された上限値（limit）までのフィボナッチ数列を生成する。
    """
    fib_sequence = []
    a, b = 0, 1
    while b <= limit:
        fib_sequence.append(b)
        # 次の項を計算（aが現在の項、bが次の項）
        a, b = b, a + b
    return fib_sequence

def is_prime(n):
    """
    数値 n が素数かどうかを判定する。
    効率化のため、2から√nまでの数で割り切れるかを確認する。
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # √n までループを回すことで計算量を削減
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def main():
    """
    メイン処理：数列の生成、素数の抽出、結果の表示。
    """
    limit = 1000

    # ステップ1: フィボナッチ数列の生成
    fib_nums = generate_fibonacci_up_to(limit)

    # ステップ2: 生成された数列の中から素数だけを抽出
    prime_fibonaccis = [num for num in fib_nums if is_prime(num)]

    # 結果の出力
    print(f"--- 1から{limit}までのフィボナッチ数列に含まれる素数 ---")
    print(prime_fibonaccis)

if __name__ == "__main__":
    main()
