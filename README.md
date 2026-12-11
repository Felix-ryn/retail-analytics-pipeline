# End-to-End Retail Analytics Data Pipeline

**Final Project — Praktikum Data Processing Workflow**

Proyek ini membangun pipeline pengolahan data retail secara end-to-end untuk mengubah data transaksi mentah menjadi informasi analitik yang dapat digunakan dalam memahami perilaku pelanggan, mengevaluasi penjualan, dan melakukan segmentasi pelanggan.

---

## 1. Latar Belakang dan Permasalahan

Bisnis retail menghasilkan data transaksi dalam jumlah besar dengan struktur dan kualitas yang beragam. Data mentah tidak selalu dapat langsung digunakan untuk analisis karena dapat mengandung nilai kosong, duplikasi, transaksi pembatalan, serta nilai transaksi yang tidak valid.

Permasalahan tersebut dapat menyebabkan hasil analisis penjualan dan segmentasi pelanggan menjadi kurang akurat.

Oleh karena itu, proyek ini membangun sebuah **End-to-End Retail Analytics Data Pipeline** yang mencakup proses:

1. Mengambil data transaksi dari sumber dataset.
2. Melakukan validasi kualitas data.
3. Membersihkan dan mentransformasikan data.
4. Menyimpan data dalam format Parquet.
5. Membangun data warehouse menggunakan DuckDB.
6. Melakukan analisis RFM dan segmentasi pelanggan menggunakan K-Means.
7. Menghasilkan laporan analitik dan dashboard.
8. Mengotomatisasi proses menggunakan Apache Airflow.
9. Melakukan pengujian dan integrasi CI/CD.

**Tujuan proyek:**
- Mengimplementasikan proses data engineering secara terstruktur.
- Menghasilkan dataset yang bersih dan siap dianalisis.
- Membangun data warehouse untuk kebutuhan analitik retail.
- Mengidentifikasi karakteristik dan perilaku pelanggan.
- Mengotomatisasi pipeline agar dapat dijalankan secara konsisten.

## 2. Dataset

### UCI Online Retail Dataset

Dataset yang digunakan adalah **Online Retail Dataset** dari UCI Machine Learning Repository.

- **Sumber:** UCI Machine Learning Repository
- **Nama dataset:** Online Retail
- **DOI:** `10.24432/C5BW33`
- **Periode data:** 1 Desember 2010 – 9 Desember 2011
- **Jenis data:** Transaksi penjualan retail
- **Format sumber:** Excel
- **Format pengolahan:** Parquet

Sumber dataset: https://archive.ics.uci.edu/dataset/352/online+retail

### Skema Dataset

| Kolom | Deskripsi |
|---|---|
| InvoiceNo | Nomor invoice transaksi |
| StockCode | Kode produk |
| Description | Deskripsi produk |
| Quantity | Jumlah produk yang dibeli |
| InvoiceDate | Tanggal dan waktu transaksi |
| UnitPrice | Harga satuan produk |
| CustomerID | Identitas pelanggan |
| Country | Negara pelanggan |

### Dokumentasi dan Kualitas Data

Data diproses melalui beberapa aturan validasi:

- Memastikan seluruh kolom wajib tersedia.
- Mengidentifikasi transaksi pembatalan.
- Menangani nilai CustomerID yang kosong.
- Memeriksa Quantity dan UnitPrice yang tidak valid.
- Memeriksa format InvoiceDate.
- Menangani StockCode dan Description yang kosong.
- Menghapus data duplikat.
- Memisahkan baris yang tidak memenuhi aturan kualitas ke dalam data quarantine.

Data mentah, data hasil pembersihan, dan data yang ditolak disimpan secara terpisah agar proses pengolahan dapat ditelusuri.

## 3. Arsitektur Sistem

Pipeline menggunakan pendekatan batch processing dengan komponen ingestion, data validation, transformation, data warehouse, analytics, dan orchestration.

### Diagram Arsitektur

