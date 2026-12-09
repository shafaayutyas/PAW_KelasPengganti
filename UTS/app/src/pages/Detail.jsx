
import { useRef, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi.js'
import '../styles/Detail.css'
import IlustrasiKategori from '../components/IlustrasiKategori.jsx'

export default function Detail() {
    const { id } = useParams()
    const navigate = useNavigate()
    const { items, loading, hapus } = useKoleksi()

    const [rekomendasi, setRekomendasi] = useState('')
    const [memuatRekomendasi, setMemuatRekomendasi] = useState(false)
    const [pesanRekomendasi, setPesanRekomendasi] = useState('')
    const controllerRef = useRef(null)

    const item = items.find((i) => String(i.id) === id)

    if (loading) {
        return <p>Memuat data...</p>
    }

    if (!item) {
        return (
            <section>
                <h1>Tanaman tidak ditemukan</h1>
                <Link to="/koleksi">Lihat Koleksi Kembali</Link>
            </section>
        )
    }

    const konfirmasiHapus = async () => {
        if (window.confirm(`Hapus "${item.judul}"?`)) {
            try {
                await hapus(item.id)
                navigate('/koleksi')
            } catch (err) {
                alert(err.message)
            }
        }
    }

    
    const buatRekomendasi = async () => {
        const controller = new AbortController()
        controllerRef.current = controller

        setMemuatRekomendasi(true)
        setPesanRekomendasi('')
        setRekomendasi('')

        try {
            // Jeda 3 detik untuk menguji fitur pembatalan
            await new Promise((resolve, reject) => {
                const handleAbort = () => {
                    clearTimeout(timeoutId)

                    const error = new Error('Permintaan dibatalkan')
                    error.name = 'AbortError'
                    reject(error)
                }

                const timeoutId = setTimeout(() => {
                    controller.signal.removeEventListener(
                        'abort',
                        handleAbort
                    )
                    resolve()
                }, 3000)

                if (controller.signal.aborted) {
                    handleAbort()
                    return
                }

                controller.signal.addEventListener('abort', handleAbort, {
                    once: true,
                })
            })

            const apiUrl = (
                import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'
            ).replace(/\/$/, '')

            const response = await fetch(`${apiUrl}/rekomendasi-perawatan`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    nama: item.judul,
                    nama_latin: item.namaLatin,
                    kategori: item.kategori,
                    frekuensi_siram: item.frekuensiSiram,
                    kebutuhan_cahaya: item.kebutuhanCahaya,
                }),
                signal: controller.signal,
            })

            const hasil = await response.json()

            if (!response.ok) {
                throw new Error(
                    hasil.detail || 'Gagal membuat rekomendasi perawatan.'
                )
            }

            setRekomendasi(hasil.rekomendasi)
            setPesanRekomendasi('Rekomendasi berhasil dibuat.')

        } catch (err) {
            if (err.name === 'AbortError') {
                setPesanRekomendasi('Permintaan berhasil dibatalkan.')
            } else {
                setPesanRekomendasi(
                    err.message || 'Terjadi kesalahan saat menghubungi server.'
                )
            }
        } finally {
            controllerRef.current = null
            setMemuatRekomendasi(false)
        }
    }

    const batalkanRekomendasi = () => {
        controllerRef.current?.abort()
    }

    return (
        <section id="detail" className="detail">
            <h2><span>Detail</span> Informasi</h2>

            <div className="row">
                <div className="content">
                    <h3>{item.judul}</h3>

                    <dl>
                        <dt>Kategori :</dt>
                        <dd>{item.kategori}</dd>

                        <dt>Nama Latin :</dt>
                        <dd>{item.namaLatin}</dd>

                        <dt>Frekuensi Siram :</dt>
                        <dd>{item.frekuensiSiram}</dd>

                        <dt>Kebutuhan Cahaya :</dt>
                        <dd>{item.kebutuhanCahaya}</dd>
                    </dl>

                    <Link to="/koleksi" className="tombol">Kembali</Link>
                    <Link to={`/koleksi/${id}/edit`} className="tombol">
                        Edit koleksi
                    </Link>
                    <button
                        type="button"
                        onClick={konfirmasiHapus}
                        className="tombol"
                    >
                        Hapus koleksi
                    </button>
                </div>

                <div className="ilustrasi">
                    <IlustrasiKategori itemKategori={item.kategori} />
                </div>
            </div>

            <div className="bagian-rekomendasi">
                <h3>Rekomendasi Perawatan Tanaman</h3>
                <p>
                    Dapatkan panduan perawatan berdasarkan informasi tanaman
                    yang tersimpan dalam koleksi.
                </p>

                <button
                    type="button"
                    className="tombol"
                    onClick={buatRekomendasi}
                    disabled={memuatRekomendasi}
                >
                    {memuatRekomendasi
                        ? 'Sedang membuat rekomendasi...'
                        : 'Buat Rekomendasi Perawatan'}
                </button>

                {memuatRekomendasi && (
                    <button
                        type="button"
                        className="tombol"
                        onClick={batalkanRekomendasi}
                    >
                        Batalkan
                    </button>
                )}

                {pesanRekomendasi && (
                    <p className="pesan-rekomendasi">
                        {pesanRekomendasi}
                    </p>
                )}

                {rekomendasi && (
                    <div className="hasil-rekomendasi">
                        <label htmlFor="isi-rekomendasi">
                            Hasil rekomendasi (dapat diedit):
                        </label>
                        <textarea
                            id="isi-rekomendasi"
                            value={rekomendasi}
                            onChange={(e) => setRekomendasi(e.target.value)}
                            rows={16}
                        />
                    </div>
                )}
            </div>
        </section>
    )
}
