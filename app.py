import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 頁面基本設定
st.set_page_config(page_title="丹道修習量化儀表板", layout="wide")
st.title("☯️ 身心修煉與能量損益監測系統")

# 2. 儀表板控制區：導入多維度時間單位檢視
time_unit = st.selectbox(
    "選擇時間單位檢視能量損益 (Energy PnL)：",
    ("日", "H4", "H1", "M30", "M5", "M1")
)

# 3. 顯示核心防護指標
col1, col2, col3 = st.columns(3)
col1.metric("今日 HRV 數值", "65 ms", "2.1 ms")
col2.metric("睡眠品質 (1-10)", "8", "1")
col3.metric("昨日能量損益", "+15%", "5%")

st.divider()

# 4. 視覺化圖表區 (預留給 Plotly 動態圖表)
st.subheader("修煉成效趨勢圖")
st.info("此處將根據您選擇的單位進行 HRV 與能量損益的疊加圖表繪製。您後續串接真實數據庫後，將於此處呈現動態折線圖。")