```mermaid
flowchart TD
    A["UCI Online Retail Dataset"]
    B["Data Ingestion"]
    C["Raw Data - Parquet"]
    D["Data Validation"]
    E["Data Cleaning & Transformation"]
    F["Processed Data - Parquet"]
    G["DuckDB Data Warehouse"]
    H["RFM Analysis"]
    I["K-Means Clustering"]
    J["Analytics & Reports"]
    K["Streamlit Dashboard"]

    L["Apache Airflow"]
    M["Docker Compose"]
    N["Pytest"]
    O["GitHub Actions CI/CD"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> Q["Quarantine Data"]
    F --> G
    G --> H
    H --> I
    I --> J
    G --> J
    J --> K

    L -. "Orchestration" .-> B
    L -. "Orchestration" .-> D
    L -. "Orchestration" .-> E
    L -. "Orchestration" .-> G
    L -. "Orchestration" .-> H
    L -. "Orchestration" .-> J

    M -. "Containerization" .-> L
    N -. "Automated Testing" .-> O
    O -. "CI/CD Workflow" .-> M
```

### Penjelasan Komponen

| Komponen | Fungsi |
|---|---|
| UCI Online Retail | Sumber data transaksi |
| Data Ingestion | Mengambil dan menyimpan data mentah |
| Parquet | Format penyimpanan data kolumnar |
| Data Validation | Memastikan data memenuhi aturan kualitas |
| Data Transformation | Membersihkan dan menyiapkan data |
| Quarantine | Menyimpan data yang tidak lolos validasi |
| DuckDB | Database analitik dan data warehouse |
| RFM Analysis | Mengukur Recency, Frequency, dan Monetary |
| K-Means | Mengelompokkan pelanggan berdasarkan karakteristik RFM |
| Streamlit | Menampilkan hasil analisis melalui dashboard |
| Apache Airflow | Mengatur urutan dan jadwal eksekusi pipeline |
| Docker Compose | Menjalankan komponen dalam container |
| Pytest | Menjalankan pengujian otomatis |
| GitHub Actions | Menjalankan workflow CI/CD |

## 4. Data Flow

Alur data dimulai dari pengambilan dataset hingga menghasilkan informasi analitik.

### Diagram Data Flow

```mermaid
flowchart TD
    A["Dataset Online Retail"]
    B["Extract / Ingestion"]
    C["Raw Parquet"]
    D{"Data Validation"}
    E["Data Cleaning"]
    F["Clean Parquet"]
    G["Rejected Rows"]
    H["Data Warehouse"]
    I["RFM Feature Engineering"]
    J["K-Means Clustering"]
    K["Customer Segments"]
    L["Reports"]
    M["Dashboard"]

    A --> B
    B --> C
    C --> D
    D -->|"Valid"| E
    D -->|"Invalid"| G
    E --> F
    F --> H
    H --> I
    I --> J
    J --> K
    K --> L
    H --> L
    L --> M
```

### Tahapan Data Flow

1. **Extraction:** Mengambil dataset Online Retail dari UCI.
2. **Ingestion:** Menyimpan data hasil pengambilan ke format Parquet.
3. **Validation:** Memeriksa kelengkapan kolom, tipe data, nilai kosong, dan aturan kualitas.
4. **Cleaning:** Membersihkan data transaksi dan memisahkan baris yang tidak valid.
5. **Transformation:** Menyiapkan struktur data untuk kebutuhan analitik.
6. **Data Warehouse:** Menyimpan data terstruktur ke DuckDB.
7. **Feature Engineering:** Menghitung metrik RFM pelanggan.
8. **Modeling:** Menggunakan K-Means untuk mengelompokkan pelanggan.
9. **Analytics:** Menghasilkan ringkasan dan laporan analitik.
10. **Visualization:** Menampilkan hasil melalui dashboard Streamlit.

