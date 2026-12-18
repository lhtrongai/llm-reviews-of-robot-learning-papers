# Extraction prompt (Acceptance-prediction study, fixed before any extraction)

You read short text snippets. Each is the score section of one AI-written peer review of a conference paper. You do not know which paper or which reviewer wrote it, and you must not try to find out. Do not open any other file and do not use the web.

For every file `S<code>.txt` in the snippets folder, record five values:

- `scale_min`, `scale_max`: the numeric rating scale that the snippet's main score band is stated on (for example 1 and 4, 0 and 10, 1 and 10). If the snippet gives bands on more than one scale, use the scale the snippet presents first as its own band. If it states a band but no scale, use the scale it says it assumes; if none is said, use null.
- `band_low`, `band_high`: the lower and upper ends of that band on that scale. A single value (for example "Rating: 4") gives band_low = band_high = 4. "Most likely 2" inside a band 2-3 does not change the band. Use null if no number is given.
- `lean_level`: the overall recommendation, mapped to 1 clear or strong reject; 2 reject (including "reject in the current form" with no borderline wording); 3 borderline reject, weak reject, "reject (borderline)", "marginally below the threshold"; 4 borderline accept, weak accept, "marginally above the threshold"; 5 accept or strong accept. If the band and the lean disagree, record each as written.

Rules: copy numbers as written, do not convert between scales, do not judge the paper. Write one JSON object to the output path you are given: `{"S1234": {"scale_min": 1, "scale_max": 4, "band_low": 2, "band_high": 3, "lean_level": 3}, ...}` with every code present. Then stop.
