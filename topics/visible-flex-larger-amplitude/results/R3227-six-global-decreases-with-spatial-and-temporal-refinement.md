# R3227. Six true decreases on the B motion, including simultaneous material and time refinement

Let $M$ denote the squared-speed price of R2874 in ppb, on all times in $[0,1]$, labels on the closed sphere and unit directions of the same initial metric $g_B$. Append the R3179 motion $Y_*$ to the R2874 chain. Then
$$
 \begin{aligned}
 M(Y_1)&>18507.813>11750>M(Y_2)>7619.779>2147>M(Y_4)\\
 &>1376.57>931>M(Y_8)>566.448>350>M(Y_{16})\\
 &>125.586>16.2>M(Y_R)>3.10349449>1.496067>M(Y_*)>1.20 .
 \end{aligned}
$$
The final step decreases the actual maximum by more than $1.6074$ ppb. It increases the material band on eleven pieces, increases the time resolution there and changes the two shared positions obstructing refinement in R3107. The motion retains the five R2862 meshes, $D_0<3.306938$, $\operatorname{reach}>.3307>.1D_0$, $\delta_{\rm mat}>.66289>.2D_0$ and $\delta_E>.06459$. The final $.01$ ppb tolerance remains open.

**Every positive step from the old motion.** Take $Y_s=(1-s)Y_R+sY_*$ with a constant $0\le s\le1$. All the geometric bounds above hold at every step by R3179. Since $Q<.057$ there, the pointwise squared-length identity implies
$$
 M(Y_R)-M(Y_s)\ \ge\ s\,[M(Y_R)-M(Y_*)-(1-s)Q]
 >s(1.5504+.057s)\qquad(0<s\le1).
$$
The actual maximum depends continuously on $s$ by compactness. Hence every price between the two actual maxima is attained in this family, in particular every price in $[1.496067,3.10349449]$. For an additional prescribed positive decrease $d$ less than $1.6074$, any $s\le1$ with $s(1.5504+.057s)\ge d$ guarantees that decrease from $Y_R$. No ordering of arbitrary intermediate steps is needed.

**Proof.** Use R2874 and R3107 through $Y_R$, R3179 for all geometry and the two-sided price on piece 13, and R3203 for the fifteen unchanged intervals. Here are the other ten upper bounds including all times and the polar limit. Each piece has 981 shoulder and 652 disk cells. Test the full transformed Gram differences of R3179 and verify the mass hypotheses there. The first price on 9 uses just the four-point enhancement below.

Piece | Shoulder | Disk
---:|---:|---:
8 | .707 | .392
9 | 1.282 | .823
3 | .693 | .218
4 | .891 | .236
5 | .578 | .437
14 | .461 | .289
15 | .474 | .291
16 | .480 | .309
21 | .643 | .565
25 | .317 | .415

**The four-point estimate.** On each axis use $H=I-\Delta^2/6$ with central second differences. At each physical clock the check records the largest spectral norms of $F,H_1F,H_2F,H_1H_2F$ on the material mesh, ordering longitude before radius. Here $F$ is the measured transformed difference, before clearing denominators. Reflect in the radial cosine variable with even symmetry. Longitude reflection conjugates the matrix by $\operatorname{diag}(1,-1)$. For each of the four maxima add $d(5/3)^j$ with $j$ the number of $H$ factors, with the R3179 grid reserve $d=.023$ on the shoulder and $d=.055$ on the disk. Let $A$ be the maximum after this addition. The slight upward roundings $1.667,2.779$ in the program also cover the extra few operations on matrices of order $10^{-9}$.

The ordinary cubic interpolant on the nodes $-1,0,1,2$ at $s\in[0,1]$ is
$$
 (1-s)\left(F_0-\frac{s(2-s)}6\Delta^2F_0\right)+
 s\left(F_1-\frac{1-s^2}6\Delta^2F_1\right).
