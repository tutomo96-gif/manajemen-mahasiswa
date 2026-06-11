import os
import re
import math
import streamlit as st
import pandas as pd  

# ==========================================
# 1. ENKAPSULASI & OOP CONCEPT (Base Class)
# ==========================================
class Person:
    """Kelas dasar untuk mendemonstrasikan Enkapsulasi dan Pewarisan."""
    def __init__(self, nama: str):
        self._nama = nama  # Protected attribute

    @property
    def nama(self) -> str:
        return self._nama
    
    @nama.setter
    def nama(self, value: str):
        self._nama = value

    def get_role(self) -> str:
        return "Person"


# ==========================================
# 2. PEWARISAN & POLIMORFISME (Derived Class)
# ==========================================
class Mahasiswa(Person):
    """Kelas Mahasiswa yang mewarisi Person."""
    def __init__(self, nim: str, nama: str, jurusan: str, ipk: float):
        super().__init__(nama)
        self.__nim = nim          # Private attribute
        self.jurusan = jurusan    # Public attribute
        self.__ipk = ipk          # Private attribute

    @property
    def nim(self) -> str:
        return self.__nim
    
    @nim.setter
    def nim(self, value: str):
        self.__nim = value

    @property
    def ipk(self) -> float:
        return self.__ipk
    
    @ipk.setter
    def ipk(self, value: float):
        if 0.0 <= value <= 4.0:
            self.__ipk = value
        else:
            raise ValueError("IPK harus di antara 0.0 sampai 4.0")

    def get_role(self) -> str:
        return "🎓 Mahasiswa"

    def to_string(self) -> str:
        return f"{self.__nim},{self._nama},{self.jurusan},{self.__ipk}"


# ==========================================
# 3. MANAJEMEN DATA & FILE I/O
# ==========================================
class DataManager:
    """Mengelola array objek Mahasiswa dan interaksi File I/O."""
    FILE_NAME = "data_mahasiswa.txt"

    def __init__(self):
        self.daftar_mahasiswa = []
        self.load_from_file()

    def load_from_file(self):
        self.daftar_mahasiswa = []
        if not os.path.exists(self.FILE_NAME):
            try:
                data_awal = [
                    "210101001,Budi Santoso,Informatika,3.85",
                    "210101002,Siti Aminah,Sistem Informasi,3.92",
                    "210101003,Rian Hidayat,Teknik Elektro,3.45",
                    "210101004,Amanda Putri,Data Science,3.78",
                    "210101005,Eko Prasetyo,Informatika,3.20",
                    "210101006,Dewi Lestari,Sistem Informasi,3.65",
                    "210101007,Feri Irawan,Teknik Elektro,3.10",
                    "210101008,Santi Wijaya,Data Science,3.95",
                    "210101009,Hendra Wijaya,Informatika,3.50",
                    "210101010,Fitriani Anwar,Sistem Informasi,3.70",
                    "210101011,Andi Perkasa,Teknik Elektro,2.95",
                    "210101012,Rina Mahendra,Data Science,3.88",
                    "210101013,Taufik Hidayat,Informatika,3.60",
                    "210101014,Wulan Sari,Sistem Informasi,3.40",
                    "210101015,Bambang Utomo,Teknik Elektro,3.15",
                    "210101016,Citra Kirana,Data Science,3.82",
                    "210101017,Dedi Kurniawan,Informatika,3.33",
                    "210101018,Mega Utami,Sistem Informasi,3.75",
                    "210101019,Aditya Nugroho,Teknik Elektro,3.05",
                    "210101020,Putri Rahayu,Data Science,4.00"
                ]
                with open(self.FILE_NAME, "w") as f:
                    for line in data_awal:
                        f.write(line + "\n")
            except Exception as e:
                st.error(f"Gagal membuat data awal: {e}")

        try:
            with open(self.FILE_NAME, "r") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        nim, nama, jurusan, ipk = line.split(",")
                        mhs = Mahasiswa(nim, nama, jurusan, float(ipk))
                        self.daftar_mahasiswa.append(mhs)
        except Exception as e:
            st.error(f"Gagal membaca file: {e}")

    def save_to_file(self):
        try:
            with open(self.FILE_NAME, "w") as f:
                for mhs in self.daftar_mahasiswa:
                    f.write(mhs.to_string() + "\n")
        except Exception as e:
            st.error(f"Gagal menyimpan ke file: {e}")

    def tambah_mahasiswa(self, mhs: Mahasiswa):
        self.daftar_mahasiswa.append(mhs)
        self.save_to_file()

    def ubah_mahasiswa(self, index: int, nama: str, jurusan: str, ipk: float):
        if 0 <= index < len(self.daftar_mahasiswa):
            self.daftar_mahasiswa[index].nama = nama
            self.daftar_mahasiswa[index].jurusan = jurusan
            self.daftar_mahasiswa[index].ipk = ipk
            self.save_to_file()

    def hapus_mahasiswa(self, index: int):
        if 0 <= index < len(self.daftar_mahasiswa):
            self.daftar_mahasiswa.pop(index)
            self.save_to_file()

    # ==========================================
    # 4. ALGORITMA PENGURUTAN (SORTING)
    # ==========================================
    def bubble_sort_by_nim(self):
        n = len(self.daftar_mahasiswa)
        for i in range(n):
            for j in range(0, n - i - 1):
                if self.daftar_mahasiswa[j].nim > self.daftar_mahasiswa[j + 1].nim:
                    self.daftar_mahasiswa[j], self.daftar_mahasiswa[j + 1] = \
                        self.daftar_mahasiswa[j + 1], self.daftar_mahasiswa[j]

    def insertion_sort_by_ipk(self):
        for i in range(1, len(self.daftar_mahasiswa)):
            key_item = self.daftar_mahasiswa[i]
            j = i - 1
            while j >= 0 and self.daftar_mahasiswa[j].ipk < key_item.ipk:
                self.daftar_mahasiswa[j + 1] = self.daftar_mahasiswa[j]
                j -= 1
            self.daftar_mahasiswa[j + 1] = key_item

    # ==========================================
    # 5. ALGORITMA PENCARIAN (SEARCHING)
    # ==========================================
    def linear_search_by_nama(self, keyword: str):
        hasil = []
        for index, mhs in enumerate(self.daftar_mahasiswa):
            if keyword.lower() in mhs.nama.lower():
                hasil.append((index, mhs))
        return hasil

    def binary_search_by_nim(self, target_nim: str):
        self.bubble_sort_by_nim()
        low = 0
        high = len(self.daftar_mahasiswa) - 1

        while low <= high:
            mid = (low + high) // 2
            mid_nim = self.daftar_mahasiswa[mid].nim

            if mid_nim == target_nim:
                return [(mid, self.daftar_mahasiswa[mid])]
            elif mid_nim < target_nim:
                low = mid + 1
            else:
                high = mid - 1
        return []


