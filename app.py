import streamlit as st
import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

img_base64 = get_base64_image(r"https://github.com/sanictteacher/SOLO_SIAGA/blob/main/Foto%20foto/background 1.jpeg")

st.markdown(f"""
<style>
.stApp {{
    background-image: url("data:image/jpeg;base64,{img_base64}") !important;
    background-size: cover !important;
    background-position: center !important;
    background-repeat: no-repeat !important;
    background-attachment: fixed !important;
}}

/* Membuat lapisan dasar transparan */
.stMainView, .stAppHeader, .stDecoration {{
    background-color: transparent !important;
    background: transparent !important;
}}

/* Kotak pelindung transparan + blur di area konten agar tulisan bawah tetap jelas */
.stMain {{
    background: rgba(255, 255, 255, 0.6) !important; /* Kotak putih transparan 95% */
    backdrop-filter: blur(8px); /* Efek blur kaca */
    border-radius: 15px;
    padding: 30px;

    max-width: 800px;
    margin: 40px auto !important;
}}
</style>            
""", unsafe_allow_html=True)

if "menu" not in st.session_state:
    st.session_state.menu = "🏠 Beranda"

st.title("Solo Raya Tangguh Bencana")

menu = st.session_state.menu


col_kiri, col1, col2, col3, col_kanan = st.columns([1,2,2,2,1])

with col1:
    if st.button("🏠 BERANDA", use_container_width=True):
        st.session_state.menu = "🏠 Beranda"
        st.rerun()

with col2:
    if st.button("📖 PENGETAHUAN", use_container_width=True):
        st.session_state.menu = "📖 Pengetahuan"
        st.rerun()

with col3:
    if st.button("📝 KUIS", use_container_width=True):
        st.session_state.menu = "📝 Kuis"
        st.rerun()

menu = st.session_state.menu

st.divider()
#==============================================================
#                      BERANDA DISINI
#==============================================================

if menu == "🏠 Beranda":

    st.write("Proyek Pameran Web Interaktif")
    st.write("""
    Website ini dibuat untuk meningkatkan kesadaran dan kesiapan masyarakat dalam menghadapi bencana alam.
    """)

    st.write("Disusun oleh :")
    st.write("Azka Tsabita Azzahra - 8")
    st.write("Veisya Saffaina Sasongko - 27")
    st.write(" ")
    st.image(r"https://github.com/sanictteacher/SOLO_SIAGA/blob/main/Foto%20foto/Foto_1.jpg", width=500)
#==============================================================
#                      PENGETAHUAN
#==============================================================
    
