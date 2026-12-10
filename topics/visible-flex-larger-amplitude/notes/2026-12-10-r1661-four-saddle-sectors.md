# Four interacting saddle sectors on one static surface

**Numerical experiment.** A question for [R1661](../results/R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md) is whether the single moving disk can already acquire four alternating high and low marks without curvature or chord failure by those marks. The inner portion remains missing. All numbers below describe floating point samples. In particular neither the continuum curvature bound nor the annular metric tolerance is established.

## Reproduction

From this topic use [the C++ source](../scripts/r1661-four-sectors.cpp) and [the selector](../scripts/r1661-select.py). With the experiment number in place of 7 run

```bash
python3 scripts/r1661-select.py 7 > four.cpp
g++ -std=c++17 -O3 -o four four.cpp
./four | tee four.txt
sha256sum four.txt
```

The table gives the native Actions run and SHA-256 of the uncommitted standard output for each fixed experiment. The experiments use the Ubuntu runner and no runtime arguments. The sources contain the grid sizes and random seeds. Floating point search paths can depend on the compiler and standard library.

| case | native run | four.txt |
|---|---|---|
| 1 | 48655013412 | `df49579f2e83de45aa814199a13e377296be68a5a26fee2d4ac9b4b2c612668b` |
| 2 | 48655543656 | `e9c00d948e0ba2851d6472aba232bcf6612bb573a29f649237260014a428ea70` |
| 3 | 48655839129 | `11ea90d4f3442c8fe3d729af837f74aaffaaaa718f764968dfc0ca5cb5d4f13a` |
| 4 | 48656615378 | `c2895574a609512f880929dcb2938cb31cb91a4a0e400dac0c70fb581202bacc` |
| 5 | 48656713169 | `fe415d7eb17c4ed1661a5d1f6457172153e5c1750991a5a1a8cae920cfa1b834` |
| 6 | 48657322164 | `2a497d368ecda70aa6b9aa8935560174a33659acde6e741a01d51fa6cd390d60` |
| 7 | 48657778877 | `ad4b69965db21db71773b35d7db1d0e8007658c130e3d81a552af0361bda03db` |

## Metric and propagation

Use the notation of [R1656](../results/R1656-opposite-fans-through-a-simultaneous-geodesic-neck-and-first-contact.md) with
$$
 r(0)=1,\quad p=r_v=-\cos\alpha,\quad \nu=\sin\alpha,\quad
 b=\alpha_v=B(\alpha)\left(\frac{\alpha}{\alpha+10^{-8}}\right)^{1/3},\quad
 k^2=\frac{b\nu}r,\quad X_\alpha=\frac1{\sqrt{br\nu}},\quad J=r^2 k.
$$
$B$ is piecewise cubic Hermite on knots $j/5$, with centred slopes, duplicating the initial value at the left ghost knot. Case 3 varies the first thirteen values and the final angle. Its final printed choice, used verbatim in cases 4 through 7, is
```
3.7707072446339414 3.5592795032878199 3.4649405005080696 3.757691485756816 4.4427601509527319 5.1857312309156711 6.1875848203021615 7.0480268757976523 7.5896953387148454 8.4368471099572524 9.9905319112572109 11.590193774575576 13.705139736776642 2.2568432223725354
```

The last entry is the final angle. The next two knot values for interpolation in the code are both $10.6$ after the thirteen listed ones. The coordinate $X$ here is angular propagation distance. The normal rotation on an axis is $\sigma=\int k\,dv$.

Write $a=(\log\nu)_X$ and $g=(\log J)_X/2$. In a first quadrant half-sector use the R1656 free fan with zero central control. The contact width is now $\pi/4$, and there are four quarters with alternating signs. Put $X_s=C,u_s=-P$, $X_t=Q,u_t=B_1$ on the incoming patch, $x=P/C,w=Q/B_1$. With $S=X_{st},D=P_t$,
$$
 S=a(PB_1-CQ),\qquad D=g(CB_1-PQ),\qquad (B_1)_s=-D,\qquad Q_s=S.
$$
At contact use $X_t=B_1,u_t=Q$, now with $1/w=Q/B_1$, and
$$
 S=a(PQ-CB_1),\qquad D=g(QC-PB_1),\qquad (B_1)_s=S,\qquad Q_s=-D .
