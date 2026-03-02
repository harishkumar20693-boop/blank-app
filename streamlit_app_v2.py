import streamlit as st
import yfinance as yf

st.title("My First Stock App")

symbol = st.text_input("Enter Stock", "NIFTYBEES.NS")

data = yf.download(symbol, period="1mo")

if not data.empty:
    st.line_chart(data["Close"])
else:
    st.write("No data found")
