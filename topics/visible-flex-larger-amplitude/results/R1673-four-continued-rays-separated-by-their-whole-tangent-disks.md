# R1673. Separating directions on four entire continuation disks

Use the two-phase setting and units of [R1670](R1670-four-short-rays-and-the-cost-of-four-simultaneous-tangent-planes.md). Thus the reference reach is one. This time choose a length $s$ in $[.75,1.04]$ rather than prescribing one unit of travel. From the four points $a e_i$ advance along inward unit-speed geodesics with initial velocities $-e_i$, ending at $X_i$. Indices are cyclic, the $e_i$ are the four consecutive coordinate directions in the horizontal plane. A right-angle rotation carries $e_i$ to $e_{i+1}$. We will only require **intrinsic** distances between the four endpoints on their actual surface,
$$
                      d_{\rm int}(X_i,X_{i+1})\ge D .
$$
These can be obtained from a different phase. In particular the two-phase estimate must be divided by the length comparison factor where appropriate. This test does not require the region to be a graph or have any intrinsic or extrinsic symmetry.

## Choosing one direction against both tangent planes

Consider one pair $P,Q$ of the continued points. Suppose $D>\pi$ so the chord has length at least two. Fix $0<t\le.75$. For a unit vector $h$ let $c=|\Pi_P h|$ where $\Pi_P$ denotes orthogonal projection onto the tangent plane. Advance from $P$ towards $-h$ along the negative projected direction by length $\min(t,\arcsin c)$, calling the result $P(h)$. A zero projection gives the original point. This is continuous by the geodesic-flow estimate in R1649. Define $Q(h)$ similarly advancing towards $+h$.

There exists a direction $h$ with $P(h)-Q(h)$ a **positive** multiple of $h$. Indeed normalizing that difference maps the closed hemisphere about $P-Q$ continuously into its interior since $2t<2$. Apply the fixed point theorem on a disk. Now the projected gains of these two geodesic steps are bounded below individually by
$$
 G_t(c)=
 \begin{cases}
  1-\sqrt{1-c^2},& c\le\sin t,\\
  c\sin t-\sqrt{1-c^2}(1-\cos t),&c\ge\sin t.
 \end{cases}
$$
To see this project the velocity on the desired unit direction. It starts with component $c$ and can turn through at most the elapsed length. Integrate the resulting lower cosine bound. By the intrinsic distance assumption the two new points are separated intrinsically by at least $D-2t$. The gradient path of R1659 makes the chord at least $2\cos((\pi+2t-D)_+/2)$. For the fixed point direction this is exactly the projection of that chord onto $h$. Therefore
$$
 h\cdot(P-Q)\ge 2\cos((\pi+2t-D)_+/2)+G_t(|\Pi_P h|)+G_t(|\Pi_Q h|).
$$
There is no dependence on a choice among multiple optimizing tangents.

Take $G_t(c)\ge\kappa c^2-\eta$ on $0\le c\le1$. For the four edges choose the corresponding directions $h_i$, with $P=X_i$, $Q=X_{i+1}$. Write $b_{ij}=|\Pi_{X_i}h_j|^2$ for the two incidences at vertex $i$. The preceding test gives
$$
 \begin{split}
 (X_i-X_{i+1})\cdot h_i&\ge M+\kappa (b_{ii}+b_{i+1,i}),\\
 M&=2\cos((\pi+2t-D)_+/2)-2\eta,\\
 b_{ii}+b_{i,i-1}&\ge1-|h_i\cdot h_{i-1}|.
 \end{split}                                                        \tag{1}
$$
For the last line the sum of the two squared normal components is at most the largest eigenvalue $1+|h_i\cdot h_{i-1}|$. The bound uses the same tangent plane for both incident edges.

## Actual geodesic displacement

Let $X_i=(a-\sin s)e_i+d_i$ and resolve $d_i$ into the orthonormal directions $e_i,e_{i+1},e_z$, giving $(x_i,y_i,z_i)$. By the displacement balls in R1670,
$$
 |d_i|\le1-\cos s,\qquad -(s-\sin s)\le x_i\le0.                  \tag{2}