$$
This is the two-sided characteristic continuation with equal reflected inputs at the opposite edges. The code uses a shifted tip, graded mesh and three midpoint corrections per cell, reinterpolating onto rings of constant $\alpha$. One must control the solution when the earlier invariant box arguments for $a,g$ cease to apply.

Use $E=F_v$, $T=F_u/r$, $N=T\times E$, and
$$
 l=\frac{-2bx}{1+xw},\quad m=k\frac{xw-1}{1+xw},\quad n=\frac{2\nu w}{r(1+xw)} .
$$
The frames are integrated by orthogonal increments in both radial and angular directions, giving two paths to each sample. At $u=0$ the axis is
$$
 F=(1-v,0,0),\quad E=(-1,0,0),\quad T=(0,\cos\sigma,-\sin\sigma),\quad N=(0,\sin\sigma,\cos\sigma).
$$
Reflection across $\pi/4$ interchanges the first two spatial components of $F,E,N$, with an extra minus for $T$ and $m$. The shift $u\mapsto u+\pi/2$ acts on points by $(x,y,z)\mapsto(-y,x,-z)$, and on $N$ with an additional minus. All four marks in R1661 are on this one ring, independently of any change of exterior.

## What the runs measured

Case 1 used a preliminary input and an earlier mesh. At $N=3072$ it gave $V=.472364$, $Z=.251155$, largest sampled absolute principal curvature $4.19435$ and a self chord radius $.239016$ at the $.02$ cutoff, already too small. Case 2 had the wrong sign in the post-contact angular balance. At $N=2304$ the diagonal discrepancy was $.08777$ and the position path discrepancy $.0126$. Its outputs are discarded. Case 3 corrects that sign and searches with a curvature and stroke objective on $80,128,196,256$ grids using seed $99932267$. The $2304$ check of its last input gave $Z=.25940123$ and largest sampled curvature $3.81885$. The initial depth $.98$ fails the descent bound in R1661 at these values.

Case 4 increased the backing depth to $1.02$. Its $3072$ grid gave
$$
 V=.421735385,\quad X=1.629562757,\quad p=.633483401,\quad r=.774861209,\quad \sigma=.848011435.
$$
At $u=\pi/4$, the low mark has
$$
 A=.71176269,\quad Z=.25940123,\quad E_z=-.98751163,\quad N_z=.15754610,
 \qquad (l,m,n)=(-3.245169,0,3.786288).
$$
At $u=0$, $(l,m,n)=(0,-3.505302,0)$. The gradient of the position is still inconsistent at the level needed for closure, as seen below.

| case | $N$ | maximum position path difference | maximum frame vector difference | largest relative angular edge defect | largest sampled absolute principal curvature |
|---|---|---|---|---|---|
| 3 | 2304 | .00001461 | .0001408 | .0006602 | 3.818849 |
| 4 | 3072 | .00001001 | .0001001 | .0005850 | 3.818850 |
| 5 | 3520 | .00000909 | .0000841 | .0005600 | 3.818852 |
| 6 | 4000 | .00000814 | .0000743 | .0005630 | 3.818853 |
| 7 | 4800 | .00000673 | .0000600 | .0007014 | 3.818851 |

The defects are rounded upward. The angular edge number compares the discrete edge length with $r\Delta u$ on the interior edges checked by the code. It is far above the required precision and does not decrease monotonically. These computations cannot establish convergence of the derivatives.

Case 5 exports the full lip for $N=1408,2816,3520$, rows labelled `sector` with $N,j,\theta=\pi/4-u,F,E,T,N_{\rm normal},l,m,n$ in that order and $u=j\pi/(2N)$. Case 6 takes $N=2000,3200,4000$ and
$$
 W=-\sqrt{1-.16^2}\,e(\pi/4)+.16 h,\qquad F_0=F(V,\pi/4).
$$
Its nearest grid points give the following last-mesh traces. On the other side of the median take the opposite sign for $W\cdot T$.

