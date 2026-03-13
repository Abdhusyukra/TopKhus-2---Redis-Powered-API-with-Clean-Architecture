
---

# 🚀 TaskFlow: Redis-Powered API with Clean Architecture

Proyek ini merupakan implementasi sistem manajemen tugas (Task Management) berbasis API yang mengandalkan **Redis** sebagai penyimpanan data utama. Dibangun menggunakan **Python**, proyek ini menerapkan prinsip **Clean Architecture** untuk menciptakan kode yang modular, testable, dan terlepas dari ketergantungan framework (decoupled).

## 📌 1. Gambaran Umum (Context)

Dalam ekosistem aplikasi yang membutuhkan performa tinggi, efisiensi akses data adalah prioritas. Proyek ini mendemonstrasikan pemanfaatan **Redis** (In-Memory Data Store) bukan hanya sebagai cache, melainkan sebagai database utama untuk operasi CRUD (Create, Read, Update, Delete) sederhana.

**Fokus Utama Proyek:**

* **Kecepatan:** Memanfaatkan latensi rendah Redis untuk manajemen data task.
* **Struktur:** Menerapkan pemisahan logika bisnis yang ketat dari detail infrastruktur.
* **Skalabilitas:** Memastikan kode mudah dikembangkan atau diganti komponennya di masa depan.

---

## 🏗️ 2. Arsitektur Sistem

Aplikasi ini dirancang mengikuti pola **Clean Architecture** (Onion Architecture) untuk membagi tanggung jawab ke dalam beberapa lapisan:

* **Domain (Entities):** Inti dari aplikasi. Mendefinisikan model `Task` menggunakan Pydantic untuk validasi tipe data.
* **Interfaces (Repositories):** Lapisan abstraksi (Interface) yang menentukan kontrak operasi data tanpa peduli jenis database yang digunakan.
* **Infrastructure:** Implementasi teknis. Di sinilah logika spesifik untuk berinteraksi dengan **Redis** berada.
* **Use Cases (Services):** Alur kerja aplikasi. Mengatur bagaimana data mengalir antara repository dan entitas berdasarkan aturan bisnis.
* **Web (Presentation):** Entry point menggunakan **FastAPI**. Bertugas menangani request HTTP, routing, dan penyajian response.

### Struktur Folder

```text
├── app/
│   ├── domain/         # Objek Bisnis & Model
│   ├── interfaces/     # Abstraksi Repository
│   ├── use_cases/      # Logika Bisnis/Aplikasi
│   ├── infrastructure/ # Implementasi Redis & DB
│   └── web/            # Endpoint & Controller (FastAPI)
├── main.py             # App Bootstrapper
└── requirements.txt    # Daftar Dependensi

```

---

## 🛠️ 3. Teknologi & Stack

* **Bahasa:** Python 3.10+
* **Web Framework:** FastAPI (Asynchronous support)
* **Database:** Redis (Key-Value Store)
* **Tooling:** * `redis-py`: Komunikasi Python ke Redis.
* `pydantic`: Validasi skema dan data.
* `uvicorn`: Server ASGI untuk deployment lokal.



---

## 🚀 4. Panduan Instalasi & Penggunaan

### Prasyarat

* Python 3.10 atau versi terbaru.
* Docker (untuk menjalankan Redis dengan cepat).

### Langkah Eksekusi:

1. **Persiapan Repositori:**
```bash
git clone <repository-url>
cd <project-folder>

```


2. **Menjalankan Redis via Docker:**
```bash
docker run --name task-redis -p 6379:6379 -d redis

```


3. **Konfigurasi Environment:**
```bash
python -m venv venv
# Aktivasi:
# Windows: .\venv\Scripts\activate | Unix: source venv/bin/activate
pip install -r requirements.txt

```


4. **Menjalankan Server:**
```bash
uvicorn main:app --reload

```


5. **Uji Coba API:**
Akses **Swagger UI** di [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) untuk mencoba fitur POST (tambah task) dan GET (ambil task).

---

## 🤖 5. Histori Prompt (Engineering)

Dokumentasi ini dan kodenya disusun berdasarkan rangkaian instruksi berikut:

1. *"Buatkan proyek API Task Management sederhana dengan Redis sebagai DB utama menggunakan Python. Terapkan Clean Architecture dan siapkan README lengkap dengan dokumentasi prompt."*
2. *"Bagaimana cara setup Redis yang paling efisien di lingkungan Windows menggunakan Docker/WSL?"*
3. *"Rancang struktur folder sesuai standar Clean Code dan berikan implementasi FastAPI untuk tiap lapisannya (Domain ke Infrastructure)."*
4. *"Tuliskan dokumentasi Readme.md yang mencakup konteks proyek, teknis arsitektur, dan instruksi instalasi secara profesional."*