# ==========================================
# 6. VALIDASI INPUT MENGGUNAKAN REGEX
# ==========================================
def penanganan_validasi_input(nim, nama, ipk_str):
    if not re.match(r"^\d{9}$", nim):
        raise ValueError("NIM tidak valid! Harus berupa 9 digit angka.")

    if not re.match(r"^[a-zA-Z\s\.,']{2,50}$", nama):
        raise ValueError("Nama tidak valid! Hanya boleh huruf & spasi (2-50 karakter).")

    try:
        ipk = float(ipk_str)
    except ValueError:
        raise TypeError("IPK harus berupa angka desimal (Contoh: 3.75).")

    if not (0.0 <= ipk <= 4.0):
        raise ValueError("IPK harus bernilai di antara 0.00 hingga 4.00.")

    return ipk


# ==========================================
# 7. WEB GUI INTERFACE & BRANDING DESIGN
# ==========================================
st.set_page_config(page_title="Sistem Data Mahasiswa SIM-MHS", layout="wide", page_icon="🎓")

# Global CSS untuk mempercantik UI Element (Tombol & Form)
st.markdown("""
    <style>
    .main-title { font-size: 2.3rem; font-weight: 800; color: #1E3A8A; margin-bottom: 5px; }
    .subtitle { font-size: 1rem; color: #6B7280; margin-bottom: 25px; }
    div.stButton > button:first-child { background-color: #1E3A8A; color: white; border-radius: 6px; }
    div.stButton > button:first-child:hover { background-color: #3B82F6; border-color: #3B82F6; }
    </style>
""", unsafe_allow_html=True)

if 'db' not in st.session_state:
    st.session_state.db = DataManager()
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

db = st.session_state.db

def login(username, password):
    if username == "admin" and password == "admin123":
        st.session_state.logged_in = True
        st.success("Akses diberikan. Selamat datang Kembali!")
        st.rerun()
    else:
        st.error("Kombinasi Username/Password salah!")

def logout():
    st.session_state.logged_in = False
    st.rerun()


