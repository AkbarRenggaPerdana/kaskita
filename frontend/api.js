/* Konektor frontend ke backend Kas Kita.
   Satu-satunya tempat yang memanggil API. Halaman di index.html
   tidak lagi memanggil fetch langsung, melainkan memakai
   fungsi-fungsi di file ini. Semua balasan berupa JSON. */

async function ambilRingkasan() {
  const r = await fetch("/api/ringkasan");
  return r.json();
}

async function ambilTransaksi(cari, jenis) {
  const url = "/api/transaksi?cari=" + encodeURIComponent(cari) + "&jenis=" + encodeURIComponent(jenis);
  const res = await fetch(url);
  return res.json();
}

async function tambahTransaksi(body) {
  const res = await fetch("/api/transaksi", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(body)
  });
  const data = await res.json();
  return { ok: res.ok, data: data };
}

async function hapusTransaksi(id) {
  await fetch("/api/transaksi/" + id, { method: "DELETE" });
}
