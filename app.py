import base64
from pathlib import Path
import streamlit as st

# ===== UBAH DI SINI =====
JUDUL = "lany, for you"
# Opsional: link YouTube, contoh ["https://youtu.be/xxxx"]
LINK_VIDEO = []
# ========================

BASE = Path(__file__).parent
st.set_page_config(page_title=JUDUL, page_icon="💿", layout="centered")


def svg(body, box="0 0 100 100"):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{body}</svg>'
    return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()


STAR = "50,4 62,36 96,38 69,60 79,94 50,74 21,94 31,60 4,38 38,36"
bintang = svg(f'<polygon points="{STAR}" fill="#3F6391" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
              f'<polygon points="{STAR}" fill="none" stroke="#C9DAF0" stroke-width="1.5" stroke-dasharray="3 3" '
              'transform="translate(9 9) scale(.82)"/>')

kotak = "".join(
    f'<rect x="{x}" y="{y}" width="9" height="9" fill="{("#fff", "#9aa6b8", "#d5dce8", "#6f7d95")[(x * 3 + y) // 10 % 4]}"/>'
    for x in range(0, 100, 10) for y in range(0, 100, 10))
disco = svg(f'<clipPath id="c"><circle cx="50" cy="50" r="47"/></clipPath><g clip-path="url(#c)">{kotak}</g>')

bola8 = svg('<circle cx="50" cy="50" r="47" fill="#0d0f14"/><ellipse cx="34" cy="26" rx="14" ry="8" fill="#fff" opacity=".35"/>'
            '<circle cx="52" cy="52" r="22" fill="#fff"/><text x="52" y="63" font-size="32" font-family="Arial" '
            'font-weight="bold" text-anchor="middle">8</text>')

vinyl = svg('<circle cx="50" cy="50" r="48" fill="#0b0c10"/>'
            + "".join(f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="#333846" stroke-width=".8"/>' for r in range(22, 47, 4))
            + '<circle cx="50" cy="50" r="17" fill="#3D66FF"/><circle cx="50" cy="50" r="2.5" fill="#fff"/>')

mawar = svg('<circle cx="50" cy="50" r="44" fill="#A8142F" stroke="#fff" stroke-width="5"/>'
            '<path d="M50 50c6-8 16 2 6 9-12 9-27-6-16-19 12-15 40-5 35 17-5 24-45 30-57 5C7 36 34 8 67 19" '
            'fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')

gitar = svg('<g transform="rotate(35 50 100)" stroke="#fff" stroke-width="3">'
            '<rect x="45" y="20" width="10" height="100" fill="#222"/><path d="M43 4h16l-3 24H45z" fill="#eee"/>'
            '<path d="M30 105c12 0 10 14 20 14s10-18 24-12c0 20-10 22-6 40 6 30-12 42-30 40-22-2-26-22-18-40 6-14-2-28 10-42z" fill="#111"/>'
            '<path d="M42 130h18l4 40-18 6z" fill="#fff"/></g>', "-30 0 160 200")

ubur = svg('<path d="M10 55C10 -8 90 -8 90 55Q70 45 50 56Q30 45 10 55z" fill="#BFD7F5" stroke="#fff" stroke-width="3"/>'
           + "".join(f'<path d="M{x} 55q-12 20 0 40t0 45" fill="none" stroke="#BFD7F5" stroke-width="3"/>' for x in (24, 38, 52, 66, 78)),
           "0 0 100 145")

# (gambar, posisi, lebar px, putaran)
STIKER = [
    (disco, "top:60px;left:2%", 130, 0),
    (bintang, "top:38%;left:4%", 90, -14),
    (bintang, "top:50%;left:9%", 65, 18),
    (mawar, "bottom:4%;left:3%", 105, -8),
    (gitar, "top:60px;right:3%", 120, 0),
    (bola8, "top:40%;right:6%", 85, 10),
    (ubur, "top:57%;right:2%", 90, 8),
    (vinyl, "bottom:-30px;right:4%", 160, 0),
]

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Jost:wght@300;500;700&family=Caveat:wght@600&display=swap');
.stApp{background:linear-gradient(170deg,#7F9CC0 0%,#3D5C91 45%,#1B2F63 100%) fixed}
header[data-testid="stHeader"]{background:transparent}
.stApp h1,.stApp p,.stApp button{font-family:'Jost',sans-serif}
.judul{text-align:center;font:700 clamp(2.6rem,9vw,4.6rem)/1.1 'Jost',sans-serif;letter-spacing:.12em;
 background:#0E0F14;color:#fff;padding:.35em .2em;transform:rotate(-2deg);box-shadow:8px 8px 0 #E8175D;margin-bottom:1.5rem}
.stiker{position:fixed;pointer-events:none;filter:drop-shadow(3px 5px 4px #0006);z-index:0}
[data-testid="stVideo"]{border:10px solid #fff;border-bottom-width:34px;background:#000;box-shadow:0 12px 28px #0007}
.label{font:600 1.7rem 'Caveat',cursive;text-align:center;background:#3D66FF;color:#fff;width:fit-content;
 margin:1.8rem auto .6rem;padding:0 1.2rem;transform:rotate(-2deg)}
.foto{width:100%;border:8px solid #fff;box-shadow:0 10px 22px #0007}
@media(max-width:1100px){.stiker{width:52px!important;opacity:.85}}
</style>""", unsafe_allow_html=True)

st.markdown("".join(
    f'<img class="stiker" alt="" src="{g}" style="{p};width:{w}px;transform:rotate({r}deg)">'
    for g, p, w, r in STIKER), unsafe_allow_html=True)
st.markdown(f'<div class="judul">{JUDUL}</div>', unsafe_allow_html=True)

# Kolase (ganti/tambah gambar di folder assets)
foto = sorted((BASE / "assets").glob("*.jpg"))
if foto:
    for i, (kolom, f) in enumerate(zip(st.columns(len(foto)), foto)):
        data = base64.b64encode(f.read_bytes()).decode()
        kolom.markdown(f'<img class="foto" alt="kolase {i+1}" src="data:image/jpeg;base64,{data}" '
                       f'style="transform:rotate({(-3, 2, -1)[i % 3]}deg)">', unsafe_allow_html=True)

# Video: semua file di folder videos, urut sesuai nama
video = sorted(f for f in (BASE / "videos").iterdir() if f.suffix.lower() in {".mp4", ".webm", ".mov"})
semua = [(f.stem.replace("_", " "), str(f)) for f in video]
semua += [(f"video {len(video) + i}", url) for i, url in enumerate(LINK_VIDEO, 1)]

if not semua:
    st.info("Belum ada video. Masukkan file .mp4 ke folder videos, atau isi LINK_VIDEO di app.py.")
for nama, sumber in semua:
    if nama.strip().lower() == "vanny":
        nama = "from rizal with love"
    st.markdown(f'<div class="label">{nama}</div>', unsafe_allow_html=True)
    st.video(sumber)
