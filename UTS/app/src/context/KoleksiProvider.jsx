import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

export function KoleksiProvider({ children }) {
    const [items, setItems] = useState([])
    const [kategoriList, setKategoriList] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState(null)

    useEffect(() => {
        async function muat() {
            try {
                const [resItems, resKategori] = await Promise.all([
                    fetch(`${import.meta.env.VITE_API_URL}/items`),
                    fetch(`${import.meta.env.VITE_API_URL}/kategori`)
                ])

                if (!resItems.ok || !resKategori.ok) {
                    throw new Error('Gagal mengambil data dari API')
                }

                const dataItems = await resItems.json()
                const dataKategori = await resKategori.json()
                setKategoriList(dataKategori)

                const daftarItems = dataItems.map((item) => ({
                    id: String(item.id),
                    judul: item.nama,
                    kategori: dataKategori.find(
                        (k) => k.id === item.kategori_id
                    )?.nama ?? 'Tidak diketahui',
                    namaLatin: item.nama_latin ?? '',
                    frekuensiSiram: item.frekuensi_siram ?? '',
                    kebutuhanCahaya: item.kebutuhan_cahaya ?? ''
                }))

                setItems(daftarItems)
            } catch (err) {
                setError(err.message)
            } finally {
                setLoading(false)
            }
        }

        muat()
    }, [])

    const tambah = async (item) => {
        const kategori = kategoriList.find(
            (k) => k.nama === item.kategori
        )

        if (!kategori) {
            throw new Error('Kategori tidak ditemukan')
        }

        const res = await fetch(
            `${import.meta.env.VITE_API_URL}/items`,
            {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    kategori_id: kategori.id,
                    nama: item.judul,
                    nama_latin: item.namaLatin,
                    frekuensi_siram: item.frekuensiSiram,
                    kebutuhan_cahaya: item.kebutuhanCahaya
                })
            }
        )

        if (!res.ok) {
            throw new Error('Gagal menyimpan tanaman')
        }

        const data = await res.json()

        setItems((lama) => [
            ...lama,
            {
                id: String(data.id),
                judul: data.nama,
                kategori: kategori.nama,
                namaLatin: data.nama_latin ?? '',
                frekuensiSiram: data.frekuensi_siram ?? '',
                kebutuhanCahaya: data.kebutuhan_cahaya ?? ''
            }
        ])
    }

    const ubah = async (id, item) => {
        console.log('Daftar kategori:', kategoriList)
        console.log('Kategori yang dipilih:', item.kategori)
    const kategori = kategoriList.find(
        (k) => k.nama === item.kategori
    )

    if (!kategori) {
        throw new Error('Kategori tidak ditemukan')
    }

    const res = await fetch(
        `${import.meta.env.VITE_API_URL}/items/${id}`,
        {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                kategori_id: kategori.id,
                nama: item.judul,
                nama_latin: item.namaLatin,
                frekuensi_siram: item.frekuensiSiram,
                kebutuhan_cahaya: item.kebutuhanCahaya
            })
        }
    )

    if (!res.ok) {
        throw new Error('Gagal memperbarui tanaman')
    }

    const data = await res.json()

    setItems((lama) =>
        lama.map((lamaItem) =>
            String(lamaItem.id) === String(id)
                ? {
                    id: String(data.id),
                    judul: data.nama,
                    kategori: kategori.nama,
                    namaLatin: data.nama_latin ?? '',
                    frekuensiSiram: data.frekuensi_siram ?? '',
                    kebutuhanCahaya: data.kebutuhan_cahaya ?? ''
                }
                : lamaItem
            )
        )
    }

    const hapus = async (id) => {
        const res = await fetch(
            `${import.meta.env.VITE_API_URL}/items/${id}`,
            {
                method: 'DELETE'
            }
        )

        if (!res.ok) {
            throw new Error('Gagal menghapus tanaman')
        }

        setItems((lama) => lama.filter((item) => item.id !== String(id)))
    }

    return (
        <KoleksiContext.Provider
            value={{ items, loading, error, tambah, ubah, hapus }}
        >
            {children}
        </KoleksiContext.Provider>
    )
}