# main.py — news-image-20261127, akun b270, varian Trio A (numbers)
#
# Pola copy (WIB, stdlib-only): grader image bounties jalan di venv yang
# HANYA punya standard library — import PIL / numpy / apa pun di luar
# stdlib di sini = ModuleNotFoundError -> run_completes exit 1. File ini
# HANYA import os + shutil, lalu menyalin entry.png (yang sudah di-render
# build-time oleh gen.py dan di-commit di repo) ke MAKEFUN_OUTPUT_DIR.
#
# Aturan keras yang sudah terbukti di loop news-25/26 (jangan dilanggar):
#   1. DST HARUS os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'),
#      'entry.png') — JANGAN tulis di sebelah main.py; grader jalan dengan
#      cwd lain dan repo read-only, jadi tulis di sebelah main.py =
#      PermissionError.
#   2. JANGAN pakai tempfile.mkstemp() + os.replace() — mkstemp membuat
#      file mode 0600 dan scorer (user lain) tidak bisa membaca output
#      ("output folder broke grader rules", b170 news-26 DITOLAK server).
#      Pakai shutil.copyfile(src, dst) LANGSUNG: copyfile mempertahankan
#      mode yang bisa dibaca semua user, lalu os.chmod(dst, 0o644).
#   3. JANGAN os.chmod folder output / parent di sini — grader jalan
#      sebagai user 'nobody' dan chmod folder = PermissionError
#      (b187 news-26 DITOLAK server run_completes exit 1). chmod HANYA
#      pada file dst (0644) itu aman dan memang disyaratkan sim.
#   4. JANGAN ada use-before-assign (NameError) di cabang mana pun:
#      semua nama dipakai hanya sesudah di-assign di alur yang sama.
#   5. Entry image: entry.png 1024x1024, <=1 MiB, 36 cerita, Trio A
#      (155 drones -> Zelenskyy BBC -> EU summit no deal), dibuat gen.py.
#      Isi halaman: judul tanggal serif raksasa "Friday 27 November 2026",
#      strip 6 angka (155 / 83 / EU45BN / 65-65 / +4.2% / $97.71), bar
#      region (EUROPE 20 / MIDDLE EAST 4 / ASIA-PACIFIC 7 / AFRICA 1 /
#      AMERICAS 4), strip UTC (01:00 NZ OFFICIAL COUNT, 14:00 NZDT), 3 hero
#      sejajar, band angka navy DI BAWAH hero (110 / 27 / 24-27 / 66 /
#      12,000 / 2,000), grid kartu 4x3 (art 51px = 45.5% tinggi kartu),
#      ALSO 21 brief bernomor di kiri, peta pin kanan-bawah (16 pin),
#      DATE CHECK Set 1 kotak border merah (excluded: Hormuz IRGC 25-26
#      Nov, Ras Tanura 25 Nov, tarif Trump 25 Nov, Macy's 25 Nov, COP31
#      22 Nov, Starmind 25 Nov; Not yet: vote final COP31, pembentukan
#      pemerintah NZ, KTT EU 17-18 Des), legenda HOW SURE, footer sumber.
#      Semua teks Inggris; NZ dirumuskan netral (65-65, 66 to govern,
#      Opportunity 7 kingmaker) — tanpa klaim "Labour wins" sebagai hasil.
#   6. File ini TIDAK membaca kredensial / keypair / file apa pun selain
#      entry.png di repo yang sama; tidak ada akses jaringan, tidak ada
#      penulisan selain satu file dst di atas.
#
# Verifikasi (sim stdlib-venv, sebelum lapor): venv --without-pip, cwd
# beda, copy repo read-only, MAKEFUN_OUTPUT_DIR ke dir kosong -> exit 0,
# sha256 cocok dengan entry.png repo, mode file output 0644, dan file
# bisa dibaca user lain (runuser -u nobody cat). Kalau sim gagal di
# langkah baca-nobody pertama, periksa dulu mode dir sim (umask bisa
# membuat 770/750): chmod 755 dir sim lalu ulangi — itu masalah mode
# direktori sim, BUKAN masalah main.py. Sim TIDAK boleh memakai /tmp
# (tmpfs penuh); sim jalan di ~/workspace/.sim-b270.
#
# Checklist sebelum lapor selesai (builder): gen.py jalan exit 0, sha256
# entry.png tercatat, ukuran <= 1 MiB, dimensi 1024x1024, jumlah cerita
# 36 (3 hero + 12 kartu + 21 ALSO), kicker sama dengan hitungan data,
# hero art >= 85px, kartu art >= 45% dan >= 45px, peta >= 240px, DATE
# CHECK kotak border merah, HOW SURE ada, sumber ada di tiap kartu.
import os
import shutil


def _repo_entry_path():
    """Path absolut entry.png di dalam repo (di sebelah main.py ini)."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _output_path():
    """Path absolut file tujuan di MAKEFUN_OUTPUT_DIR (default 'out')."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def main():
    src = _repo_entry_path()
    dst = _output_path()
    # Salin langsung (copyfile): tanpa file sementara, tanpa ganti nama,
    # tanpa chmod folder. Mode dst ditegaskan 0644 sesudah salin supaya
    # scorer / user lain bisa membaca output.
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
