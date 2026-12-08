# RE:SOURCE — Smart Waste Classification App

Aplikasi web klasifikasi gambar sampah ke dalam **6 kategori** (**Glass**, **Metal**, **Organic**, **Other**, **Paper**, dan **Plastic**) menggunakan model **MobileNetV2** dan **Streamlit**. Selain menampilkan hasil prediksi dan tingkat *confidence*, aplikasi ini juga menyediakan *breakdown* probabilitas tiap kelas serta rekomendasi pengelolaan sampah.

## Fitur Utama
- Upload gambar sampah (`JPG`, `JPEG`, `PNG`) dan klasifikasi otomatis.
- Menampilkan kategori sampah terprediksi, *model confidence score*, dan *prediction breakdown* seluruh kategori.
- Memberikan rekomendasi tindak lanjut / pengelolaan sampah sesuai kategori yang terdeteksi.

## Struktur Repository
- `app.py` — Aplikasi web utama berbasis Streamlit
- `final_mobilenetv2.keras` — Model klasifikasi MobileNetV2 terlatih
- `class_names.json` — Daftar 6 label kategori sampah
- `DL_AOL_FInalModel.ipynb` — Notebook training dan evaluasi model
- `requirements.txt` — Daftar *library* Python yang dibutuhkan

## Cara Menjalankan Aplikasi
1. Clone atau download repository ini:
   ```bash
   git clone [https://github.com/owenefendy08-sys/smart-waste-classification-app.git](https://github.com/owenefendy08-sys/smart-waste-classification-app.git)
   cd smart-waste-classification-app
