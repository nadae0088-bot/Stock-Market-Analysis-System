#member 1 & 4 -setup and UI layout
import streamlit as st #بنستدعي المكتبه دي عشان يحول كود لصفحه ويب
import yfinance as yf# استدعاء مكتبه yahoo finance عشان يجيب بينات الاسهم الحقيقيه
import pandas as pd

st.set_page_config(page_title="Stock Analysis Pro", layout="wide")
st.title("📊 Stock Market Analysis System")


with st.sidebar: #نعمل شريط على جمب في الصفحه في السيرش وكدا
    st.header("Search Settings")
    symbol = st.text_input("Enter Stock Symbol (e.g., AAPL, MSFT):", "AAPL")#text عشان يقدر يكتب السيمبول بتاع السهم جوا علامه السيرش
    period = st.selectbox("Select Period:", ["1mo", "6mo", "1y", "5y"])#select box عشان يختار الفتره الزمنيه العايزها
    fetch_btn = st.button("Fetch & Analyze Data")#الزرار الهينفذ العمليه

if fetch_btn:
# Member 1: API Integration
    with st.spinner('Fetching data...'):#علامه التحميل عشان يجيب النتيجه 
        data = yf.download(symbol, period=period, interval="1d", auto_adjust=True)
#تواصل مع سيرفر ياهو عشان يجيب البيانات 

      # (Error Handling)
    if not data.empty:

        st.success(f"Displaying Analysis for: {symbol}")#لو حطينا سيمبول غلط في السيرش

#member 2 -Data processing
        
        # تنظيف البيانات وترتيبها 
        df = data.reset_index()
        
        # حساب التغير اليومي 
        df['Daily Change %'] = df['Close'].pct_change() * 100
        
        # حساب المتوسط المتحرك لـ 5 أيام 
        df['SMA_5'] = df['Close'].rolling(window=5).mean()
        
        # ملء القيم الفارغة الناتجة عن الحسابات
        df = df.fillna(0)
        
# Member 4: Displaying Results in Columns (UI Design)
        col1, col2 = st.columns([1, 2]) #بيقسم الجدول لعمودين عمود صغير للجدول وعمود كبير لرسم البياني
        
        with col1:
            st.write("### Recent Data")
            st.dataframe(df.tail(10)) #يعرض اخر عشر ايام من البينات في شكل جدول

        with col2:
 # Member 3: Visualization
            st.write("### Price Trend")
            chart_data = df.set_index('Date')
            st.line_chart(chart_data['Close'])
            
            st.write("### Volume Trend")
            st.bar_chart(chart_data['Volume'])

    else:
 # Member 1 & 4: Error Handling
        st.error("⚠️ Invalid Symbol! Please check the ticker (e.g., AAPL, MSFT, TSLA).")