import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Simulasi Kelulusan Kelompok 6", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    [data-testid="stMetricValue"] { font-size: 28px; font-weight: bold; }
    .stMetric { 
        background-color: black; 
        padding: 20px; 
        border-radius: 15px; 
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
        border-left: 5px solid #1e293b;
    }
    div[data-testid="stSidebar"] { background-color: #0f172a; color: white; }
    .stButton>button { width: 100%; border-radius: 10px; height: 3em; background-color: #1e293b; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("Dashboard Simulasi & Prediksi Kelulusan")
st.markdown("Implementasi Teori Simulasi Pemodelan dengan **Parameter Akademik Lengkap**.")
st.divider()

with st.sidebar:
    st.header("Parameter Input")
    st.write("Sesuaikan variabel untuk simulasi *What-If*.")
    
    ipk = st.slider("IPK Kumulatif", 0.0, 4.0, 3.25, 0.01)
    ips_rata = st.slider("IPS Rata-Rata", 0.0, 4.0, 3.10, 0.01)
    ips_akhir = st.slider("IPS Semester Akhir", 0.0, 4.0, 3.00, 0.01)
    ips_tren = st.number_input("IPS Tren (Kenaikan/Penurunan)", value=0.10, step=0.01)
    
    st.markdown("---")
    jml_semester = st.number_input("Jumlah Semester Saat Ini", 1, 14, 8)
    mk_gagal = st.number_input("Mata Kuliah Tidak Lulus", 0, 20, 0)
    jml_cuti = st.number_input("Jumlah Cuti Akademik", 0, 4, 0)
    kehadiran = st.select_slider("Tingkat Kehadiran", options=["Rendah", "Sedang", "Tinggi"], value="Tinggi")
    
    st.markdown("---")
    st.info("**Aturan Kampus:** Kehadiran 'Rendah' otomatis dinyatakan **TIDAK LULUS**.")

if kehadiran == "Rendah":
    status = "TIDAK LULUS"
    warna = "#e74c3c"
    skor_tampilan = 0
    delta_msg = "Gagal (Syarat Presensi)"
    rekomendasi = "Konseling Akademik & Wajib Perbaikan Presensi"
    detail_alasan = "Mahasiswa tidak memenuhi syarat minimal kehadiran 75%."
else:
    base_score = ((ipk * 0.4) + (ips_rata * 0.3) + (ips_akhir * 0.3)) / 4 * 100
    
    score = base_score + (ips_tren * 5) - (mk_gagal * 3) - (jml_cuti * 10)
    if jml_semester > 10:
        score -= 10
        
    if kehadiran == "Tinggi": score += 5
    
    skor_tampilan = max(0, min(100, int(score)))
    
    if skor_tampilan > 65:
        status = "LULUS"
        warna = "#2ecc71"
        delta_msg = "Tepat Waktu"
        rekomendasi = "Pertahankan Performa & Siapkan Tugas Akhir" if ipk < 3.5 else "Prioritas Lulusan Terbaik (Fast Track)"
        detail_alasan = "Mahasiswa memiliki profil akademik yang stabil dan memenuhi kriteria."
    else:
        status = "TIDAK LULUS"
        warna = "#e74c3c"
        delta_msg = "Berpotensi Terlambat"
        rekomendasi = "Bimbingan Intensif & Remedial Mata Kuliah"
        detail_alasan = "Skor kesiapan rendah akibat faktor akademik atau jumlah cuti."

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Prediksi Klasifikasi", status, delta=delta_msg, delta_color="normal")

with col2:
    st.metric("Skor Kesiapan", f"{skor_tampilan}%")

with col3:
    st.metric("Rekomendasi Utama", rekomendasi)


st.subheader("Analisis Distribusi & Skenario")
tab1, tab2 = st.tabs(["Gauge Indicator", "Metodologi Simulasi"])

with tab1:
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = skor_tampilan,
        domain = {'x': [0, 1], 'y': [0, 1]},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1},
            'bar': {'color': warna},
            'bgcolor': "white",
            'steps': [
                {'range': [0, 65], 'color': "#f1f5f9"},
                {'range': [65, 100], 'color': "#e2e8f0"}],
            'threshold': {
                'line': {'color': "black", 'width': 4},
                'thickness': 0.75,
                'value': 65}}))
    
    fig.update_layout(height=400, margin=dict(t=0, b=0))
    st.plotly_chart(fig, use_container_width=True)
    st.warning(f"**Analisis:** {detail_alasan}")

with tab2:
    st.write("### Model Konseptual Terbaru (Tahap 2)")
    st.markdown(f"""
    * **Variabel Input Baru**: 
        * **Jumlah Semester**: {jml_semester} (Mengukur masa studi).
        * **IPS Rata-Rata**: {ips_rata} & **IPS Akhir**: {ips_akhir} (Mengukur konsistensi).
        * **IPS Tren**: {ips_tren} (Mengukur perkembangan grafik nilai).
        * **Jumlah Cuti**: {jml_cuti} (Variabel pengganggu masa studi).
    * **Variabel State**: Skor Kesiapan ({skor_tampilan}%).
    * **Simulasi Skenario**: Menguji dampak tren penurunan nilai (IPS Tren negatif) terhadap kelayakan lulus.
    """)
    st.info("Insight: IPS Tren yang positif dapat membantu menaikkan skor kesiapan meskipun IPK berada di ambang batas.")

st.divider()
csv_data = (
    f"Parameter,Nilai\n"
    f"IPK,{ipk}\n"
    f"IPS_Rata_Rata,{ips_rata}\n"
    f"IPS_Semester_Akhir,{ips_akhir}\n"
    f"IPS_Tren,{ips_tren}\n"
    f"Jumlah_Semester,{jml_semester}\n"
    f"Mata_Kuliah_Gagal,{mk_gagal}\n"
    f"Jumlah_Cuti,{jml_cuti}\n"
    f"Kehadiran,{kehadiran}\n"
    f"Status_Prediksi,{status}"
)

st.download_button("📩 Download Laporan Simulasi (.csv)", 
                   data=csv_data, 
                   file_name="hasil_simulasi_akademik_lengkap.csv")