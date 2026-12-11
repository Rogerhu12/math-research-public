# R2062. The remaining five full-sphere rational designs and their actual endpoint costs

**Numerical comparison.** All remaining sections of [R2018](R2018-free-opposite-chords-with-the-true-initial-form-on-a-rational-sphere.md) and [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md) returned their full budgets. Use [the unprojected source](../scripts/r2018/source.py) for A, run 48781000402 at c8003f33cc679fe92064d375751ac3c1d2f37b6d. Use [the projected source](../scripts/r2042/source.py) for B, run 48784541143 at ea432185032430e98d36dc81fdeebe395e6caa34. Use WORD 0, PART waist, section given by the numeral. These are the original solves with the same endpoint-difference penalty. No updates were repeated.

| Case | $D,M,K$ | Samples | $n,k$ | Scale in ppm | Accepted |
|---|---|---|---|---|---|
| A1 | 22,16,10 | 46,29,48 | 8,6 | 70 | 84 |
| A2 | 20,19,9 | 43,28,54 | 8,1 | 64 | 78 |
| A3 | 24,17,10 | 50,29,51 | 9,6 | 80 | 76 |
| B1 | 27,20,10 | 57,28,32 | 9,6 | 15 | 122 |
| B2 | 23,26,11 | 49,32,39 | 8,6 | 20 | 138 |

The first three peaks are the individual normalized Gram entries in ppm. The fourth is the largest scalar time estimate from R1998 on the same independent spatial samples. The last two columns are the final marked half-chord and the sampled final maximum absolute curvature. No bound on unsampled spatial points is used.

| Case | Radial | Mixed | Angular | Time estimate | Half-chord | Curvature |
|---|---|---|---|---|---|---|
| A1 | 65.299 | 65.761 | 58.519 | 65.992 | .684483 | 3.03210 |
| A2 | 54.364 | 46.825 | 54.508 | 54.589 | .676683 | 2.99090 |
| A3 | 40.032 | 41.469 | 38.073 | 41.591 | .674141 | 2.98564 |
| B1 | 19.685 | 15.158 | 17.070 | 26.832 | .700672 | 2.99539 |
| B2 | 33.226 | 28.075 | 38.153 | 38.514 | .704768 | 3.03259 |

All five sampled peaks occur on the shoulder. In A the peak times are .03133, .02335, .02481, all close to the initial slice. B1 peaks at time .64514, latitude 1.89646 and angle 5.30144. B2 peaks at .11349, 1.34550 and 2.85798. The half-turn projection, spatial resolution, time rank and guard sharpness vary across the table, so no single-factor convergence rate follows. Even B1 fails one ppm, and the degree-twelve B3 in R2042 remains the smaller measured input.

ZIP identifiers with SHA256 in table order

- 16524099930  9ffe75166f7ec0665eb80d66a69287abb9de527eaf9924cb7bcf6e1952577626
- 16524765637  dbaefd02b0ae04ff57e6f2da11ca0fadb15a59f88f3bfa1e235ee61801a1f2e3
- 16526517202  c4cdada08545dedf2d593b6464da14bff3b1b0077deeddfe93c22d1aea903ab3
- 16527280322  2fa6487ffb8cefb3105efeab6e3001382d3cb6a5a158e54c6d0e49e76af450ff
- 16526080488  cad6ee192243ffbd20a81b5d82d98fbbeb484e1cbf0290cd0a5702976b3c6112
