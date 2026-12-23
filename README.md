# Array Intersection (Project 09)

**Live app:** https://arrayintersection-3gr5xnfuvvzfjznsqcctul.streamlit.app

Theory of Algorithms · Dr. Ahmed Sleem · Egyptian Chinese University · 2026/2027

Return each ID that appears in both of two unsorted lists exactly once.

| Design | Technique | Average time | Extra space |
|---|---|---|---|
| Sort + Two Pointers | Transform and conquer | O(n log n + m log m) | O(n + m) |
| Hashing (smaller array) | Space-time trade-off | O(n + m) | O(min(n, m)) |

Team: Youssef Asaad, Wesam Sabry, Basmala Ali, Remas Reda, Mariam Mohamed

## Run the app
    pip install -r requirements.txt
    streamlit run app.py

## Tests and benchmark (run from the project folder)
    python test_intersection.py
    g++ -std=c++17 -O2 main_tests.cpp -o tests && ./tests
    g++ -std=c++17 -O2 main_cli.cpp -o cli && ./cli
    python make_chart.py        # needs matplotlib
