# R2123. Curvature-constrained common second derivatives at three material labels

**Computer-assisted pointwise result for every time.** At three specified R2118 material labels, a time-independent change of the three Cartesian spatial second derivatives can force the indicated normal curvature sign on the entire interval while keeping the absolute values of both principal curvatures below $3.0225$ there. Five of the six proposed label/sign pairs passed the interval test. The position and first derivatives at each label are retained.

Let $(A,B)$ be the original tangent vectors: the shoulder uses $(P_x,P_q)$ and the disk uses $(P_r,P_q/r)$. Write $G$ for their Gram matrix and $n=(A\times B)/|A\times B|$. Add a matrix of three Cartesian row vectors $Q=(Q_{11},Q_{12},Q_{22})$ to the second derivatives in the same basis. On the disk the original rows are $(P_{rr},P_{rq}/r,P_{qq}/r^2)$; tangential coordinate terms do not affect the second form. The modified second form is
$$
 S_{ij}(t)=n(t)\cdot (J_{ij}(t)+Q_{ij}).
$$
For the signs in the table and all $t\in[0,1]$ the checker established
$$
 \sigma S_t(v,v)>.015\,G_0(v,v),\qquad -3.0225\,G_t\prec S_t\prec 3.0225\,G_t .
$$
The reference in the first inequality is the initial squared tangent length. The two matrix inequalities bound the principal curvatures at the given label.

| Label | $q$ | $v$ in this basis | $\sigma$ | Accepted time leaves | Max depth |
|---|---:|---:|---:|---:|---:|
| Shoulder 187 | $9\pi/48$ | $(1,0)$ | $-1$ | 29 | 6 |
| Shoulder 187 | $9\pi/48$ | $(1,0)$ | $+1$ | 56 | 7 |
| Shoulder 115 | $15\pi/48$ | $(5,-2)$ | $+1$ | 72 | 8 |
| Disk 181 | $12\pi/48$ | $(0,1)$ | $-1$ | 174 | 7 |
| Disk 181 | $12\pi/48$ | $(0,1)$ | $+1$ | 139 | 7 |

The opposite trial at shoulder 115 reached depth 15 with 342 accepted leaves and an unresolved cell. That return does not rule out its sign. The two successful signs at a label use different $Q$.

## Certificate

The rows below give the three Cartesian rows of $2^{22}Q$, in the order of the accepted rows of the table.

| Label and sign | $2^{22}Q_{11}$ | $2^{22}Q_{12}$ | $2^{22}Q_{22}$ |
|---|---|---|---|
| Shoulder 187, $-$ | $(119721,119721,-119721)$ | $(119721,119721,-119721)$ | $(119721,119721,-119721)$ |
| Shoulder 187, $+$ | $(-87693,-87693,87693)$ | $(87693,87693,-87693)$ | $(87693,87693,-87693)$ |
| Shoulder 115, $+$ | $(-158981,-158981,158981)$ | $(158981,158981,-158981)$ | $(-158981,-158981,158981)$ |
| Disk 181, $-$ | $(103515,103515,103515)$ | $(103515,103515,103515)$ | $(-103515,-103515,-103515)$ |
| Disk 181, $+$ | $(120243,120243,120243)$ | $(120243,120243,120243)$ | $(120243,120243,120243)$ |

The search uses 257 times and 96 tangent directions to select a dyadic candidate. Only the subsequent 160-bit Arb test certifies it. For each of three time slabs, homogeneous degree-25 Bernstein controls enclose the time weight and all five spatial derivative rows at the exact angle. Midpoint de Casteljau subdivision encloses their joint values on each leaf. A positive weight and nonvanishing cross product give an interval normal and metric. Positive diagonal entries and determinant of each of $3.0225G\pm S$ prove the strict curvature bounds, and the selected directional inequality is checked separately on that leaf. The accepted leaves cover every time for the five returned pairs.

These common second derivatives remove the original sign crossings at those labels with a pointwise curvature margin. Pasting a correction into a neighborhood, bounding curvature and reach on the whole closed surface and lowering the fixed-metric Gram error there are separate requirements. The calculation yields no globally corrected movie or refinement sequence.

## Reproduction

Use changed.py in the [workflow at the generating commit](https://github.com/Rogerhu12/math-research-public/blob/f23db592047a4df8042ad601545655f7aefe9ba5/.github/workflows/larger-6b811939-curvature-safe-common-jet-repairs-on-the-certified-sphere.yml) with its three supplied witnesses, original section-zero R2118 state, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. [Run 48857556404](https://github.com/Rogerhu12/math-research-public/actions/runs/48857556404), job 150239322744, artifact 16561551541. ZIP SHA-256 `ac68dc35e0e81dcb02eec4828565fe2733c1f98eb9a3d63717ae09cca5889fbb`, changed-jet.json SHA-256 `1d6866a23285a3ddc636d5987f1678005a9c2f622f2714f56baefe468074cb5a`.
