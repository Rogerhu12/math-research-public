# R3417. An accurate arc starting at the reference map

Set $b=.015225383132953851$ exactly in binary64, $h=b/64$ and $f=h+2^{-23}$. On the closed interval $[0,h]$ there is a continuous motion into spatial $C^2$ from the unchanged R2698 initial map with uniform price below $.01$ ppb. The marked half-distance decreases by more than $.00015627929$. It rejoins R3389 by time $f$ on piece 0. This preserves the remainder of that motion exactly, hence also its prescribed positive positions and their neighborhoods, R3082 amplitudes, all three accurate intervals of R3437 and the whole-motion upper bound of R3397 if these changes are also used.

[Position data](https://github.com/Rogerhu12/math-research-public/actions/runs/49207349225), artifact 16720993608. Use only the first nine support fields with
$$
 j=0,1,5,10,16,22,27,31,32.
$$
Write $F_0,F_b$ for the reference and prescribed position at $b$, and $P$ for R2151. In the variable $y=t/h$ take the position polynomial of degree eight interpolating
$$
 P(jh)+(1-j/64)(F_0-P(0))+(j/64)(F_b-P(b))+A_{553}Z_j
$$
at these nine integers. Here $A_{553}$ is the $[1229,768,92]$ displacement operator of R3337 on the archived knots. In particular $Z_0=0$ exactly. The polynomial is used **only on $0\le y\le1$**. The remainder of the archived trial is not needed and its held prices exceed the target.

ZIP, report and array SHA-256

    ed365015631e380322ec4b3bad5ccd50466f58ec34286e38a5bd8f5f4bc46095
    c954f16a01fde922ac13b28d62ba2a7e9692539c9d1e2977526902738d74fdc2
    05ecae4948212ca91371e760fb1e31f4b3641e99d5f7c929d241037730126ced

[Closed-interval proof](https://github.com/Rogerhu12/math-research-public/actions/runs/49248348945). Use R3337 on the exact Bernstein coefficients obtained by replacing $y^k$ by $\binom{i}{k}/\binom8k$ for coefficient $i$. For degree 16 Gram controls use multiplier $100010000000$ with no background truncation. The minimum signed Gram margin exceeds $2.9983\cdot10^{-6}$. The minimum stretch and signed curvature margins on 1278 cells and 834 cells are respectively above $.21043,8.0239\cdot10^{-7}$ and $.70740,.0021118$ in chart order. The marked half-distance ranges from above $1.37513238863260$ to below $1.37497610933848$, with all eight forward differences strictly negative, between $-.000156290/8$ and $-.000156268/8$.

Bisect once and on each half compare all nine controls with the position of $P$ at the middle of that half. Absolute summation over radial powers and Fourier modes before Euclidean summation over target components bounds the position and regular differential changes by $.00007843,.00047544$ on the shoulder and $.00013257,.002824$ on the disk. R2694 and R3157 therefore give the support estimate and reach above $.3307$ throughout.

[Connection](https://github.com/Rogerhu12/math-research-public/actions/runs/49248350539). Resume the exterior at $L(f)$ by a straight chord from the new position at $h$. On $1378$ shoulder and $909$ disk cells the R3345 test with multiplier $2\cdot10^9$ bounds the variance price by $.5$ ppb. The segment has stretch and signed margins above $.209963,4.332\cdot10^{-7}$ and $.817658,.003086$ respectively. Position and differential changes along the chord are below $1.181\cdot10^{-7},6.309\cdot10^{-7}$. Combining with the preceding comparison at $h$ preserves reach. The decrease rate exceeds $.6569626$ after including both updates on piece zero. At $f$ the shoulder price is below $.213028$ by R3413 and the disk below $.671$ by R3429. Thus, in the forward chord coordinate $v$, the Gram price in ppb is at most $.01(1-v)+.671v+.5v(1-v)\le.671$.

With R3441 the four closed accurate intervals have combined marked half-distance drop greater than $.10911529$.

Report SHA-256, arc then attachment and shoulder before disk

    517d5c3ab8161bb1afc5422eecb547d8422d060702ed0d73488263bfd65f090e
    9fe408a3265299c103d88ea6c032e6f3438378d6fe82a4749668acb5cfdc8090
    865ff633c8db0a8fb4a6a7306d1e6149ec195c1ab934628a9a098e19350d0167
    04d83d05075f98335b2e28ccbccfec8b992b5c1ca1ea13ba5c8296472ac24db7