$$
The second bound follows by integrating the inward component between $\cos v$ and one. Suppose in addition that the initial tangent plane contains a unit direction $T$ perpendicular to the initial ray, within $.012$ of
$$
                           .661e_{i+1}-(-1)^i .750e_z.
$$
This extra condition will only be used when explicitly indicated. It gives a useful restriction on the lateral part of the displacement.

In a parallel tangent frame $E,T$ along the geodesic with $E$ its velocity, let $N$ be the normal and use $E'=lN$, $T'=mN$, $N'=-lE-mT$. The reach bound gives $l^2+m^2\le1$. Taking the components of $N,E$ along the **initial** $T(0)$ yields a planar rotation with forcing of magnitude at most $|m|$. Consequently $|N(v)\cdot T(0)|\le\int_0^v |m|$. Write
$$
        L=\int_0^s (s-v)l^2\,dv,\quad B=\int_0^s (s-v)m^2\,dv,\qquad
        Z=d_i\cdot T(0).
$$
Twice integrating $E'=lN$ for positions and applying weighted Cauchy–Schwarz gives
$$
 \begin{split}
 y_i^2+z_i^2&\le s^2 L/2,\\
 Z^2&\le L\int_0^s(s-v)v\int_0^v m(u)^2\,du\,dv
             \le (3s^2/16)LB.
 \end{split}
$$
Indeed the inner weight after changing order is $(s-u)^2(s+2u)/6\le(3s^2/16)(s-u)$. Since $L+B\le s^2/2$, this gives both
$$
             |Z|\le.109s^3,\qquad 12s^2(y_i^2+z_i^2)+64 Z^2\le3s^6 .
$$
For the latter use $L B\le(s^2/2)(s^2/2-L)$. This restriction supplements the spherical displacement ball by taking account of the turning of the actual surface normal.

## A finite joint test

Fix $s,\kappa,t,D$ and let $a_*$ be an upper bound on $a$ in the range $a\ge2.2$. For the following tests $M\ge1.92$. Put $R=a_*-\mathrm{down}(\sin s)$, $B=\mathrm{up}(1-\cos s)$, $L_0=\mathrm{up}(s-\sin s)$ with rounding out to multiples of $10^{-6}$. The positions $P_i=R e_i+d_i$ may replace $X_i$ on the left of (1) since
$$
 g_i=(e_i-e_{i+1})\cdot h_i\ge (1.92-2B)/R>0 .
$$
Indeed (1) gives $(a-\sin s)g_i\ge1.92-2B$ first. Use also $g_i\le\sqrt2<1.415$.

For a real scalar coordinate $w$ and twelve coordinates each for the $h_i$ and $d_i$, write all the quadratic expressions below homogeneously, setting $w=1$ on an actual realization. The equation constraints are $|h_i|^2-1=0$. The nonnegative expressions are
$$
 B^2-|d_i|^2,\qquad -x_i,\qquad -x_i(x_i+L_0),\qquad
 Rg_i-(1.92-2B),\qquad [Rg_i-(1.92-2B)](1.415-g_i).
$$
In the tests with an initial transverse direction also use $U_i=.661 y_i-(-1)^i .750z_i$, $H=.012 B$, $J=.109s^3$ and the two nonnegative expressions
$$
 (J+H)^2-U_i^2,\qquad
 3s^6+64(2JH+H^2)-12s^2(y_i^2+z_i^2)-64U_i^2 .
$$
These follow by $|Z-U_i|\le H$. Write $C=w^2$, $A_i=(P_i-P_{i+1})\cdot h_i$, $V_i=1-\sigma_i h_i\cdot h_{i-1}$, and take $\sigma_i$ to be a sign of that dot product, choosing either at zero. Thus the last line in (1) bounds the sum below by $V_i$. All signs are covered by six patterns up to cyclic rotation. Under a one-step shift one also reverses height, preserving the optional tests.

