# ローカルLLM コード生成テスト結果

このディレクトリには、ローカルLLMにPythonコードを生成させたテスト結果が格納されています。

## 実行環境

- **OS**: Windows 11
- **CPU**: AMD Ryzen 7 7700
- **メインメモリ**: 32GB
- **GPU**: NVIDIA RTX 5060 Ti 16GB
  - ※VRAMをすべてLLMの推論用として確保するため、本GPUからのディスプレイ出力は一切行わず、オンボードグラフィックスからの出力を使用しています。

## テスト対象のモデル

今回のテストでは以下の3つのローカルLLM（量子化モデル）を比較しました。

- **① gemma-4-26B-A4B-it.Q4_K_M**
  - **入手先**: [mradermacher/gemma-4-26B-A4B-it-GGUF](https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-GGUF/tree/main)
  - GoogleのGemma 4アーキテクチャをベースとした指示学習済み（Instruction-tuned）のMoEモデルです。総パラメータ26Bに対し、推論時のアクティブパラメータが4Bとなっており、軽量ながら高い性能を狙った設計です。

- **② Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL**
  - **入手先**: [unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/tree/main)
  - AlibabaのQwen 3シリーズのうち、コーディングタスクに特化してファインチューニングされたMoEモデル（総30B / アクティブ3B）です。プログラミング要件の理解や正確なコード生成に強みを持ちます。

- **③ Qwen3.6-35B-A3B-UD-Q4_K_XL**
  - **入手先**: [unsloth/Qwen3.6-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF/tree/main)
  - Qwen 3.6アーキテクチャを採用した汎用MoEモデル（総35B / アクティブ3B）です。Coder版と比較してより大規模な総パラメータを持ち、複雑な推論や幅広いタスクへの対応力が期待されます。

## サーバー起動コマンド

テスト時に使用した各モデルの `llama-server.exe` 起動コマンドは以下の通りです。

### ① gemma-4-26B-A4B-it.Q4_K_M

```powershell
.\llama-server.exe `
  -m "D:\llm\models\gemma-4-26B-A4B-it.Q4_K_M.gguf" `
  --alias gemma4-26b-it `
  --host 127.0.0.1 `
  --port 8080 `
  -ngl 99 `
  -c 131072 `
  --n-cpu-moe 8 `
  --parallel 1 `
  --batch-size 2048 `
  --ubatch-size 512 `
  --flash-attn on `
  --kv-unified `
  --cache-type-k q8_0 `
  --cache-type-v q8_0 `
  --jinja `
  --reasoning on `
  --temp 0.0 `
  --min-p 0.05 `
  --repeat-penalty 1.05
```

### ② Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL

```powershell
.\llama-server.exe `
  -m "D:\llm\models\Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL.gguf" `
  --alias qwen3-coder-30b `
  --host 127.0.0.1 `
  --port 8080 `
  -ngl 99 `
  --n-cpu-moe 28 `
  -c 131072 `
  --parallel 1 `
  --batch-size 2048 `
  --ubatch-size 512 `
  --flash-attn on `
  --kv-unified `
  --cache-type-k q8_0 `
  --cache-type-v q8_0 `
  --jinja `
  --temp 0.0 `
  --top-p 0.95 `
  --top-k 20 `
  --repeat-penalty 1.05 `
  --min-p 0.05
```

### ③ Qwen3.6-35B-A3B-UD-Q4_K_XL

```powershell
.\llama-server.exe `
  -m "D:\llm\models\Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf" `
  --alias qwen3.6-35b `
  --host 127.0.0.1 `
  --port 8080 `
  -ngl 99 `
  --n-cpu-moe 18 `
  -c 131072 `
  --parallel 1 `
  --batch-size 2048 `
  --ubatch-size 512 `
  --flash-attn on `
  --kv-unified `
  --cache-type-k q4_0 `
  --cache-type-v q4_0 `
  --jinja `
  --reasoning on `
  --temp 0.0 `
  --top-p 0.95 `
  --top-k 20 `
  --min-p 0.05 `
  --presence-penalty 0.0 `
  --repeat-penalty 1.05
```

## テストに使用したプロンプト

LLMには以下の指示を与えてコードを生成させました。

> 1から1000までのフィボナッチ数列を生成し、その中から素数だけをリストアップするPythonコードを書いて。
> 1. 効率的なアルゴリズムを使うこと。
> 2. 各ステップ（数列生成と素数判定）に適切なコメントを付けること。
> 3. 最後に実行結果を print するメイン処理を含めること。

## テスト結果

### 1. Claude Code 連携時の推論パフォーマンス

新規に `claude code` を起動し、ローカルLLMサーバーをバックエンドとして使用した際の推論ログです。
（※起動前に `D:\llm\bench_temp_config` を削除し、初期状態からテストを実施しています）

**起動コマンドと環境変数設定**:
```powershell
$env:ANTHROPIC_BASE_URL = "http://127.0.0.1:8080"
$env:ANTHROPIC_AUTH_TOKEN = "dummy"

$env:CLAUDE_CONFIG_DIR="D:\llm\bench_temp_config"; claude
```

各モデルに対し、1回目（「おはよう」）と2回目（「こんばんは」）のプロンプトを送信した際の処理時間は以下の通りです。
初回（システムプロンプト等を含む約22,000〜24,000トークンの処理）と、2回目（キャッシュが効いた状態）の速度差が確認できます。

#### ① gemma-4-26B-A4B-it.Q4_K_M

**1回目：「おはよう」**
```text
prompt eval time =   20675.47 ms / 22646 tokens (    0.91 ms per token,  1095.31 tokens per second)
       eval time =     889.09 ms /    45 tokens (   19.76 ms per token,    50.61 tokens per second)
      total time =   21564.56 ms / 22691 tokens
