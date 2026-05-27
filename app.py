import streamlit as st

from src.document_loader import load_document_text
from src.ai_summarizer import summarize_for_knowledge_base


st.set_page_config(
    page_title="AI Knowledge MVP",
    page_icon="📚",
    layout="wide",
)


st.title("📚 AI Knowledge MVP")
st.write("仕様書・技術文書・勉強会資料をAIで要約し、機能ごとに整理します。")

uploaded_file = st.file_uploader(
    "ファイルをアップロードしてください",
    type=["pdf", "docx", "txt", "md"],
)

model_name = st.text_input("Ollamaモデル名", value="llama3")

if uploaded_file:
    st.success(f"アップロード完了: {uploaded_file.name}")

    if st.button("AIで整理する"):
        with st.spinner("文書を読み込んでいます..."):
            text = load_document_text(uploaded_file)

        if not text.strip():
            st.error("文書からテキストを抽出できませんでした。")
            st.stop()

        with st.expander("抽出テキストを確認する"):
            st.text_area("抽出テキスト", text[:10000], height=300)

        with st.spinner("Ollamaで要約・整理しています..."):
            result = summarize_for_knowledge_base(
                document_text=text,
                model_name=model_name,
            )

        st.subheader("AI整理結果")
        st.markdown(result)

        st.download_button(
            label="Markdownでダウンロード",
            data=result,
            file_name="ai_knowledge_summary.md",
            mime="text/markdown",
        )
else:
    st.info("まずファイルをアップロードしてください。")