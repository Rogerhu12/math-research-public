# R3094. Whole-time reach with both complete fine windows

**Whole B motion.** The fine motion of R3090 is a continuous path in spatial $C^2$ of embedded spheres of reach $>.3307>.1D_0$ at every real time. It retains both uncut windows with whole-sphere errors below $9.86,.60577$ ppb and whole-time error below $36.7$ ppb on its own fixed B metric. In particular the fine-motion geometry and the original B meshes are now available together.

On the early window use the 62-clock positions and the two degree-eight interiors of R2838 with the true R2151 background. Apply R2778 with R2850 global Chebyshev conversion and $k=3.02378$. The background retains time degree 24 on each piece, discarded weight mass below $3.53\cdot10^{-25}$. The retained spectral mass is below 6.784 and its tail below $4\cdot10^{-51}$. Use both signs on the full product of the radial strip, quadrant and time interval, including the $6\cdot10^{-6}$ arithmetic and tail reserve. All 1234 shoulder and 812 disk strips pass on each piece with the following strict lower bounds.

Piece | Shoulder stretch | Margin | Disk stretch | Margin
---|---:|---:|---:|---:
20 | .20681 | .000261 | .81765 | .46130
21 | .20696 | .000214 | .81765 | .49379

Use R2987 on the late window, R3090 at all exterior joins, and R3006 elsewhere.

**Transport with thirteen fixed maps and two simultaneous drops.** Use the *other* fixed initial map and metric of R3082 at all three levels below. Keep all thirteen of its marked maps. In the notation of R3089 take

1. $Q_1$ with $\lambda=1$,
2. $Q_2$ with $\lambda=17/25$,
3. $Q_4$ with $\lambda=0$, inserting both complete R3090 fine windows and their connections **before** R3074 transport and dilation.

The windows and their exterior strips are disjoint from the marked supports and the entire R3085 modification. Thus the new geometric bounds and R3082 give reach $>.3307$ throughout at every level, with the same endpoints and displacement bounds. In particular the last path refines the actual radial and angular spaces and the time partition in both windows. Its price there is relative to the R2698 metric after transport. Over the whole movie this price in ppb is bounded by
$$
 14.271+(1+14.271\cdot10^{-9})36.7<50.98 .
$$
On the extended R3089 interval $I$ its peak stays below $.01$ ppb, as it does at the thirteen clocks. On $I$ the same two strict decreases of R3082 hold.

Write $M_j$ for the three true whole-time peaks on the R2698 metric in ppb. Then
$$
 M_1-M_2>14,\qquad M_2-M_3>13.5 .
$$
Indeed at $x=17/25$ the witness $L(x)$ of R3089 exceeds $64.60$, so the second inequality follows. A maximizer of $M_2$ lies on the early piece of R3089 since the complement costs below $30.48$. At that maximizer use R3089's signed quadratic $H$ with $y=1$. The switch from $Q_2$ to $Q_1$ is on another interval and leaves this evaluation unchanged. Thus
$$
 M_1-M_2>(1-x)\left((64.60-30.48)/x-6.06\right)>14.
$$
This construction keeps the windows intact. The smaller upper bound $30.48$ of R3082 pertains to the rational continuation without those insertions. The full tolerance is open.

[Run 49046489796 source](https://github.com/Rogerhu12/math-research-public/commit/87398cd3edcf19a8c34a2270fc60ebc4cd6e6394) parts 0–3 in piece order, shoulder then disk. Report SHA-256

```
c5705f22d2b629c22289f668d7ba9f247192be40249bb2fb449ab1706c51b650
3c743ce3b10e674be93c8288ec617813591af162044a710fe0b926dadeb10cf7
7ce2ce2a125e3758692c1ebf0420e559475c0208e61924d548518f74caf3584c
c552b9ed425514c050bc75216a132741e35376ddce90f53e1ab1843e2b073353
```
