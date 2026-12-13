# R3299. The fifteen retained intervals have true joint price between .364248 and .578582 ppb

Take the fifteen closed intervals of R3203 in the same motion, chart system and metric $g_B$. The lower bound follows already on the shoulder of interval 10. The following bounds are for the extrema on the whole shoulder at all times of each interval. The full disk estimate is as in R3203. Hence the upper bound holds over the entire material sphere, including all directions and all fifteen time intervals. It also holds if we include the closed interval 21 of $Y_*$, as proved below.

Piece | Lower ppb | Degree $d$ | Upper ppb
---:|---:|---:|---:
0 | .105011 | 36 | .199580
1 | .038787 | 17 | .103505
2 | .030229 | 21 | .086516
6 | .328858 | 34 | .527736
7 | .228147 | 21 | .394666
10 | .364248 | 22 | .578582
11 | .364248 | 32 | .561554
12 | .249955 | 26 | .397968
17 | .274366 | 21 | .453764
18 | .314523 | 25 | .502478
19 | .314523 | 34 | .494766
20 | .160497 | 25 | .272448
22 | .216343 | 16 | .437845
23 | .210482 | 34 | .352199
24 | .117880 | 30 | .206599

**The shoulder at a fixed clock.** Take the same fifteen intervals and charts as R3203. The disk remains below $.49$ ppb. For each of the 965 shoulder cells use the R3203 mixed and pure approximation tests. Start at degrees $22,32$ respectively, reducing these degrees locally as follows. For local ellipse parameter $R$, center $c$ and positive half width $h$ in the global Chebyshev variable, use
$$
 x=|c|+h(R+1/R)/2,\quad y=h(R-1/R)/2,\quad
 D=\min\{2+h(R+1/R-2),\sqrt{(x+1)^2+y^2}+\sqrt{(x-1)^2+y^2}\}.
$$
These are two upper bounds on the sum of distances to the global foci by R3203 and by convexity on the enclosing rectangle. Add $10^{-13}$ to $h,|c|$ for the stored boundary exports. With $s=(D+\sqrt{D^2-4})/2$ use $s$ in the two R3203 tests separately. For resulting degrees $l,k$ take $L=\max(10,l+5,k)$ as there is no shoulder denominator to clear. In the R3203 nodal price use $f=\sec(L\pi/168)\sec(278\pi/1536)$ in both occurrences of the ordinary spatial factor. Call the largest resulting ppb price $m$.

**Smaller time degree on the same grid.** Use R2618 on each interval separately. On an arbitrary $g_B$-unit direction take its R2151 tangent approximation of degree 120 and add the actual degree-eight correction, writing this sum as $\sum_{j=0}^{120}v_j T_j$. Let $r_j$ be the reported upper tail after degree $j$ from R2618. Thus $r_{120}<10^{-14}$. The polynomial has norm below $1.00001$ by R3203. Take
$$
 a_0=1.00001,\qquad a_j=2.00001\ (1\le j\le8),\qquad
 a_j=\min(2.00001,r_{j-1}/2.06)\quad(j>8).
$$
Indeed R3203 gives the stronger pointwise bound $1.000001$ before this replacement, hence the coefficient bounds by cosine orthogonality. At $j>8$ only R2151 contributes. Its absolute coefficient charges enter $r_{j-1}$ with multiplier $2.06$ times at least one by the R2618 tail construction.

For each $1\le d<N=4d_{13}$ define
$$
 c_d=10^9\left(2.01 r_{120}+
 \tfrac12\sum_{i,j=0}^{120}a_i a_j
 \left[\mathbf1_{i+j>d}+\mathbf1_{|i-j|>d}\right]\right).
$$
Deleting all terms above $d$ in the squared length costs at most this amount in ppb including the tangent substitution, by the product formula for $T_i T_j$. Apply the ordinary cosine norming bound at the original times. The entire shoulder price on that interval is below
$$
 (m+c_d)\sec(d\pi/(2N))+c_d .
$$
For a lower bound use R3179's nodal test $(m_{\rm grid}-.012)/(1+k_{\rm grid}+2\cdot10^{-7})$ on a single recorded cell. All coefficients and intervals belong to the same original physical path $Y_R$ on those fifteen pieces, hence also to $Y_*$ there.

**The retained changed interval 21.** This is one of the eleven changed pieces of $Y_*$ and is disjoint in its interior from the fifteen just discussed. It already has disk price below $.565$ by R3227. For the shoulder the R3227 records give $m,m_r<.399225$, $m_q,m_{rq}<.408622$, $k<.013412$ and clock mass below $4.173$. Consequently $A'<.406273$ there and the $.013$ grid reserve gives a nodal bound
$$
 \frac{(.406273+1.563\cdot.013)/.948+.002}{1-1.32(.013412+2\cdot10^{-7})}<.461 .
$$
Use R3227's expansion about $A_9+L$ with degrees $24,29,8,32$ for $A_9,A_{13},L,V$ respectively. The R3179 shoulder report gives $|V|\le5.353\cdot10^{-7}/.22477$. Thus the quadratic replacement costs at most $.00285$ ppb and leaves degree at most 56. Since $\sec(56\pi/308)<1.189$, the shoulder price is below
$$
 1.189(.461+.00285+.000201)+.00285+.000201<.556 .
$$

[Run 49085563994](https://github.com/Rogerhu12/math-research-public/actions/runs/49085563994), [source](https://github.com/Rogerhu12/math-research-public/commit/01238368dd33441f2e27d1b816eeaef5d0aecf67). Job 150990096454 uses 192-bit balls on R2618 and R3111 reports, with the upper exports checked against the balls. The last column is rounded further upward. The SHA-256 of the fifteen rows is

    e192629d3b021b052b9d0028d0fdf1d99424f52a57d18cabd12c3dd1efd9b5fe