$$
Thus its tensor product is controlled by $A$ for the truncated difference without any denominator. For the cleared version multiply by $q=(r/r_{\min})^2$ on positive disk cells, taking $q=1$ otherwise. In the radial cosine coordinate $1\le q\le b$ and $|q'|,|q''|<.15$ since $r_{\max}/r_{\min}\le 9/8$. Applying the radial filter $H_2$ after multiplication by $q$ rather than before costs at most $.15(\pi/112)A/3$ by the two neighboring terms. For the remaining linear weights the error in interpolating $q$ is at most $.15(\pi/112)^2/8$. Dividing by $q$ at the test point therefore leaves at most $1.002A$.

In each coordinate the cubic approximation error is at most $3/128$ times the fourth power of the mesh step times the fourth derivative norm. Cubic evaluation has norm at most $5/4$. Hence for unit contractions of the cleared trigonometric polynomial the tensor approximation costs at most
$$
 \frac3{128}\left[(34\pi/112)^4+\frac54(294\pi/864)^4\right]<.060
$$
times its full norm by Bernstein. After dividing by $q$, this costs at most $.060 b$ times the unknown maximum for the truncated uncleared matrix. Consequently in the numerator of the price one may replace $1.32 b(m+d)$ by the smaller of that expression and $1.002A/(1-.060 b)$. No change is made in the time law or the time extension.

**Sharper reading of the same arrays.** Apply the one-dimensional cubic formula to the measured values first. Its total filtered weight is $3s(1-s)\le3/4$. Thus with measured maxima $m,m_q,m_r,m_{rq}$ in the order above, one may use
$$
 A'=\max_{a,b\in\{0,3/4\}}
 [(1-a)(1-b)m+(1-a)b m_q+a(1-b)m_r+ab m_{rq}].
$$
On the disk keep $A=\max(m,m_q,m_r,m_{rq})$ for the commutator with $q$, costing at most $.002 A$. Apply the **original** cubic interpolation to the measurement errors separately. Its Lebesgue bound is $5/4$ because the sum of the two negative weights in absolute value is $s(1-s)/2$. The two-variable charge is therefore at most $1.563d$ on the shoulder and $1.577d$ on the disk, since the ratio of $q$ at a contributing node to its value at the test point is below $1+.30\pi/112$. These upper roundings cover also the arithmetic on the filtered arrays.

For $P,Q$ denoting the two interpolations and $e_i=(3/128)(d_i h_i)^4$ use
$$
 I-PQ=(I-P)+(I-Q)-(I-P)(I-Q).
$$
Indeed $(I-Q)f$ is still a trigonometric polynomial of the same allowed first degree. The last term costs $e_1 e_2$ times the norm. Hence the total factor on the unknown norm before denominator undoing is at most $e_1+e_2+e_1e_2<.052$. Thus on the shoulder the numerator before restoring the spectral tails can also use $(A'+1.563d)/(1-.052)$, on the disk $(A'+.002 A+1.577d)/(1-.052b)$.

**The next largest shoulder price.** On 9 the $\ell^1$ clock mass is below $4.173$, so the $.013$ grid reserve of R3179 applies with the same native and preconditioner bounds. The measured $m,m_r$ are below $.868713$ and the other two measured numbers below $.881920$. Thus $A'<.878619$, and $k<.013412$. The bound on the true nodal error in ppb is below
$$
 \frac{(.878619+1.563\cdot.013)/.948+.002}
 {1-1.32(.013412+2\cdot10^{-7})}<.968.
$$

Here the ordinary time degree would be 64. On a fixed unit tangent let $A_k$ be the R2618 approximation at accuracy $1.001\cdot10^{-k}$ to the R2151 differential. Let $L$ be the correction up through $Y_R$ and $V=d(Y_*-Y_R)v$. The respective degrees of $A_9,A_{13},L,V$ are bounded by $23,28,8,32$. In ppb replace the term $10^9|A_{13}-A_9+V|^2$ in $10^9|A_{13}+L+V|^2$ by $.00475$. This costs at most $.00475$ since
$$
 |A_{13}-A_9+V|\le1.002\cdot10^{-9}+6.90\cdot10^{-7}/.22477
