import platform
import random
import re
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from intersection import DESIGNS, benchmark, timed
from test_intersection import CASES

BASE = Path(__file__).resolve().parent
SIZES = (1000, 10000, 100000)
STUDENTS = "Youssef Asaad · Wesam Sabry · Basmala Ali · Remas Reda · Mariam Mohamed"
COLORS = {"Sort + Two Pointers": "#FB7185", "Hashing": "#2DD4BF"}

st.set_page_config(page_title="Array Intersection", page_icon="∩", layout="wide")
st.markdown("""
<style>
.stApp {background: radial-gradient(circle at 12% 8%, rgba(225,29,72,.16), transparent 36%),
        radial-gradient(circle at 88% 85%, rgba(45,212,191,.10), transparent 38%), #090D16;}
.hero {background: linear-gradient(135deg, rgba(15,23,42,.9), rgba(225,29,72,.24));
       border: 1px solid rgba(255,255,255,.1); border-radius: 18px; padding: 24px 30px; margin-bottom: 18px;}
.hero h1 {margin: 0; padding: 0 0 6px 0; font-size: 2.1rem; color: #fff;}
.hero p {margin: 0; color: #CBD5E1;}
[data-testid="stMetric"] {background: rgba(17,24,39,.7); border: 1px solid rgba(255,255,255,.09);
       border-radius: 14px; padding: 14px 18px;}
</style>""", unsafe_allow_html=True)
st.markdown(f"""<div class="hero"><h1>Array Intersection</h1>
<p>Sort + Two Pointers vs Hashing · Project 09 · Theory of Algorithms · Dr. Ahmed Sleem · ECU</p>
<p>{STUDENTS}</p></div>""", unsafe_allow_html=True)


def parse(text):
    """Return a list of integers, or None if any token is not an integer."""
    tokens = [t for t in re.split(r"[\s,;\[\]]+", text) if t]
    if all(re.fullmatch(r"[+-]?\d+", t) for t in tokens):
        return [int(t) for t in tokens]
    return None


def random_pair(n, m, seed=42):
    g = random.Random(seed)
    top = 2 * max(n, m, 1)
    return [g.randint(0, top) for _ in range(n)], [g.randint(0, top) for _ in range(m)]


# ---------- Input ----------
with st.sidebar:
    st.header("Input")
    mode = st.radio("Source", ["Manual", "Random", "Upload file"])
    a, b = [], []
    if mode == "Manual":
        a = parse(st.text_area("Department A IDs", "1,4,4,7"))
        b = parse(st.text_area("Department B IDs", "4,2,7,7"))
    elif mode == "Random":
        n = st.number_input("n (size of A)", 0, 200000, 1000)
        m = st.number_input("m (size of B)", 0, 200000, 1000)
        seed = st.number_input("Seed", 0, 99999, 42)
        a, b = random_pair(int(n), int(m), int(seed))
    else:
        up = st.file_uploader("Text file: line 1 = A, line 2 = B (empty line = empty array)", type=["txt", "csv"])
        if up:
            lines = up.getvalue().decode("utf-8-sig", errors="replace").split("\n")
            a, b = parse(lines[0]), parse(lines[1] if len(lines) > 1 else "")
    st.caption(f"Python {platform.python_version()} · {platform.system()}")

if a is None or b is None:
    st.error("Input must contain integers only, separated by commas or spaces.")
    st.stop()

tab_run, tab_compare, tab_bench, tab_docs = st.tabs(["Run", "Compare both", "Benchmark", "Complexity and tests"])


def show_ids(result):
    if result:
        more = f" … (+{len(result) - 500} more)" if len(result) > 500 else ""
        st.code("{ " + ", ".join(map(str, result[:500])) + more + " }", language=None)
    else:
        st.info("Empty set: no common IDs.")


with tab_run:
    c1, c2 = st.columns(2)
    c1.metric("n (size of A)", f"{len(a):,}")
    c2.metric("m (size of B)", f"{len(b):,}")
    name = st.selectbox("Design", list(DESIGNS))
    if st.button("Run", type="primary"):
        result, ms = timed(DESIGNS[name], a, b)
        st.success(f"{len(result):,} common IDs in {ms:.4f} ms")
        show_ids(result)

with tab_compare:
    outs = {k: timed(f, a, b) for k, f in DESIGNS.items()}
    for col, (k, (r, ms)) in zip(st.columns(2), outs.items()):
        col.metric(k, f"{ms:.4f} ms", f"{len(r):,} common IDs", delta_color="off")
    r1, r2 = (r for r, _ in outs.values())
    if sorted(r1) == sorted(r2):
        st.success("Both designs returned the same set.")
    else:
        st.error("The results differ.")
    show_ids(r1)
    st.caption("A single run is noisy. Use the Benchmark tab for 5-run averages.")

with tab_bench:
    st.write("Both designs run on the same inputs: 3 sizes, average of 5 runs. "
             "The files in datasets/ are used when present.")
    if st.button("Run benchmark", type="primary"):
        rows = []
        bar = st.progress(0.0)
        for i, size in enumerate(SIZES):
            path = BASE / "datasets" / f"input_{size}.txt"
            if path.exists():
                x, y = (parse(line) for line in path.read_text().split("\n")[:2])
            else:
                x, y = random_pair(size, size)
            rows.append({"n = m": f"{size:,}", **benchmark(x, y)})
            bar.progress((i + 1) / len(SIZES))
        st.session_state["bench"] = pd.DataFrame(rows)
    if "bench" in st.session_state:
        df = st.session_state["bench"]
        st.dataframe(df.round(4), hide_index=True, width="stretch")
        long = df.melt(id_vars="n = m", var_name="Design", value_name="Average ms")
        st.plotly_chart(px.line(long, x="n = m", y="Average ms", color="Design", markers=True,
                                log_y=True, color_discrete_map=COLORS, template="plotly_dark"))
        st.download_button("Download CSV", df.to_csv(index=False), "benchmark.csv", "text/csv")
    cpp = BASE / "results" / "results.csv"
    if cpp.exists():
        st.subheader("Recorded C++17 results (milliseconds)")
        st.dataframe(pd.read_csv(cpp), hide_index=True, width="stretch")

with tab_docs:
    st.table(pd.DataFrame(
        [["Technique", "Transform and conquer", "Space-time trade-off"],
         ["Average time", "O(n log n + m log m)", "O(n + m)"],
         ["Worst-case time", "O(n log n + m log m)", "O(nm), all keys collide"],
         ["Auxiliary space", "O(n + m)", "O(min(n, m))"]],
        columns=["", "Sort + Two Pointers", "Hashing"]))
    for col, f in zip(st.columns(2), ["SORT_PSEUDOCODE.md", "HASH_PSEUDOCODE.md"]):
        col.markdown((BASE / f).read_text(encoding="utf-8"))
    st.subheader("Edge cases (checked live)")
    st.dataframe(pd.DataFrame(
        [{"Case": label, "Expected": str(want),
          **{k: "PASS" if sorted(f(x, y)) == want else "FAIL" for k, f in DESIGNS.items()}}
         for label, x, y, want in CASES]), hide_index=True, width="stretch")
