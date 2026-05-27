# AI Knowledge MVP

勉強会資料・仕様書・技術文書を読み込み、生成AIで要約し、機能ごとに整理するためのMVPです。

## 特徴

- Streamlitで簡単なWeb画面を提供
- PDF / Word / TXT / Markdown を読み込み
- Ollama + Llama3 を使ってローカルで生成AI処理
- APIキー不要
- 社内文書を外部APIへ送信しない構成

## 使用ツール

| 役割 | ツール |
|---|---|
| 画面 | Streamlit |
| バックエンド | Python |
| ローカルAI実行 | Ollama |
| 生成AIモデル | Llama3 |
| PDF読込 | PyMuPDF |
| Word読込 | python-docx |

## セットアップ

### 1. Ollamaをインストール

https://ollama.com/

### 2. Llama3をダウンロード

```bash
ollama run llama3
```

チャット画面が出たら `/bye` で終了してください。

### 3. Pythonライブラリをインストール

```bash
pip install -r requirements.txt
```

### 4. 起動

```bash
streamlit run app.py
```

## 使い方

1. ブラウザでStreamlit画面を開く
2. PDF / Word / TXT / Markdown をアップロード
3. 「AIで整理する」を押す
4. 要約、機能別整理、FAQ、チェックリストが表示される

## 注意

- 初回のAI処理は時間がかかる場合があります
- PCのスペックによって処理速度が変わります
- Llama3が重い場合は `llama3.2:3b` など軽量モデルに変更してください