## 5. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Pandas | Manipulasi dan pengolahan data |
| PyArrow | Membaca dan menulis Parquet |
| Parquet | Penyimpanan data kolumnar |
| DuckDB | Data warehouse dan analytical query |
| Scikit-learn | K-Means clustering |
| Apache Airflow | Orkestrasi workflow |
| PostgreSQL | Metadata dan database pendukung Airflow |
| Streamlit | Dashboard analitik |
| Plotly | Visualisasi data |
| Pytest | Unit test dan data quality test |
| Docker | Containerization |
| Docker Compose | Pengelolaan beberapa service |
| GitHub Actions | Continuous Integration dan Continuous Deployment |

## 6. Struktur Direktori Proyek

Struktur utama repository:

```text
final-project-retail/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── dags/
│   └── retail_pipeline.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── quarantine/
│   ├── warehouse/
│   └── sample/
│
├── docs/
│   ├── architecture.md
│   └── data_dictionary.md
│
├── reports/
│   └── generated/
│
├── sql/
│
├── src/
│   ├── ingestion/
│   ├── validation/
│   ├── transformation/
│   ├── modeling/
│   └── analytics/
│
├── tests/
│   ├── unit/
│   ├── data_quality/
│   └── dags/
│
├── notebooks/
│
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
└── README.md
```

## 7. Instalasi dan Persiapan

### Prasyarat

Pastikan perangkat telah memiliki:

- Python 3.14 untuk lingkungan pengembangan lokal.
- Git.
- Docker Desktop dengan WSL 2.
- Visual Studio Code (opsional).

Catatan: Dockerfile Airflow menggunakan image `apache/airflow:2.10.4-python3.11`, sehingga lingkungan Python di dalam container Airflow terpisah dari Python lokal.

### 7.1 Clone Repository

```bash
git clone https://github.com/Felix-ryn/final-project-retail.git
cd final-project-retail
```

### 7.2 Membuat Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Untuk Windows PowerShell:

```powershell
py -3.14 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 7.3 Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 7.4 Install Dependencies

```bash
pip install -r requirements.txt
```

Pastikan instalasi dependency selesai tanpa error.

### 7.5 Konfigurasi Environment

Linux / WSL:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Sesuaikan variabel environment jika diperlukan.

## 8. Cara Menjalankan Pipeline

Pipeline dapat dijalankan secara bertahap untuk memudahkan pemeriksaan setiap proses.

### 8.1 Menjalankan Data Ingestion

```bash
python -m src.ingestion.ingest
```

Output yang diharapkan:

```text
data/
└── raw/
    ├── online_retail.parquet
    └── metadata.json
```

### 8.2 Menjalankan Data Validation

```bash
python -m src.validation.validate
```

Proses ini memeriksa kolom wajib, tipe data, nilai kosong, transaksi tidak valid, dan duplikasi.

### 8.3 Menjalankan Data Transformation

```bash
python -m src.transformation.transform
```

Output yang diharapkan:

```text
data/
├── processed/
│   └── sales_clean.parquet
└── quarantine/
    └── rejected_rows.parquet
