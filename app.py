import streamlit as st
import simpy
import random
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import pandas as pd
from dataclasses import dataclass
from typing import List

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="DES · Piket Kantin IT Del",
    page_icon="🍱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  GLOBAL CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500;700&family=Inter:wght@300;400;500;600&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #080c14;
    color: #c9d1e3;
}

.stApp {
    background: #080c14;
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(56,189,248,0.06), transparent),
        radial-gradient(ellipse 60% 40% at 90% 80%, rgba(99,102,241,0.05), transparent);
}

section[data-testid="stSidebar"] {
    background: #0c1220 !important;
    border-right: 1px solid rgba(255,255,255,0.05) !important;
}
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {
    color: #7a8aaa !important;
    font-size: 0.78rem !important;
    font-family: 'Inter', sans-serif !important;
}

#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header    { visibility: hidden; }
.stDeployButton { display: none; }

::-webkit-scrollbar { width: 4px; height: 4px; }
::-webkit-scrollbar-track { background: #0c1220; }
::-webkit-scrollbar-thumb { background: #1e3050; border-radius: 4px; }

/* ── Hero ── */
.hero-wrap {
    padding: 2rem 0 1.5rem;
    margin-bottom: 0.5rem;
}
.hero-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.66rem;
    font-weight: 500;
    letter-spacing: 3px;
    color: #38bdf8;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    gap: 8px;
}
.hero-eyebrow::before {
    content: '';
    display: inline-block;
    width: 24px;
    height: 1px;
    background: #38bdf8;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.7rem;
    font-weight: 800;
    color: #f0f6ff;
    line-height: 1.05;
    letter-spacing: -1.5px;
    margin-bottom: 0.6rem;
}
.hero-title .grad {
    background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    font-size: 0.86rem;
    color: #3d5070;
    letter-spacing: 0.2px;
}
.hero-line {
    width: 100%;
    height: 1px;
    background: linear-gradient(90deg, rgba(56,189,248,0.35), rgba(129,140,248,0.15), transparent);
    margin-top: 1.6rem;
}

/* ── Flow Banner ── */
.flow-banner {
    background: rgba(13,21,38,0.85);
    border: 1px solid rgba(56,189,248,0.1);
    border-radius: 14px;
    padding: 0.9rem 1.4rem;
    display: flex;
    align-items: center;
    gap: 4px;
    margin-bottom: 1.6rem;
    flex-wrap: wrap;
}
.flow-step {
    display: flex;
    align-items: center;
    gap: 10px;
    flex: 1;
    min-width: 130px;
    padding: 4px 0;
}
.flow-num {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.flow-text { font-size: 0.78rem; color: #6a7a99; font-weight: 500; line-height: 1.4; }
.flow-arrow { color: rgba(255,255,255,0.08); font-size: 1rem; margin: 0 4px; flex-shrink: 0; }

/* ── KPI Grid ── */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.kpi-card {
    background: linear-gradient(145deg, #0e1828 0%, #0a1220 100%);
    border: 1px solid rgba(255,255,255,0.055);
    border-radius: 16px;
    padding: 1.3rem 1.4rem 1.1rem;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 16px 16px 0 0;
}
.kpi-card.c1::before { background: linear-gradient(90deg, #38bdf8, transparent); }
.kpi-card.c2::before { background: linear-gradient(90deg, #818cf8, transparent); }
.kpi-card.c3::before { background: linear-gradient(90deg, #34d399, transparent); }
.kpi-card.c4::before { background: linear-gradient(90deg, #f59e0b, transparent); }

.kpi-icon  { font-size: 1.3rem; margin-bottom: 0.5rem; display: block; }
.kpi-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #2d4060;
    margin-bottom: 0.25rem;
}
.kpi-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.1rem;
    font-weight: 800;
    line-height: 1;
    letter-spacing: -1px;
    margin-bottom: 0.2rem;
}
.kpi-card.c1 .kpi-value { color: #38bdf8; }
.kpi-card.c2 .kpi-value { color: #818cf8; }
.kpi-card.c3 .kpi-value { color: #34d399; }
.kpi-card.c4 .kpi-value { color: #f59e0b; }
.kpi-unit { font-size: 0.7rem; color: #243448; }
.kpi-chip {
    position: absolute;
    top: 1.1rem;
    right: 1.1rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.58rem;
    background: rgba(56,189,248,0.08);
    color: #38bdf8;
    border: 1px solid rgba(56,189,248,0.15);
    border-radius: 20px;
    padding: 2px 8px;
}

/* ── Section Head ── */
.sec-head {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 1rem;
    margin-top: 0.2rem;
}
.sec-head-dot  { width: 6px; height: 6px; border-radius: 50%; background: #38bdf8; flex-shrink: 0; }
.sec-head-line { flex: 1; height: 1px; background: rgba(255,255,255,0.04); }
.sec-head-lbl  {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #273548;
    white-space: nowrap;
}

/* ── Panel ── */
.panel {
    background: linear-gradient(145deg, #0e1828 0%, #0a1220 100%);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 16px;
    padding: 1.4rem 1.5rem;
}

/* ── Util bars ── */
.util-item { margin-bottom: 1.05rem; }
.util-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 5px;
}
.util-name { font-size: 0.77rem; color: #7a8aaa; font-weight: 500; }
.util-pct-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.63rem;
    font-weight: 700;
    padding: 2px 9px;
    border-radius: 20px;
}
.util-pct-pill.low    { background: rgba(52,211,153,0.1);  color: #34d399; border: 1px solid rgba(52,211,153,0.2); }
.util-pct-pill.med    { background: rgba(245,158,11,0.1);  color: #f59e0b; border: 1px solid rgba(245,158,11,0.2); }
.util-pct-pill.high   { background: rgba(248,113,113,0.1); color: #f87171; border: 1px solid rgba(248,113,113,0.2); }
.util-track { background: rgba(255,255,255,0.04); border-radius: 100px; height: 5px; overflow: hidden; }
.util-fill  { height: 100%; border-radius: 100px; }
.util-sub   { font-size: 0.63rem; color: #1e3050; margin-top: 4px; font-family: 'JetBrains Mono', monospace; }

/* ── Stage rows ── */
.stage-row {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 0.75rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.03);
}
.stage-row:last-child { border-bottom: none; }
.stage-dot { width: 7px; height: 7px; border-radius: 50%; flex-shrink: 0; }
.stage-name { flex: 1; font-size: 0.78rem; color: #5a6a88; font-weight: 500; }
.stage-bar-bg { width: 55px; background: rgba(255,255,255,0.04); border-radius: 4px; height: 3px; overflow: hidden; }
.stage-bar-fill { height: 100%; border-radius: 4px; }
.stage-val  { font-family: 'JetBrains Mono', monospace; font-size: 0.92rem; font-weight: 700; color: #c9d1e3; }
.stage-unit { font-family: 'JetBrains Mono', monospace; font-size: 0.62rem; color: #1e3050; margin-left: 2px; }

/* ── Sidebar brand ── */
.sb-brand {
    background: linear-gradient(135deg, #0e1828, #090f1c);
    border-bottom: 1px solid rgba(255,255,255,0.05);
    padding: 1.3rem 1.1rem 0.9rem;
    margin-bottom: 0.4rem;
}
.sb-brand-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 800;
    color: #e2e8f8 !important;
    letter-spacing: -0.3px;
    line-height: 1.3;
}
.sb-brand-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.58rem !important;
    color: #38bdf8 !important;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-top: 3px;
    display: block;
}
.sb-section {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.58rem !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    color: #1a2e48 !important;
    padding: 0.4rem 0 0.2rem;
    display: block;
}
.sb-div { height: 1px; background: rgba(255,255,255,0.04); margin: 0.7rem 0; }

.total-badge {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 6px 12px;
    border-radius: 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 700;
    margin-top: 6px;
    width: 100%;
}
.total-badge.ok   { background: rgba(52,211,153,0.08);  color: #34d399; border: 1px solid rgba(52,211,153,0.18); }
.total-badge.warn { background: rgba(245,158,11,0.08);  color: #f59e0b; border: 1px solid rgba(245,158,11,0.18); }
.total-badge.over { background: rgba(248,113,113,0.08); color: #f87171; border: 1px solid rgba(248,113,113,0.18); }

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #0ea5e9, #6366f1) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px !important;
    padding: 0.65rem 1rem !important;
    width: 100% !important;
    box-shadow: 0 4px 20px rgba(14,165,233,0.18) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 28px rgba(14,165,233,0.32) !important;
}

/* ── Expander ── */
details summary {
    background: rgba(14,22,40,0.7) !important;
    border: 1px solid rgba(255,255,255,0.05) !important;
    border-radius: 10px !important;
    color: #5a6a88 !important;
    font-size: 0.78rem !important;
    font-family: 'Inter', sans-serif !important;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 2rem 0 1rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    color: #141e2e;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

hr { border-color: rgba(255,255,255,0.04) !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SIMULATION ENGINE
# ─────────────────────────────────────────────
@dataclass
class Config:
    NUM_MEJA: int = 60
    MAHASISWA_PER_MEJA: int = 6
    NUM_PETUGAS_LAUK: int = 7
    NUM_PETUGAS_ANGKAT: int = 6
    NUM_PETUGAS_NASI: int = 7
    OMPRENG_PER_TRIP: int = 7
    MIN_LAUK: float = 0.5
    MAX_LAUK: float = 1.0
    MIN_ANGKAT: float = 0.33
    MAX_ANGKAT: float = 1.0
    MIN_NASI: float = 0.5
    MAX_NASI: float = 1.0
    START_HOUR: int = 7
    START_MINUTE: int = 0
    RANDOM_SEED: int = 42

    @property
    def NUM_OMPRENG(self) -> int:
        return self.NUM_MEJA * self.MAHASISWA_PER_MEJA


class PiketKantinDES:
    def __init__(self, config: Config):
        self.config = config
        self.env = simpy.Environment()
        self.staff_lauk  = simpy.Resource(self.env, capacity=config.NUM_PETUGAS_LAUK)
        self.staff_nasi  = simpy.Resource(self.env, capacity=config.NUM_PETUGAS_NASI)
        self.data_ompreng: List[dict] = []
        self.waktu_mulai  = datetime(2024, 1, 1, config.START_HOUR, config.START_MINUTE)
        self.antrian_angkat = simpy.Container(self.env, capacity=99999, init=0)
        self.angkat_events: dict = {}
        self.trip_log: List[dict] = []
        random.seed(config.RANDOM_SEED)
        np.random.seed(config.RANDOM_SEED)

    def waktu_ke_jam(self, t: float) -> datetime:
        return self.waktu_mulai + timedelta(minutes=t)

    def petugas_angkat_loop(self, petugas_id: int):
        BATCH = self.config.OMPRENG_PER_TRIP
        trip_num = 0
        while True:
            yield self.antrian_angkat.get(1)
            extra = min(self.antrian_angkat.level, BATCH - 1)
            if extra > 0:
                yield self.antrian_angkat.get(extra)
            batch_size = 1 + extra

            t_trip_mulai  = self.env.now
            durasi_angkat = random.uniform(self.config.MIN_ANGKAT, self.config.MAX_ANGKAT)
            yield self.env.timeout(durasi_angkat)
            t_trip_selesai = self.env.now

            sisa = batch_size
            for oid, info in list(self.angkat_events.items()):
                if sisa == 0:
                    break
                if not info['event'].triggered:
                    info['durasi']  = durasi_angkat
                    info['t_tiba'] = t_trip_selesai
                    info['event'].succeed()
                    sisa -= 1

            self.trip_log.append({
                'petugas_id'  : petugas_id,
                'trip'        : trip_num,
                'batch_size'  : batch_size,
                'durasi'      : durasi_angkat,
                't_mulai'     : t_trip_mulai,
                't_selesai'   : t_trip_selesai,
            })
            trip_num += 1

    def proses_ompreng(self, ompreng_id: int):
        t_start = self.env.now

        # ── TAHAP 1: Isi lauk ──
        with self.staff_lauk.request() as req:
            yield req
            t_lauk_mulai   = self.env.now
            durasi_lauk    = random.uniform(self.config.MIN_LAUK, self.config.MAX_LAUK)
            yield self.env.timeout(durasi_lauk)
            t_lauk_selesai = self.env.now

        # ── TAHAP 2: Antri → tunggu diangkat ──
        t_antri_mulai = self.env.now
        ev = self.env.event()
        self.angkat_events[ompreng_id] = {'event': ev, 'durasi': 0.0, 't_tiba': 0.0}
        yield self.antrian_angkat.put(1)
        yield ev
        durasi_angkat       = self.angkat_events[ompreng_id]['durasi']
        t_angkat_selesai    = self.angkat_events[ompreng_id]['t_tiba']
        waktu_tunggu_angkat = t_angkat_selesai - t_antri_mulai

        # ── TAHAP 3: Tambah nasi ──
        with self.staff_nasi.request() as req:
            yield req
            t_nasi_mulai   = self.env.now
            durasi_nasi    = random.uniform(self.config.MIN_NASI, self.config.MAX_NASI)
            yield self.env.timeout(durasi_nasi)
            t_nasi_selesai = self.env.now

        self.data_ompreng.append({
            'ompreng_id'        : ompreng_id,
            'meja'              : ompreng_id // self.config.MAHASISWA_PER_MEJA + 1,
            't_mulai'           : t_start,
            't_selesai'         : t_nasi_selesai,
            'durasi_lauk'       : durasi_lauk,
            'durasi_angkat'     : durasi_angkat,
            'tunggu_angkat'     : waktu_tunggu_angkat,
            'durasi_nasi'       : durasi_nasi,
            'total_waktu'       : t_nasi_selesai - t_start,
            'jam_selesai'       : self.waktu_ke_jam(t_nasi_selesai),
        })

    def run_simulation(self):
        for p in range(self.config.NUM_PETUGAS_ANGKAT):
            self.env.process(self.petugas_angkat_loop(p))
        for i in range(self.config.NUM_OMPRENG):
            self.env.process(self.proses_ompreng(i))
        self.env.run()
        return self.analyze_results()

    def analyze_results(self):
        if not self.data_ompreng:
            return None, None
        df = pd.DataFrame(self.data_ompreng)
        T  = df['t_selesai'].max()
        r  = {
            'total_ompreng'         : len(df),
            'total_meja'            : self.config.NUM_MEJA,
            'waktu_selesai_menit'   : T,
            'jam_selesai'           : self.waktu_ke_jam(T),
            'avg_durasi_lauk'       : df['durasi_lauk'].mean(),
            'avg_durasi_angkat'     : df['durasi_angkat'].mean(),
            'avg_tunggu_angkat'     : df['tunggu_angkat'].mean(),
            'avg_durasi_nasi'       : df['durasi_nasi'].mean(),
            'avg_total_waktu'       : df['total_waktu'].mean(),
            'max_total_waktu'       : df['total_waktu'].max(),
            'utilisasi_lauk'        : df['durasi_lauk'].sum()  / (T * self.config.NUM_PETUGAS_LAUK)   * 100,
            'utilisasi_angkat'      : sum(t['durasi'] for t in self.trip_log) / (T * self.config.NUM_PETUGAS_ANGKAT) * 100 if self.trip_log else 0,
            'utilisasi_nasi'        : df['durasi_nasi'].sum()  / (T * self.config.NUM_PETUGAS_NASI)   * 100,
            'total_trip'            : len(self.trip_log),
            'avg_batch_size'        : sum(t['batch_size'] for t in self.trip_log) / len(self.trip_log) if self.trip_log else 0,
        }
        return r, df


# ─────────────────────────────────────────────
#  SENSITIVITY
# ─────────────────────────────────────────────
def run_sensitivity(meja=60, mhs=6):
    scenarios = [
        {"label": "Baseline · 7-6-7",      "lauk": 7,  "angkat": 6,  "nasi": 7},
        {"label": "Fokus Lauk · 10-5-5",   "lauk": 10, "angkat": 5,  "nasi": 5},
        {"label": "Fokus Angkat · 5-10-5", "lauk": 5,  "angkat": 10, "nasi": 5},
        {"label": "Fokus Nasi · 5-5-10",   "lauk": 5,  "angkat": 5,  "nasi": 10},
        {"label": "Merata · 7-7-6",        "lauk": 7,  "angkat": 7,  "nasi": 6},
        {"label": "Minimal Angkat · 8-4-8","lauk": 8,  "angkat": 4,  "nasi": 8},
    ]
    rows = []
    for sc in scenarios:
        cfg = Config(NUM_MEJA=meja, MAHASISWA_PER_MEJA=mhs,
                     NUM_PETUGAS_LAUK=sc["lauk"], NUM_PETUGAS_ANGKAT=sc["angkat"],
                     NUM_PETUGAS_NASI=sc["nasi"])
        m = PiketKantinDES(cfg)
        r, _ = m.run_simulation()
        if r:
            rows.append({
                'Skenario'     : sc["label"],
                'Lauk'         : sc["lauk"],
                'Angkat'       : sc["angkat"],
                'Nasi'         : sc["nasi"],
                'Σ Petugas'    : sc["lauk"] + sc["angkat"] + sc["nasi"],
                'Jam Selesai'  : r['jam_selesai'].strftime('%H:%M'),
                'Durasi (mnt)' : round(r['waktu_selesai_menit'], 2),
                'Avg/Ompreng'  : round(r['avg_total_waktu'], 3),
                'Util Lauk %'  : round(r['utilisasi_lauk'], 1),
                'Util Angkat %': round(r['utilisasi_angkat'], 1),
                'Util Nasi %'  : round(r['utilisasi_nasi'], 1),
            })
    return pd.DataFrame(rows)


# ─────────────────────────────────────────────
#  CHARTS — premium dark
#  FIX: removed invalid `letter_spacing` kwarg from fig.text()
# ─────────────────────────────────────────────
def make_charts(df, model, results):
    cfg = model.config
    T   = df['t_selesai'].max()

    BG    = '#080c14'
    PANEL = '#0c1525'
    GRID  = '#111d30'
    TEXT  = '#3a4a65'
    LITE  = '#7a8aaa'
    C1, C2, C3 = '#38bdf8', '#818cf8', '#34d399'
    WARN, DANG = '#f59e0b', '#f87171'

    plt.rcParams.update({
        'figure.facecolor': BG, 'axes.facecolor': PANEL,
        'axes.edgecolor': GRID, 'axes.labelcolor': LITE,
        'xtick.color': TEXT, 'ytick.color': TEXT,
        'text.color': LITE, 'grid.color': GRID, 'grid.linewidth': 0.7,
    })

    fig = plt.figure(figsize=(16, 10), facecolor=BG)
    gs  = gridspec.GridSpec(2, 3, figure=fig,
                             left=0.06, right=0.97,
                             top=0.91, bottom=0.08,
                             hspace=0.50, wspace=0.35)

    # ── Header strip (letter_spacing removed — not valid in matplotlib) ──
    fig.text(0.06, 0.965, 'S I M U L A T I O N   A N A L Y T I C S   R E P O R T',
             fontsize=7.5, color=TEXT, fontfamily='monospace',
             ha='left', va='top')
    fig.text(0.97, 0.965,
             f"n={len(df)} ompreng · seed={cfg.RANDOM_SEED} · T={T:.1f} mnt",
             fontsize=7, color=TEXT, fontfamily='monospace',
             ha='right', va='top')

    util_vals = [
        df['durasi_lauk'].sum()  / (T * cfg.NUM_PETUGAS_LAUK)  * 100,
        results['utilisasi_angkat'],
        df['durasi_nasi'].sum()  / (T * cfg.NUM_PETUGAS_NASI)  * 100,
    ]

    def sa(ax, title, xlabel='', ylabel=''):
        ax.set_facecolor(PANEL)
        for sp in ax.spines.values():
            sp.set_color(GRID); sp.set_linewidth(0.7)
        ax.grid(True, color=GRID, linewidth=0.7)
        ax.set_title(title, fontsize=8, color='#5a6a88', pad=9,
                     fontfamily='monospace', loc='left')
        if xlabel: ax.set_xlabel(xlabel, fontsize=7.5, labelpad=5)
        if ylabel: ax.set_ylabel(ylabel, fontsize=7.5, labelpad=5)
        ax.tick_params(labelsize=7, length=3)

    # ① Histogram
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.hist(df['total_waktu'], bins=28, color=C1, alpha=0.12, edgecolor='none')
    ax1.hist(df['total_waktu'], bins=28, histtype='step', edgecolor=C1, linewidth=0.55, alpha=0.65)
    mv = df['total_waktu'].mean()
    ax1.axvline(mv, color=C1, linewidth=1.4, linestyle='--', alpha=0.8)
    ylim = ax1.get_ylim()
    ax1.text(mv + 0.05, ylim[1] * 0.88, f'μ = {mv:.2f}', fontsize=7, color=C1, fontfamily='monospace')
    sa(ax1, '01 / DISTRIBUSI WAKTU', 'menit', 'frekuensi')

    # ② Stacked bar durasi
    ax2 = fig.add_subplot(gs[0, 1])
    avg_l = df['durasi_lauk'].mean()
    avg_a = df['durasi_angkat'].mean()
    avg_n = df['durasi_nasi'].mean()
    bw = 0.32
    ax2.bar(0, avg_l, bw, color=C1, alpha=0.82, label='Isi Lauk')
    ax2.bar(0, avg_a, bw, bottom=avg_l, color=C2, alpha=0.82, label='Angkat')
    ax2.bar(0, avg_n, bw, bottom=avg_l + avg_a, color=C3, alpha=0.82, label='Tambah Nasi')
    ax2.set_xticks([])
    ax2.legend(fontsize=7.5, framealpha=0, labelcolor=LITE)
    total_avg = avg_l + avg_a + avg_n
    ax2.text(0, total_avg + 0.03, f'{total_avg:.2f} mnt',
             ha='center', fontsize=8, color='#c9d1e3', fontweight='bold', fontfamily='monospace')
    sa(ax2, '02 / RATA-RATA DURASI / TAHAP', ylabel='menit')

    # ③ Scatter timeline
    ax3 = fig.add_subplot(gs[0, 2])
    sc3 = ax3.scatter(df['ompreng_id'], df['t_selesai'],
                      c=df['total_waktu'], cmap='cool', s=5, alpha=0.65, linewidths=0)
    cb = fig.colorbar(sc3, ax=ax3, pad=0.02, fraction=0.04)
    cb.ax.tick_params(labelsize=6.5, colors=TEXT)
    cb.set_label('total waktu (mnt)', fontsize=7, color=TEXT)
    sa(ax3, '03 / TIMELINE PENYELESAIAN', 'ID Ompreng', 'waktu selesai (mnt)')

    # ④ Utilisasi
    ax4 = fig.add_subplot(gs[1, 0])
    labels_u = ['Isi Lauk', 'Angkat\nOmpreng', 'Tambah\nNasi']
    colors_u  = [C1, C2, C3]
    y_pos     = [2, 1, 0]
    for y, val, color in zip(y_pos, util_vals, colors_u):
        ax4.barh(y, 100, height=0.42, color=GRID, alpha=1, zorder=1)
        ax4.barh(y, min(val, 100), height=0.42, color=color, alpha=0.78, zorder=2)
        ax4.text(min(val, 100) + 0.8, y, f'{val:.1f}%',
                 va='center', fontsize=7.5, color=color, fontfamily='monospace', fontweight='bold')
    ax4.axvline(100, color=DANG, linewidth=0.9, linestyle='--', alpha=0.5)
    ax4.set_xlim(0, 114)
    ax4.set_yticks(y_pos)
    ax4.set_yticklabels(['Nasi', 'Angkat', 'Lauk'], fontsize=8)
    sa(ax4, '04 / UTILISASI PETUGAS', 'utilisasi (%)')

    # ⑤ Avg waktu per meja
    ax5 = fig.add_subplot(gs[1, 1])
    mg = df.groupby('meja')['total_waktu'].mean().reset_index()
    ax5.fill_between(mg['meja'], mg['total_waktu'], alpha=0.12, color=C2)
    ax5.plot(mg['meja'], mg['total_waktu'], color=C2, linewidth=1.2, alpha=0.88)
    ax5.axhline(mg['total_waktu'].mean(), color=C2, linestyle='--', linewidth=0.8, alpha=0.45)
    sa(ax5, '05 / AVG WAKTU PER MEJA', 'nomor meja', 'rata-rata waktu (mnt)')

    # ⑥ Cumulative throughput
    ax6 = fig.add_subplot(gs[1, 2])
    ds  = df.sort_values('t_selesai')
    ax6.fill_between(ds['t_selesai'], range(1, len(ds) + 1), alpha=0.1, color=C3)
    ax6.plot(ds['t_selesai'], range(1, len(ds) + 1), color=C3, linewidth=1.4)
    ideal_x = np.linspace(0, T, 100)
    ideal_y = ideal_x / T * len(df)
    ax6.plot(ideal_x, ideal_y, color=WARN, linewidth=0.8, linestyle=':', alpha=0.55, label='linear ideal')
    ax6.legend(fontsize=7, framealpha=0, labelcolor=LITE)
    sa(ax6, '06 / CUMULATIVE THROUGHPUT', 'waktu (mnt)', 'ompreng selesai')

    return fig


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-brand">
        <div class="sb-brand-title">Piket Kantin<br>IT Del</div>
        <div class="sb-brand-sub">DES · SimPy Engine</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<span class="sb-section">🍽  Kapasitas Kantin</span>', unsafe_allow_html=True)
    num_meja     = st.slider("Jumlah Meja",      10, 120, 60, 5)
    mhs_per_meja = st.slider("Mahasiswa / Meja",  1,  10,  6)
    st.caption(f"→ Total ompreng: **{num_meja * mhs_per_meja}**")

    st.markdown('<div class="sb-div"></div>', unsafe_allow_html=True)
    st.markdown('<span class="sb-section">👷  Alokasi Petugas</span>', unsafe_allow_html=True)
    num_lauk   = st.slider("Isi Lauk",       1, 15, 7)
    num_angkat = st.slider("Angkat Ompreng", 1, 15, 6)
    num_nasi   = st.slider("Tambah Nasi",    1, 15, 7)

    st.markdown('<div class="sb-div"></div>', unsafe_allow_html=True)
    st.markdown('<span class="sb-section">📦  Kapasitas Angkut</span>', unsafe_allow_html=True)
    ompreng_per_trip = st.slider("Ompreng per Trip (1 petugas)", min_value=1, max_value=15, value=7)
    st.caption(f"→ 1 petugas angkat bawa **{ompreng_per_trip}** ompreng sekaligus")

    total_ptgs = num_lauk + num_angkat + num_nasi
    badge_cls  = "ok" if total_ptgs == 20 else ("warn" if total_ptgs < 20 else "over")
    badge_icon = "✓" if total_ptgs == 20 else ("↓" if total_ptgs < 20 else "↑")
    st.markdown(f"""
    <div class="total-badge {badge_cls}">
        {badge_icon}&nbsp; {total_ptgs} petugas
        {"· referensi ✓" if total_ptgs == 20 else "· target: 20"}
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="sb-div"></div>', unsafe_allow_html=True)
    st.markdown('<span class="sb-section">⏱  Distribusi Waktu (mnt)</span>', unsafe_allow_html=True)
    with st.expander("Isi Lauk"):
        min_lauk = st.number_input("Min", value=0.5,  step=0.05, key="ml", format="%.2f")
        max_lauk = st.number_input("Max", value=1.0,  step=0.05, key="xl", format="%.2f")
    with st.expander("Angkat Ompreng"):
        min_angkat = st.number_input("Min", value=0.33, step=0.05, key="ma", format="%.2f")
        max_angkat = st.number_input("Max", value=1.0,  step=0.05, key="xa", format="%.2f")
    with st.expander("Tambah Nasi"):
        min_nasi = st.number_input("Min", value=0.5,  step=0.05, key="mn", format="%.2f")
        max_nasi = st.number_input("Max", value=1.0,  step=0.05, key="xn", format="%.2f")

    st.markdown('<div class="sb-div"></div>', unsafe_allow_html=True)
    st.markdown('<span class="sb-section">⚙  Lainnya</span>', unsafe_allow_html=True)
    seed = st.number_input("Random Seed", value=42, step=1)

    st.markdown("<br>", unsafe_allow_html=True)
    run_btn = st.button("▶  JALANKAN SIMULASI")


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-eyebrow">Discrete Event Simulation</div>
    <h1 class="hero-title">Sistem Piket <span class="grad">Kantin IT Del</span></h1>
    <p class="hero-sub">Analisis distribusi ompreng berbasis antrian & sumber daya terbatas · SimPy Engine</p>
    <div class="hero-line"></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="flow-banner">
    <div class="flow-step">
        <div class="flow-num" style="background:rgba(56,189,248,0.1);color:#38bdf8;border:1px solid rgba(56,189,248,0.22);">①</div>
        <div class="flow-text">Isi Lauk ke<br><strong style="color:#c9d1e3;">Ompreng</strong></div>
    </div>
    <div class="flow-arrow">→</div>
    <div class="flow-step">
        <div class="flow-num" style="background:rgba(129,140,248,0.1);color:#818cf8;border:1px solid rgba(129,140,248,0.22);">②</div>
        <div class="flow-text">Angkat ke<br><strong style="color:#c9d1e3;">Meja</strong></div>
    </div>
    <div class="flow-arrow">→</div>
    <div class="flow-step">
        <div class="flow-num" style="background:rgba(52,211,153,0.1);color:#34d399;border:1px solid rgba(52,211,153,0.22);">③</div>
        <div class="flow-text">Tambahkan<br><strong style="color:#c9d1e3;">Nasi</strong></div>
    </div>
    <div class="flow-arrow" style="opacity:0;">→</div>
    <div class="flow-step" style="min-width:180px;justify-content:flex-end;">
        <div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;color:#1e3050;text-align:right;line-height:1.8;">
            Paralel · SimPy Resource Queue<br>
            Antrian per tahap secara independen
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── RUN ──
if run_btn or 'sim_results' not in st.session_state:
    with st.spinner("Menjalankan simulasi DES…"):
        cfg = Config(
            NUM_MEJA=num_meja, MAHASISWA_PER_MEJA=mhs_per_meja,
            NUM_PETUGAS_LAUK=num_lauk, NUM_PETUGAS_ANGKAT=num_angkat, NUM_PETUGAS_NASI=num_nasi,
            OMPRENG_PER_TRIP=ompreng_per_trip,
            MIN_LAUK=min_lauk, MAX_LAUK=max_lauk,
            MIN_ANGKAT=min_angkat, MAX_ANGKAT=max_angkat,
            MIN_NASI=min_nasi, MAX_NASI=max_nasi,
            RANDOM_SEED=int(seed),
        )
        model = PiketKantinDES(cfg)
        results, df = model.run_simulation()
        st.session_state.update({'sim_results': results, 'sim_df': df, 'sim_model': model})

results = st.session_state.get('sim_results')
df      = st.session_state.get('sim_df')
model   = st.session_state.get('sim_model')

if results and df is not None:
    cfg = model.config

    # ── KPI ──
    jam_str = results['jam_selesai'].strftime('%H:%M')
    dur_str = f"{results['waktu_selesai_menit']:.1f}"
    avg_str = f"{results['avg_total_waktu']:.2f}"

    st.markdown(f"""
    <div class="kpi-grid">
        <div class="kpi-card c1">
            <span class="kpi-icon">🕐</span>
            <div class="kpi-label">Jam Selesai</div>
            <div class="kpi-value">{jam_str}</div>
            <div class="kpi-unit">WIB · mulai 07:00</div>
            <div class="kpi-chip">WIB</div>
        </div>
        <div class="kpi-card c2">
            <span class="kpi-icon">⏱</span>
            <div class="kpi-label">Durasi Total</div>
            <div class="kpi-value">{dur_str}</div>
            <div class="kpi-unit">menit simulasi</div>
            <div class="kpi-chip">MENIT</div>
        </div>
        <div class="kpi-card c3">
            <span class="kpi-icon">📦</span>
            <div class="kpi-label">Avg / Ompreng</div>
            <div class="kpi-value">{avg_str}</div>
            <div class="kpi-unit">menit per ompreng</div>
            <div class="kpi-chip">AVG</div>
        </div>
        <div class="kpi-card c4">
            <span class="kpi-icon">🍱</span>
            <div class="kpi-label">Total Ompreng</div>
            <div class="kpi-value">{results['total_ompreng']}</div>
            <div class="kpi-unit">{cfg.NUM_MEJA} meja × {cfg.MAHASISWA_PER_MEJA} mhs</div>
            <div class="kpi-chip">UNIT</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── UTIL + DURASI ──
    def sec_head(label):
        st.markdown(f"""
        <div class="sec-head">
            <div class="sec-head-dot"></div>
            <div class="sec-head-lbl">{label}</div>
            <div class="sec-head-line"></div>
        </div>""", unsafe_allow_html=True)

    col_l, col_r = st.columns(2, gap="medium")

    with col_l:
        sec_head("Utilisasi Petugas per Tahap")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        util_data = [
            ("Petugas Isi Lauk",       results['utilisasi_lauk'],   "#38bdf8", cfg.NUM_PETUGAS_LAUK),
            ("Petugas Angkat Ompreng", results['utilisasi_angkat'], "#818cf8", cfg.NUM_PETUGAS_ANGKAT),
            ("Petugas Tambah Nasi",    results['utilisasi_nasi'],   "#34d399", cfg.NUM_PETUGAS_NASI),
        ]
        for name, pct, color, n_staff in util_data:
            pill_cls = "low" if pct < 70 else ("med" if pct < 90 else "high")
            fill_pct = min(pct, 100)
            st.markdown(f"""
            <div class="util-item">
                <div class="util-header">
                    <span class="util-name">{name}</span>
                    <span class="util-pct-pill {pill_cls}">{pct:.1f}%</span>
                </div>
                <div class="util-track">
                    <div class="util-fill" style="width:{fill_pct}%;background:linear-gradient(90deg,{color}88,{color});"></div>
                </div>
                <div class="util-sub">{n_staff} petugas aktif</div>
            </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_r:
        sec_head("Rata-rata Durasi per Tahap")
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        stage_data = [
            ("Isi Lauk",       results['avg_durasi_lauk'],   "#38bdf8"),
            ("Angkat Ompreng", results['avg_durasi_angkat'], "#818cf8"),
            ("Tambah Nasi",    results['avg_durasi_nasi'],   "#34d399"),
        ]
        max_d = max(v for _, v, _ in stage_data)
        for name, val, color in stage_data:
            bp = val / max_d * 100
            st.markdown(f"""
            <div class="stage-row">
                <div class="stage-dot" style="background:{color};box-shadow:0 0 5px {color}70;"></div>
                <div class="stage-name">{name}</div>
                <div class="stage-bar-bg"><div class="stage-bar-fill" style="width:{bp}%;background:{color};"></div></div>
                <div><span class="stage-val">{val:.3f}</span><span class="stage-unit">mnt</span></div>
            </div>""", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="margin-top:1rem;padding-top:0.9rem;border-top:1px solid rgba(255,255,255,0.04);
                    display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:0.72rem;color:#1e3050;font-family:'JetBrains Mono',monospace;">MAX / ompreng</span>
            <span style="font-family:'Syne',sans-serif;font-size:1.15rem;font-weight:800;color:#c9d1e3;">
                {results['max_total_waktu']:.3f}
                <span style="font-size:0.62rem;color:#1e3050;font-family:'JetBrains Mono',monospace;">mnt</span>
            </span>
        </div>""", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="margin-top:0.8rem;padding:0.8rem 1rem;background:rgba(129,140,248,0.06);
                    border:1px solid rgba(129,140,248,0.15);border-radius:8px;">
            <div style="font-size:0.65rem;color:#4a5568;font-family:'JetBrains Mono',monospace;
                        text-transform:uppercase;letter-spacing:2px;margin-bottom:0.5rem;">📦 Statistik Angkut Batch</div>
            <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.5rem;">
                <div style="text-align:center;">
                    <div style="font-size:1.2rem;font-weight:800;color:#818cf8;font-family:'Syne',sans-serif;">{results['total_trip']}</div>
                    <div style="font-size:0.65rem;color:#4a5568;">total trip</div>
                </div>
                <div style="text-align:center;">
                    <div style="font-size:1.2rem;font-weight:800;color:#818cf8;font-family:'Syne',sans-serif;">{results['avg_batch_size']:.1f}</div>
                    <div style="font-size:0.65rem;color:#4a5568;">ompreng/trip</div>
                </div>
                <div style="text-align:center;">
                    <div style="font-size:1.2rem;font-weight:800;color:#818cf8;font-family:'Syne',sans-serif;">{results['avg_tunggu_angkat']:.2f}</div>
                    <div style="font-size:0.65rem;color:#4a5568;">avg tunggu (mnt)</div>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── CHARTS ──
    st.markdown("<br>", unsafe_allow_html=True)
    sec_head("Visualisasi Analitik Simulasi")
    with st.spinner("Merender grafik…"):
        fig = make_charts(df, model, results)
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    # ── SENSITIVITY ──
    st.markdown("<br>", unsafe_allow_html=True)
    sec_head("Analisis Sensitivitas Skenario")
    with st.expander("▸  Tampilkan perbandingan 6 skenario alokasi petugas", expanded=False):
        with st.spinner("Menjalankan 6 skenario…"):
            sens_df = run_sensitivity(meja=num_meja, mhs=mhs_per_meja)
        st.dataframe(
            sens_df.style
                .background_gradient(subset=['Durasi (mnt)', 'Avg/Ompreng'], cmap='RdYlGn_r')
                .background_gradient(subset=['Util Lauk %', 'Util Angkat %', 'Util Nasi %'], cmap='YlOrRd')
                .format({'Durasi (mnt)': '{:.2f}', 'Avg/Ompreng': '{:.3f}',
                         'Util Lauk %': '{:.1f}', 'Util Angkat %': '{:.1f}', 'Util Nasi %': '{:.1f}'}),
            use_container_width=True, hide_index=True,
        )

    # ── RAW DATA ──
    st.markdown("<br>", unsafe_allow_html=True)
    sec_head("Data Mentah Simulasi")
    with st.expander("▸  Lihat tabel data per ompreng", expanded=False):
        disp = df[['ompreng_id','meja','durasi_lauk','durasi_angkat','durasi_nasi','total_waktu','jam_selesai']].copy()
        disp.columns = ['ID','Meja','Lauk (mnt)','Angkat (mnt)','Nasi (mnt)','Total (mnt)','Jam Selesai']
        disp['Jam Selesai'] = disp['Jam Selesai'].apply(lambda x: x.strftime('%H:%M:%S'))
        for c in ['Lauk (mnt)','Angkat (mnt)','Nasi (mnt)','Total (mnt)']:
            disp[c] = disp[c].round(4)
        st.dataframe(disp, use_container_width=True, hide_index=True)

# ── FOOTER ──
st.markdown("""
<div class="footer">
    Discrete Event Simulation &nbsp;·&nbsp; SimPy &nbsp;·&nbsp;
    Institut Teknologi Del &nbsp;·&nbsp; 2024–2026
</div>
""", unsafe_allow_html=True)