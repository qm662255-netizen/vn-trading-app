import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from vnstock import Vnstock
from datetime import datetime, timedelta

st.set_page_config(page_title="VN Trading App", layout="wide")

st.title("Ứng dụng Phân tích Cổ phiếu Việt Nam")

symbol = st.text_input("Nhập mã cổ phiếu (VD: VCB, FPT, HPG)", "VCB").upper()

if st.button("Phân tích"):
    end = datetime.now()
    start = end - timedelta(days=90)

    try:
        stock = Vnstock().stock(symbol=symbol, source='VCI')
        df = stock.quote.history(
            start=start.strftime('%Y-%m-%d'),
            end=end.strftime('%Y-%m-%d')
        )

        if df.empty:
            st.error("Không tìm thấy dữ liệu.")
        else:
            fig = go.Figure(data=[go.Candlestick(
                x=df['time'],
                open=df['open'],
                high=df['high'],
                low=df['low'],
                close=df['close']
            )])

            fig.update_layout(
                title=f"{symbol} - 3 tháng gần nhất",
                xaxis_title="Ngày",
                yaxis_title="Giá"
            )

            st.plotly_chart(fig, use_container_width=True)

            ma20 = df['close'].rolling(20).mean().iloc[-1]
            price = df['close'].iloc[-1]

            st.metric("Giá hiện tại", f"{price:,.0f} ₫")
            st.metric("MA20", f"{ma20:,.0f} ₫", delta=f"{price - ma20:,.0f}")

    except Exception as e:
        st.error(f"Có lỗi xảy ra: {e}")
