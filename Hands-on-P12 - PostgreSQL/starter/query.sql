-- ==========================================
-- TUGAS BAGIAN 1
-- NIM: 124140168
-- ==========================================

-- NOMOR 2: Menambahkan data mahasiswa dan krs 

INSERT INTO mahasiswa (nim, nama)
VALUES ('124140168', 'SHAFA AYUTYAS DEWI');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES 
(4, 1, 3),
(4, 2, 3),
(4, 3, 3);

-- Menampilkan KRS lengkap semester 3 menggunakan JOIN tiga tabel

SELECT
    m.nama AS nama_mahasiswa,
    mk.nama AS nama_mata_kuliah,
    mk.sks
FROM krs k
JOIN mahasiswa m
    ON k.mahasiswa_id = m.id
JOIN matkul mk
    ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- Menghitung total SKS setiap mahasiswa dan menampilkan mahasiswa dengan total > 12

SELECT
    m.nim,
    m.nama,
    SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k
    ON m.id = k.mahasiswa_id
JOIN matkul mk
    ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;