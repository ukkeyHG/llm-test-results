def generate_fibonacci(limit):
    """
    指定された上限値までのフィボナッチ数列を生成します。

    Args:
        limit (int): フィボナッチ数列の上限値

    Returns:
        list: フィボナッチ数列のリスト
    """
    # 最初の2つのフィボナッチ数を初期化
    fib_sequence = [0, 1]

    # 現在のフィボナッチ数を保持する変数
    current_fib = 1

    # フィボナッチ数列を生成し、上限値を超えるまで続ける
    while True:
        # 次のフィボナッチ数を計算
        next_fib = fib_sequence[-1] + fib_sequence[-2]

        # 上限値を超えた場合、ループを終了
        if next_fib > limit:
            break

        # 次のフィボナッチ数をリストに追加
        fib_sequence.append(next_fib)

    return fib_sequence

def is_prime(n):
    """
    数値が素数かどうかを判定します。

    Args:
        n (int): 素数かどうかを判定する数値

    Returns:
        bool: 素数であればTrue、そうでなければFalse
    """
    # 1以下の数は素数ではない
    if n <= 1:
        return False

    # 2は素数
    if n == 2:
        return True

    # 偶数は素数ではない
    if n % 2 == 0:
        return False

    # 奇数の素数判定を行う
    # 3からsqrt(n)まで奇数で割り切れるかを確認
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2

    return True

def main():
    """
    メイン処理：フィボナッチ数列を生成し、その中から素数をリストアップします。
    """
    # 上限値を設定
    limit = 1000

    # フィボナッチ数列を生成
    fibonacci_numbers = generate_fibonacci(limit)

    # 素数を格納するリスト
    prime_fibonacci = []

    # フィボナッチ数列の各要素について素数判定を行う
    for num in fibonacci_numbers:
        if is_prime(num):
            prime_fibonacci.append(num)

    # 実行結果を出力
    print("1から1000までのフィボナッチ数列:")
    print(fibonacci_numbers)
    print("\nその中から素数だけをリストアップ:")
    print(prime_fibonacci)

# メイン処理を実行
if __name__ == "__main__":
    main()
