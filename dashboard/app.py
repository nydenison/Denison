
import streamlit as st,requests,pandas as pd,time
API_URL="http://127.0.0.1:8000"

st.title("Denis Dashboard")

signal=requests.get(f"{API_URL}/signal").json()
portfolio=requests.get(f"{API_URL}/status").json()
metrics=requests.get(f"{API_URL}/metrics").json()
history=requests.get(f"{API_URL}/history").json()
equity=requests.get(f"{API_URL}/equity").json()

st.write(signal)
st.write(portfolio)
st.write(metrics)

if history: st.dataframe(pd.DataFrame(history))
if equity: st.line_chart(equity)

time.sleep(5)
st.rerun()