slot      release: id  0 | task 0 | stop processing: n_tokens = 22690, truncated = 0
```

**2回目：「こんばんは」**
```text
prompt eval time =     216.69 ms /    23 tokens (    9.42 ms per token,   106.14 tokens per second)
       eval time =    1109.36 ms /    56 tokens (   19.81 ms per token,    50.48 tokens per second)
      total time =    1326.05 ms /    79 tokens
slot      release: id  0 | task 58 | stop processing: n_tokens = 22724, truncated = 0
```

#### ② Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL

**1回目：「おはよう」**
```text
prompt eval time =   38330.93 ms / 23723 tokens (    1.62 ms per token,   618.90 tokens per second)
       eval time =     496.80 ms /    15 tokens (   33.12 ms per token,    30.19 tokens per second)
      total time =   38827.74 ms / 23738 tokens
slot      release: id  0 | task 0 | stop processing: n_tokens = 23737, truncated = 0
```

**2回目：「こんばんは」**
```text
prompt eval time =     308.37 ms /    14 tokens (   22.03 ms per token,    45.40 tokens per second)
       eval time =     704.40 ms /    22 tokens (   32.02 ms per token,    31.23 tokens per second)
      total time =    1012.77 ms /    36 tokens
slot      release: id  0 | task 27 | stop processing: n_tokens = 23772, truncated = 0
```

#### ③ Qwen3.6-35B-A3B-UD-Q4_K_XL

**1回目：「おはよう」**
```text
prompt eval time =   41165.25 ms / 24343 tokens (    1.69 ms per token,   591.35 tokens per second)
       eval time =     969.06 ms /    46 tokens (   21.07 ms per token,    47.47 tokens per second)
      total time =   42134.31 ms / 24389 tokens
slot      release: id  0 | task 0 | stop processing: n_tokens = 24388, truncated = 0
```

**2回目：「こんばんは」**
```text
prompt eval time =     298.52 ms /    30 tokens (    9.95 ms per token,   100.49 tokens per second)
       eval time =    1277.62 ms /    61 tokens (   20.94 ms per token,    47.74 tokens per second)
      total time =    1576.15 ms /    91 tokens
slot      release: id  0 | task 60 | stop processing: n_tokens = 24429, truncated = 0
```

### 2. 生成されたファイル

上記のプロンプトに対する各LLMの出力結果です。アルゴリズムの効率性、コメントの適切さ、要件の網羅性などを比較するためのものとなります。

- `1_fibonacci_primes.py` : gemma-4-26B-A4B-it.Q4_K_M
- `2_fibonacci_primes.py` : Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL
- `3_fibonacci_primes.py` : Qwen3.6-35B-A3B-UD-Q4_K_XL

## 追記：2026-04-30 Qwen3.6-35B-A3B コンテキスト拡張版

`-c 131072`（128K）から `-c 204800`（200K）へコンテキストを拡張した構成。
Claude Code 本家相当（200K）のコンテキスト窓を確保しつつ、安全マージン1692MiBを維持。
あわせてサンプリングパラメータをQwen公式推奨値に揃えた。

### 起動コマンド

```powershell
.\llama-server.exe `
  -m "D:\llm\models\Qwen3.6-35B-A3B-UD-Q4_K_XL.gguf" `
  --alias qwen3.6-35b `
  --host 127.0.0.1 `
  --port 8080 `
  -ngl 99 `
  --n-cpu-moe 20 `
  --ctx-size 204800 `
  --parallel 1 `
  --batch-size 2048 `
  --ubatch-size 512 `
  --flash-attn on `
  --kv-unified `
  --cache-type-k q4_0 `
  --cache-type-v q4_0 `
  --jinja `
  --reasoning on `
  --temp 0.6 `
  --top-p 0.95 `
  --top-k 20 `
  --min-p 0.0 `
  --presence-penalty 0.0 `
  --repeat-penalty 1.0
```

### Claude Code 連携時の推論パフォーマンス

**1回目：初回プロンプト処理**
```text
prompt eval time =   70776.87 ms / 24343 tokens (    2.91 ms per token,   343.94 tokens per second)
       eval time =    1394.50 ms /    53 tokens (   26.31 ms per token,    38.01 tokens per second)
      total time =   72171.37 ms / 24396 tokens
```

### 旧構成との比較

| 項目 | 旧構成（c=131072） | 新構成（c=204800） |
|---|---|---|
| プリフィル速度 | 591.35 tok/s | 343.94 tok/s |
| 生成速度 | 47.47 tok/s | 38.01 tok/s |
| コンテキスト | 128K | 200K |
| `--n-cpu-moe` | 18 | 20 |
| `--temp` | 0.0 | 0.6（Qwen公式推奨） |
| `--min-p` | 0.05 | 0.0（Qwen公式推奨） |
| `--repeat-penalty` | 1.05 | 1.0（Qwen公式推奨） |

コンテキスト拡張と引き換えに速度は低下したが、長時間セッション耐性とClaude Code本家との挙動一致を優先した構成。
