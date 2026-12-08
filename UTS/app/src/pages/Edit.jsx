import { useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi.js'
import '../styles/Tambah.css'

export default function Edit() {
    const { id } = useParams()
    const navigate = useNavigate()
    const { items, loading, ubah } = useKoleksi()

    const item = items.find((i) => String(i.id) === id)

    const [form, setForm] = useState(null)
    const [galat, setGalat] = useState('')

    const ubahForm = (e) => {
        setForm({ ...form, [e.target.name]: e.target.value })
    }

    if (loading) {
    return <p>Memuat data...</p>
    }

    if (!item) {
        return (
            <section>
                <h1>Tanaman tidak ditemukan</h1>
                <Link to="/koleksi">Kembali ke koleksi</Link>
            </section>
        )
    }

    const nilaiForm = {
        judul: item.judul,
        kategori: item.kategori,
        namaLatin: item.namaLatin,
        frekuensiSiram: item.frekuensiSiram,
        kebutuhanCahaya: item.kebutuhanCahaya,
        ...form
    }

    const simpan = async (e) => {
        e.preventDefault()

        if (nilaiForm.judul.trim().length < 3) {
            setGalat('Judul wajib diisi, minimal 3 karakter!')
            return
        }

        try {
            setGalat('')
            await ubah(id, {
                ...nilaiForm,
                judul: nilaiForm.judul.trim()
            })
            navigate(`/koleksi/${id}`)
        } catch (err) {
            setGalat(err.message)
        }
    }

    return (
        <form
            id="formulir"
            className="formulir"
            onSubmit={simpan}
            noValidate
            aria-label="formulir-edit"
        >
            <h1>Edit Koleksi Tanaman</h1>

            <label htmlFor="judul">Judul</label>
            <input
                id="judul"
                name="judul"
                type="text"
                value={nilaiForm.judul}
                onChange={ubahForm}
            />
            {galat && <p role="alert">{galat}</p>}

            <label htmlFor="kategori">Kategori</label>
            <select
                id="kategori"
                name="kategori"
                value={nilaiForm.kategori}
                onChange={ubahForm}
            >
                <option>Tanaman Hias</option>
                <option>Tanaman Keras</option>
                <option>Tanaman Buah</option>
                <option>Sayuran</option>
            </select>

            <label htmlFor="namaLatin">Nama Latin</label>
            <input
                id="namaLatin"
                name="namaLatin"
                type="text"
                value={nilaiForm.namaLatin}
                onChange={ubahForm}
            />

            <label htmlFor="frekuensiSiram">Frekuensi Siram</label>
            <input
                id="frekuensiSiram"
                name="frekuensiSiram"
                type="text"
                value={nilaiForm.frekuensiSiram}
                onChange={ubahForm}
            />

            <label htmlFor="kebutuhanCahaya">Kebutuhan Cahaya</label>
            <select
                id="kebutuhanCahaya"
                name="kebutuhanCahaya"
                value={nilaiForm.kebutuhanCahaya}
                onChange={ubahForm}
            >
                <option>penuh</option>
                <option>teduh</option>
                <option>sedang</option>
            </select>

            <button type="submit">Simpan Perubahan</button>
            <Link to={`/koleksi/${id}`} className="tombol">Batal</Link>
        </form>
    )

}