import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, date, timedelta
from calendar import monthcalendar

st.set_page_config(page_title="Mima Matcha", page_icon="🍵", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,700;0,900;1,700&family=Inter:wght@300;400;500;600&display=swap');

* { box-sizing: border-box; }
html, body, .stApp { background:#eae4d8 !important; font-family:'Inter',sans-serif !important; color:#1a1a18 !important; }
footer,#MainMenu,header,.stDeployButton { display:none !important; }

[data-testid="stSidebar"] { background:#16231a !important; }
[data-testid="stSidebar"] * { font-family:'Inter',sans-serif !important; }
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown div,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span:not([data-testid]),
[data-testid="stSidebar"] p { color:#c5d5c8 !important; }
[data-testid="stSidebar"] hr { border-color:#253528 !important; opacity:1 !important; }
[data-testid="stSidebar"] .stButton button { background:#253528 !important; color:#c5d5c8 !important; border:1px solid #3a5040 !important; border-radius:8px !important; font-size:12px !important; }
[data-testid="stSidebar"] .stRadio label { color:#c5d5c8 !important; font-size:13px !important; }
[data-testid="stSidebar"] .stRadio label span { color:#c5d5c8 !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#c5d5c8 !important; }

.main .block-container { padding:0 2.2rem 3rem !important; max-width:1160px !important; }

/* HERO */
.hero { background:#16231a; border-radius:0 0 24px 24px; padding:34px 38px 30px; margin:0 -2.2rem 32px; }
.hero-eyebrow { font-size:11px; font-weight:600; letter-spacing:0.18em; text-transform:uppercase; color:#4a7a55; margin-bottom:10px; }
.hero-title { font-family:'Fraunces',serif; font-size:52px; font-weight:900; color:#f0ebe0; line-height:1.05; margin:0; }
.hero-sub { font-size:13px; color:#5a8060; margin-top:10px; font-weight:300; }
.hero-date-num { font-family:'Fraunces',serif; font-size:64px; font-weight:900; color:#5aaa70; line-height:1; }
.hero-date-txt { font-size:12px; color:#4a7a55; letter-spacing:0.1em; text-transform:uppercase; }

/* SECTION LABEL */
.slabel { font-size:10px; font-weight:700; letter-spacing:0.16em; text-transform:uppercase; color:#7a9a80; margin-bottom:14px; display:flex; align-items:center; gap:8px; }
.slabel::after { content:''; flex:1; height:1px; background:#ccc5b5; }

/* STAT CARDS */
.sc { background:#fff; border-radius:20px; padding:22px 22px 18px; position:relative; overflow:hidden; }
.sc-bar { position:absolute; top:0; left:0; right:0; height:4px; border-radius:20px 20px 0 0; }
.sc-lbl { font-size:10px; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:#9aaa9a; margin-bottom:12px; }
.sc-num { font-family:'Fraunces',serif; font-weight:900; font-size:40px; color:#1a1a18; line-height:1; }
.sc-unit { font-size:14px; font-weight:300; color:#9aaa9a; }
.sc-sub { font-size:12px; font-weight:600; margin-top:8px; }
.red { color:#b04828; } .grn { color:#2a6840; } .ylw { color:#8a6010; }

/* ALERT STRIP */
.as { border-radius:12px; padding:14px 18px; margin-bottom:10px; display:flex; gap:14px; align-items:flex-start; }
.as-d { background:#fdf0e8; border-left:3px solid #b04828; }
.as-w { background:#fdf8e4; border-left:3px solid #8a6010; }
.as-g { background:#e8f2ec; border-left:3px solid #2a6840; }
.as-i { background:#edf2ee; border-left:3px solid #3a7050; }
.as-ico { font-size:18px; flex-shrink:0; margin-top:2px; }
.as-t { font-size:13px; font-weight:600; color:#1a1a18; margin-bottom:3px; }
.as-d2 { font-size:12px; color:#4a5e50; line-height:1.65; }

/* REVIEW */
.rp { background:#e8f2ec; border-radius:20px; padding:22px; }
.rp-title { font-family:'Fraunces',serif; font-size:26px; font-weight:900; color:#1a1a18; line-height:1.15; margin-bottom:16px; }
.ri { background:#fff; border-radius:12px; padding:13px 16px; margin-bottom:8px; }
.ri-t { font-size:13px; font-weight:600; color:#1a1a18; }
.ri-s { font-size:11px; color:#7a9080; margin-top:3px; }

/* INVENTORY */
.ic { background:#fff; border-radius:20px; overflow:hidden; margin-bottom:4px; }
.ic img { width:100%; height:150px; object-fit:cover; display:block; }
.ic-ph { width:100%; height:150px; display:flex; align-items:center; justify-content:center; }
.ic-b { padding:16px 18px 18px; }
.ic-n { font-size:15px; font-weight:600; color:#1a1a18; }
.ic-s { font-size:11px; color:#9aaa9a; margin-top:2px; }
.ic-num { font-family:'Fraunces',serif; font-size:38px; font-weight:900; color:#1a1a18; line-height:1; margin:10px 0 4px; }
.ic-u { font-size:14px; font-weight:300; color:#9aaa9a; }
.ic-m { font-size:11px; color:#9aaa9a; margin-top:10px; }
.pill { display:inline-block; font-size:10px; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; padding:4px 12px; border-radius:20px; margin-top:6px; }
.pd { background:#fdf0e8; color:#b04828; }
.pw { background:#fdf8e4; color:#8a6010; }
.pg { background:#e8f2ec; color:#2a6840; }

/* BAZAR */
.bc { background:#fff; border-radius:20px; overflow:hidden; margin-bottom:4px; }
.bc img { width:100%; height:200px; object-fit:cover; display:block; }
.bc-ph { width:100%; height:200px; display:flex; align-items:center; justify-content:center; flex-direction:column; gap:6px; }
.bc-b { padding:18px 20px 20px; }
.bc-badge { display:inline-block; background:#16231a; color:#5aaa70; font-size:10px; font-weight:700; letter-spacing:0.12em; text-transform:uppercase; padding:4px 14px; border-radius:20px; margin-bottom:12px; }
.bc-title { font-family:'Fraunces',serif; font-size:28px; font-weight:900; color:#1a1a18; line-height:1.1; }
.bc-m { font-size:12px; color:#6a8070; margin-top:8px; line-height:1.9; }
.bst-row { display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px; margin-top:14px; }
.bst { background:#eae4d8; border-radius:12px; padding:12px 14px; }
.bst-n { font-family:'Fraunces',serif; font-size:28px; font-weight:900; color:#1a1a18; line-height:1; }
.bst-l { font-size:10px; font-weight:700; letter-spacing:0.1em; text-transform:uppercase; color:#9aaa9a; margin-top:3px; }

/* CALENDAR */
.cal { background:#fff; border-radius:20px; padding:24px; }
.cal-nav { display:flex; align-items:center; justify-content:space-between; margin-bottom:18px; }
.cal-month { font-family:'Fraunces',serif; font-size:24px; font-weight:900; color:#1a1a18; }
.cal-grid { display:grid; grid-template-columns:repeat(7,1fr); gap:6px; }
.ch { font-size:10px; font-weight:700; letter-spacing:0.08em; color:#9aaa9a; text-align:center; padding:4px 0 10px; }
.cd { text-align:center; padding:9px 4px; border-radius:10px; font-size:13px; font-weight:400; color:#4a5e50; }
.cd-today { background:#5aaa70; color:#fff !important; font-weight:700; }
.cd-bazar { background:#16231a; color:#5aaa70 !important; font-weight:700; }
.cal-leg { display:flex; gap:16px; margin-top:16px; }
.cal-leg-i { display:flex; align-items:center; gap:6px; font-size:11px; color:#7a9080; }
.cal-dot { width:10px; height:10px; border-radius:3px; }

/* SUPPLIER */
.spc { background:#fff; border-radius:20px; overflow:hidden; margin-bottom:14px; display:flex; }
.spc img { width:120px; object-fit:cover; flex-shrink:0; }
.spc-ph { width:120px; min-height:120px; display:flex; align-items:center; justify-content:center; flex-shrink:0; }
.spc-b { padding:18px 20px; flex:1; }
.spc-t { font-size:16px; font-weight:600; color:#1a1a18; }
.spc-s { font-size:11px; color:#9aaa9a; margin-top:2px; }
.spc-d { font-size:12px; color:#4a6050; margin-top:10px; line-height:1.75; }
.spc-f { display:flex; align-items:center; gap:12px; margin-top:12px; flex-wrap:wrap; }
.sp-lead { background:#eae4d8; color:#4a6050; font-size:11px; font-weight:600; padding:4px 12px; border-radius:20px; }

/* CHART */
.cw { background:#fff; border-radius:20px; padding:22px; }

/* BUTTONS */
.stButton button { font-family:'Inter',sans-serif !important; border-radius:10px !important; font-size:12px !important; font-weight:600 !important; }
.stButton button[kind="primary"] { background:#16231a !important; border-color:#16231a !important; color:#f0ebe0 !important; font-weight:700 !important; }
.stButton button[kind="primary"] p,
.stButton button[kind="primary"] span,
.stButton button[kind="primary"] div { color:#f0ebe0 !important; }
.stButton button[kind="primary"]:hover { background:#253528 !important; }
.stButton button[kind="secondary"] { background:#eae4d8 !important; border-color:#c8c0b0 !important; color:#1a1a18 !important; }
hr { border:none !important; border-top:1px solid #ccc5b5 !important; margin:22px 0 !important; }
.stExpander { border:1px solid #ccc5b5 !important; border-radius:14px !important; background:#fff !important; }
.stTextInput input,.stNumberInput input,.stTextArea textarea { border-color:#c8c0b0 !important; border-radius:10px !important; background:#f5f0e8 !important; font-family:'Inter',sans-serif !important; color:#1a1a18 !important; }
label { color:#3a4e40 !important; font-size:12px !important; font-weight:500 !important; font-family:'Inter',sans-serif !important; }
p,.stMarkdown p { font-family:'Inter',sans-serif !important; color:#1a1a18 !important; }
.stButton button * { font-family:'Inter',sans-serif !important; }
.stButton button[kind="primary"], .stButton button[kind="primary"] * { color:#f0ebe0 !important; }
.stButton button[kind="secondary"], .stButton button[kind="secondary"] * { color:#1a1a18 !important; }
.stSuccess p { color:#1a4028 !important; }
.stAlert p { color:#1a1a18 !important; }
</style>
""", unsafe_allow_html=True)

# ── Photos ─────────────────────────────────────────────────────────────────────
PHOTOS = {
    # Matcha powder hijau — beneran bubuk matcha
    "matcha_ceremonial": "https://images.unsplash.com/photo-1564890369478-c89ca3d9cde4?w=500&q=80",
    # Matcha latte / minuman matcha hijau
    "matcha_grade2":     "https://images.unsplash.com/photo-1536256263959-770b48d82b0a?w=500&q=80",
    # Susu segar / botol susu
    "susu":              "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=500&q=80",
    # Kukis/cookies matcha hijau
    "kue":               "https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=500&q=80",
    # Paper cup / takeaway cup minuman
    "packaging":         "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=500&q=80",
    # Night market / pasar malam
    "bazar_mall":        "https://images.unsplash.com/photo-1533900298318-6b8da08a523e?w=700&q=80",
    # Outdoor street market
    "bazar_perumahan":   "https://images.unsplash.com/photo-1587132137056-bfbf0166836e?w=700&q=80",
    # Cafe / coffee shop interior
    "bazar_kencana":     "https://images.unsplash.com/photo-1559925393-8be0ec4767c8?w=700&q=80",
    # Supplier photos
    "sup_mc":            "https://images.unsplash.com/photo-1564890369478-c89ca3d9cde4?w=300&q=80",
    "sup_mg":            "https://images.unsplash.com/photo-1536256263959-770b48d82b0a?w=300&q=80",
    "sup_su":            "https://images.unsplash.com/photo-1550583724-b2692b85b150?w=300&q=80",
    "sup_ku":            "https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=300&q=80",
    "sup_pk":            "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=300&q=80",
}

# ── Data ───────────────────────────────────────────────────────────────────────
if "inventory" not in st.session_state:
    st.session_state.inventory = [
        {"id":1,"nama":"Matcha Ceremonial","ket":"Grade premium, Uji Jepang","stok":420,"satuan":"g","min":800,"lead":"14–21 hari","supplier":"Shizuoka Direct","order_qty":1000,"harga":580000,"status":"kritis","approved":False,"photo":"matcha_ceremonial","color":"#253528"},
        {"id":2,"nama":"Matcha Jepang Grade 2","ket":"Penggunaan sehari-hari","stok":1800,"satuan":"g","min":1000,"lead":"7–14 hari","supplier":"Uji Matcha Co.","order_qty":1000,"harga":320000,"status":"aman","approved":False,"photo":"matcha_grade2","color":"#3a6040"},
        {"id":3,"nama":"Susu Meiji","ket":"Distributor lokal, bulanan","stok":12,"satuan":"L","min":10,"lead":"1–2 hari","supplier":"Distributor Meiji SBY","order_qty":20,"harga":380000,"status":"segera","approved":False,"photo":"susu","color":"#6a8878"},
        {"id":4,"nama":"Kue & Snack Matcha","ket":"Restock Senin & Kamis","stok":4,"satuan":"pcs","min":10,"lead":"Hari H","supplier":"Toko Kue Lokal SBY","order_qty":20,"harga":200000,"status":"segera","approved":False,"photo":"kue","color":"#7a5838"},
        {"id":5,"nama":"Cup & Packaging","ket":"Supplier lokal Surabaya","stok":380,"satuan":"pcs","min":100,"lead":"1–2 hari","supplier":"Supplier Lokal SBY","order_qty":500,"harga":250000,"status":"aman","approved":False,"photo":"packaging","color":"#5a6858"},
    ]

if "bazar_list" not in st.session_state:
    st.session_state.bazar_list = [
        {"id":1,"nama":"Bazar Grand City Mall","lokasi":"Grand City Mall, Surabaya","tanggal":date.today()+timedelta(days=5),"tema":"Premium / Mall","prediksi_cup":55,"butuh_matcha":280,"butuh_susu":6,"confirmed":False,"photo":"bazar_mall"},
        {"id":2,"nama":"Workshop Cafe Unair","lokasi":"Cafe Unair, Surabaya","tanggal":date.today()+timedelta(days=18),"tema":"Campuran","prediksi_cup":30,"butuh_matcha":160,"butuh_susu":4,"confirmed":False,"photo":"bazar_kencana"},
    ]

if "orders" not in st.session_state:
    st.session_state.orders = []

if "cal_offset" not in st.session_state:
    st.session_state.cal_offset = 0

tren = {"Minggu":["Mg 1","Mg 2","Mg 3","Mg 4"],"Grab":[78,92,71,105],"Bazar":[35,68,0,82]}

def hari_habis(item):
    rate={"g":45,"L":1.2,"pcs":3}
    return max(1,int(item["stok"]/max(rate.get(item["satuan"],1),0.1)))

def photo_tag(key, h, ph_text="MIMA MATCHA", ph_color="#253528", cls=""):
    url = PHOTOS.get(key,"")
    if url:
        return f'<img src="{url}" style="width:100%;height:{h}px;object-fit:cover;display:block;{cls}">'
    return f'<div style="width:100%;height:{h}px;background:{ph_color};display:flex;align-items:center;justify-content:center;flex-direction:column;gap:4px;"><span style="font-family:Fraunces,serif;font-size:15px;font-weight:900;color:#eae4d8;text-align:center;letter-spacing:0.04em;padding:12px;">{ph_text}</span></div>'

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="background:#16231a;padding:26px 20px 22px;margin:-1rem -1rem 0;">
        <div style="font-size:10px;font-weight:700;letter-spacing:0.2em;text-transform:uppercase;color:#4a7a55;margin-bottom:8px;">Inventory System</div>
        <div style="font-family:'Fraunces',serif;font-size:34px;font-weight:900;color:#f0ebe0;line-height:1.1;">Mima<br>Matcha</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    kritis = sum(1 for i in st.session_state.inventory if i["status"]=="kritis" and not i["approved"])
    segera  = sum(1 for i in st.session_state.inventory if i["status"]=="segera" and not i["approved"])
    if kritis:
        st.markdown(f'<div class="as as-d"><div class="as-ico">⚠</div><div><div class="as-t" style="color:#f0ebe0;">{kritis} item kritis</div><div class="as-d2" style="color:#a0b8a4;">Perlu order segera</div></div></div>', unsafe_allow_html=True)
    if segera:
        st.markdown(f'<div class="as as-w"><div class="as-ico">↯</div><div><div class="as-t" style="color:#f0ebe0;">{segera} item perlu diorder</div><div class="as-d2" style="color:#a0b8a4;">Dalam waktu dekat</div></div></div>', unsafe_allow_html=True)
    if not kritis and not segera:
        st.markdown('<div class="as as-g"><div class="as-ico">✓</div><div><div class="as-t" style="color:#f0ebe0;">Semua stok aman</div><div class="as-d2" style="color:#a0b8a4;">Tidak ada yang perlu diorder</div></div></div>', unsafe_allow_html=True)

    st.divider()
    st.markdown(f'<p style="font-size:11px;color:#4a7a55;margin:0;">Update: {datetime.now().strftime("%d %b %Y, %H:%M")}</p>', unsafe_allow_html=True)
    st.markdown('<p style="font-size:11px;color:#4a7a55;margin-top:4px;">Grab Merchant + Spreadsheet</p>', unsafe_allow_html=True)
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    if st.button("↻  Sinkron Data", use_container_width=True):
        st.toast("Data berhasil disinkronkan ✓")
    st.divider()
    page = st.radio("", ["Overview","Inventori","Planner Bazar","Supplier"], label_visibility="collapsed")

# ═══════════════════════════════════════════════════════════
# OVERVIEW
# ═══════════════════════════════════════════════════════════
if page == "Overview":
    today = datetime.now()
    st.markdown(f"""
    <div class="hero">
      <div style="display:flex;justify-content:space-between;align-items:flex-end;flex-wrap:wrap;gap:16px;">
        <div>
          <div class="hero-eyebrow">Mima Matcha</div>
          <div class="hero-title">Selamat pagi,<br>Kak Melody</div>
          <div class="hero-sub">{today.strftime('%A, %d %B %Y')}</div>
        </div>
        <div style="text-align:right;">
          <div class="hero-date-num">{today.strftime('%d')}</div>
          <div class="hero-date-txt">{today.strftime('%B %Y')}</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    for item in st.session_state.inventory:
        if item["status"]=="kritis" and not item["approved"]:
            st.markdown(f"""
            <div class="as as-d">
              <div class="as-ico">⚠</div>
              <div>
                <div class="as-t">{item['nama']} — Stok hampir habis</div>
                <div class="as-d2">Sisa <strong>{item['stok']}{item['satuan']}</strong> · Estimasi habis dalam ~{hari_habis(item)} hari · Waktu pengiriman dari supplier: <strong>{item['lead']}</strong><br>Disarankan order {item['order_qty']}{item['satuan']} sekarang (~Rp {item['harga']:,})</div>
              </div>
            </div>""", unsafe_allow_html=True)
            c1,c2,c3,_ = st.columns([1.3,1.1,1.1,2.5])
            with c1:
                if st.button("Setuju & Order", key=f"ov_ok_{item['id']}", type="primary"):
                    item["approved"]=True
                    st.session_state.orders.append({"item":item["nama"],"qty":f"{item['order_qty']}{item['satuan']}","supplier":item["supplier"],"waktu":datetime.now().strftime("%H:%M")})
                    st.toast(f"Order {item['nama']} dikonfirmasi ✓"); st.rerun()
            with c2:
                if st.button("Edit Jumlah", key=f"ov_ed_{item['id']}"): st.toast("Buka halaman Inventori untuk edit")
            with c3:
                if st.button("Tunda 2 Hari", key=f"ov_td_{item['id']}"): st.toast("Ditunda 2 hari")

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
    st.markdown('<div class="slabel">Status stok sekarang</div>', unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    for col,acc,num,unit,lbl,sub,scls in zip([c1,c2,c3,c4],
        ["#b04828","#2a6840","#8a6010","#2a6840"],
        ["420","1.8","12","Rp 8,4jt"],["g","kg","L",""],
        ["Matcha Ceremonial","Matcha Grade 2","Susu Meiji","Pemasukan Bulan Ini"],
        ["⚠ Kritis — ~9 hari","✓ Aman ~28 hari","Perlu order 5 hari lagi","Naik 12% bulan ini"],
        ["red","grn","ylw","grn"]):
        with col:
            st.markdown(f"""
            <div class="sc">
              <div class="sc-bar" style="background:{acc}"></div>
              <div class="sc-lbl">{lbl}</div>
              <div class="sc-num">{num}<span class="sc-unit"> {unit}</span></div>
              <div class="sc-sub {scls}">{sub}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:24px'></div>", unsafe_allow_html=True)
    col_l, col_r = st.columns([3,2])

    with col_l:
        st.markdown('<div class="slabel">Yang perlu diperhatikan hari ini</div>', unsafe_allow_html=True)
        alerts = [
            ("d","⚠","Matcha Ceremonial — Stok kritis","Sisa 420g, diperkirakan habis sekitar 2 Juli. Waktu pengiriman dari Jepang 14–21 hari. Disarankan order 1kg sekarang.",1),
            ("w","↯","Susu Meiji — Order mingguan","Jadwal order Meiji jatuh dalam 5 hari. Pertimbangkan tambah 3L untuk bazar Sabtu.",3),
            ("i","📅","Bazar GM Sabtu — Persiapan stok","Perkiraan 45–60 cup terjual. Siapkan matcha 200g + susu 5L.",None),
            ("g","🌿","Jadwal ganti varian matcha","Panen musim gugur Uji (Oktober) akan tersedia. Mulai informasikan ke pelanggan setia bulan depan.",None),
        ]
        for atype,icon,title,desc,iid in alerts:
            st.markdown(f'<div class="as as-{atype}"><div class="as-ico">{icon}</div><div><div class="as-t">{title}</div><div class="as-d2">{desc}</div></div></div>', unsafe_allow_html=True)
            if iid:
                item = next((i for i in st.session_state.inventory if i["id"]==iid),None)
                if item and not item["approved"]:
                    b1,b2 = st.columns([1,1])
                    with b1:
                        if st.button("Setuju", key=f"al_ok_{iid}", type="primary"):
                            item["approved"]=True
                            st.session_state.orders.append({"item":item["nama"],"qty":f"{item['order_qty']}{item['satuan']}","supplier":item["supplier"],"waktu":datetime.now().strftime("%H:%M")})
                            st.toast("Dikonfirmasi ✓"); st.rerun()
                    with b2:
                        if st.button("Nanti", key=f"al_no_{iid}"): st.toast("Dilewati untuk sekarang")
                elif item and item["approved"]:
                    st.success("Sudah dikonfirmasi ✓")

        st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
        st.markdown('<div class="slabel">Tren penjualan 4 minggu terakhir</div>', unsafe_allow_html=True)
        df = pd.DataFrame(tren)
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Grab",x=df["Minggu"],y=df["Grab"],marker_color="#16231a",width=0.3,marker_line_width=0))
        fig.add_trace(go.Bar(name="Bazar",x=df["Minggu"],y=df["Bazar"],marker_color="#5aaa70",width=0.3,marker_line_width=0))
        fig.update_layout(barmode="group",plot_bgcolor="#fff",paper_bgcolor="#fff",
            margin=dict(l=10,r=10,t=10,b=10),height=210,
            legend=dict(orientation="h",yanchor="bottom",y=1.02,xanchor="right",x=1,font=dict(size=11,color="#4a6050",family="Inter")),
            yaxis=dict(gridcolor="#f0ece4",color="#9aaa9a",tickfont=dict(size=10,family="Inter")),
            xaxis=dict(color="#9aaa9a",tickfont=dict(size=12,family="Inter")),
            font=dict(family="Inter",size=11,color="#1a1a18"))
        st.markdown('<div class="cw">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div>', unsafe_allow_html=True)

    with col_r:
        st.markdown('<div class="slabel">Review pagi</div>', unsafe_allow_html=True)
        st.markdown('<div class="rp">', unsafe_allow_html=True)
        st.markdown('<div class="rp-title">3 hal perlu<br>direview<br>hari ini</div>', unsafe_allow_html=True)
        for icon,judul,sub,iid in [
            ("⚠","Order matcha ceremonial 1kg","Rp 580.000 · Shizuoka Direct · estimasi tiba 10–14 Jul",1),
            ("↯","Tambah 3L susu Meiji","Ekstra untuk bazar GM Sabtu",3),
            ("🍪","Restock kue — Senin ini","Jadwal reguler · sisa 4 pcs",4),
        ]:
            item = next((i for i in st.session_state.inventory if i["id"]==iid),None)
            st.markdown(f'<div class="ri"><div class="ri-t">{icon} {judul}</div><div class="ri-s">{sub}</div></div>', unsafe_allow_html=True)
            if item and not item["approved"]:
                b1,b2 = st.columns(2)
                with b1:
                    if st.button("Setuju", key=f"rv_ok_{iid}", type="primary"):
                        item["approved"]=True
                        st.session_state.orders.append({"item":item["nama"],"qty":f"{item['order_qty']}{item['satuan']}","supplier":item["supplier"],"waktu":datetime.now().strftime("%H:%M")})
                        st.toast("Dikonfirmasi ✓"); st.rerun()
                with b2:
                    if st.button("Lewati", key=f"rv_no_{iid}"): st.toast("Dilewati")
            elif item and item["approved"]:
                st.success("Sudah dikonfirmasi ✓")
        st.markdown('</div>', unsafe_allow_html=True)

        if st.session_state.orders:
            st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
            st.markdown('<div class="slabel">Order yang dikonfirmasi hari ini</div>', unsafe_allow_html=True)
            for o in st.session_state.orders:
                st.markdown(f'<div class="ri"><div class="ri-t">✓ {o["item"]}</div><div class="ri-s">{o["qty"]} · {o["supplier"]} · {o["waktu"]}</div></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# INVENTORI
# ═══════════════════════════════════════════════════════════
elif page == "Inventori":
    st.markdown('<div style="height:20px"></div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Fraunces,serif;font-size:50px;font-weight:900;color:#1a1a18;line-height:1.05;">Inventori<br><span style="font-size:17px;font-weight:600;color:#7a9a80;letter-spacing:0.14em;text-transform:uppercase;font-family:Inter,sans-serif;">Bahan Baku</span></div>', unsafe_allow_html=True)
    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)

    st.markdown('<div class="slabel">Persentase stok vs kebutuhan minimum</div>', unsafe_allow_html=True)
    items_s = sorted(st.session_state.inventory, key=lambda x: x["stok"]/max(x["min"],1))
    fig2 = go.Figure()
    for item in items_s:
        pct = min(100, int(item["stok"]/max(item["min"],1)*100))
        color = "#b04828" if item["status"]=="kritis" else "#8a6010" if item["status"]=="segera" else "#2a6840"
        fig2.add_trace(go.Bar(name=item["nama"],x=[pct],y=[item["nama"]],orientation="h",
            marker_color=color,marker_line_width=0,width=0.52,
            text=f'{pct}% · {item["stok"]}{item["satuan"]}',
            textposition="inside",textfont=dict(color="#f0ebe0",size=11,family="Inter")))
    fig2.update_layout(showlegend=False,plot_bgcolor="#fff",paper_bgcolor="#fff",
        margin=dict(l=10,r=10,t=10,b=10),height=210,
        xaxis=dict(range=[0,130],gridcolor="#f0ece4",ticksuffix="%",tickfont=dict(size=10,family="Inter"),color="#9aaa9a"),
        yaxis=dict(tickfont=dict(size=12,family="Inter"),color="#1a1a18"),
        font=dict(family="Inter"),barmode="overlay")
    fig2.add_vline(x=100,line_dash="dot",line_color="#c8c0b0",line_width=1.5)
    st.markdown('<div class="cw">', unsafe_allow_html=True)
    st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar":False})
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)
    st.markdown('<div class="slabel">Detail semua bahan baku</div>', unsafe_allow_html=True)

    cols3 = st.columns(3)
    for idx, item in enumerate(st.session_state.inventory):
        with cols3[idx%3]:
            pclass = "pd" if item["status"]=="kritis" else "pw" if item["status"]=="segera" else "pg"
            ptxt   = "KRITIS" if item["status"]=="kritis" else ("SEGERA" if item["status"]=="segera" else "AMAN")
            url    = PHOTOS.get(item["photo"],"")
            img_tag = f'<img src="{url}" style="width:100%;height:150px;object-fit:cover;display:block;">' if url else f'<div style="width:100%;height:150px;background:{item["color"]};display:flex;align-items:center;justify-content:center;"><span style="font-family:Fraunces,serif;font-size:14px;font-weight:900;color:#eae4d8;text-align:center;padding:12px;letter-spacing:0.04em;">MIMA MATCHA<br>{item["nama"].upper()}</span></div>'
            st.markdown(f"""
            <div class="ic">
                {img_tag}
                <div class="ic-b">
                    <div class="ic-n">{item['nama']}</div>
                    <div class="ic-s">{item['ket']}</div>
                    <div class="ic-num">{item['stok']}<span class="ic-u"> {item['satuan']}</span></div>
                    <span class="pill {pclass}">{ptxt}</span>
                    <div class="ic-m">Lead time: {item['lead']} &nbsp;·&nbsp; Min: {item['min']}{item['satuan']}</div>
                </div>
            </div>""", unsafe_allow_html=True)

            if not item["approved"]:
                nq = st.number_input("Qty",value=item["order_qty"],step=100 if item["satuan"]=="g" else 1,key=f"qty_{item['id']}",label_visibility="collapsed")
                item["order_qty"]=nq
                b1,b2=st.columns(2)
                with b1:
                    if st.button("Konfirmasi Order", key=f"io_{item['id']}", type="primary"):
                        item["approved"]=True
                        st.session_state.orders.append({"item":item["nama"],"qty":f"{item['order_qty']}{item['satuan']}","supplier":item["supplier"],"waktu":datetime.now().strftime("%H:%M")})
                        st.toast(f"Order {item['nama']} dikonfirmasi ✓"); st.rerun()
                with b2:
                    if st.button("Lewati", key=f"in_{item['id']}"): st.toast("Dilewati")
            else:
                st.success("Sudah dikonfirmasi ✓")
                if st.button("Reset", key=f"ir_{item['id']}"): item["approved"]=False; st.rerun()

    st.divider()
    with st.expander("+ Tambah bahan baku baru"):
        with st.form("ft"):
            c1,c2,c3=st.columns(3)
            with c1: nb=st.text_input("Nama"); kb=st.text_input("Keterangan")
            with c2: sb=st.number_input("Stok saat ini",min_value=0,value=0); ub=st.selectbox("Satuan",["g","kg","L","pcs"]); mb=st.number_input("Stok minimum",min_value=0,value=100)
            with c3: sp=st.text_input("Supplier"); lb=st.text_input("Waktu pengiriman",value="1–3 hari"); hb=st.number_input("Estimasi harga order (Rp)",min_value=0,value=100000)
            if st.form_submit_button("Tambah",type="primary") and nb:
                stb="kritis" if sb<mb*0.5 else "segera" if sb<mb else "aman"
                nid=max(i["id"] for i in st.session_state.inventory)+1
                st.session_state.inventory.append({"id":nid,"nama":nb,"ket":kb,"stok":sb,"satuan":ub,"min":mb,"lead":lb,"supplier":sp,"order_qty":mb,"harga":hb,"status":stb,"approved":False,"photo":"","color":"#3a6040"})
                st.toast(f"{nb} ditambahkan ✓"); st.rerun()

# ═══════════════════════════════════════════════════════════
# PLANNER BAZAR
# ═══════════════════════════════════════════════════════════
elif page == "Planner Bazar":
    st.markdown('<div style="height:20px"></div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Fraunces,serif;font-size:50px;font-weight:900;color:#1a1a18;line-height:1.05;">Planner<br><span style="font-size:17px;font-weight:600;color:#7a9a80;letter-spacing:0.14em;text-transform:uppercase;font-family:Inter,sans-serif;">Jadwal Bazar</span></div>', unsafe_allow_html=True)
    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    col_cal, col_ev = st.columns([1, 1.8])

    with col_cal:
        st.markdown('<div class="slabel">Kalender</div>', unsafe_allow_html=True)
        today = date.today()
        offset = st.session_state.cal_offset
        # Compute target month
        target_month = today.month + offset
        target_year = today.year + (target_month - 1) // 12
        target_month = ((target_month - 1) % 12) + 1
        target_date = date(target_year, target_month, 1)

        bazar_dates = {b["tanggal"] for b in st.session_state.bazar_list}
        weeks = monthcalendar(target_year, target_month)

        cal = f'<div class="cal">'
        cal += f'<div class="cal-nav"><div class="cal-month">{target_date.strftime("%B %Y").upper()}</div></div>'
        cal += '<div class="cal-grid">'
        for d in ["SEN","SEL","RAB","KAM","JUM","SAB","MIN"]:
            cal += f'<div class="ch">{d}</div>'
        for week in weeks:
            for day in week:
                if day==0:
                    cal += '<div class="cd"></div>'
                else:
                    d = date(target_year, target_month, day)
                    cls = "cd-today" if d==today else "cd-bazar" if d in bazar_dates else ""
                    lbl = "🍵" if d in bazar_dates else str(day)
                    cal += f'<div class="cd {cls}">{lbl}</div>'
        cal += '</div>'
        cal += '<div class="cal-leg">'
        cal += '<div class="cal-leg-i"><div class="cal-dot" style="background:#5aaa70"></div>Hari ini</div>'
        cal += '<div class="cal-leg-i"><div class="cal-dot" style="background:#16231a"></div>Bazar</div>'
        cal += '</div></div>'
        st.markdown(cal, unsafe_allow_html=True)

        c1,c2 = st.columns(2)
        with c1:
            if st.button("← Bulan lalu", use_container_width=True):
                st.session_state.cal_offset -= 1; st.rerun()
        with c2:
            if st.button("Bulan depan →", use_container_width=True):
                st.session_state.cal_offset += 1; st.rerun()

    with col_ev:
        st.markdown('<div class="slabel">Event bazar mendatang</div>', unsafe_allow_html=True)
        today = date.today()
        for bazar in st.session_state.bazar_list:
            dl = (bazar["tanggal"]-today).days
            badge = "BESOK!" if dl<=1 else f"{dl} HARI LAGI"
            url = PHOTOS.get(bazar["photo"],"")
            img_tag = f'<img src="{url}" style="width:100%;height:200px;object-fit:cover;display:block;">' if url else f'<div style="width:100%;height:200px;background:#253528;display:flex;align-items:center;justify-content:center;"><span style="font-family:Fraunces,serif;font-size:18px;font-weight:900;color:#eae4d8;letter-spacing:0.04em;text-align:center;">MIMA MATCHA<br><span style="font-size:12px;color:#5aaa70;font-family:Inter,sans-serif;">{bazar["lokasi"].upper()}</span></span></div>'
            st.markdown(f"""
            <div class="bc">
                {img_tag}
                <div class="bc-b">
                    <span class="bc-badge">{badge}</span>
                    <div class="bc-title">{bazar['nama']}</div>
                    <div class="bc-m">📍 {bazar['lokasi']}<br>📅 {bazar['tanggal'].strftime('%d %B %Y')}<br>🏷 {bazar['tema']}</div>
                    <div class="bst-row">
                        <div class="bst"><div class="bst-n">{bazar['prediksi_cup']}</div><div class="bst-l">Cup</div></div>
                        <div class="bst"><div class="bst-n">{bazar['butuh_matcha']}g</div><div class="bst-l">Matcha</div></div>
                        <div class="bst"><div class="bst-n">{bazar['butuh_susu']}L</div><div class="bst-l">Susu</div></div>
                    </div>
                </div>
            </div>""", unsafe_allow_html=True)

            cek = next((i for i in st.session_state.inventory if "Ceremonial" in i["nama"]),None)
            if cek:
                sisa = cek["stok"]-bazar["butuh_matcha"]
                if sisa<0: st.error(f"Stok matcha kurang {abs(sisa)}g!")
                else: st.success(f"Stok cukup · sisa {sisa}g setelah bazar")
            if not bazar["confirmed"]:
                if st.button("Konfirmasi Stok", key=f"bz_{bazar['id']}", type="primary"):
                    bazar["confirmed"]=True; st.toast("Stok dikonfirmasi ✓"); st.rerun()
            else:
                st.success("Stok sudah dikonfirmasi ✓")
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    st.divider()
    st.markdown('<div class="slabel">Tambah bazar baru</div>', unsafe_allow_html=True)
    with st.form("fbz"):
        c1,c2=st.columns(2)
        with c1: nb=st.text_input("Nama event"); lb=st.text_input("Lokasi"); tb=st.date_input("Tanggal",value=date.today()+timedelta(days=14))
        with c2: tmb=st.selectbox("Tema",["Premium / Mall","Ekonomis / Perumahan","Campuran"]); pb=st.number_input("Estimasi pengunjung",min_value=10,max_value=500,value=50)
        if st.form_submit_button("Tambah Bazar",type="primary") and nb:
            m=1.2 if "Premium" in tmb else 0.8
            pc=int(pb*m*0.4)
            nid=max(b["id"] for b in st.session_state.bazar_list)+1
            ph="bazar_mall" if "Mall" in tmb else "bazar_perumahan"
            st.session_state.bazar_list.append({"id":nid,"nama":nb,"lokasi":lb,"tanggal":tb,"tema":tmb,"prediksi_cup":pc,"butuh_matcha":pc*5,"butuh_susu":round(pc*0.12,1),"confirmed":False,"photo":ph})
            st.toast(f"Bazar {nb} ditambahkan ✓"); st.rerun()

# ═══════════════════════════════════════════════════════════
# SUPPLIER
# ═══════════════════════════════════════════════════════════
elif page == "Supplier":
    st.markdown('<div style="height:20px"></div>', unsafe_allow_html=True)
    st.markdown('<div style="font-family:Fraunces,serif;font-size:50px;font-weight:900;color:#1a1a18;line-height:1.05;">Supplier<br><span style="font-size:17px;font-weight:600;color:#7a9a80;letter-spacing:0.14em;text-transform:uppercase;font-family:Inter,sans-serif;">& Waktu Pengiriman</span></div>', unsafe_allow_html=True)
    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    suppliers = [
        {"nama":"Shizuoka Direct","asal":"🇯🇵 Jepang","bahan":"Matcha Ceremonial","lead":"14–21 hari","kontak":"shizuoka@example.com","status":"kritis","desc":"Supplier utama matcha ceremonial grade premium dari Shizuoka, Jepang. Panen setahun sekali — timing pembelian sangat penting agar tidak kehabisan stok.","photo":"sup_mc"},
        {"nama":"Uji Matcha Co.","asal":"🇯🇵 Jepang","bahan":"Matcha Jepang Grade 2","lead":"7–14 hari","kontak":"uji@example.com","status":"aman","desc":"Matcha grade 2 untuk penggunaan harian. Kualitas konsisten dan bisa jadi alternatif saat ceremonial grade sedang dalam pengiriman.","photo":"sup_mg"},
        {"nama":"Distributor Meiji SBY","asal":"🇮🇩 Lokal","bahan":"Susu Meiji","lead":"1–2 hari","kontak":"meiji-sby@example.com","status":"segera","desc":"Distributor lokal Surabaya dengan pengiriman cepat 1–2 hari. Order dilakukan bulanan, namun stok perlu dicek tiap minggu terutama menjelang bazar.","photo":"sup_su"},
        {"nama":"Toko Kue Lokal SBY","asal":"🇮🇩 Lokal","bahan":"Kue & Snack Matcha","lead":"Hari H","kontak":"(031) 555-xxxx","status":"segera","desc":"Dibeli langsung untuk menjaga kesegaran. Jadwal restock setiap Senin dan Kamis. Tidak bisa stok terlalu jauh karena produk mudah basi.","photo":"sup_ku"},
        {"nama":"Supplier Packaging SBY","asal":"🇮🇩 Lokal","bahan":"Cup & Packaging","lead":"1–2 hari","kontak":"pack-sby@example.com","status":"aman","desc":"Supplier cup, tutup, dan packaging lokal Surabaya. Stok selalu aman dengan minimal order 500 pcs. Pengiriman cepat dan harga stabil.","photo":"sup_pk"},
    ]

    st.markdown('<div class="slabel">Semua supplier</div>', unsafe_allow_html=True)
    for sup in suppliers:
        scls = "pd" if sup["status"]=="kritis" else "pw" if sup["status"]=="segera" else "pg"
        stxt = "PERLU ORDER" if sup["status"]=="kritis" else "SEGERA ORDER" if sup["status"]=="segera" else "STOK AMAN"
        url  = PHOTOS.get(sup["photo"],"")
        clr  = {"sup_mc":"#253528","sup_mg":"#3a6040","sup_su":"#6a8878","sup_ku":"#7a5838","sup_pk":"#5a6858"}.get(sup["photo"],"#253528")
        img_tag = f'<img src="{url}" style="width:120px;min-height:120px;object-fit:cover;flex-shrink:0;">' if url else f'<div style="width:120px;min-height:120px;background:{clr};display:flex;align-items:center;justify-content:center;flex-shrink:0;"><span style="font-family:Fraunces,serif;font-size:12px;font-weight:900;color:#eae4d8;text-align:center;padding:8px;letter-spacing:0.04em;">MIMA<br>MATCHA</span></div>'
        st.markdown(f"""
        <div class="spc">
            {img_tag}
            <div class="spc-b">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">
                    <div><div class="spc-t">{sup['nama']}</div><div class="spc-s">{sup['asal']} · {sup['bahan']}</div></div>
                    <span class="pill {scls}" style="flex-shrink:0;margin-top:2px;">{stxt}</span>
                </div>
                <div class="spc-d">{sup['desc']}</div>
                <div class="spc-f">
                    <span class="sp-lead">⏱ {sup['lead']}</span>
                    <span style="font-size:11px;color:#9aaa9a;">{sup['kontak']}</span>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.divider()
    st.markdown('<div class="slabel">Update waktu pengiriman</div>', unsafe_allow_html=True)
    with st.form("fl"):
        c1,c2=st.columns(2)
        with c1: se=st.selectbox("Supplier",[s["nama"] for s in suppliers]); lb=st.text_input("Waktu pengiriman baru (contoh: 10–14 hari)")
        with c2: cb=st.text_area("Catatan",height=80)
        if st.form_submit_button("Simpan",type="primary"):
            st.toast(f"Waktu pengiriman {se} diupdate ke '{lb}' ✓")