$$
by the R3179 shoulder FRESH_JETS report on piece 9 and the initial lower stretch. The remaining degree is at most $23+32=55$ by expansion about $A_9+L$. Thus the whole shoulder of 9 costs below
$$
 1.182(.968+.00475+.000201)+.00475+.000201 <1.156
$$
by $\sec(55\pi/308)<1.182$. Consequently even after a further change only on 13 this shoulder stays strictly below the lower bound on $M(Y_*)$.

On 9 the elementary test used for the lower bound of R3179 also gives
$$
 \frac{.868712-.013}{1+.013412+2\cdot10^{-7}}>.844
$$
for the true shoulder peak. Thus both 9 and 13 must be changed to go below $.84$ ppb.

On piece 4 use the same $.013$ grid reserve since the clock mass is below $4.172$. There $m,m_r<.581397$ and $m_q,m_{rq}<.588102$. Hence $A'<.58643$. With the same bound on $k$, the full price is below
$$
 1.262\left(\frac{(.58643+1.563\cdot.013)/.948+.002}{1-1.32(.013412+2\cdot10^{-7})}+.000201\right)+.000201<.827 .
$$

**Other reports.** [Metric on 8, 9, 3, 4, 5](https://github.com/Rogerhu12/math-research-public/actions/runs/49071695302) with [source](https://github.com/Rogerhu12/math-research-public/commit/33afbe6a8aa0cb7ea8f5190aa0aca20b06a60585), and [metric on 14, 15, 16, 21, 25](https://github.com/Rogerhu12/math-research-public/actions/runs/49072471241) with [source](https://github.com/Rogerhu12/math-research-public/commit/e2a99e4406f4e0b5acea6b9ff0c6113ca2cd5e4b). Report SHA-256 by group then chart then piece as listed

```
c0e972928f7ca61f94069abb21e2cfcf50d7ce0c55ea9737d5ec110c6fb30d17
ff49aad039da857de3096cef0f5587c8deaf373242311ce3e8fa16dbe00091de
b43780568d42564ed90046cc9236784669952f72eb928bc8e4870c0e9eb45a81
da87051d7b19a91a60aa12a4d9c149c417b97474129ff52b8f006aa1eb7bdda7
d86f0ef5665544bc5e893c5704b63c7e8553b7dc55cde19a2811d5716416cdbb
99fefe0d947b6a4e5985f62aaaf7ae9bf843e49186669d97721cac8733269b52
c3c9ac6b79c88026cd3b0013f764af68102e4f1a6c9120e3991408e56b1eb882
9ae928a8a0868eb2360a6dcbe4c3a80a3c0701b4ed0eff6ceffae69cc07d58df
fb3463f89f4e113048bc81862bb0e259f8795202830d72c70118372a847f01f9
6ea5b63dd51ce439f858d32d2abf63288438c2e629e89a98daa2778121be652e
0437260fc17863d3383d38fb9581be4a28217b3cbee3e737fb89cc4ae8c47622
62909338afffee15c65cadb62d06c3afe25c6230f4cfcd4d2c954f8cda3a541a
2858850d21810c88c7ca82d347f9dc69f88e02eec5eac98438b25f16bd4f8dfc
992a5b25e934b11c28a5171bea41c9816d772845b3be697366604e72445b5692
236623b4b5e375f103807f2c35d502546c07b8598e0a62007239934612ff5ccb
a4b415de2e8dae952d63c515646db41120ebc80e882695a70d87815ec7a5f390
544d311c944f68ec078cbe3bb15348b85442d7515ff94999e14147e2131463d8
dbc4c4392c88631cf0e5d2f223ec37f01948367d8fbfcbcb827be03963305df3
8ba1eb2456cf5f81f7ff6aaff9ebb916b46cb984da0da39dabf306acb200e317
b4eb5a10d1c2e95bdeada4a655e9ac2b55167e8030db5573b9dd6577028bbbfa
```
