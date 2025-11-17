import streamlit as st
import pandas as pd
import altair as alt

st.title("📊 Aplikasi Penghitung Rata-Rata Nilai Ujian")

st.write("Masukkan nilai ujian untuk setiap mata pelajaran di bawah ini:")

# Input nilai mata pelajaran
subjects = ["MATEMATIKA", "B.INDONESIA", "B.INGGRIS", "IPA", "IPS", "DKK-REGULER", "KKA", "BAHASA JAWA", "DKK-TJKT", "INF", "SEJARAH", "PAI", "PPKN", "PJOK", "S.BUD"]
nilai = {}

for sub in subjects:
    nilai[sub] = st.number_input(f"Nilai {sub}", min_value=0, max_value=100, value=0)

# Convert to DataFrame
df = pd.DataFrame({
    "Mata Pelajaran": subjects,
    "Nilai": [nilai[sub] for sub in subjects]
})

# Hitung rata-rata
rata_rata = df["Nilai"].mean()

st.subheader("📘 Rata-Rata Nilai")
st.metric(label="Rata-rata", value=f"{rata_rata:.2f}")

# Grafik batang nilai
st.subheader("📈 Grafik Nilai Ujian (Bar Chart)")
bar_chart = alt.Chart(df).mark_bar(color="#4E79A7").encode(
    x="Mata Pelajaran",
    y="Nilai",
    tooltip=["Mata Pelajaran", "Nilai"]
)
st.altair_chart(bar_chart, use_container_width=True)

# Grafik garis nilai
st.subheader("📉 Grafik Nilai Ujian (Line Chart)")
line_chart = alt.Chart(df).mark_line(point=True, color="#F28E2B", strokeWidth=3).encode(
    x="Mata Pelajaran",
    y="Nilai",
    tooltip=["Mata Pelajaran", "Nilai"]
)
st.altair_chart(line_chart, use_container_width=True)

st.success("Aplikasi siap digunakan! Silakan isi nilai untuk melihat grafik dan rata-rata.")