elif menu == "📖 Pengetahuan":
    st.title("Bencana Alam di Solo Raya")

    st.subheader("Solo Raya Tangguh Bencana")
    st.write(
        "Meskipun wilayah Solo Raya (Surakarta, Sukoharjo, Klaten, Boyolali, Karanganyar, Sragen, Wonogiri) tidak memiliki risiko tsunami karena letaknya yang tidak berbatasan langsung dengan pantai luar, wilayah ini memiliki beberapa potensi bencana alam yang wajib kita waspadai."
    )
    st.subheader("3 Bencana yang Sering Terjadi di Solo Raya:")
    st.write("1. Gempa Bumi")
    st.write("Solo Raya dikelilingi oleh beberapa sesar atau pathan aktif di daratan. Guncangan gempa bisa terjadi kapan saja secara tiba-tiba akibat pergeseran lempeng bumi ini.")
    st.write("2. Erupsi Gunung Berapi")
    st.write("Wilayah seperti Boyolali dan Klaten berbatasan langsung dengan Gunung Merapi, salah satu gunung api paling aktif di dunia. Selain itu, ada juga Gunung Lawu di sisi timur. Saat terjadi erupsi besar, angin sering membawa abu vulkanik menyelimuti kota Solo dan sekitarnya.")
    st.write("3. Banjir")
    st.write("Sebagai wilayah yang dilewati oleh sungai terpanjang di Jawa, yaitu Bengawan Solo, beberapa titik di Kota Solo, Sukoharjo, dan Sragen rawan mengalami banjir luapan air sungai saat musim hujan deras.")

    st.subheader("Panduan Kesiapsiagaan Bencana")
    st.write("A. Saat Terjadi Gempa Bumi")
    st.write("Di dalam kelas/ruangan: Terapkan prinsip Drop, Cover, Hold On (Merunduk, Berlindung di bawah meja yang kuat, dan Pegang kaki meja). Jauhi kaca jendela dan lemari tinggi.")
    st.write("Di luar ruangan (seperti lapangan/Stadion Manahan): Tetaplah di area terbuka. Jauhi gedung, tiang listrik, baliho, atau pohon besar yang bisa roboh.")
    st.write("Setelah gempa reda: Keluar ruangan lewat tangga darurat secara tertib. Jangan gunakan lift, karena risiko terjebak akibat mati listrik atau kerusakan mekanis sangat tinggi.")
    st.write("B. Saat Terjadi Erupsi & Hujan Abu Merapi")
    st.write("Selalu siapkan Masker (minimal masker medis/N95) dan kacamata pelindung agar saluran pernapasan dan mata tidak rusak oleh abu vulkanik yang tajam.")
    st.write("Tetap berada di dalam rumah/kelas jika tidak ada urusan mendesak.")
    st.write("C. Menyiapkan Tas Siaga Bencana (TSB)")
    st.write("Setiap keluarga idealnya memiliki satu tas ransel yang mudah dibawa saat kondisi darurat. Isinya harus mendahulukan kelangsungan hidup:")
    st.write("1. Kebutuhan Utama: Air minum, makanan siap saji/instan, obat-obatan pribadi, dan kotak P3K.")
    st.write("2. Dokumen & Pakaian: Salinan surat penting (dimasukkan plastik kedap air), baju ganti, dan selimut jas hujan.")
    st.write("3. Alat Pendukung: Senter, peluit (untuk meminta pertolongan), dan sedikit uang tunai.")

    kolom_kiri, kolom_kanan = st.columns(2)
    with kolom_kiri: 
     st.image(r"https://github.com/sanictteacher/SOLO_SIAGA/blob/main/Foto%20foto/Foto_3.jpg", width=500)
    with kolom_kanan:
     st.image(r"https://github.com/sanictteacher/SOLO_SIAGA/blob/main/Foto%20foto/foto 2.jpg", width=500)

    st.subheader("Cara Bijak Menerima Berita Bencana (Anti-Hoaks)")
    st.write("Saat terjadi bencana, informasi palsu (hoaks) sering menyebar dengan cepat melalui grup WhatsApp maupun media sosial, sehingga penting untuk menyaring informasi agar tidak panik. Ingat bahwa gempa bumi tidak dapat diprediksi secara akurat kapan jam dan menit terjadinya. Oleh karena itu, selalu percayai informasi dari sumber resmi pemerintah seperti BMKG untuk informasi gempa dan cuaca, serta BNPB/BPBD atau PVMBG untuk informasi aktivitas gunung berapi. Selain itu, jangan langsung membagikan pesan yang menakut-nakuti tanpa sumber yang jelas, seperti kabar tentang gempa susulan yang berasal dari 'orang pintar'; sebaiknya hapus dan jangan diteruskan kepada orang lain. Mengikuti simulasi kebencanaan yang diadakan sekolah juga sangat penting karena latihan tersebut membantu tubuh bereaksi lebih cepat saat keadaan darurat, sehingga kita dapat tetap tenang dan tidak mudah terpengaruh oleh kepanikan massal.")

#==============================================================
#                      HALAMAN KUIS
#==============================================================

