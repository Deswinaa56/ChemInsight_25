import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import math

st.set_page_config(
    page_title="ChemInsight",
    page_icon="🧪",
    layout="wide"
)

# Sidebar
st.sidebar.title("🧪 ChemInsight")

menu = st.sidebar.selectbox(
    "Pilih Menu",
    [
        "Home",
        "Perhitungan pH",
        "Molaritas & Normalitas",
        "Analisis Titrasi",
        "Grafik Laboratorium"
    ]
)

# HOME
if menu == "Home":
    st.title("🧪 ChemInsight")
    st.subheader("Analisis Data Laboratorium dan Perhitungan Parameter Kimia")

    st.markdown("""
    ### Fitur Aplikasi
    ✅ Perhitungan pH  
    ✅ Perhitungan Molaritas  
    ✅ Perhitungan Normalitas  
    ✅ Analisis Titrasi  
    ✅ Upload dan Visualisasi Data CSV  
    """)

# pH
elif menu == "Perhitungan pH":

    st.title("Perhitungan pH")

    konsentrasi = st.number_input(
        "Masukkan Konsentrasi H+ (M)",
        min_value=0.0000001,
        format="%f"
    )

    if st.button("Hitung pH"):
        ph = -math.log10(konsentrasi)
        st.success(f"Nilai pH = {ph:.2f}")

# MOLARITAS
elif menu == "Molaritas & Normalitas":

    st.title("Perhitungan Molaritas dan Normalitas")

    massa = st.number_input("Massa zat (gram)")
    mr = st.number_input("Mr zat")
    volume = st.number_input("Volume larutan (mL)")
    valensi = st.number_input("Valensi")

    if st.button("Hitung Konsentrasi"):

        mol = massa / mr
        molaritas = mol / (volume / 1000)
        normalitas = molaritas * valensi

        st.success(f"Molaritas = {molaritas:.2f} M")
        st.success(f"Normalitas = {normalitas:.2f} N")

# TITRASI
elif menu == "Analisis Titrasi":

    st.title("Analisis Titrasi Asam Basa")

    m1 = st.number_input("Molaritas Larutan 1")
    v1 = st.number_input("Volume Larutan 1")
    v2 = st.number_input("Volume Larutan 2")

    if st.button("Hitung Titrasi"):

        if v2 != 0:
            m2 = (m1 * v1) / v2
            st.success(f"Molaritas Larutan 2 = {m2:.2f} M")
        else:
            st.error("Volume larutan 2 tidak boleh 0")

# GRAFIK
elif menu == "Grafik Laboratorium":

    st.title("Visualisasi Data Laboratorium")

    file = st.file_uploader(
        "Upload File CSV",
        type=["csv"]
    )

    if file is not None:

        data = pd.read_csv(file)

        st.write(data)

        kolom_x = st.selectbox(
            "Pilih Sumbu X",
            data.columns
        )

        kolom_y = st.selectbox(
            "Pilih Sumbu Y",
            data.columns
        )

        fig, ax = plt.subplots()

        ax.plot(
            data[kolom_x],
            data[kolom_y],
            marker='o'
        )

        ax.set_xlabel(kolom_x)
        ax.set_ylabel(kolom_y)

        st.pyplot(fig)