Use nonnegative weights $\mu_i$ of positive sum, and $0\le\alpha_i\le\kappa\min(\mu_i,\mu_{i-1})$. By (1),
$$
                 M\sum\mu_i\le\sum_i(\mu_i A_i-\alpha_i V_i).
$$
Consequently an upper bound on the latter polynomial for each sign pattern suffices. For clarity, writing $G_j$ for the nonnegative constraints and $E_j$ for equations, a certificate consists of
$$
 b C-\sum_i\mu_i A_i+\sum_i\alpha_i V_i
       -\sum_j u_jG_j-\sum_j v_j E_j+\epsilon I\ \succ0,\qquad u_j\ge0.
$$
Here the identity is the sum of the squares of all 25 coordinates. At a solution it is at most $1+4+4B^2<7$. This proves $M\le(b+7\epsilon)/\sum\mu_i$. The comparison is valid whether or not the minimizing directions, or any part of the proposed solution, are unique.

## Verification

The [source](../scripts/r1673_four_ray_cones.py) uses the following three lower comparisons. Decimal arguments here are exact.
$$
  (\kappa,t,\eta)=(.54,.64,.003),\quad(.58,.68,.0111),\quad(.63,.75,.02690).
$$
On the first branch put $u=\sqrt{1-c^2}$ and complete the square. The loss is at most $(2\kappa-1)^2/(4\kappa)$. On the second branch the expression before subtracting $\kappa c^2$ increases in $c$. For the strip $i/20000\le c\le (i+1)/20000$, use the left endpoint for that expression and the right endpoint for the subtraction. Start at $i=\lfloor 20000\sin t\rfloor$ and end at $19999$. These strict scalar checks and all outward roundings of sines and cosines use Arb at 128 bits.

In the matrix test the numerical SDP selects multipliers only. They are rounded on a common scale $10^9$, clamped to respect the sign and cost constraints, then verified directly on the rational matrices. In the resulting integer multiplier units try $\epsilon$ equal to zero or successive powers of ten from $10^2$ to $10^6$. Clear denominators by $10^{36}$ with a divisibility check. Test **every** leading principal determinant using integer arithmetic, and divide by the actual sum of weights. Only strictly positive definite certificates are accepted. For each selector the untracked JSON gives the rational bounds and the integer multipliers in order $b,\mu,\alpha,u,v$. It can be regenerated without retaining any search state.

## Bounds on the real aperture

Here are strict upper bounds on $M$ from the checked certificates at $s=1.030$, $\kappa=.54$, $t=.64$, in order $----,+---,++--,+-+-,+++-,++++$. A transverse test means the stated initial $T$ restriction. Each row uses a single length and angle for every pattern.

| $a_*$ | transverse test | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|
|2.335|no|1.909|1.927|1.898|1.945|1.841|1.697|
|2.375|no|1.954|1.975|1.948|1.993935|1.892|1.751|
|2.375|yes|1.879|1.932|1.921|1.969737|1.874|1.738|

For $D\ge4.422$ we have $M=1.994$, so the middle row is impossible. The first row is impossible even for $D\ge4.00$, giving $M\ge1.994-(.422/2)^2>1.949$. The transverse row is impossible for $D\ge4.13$, since $1.994-(.292/2)^2>1.972$. At $D\ge4.422$ this last exclusion extends to $a\le2.392$. Indeed replacing that $a$ by $a_*=2.375$ costs at most $.017(1.415)=.024055$ in the left sides of (1), still leaving the $1.92$ floor used for the same certificate. The bound $1.969737+.024055<1.994$ suffices. The floor argument also works for all $a>\sin(1.030)$ below the stated interval.