# --- ALUR LOGIC HALAMAN ---
if not st.session_state.logged_in:
    # Desain Login Halaman yang Bersih & Berpusat
    col_l1, col_l2, col_l3 = st.columns([1.2, 1.5, 1.2])
    with col_l2:
        st.write("")
        st.write("")
        with st.container(border=True):
            st.markdown("<h3 style='text-align: center; color: #1E3A8A;'>🔐 Log In Portal</h3>", unsafe_allow_html=True)
            st.markdown("<p style='text-align: center; font-size:0.85rem; color: gray;'>Sistem Informasi Akademik & Data Mahasiswa</p>", unsafe_allow_html=True)
            
            username = st.text_input("Username Administrator", placeholder="Masukkan ID pengguna")
            password = st.text_input("Kata Sandi", type="password", placeholder="Masukkan password")
            submit_login = st.button("Masuk Ke Sistem", use_container_width=True)
            
            if submit_login:
                login(username, password)
else:
    # Header Utama Aplikasi
    st.markdown("<div class='main-title'>🎓 Portal Pusat Data Mahasiswa</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Struktur Data OOP & Framework Pengurutan/Pencarian Algoritmik Terintegrasi</div>", unsafe_allow_html=True)
    
    # Kumpulan Metrik/Statistik Atas (KPI Dashboard)
    total_mhs = len(db.daftar_mahasiswa)
    avg_ipk = sum(m.ipk for m in db.daftar_mahasiswa) / total_mhs if total_mhs > 0 else 0.0
    cumlaude_count = sum(1 for m in db.daftar_mahasiswa if m.ipk >= 3.5)
    
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col1:
        st.metric(label="Total Mahasiswa Terdaftar", value=f"{total_mhs} Orang")
    with m_col2:
        st.metric(label="Rerata IPK Seluruh Jurusan", value=f"{avg_ipk:.2f}")
    with m_col3:
        st.metric(label="Mahasiswa Predikat Cumlaude (≥ 3.5)", value=f"{cumlaude_count} Orang")
        
    st.write("")
    
    # Navigasi Sidebar Modul
    st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135810.png", width=70)
    st.sidebar.markdown(f"**Sesi Login:** `Administrator` ")
    
    menu = st.sidebar.selectbox(
        "Navigasi Modul", 
        ["📋 Tampilkan Semua Data", "➕ Tambah Record Baru", "📝 Modifikasi / Hapus", "🔍 Fitur Pencarian Data", "📊 Laporan & Statistik"]
    )
    
    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 Keluar Sistem", use_container_width=True, type="secondary"):
        logout()

    # --- MEMBUAT BASE DATAFRAME UNTUK MODUL VIEW & STATISTIK ---
    df_data = []
    for idx, m in enumerate(db.daftar_mahasiswa):
        df_data.append({
            "No": idx + 1,
            "NIM": m.nim,
            "Nama Lengkap": m.nama,
            "Program Studi": m.jurusan,
            "IPK Aktif": m.ipk,
            "Entitas Objek": m.get_role()
        })
    df_global = pd.DataFrame(df_data)

    # --- MODULE 1: DISPLAY & ADVANCED TABLE VIEW ---
    if menu == "📋 Tampilkan Semua Data":
        st.subheader("Database Utama Mahasiswa")
        
        col_sort1, col_sort2 = st.columns(2)
        with col_sort1:
            if st.button("⚡ Urutkan NIM Ascending (Bubble Sort)", use_container_width=True):
                db.bubble_sort_by_nim()
                st.toast("Data Berhasil Diurutkan Berdasarkan NIM!", icon="✅")
                st.rerun()
        with col_sort2:
            if st.button("🔥 Urutkan IPK Tertinggi Descending (Insertion Sort)", use_container_width=True):
                db.insertion_sort_by_ipk()
                st.toast("Data Berhasil Diurutkan Berdasarkan IPK Teratas!", icon="✅")
                st.rerun()

        st.write("")
        if total_mhs == 0:
            st.info("Penyimpanan lokal kosong. Silakan isi data baru lewat menu Tambah.")
        else:
            st.dataframe(
                df_global,
                column_config={
                    "No": st.column_config.NumberColumn(width="small"),
                    "NIM": st.column_config.TextColumn(width="medium"),
                    "IPK Aktif": st.column_config.ProgressColumn(
                        "IPK Aktif",
                        format="%.2f",
                        min_value=0.0,
                        max_value=4.0,
                    ),
                },
                hide_index=True,
                use_container_width=True
            )

    # --- MODULE 2: ENHANCED ADD DATA FORM ---
    elif menu == "➕ Tambah Record Baru":
        st.subheader("Registrasi Mahasiswa Baru")
        
        with st.container(border=True):
            col_form1, col_form2 = st.columns(2)
            with col_form1:
                nim = st.text_input("Nomor Induk Mahasiswa (NIM)", placeholder="9 Digit Angka Unik")
                nama = st.text_input("Nama Lengkap", placeholder="Tanpa Angka/Simbol Khusus")
            with col_form2:
                jurusan = st.selectbox("Pilih Program Studi", ["Informatika", "Sistem Informasi", "Teknik Elektro", "Data Science"])
                ipk_str = st.text_input("Indeks Prestasi Awal (IPK)", placeholder="Rentang 0.00 - 4.00")
            
            st.markdown("---")
            submit = st.button("Simpan Data ke Database", use_container_width=True)
            
            if submit:
                try:
                    ipk = penanganan_validasi_input(nim, nama, ipk_str)
                    if any(m.nim == nim for m in db.daftar_mahasiswa):
                        raise Exception(f"Mahasiswa dengan NIM {nim} sudah ada di dalam sistem!")

                    mahasiswa_baru = Mahasiswa(nim, nama, jurusan, ipk)
                    db.tambah_mahasiswa(mahasiswa_baru)
                    st.success(f"Sukses Menambahkan {nama} ke Sistem File I/O.")
                    st.rerun()
                except Exception as e:
                    st.error(f"Gagal Menyimpan Data: {e}")

    # --- MODULE 3: MODIFIKASI DATA (EDIT/DELETE CARD) ---
    elif menu == "📝 Modifikasi / Hapus":
        st.subheader("Pengubahan dan Penghapusan Data")
        
        if total_mhs == 0:
            st.info("Tidak ada data mahasiswa yang dapat diubah.")
        else:
            opsi_mhs = [f"{m.nim} - {m.nama}" for m in db.daftar_mahasiswa]
            pilihan = st.selectbox("Cari dan Pilih Target Mahasiswa", opsi_mhs)
            
            idx_pilihan = opsi_mhs.index(pilihan)
            mhs_terpilih = db.daftar_mahasiswa[idx_pilihan]
            
            st.write("")
            col_ed1, col_ed2 = st.columns([1.5, 1])
            
            with col_ed1:
                with st.container(border=True):
                    st.markdown("#### ✏️ Formulir Pembaruan Data")
                    st.text_input("NIM Terkunci", value=mhs_terpilih.nim, disabled=True)
                    nama_baru = st.text_input("Ubah Nama", value=mhs_terpilih.nama)
                    jurusan_baru = st.selectbox("Sesuaikan Jurusan", ["Informatika", "Sistem Informasi", "Teknik Elektro", "Data Science"], index=["Informatika", "Sistem Informasi", "Teknik Elektro", "Data Science"].index(mhs_terpilih.jurusan))
                    ipk_baru_str = st.text_input("Sesuaikan IPK", value=str(mhs_terpilih.ipk))
                    
                    if st.button("Perbarui Record", use_container_width=True):
                        try:
                            ipk_baru = penanganan_validasi_input(mhs_terpilih.nim, nama_baru, ipk_baru_str)
                            db.ubah_mahasiswa(idx_pilihan, nama_baru, jurusan_baru, ipk_baru)
                            st.success("Data Mahasiswa Berhasil Diperbarui!")
                            st.rerun()
                        except Exception as e:
                            st.error(f"Kesalahan Memperbarui: {e}")
                            
            with col_ed2:
                with st.container(border=True):
                    st.markdown("#### 🗑️ Penghapusan Record")
                    st.error("Perhatian! Menghapus data akan menghapusnya secara permanen dari file teks.")
                    st.write(f"Nama: **{mhs_terpilih.nama}**")
                    st.write(f"NIM:  `{mhs_terpilih.nim}`")
                    
                    if st.button("Hapus Permanen", use_container_width=True, type="primary"):
                        try:
                            nama_terhapus = mhs_terpilih.nama
                            db.hapus_mahasiswa(idx_pilihan)
                            st.success(f"Data {nama_terhapus} dibersihkan.")
                            st.rerun()
                        except Exception as e:
                            st.error(f"Gagal menghapus: {e}")

    # --- MODULE 4: ALGORITHMIC SEARCH ENGINE ---
    elif menu == "🔍 Fitur Pencarian Data":
        st.subheader("Mesin Pencarian Data Terpadu")
        
        with st.container(border=True):
            metode_cari = st.radio(
                "Pilih Metode Algoritma", 
                ["Linear Search (Pencarian Parsial Berdasarkan Nama)", r"Binary Search (Pencarian Eksak Berdasarkan NIM - Kompleksitas $O(\log n)$)"]
            )
            keyword = st.text_input("Masukkan Kata Kunci Pencarian", placeholder="Ketik nama atau NIM target di sini...")
            btn_cari = st.button("Eksekusi Pencarian", use_container_width=True)
        
        if btn_cari:
            hasil = []
            if "Linear" in metode_cari:
                hasil = db.linear_search_by_nama(keyword)
            else:
                hasil = db.binary_search_by_nim(keyword.strip())
                
            if hasil:
                st.success(f"Mesin pencari menemukan {len(hasil)} hasil yang cocok:")
                data_tabel_cari = []
                for idx, m in hasil:
                    data_tabel_cari.append({
                        "Indeks Memori": idx,
                        "NIM": m.nim,
                        "Nama Mahasiswa": m.nama,
                        "Program Studi": m.jurusan,
                        "IPK Kumulatif": m.ipk
                    })
                st.dataframe(pd.DataFrame(data_tabel_cari), hide_index=True, use_container_width=True)
            else:
                st.error("Data Tidak Ditemukan! Pastikan kata kunci pencarian dimasukkan dengan benar.")

    # --- MENU BARU: MODULE 5: LAPORAN & STATISTIK ---
    elif menu == "📊 Laporan & Statistik":
        st.subheader("Analisis Statistik & Ekspor Laporan")
        
        if total_mhs == 0:
            st.info("Belum ada data statistik yang bisa diolah.")
        else:
            # --- SUB-BAGIAN 1: STATISTIK PER PROGRAM STUDI ---
            st.markdown("### 🏬 Ringkasan Data per Program Studi")
            
            # Melakukan agregasi Group By menggunakan pandas DataFrame
            df_prodi = df_global.groupby("Program Studi").agg(
                Total_Mahasiswa=("Nama Lengkap", "count"),
                Rata_Rata_IPK=("IPK Aktif", "mean")
            ).reset_index()
            
            st.dataframe(
                df_prodi,
                column_config={
                    "Total_Mahasiswa": st.column_config.NumberColumn("Jumlah Mahasiswa", format="%d orang"),
                    "Rata_Rata_IPK": st.column_config.NumberColumn("Rerata IPK Prodi", format="%.2f ⭐️")
                },
                hide_index=True,
                use_container_width=True
            )
            
            st.write("")
            col_rep1, col_rep2 = st.columns(2)
            
            # --- SUB-BAGIAN 2: GRAFIK DISTRIBUSI IPK ---
            with col_rep1:
                st.markdown("### 📈 Grafik Distribusi Klasifikasi IPK")
                
                # Pengelompokan data IPK ke dalam kategori tertentu
                def kategorikan_ipk(ipk):
                    if ipk < 3.00: return "IPK < 3.00 (Kurang)"
                    elif 3.00 <= ipk < 3.50: return "3.00 - 3.49 (Memuaskan)"
                    else: return "≥ 3.50 (Cumlaude)"
                
                df_global["Klasifikasi IPK"] = df_global["IPK Aktif"].apply(kategorikan_ipk)
                df_chart = df_global["Klasifikasi IPK"].value_counts().reset_index()
                df_chart.columns = ["Klasifikasi IPK", "Jumlah Mahasiswa"]
                
                # Menampilkan chart batang bawaan Streamlit yang rapi
                st.bar_chart(df_chart.set_index("Klasifikasi IPK"), color="#1E3A8A")
                
            # --- SUB-BAGIAN 3: DOWNLOAD LAPORAN CSV/EXCEL ---
            with col_rep2:
                st.markdown("### 📥 Cetak / Unduh Dokumen Laporan")
                with st.container(border=True):
                    st.write("Kamu dapat mengunduh seluruh database mahasiswa aktif yang tersimpan di sistem file ke dalam bentuk format lembar kerja spreadsheet (.CSV).")
                    st.write(f"File mencakup: **{total_mhs} baris data** terstruktur.")
                    
                    # Konversi DataFrame ke format CSV string untuk siap didownload
                    csv_data = df_global[["NIM", "Nama Lengkap", "Program Studi", "IPK Aktif"]].to_csv(index=False).encode('utf-8')
                    
                    st.download_button(
                        label="💾 Download File CSV Laporan",
                        data=csv_data,
                        file_name="Laporan_Data_Mahasiswa.csv",
                        mime="text/csv",
                        use_container_width=True
                    )