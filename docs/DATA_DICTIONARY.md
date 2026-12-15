# Data Dictionary

Dataset UCI Rice (Cammeo and Osmancik), 3.810 observasi.

| Kolom | Peran | Penjelasan |
|---|---|---|
| Area | Fitur | Jumlah piksel di dalam batas butir beras |
| Perimeter | Fitur | Keliling batas butir beras |
| Major_Axis_Length | Fitur | Panjang sumbu utama |
| Minor_Axis_Length | Fitur | Panjang sumbu minor |
| Eccentricity | Fitur | Ukuran bentuk/kelonjongan elips ekuivalen |
| Convex_Area | Fitur | Luas convex hull dalam piksel |
| Extent | Fitur | Rasio area objek terhadap bounding box |
| Class | Target | Kelas Cammeo atau Osmancik |

Fitur merupakan hasil ekstraksi pengolahan citra dari butir beras. Nilai fitur tidak dapat diperlakukan sebagai ukuran fisik langsung dalam mm tanpa kalibrasi.
