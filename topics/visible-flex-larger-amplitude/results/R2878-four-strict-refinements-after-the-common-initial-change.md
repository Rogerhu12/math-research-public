# R2878. Four strict time refinements on the changed common input through eight full spheres

Fix the **changed** initial surface of R2698, its own induced metric $g'$, all material parameters and $0\le t\le1$. There are five embedded paths sharing all 27 first-grid poses including eight of the R2846 spheres,
$$
 t_*=.015225383132953851,\ .697,\ .703125,\ .735,\ .916,\ .951,\ .972,\ 1 .
$$
Each of these eight has full error below $.01$ ppb. For the actual whole-space-time peaks $M'$ in ppb,
$$
\begin{aligned}
M'(X_1)&>18341>11917>M'(X_2)>7453>2314>M'(X_4)\\
&>1209>1098>M'(X_8)>399>183>M'(X_R).
\end{aligned}
$$
The endpoint bounds and five meshes of R2798 and R2862 apply. This gives four strict time improvements on the changed input. It leaves joint refinement and the intervening-time tolerance open.

**Construction.** Use stored dyadic times. Start from each $Y$ in R2874 with the indicated subscript. At zero and the eight knots use the R2818 changes $D_i$ to reach the new positions. Multiply each linear hat by the R2830 jet cutoff centered on its own knot for $Y$, and by $(1-10^4|t-t_i|)_+$. Thus only one weight can be positive. One may additionally attenuate the $.951$ weight by any constant in $[0,1]$, dropping just that interpolation requirement. The hats bound all replacement fractions so R2798 applies using R2742, R2762 and R2822. Strong spatial $C^2$ continuity follows from continuity of the jet norms. The three interior quarter meshes are unchanged.

**Transfer.** For an old $g$-unit vector $v$ put $u=dY(t)v,\ b=dD_iv$. The R2818 chart calculation on $784,520$ cells bounds the norm of the two derivative columns together by $.000024$ for all eight changes, in both regular frames. Hence $|b|<.000121$ by R2159 and R2506, also at zero by R2830. The moving tangent on the support differs from its knot value by at most $5\cdot10^{-11}$. Thus by R2846,
$$
 10^9\left||u+b|^2-g'(v,v)\right|<.12.
$$
Indeed the knot price is at most $.01(1+\eta)$ by R2818 where $\eta=1/6000000$, and the squared norm perturbation costs below $.101$. For weight $\lambda$ use the identity for an actual position mixture in R2742. In ppb the absolute error before dividing by $g'(v,v)$ is bounded by
$$
 (1-\lambda)(M(Y)+10^9\eta)+.12\lambda+14.65\lambda(1-\lambda)
 \le M(Y)+10^9\eta.
$$
Divide by at least $1-\eta$. For the lower bounds all R2874 witnesses for $1,2,4,8$ are outside the supports. From each old value $m$ retain $(m-10^9\eta)/(1+\eta)$. This proves the chain including its strict last step without using a lower estimate for the sixteenth-degree path.

**Thickness.** For the version omitting $.951$, the last path has reach $>.3307>.1D'_0$ on
$$
 [0,1/4]\cup[1/3,5/12]\cup[.622,2/3]\cup[5/6,1].
$$
With $.951$ included the same proof applies off its open cutoff support. First extend R2850 with the R2778 global conversion. All $965+634$ cells on each piece passed, retained and discarded masses below $6.821,4\cdot10^{-51}$. Entries are lower bounds on the singular value and remaining signed margin.

Piece|Degree|Shoulder|Margin|Disk|Margin
---:|---:|---:|---:|---:|---:
4|47|.20873|.0000269|.81762|.000647
5|43|.20830|.0000513|.81762|.07434
20|27|.21880|.0000082|.81765|.05219

Zero and the final two changes use R2830 and R2854 directly with smaller weights. For $t_*,.916$ the changed positions pass R2710 at $k=3.02378$ with shoulder singular bound $.21048$ and disk bound $.81784$, signed margins above $.000017,.000796$ respectively on $1234,815$ cells. The same R2818 calculation, adding the last two entries for the Hessian as in R2854, gives $p=.0000121,\ q=.0048$ in R2830. One may use $b=.20,h=400$ for its straight segment test by R2778 and R2850 on pieces 2 and 21, undoing the disk scaling by at most $16/15$ per order. The signed loss is below $.0000007$. The jet cutoff costs below $3\cdot10^{-8}$ more by R2854 with $45,400$ and singular bound $.199$. Thus increasing $k$ by $.00010$ suffices throughout. Apply the R2798 focal reduction.

R2818 interface parts 0–1 as there, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/139b61820db3c9cc7c2f5fbd46459da7bfaf90bf/.github/workflows/larger-6b811939-match-the-thirteen-new-spheres-to-the-continuous-time-motion-by-actual-spatial-jets.yml) · [Public run 48977239463](https://github.com/Rogerhu12/math-research-public/actions/runs/48977239463) parts 2–7, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/173cbf71b8ca269e2e447345044929ef9bdd141c/.github/workflows/larger-6b811939-physical-curvature-over-the-earlier-common-polynomial-motions.yml) · [Public run 48975627174](https://github.com/Rogerhu12/math-research-public/actions/runs/48975627174) parts 4–7, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/51a33783abe877d19bdf7b3d4b54af25fc2904ee/.github/workflows/larger-6b811939-physical-curvature-over-the-later-common-polynomial-motions.yml) · [Public run 48975752595](https://github.com/Rogerhu12/math-research-public/actions/runs/48975752595) parts 6–7, [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/13ad09e1a6e695cc22d1f8110c056bc0b7c01982/.github/workflows/larger-6b811939-curvature-through-the-two-poles-on-the-actual-thirteen-refitted-spheres-with-one-changed-reference.yml) · [Public run 48976692832](https://github.com/Rogerhu12/math-research-public/actions/runs/48976692832) parts 6–9. All use the pinned inputs. SHA-256 of coupled-report.json for the new parts in that order follows.

```
c7e4a95df1edda601c89563bfdf607ba8b62929eab6c381b89eca95c091aad2c
6c7b680cc59dfd8a60a2d60492b216ebea4cb06671ddabe07b548ac3be3fd859
14c9984ef7ad8828e21249fea0231a945194401f847e062258e4d2ccc1ebbbf9
1370fe82b6b15e798f211ea8a93967f4331d0260911395a7791c575211ee2404
abf189ad4d5ef78e69e764afa2f5a62fe5c9aaa26fb074267e873e8bbdd6d3b7
37afe827775b0a983ce767a395ac00f76eea72a5a1a6ea9cfc475f798e4f46f8
90e5518faaa7c968653fccf965aac088107e1b9ff283a34d60fec1053dee9058
a55568383919b7463c8ef6b014818e8910db63bff46f5c3fa013743c1b421699
0b2820039c13f3228f17ecd985bed4fdb487f38e2456beb2ba921cac222a19b8
fd9dbbda34204367e24598ce3752278add559625c4590676bef8010999ae1d94
885a707def1cc0b825420d48d79600c8e9f0a931d22d1dab2e7c523f4036598f
ec23335f563911927ed2296f695fe1a466823119f98daec8b2d2319f425b0778
fcc25620454b480549c64e9ac97e73d75340b8c8a870417b0e5efb3b94274c22
8c07786c89db19e416f8dbfd72c58ad527b76dcc5ac214bad66d59ee73517f59
97bc6e4aadc271fcaf0a4cf2c2a05fd4d79b6e4cc1c723126d287db4cb88d472
931864cecc1fee1eb923ee39eb7b21c053a6b271711b07f8d21865beeb47008b
```
