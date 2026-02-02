import streamlit as st
import streamlit.components.v1 as components

# 設定網頁標題與基本配置
st.set_page_config(
    page_title="攜手走過幽谷：乳癌治療與心路歷程",
    page_icon="🎗️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 隱藏 Streamlit 預設的選單與頁尾，讓體驗更像原生網頁
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.block-container {
    padding-top: 0rem;
    padding-bottom: 0rem;
    padding-left: 0rem;
    padding-right: 0rem;
    max-width: 100%;
}
/* 讓 iframe 能夠響應式調整 */
iframe {
    width: 100%;
    border: none;
}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

def load_html_with_key(filename):
    """
    讀取 HTML 檔案，並將 Streamlit Secrets 中的 API Key 注入到 HTML 的 window 物件中。
    這樣前端 JS 就能直接使用 Key，而不會將 Key 暴露在原始碼中。
    """
    try:
        # 嘗試從 Streamlit Secrets 讀取 Key
        # 如果在本地開發沒有設定 secrets.toml，會返回空字串
        api_key = st.secrets.get("GEMINI_API_KEY", "")
    except FileNotFoundError:
        api_key = ""

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            html_content = f.read()

        # 在 HTML 的 <head> 或 <body> 前注入設定腳本
        # 這裡我們建立一個 window.Config 物件傳遞 Key
        injection_script = f"""
        <script>
            window.Config = {{
                apiKey: "{api_key}"
            }};
            console.log("Streamlit configuration loaded.");
        </script>
        """
        
        # 將腳本插入到 <head> 標籤之後
        if "<head>" in html_content:
            html_content = html_content.replace("<head>", "<head>" + injection_script)
        else:
            html_content = injection_script + html_content
            
        return html_content
        
    except FileNotFoundError:
        return None

# 主要執行邏輯
html_file_name = "index.html"
html_content = load_html_with_key(html_file_name)

if html_content:
    # 渲染 HTML，高度設定為 1200px 以容納長內容，允許捲動
    components.html(html_content, height=1200, scrolling=True)
else:
    st.error(f"找不到檔案：{html_file_name}。請確認 index.html 已上傳至 GitHub 儲存庫。")