In particular the short-ray test on a unit circular aperture can now use reference reach $.2505$ instead of $.2576$. Suppose $.421<V<.422$ so that $(1-V)/.2505$ lies in the first row. Use the same entrance assumptions as in R1670 at the other pose, including the quarter-unit incoming geodesics, horizontal radius $>.710$, signed height $>.259$ and signed vertical direction with horizontal component at most $.16$. Even under length comparison factor $1.000003$ the transferred directions cost less than $.08$ by the same argument, since $.25+1.03B-1.28/B<.000007$ with $B=1.000003$. At a transferred length in $[1.03/B,1.03B]$ the sine exceeds $.856$ and is below $.859$, the cosine exceeds $.513$. Thus the absolute vertical separation exceeds
$$
 2(1+.96\cdot.856-.24\cdot.487)>3.40,
$$
and horizontal separation exceeds $\sqrt2(2.74)-2(.24\cdot.859+.487)>2.48$. This gives $D>4$ even after dividing by $B$. Hence **no completion** can work in this range, even without preserving radial symmetry, for every whole initial diameter at least $2.505$ under the required tube condition. The numerical sector near this cut in [R1661](../notes/2026-12-10-r1661-four-saddle-sectors.md) motivated the ranges. This application concerns the true traces if they meet the hypotheses. Further shortening the entrance requires separate tests.

## Reproduction

Use Python 3.12 on Ubuntu, with the following invocation for each selector 0 through 13. The source SHA-256 is `777df529324ac845176e0b49de4d0bb70c4ea8a44ea6800f87d259dfdca72eb2`. The selector modulo seven chooses $1000s$ from $770,825,875,915,960,1000,1030$. The quotient selects the transverse test. Each selector runs $1000a_*=2335,2375,2420$ and all three $\kappa$ rows. The last radius did not pass the required strict joint test in these trials. Solver output hashes can vary with the installation. The determinant checks are independent of those choices.

```bash
python -m pip install --only-binary=:all: python-flint==0.8.0 numpy==2.2.6 scipy==1.15.3 cvxpy==1.6.5 clarabel==0.10.0 scs==3.2.7.post2 osqp==1.0.4
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAY_ANGLE=6 python -u scripts/r1673_four_ray_cones.py
```

Native run 48663582545, SHA-256 of the untracked `cert.json` per selector

| selector | SHA-256 |
|---|---|
| 0 | `295a042286d0281752ec210a8da3bd21ac05b347743f0e6c0abc4f9e4b84a0a6` |
| 1 | `05c74f067b5698626fb29ab7d4ae14f574f24256b5e6caa2b82add1ac5e3c246` |
| 2 | `70cd83c8ae8361c7e7193cfa0bb8a84394a77642c519d9fec4ab55a25614a803` |
| 3 | `a4a122966daf9420f695f8809c1a4a9daefdbd42b76ae82563c4f6a51d18a82f` |
| 4 | `463b0a3bbd2e33a2637833acfe11670a53195488a29be909dcba033f296f3b2e` |
| 5 | `f3d09dc9160f80b47a6ab4f1aa01290f6b701c50b785ae01356f848faae9d885` |
| 6 | `bff2684198b474493c9265caf76684cca2f3b8a778c8f839fa3e76724e827370` |
| 7 | `d307f9e8885905e33bb92ecf4b2ee955603dbbee71771bbb82683dbc5793368d` |
| 8 | `061aaa3a7d100471cf9bca92b0c029564a145c068fd89a071353311c4aefecdc` |
| 9 | `6b2de4bee83def4ef0438dae136a673bb7bb5817fed4344cba60413763afba8b` |
| 10 | `898d981bef7f4336ae8a8b7a05ae3af533fd53260c3b207b3242e33b783d54e7` |
| 11 | `847517e639d72228c8e9cd8e64c26e1c855325de3fa7d6c233a2264eda95ab68` |
| 12 | `24417ce59775d879df827f641dda4555e6595a0203a1a78464b6f9227f0b0f0b` |
| 13 | `f62f0e06b45b148671740c056bd6ce52290d694900d175b5471a72430670adac` |
