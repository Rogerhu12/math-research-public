# R1530 — One exact signed collar has positive boundary winding for every time pair

**已证明，实际公共度量的带边曲面；尚非闭曲面。** Use the unchanged R1524/R1529 oblique S4 core with $h\in[1/8,1]$. There is $\epsilon_0>0$ such that every fixed physical width $0<\epsilon<\epsilon_0$ admits two genuine analytic exterior collars, a single time-independent metric on them, and full spatial second-jet agreement with the core. On each actual terminal boundary $K=.035$. Every pair of distinct times has Hopf-difference winding $+2$ in the stated common real frame, including the normalized limiting winding on the time diagonal. The limiting collar shape norm is $<4.545199$, and the true collar norm is $<4.546$ for a uniformly smaller fixed width.

This is an existence assertion for one fixed small positive width, with all its times sharing one metric. Width is not varied during the movie or used as a changing input in a purported refinement. It supplies no positive-curvature disk and no completed closed body. Global normal separation of the resulting piece is established separately in R1532.

## 1. The physical seam and full Cartesian evolution

At the northern material boundary $s=w(q)=\ell(q)+.08$, use $f=(1+w^2\tau^2)^{1/2}$, $r=(f^2+(w')^2)^{1/2}$, $a=w'/r$, $b=f/r$. In the ruling frame the second form is
$$
\begin{pmatrix}0&m_0\\m_0&n_0\end{pmatrix},
\quad m_0=-\tau/f^2,\quad n_0=\kappa_h/f-w\tau'/f^3.
$$
The circumferential and outward meridional unit vectors are
$T=aB+bQ$, $U=bB-aQ$, with $Q=(\Gamma'_h-w\tau H_h)/f$ and $N=U\times T$. Their second-form entries are
$$
n=2abm_0+b^2n_0,\quad
m=(b^2-a^2)m_0-abn_0,\quad
\ell_2=-2abm_0+a^2n_0.
$$
Here $\ell_2$ denotes the meridional second-form entry, distinct from the fixed cut function $\ell(q)$. The common seam value of $K$ is $K_0=-\tau^2/f^4$.

Let $x$ be outward proper normal distance, $p=r_x$, and write the extended metric as $dx^2+r(x,q)^2dq^2$. Its full evolution is
$$
r_x=p,\quad p_x=-Kr,\quad
n_x=\frac{m_q+p(\ell_2-n)}r,\quad
m_x=\frac{(\ell_2)_q-2pm}r,\quad
\ell_2=\frac{K+m^2}{n},
$$
$$
X_x=U,\quad U_x=\ell_2N,\quad T_x=mN,\quad
N_x=-\ell_2U-mT.
$$
The initial $r,p$ are the actual Fermi metric data of the band. The initial Cartesian data are its actual boundary frame and positions, not independent closed-loop substitutes. The angular constraints are
$$
X_q=rT,\quad U_q=pT+rmN,\quad
T_q=-pU+rnN,\quad N_q=-rmU-rnT.
$$
Differentiating these residuals in $x$ and using the displayed Gauss/Codazzi system gives a homogeneous propagation system; the zero initial residuals remain zero. The frame remains orthonormal. Thus this solves the actual immersion, not just a compatible abstract form. The initial Gauss identity supplies the true $\ell_2$, so its full spatial second jet matches.

## 2. One fixed curvature profile

Put $v=x/\epsilon$ and set
$$
K_p=\frac7{200},\quad
B(q)=\frac{2\cos^{16}(q-\frac9{20})-1}{50},\quad
\chi(v)=v^{50}-\frac6{51}v(1-v),
$$
$$
K(q,v)=K_0(q)+(K_p-K_0(q))\chi(v)+6v(1-v)B(q).
$$
Its endpoint values are $K_0,K_p$ and
$\int_0^1(K-K_0)\,dv=B$. All physical time parameters have exactly the same $K,r,p$ and therefore the same metric.

In scaled $v$ each evolution equation has a factor $\epsilon$ on its right side; the only spatial derivative loss is one $q$ derivative. The $v$ dependence of $K$ is polynomial and fixed. On a complex angular strip narrower than that of the analytic seam, denominators $r,n$ stay away from zero around the compact real trivial solution at $\epsilon=0$. The analytic Cauchy problem therefore persists to $0\le v\le1$ for uniformly small $\epsilon$, with analytic dependence on $h,\epsilon$. One precise formulation is L. Nirenberg, *An abstract form of the nonlinear Cauchy-Kowalewski theorem*, Journal of Differential Geometry 6 (1972), 561–576, Theorem 1.1 and its application in §3, [DOI 10.4310/jdg/1214430643](https://doi.org/10.4310/jdg/1214430643). The analytic-strip norms of the right side and its first derivative are $O(\epsilon)/(s-s')$; its quadratic remainder has the same one-derivative loss. Taking $\epsilon$ small makes the existence time exceed 1 on a smaller strip. Equivalently, finitely many local analytic continuations around the trivial solution cover the compact $v$ interval. Uniqueness patches angular charts and their periodic endpoints. The implicit root $c(h)$ is analytic on a neighborhood of the whole closed time interval, by the R1524 nonzero root derivative.

Reflection by the actual improper quarter supplies the southern mate. This preserves the material metric and full seam data. All expansions below, including differentiated time secants at coinciding times, are uniform on compact smaller parameter neighborhoods.

## 3. The all-pair zero crossing calculation

At the seam, the difference of two shape forms has rank one. After dividing by $h-j$, set $u=\Delta n$ and $\beta=-w'/f$. Then
$$
\Delta m=\beta u,\quad
\Delta\ell_2=\beta^2u,\quad
u=\frac{b^2}{f}\,\frac{\kappa_h-\kappa_j}{h-j}.
$$
All these divided differences extend analytically to the closed time triangle, including its diagonal. At $\epsilon=0$ the fields $n,m,r,p$ are independent of $v$, and the average meridional entry is
$$
\overline{\ell_2}=(K_0+m^2)/n+B/n=\ell_{2,0}+B/n.
$$
Consequently
$$
n_{\rm end}=n+\frac{\epsilon}{r}\{m_q+p(\overline{\ell_2}-n)\}
 +O(\epsilon^2),\qquad
m_{\rm end}=m+\frac{\epsilon}{r}\{(\overline{\ell_2})_q-2pm\}
 +O(\epsilon^2).
$$
Joint analyticity makes the remainders uniform together with spatial derivatives and normalized time secants.

At a simple zero of $u$, the normalized difference of the first correction is $\beta u_q/r$. For the second it is $(\beta^2-B/n^2)u_q/r$, since at that point the two $n$ values coincide. The initial identity $\Delta m-\beta\Delta n=0$ holds for every $q$. Thus at the nearby true zero of $\Delta n_{\rm end}$,
$$
\Delta m_{\rm end}-\beta\Delta n_{\rm end}
 =-\frac{\epsilon B\,u_q}{rn^2}+O(\epsilon^2).
$$
Every zero is uniformly simple and $B$ is bounded away from zero on its fixed root boxes, as proved below. The normalized terminal pair is therefore nonzero there. Away from these boxes its real part is bounded away from zero. This also covers the diagonal limit.

The winding of $\Delta n+i\Delta m$ is one half the sum of the signs of $B$ at the eight zeros. To see the sign without convention ambiguity, first divide by $1+i\beta$, a nonvanishing loop of winding zero. An oriented imaginary-axis crossing of real derivative $s$ and imaginary value $t$ contributes $-\operatorname{sign}(st)/2$. Here $t=-\epsilon B s/(rn^2)+O(\epsilon^2)$, so its contribution is $\operatorname{sign}B/2$. This may also be checked on $u=\cos q$, which gives the positive ellipse $\cos q+i\epsilon B\sin q$ for constant positive $B$.

On the terminal boundary $K=K_p>0$ and $n>0$. The Hopf coordinate in the common orthonormal frame is
$$
{\cal H}(n,m)=\frac12\left(\frac{K_p+m^2}{n}-n\right)+im.
$$
This map reverses pair winding. Keep its imaginary coordinate $m$ and homotope its real coordinate linearly to $-n$. For fixed $m$ the real coordinate is strictly decreasing in positive $n$ throughout the homotopy. Two distinct pairs therefore cannot coincide during it: equality of imaginary coordinates forces equality of $m$, then equality of real coordinates forces equality of $n$. The same argument on derivatives covers the normalized diagonal. The final map $-n+im$ is orientation reversing. Hence the terminal Hopf difference has winding
$$
-\frac12\sum_{\text{eight zeros}}\operatorname{sign}B=+2.
$$

The derivative certificate uses 449 fine dyadic guesses. R1524 gives a closure-residual derivative $>1/25$ on the old root tube. The new guesses are within $1/500$ of its old linear centers, and the fine-interpolant residual between nodes is at most the endpoint maximum plus
$(L(3.53+\text{slope})/2)^2/(8D^2)$, where $D=512$. Dividing by $1/25$ encloses the true root. For a directional derivative along $(1,-a)$, $a=.36$ or $1.2$, the symmetric difference has third-derivative error at most
$(L(3.53+a)/2)^3t^2/6$, $t=1/(2D)$. Variation of constants bounds the mixed second derivative in two generator directions of sizes $M_1,M_2$ by $L^2M_1M_2/4$. Applying that bound to the displacement from the cell's center to each actual root gives the additional loss
$L^2(3.53+a)((3.53+\text{slope})t+\text{tube})/4$.
The residual evaluations already include the directed midpoint endpoint error $14L^3/8192^2$. The certified positive margins for the two signed directions, together with the positive derivative in $c$, yield the stated uniform $c'$ interval.

## 4. Directed bounds and original provenance

The curvature difference is
$$
\frac{\kappa_h(q)-\kappa_j(q)}{h-j}
 =c[h,j]+P\!\left(\cos(4q-\pi/4)\right),\qquad
P(z)=\frac{159}{50}z^3-\frac7{10}z^2+\frac7{20}.
$$
The limiting case is $c[h,h]=c'(h)$. The program encloses
$$
-\frac65<c'(h)<-\frac9{25}
\quad(h\in[1/8,1]).
$$
For $z\le0$, $P(z)\le.35$. On $[0,1]$ its stationary values up to $z=70/477$ are at most $.35$, after which it increases strictly. Hence each equation has just one root in $(.23,.79)$, and there are exactly eight simple angular zeros, uniformly separated and transverse. The directed signs of $B$ at those eight boxes are
$$
(-,+,-,-,-,+,-,-).
$$
Their sum is $-4$, proving the asserted Hopf winding. These conclusions cover every continuum pair and its diagonal; they are not inferred from the five-state numerical checks.

The original 112-bit Arb computation used 449 time nodes, 8192 midpoint steps per quarter, 1536 angular cells on a half circle and 56 coarse time blocks of eight fine cells. It certified derivative-sign margins $>.0105080422430$ and $>.0360055100194$, fine-root tube radius $<.000194895484$ and oblique normal curvature $n>.1167006845668$. In the original endpoint eigenvalue evaluation, 30 of the $1536\cdot56\cdot2=172032$ interval boxes gave an indeterminate square root that the maximum could skip. The corrected finite bound uses $u=\sup| (\ell_2-n)/2 |$, $v=\sup|m|$ separately and the nonnegative-point expression $\sup|\ell_2+n|/2+\sqrt{u^2+v^2}$. The audit checks finiteness in every box and yields $\|A\|<4.545198385571$ for the limiting collar. It uses the original validated root tube enlarged outwards to $0.00019489548335$. The real profile obeys
$$
K_0-\frac{3}{102}(K_p-K_0)-.03\le K\le K_p+.03.
$$
At fixed $n,m$ the shape matrix is affine in $K$, so its operator norm is convex in $K$; evaluating the two endpoints is sufficient. Compact analytic persistence supplies the stated strict bounds at a sufficiently small fixed positive physical width. It does not assert that the larger sampled collar widths satisfy this theorem's unnamed smallness threshold.

The literal original source package is 35b3e6b0eb2179dbd70712f803e9826c23b82553, 10373 bytes. The executable is quarter_screw_uniform_pair.py; its only source dependency is the retained R1524 root package 3cfc8486532e14e269a2ab4260d34d2a52c8ef6a, 9551 bytes. The administrative restorer in [scripts/r1530](../scripts/r1530/README.md) copies them exactly without running the computation. NumPy and SciPy generate guesses only; all signs and quoted inequalities use directed Arb intervals and the already proved ODE errors.

Original run48432627924, job148763018796, trigger e3fee540e937fb65d2568be59990cc10c964461a read the rules at 2026-12-09T23:40:12.451638828Z on 9f291ba6aeab57796ece930d5bae0c27f23e87cd, with all three README differences empty. Artifact16348096234 is a 522-byte ZIP with SHA-256 8e27a220dc7b97652291e761c439aac055d668e76947b51271828d008dcb56a7. The arithmetic audit is in source 9ca9ebac20795fd63ee0f042a8f5b3589b5b5283 (11244 bytes), with original 10373-byte source 35b3e6b0eb2179dbd70712f803e9826c23b82553. Its independent run 48442844330, job 148798766393, trigger a38e4ef707ac235cf741f2437667c45d7cedb79a, read the three unchanged README files at 2026-12-10T00:47:35.679206408Z on b0f54a5b4514e39ea0960f7a477d3f30a407d12d. Artifact 16351229157 is a 680-byte ZIP with SHA-256 6747ceca66c7d751fa66e46ed558827dbc47b1ad85b9eaf2e379137a5c46af53. Full audited scalar return 6dba0212b2b08f342d563da2f4f1d4d56802b4b7 is 2647 bytes. All original parameters are literal in the source. This publication copies existing source and records and performs zero scientific reruns.

The positive boundary winding is a necessary topological boundary condition for the intended positive-Gauss caps. No sufficiency theorem or actual common-metric caps follow from it.
