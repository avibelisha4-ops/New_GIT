import streamlit as st
import pandas as pd

# נתונים לדוגמה של החנות
data = {
    'מוצר': ['ורדים', 'סחלבים', 'צפורן', 'חמניות', 'ליליות'],
    'מחיר ליחידה': [10, 30, 6, 8, 25],
    'מלאי זמין': [120, 55, 200, 80, 77],
    'נמכר החודש': [90, 40, 140, 50, 66]
}

df = pd.DataFrame(data)

st.set_page_config(page_title="דאשבורד חנות פרחים", layout="centered")

st.title("💐 דאשבורד אינטרקטיבי לחנות פרחים")

st.sidebar.header("סינון נתונים")
min_price = st.sidebar.slider("מחיר מינימלי", min_value=int(df['מחיר ליחידה'].min()), 
                              max_value=int(df['מחיר ליחידה'].max()), value=int(df['מחיר ליחידה'].min()))

filtered_df = df[df['מחיר ליחידה'] >= min_price]

st.subheader("מלאי מוצרים")
st.dataframe(filtered_df, use_container_width=True)

st.subheader("סיכום מכירות")
col1, col2 = st.columns(2)
with col1:
    st.metric("סך הכל פרחים שנמכרו החודש", int(df['נמכר החודש'].sum()))
with col2:
    st.metric("שווי מכירות חודשי (₪)", int((df['נמכר החודש'] * df['מחיר ליחידה']).sum()))

st.subheader("השוואה ויזואלית")
st.bar_chart(df.set_index('מוצר')[['מלאי זמין', 'נמכר החודש']])

st.info("בחר/י מוצר מהטבלה למידע נוסף.")
selected = st.selectbox("בחר מוצר", df['מוצר'])

selected_row = df[df['מוצר'] == selected].iloc[0]
st.write(f"**{selected}**: מחיר - ₪{selected_row['מחיר ליחידה']}, במלאי: {selected_row['מלאי זמין']}, נמכר החודש: {selected_row['נמכר החודש']}")