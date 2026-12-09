
"use client";

import { useRef, useState } from "react";

const API_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");
  const [hasil, setHasil] = useState(null);
  const [error, setError] = useState("");

  const controllerRef = useRef(null);

  async function handleRingkas(e) {
    e.preventDefault();

    if (teks.trim().length < 50) {
      setError("Teks minimal harus 50 karakter.");
      return;
    }

    setLoading(true);
    setError("");
    setHasil(null);
    setStatus("AI sedang memproses pengumuman. Perkiraan waktu 5–30 detik...");

    const controller = new AbortController();
    controllerRef.current = controller;

    try {
      const response = await fetch(`${API_URL}/ringkas`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });

      const data = await response.json();

      if (!response.ok) {
        if (response.status === 502) {
          throw new Error(
            "Layanan AI gagal menghasilkan ringkasan. Silakan coba kembali."
          );
        }

        throw new Error(
          data.detail || `Terjadi kesalahan HTTP ${response.status}.`
        );
      }

      setHasil(data);
      setStatus("Ringkasan berhasil dibuat.");
    } catch (err) {
      if (err.name === "AbortError") {
        setStatus("Permintaan berhasil dibatalkan.");
      } else {
        setError(
          err.message || "Tidak dapat terhubung ke server FastAPI."
        );
        setStatus("Proses peringkasan gagal.");
      }
    } finally {
      if (controllerRef.current === controller) {
        controllerRef.current = null;
      }
      setLoading(false);
    }
  }

  function handleBatal() {
    if (controllerRef.current) {
      controllerRef.current.abort();
    }
  }

  function handleEditPoin(index, value) {
    setHasil((prev) => ({
      ...prev,
      poin: prev.poin.map((poin, i) =>
        i === index ? value : poin
      ),
    }));
  }

  return (
    <main style={{ maxWidth: "750px", margin: "40px auto", padding: "20px" }}>
      <h1>Ringkas Pengumuman ITERA</h1>

      <form onSubmit={handleRingkas}>
        <label htmlFor="teks">
          Masukkan teks pengumuman
        </label>

        <textarea
          id="teks"
          value={teks}
          onChange={(e) => setTeks(e.target.value)}
          placeholder="Masukkan teks pengumuman minimal 50 karakter..."
          rows={8}
          maxLength={4800}
          disabled={loading}
          style={{
            display: "block",
            width: "100%",
            padding: "12px",
            marginTop: "10px",
            marginBottom: "10px",
          }}
        />

        <p>{teks.length}/4800 karakter (minimal 50)</p>

        <button type="submit" disabled={loading}>
          {loading ? "Sedang Memproses..." : "Ringkas"}
        </button>

        {loading && (
          <button
            type="button"
            onClick={handleBatal}
            style={{ marginLeft: "10px" }}
          >
            Batal
          </button>
        )}
      </form>

      {status && (
        <p role="status" aria-live="polite">
          {status}
        </p>
      )}

      {error && (
        <div
          role="alert"
          style={{
            color: "red",
            backgroundColor: "#ffeaea",
            padding: "12px",
            marginTop: "15px",
          }}
        >
          <strong>Pesan galat:</strong> {error}
        </div>
      )}

      {hasil && (
        <section
          style={{
            marginTop: "25px",
            padding: "20px",
            border: "1px solid #ccc",
            borderRadius: "8px",
          }}
        >
          <h2>Hasil Ringkasan</h2>

          <p>
            <strong>Dibuat AI</strong>
          </p>

          <label htmlFor="kategori">Kategori</label>

          <select
            id="kategori"
            value={hasil.kategori}
            onChange={(e) =>
              setHasil({
                ...hasil,
                kategori: e.target.value,
              })
            }
          >
            {[
              "Akademik",
              "Kemahasiswaan",
              "Beasiswa",
              "Kegiatan",
              "Administrasi",
              "Lainnya",
            ].map((kategori) => (
              <option key={kategori} value={kategori}>
                {kategori}
              </option>
            ))}
          </select>

          <h3>Poin Ringkasan</h3>

          {hasil.poin.map((poin, index) => (
            <div key={index} style={{ marginBottom: "12px" }}>
              <label htmlFor={`poin-${index}`}>
                Poin {index + 1}
              </label>

              <textarea
                id={`poin-${index}`}
                value={poin}
                onChange={(e) =>
                  handleEditPoin(index, e.target.value)
                }
                rows={2}
                style={{
                  display: "block",
                  width: "100%",
                  padding: "10px",
                }}
              />
            </div>
          ))}
        </section>
      )}
    </main>
  );
}
