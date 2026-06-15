import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ======================================
# KONFIGURASI HALAMAN
# ======================================

st.set_page_config(
    page_title="Dashboard Ekonomi Hutan Pinus",
    page_icon="🌲",
    layout="wide"
)

# ======================================
# CSS SEDERHANA
# ======================================

st.markdown("""
<style>
h1{
    color:#1B5E20;
}

div[data-testid="metric-container"]{
    background-color:#E8F5E9;
    border-radius:10px;
    padding:10px;
}
</style>
""", unsafe_allow_html=True)

# ======================================
# HEADER
# ======================================

col1, col2 = st.columns([1,5])

with col1:
    if os.path.exists("logo_unisba.png"):
        st.image("logo_unisba.png", width=120)

with col2:
    st.title("🌲 Dashboard Analisis Ekonomi Sumber Daya Hutan Pinus")

    st.markdown("""
    **Universitas Islam Bandung (UNISBA)**

    **PBL 5 - Ekonomi Sumber Daya Hutan**

    **Kelompok 10**

    - Naya Khofifah Aulia (10090224012)
    - Yulia Yuthika (10090224013)
    - Melvina Putri Aprilia (10090224012)
    """)

st.info("""
Aplikasi ini digunakan untuk melakukan simulasi dan analisis
ekonomi sumber daya hutan pinus menggunakan pendekatan
Total Economic Value (TEV), Trade-Off Analysis,
dan Payment for Ecosystem Services (PES).
""")

st.markdown("---")

# ======================================
# MENU
# ======================================

menu = st.sidebar.radio(
    "Pilih Menu",
    [
        "Beranda",
        "Analisis TEV",
        "Trade-Off",
        "PES",
        "Simulasi Getah"
    ]
)

# ======================================
# BERANDA
# ======================================

if menu == "Beranda":

    st.header("Beranda")

    luas_hutan = st.number_input(
        "Luas Hutan (Ha)",
        min_value=1,
        value=100
    )

    produksi_getah = st.number_input(
        "Produksi Getah (Kg/Tahun)",
        min_value=0,
        value=5000
    )

    harga_getah = st.number_input(
        "Harga Getah (Rp/Kg)",
        min_value=0,
        value=15000
    )

    pendapatan = produksi_getah * harga_getah

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🌲 Luas Hutan", f"{luas_hutan} Ha")

    with col2:
        st.metric(
            "💰 Potensi Pendapatan Getah",
            f"Rp {pendapatan:,.0f}"
        )

# ======================================
# TEV
# ======================================

elif menu == "Analisis TEV":

    st.header("🌳 Total Economic Value (TEV)")

    kayu = st.number_input(
        "Nilai Kayu (Rp)",
        value=10000000
    )

    getah = st.number_input(
        "Nilai Getah (Rp)",
        value=5000000
    )

    wisata = st.number_input(
        "Nilai Wisata Alam (Rp)",
        value=3000000
    )

    karbon = st.number_input(
        "Nilai Jasa Karbon (Rp)",
        value=2000000
    )

    total = kayu + getah + wisata + karbon

    st.success(
        f"Total Economic Value = Rp {total:,.0f}"
    )

    df = pd.DataFrame({
        "Komponen":["Kayu","Getah","Wisata","Karbon"],
        "Nilai":[kayu,getah,wisata,karbon]
    })

    fig = px.pie(
        df,
        values="Nilai",
        names="Komponen",
        hole=0.5,
        title="Komposisi Total Economic Value"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ======================================
# TRADE OFF
# ======================================

elif menu == "Trade-Off":

    st.header("⚖️ Analisis Trade-Off")

    luas = st.number_input(
        "Luas Hutan (Ha)",
        min_value=1,
        value=100
    )

    nilai_konservasi = luas * 250000

    nilai_penebangan = luas * 500000

    data = pd.DataFrame({
        "Skenario":
        ["Konservasi","Penebangan"],
        "Nilai":
        [nilai_konservasi,nilai_penebangan]
    })

    fig = px.bar(
        data,
        x="Skenario",
        y="Nilai",
        title="Perbandingan Nilai Ekonomi"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info("""
    Penebangan memberikan keuntungan ekonomi yang lebih besar
    dalam jangka pendek, sedangkan konservasi memberikan manfaat
    lingkungan dan keberlanjutan dalam jangka panjang.
    """)

# ======================================
# PES
# ======================================

elif menu == "PES":

    st.header("💰 Payment for Ecosystem Services")

    karbon = st.number_input(
        "Karbon Diserap (Ton)",
        min_value=0,
        value=100
    )

    harga_karbon = st.number_input(
        "Harga Karbon per Ton (Rp)",
        min_value=0,
        value=150000
    )

    insentif = karbon * harga_karbon

    st.metric(
        "Insentif PES",
        f"Rp {insentif:,.0f}"
    )

# ======================================
# SIMULASI GETAH
# ======================================

elif menu == "Simulasi Getah":

    st.header("📈 Simulasi Pendapatan Getah Pinus")

    produksi = st.slider(
        "Produksi Getah (Kg)",
        0,
        10000,
        5000
    )

    harga = st.slider(
        "Harga Getah (Rp/Kg)",
        5000,
        50000,
        15000
    )

    pendapatan = produksi * harga

    st.metric(
        "Pendapatan Getah",
        f"Rp {pendapatan:,.0f}"
    )

    data = pd.DataFrame({
        "Produksi":[produksi],
        "Pendapatan":[pendapatan]
    })

    fig = px.bar(
        data,
        x="Produksi",
        y="Pendapatan",
        title="Pendapatan Berdasarkan Produksi Getah"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ======================================
# FOOTER
# ======================================

st.markdown("---")

st.caption(
    "PBL 5 | Universitas Islam Bandung (UNISBA) | Kelompok 10"
)