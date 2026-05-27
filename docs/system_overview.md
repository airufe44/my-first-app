# システム概要

## 処理フロー

```text
PDF / Word / TXT / Markdown
↓
テキスト抽出
↓
Ollama + Llama3
↓
要約・機能別整理
↓
画面表示 / Markdown出力
```

## MVPで実装する範囲

- 文書アップロード
- テキスト抽出
- AI要約
- 機能別整理
- Markdown出力

## 今後追加する機能

- 動画文字起こし
- ChromaDBによる意味検索
- RAGチャット
- ユーザー管理
- 文書履歴管理