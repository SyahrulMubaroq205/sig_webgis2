# WebGIS Pertanian Pulau Jawa

Peta choropleth Django dan Leaflet untuk enam provinsi di Pulau Jawa. Data statistik 2024 disimpan di SQLite (`db.sqlite3`) dan dihubungkan ke batas provinsi melalui kode 31–36. GeoJSON provinsi tersedia di `static/json/`.

## Menjalankan di Windows PowerShell

```powershell
cd 'C:\Tugas Kuliah\Semester 7\SIG\Pertemuan 10\webgis'
.\.venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

Migrasi membuat tabel statistik dan mengisi enam provinsi pertama kali. Halaman peta membaca data dari endpoint database `/petaindonesia/api/statistik/`.

Buka <http://127.0.0.1:8000/petaindonesia/petani_jawa/>. Halaman utama `/` juga mengarah ke peta.

Peta memakai Leaflet dan tile OpenStreetMap dari internet. Indikator luas mengikuti nama kolom CSV, yaitu **luas panen padi (ha)**. Untuk mengubah statistik di kemudian hari, edit datanya melalui Django Admin atau database; GeoJSON tetap dipakai untuk bentuk batas wilayah.
