import streamlit as st
import streamlit.components.v1 as components
import pickle
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
import re
import requests
from bs4 import BeautifulSoup

st.set_page_config(
    page_title="HoaksDetect",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@400;600;700;800&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; color: #111111; }

html, body, [data-testid="stAppViewContainer"] {
    background: #ffffff !important;
    color: #111111 !important;
    font-family: 'Syne', sans-serif;
}

[data-testid="stAppViewContainer"] > .main > div {
    padding-top: 2rem;
    padding-bottom: 4rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

h1, h2, h3 { font-family: 'Syne', sans-serif; font-weight: 800; letter-spacing: -0.03em; }

.wordmark {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.15rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #111111;
    opacity: .35;
    margin-bottom: 2rem;
}

.hero-title {
    font-size: clamp(1.8rem, 4vw, 2.8rem);
    font-weight: 800;
    line-height: 1.08;
    letter-spacing: -0.04em;
    color: #111111;
    margin-bottom: .4rem;
}
.hero-sub {
    font-family: 'DM Mono', monospace;
    font-size: .72rem;
    letter-spacing: .12em;
    text-transform: uppercase;
    color: #111111;
    margin-bottom: 2rem;
}

hr.thin {
    border: none;
    border-top: 1px solid #f0e8ef;
    margin: 1.5rem 0;
}

.sec-label {
    font-family: 'DM Mono', monospace;
    font-size: .68rem;
    letter-spacing: .16em;
    text-transform: uppercase;
    color: #111111;
    margin-bottom: .85rem;
}

textarea, .stTextArea textarea {
    background: #fdf8fc !important;
    border: 1px solid #f0e8ef !important;
    border-radius: 6px !important;
    color: #111111 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .88rem !important;
    resize: vertical;
    transition: border-color .2s;
}
textarea:focus, .stTextArea textarea:focus {
    border-color: #e8a0bf !important;
    outline: none !important;
    box-shadow: none !important;
}

.stTextInput input {
    background: #fdf8fc !important;
    border: 1px solid #f0e8ef !important;
    border-radius: 6px !important;
    color: #111111 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .88rem !important;
}
.stTextInput input:focus {
    border-color: #e8a0bf !important;
    box-shadow: none !important;
}

.stButton > button {
    background: #fdf0f6 !important;
    border: 1px solid #e8a0bf !important;
    color: #111111 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .78rem !important;
    letter-spacing: .12em !important;
    text-transform: uppercase !important;
    padding: .65rem 1.6rem !important;
    border-radius: 4px !important;
    cursor: pointer;
    transition: all .2s !important;
    white-space: nowrap !important;
    width: auto !important;
    min-width: fit-content !important;
}
.stButton > button:hover {
    background: #fae0ee !important;
    border-color: #d87aaa !important;
    color: #111111 !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    border-bottom: 1px solid #f0e8ef !important;
    gap: 0 !important;
    padding: 0 !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    color: #111111 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .72rem !important;
    letter-spacing: .12em !important;
    text-transform: uppercase !important;
    padding: .6rem 1.2rem !important;
    margin-bottom: -1px;
    transition: all .2s !important;
}
.stTabs [aria-selected="true"] {
    color: #111111 !important;
    border-bottom-color: #e8a0bf !important;
    background: transparent !important;
}

.result-card {
    border: 1px solid #f0e8ef;
    border-radius: 6px;
    padding: 1.4rem 1.6rem;
    margin: 1.2rem 0;
    background: #fdf8fc;
}
.result-verdict {
    font-size: clamp(1.8rem, 4vw, 2.4rem);
    font-weight: 800;
    letter-spacing: -0.04em;
    line-height: 1;
    margin-bottom: .5rem;
}
.verdict-hoaks  { color: #d94f6e; }
.verdict-fakta  { color: #3db87a; }
.result-meta {
    font-family: 'DM Mono', monospace;
    font-size: .68rem;
    letter-spacing: .1em;
    text-transform: uppercase;
    color: #111111;
    margin-bottom: 1.4rem;
}

.prob-row { margin-bottom: .9rem; }
.prob-label {
    font-family: 'DM Mono', monospace;
    font-size: .7rem;
    letter-spacing: .1em;
    text-transform: uppercase;
    color: #111111;
    display: flex;
    justify-content: space-between;
    margin-bottom: .35rem;
}
.prob-track {
    height: 3px;
    background: #f0e8ef;
    border-radius: 2px;
    overflow: hidden;
}
.prob-fill-fakta {
    height: 100%;
    background: #3db87a;
    border-radius: 2px;
}
.prob-fill-hoaks {
    height: 100%;
    background: #e8a0bf;
    border-radius: 2px;
}

.step-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: .6rem;
    margin: 1rem 0;
}
.step-pill {
    background: #fdf8fc;
    border: 1px solid #f0e8ef;
    border-radius: 4px;
    padding: .6rem .85rem;
    font-family: 'DM Mono', monospace;
    font-size: .65rem;
    letter-spacing: .1em;
    text-transform: uppercase;
    color: #111111;
    display: flex;
    align-items: center;
    gap: .5rem;
}
.step-pill.done { color: #111111; border-color: #f0e8ef; }
.step-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #e8c0d4;
    flex-shrink: 0;
}
.step-pill.done .step-dot { background: #e8a0bf; }

.info-box {
    background: #fdf8fc;
    border: 1px solid #f0e8ef;
    border-radius: 4px;
    padding: .85rem 1rem;
    margin: .8rem 0;
    font-family: 'DM Mono', monospace;
    font-size: .75rem;
    color: #111111;
    line-height: 1.7;
}
.info-box strong { color: #111111; font-weight: 500; }

.stRadio label, .stSelectbox label {
    color: #111111 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .75rem !important;
}

[data-testid="stFileUploader"] {
    background: #fdf8fc !important;
    border: 1px dashed #e8c0d4 !important;
    border-radius: 6px !important;
}

.stSuccess, .stError, .stWarning, .stInfo {
    background: #fdf8fc !important;
    border-radius: 4px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .8rem !important;
}

::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #ffffff; }
::-webkit-scrollbar-thumb { background: #f0e8ef; border-radius: 3px; }

.stSelectbox [data-baseweb="select"] > div {
    background: #fdf8fc !important;
    border: 1px solid #f0e8ef !important;
    border-radius: 6px !important;
    color: #111111 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: .82rem !important;
}

[data-testid="column"]:first-child {
    border-right: 1px solid #f0e8ef;
    padding-right: 2rem !important;
}
[data-testid="column"]:last-child {
    padding-left: 2rem !important;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def load_artifacts():
    errors = []
    model, tfidf = None, None
    try:
        with open(os.path.join(BASE_DIR, "model_naivebayes.pkl"), "rb") as f:
            model = pickle.load(f)
    except FileNotFoundError:
        errors.append("model_naivebayes.pkl not found")
    try:
        with open(os.path.join(BASE_DIR, "tfidf_vectorizer.pkl"), "rb") as f:
            tfidf = pickle.load(f)
    except FileNotFoundError:
        errors.append("tfidf_vectorizer.pkl not found")
    return model, tfidf, errors


@st.cache_resource(show_spinner=False)
def load_nlp():
    from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
    from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
    sw_factory = StopWordRemoverFactory()
    stopwords  = set(sw_factory.get_stop_words())
    stemmer    = StemmerFactory().create_stemmer()
    return stopwords, stemmer


def clean_text(teks: str) -> str:
    teks = teks.lower()
    teks = re.sub(r"http\S+|www\S+", " ", teks)
    teks = re.sub(r"[^a-z\s]", " ", teks)
    teks = re.sub(r"\s+", " ", teks).strip()
    return teks


def preprocess(teks: str, stopwords, stemmer) -> dict:
    original     = teks.strip()
    cleaned      = clean_text(original)
    tokens_raw   = cleaned.split()

    tokens_sw_removed = []
    tokens_sw_kept    = []
    for w in tokens_raw:
        if w in stopwords:
            tokens_sw_removed.append(w)
        else:
            tokens_sw_kept.append(w)

    stemmed_tokens = []
    stem_map = {}
    for w in tokens_sw_kept:
        s = stemmer.stem(w)
        stem_map[w] = s
        stemmed_tokens.append(s)

    after_stem = " ".join(stemmed_tokens)

    return {
        "original":           original,
        "cleaned":            cleaned,
        "tokens_raw":         tokens_raw,
        "tokens_sw_removed":  tokens_sw_removed,
        "tokens_sw_kept":     tokens_sw_kept,
        "stem_map":           stem_map,
        "stemmed_tokens":     stemmed_tokens,
        "after_stem":         after_stem,
        "removed_sw":         len(tokens_sw_removed),
    }


MODEL_METRICS = {
    "akurasi":  94.26,
    "presisi":  94.41,
    "recall":   94.26,
    "f1":       94.25,
    "cls": {
        "Non-Hoaks": {"precision": 0.92, "recall": 0.97, "f1": 0.95, "support": 2174},
        "Hoaks":     {"precision": 0.97, "recall": 0.91, "f1": 0.94, "support": 2007},
    },
    "cm": {"tn": 2117, "fp": 57, "fn": 183, "tp": 1824},
}


def predict(processed_text: str, model, tfidf) -> dict:
    vec   = tfidf.transform([processed_text])
    pred  = model.predict(vec)[0]
    prob  = model.predict_proba(vec)[0]

    feature_names = tfidf.get_feature_names_out()
    tfidf_scores  = vec.toarray()[0]
    nonzero_idx   = tfidf_scores.nonzero()[0]
    word_scores   = [(feature_names[i], tfidf_scores[i]) for i in nonzero_idx]
    word_scores.sort(key=lambda x: x[1], reverse=True)

    log_prob_fakta = model.feature_log_prob_[0]
    log_prob_hoaks = model.feature_log_prob_[1]

    word_nb_influence = []
    for word, tfidf_score in word_scores[:15]:
        if word in tfidf.vocabulary_:
            idx = tfidf.vocabulary_[word]
            lp_f = log_prob_fakta[idx]
            lp_h = log_prob_hoaks[idx]
            diff = lp_f - lp_h
            word_nb_influence.append({
                "word":     word,
                "tfidf":    tfidf_score,
                "lp_fakta": lp_f,
                "lp_hoaks": lp_h,
                "diff":     diff,
            })

    return {
        "label":             int(pred),
        "verdict":           "HOAKS" if pred == 1 else "FAKTA",
        "prob_fakta":        float(prob[0]) * 100,
        "prob_hoaks":        float(prob[1]) * 100,
        "word_scores":       word_scores[:10],
        "word_nb_influence": word_nb_influence,
    }


def fetch_url(url: str) -> str:
    headers = {"User-Agent": "Mozilla/5.0"}
    resp    = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    soup    = BeautifulSoup(resp.text, "html.parser")
    for tag in soup(["script", "style", "nav", "header", "footer"]):
        tag.decompose()
    artikel  = soup.find("article")
    paragraf = artikel.find_all("p") if artikel else soup.find_all("p")
    return " ".join(p.get_text(strip=True) for p in paragraf
                    if len(p.get_text(strip=True)) > 30)


def build_detail_html(result: dict, prep: dict) -> str:
    # Step 1 chips
    raw_preview = prep["tokens_raw"][:40]
    chips_raw   = "".join(f'<span class="token-chip">{w}</span>' for w in raw_preview)
    if len(prep["tokens_raw"]) > 40:
        chips_raw += f'<span class="token-chip muted">+{len(prep["tokens_raw"])-40} lagi</span>'

    # Step 2 chips
    chips_removed = "".join(
        f'<span class="token-chip removed">{w}</span>'
        for w in prep["tokens_sw_removed"][:30]
    ) or '<span class="muted-text">tidak ada</span>'
    chips_kept = "".join(
        f'<span class="token-chip kept">{w}</span>'
        for w in prep["tokens_sw_kept"][:30]
    )
    if len(prep["tokens_sw_kept"]) > 30:
        chips_kept += f'<span class="token-chip muted">+{len(prep["tokens_sw_kept"])-30} lagi</span>'

    # Step 3 stem pairs
    stem_chips = ""
    for orig, stem in list(prep["stem_map"].items())[:20]:
        changed_style = 'color:#111111' if orig != stem else 'color:#111111'
        stem_chips += (
            f'<span class="token-chip stem-chip">'
            f'{orig} <span style="color:#111111">&#8594;</span> '
            f'<span style="{changed_style}">{stem}</span>'
            f'</span>'
        )
    if len(prep["stem_map"]) > 20:
        stem_chips += f'<span class="token-chip muted">+{len(prep["stem_map"])-20} lagi</span>'

    # Step 4 TF-IDF rows
    tfidf_rows = ""
    if result["word_scores"]:
        max_score = result["word_scores"][0][1]
        for word, score in result["word_scores"]:
            pct = (score / max_score) * 100 if max_score > 0 else 0
            tfidf_rows += f"""
            <tr>
                <td class="td-word">{word}</td>
                <td class="td-bar">
                    <div class="bar-wrap">
                        <div class="bar-fill tfidf-bar" style="width:{pct:.0f}%"></div>
                    </div>
                </td>
                <td class="td-score">{score:.4f}</td>
            </tr>"""

    # Step 5 NB influence rows
    topword_rows = ""
    nb_class_bars = ""
    if result["word_nb_influence"]:
        max_abs_diff = max(abs(w["diff"]) for w in result["word_nb_influence"]) or 1
        for w in result["word_nb_influence"][:12]:
            d         = w["diff"]
            pct       = abs(d) / max_abs_diff * 100
            bar_color = "#3db87a" if d > 0 else "#e8a0bf"
            direction = "&#8594; Fakta" if d > 0 else "&#8594; Hoaks"
            topword_rows += f"""
            <div class="topword-row">
                <div class="topword-word">{w['word']}</div>
                <div class="bar-wrap flex1">
                    <div class="bar-fill" style="width:{pct:.0f}%;background:{bar_color}"></div>
                </div>
                <div class="topword-score">{direction}</div>
            </div>"""

        nb_class_bars = f"""
        <div style="margin-top:1rem">
            <div class="nb-class-row">
                <div class="nb-class-label fakta">Fakta</div>
                <div class="bar-wrap flex1">
                    <div class="bar-fill fakta-bar" style="width:{result['prob_fakta']:.1f}%;height:5px"></div>
                </div>
                <div class="nb-class-pct">{result['prob_fakta']:.1f}%</div>
            </div>
            <div class="nb-class-row">
                <div class="nb-class-label hoaks">Hoaks</div>
                <div class="bar-wrap flex1">
                    <div class="bar-fill hoaks-bar" style="width:{result['prob_hoaks']:.1f}%;height:5px"></div>
                </div>
                <div class="nb-class-pct">{result['prob_hoaks']:.1f}%</div>
            </div>
        </div>"""

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; color: #111111; }}
  body {{
    background: #ffffff;
    color: #111111;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    padding: 4px 2px 24px 2px;
  }}
  ::-webkit-scrollbar {{ width: 4px; }}
  ::-webkit-scrollbar-track {{ background: transparent; }}
  ::-webkit-scrollbar-thumb {{ background: #f0e8ef; border-radius: 2px; }}

  .panel-header {{
    font-size: .65rem;
    letter-spacing: .18em;
    text-transform: uppercase;
    color: #111111;
    margin-bottom: 1rem;
    padding-bottom: .6rem;
    border-bottom: 1px solid #f0e8ef;
  }}

  .nb-section {{
    margin: .7rem 0;
    border: 1px solid #f0e8ef;
    border-radius: 6px;
    overflow: hidden;
  }}
  .nb-section-header {{
    background: #fdf8fc;
    padding: .55rem .9rem;
    font-size: .62rem;
    letter-spacing: .16em;
    text-transform: uppercase;
    color: #111111;
    border-bottom: 1px solid #f0e8ef;
    display: flex;
    align-items: center;
    gap: .5rem;
  }}
  .nb-step-num {{
    background: #f0e8ef;
    color: #111111;
    width: 18px; height: 18px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: .6rem;
    flex-shrink: 0;
  }}
  .nb-section-body {{
    background: #ffffff;
    padding: .85rem .9rem;
  }}

  .hint {{
    font-size: .68rem;
    color: #111111;
    margin-bottom: .55rem;
    line-height: 1.5;
  }}
  .hint strong {{ color: #111111; font-weight: 500; }}

  .token-wrap {{
    display: flex;
    flex-wrap: wrap;
    gap: .3rem;
    margin-top: .3rem;
  }}
  .token-chip {{
    background: #fdf0f6;
    border: 1px solid #f0e8ef;
    border-radius: 3px;
    padding: .18rem .4rem;
    font-size: .68rem;
    color: #111111;
  }}
  .token-chip.removed {{
    background: #fff0f3;
    border-color: #f5c0cc;
    color: #111111;
    text-decoration: line-through;
  }}
  .token-chip.kept {{
    background: #f0faf4;
    border-color: #b0e4c0;
    color: #111111;
  }}
  .token-chip.stem-chip {{
    background: #fdf8fc;
    border: 1px solid #f0e8ef;
    color: #111111;
  }}
  .token-chip.muted {{ color: #111111; border-color: #f0e8ef; background: #fdf8fc; }}
  .muted-text {{ font-size: .68rem; color: #111111; }}

  .section-sublabel {{
    font-size: .62rem;
    letter-spacing: .1em;
    text-transform: uppercase;
    color: #111111;
    margin: .55rem 0 .3rem;
  }}

  table.tfidf {{ width: 100%; border-collapse: collapse; }}
  table.tfidf th {{
    color: #111111;
    letter-spacing: .1em;
    text-transform: uppercase;
    padding: .3rem .4rem;
    border-bottom: 1px solid #f0e8ef;
    text-align: left;
    font-weight: 400;
    font-size: .62rem;
  }}
  table.tfidf td {{ padding: .28rem .4rem; border-bottom: 1px solid #faf4f8; font-size: .68rem; color: #111111; }}
  .td-word {{ color: #111111 !important; }}
  .td-bar {{ width: 80px; }}
  .td-score {{ color: #111111 !important; text-align: right; }}

  .bar-wrap {{ background: #f0e8ef; border-radius: 2px; height: 3px; overflow: hidden; flex-shrink: 0; }}
  .bar-wrap.flex1 {{ flex: 1; }}
  .bar-fill {{ height: 100%; border-radius: 2px; }}
  .tfidf-bar {{ background: #e8a0bf; }}
  .fakta-bar {{ background: #3db87a; }}
  .hoaks-bar {{ background: #e8a0bf; }}

  .topword-row {{
    display: flex;
    align-items: center;
    gap: .6rem;
    padding: .32rem 0;
    border-bottom: 1px solid #faf4f8;
  }}
  .topword-word {{
    font-size: .7rem;
    color: #111111;
    width: 90px;
    flex-shrink: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }}
  .topword-score {{
    font-size: .62rem;
    color: #111111;
    width: 70px;
    text-align: right;
    flex-shrink: 0;
  }}

  .nb-class-row {{
    display: flex;
    align-items: center;
    gap: .8rem;
    padding: .45rem 0;
    border-bottom: 1px solid #faf4f8;
  }}
  .nb-class-label {{
    font-size: .68rem;
    letter-spacing: .1em;
    text-transform: uppercase;
    width: 55px;
    flex-shrink: 0;
    color: #111111;
  }}
  .nb-class-label.fakta {{ color: #111111; }}
  .nb-class-label.hoaks {{ color: #111111; }}
  .nb-class-pct {{
    font-size: .68rem;
    color: #111111;
    width: 40px;
    text-align: right;
    flex-shrink: 0;
  }}
</style>
</head>
<body>

<div class="panel-header">Detail Proses &mdash; 5 Tahap</div>

<div class="nb-section">
  <div class="nb-section-header">
    <span class="nb-step-num">1</span>
    Tokenisasi &amp; Cleaning
  </div>
  <div class="nb-section-body">
    <div class="hint">Ditemukan <strong>{len(prep['tokens_raw'])} token</strong> setelah cleaning.</div>
    <div class="token-wrap">{chips_raw}</div>
  </div>
</div>

<div class="nb-section">
  <div class="nb-section-header">
    <span class="nb-step-num">2</span>
    Stopword Removal
  </div>
  <div class="nb-section-body">
    <div class="hint">
      <strong style="color:#111111">{prep['removed_sw']} kata dihapus</strong>
      &nbsp;&rarr;&nbsp;
      <strong style="color:#111111">{len(prep['tokens_sw_kept'])} kata tersisa</strong>
    </div>
    <div class="section-sublabel">Dihapus</div>
    <div class="token-wrap" style="margin-bottom:.65rem">{chips_removed}</div>
    <div class="section-sublabel">Tersisa</div>
    <div class="token-wrap">{chips_kept}</div>
  </div>
</div>

<div class="nb-section">
  <div class="nb-section-header">
    <span class="nb-step-num">3</span>
    Stemming (PySastrawi)
  </div>
  <div class="nb-section-body">
    <div class="hint"><span style="color:#111111">Panah</span> = kata berubah setelah stem.</div>
    <div class="token-wrap">{stem_chips}</div>
  </div>
</div>

<div class="nb-section">
  <div class="nb-section-header">
    <span class="nb-step-num">4</span>
    TF-IDF &mdash; Top 10 Kata
  </div>
  <div class="nb-section-body">
    <div class="hint">Nilai tinggi = kata lebih khas/unik dalam dokumen ini.</div>
    <table class="tfidf">
      <thead><tr>
        <th>Kata</th><th>Bobot</th><th style="text-align:right">Skor</th>
      </tr></thead>
      <tbody>{tfidf_rows}</tbody>
    </table>
  </div>
</div>

<div class="nb-section">
  <div class="nb-section-header">
    <span class="nb-step-num">5</span>
    Naive Bayes &mdash; Pengaruh Kata
  </div>
  <div class="nb-section-body">
    <div class="hint">Log-prob P(kata|kelas): kata mengarah ke Fakta atau Hoaks.</div>
    {topword_rows}
    {nb_class_bars}
  </div>
</div>

</body>
</html>"""
    return html


def build_metrics_iframe_html() -> str:
    content = render_metrics_html()
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; color: #111111; }}
  body {{
    background: #ffffff;
    color: #111111;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    padding: 4px 2px 24px 2px;
  }}
  ::-webkit-scrollbar {{ width: 4px; }}
  ::-webkit-scrollbar-track {{ background: transparent; }}
  ::-webkit-scrollbar-thumb {{ background: #f0e8ef; border-radius: 2px; }}
</style>
</head>
<body>
{content}
</body>
</html>"""


def render_metrics_html() -> str:
    m  = MODEL_METRICS
    cm = m["cm"]

    def gauge_svg(value, color):
        radius  = 28
        circ    = 2 * 3.14159 * radius
        pct     = value / 100
        dash    = circ * pct
        gap     = circ - dash
        rotate  = -90
        return f"""
        <svg width="72" height="72" viewBox="0 0 72 72">
          <circle cx="36" cy="36" r="{radius}" fill="none" stroke="#f0e8ef" stroke-width="5"/>
          <circle cx="36" cy="36" r="{radius}" fill="none" stroke="{color}" stroke-width="5"
                  stroke-dasharray="{dash:.2f} {gap:.2f}"
                  stroke-linecap="round"
                  transform="rotate({rotate} 36 36)"/>
          <text x="36" y="40" text-anchor="middle"
                font-family="DM Mono,monospace" font-size="11" font-weight="500" fill="#111111">
            {value:.1f}%
          </text>
        </svg>"""

    def bar_row(label, val, color):
        return f"""
        <div style="margin-bottom:.55rem">
          <div style="display:flex;justify-content:space-between;
                      font-family:'DM Mono',monospace;font-size:.65rem;
                      letter-spacing:.1em;text-transform:uppercase;
                      color:#111111;margin-bottom:.28rem">
            <span>{label}</span><span style="color:#111111">{val:.2f}</span>
          </div>
          <div style="height:3px;background:#f0e8ef;border-radius:2px;overflow:hidden">
            <div style="height:100%;width:{val*100:.1f}%;background:{color};border-radius:2px"></div>
          </div>
        </div>"""

    gauges = [
        ("Akurasi",  m["akurasi"],  "#e8a0bf"),
        ("Presisi",  m["presisi"],  "#c084a0"),
        ("Recall",   m["recall"],   "#d4a0b8"),
        ("F1-Score", m["f1"],       "#b86890"),
    ]
    gauge_items = ""
    for label, val, color in gauges:
        gauge_items += f"""
        <div style="display:flex;flex-direction:column;align-items:center;gap:.3rem">
          {gauge_svg(val, color)}
          <span style="font-family:'DM Mono',monospace;font-size:.6rem;
                       letter-spacing:.12em;text-transform:uppercase;color:#111111">
            {label}
          </span>
        </div>"""

    cls_html = ""
    for kelas, cvals in m["cls"].items():
        dot_color = "#e8a0bf" if kelas == "Hoaks" else "#e8a0bf"
        cls_html += f"""
        <div style="margin-bottom:.8rem">
          <div style="display:flex;align-items:center;gap:.4rem;margin-bottom:.4rem">
            <div style="width:6px;height:6px;border-radius:50%;background:{dot_color}"></div>
            <span style="font-family:'DM Mono',monospace;font-size:.66rem;
                         letter-spacing:.1em;text-transform:uppercase;color:#111111">
              {kelas}
            </span>
          </div>
          {bar_row("Precision", cvals["precision"], "#c084a0")}
          {bar_row("Recall",    cvals["recall"],    "#d4a0b8")}
          {bar_row("F1-Score",  cvals["f1"],        "#e8c0d4")}
        </div>"""

    total = cm["tn"] + cm["fp"] + cm["fn"] + cm["tp"]
    cells_cm = [
        ("TN", cm["tn"], "#3db87a", "Non-Hoaks benar"),
        ("FP", cm["fp"], "#d94f6e", "Non-Hoaks salah"),
        ("FN", cm["fn"], "#d94f6e", "Hoaks salah"),
        ("TP", cm["tp"], "#3db87a", "Hoaks benar"),
    ]
    cm_cells = ""
    for abbr, val, color, lbl in cells_cm:
        pct_cell = val / total * 100
        cm_cells += f"""
        <div style="background:#fdf8fc;border:1px solid #f0e8ef;border-radius:4px;
                    padding:.55rem .4rem;text-align:center">
          <div style="font-family:'DM Mono',monospace;font-size:.6rem;
                      letter-spacing:.1em;text-transform:uppercase;color:#111111;
                      margin-bottom:.2rem">{abbr}</div>
          <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:1.1rem;
                      color:#111111;line-height:1">{val:,}</div>
          <div style="font-family:'DM Mono',monospace;font-size:.58rem;color:#111111;
                      margin-top:.15rem">{pct_cell:.1f}%</div>
        </div>"""

    return f"""
    <div style="margin-top:1.4rem">
      <div style="font-family:'DM Mono',monospace;font-size:.68rem;letter-spacing:.16em;
                  text-transform:uppercase;color:#111111;margin-bottom:.9rem">
        Evaluasi Model &mdash; Test Set (4.181 data)
      </div>

      <div style="display:flex;justify-content:space-around;
                  background:#fdf8fc;border:1px solid #f0e8ef;
                  border-radius:6px;padding:.9rem .5rem 1rem;margin-bottom:.9rem">
        {gauge_items}
      </div>

      <div style="font-family:'DM Mono',monospace;font-size:.62rem;letter-spacing:.14em;
                  text-transform:uppercase;color:#111111;margin-bottom:.55rem">
        Per Kelas
      </div>
      <div style="background:#fdf8fc;border:1px solid #f0e8ef;border-radius:6px;
                  padding:.9rem 1rem;margin-bottom:.9rem">
        {cls_html}
      </div>

      <div style="font-family:'DM Mono',monospace;font-size:.62rem;letter-spacing:.14em;
                  text-transform:uppercase;color:#111111;margin-bottom:.55rem">
        Confusion Matrix
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:.4rem;margin-bottom:.4rem">
        {cm_cells}
      </div>
      <div style="font-family:'DM Mono',monospace;font-size:.6rem;color:#111111;
                  text-align:center;padding-top:.2rem">
        TN=Non-Hoaks benar &nbsp;|&nbsp; FP=Non-Hoaks salah prediksi &nbsp;|&nbsp;
        FN=Hoaks lolos &nbsp;|&nbsp; TP=Hoaks terdeteksi
      </div>
    </div>"""


def render_left(result: dict):
    is_hoaks = result["label"] == 1
    v_class  = "verdict-hoaks" if is_hoaks else "verdict-fakta"

    st.markdown(f"""
    <div class="result-card">
        <div class="result-verdict {v_class}">{result['verdict']}</div>
        <div class="result-meta">Klasifikasi Naive Bayes &nbsp;/&nbsp; Confidence analysis</div>
        <div class="prob-row">
            <div class="prob-label">
                <span>Fakta</span><span>{result['prob_fakta']:.1f}%</span>
            </div>
            <div class="prob-track">
                <div class="prob-fill-fakta" style="width:{result['prob_fakta']:.1f}%"></div>
            </div>
        </div>
        <div class="prob-row">
            <div class="prob-label">
                <span>Hoaks</span><span>{result['prob_hoaks']:.1f}%</span>
            </div>
            <div class="prob-track">
                <div class="prob-fill-hoaks" style="width:{result['prob_hoaks']:.1f}%"></div>
            </div>
        </div>
    </div>
    <div class="step-grid">
        <div class="step-pill done"><div class="step-dot"></div>Stopword Removal</div>
        <div class="step-pill done"><div class="step-dot"></div>Stemming</div>
        <div class="step-pill done"><div class="step-dot"></div>TF-IDF Transform</div>
        <div class="step-pill done"><div class="step-dot"></div>Naive Bayes Predict</div>
    </div>
    """, unsafe_allow_html=True)

    metrics_html = build_metrics_iframe_html()
    components.html(metrics_html, height=520, scrolling=True)


# ─── Main UI ───
model, tfidf, load_errors = load_artifacts()
ready = not bool(load_errors)

if "result" not in st.session_state:
    st.session_state.result = None
if "prep" not in st.session_state:
    st.session_state.prep = None

st.markdown('<div class="wordmark">HoaksDetect</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Deteksi Hoaks<br>Berita Indonesia</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Naive Bayes &nbsp;&middot;&nbsp; TF-IDF &nbsp;&middot;&nbsp; PySastrawi</div>', unsafe_allow_html=True)

if not ready:
    st.markdown(f"""
    <div class="info-box">
        Model belum dimuat. Pastikan <strong>model_naivebayes.pkl</strong> dan
        <strong>tfidf_vectorizer.pkl</strong> berada di direktori yang sama.<br>
        Error: {', '.join(load_errors)}
    </div>
    """, unsafe_allow_html=True)

st.markdown('<hr class="thin">', unsafe_allow_html=True)

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    tab_teks, tab_url, tab_file = st.tabs(["Teks Manual", "URL Berita", "Upload File"])

    with tab_teks:
        st.markdown('<div class="sec-label">Teks berita</div>', unsafe_allow_html=True)
        teks_input = st.text_area("", placeholder="Paste atau ketik teks berita di sini...",
                                   height=220, key="teks_manual", label_visibility="collapsed")
        col_btn, col_len = st.columns([2, 3])
        with col_btn:
            analisis_btn = st.button("Analisis", key="btn_teks", use_container_width=True)
        with col_len:
            if teks_input:
                wc = len(teks_input.split())
                st.markdown(
                    f'<div style="font-family:\'DM Mono\',monospace;font-size:.7rem;'
                    f'letter-spacing:.1em;color:#111111;padding-top:.7rem;">{wc} kata</div>',
                    unsafe_allow_html=True)

        if analisis_btn:
            if not teks_input.strip():
                st.warning("Masukkan teks terlebih dahulu.")
            elif not ready:
                st.error("Model belum dimuat.")
            else:
                with st.spinner("Memproses..."):
                    stopwords, stemmer = load_nlp()
                    st.session_state.prep   = preprocess(teks_input, stopwords, stemmer)
                    st.session_state.result = predict(
                        st.session_state.prep["after_stem"], model, tfidf)

    with tab_url:
        st.markdown('<div class="sec-label">Alamat artikel</div>', unsafe_allow_html=True)
        url_input    = st.text_input("", placeholder="https://example.com/berita/...",
                                      key="url_input", label_visibility="collapsed")
        analisis_url = st.button("Ambil & Analisis", key="btn_url")

        if analisis_url:
            if not url_input.strip():
                st.warning("Masukkan URL terlebih dahulu.")
            elif not ready:
                st.error("Model belum dimuat.")
            else:
                with st.spinner("Mengambil konten..."):
                    try:
                        raw_text = fetch_url(url_input.strip())
                        if not raw_text:
                            st.error("Tidak bisa mengekstrak isi artikel.")
                        else:
                            st.markdown(
                                f'<div class="info-box">Berhasil mengambil '
                                f'<strong>{len(raw_text.split())} kata</strong> dari artikel.</div>',
                                unsafe_allow_html=True)
                            stopwords, stemmer = load_nlp()
                            st.session_state.prep   = preprocess(raw_text, stopwords, stemmer)
                            st.session_state.result = predict(
                                st.session_state.prep["after_stem"], model, tfidf)
                    except Exception as e:
                        st.error(f"Gagal mengambil URL: {e}")

    with tab_file:
        st.markdown('<div class="sec-label">Upload file teks</div>', unsafe_allow_html=True)
        uploaded      = st.file_uploader("", type=["txt", "pdf", "docx"],
                                          key="file_upload", label_visibility="collapsed")
        analisis_file = st.button("Analisis File", key="btn_file")

        if analisis_file:
            if uploaded is None:
                st.warning("Pilih file terlebih dahulu.")
            elif not ready:
                st.error("Model belum dimuat.")
            else:
                with st.spinner("Membaca file..."):
                    try:
                        ext = os.path.splitext(uploaded.name)[1].lower()
                        if ext == ".txt":
                            raw_text = uploaded.read().decode("utf-8", errors="ignore")
                        elif ext == ".pdf":
                            import fitz
                            doc      = fitz.open(stream=uploaded.read(), filetype="pdf")
                            raw_text = "".join(p.get_text() for p in doc)
                            doc.close()
                        elif ext == ".docx":
                            from docx import Document
                            from io import BytesIO
                            doc      = Document(BytesIO(uploaded.read()))
                            raw_text = "\n".join(
                                p.text for p in doc.paragraphs if p.text.strip())
                        else:
                            raw_text = ""

                        if not raw_text.strip():
                            st.error("File kosong atau tidak bisa dibaca.")
                        else:
                            st.markdown(
                                f'<div class="info-box">File <strong>{uploaded.name}</strong> — '
                                f'<strong>{len(raw_text.split())} kata</strong> terbaca.</div>',
                                unsafe_allow_html=True)
                            stopwords, stemmer = load_nlp()
                            st.session_state.prep   = preprocess(raw_text, stopwords, stemmer)
                            st.session_state.result = predict(
                                st.session_state.prep["after_stem"], model, tfidf)
                    except ImportError as e:
                        st.error(f"Library tidak tersedia: {e}")
                    except Exception as e:
                        st.error(f"Gagal membaca file: {e}")

    if st.session_state.result is not None:
        st.markdown('<hr class="thin">', unsafe_allow_html=True)
        render_left(st.session_state.result)

with col_right:
    if st.session_state.result is not None and st.session_state.prep is not None:
        detail_html = build_detail_html(st.session_state.result, st.session_state.prep)
        components.html(detail_html, height=900, scrolling=True)
    else:
        st.markdown("""
        <div style="height:100%;display:flex;align-items:center;justify-content:center;
                    padding-top:4rem;">
            <div style="text-align:center">
                <div style="font-family:'DM Mono',monospace;font-size:.65rem;
                            letter-spacing:.18em;text-transform:uppercase;color:#111111;
                            margin-bottom:.6rem;">Detail Proses</div>
                <div style="font-family:'DM Mono',monospace;font-size:.72rem;color:#111111;">
                    Hasil analisis akan muncul<br>di sini setelah teks diproses.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown('<hr class="thin">', unsafe_allow_html=True)
st.markdown("""
<div style="font-family:'DM Mono',monospace;font-size:.66rem;letter-spacing:.1em;
            text-transform:uppercase;color:#111111;text-align:center;padding-top:.5rem;">
    Naive Bayes &nbsp;&middot;&nbsp; TF-IDF &nbsp;&middot;&nbsp; PySastrawi &nbsp;&middot;&nbsp; Streamlit
</div>
""", unsafe_allow_html=True)