# Laporan Praktikum & Jawaban Pertanyaan — AI Agent Memory Stream

**Nama Mahasiswa:** Muhamad Yasir Noval  
**NIM:** 2350081004  
**Kelas:** A  
**Mata Kuliah:** AI Agent  
**Pertemuan:** 05 — Arsitektur Memori AI Agent (Memory Stream Asisten Akademik)  
**File Kode Sumber:** [`demo_memori_agen.py`](file:///H:/Documents/materi-pembelajaran/python/kuliah/AIAgent/pertemuan5/Pert-5/demo_memori_agen.py)  
**Panduan Acuan:** [`Manual_Praktikum_Demo_Memori_AI_Agent.docx`](file:///H:/Documents/materi-pembelajaran/python/kuliah/AIAgent/pertemuan5/Pert-5/Manual_Praktikum_Demo_Memori_AI_Agent.docx)  

---

## Ringkasan Konsep Dasar Praktikum

Pada praktikum Pertemuan 05 ini, disimulasikan mekanisme **Memory Stream** untuk asisten akademik berdasarkan karya seminal Generative Agents (*Park et al.*). Sistem retrieval memori menentukan skor relevansi memori melalui perpaduan tiga komponen:
1. **Recency (\(r\)):** Kebaruan memori, dihitung dengan rumus eksponensial:
   $$\text{recency} = 0.995^{\text{hours\_since\_access}}$$
   Semakin baru suatu memori diakses (\(\text{hours\_since\_access}\) kecil), nilai recency mendekati 1.0.
2. **Importance (\(i\)):** Tingkat kepentingan intrinsik suatu memori dalam skala 0.0 sampai 1.0.
3. **Relevance (\(rel\)):** Kesesuaian memori terhadap konteks pertanyaan/tugas saat ini (skala 0.0 sampai 1.0). Pada simulasi ini, relevansi diarahkan untuk pertanyaan:  
   *"Apa yang harus saya siapkan untuk bimbingan skripsi?"*
4. **Skor Gabungan (Score):**
   $$\text{score} = \alpha_{\text{rec}} \cdot \text{recency} + \alpha_{\text{imp}} \cdot \text{importance} + \alpha_{\text{rel}} \cdot \text{relevance}$$

---

## Jawaban Pertanyaan Evaluasi Praktikum

### Soal 1
> **Jalankan program dengan bobot \(\alpha_{\text{rec}}=1\), \(\alpha_{\text{imp}}=1\), \(\alpha_{\text{rel}}=1\). Catat urutan tiga memori teratas.**

#### A. Eksekusi Program
Perintah yang dijalankan pada terminal PowerShell:
```powershell
py .\demo_memori_agen.py
```
*(Secara default program menggunakan bobot baseline: \(\alpha_{\text{rec}}=1.0\), \(\alpha_{\text{imp}}=1.0\), \(\alpha_{\text{rel}}=1.0\))*

#### B. Data Hasil Retrieval Keseluruhan
| ID | Recency | Importance | Relevance | Skor Total | Isi Memori |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | 0.697 | 0.88 | 1.00 | **2.577** | Dosen pembimbing meminta revisi Bab 3 skripsi sebelum Jumat |
| **2** | 0.887 | 1.00 | 0.00 | **1.887** | Diterima magang di startup AI mulai bulan depan |
| **4** | 0.786 | 0.25 | 0.00 | **1.036** | Mengerjakan tugas praktikum pemrograman web |
| **3** | 1.000 | 0.00 | 0.00 | **1.000** | Membeli kopi susu di kantin |
| **5** | 0.548 | 0.38 | 0.00 | **0.928** | Kuliah AI Agent membahas memori agen dan RAG |
| **6** | 0.367 | 0.00 | 0.00 | **0.367** | Sarapan nasi uduk di kantin kampus |

#### C. Catatan Urutan Tiga Memori Teratas (Top-3)
1. **Peringkat 1 — ID 1 (Skor: 2.577):**  
   *"Dosen pembimbing meminta revisi Bab 3 skripsi sebelum Jumat"*  
   *(Recency: 0.697, Importance: 0.88, Relevance: 1.00)*
2. **Peringkat 2 — ID 2 (Skor: 1.887):**  
   *"Diterima magang di startup AI mulai bulan depan"*  
   *(Recency: 0.887, Importance: 1.00, Relevance: 0.00)*
3. **Peringkat 3 — ID 4 (Skor: 1.036):**  
   *"Mengerjakan tugas praktikum pemrograman web"*  
   *(Recency: 0.786, Importance: 0.25, Relevance: 0.00)*

---

### Soal 2
> **Ubah bobot menjadi \(\alpha_{\text{rec}}=0.5\), \(\alpha_{\text{imp}}=1\), \(\alpha_{\text{rel}}=2\). Apa perubahan urutan top-3?**

#### A. Eksekusi Program
Perintah yang dijalankan pada terminal PowerShell:
```powershell
py demo_memori_agen.py --alpha-rec 0.5 --alpha-imp 1 --alpha-rel 2
```

#### B. Hasil Perhitungan dan Retrieval
Perhitungan skor baru:
$$\text{score} = 0.5 \cdot \text{recency} + 1.0 \cdot \text{importance} + 2.0 \cdot \text{relevance}$$

| ID | Recency (\(\times 0.5\)) | Importance (\(\times 1.0\)) | Relevance (\(\times 2.0\)) | Skor Baru | Perubahan Skor |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | 0.3485 | 0.88 | 2.00 | **3.229** | Naik (+0.652) |
| **2** | 0.4435 | 1.00 | 0.00 | **1.443** | Turun (-0.444) |
| **5** | 0.2740 | 0.38 | 0.00 | **0.654** | Turun (-0.274) |
| **4** | 0.3930 | 0.25 | 0.00 | **0.643** | Turun (-0.393) |
| **3** | 0.5000 | 0.00 | 0.00 | **0.500** | Turun (-0.500) |
| **6** | 0.1835 | 0.00 | 0.00 | **0.183** | Turun (-0.184) |

Urutan Tiga Memori Teratas (Top-3):
1. **ID 1 (Skor: 3.229):** *"Dosen pembimbing meminta revisi Bab 3 skripsi sebelum Jumat"*
2. **ID 2 (Skor: 1.443):** *"Diterima magang di startup AI mulai bulan depan"*
3. **ID 5 (Skor: 0.654):** *"Kuliah AI Agent membahas memori agen dan RAG"*

#### C. Analisis Perubahan
1. **Peningkatan Dominasi ID 1:**  
   Skor memori ID 1 melonjak signifikan dari **2.577** menjadi **3.229** karena bobot relevansi digandakan (\(\alpha_{\text{rel}} = 2.0\)). Memori yang langsung menjawab pertanyaan terkait skripsi semakin diutamakan di puncak daftar.
2. **Pergeseran Posisi ke-3 (ID 4 digantikan oleh ID 5):**  
   Pada konfigurasi baseline, posisi ke-3 dipegang oleh ID 4 (tugas pemrograman web) karena tertolong oleh nilai recency yang cukup tinggi (0.786). Namun, ketika pengaruh recency dipotong separuh (\(\alpha_{\text{rec}} = 0.5\)), keunggulan recency ID 4 merosot. Sebaliknya, **ID 5** yang memiliki tingkat kepentingan lebih tinggi (\(\text{importance} = 0.38\) vs \(0.25\) milik ID 4) berhasil menyalip posisi ID 4 dengan skor **0.654** berbanding **0.643**.

---

### Soal 3
> **Bandingkan dengan \(\alpha_{\text{rec}}=2\), \(\alpha_{\text{imp}}=1\), \(\alpha_{\text{rel}}=0.5\). Memori seperti apa yang sekarang lebih diutamakan?**

#### A. Eksekusi dan Perhitungan
Eksperimen ini dijalankan melalui menu interaktif (Pilihan 3) atau argumen CLI:
```powershell
py demo_memori_agen.py --alpha-rec 2 --alpha-imp 1 --alpha-rel 0.5
```

Perhitungan skor:
$$\text{score} = 2.0 \cdot \text{recency} + 1.0 \cdot \text{importance} + 0.5 \cdot \text{relevance}$$

| ID | Recency (\(\times 2.0\)) | Importance (\(\times 1.0\)) | Relevance (\(\times 0.5\)) | Skor Baru | Urutan Baru |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | 1.394 | 0.88 | 0.50 | **2.774** | Top 1 |
| **2** | 1.774 | 1.00 | 0.00 | **2.773** | Top 2 |
| **3** | 2.000 | 0.00 | 0.00 | **2.000** | **Top 3 (Naik drastis)** |
| **4** | 1.572 | 0.25 | 0.00 | 1.822 | Posisi 4 |
| **5** | 1.096 | 0.38 | 0.00 | 1.476 | Posisi 5 |
| **6** | 0.734 | 0.00 | 0.00 | 0.734 | Posisi 6 |

Urutan Tiga Memori Teratas (Top-3):
1. **ID 1 (Skor: 2.774):** *"Dosen pembimbing meminta revisi Bab 3 skripsi sebelum Jumat"*
2. **ID 2 (Skor: 2.773):** *"Diterima magang di startup AI mulai bulan depan"*
3. **ID 3 (Skor: 2.000):** *"Membeli kopi susu di kantin"*

#### B. Kesimpulan Memori yang Diutamakan
- **Memori yang baru saja terjadi / baru diakses (Recency Tinggi)** menjadi prioritas utama sistem.
- **Fenomena Kritis:** Memori **ID 3 ("Membeli kopi susu di kantin")** yang terjadi 0 jam lalu (\(\text{recency} = 1.000\)) melonjak masuk ke **Top-3 dengan skor 2.000**. Padahal ID 3 memiliki \(\text{importance} = 0.0\) dan \(\text{relevance} = 0.0\) (aktivitas sepele yang sama sekali tidak relevan dengan pertanyaan skripsi).
- Pengaruh relevansi menjadi sangat lemah (\(\alpha_{\text{rel}} = 0.5\)), sehingga skor ID 1 (yang sangat relevan) hampir tersusul oleh ID 2 (2.774 vs 2.773). Konfigurasi ini berbahaya jika diterapkan pada asisten akademik karena agen akan mudah terdistraksi oleh kejadian sepele yang baru saja terjadi.

---

### Soal 4
> **Tambahkan satu memori baru yang relevan dengan skripsi. Amati posisinya dalam hasil retrieval.**

#### A. Simulasi Penambahan Memori (Melalui Menu Pilihan 4)
Pada menu interaktif (`py demo_memori_agen.py --menu`), dipilih opsi `4. Tambahkan memori`:
- **Isi memori:** `"Menyiapkan draf Bab 4 dan instrumen kuesioner skripsi"`
- **Jam sejak terakhir diakses:** `2` jam
- **Importance (0–1):** `0.90` (sangat penting bagi kelulusan)
- **Relevance (0–1):** `1.00` (sangat relevan dengan konteks bimbingan skripsi)

#### B. Perhitungan Skor Memori Baru (ID 7)
- Nilai Recency:
  $$\text{recency} = 0.995^2 \approx 0.990025$$
- Pada bobot baseline (\(\alpha_{\text{rec}}=1, \alpha_{\text{imp}}=1, \alpha_{\text{rel}}=1\)):
  $$\text{skor} = 1.0(0.990) + 1.0(0.90) + 1.0(1.00) = \mathbf{2.890}$$

#### C. Pengamatan Posisi Retrieval
Tabel perbandingan setelah ID 7 ditambahkan:
| ID | Recency | Importance | Relevance | Skor | Posisi |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **7 (Baru)** | **0.990** | **0.90** | **1.00** | **2.890** | **Peringkat 1 (Top-1)** |
| 1 | 0.697 | 0.88 | 1.00 | 2.577 | Peringkat 2 |
| 2 | 0.887 | 1.00 | 0.00 | 1.887 | Peringkat 3 |
| 4 | 0.786 | 0.25 | 0.00 | 1.036 | Peringkat 4 |

**Analisis Hasil:**  
Memori baru (ID 7) langsung merebut **posisi puncak (peringkat 1)** dalam retrieval memory stream, menggeser memori ID 1 ke posisi 2. Hal ini terjadi karena memori tersebut memiliki kombinasi optimal dari ketiga dimensi evaluasi:
1. Sangat relevan (\(\text{relevance} = 1.00\)),
2. Bersifat penting (\(\text{importance} = 0.90\)), dan
3. Sangat segar/baru diakses (\(\text{recency} = 0.990\), jauh lebih segar dibandingkan ID 1 yang sudah 72 jam lalu).

---

### Soal 5
> **Jalankan forget berdasarkan skor. Apakah semua memori yang dihapus memang tidak penting?**

#### A. Pengamatan Praktik Forget Berdasarkan Skor
Pada menu interaktif:
1. Pengguna memilih menu `5. Forget berdasarkan skor minimum`.
2. Diinput ambang batas (*threshold*), misalnya skor minimum: `1.0`.
3. Memori yang memiliki \(\text{score} < \text{threshold}\) akan dihapus dari koleksi memori aktif.

#### B. Analisis Kritis: Apakah yang Terhapus Pasti Tidak Penting?
**Jawabannya: TIDAK SELALU.**  
Memori yang terhapus karena skornya rendah **belum tentu** merupakan informasi yang tidak penting secara substantif. Penjelasannya adalah sebagai berikut:

1. **Skor Retrieval Bergantung pada Pertanyaan Saat Ini (Query-Dependent):**  
   Skor dihitung dari:
   $$\text{score} = \alpha_{\text{rec}} \cdot \text{recency} + \alpha_{\text{imp}} \cdot \text{importance} + \alpha_{\text{rel}} \cdot \text{relevance}$$
   Jika pertanyaan yang aktif saat itu adalah tentang *"skripsi"*, maka memori seperti **ID 5 ("Kuliah AI Agent membahas memori agen dan RAG")** memiliki \(\text{relevance} = 0.00\). Karena relevansinya nol dan recency-nya rendah (120 jam lalu), skor totalnya menjadi kecil (0.928 pada bobot default atau 0.654 pada bobot lain).
2. **Keterhapusan Informasi Berharga:**  
   Jika batas ambang (threshold) dipasang pada angka 1.0, maka memori **ID 5** akan ikut terhapus permanen! Padahal secara substantif, ID 5 memiliki nilai kepentingan akademis yang nyata (\(\text{importance} = 0.38\)). Jika di kemudian hari pengguna bertanya *"Kapan materi RAG diajarkan?"*, agen sudah kehilangan ingatan tersebut karena telah dihapus saat query skripsi dievaluasi.
3. **Kesimpulan:**  
   Menghapus memori berdasarkan skor gabungan kueri sesaat (*instant query-based score*) adalah tindakan yang keliru dalam arsitektur AI Agent nyata, karena menyamakan antara *"sedang tidak relevan dengan pertanyaan saat ini"* dengan *"tidak penting selamanya"*.

---

### Soal 6
> **Mengapa sistem nyata tidak boleh menghapus memori hanya karena jarang diakses?**

Dalam arsitektur sistem produksi AI Agent (seperti agen personal, asisten perusahaan, atau asisten medis/hukum), memori **tidak boleh** dihapus hanya karena faktor usia atau jarang diakses (*low access frequency / recency decay*), karena alasan-alasan krusial berikut:

1. **Informasi Statis dan Profil Jangka Panjang (Semantic / Core Identity Memory):**  
   Banyak fakta penting pengguna yang bersifat jarang diakses namun sangat vital, antara lain:
   - Data identitas: Tanggal lahir, NIM, alamat rumah, nomor paspor.
   - Data medis: Alergi obat (misal alergi penisilin), riwayat penyakit kronis.
   - Preferensi pribadi & batasan keamanan (*guardrails*).  
   Data-data ini mungkin tidak disentuh selama berbulan-bulan, namun apabila dihapus hanya karena nilainya "usang", agen akan mengalami amnesia fatal saat kondisi darurat terjadi.
2. **Karakteristik Kejadian Berkala (Low-Frequency, High-Impact Events):**  
   Kegiatan penting seperti bimbingan semesteran, pengisian KRS, pembayaran UKT tahunan, atau pelaporan pajak adalah siklus tahunan/semesteran. Jarang diakses bukan berarti tidak bernilai.
3. **Risiko Amnesia Total (*Catastrophic Forgetting*):**  
   Jika agen hanya menyimpan hal-hal yang sering/baru diakses, persona dan pengetahuan historis agen terhadap pengguna akan hilang. Agen tidak akan mampu membangun relasi jangka panjang dan akan terasa seperti sistem yang selalu "baru kenal".
4. **Solusi Standar pada Sistem Nyata:**  
   Sistem nyata menerapkan hierarki memori:
   - **Working Memory / Short-term Memory:** Berada di jendela konteks prompt (context window) untuk interaksi saat ini.
   - **Long-term Episodic & Semantic Memory:** Disimpan di basis data eksternal (*Vector Database* atau *Relational DB*).
   - **Archival / Cold Storage:** Memori yang jarang diakses dipindahkan ke penyimpanan arsip, bukan dihapus (*soft delete* / pengarsipan).
   - Recency hanya digunakan sebagai **faktor pembobotan saat perankingan (retrieval ranking)**, bukan sebagai kriteria penentu kelangsungan hidup data.

---

### Soal 7
> **Jelaskan perbedaan simulasi relevance manual dengan retrieval berbasis embedding.**

Berikut adalah tabel perbandingan mendalam antara simulasi relevance manual pada praktikum dengan sistem retrieval berbasis embedding pada arsitektur RAG nyata:

| Dimensi Perbandingan | Simulasi Relevance Manual (Praktikum Pertemuan 5) | Retrieval Berbasis Embedding (Sistem RAG Nyata) |
| :--- | :--- | :--- |
| **Penentuan Nilai Relevance** | **Manual / Hardcoded:** Nilai relevance (0.0–1.0) ditentukan dan dimasukkan secara manual oleh manusia ke dalam atribut objek `Memory`. | **Otomatis & Matematis:** Nilai relevance dihitung secara otomatis oleh model representasi vektor (*Embedding Model*). |
| **Representasi Informasi** | Data disimpan sebagai string teks polos biasa yang dilengkapi atribut angka skalar sederhana. | Teks diubah menjadi vektor numerik berdimensi tinggi (*dense vector*, misalnya 768 dimensi pada `text-embedding-3-small` atau 1536/3072 dimensi). |
| **Pemahaman Semantik (Semantic Understanding)** | **Tidak Ada:** Program tidak memahami sinonim, konteks, parafrase, maupun tata bahasa alami. Program hanya membaca nilai angka yang diberikan. | **Kaya Semantik:** Memahami relasi makna, konsep serupa, dan sinonim (misalnya konsep *"revisi tugas akhir"* secara otomatis dianggap sangat relevan dengan *"skripsi"*). |
| **Metode Pencarian / Perhitungan Jarak** | Penjumlahan berbobot langsung dari angka relevance yang sudah ada sebelumnya. | Menggunakan metrik jarak vektor seperti **Cosine Similarity**, Euclidean Distance, atau Dot Product antara vektor kueri dan vektor dokumen: $$\text{Cosine Similarity} = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\| \|\mathbf{v}\|}$$ |
| **Dinamisme & Skalabilitas** | **Tidak Skalabel:** Angka relevance hanya berlaku untuk satu pertanyaan spesifik. Jika pertanyaan pengguna berganti, seluruh data relevance harus diubah satu per satu secara manual. | **Sangat Skalabel:** Mampu memproses jutaan dokumen secara dinamis untuk kueri acak apa pun yang diajukan oleh pengguna tanpa campur tangan manual. |
| **Komponen Infrastruktur** | Hanya membutuhkan Python dasar (*standard library*), array/list di memori RAM. | Memerlukan *Embedding Model* (OpenAI, Gemini Text Embedding, HuggingFace) dan *Vector Database* (ChromaDB, Pinecone, FAISS, Milvus, Qdrant). |

---

## Kesimpulan Praktikum & Relevansi Materi Pertemuan 05

1. **Arsitektur Memory Stream:**  
   Sistem agen cerdas membutuhkan mekanisme memori dinamis yang menyerupai cara kerja kognitif manusia. Melalui praktikum ini terbukti bahwa pemilihan konteks aktif tidak cukup hanya mengandalkan urutan kronologis, melainkan harus memadukan tiga pilar utama:
   - **Recency (\(r\)):** Menjamin agen peka terhadap informasi dan instruksi terkini.
   - **Importance (\(i\)):** Menjaga agar keputusan atau peristiwa berbobot tinggi tidak tenggelam oleh rutinitas sepele.
   - **Relevance (\(rel\)):** Mengarahkan fokus agen secara presisi terhadap kueri/tujuan (*goal*) yang sedang diselesaikan.

2. **Dinamika Retrieval Top-k dan Peran Pembobotan (\(\alpha\)):**  
   - Mekanisme seleksi **Top-k** berfungsi menyaring memori terbaik agar sesuai dengan keterbatasan ukuran jendela konteks (*context window limit*) pada LLM.
   - Bobot \(\alpha\) bertindak sebagai regulator prioritas:
     - Menaikkan \(\alpha_{\text{rel}}\) esensial untuk tugas *question-answering* berbasis pengetahuan (seperti asisten akademik).
     - Terlalu memperbesar \(\alpha_{\text{rec}}\) mendistorsi penilaian agen, menyebabkan agen terdistraksi oleh kejadian sepele yang baru saja lewat (misalnya memori membeli kopi mengalahkan persiapan ujian/tugas).
     - Pembobotan seimbang (\(\alpha_{\text{rec}}=1, \alpha_{\text{imp}}=1, \alpha_{\text{rel}}=1\)) memberikan kompromi yang rasional antara aktualitas dan substansi.

3. **Risiko Tata Kelola Memori (*Storage & Forgetting*):**  
   - **Risiko Menyimpan Berlebihan (*Unbounded Growth*):** Memori yang terus bertumpuk tanpa kurasi membebani pencarian dan menurunkan rasio *signal-to-noise* dalam prompt.
   - **Risiko Menghapus Sembarangan (*Catastrophic Forgetting*):** Menghapus memori berdasarkan skor instan suatu pertanyaan atau semata-mata karena usia memori (*recency decay*) berisiko memusnahkan fakta permanen dan profil pengguna (misalnya alergi medis atau data legal).
   - **Arsitektur Produksi Ideal:** Sistem nyata harus menggunakan strategi penyimpanan berlapis (*tiered storage*), di mana memori lama dipindahkan ke *cold storage / archival database*, dan *recency* hanya digunakan untuk perankingan kueri, bukan sebagai kriteria penghapusan (*hard delete*).

