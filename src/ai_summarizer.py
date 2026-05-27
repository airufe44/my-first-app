import requests


PROMPT_TEMPLATE = """
あなたは社内ナレッジ整理の専門家です。
以下の文書を読み取り、技術知識・仕様・業務内容を新人や開発者が理解しやすい形に整理してください。

# 出力形式
Markdown形式で出力してください。

# 出力構成
## 1. 全体概要
文書全体の内容を簡潔に説明してください。

## 2. 機能別整理
文書内に登場する機能・モジュール・業務単位ごとに整理してください。
各機能について以下を記載してください。
- 機能名
- 目的
- 主な処理内容
- 関連する仕様・技術要素
- 注意点

## 3. 技術キーワード
重要な技術用語や業務用語を一覧化し、簡単に説明してください。

## 4. 新人向け説明
初めて読む人向けに、前提知識を補足しながら説明してください。

## 5. FAQ
想定される質問と回答を作成してください。

## 6. チェックリスト
作業や理解確認に使えるチェックリストを作成してください。

# 対象文書
{document_text}
"""


def summarize_for_knowledge_base(document_text: str, model_name: str = "llama3") -> str:
    prompt = PROMPT_TEMPLATE.format(document_text=document_text[:30000])

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model_name,
            "prompt": prompt,
            "stream": False,
        },
        timeout=600,
    )

    response.raise_for_status()
    data = response.json()

    return data.get("response", "")