| $\theta$ | $z$ | $E_z$ | $N_z$ | $W\cdot T$ | $W\cdot E$ | $W\cdot N$ | $W\cdot(F-F_0)$ | $rn$ |
|---|---|---|---|---|---|---|---|---|
| 0 | -0.259401225 | -0.987511632 | 0.157546107 | -9.45762481e-17 | -0.00248541858 | 0.999996911 | 0 | 2.93384706 |
| 0.0498727834 | -0.258349954 | -0.985068057 | 0.163298042 | -0.145794847 | 0.00964120001 | 0.989267866 | 0.00282339676 | 2.93523219 |
| 0.0750055246 | -0.257016843 | -0.982290366 | 0.168277783 | -0.217831985 | 0.0225394968 | 0.975725985 | 0.0063672458 | 2.91212531 |
| 0.0899280897 | -0.255968102 | -0.980174253 | 0.171620051 | -0.259580891 | 0.0319840764 | 0.965191577 | 0.00912822882 | 2.8877103 |
| 0.100138266 | -0.255139416 | -0.978494555 | 0.174217679 | -0.287614372 | 0.0393249537 | 0.956938619 | 0.0112933319 | 2.87281906 |
| 0.109955743 | -0.25425709 | -0.976666227 | 0.177119113 | -0.314142014 | 0.047200932 | 0.948201913 | 0.0135829908 | 2.8572569 |
| 0.129983396 | -0.252196753 | -0.972161961 | 0.184766157 | -0.366767067 | 0.0661449582 | 0.927958384 | 0.0188694547 | 2.81243119 |
| 0.150011049 | -0.249783936 | -0.966383339 | 0.195590778 | -0.416417631 | 0.0894603172 | 0.904761409 | 0.0249514433 | 2.68347814 |
| 0.159828526 | -0.248472092 | -0.963008234 | 0.202298877 | -0.439065225 | 0.102523153 | 0.89258654 | 0.0282061319 | 2.58266407 |
| 0.179856179 | -0.245534649 | -0.954843752 | 0.219187773 | -0.481048961 | 0.132421638 | 0.866635106 | 0.0353522265 | 2.34829818 |
| 0.199883833 | -0.242248653 | -0.944796712 | 0.240178404 | -0.517319277 | 0.166101339 | 0.83951838 | 0.0431060691 | 2.11991972 |
| 0.250149315 | -0.232488996 | -0.910838845 | 0.304923412 | -0.587196139 | 0.260274355 | 0.766458058 | 0.0647016544 | 1.71926154 |
| 0.300022098 | -0.220668477 | -0.866101762 | 0.37201812 | -0.636718938 | 0.354781967 | 0.684630375 | 0.0883969691 | 1.58072233 |
| 0.349894882 | -0.206657133 | -0.812083713 | 0.432657378 | -0.6735749 | 0.442982558 | 0.59166148 | 0.113752932 | 1.52058728 |
| 0.400160364 | -0.19025522 | -0.748678033 | 0.486192891 | -0.698422767 | 0.523568937 | 0.487935658 | 0.140512522 | 1.43687108 |

Case 7 reports the corresponding grid extrema through the first sample at or beyond $.16$, interpolating the last two support quantities at $.16$. It uses the independent lower bend from R1661 in the circular limit, without the small smoothing correction. 

On $N=4800$ through $\theta=.160024876$ the grid maxima of $z,E_z$ were $-.248445535,-.962937616$ and the minima of $W\cdot N,n$ were $.892336376,3.330268277$. The interpolated $W\cdot E,W\cdot(F-F_0)$ at $.16$ were $.102756701,.028263679$. Minimum sampled chord radii at the $.02$ cutoff were $.263536328$ on the active piece and $.259001923$ against the deeper exterior.

Cases 3 and 4 at $2304$ and $3072$ found sampled active chord radii greater than $.26353$ and sampled exterior comparisons greater than $.25900$. These tests use a strided subset, exclude chords shorter than $.02$, and add the outward conormal to the tested projection for the moving boundary. They cannot check the missing disk, local focal conditions or global pair minima. Case 4 also tried the last inequality of R1661 by 30000 randomized starts of 350 steps each, seed $583833751$. The best penalized sample had $d=1.11278$, outside the required short-chord range. Case 7 changes the penalty and uses 45000 starts with seed $64872123$.

The best penalized trial at $N=3600$ in case 7 gave $d=.202569476$, and the lower bound on the second chord divided by two was $.201751397$. This was $.00222969$ below $\arcsin d$. In particular the trial did not rule out continuation by the two-direction test. The search made no simultaneous test of all four axes.

The open tasks are controlling the true annular solution, its derivatives at glancing rays, and the radial or otherwise isometric continuation of the whole aperture with the required two-sided tube. The sampled excursion alone does not give a completed motion.
