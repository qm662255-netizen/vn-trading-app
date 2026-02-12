import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from vnstock import stock_historical_data

st.set_page_config(page_title="VN Trading App", layout="wide")

st.title("📈 Ứng dụng Phân Tích Cổ Phiếu Việt Nam")

# ===== Nhập mã cổ phiếu =====
symbol = st.text_input("Nhập mã cổ phiếu (VD: HPG, VNM, FPT...)", "HPG")

# ===== Chọn khoảng thời gian =====
start_date = st.date_input("Từ ngày", pd.to_datetime("2023-01-01"))
end_date = st.date_input("Đến ngày", pd.to_datetime("today"))

if st.button("Phân tích"):

    try:
        df = stock_historical_data(
            symbol=symbol,
            start_date=str(start_date),
            end_date=str(end_date),
            resolution='1D',
            type='stock',
            beautify=True
        )

        df = df.sort_values("time")
        df["MA20"] = df["close"].rolling(20).mean()
        df["MA50"] = df["close"].rolling(50).mean()

        st.success(f"Đã tải dữ liệu {symbol}")

        fig = go.Figure()

        fig.add_trace(go.Candlestick(
            x=df["time"],
            open=df["open"],
            high=df["high"],
            low=df["low"],
            close=df["close"],
            name="Giá"
        ))

        fig.add_trace(go.Scatter(
            x=df["time"],
            y=df["MA20"],
            name="MA20"
        ))

        fig.add_trace(go.Scatter(
            x=df["time"],
            y=df["MA50"],
            name="MA50"
        ))

        fig.update_layout(
            title=f"Biểu đồ giá {symbol}",
            xaxis_rangeslider_visible=False,
            height=600
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Dữ liệu gần đây")
        st.dataframe(df.tail(50))

    except:
        st.error("Có lỗi xảy ra. Kiểm tra lại mã cổ phiếu.")