elif menu == "📝 Kuis":
    st.title("Cek Seberapa Siaga Bencana Kamu?")

    if "mulai_kuis" not in st.session_state:
        st.session_state.mulai_kuis = False

    if not st.session_state.mulai_kuis:
        nama = st.text_input("Masukkan Namamu!")
    
        if st.button("Mulai Kuis"):
            if nama.strip() == "":
                st.warning("Masukkan nama kamu dahulu ya!")
            else:
                st.session_state.nama = nama
                st.session_state.mulai_kuis = True
                st.rerun()
    else:
        st.success(
            f"Selamat Mengerjakan, {st.session_state.get('nama', '')}!"
        )

        q1 = st.radio(
            "1. Jika tiba-tiba terasa guncangan gempa saat kamu sedang belajar di dalam kelas, apakah berlindung di bawah meja merupakan tindakan yang benar?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q2 = st.radio(
            "2.  Apakah daerah Solo Raya (seperti Sukoharjo, Klaten, dan Boyolali) memiliki potensi risiko terkena bencana tsunami?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q3 = st.radio(
            "3. Wilayah Solo Raya sempat merasakan guncangan gempa darat pada akhir tahun 2023 lalu. Apakah gempa tersebut disebabkan oleh pergeseran sesar/patahan aktif di daratan?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q4 = st.radio(
            "4. Solo sering menerima dampak abu vulkanik seperti saat erupsi besar tahun 2014 lalu. Apakah Gunung Merapi merupakan gunung api aktif terdekat yang paling sering berdampak ke Solo?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q5 = st.radio(
            "5. Saat guncangan gempa sedang terjadi, apakah kita boleh berdiri di dekat lemari kaca atau rak buku yang tinggi?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q6 = st.radio(
            "6. Jika kamu sedang berada di area terbuka seperti Stadion Manahan saat gempa terjadi, apakah kamu harus segera berlari masuk ke dalam gedung terdekat?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q7 = st.radio(
            "7. Saat gempa sudah benar-benar reda dan kamu berada di lantai atas sebuah mal di Solo, apakah lift (elevator) aman digunakan untuk turun ke lantai dasar?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q8 = st.radio(
            "8. Di dalam Tas Siaga Bencana (TSB) keluarga, apakah kebutuhan dasar seperti air minum, makanan instan, dan obat-obatan wajib didahulukan daripada barang elektronik?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q9 = st.radio(
            "9. Jika ada pesan berantai di WhatsApp yang menuliskan 'Nanti malam jam 12 akan ada gempa susulan besar di Solo', apakah kita harus langsung memercayai berita tersebut?",
            [
                "Ya",
                "Tidak"
            ]
        )
        q10 = st.radio(
            "10. Apakah tujuan utama sekolah mengadakan latihan simulasi bencana secara rutin adalah agar siswa terlatih secara refleks dan tidak panik saat ada gempa asli?",
            [
                "Ya",
                "Tidak"
            ]
        )
        
        if st.button("Lihat Hasil"):
            skor = 0

            if q1 == "Ya": #tulis persis plek dengan jawaban yang benar
                skor += 10
            if q2 == "Tidak":
                skor += 10
            if q3 == "Ya":
                skor += 10
            if q4 == "Ya":
                skor += 10
            if q5 == "Tidak":
                skor += 10
            if q6 == "Tidak":
                skor += 10
            if q7 == "Tidak":
                skor += 10
            if q8 == "Ya":
                skor += 10
            if q9 == "Tidak":
                skor += 10
            if q10 == "Ya":
                skor += 10
                
            st.header(f"Skor Anda : {skor}/100")
            if skor >= 80:
                st.success("🏆 Sangat Siaga")
            elif skor >= 60:
                st.warning("⚠️ Cukup Siaga")
            else:
                st.error("💀 PERLU BELAJAR LAGI!")

            if st.button("Ulangi Kuis"):
                st.session_state.mulai_kuis = False

                st.rerun()