```

### 8.4 Menjalankan Data Warehouse

Jalankan modul pembentukan warehouse sesuai implementasi pada direktori `src` dan query SQL di direktori `sql`.

Database DuckDB disimpan pada:

```text
data/warehouse/retail.duckdb
```

### 8.5 Menjalankan Customer Segmentation

Proses modeling menggunakan pendekatan RFM:

- **Recency:** Jarak waktu sejak transaksi terakhir pelanggan.
- **Frequency:** Jumlah transaksi pelanggan.
- **Monetary:** Total nilai pembelian pelanggan.

Selanjutnya, algoritma K-Means digunakan untuk membentuk kelompok pelanggan berdasarkan karakteristik RFM.

### 8.6 Menjalankan Analytics dan Reports

```bash
python -m src.analytics.create_reports
```

Hasil laporan disimpan pada:

```text
reports/generated/
```

### 8.7 Menjalankan Dashboard

```bash
streamlit run app.py
```

Buka alamat berikut melalui browser:

```text
http://localhost:8501
```

## 9. Menjalankan Workflow dengan Apache Airflow

Apache Airflow digunakan untuk mengatur eksekusi pipeline secara otomatis melalui DAG.

### 9.1 Build Docker Image

```bash
docker compose build
```

### 9.2 Inisialisasi Airflow

```bash
docker compose up airflow-init
```

### 9.3 Menjalankan Services

```bash
docker compose up -d
```

Periksa status container:

```bash
docker compose ps
```

### 9.4 Membuka Airflow

Akses:

```text
http://localhost:8080
```

Gunakan akun Airflow sesuai konfigurasi inisialisasi.

DAG mengatur tahapan workflow berikut:

1. `ingest_data`
2. `validate_and_clean`
3. `build_star_schema`
4. `customer_segmentation`
5. `generate_analytics`

Urutan eksekusi dan status setiap task dapat diperiksa melalui Airflow UI.

### 9.5 Menghentikan Services

```bash
docker compose down
```

Untuk menghapus container beserta volume database:

```bash
docker compose down -v
```

Perintah kedua menghapus volume persisten PostgreSQL, sehingga gunakan dengan hati-hati.

## 10. Testing dan Data Quality

Pengujian dilakukan menggunakan Pytest untuk memastikan fungsi pipeline berjalan sesuai aturan yang ditentukan.

### Menjalankan Seluruh Pengujian

```bash
python -m pytest -v
```

### Menjalankan Pengujian Berdasarkan Kategori

Unit test:

```bash
python -m pytest tests/unit -v
```

Data quality test:

```bash
python -m pytest tests/data_quality -v
```

DAG test:

```bash
python -m pytest tests/dags -v
```

Pengujian mencakup:

- Validasi struktur kolom.
- Pemeriksaan nilai kosong.
- Pemeriksaan nilai Quantity dan UnitPrice.
- Pemeriksaan data duplikat.
- Pemeriksaan hasil transformasi.
- Pengujian fungsi analitik.
- Pemeriksaan struktur dan konfigurasi DAG.

Hasil pengujian dapat disimpan menggunakan:

```bash
python -m pytest -v --junitxml=reports/pytest-results.xml
```

## 11. CI/CD dan Deployment

GitHub Actions digunakan untuk mengotomatisasi pemeriksaan kode dan proses deployment.

Alur CI/CD:

1. Developer melakukan perubahan kode.
2. Perubahan di-push ke repository GitHub.
3. GitHub Actions menjalankan workflow.
4. Dependency diinstal.
5. Pemeriksaan kualitas kode dilakukan.
6. Unit test dan data quality test dijalankan.
7. Jika validasi berhasil, proses deployment dijalankan sesuai konfigurasi workflow.

Contoh tahapan CI/CD:

```mermaid
flowchart TD
    A["Developer Push Code"]
    B["GitHub Repository"]
    C["GitHub Actions"]
    D["Install Dependencies"]
    E["Code Quality Check"]
    F["Run Pytest"]
    G{"Tests Passed?"}
    H["Deployment"]
    I["Pipeline Ready"]
    J["Workflow Failed"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G -->|"Yes"| H
    H --> I
    G -->|"No"| J
```

Konfigurasi workflow berada pada:

```text
.github/workflows/ci-cd.yml
```

Status eksekusi CI/CD dapat diperiksa melalui tab **Actions** pada repository GitHub.

## 12. Monitoring dan Failure Handling

Monitoring dilakukan untuk mengamati status eksekusi pipeline melalui Apache Airflow.

Hal-hal yang dipantau meliputi:

- Status setiap task.
- Durasi eksekusi task.
- Log proses ingestion dan transformasi.
- Kegagalan proses validasi.
- Kegagalan koneksi database.
- Kegagalan proses modeling dan analytics.

Jika suatu task mengalami kegagalan, log Airflow digunakan untuk mengidentifikasi penyebabnya. Task dapat diperbaiki dan dijalankan ulang setelah masalah diselesaikan.

Data yang tidak memenuhi aturan validasi dipisahkan ke direktori `data/quarantine/` agar tidak tercampur dengan data yang digunakan dalam analisis.

## 13. Hasil dan Output Analitik

Pipeline dirancang menghasilkan beberapa output analitik:

| Output | Deskripsi |
|---|---|
| Clean Dataset | Data transaksi yang telah dibersihkan |
| Quarantine Dataset | Data yang tidak memenuhi aturan kualitas |
| Data Warehouse | Data terstruktur dalam DuckDB |
| RFM Dataset | Nilai Recency, Frequency, dan Monetary pelanggan |
| Customer Segmentation | Hasil pengelompokan pelanggan dengan K-Means |
| Analytics Reports | Ringkasan hasil analisis retail |
| Dashboard | Visualisasi hasil analisis |

### Ringkasan Hasil

Isi bagian berikut menggunakan hasil eksekusi aktual:

| Indikator | Hasil |
|---|---|
| Jumlah data awal | [Isi jumlah baris aktual] |
| Jumlah data bersih | [Isi jumlah baris aktual] |
| Jumlah data quarantine | [Isi jumlah baris aktual] |
| Jumlah pelanggan dianalisis | [Isi jumlah aktual] |
| Jumlah cluster K-Means | [Isi jumlah cluster] |
| Hasil unit test | [Passed / Failed] |
| Hasil data quality test | [Passed / Failed] |
| Hasil DAG Airflow | [Success / Failed] |
| Hasil CI/CD | [Success / Failed] |

### Insight Analitik

Hasil analisis dapat digunakan untuk:

- Mengidentifikasi pelanggan dengan nilai transaksi tinggi.
- Mengetahui pelanggan yang aktif maupun yang sudah lama tidak bertransaksi.
- Mengelompokkan pelanggan berdasarkan frekuensi dan nilai pembelian.
- Mendukung strategi pemasaran berdasarkan karakteristik setiap segmen pelanggan.
- Membantu pengambilan keputusan berdasarkan data transaksi.

Nilai metrik, jumlah cluster, dan insight spesifik perlu diisi berdasarkan output aktual dari pipeline.

## 14. Keterbatasan Proyek

Beberapa keterbatasan yang perlu diperhatikan:

1. Dataset hanya mencakup transaksi pada periode tertentu sehingga belum tentu menggambarkan kondisi retail saat ini.
2. Data pelanggan yang tidak memiliki CustomerID tidak dapat digunakan secara langsung dalam analisis RFM pelanggan.
3. Hasil K-Means dipengaruhi oleh proses preprocessing, scaling, dan pemilihan jumlah cluster.
4. Analisis hanya menggunakan variabel yang tersedia dalam dataset.
5. Hasil analisis merupakan gambaran berdasarkan data historis dan bukan jaminan perilaku pembelian pelanggan pada masa mendatang.

## 15. Rekomendasi Pengembangan

Pengembangan selanjutnya dapat dilakukan melalui:

- Penambahan data transaksi dari periode yang lebih baru.
- Pengembangan sistem incremental data ingestion.
- Penambahan monitoring kualitas data secara otomatis.
- Evaluasi jumlah cluster menggunakan Silhouette Score dan metode evaluasi lainnya.
- Pengembangan dashboard dengan filter waktu, negara, dan segmen pelanggan.
- Penambahan notifikasi ketika pipeline mengalami kegagalan.
- Pengembangan pipeline menuju deployment pada server atau cloud.

## 16. Dokumentasi dan Referensi

- UCI Machine Learning Repository — Online Retail Dataset: https://archive.ics.uci.edu/dataset/352/online+retail
- Pandas Documentation: https://pandas.pydata.org/docs/
- DuckDB Documentation: https://duckdb.org/docs/
- Apache Airflow Documentation: https://airflow.apache.org/docs/
- Scikit-learn Documentation: https://scikit-learn.org/stable/
- Streamlit Documentation: https://docs.streamlit.io/
- Docker Documentation: https://docs.docker.com/
- Pytest Documentation: https://docs.pytest.org/

---

**Project:** End-to-End Retail Analytics Data Pipeline  
**Mata Kuliah:** Praktikum Data Processing Workflow  
**Repository:** `Felix-ryn/final-project-retail`

