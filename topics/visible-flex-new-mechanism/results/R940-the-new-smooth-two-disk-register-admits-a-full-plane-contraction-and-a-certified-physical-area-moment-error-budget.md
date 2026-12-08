# The entire static registration as a contraction on two Euclidean disks

**Proved, conditional on the continuous physical input.** Use the genuine material seed $w$ with two free image disks $D=D_+\cup D_-$ and flat exterior. In $w=x+iy$ write $g=E\,dx^2+2H\,dx\,dy+G\,dy^2$. Its Beltrami coefficient is
$$
 \mu=(E-G+2iH)/(E+G+2\sqrt{EG-H^2}).
$$
Indeed $g=\Lambda|dw+\mu\,d\bar w|^2$ with $\Lambda=(E+G+2\sqrt{EG-H^2})/4$. It vanishes off $D$. If $K$ bounds the singular-value ratio of the seed relative to the physical metric, then $k=\|\mu\|_\infty\le(K-1)/(K+1)<1$.

Let $\mathcal C v=(1/\pi)\int_D v(\xi)/(w-\xi)\,dA_\xi$ and $\mathcal B=\partial\mathcal C$. The whole-plane multiplier of $\mathcal B$ has modulus one, so it is an exact complex $L^2$ isometry. Multiplication by $\mu$ after $\mathcal B$ is a strict contraction, including when $\mathcal B v$ is evaluated over both disks. The unique normalized principal coordinate $f=w+\mathcal C\nu$, with $\nu$ supported on $D$, satisfies
$$
 \nu=\mu(1+\mathcal B\nu).
$$
This is the principal Beltrami solution normalized at infinity, hence a homeomorphism and, for the stated smooth physical sphere, its meromorphic conformal coordinate. The normalization fixes residue one on the real surface at the source. Given any supported $v$,
$$
 \|\nu-v\|_{L^2(\mathbb C)}\le
 \frac{\|v-\mu(1+\mathcal Bv)\|_{L^2(D)}}{1-k}.
$$
If the coefficient $\mu_h$ is used and $\|\mu-\mu_h\|_\infty\le d$, a usable numerator is the computed residual for $\mu_h$ plus $d(\sqrt{|D|}+\|v\|_2)$. All operator norms here are in the full plane. The Neumann iterate with $N$ retained terms leaves at most $k^N\|\mu\|_2/(1-k)$. [Classical principal solution and Beurling isometry, Cruz, Mateu and Orobitg, *Beltrami Equation with Coefficient in Sobolev and Besov Spaces*, Canadian Journal of Mathematics 65 (2013), pp. 1217–1235](https://doi.org/10.4153/CJM-2013-001-7) · [Real seed and exact physical support](R940-a-global-meromorphic-seed-exact-on-the-whole-waist-confines-the-conformal-correction-to-two-known-Euclidean-disks.md)

For an orthogonal disk-polynomial calculation no Fourier periodization is necessary. In the unit disk, put $v=z^m\bar z^n$, zero outside. Inside,
$$
 \mathcal Cv=\frac{z^m\bar z^{n+1}-\boldsymbol1_{m>n} z^{m-n-1}}{n+1}.
$$
Outside it is $\boldsymbol1_{m\le n}z^{m-n-1}/(n+1)$. The two traces agree on $|z|=1$, the interior $\bar\partial$ equals $v$, and the exterior field is holomorphic and vanishes at infinity. Distributional differentiation therefore gives this formula globally. Differentiation by $\partial$ gives the true self- and cross-disk Beurling kernels. For radius $R$, $\mathcal C$ gains a factor $R$ and $\mathcal B$ gains none. A linear combination of such monomials gives both operators on any finite complex disk-polynomial expansion.

Here is a whole-area error budget which avoids point evaluation of an uncertain interior $H^1$ potential. Let $\eta$ denote the certified upper bound for $\|\nu-v\|_2$ just obtained. At every exterior anchor $a$ at distance $d_a>0$ from $D$,
$$
 |f(a)-(a+\mathcal Cv(a))|\le \sqrt{|D|}\eta/(\pi d_a).
$$
Use the two anchors $0,t=\sigma/2$ in the seed plane. An approximation $A_h=\tilde f(0)$, $B_h=\tilde f(t)-\tilde f(0)$ then has explicit errors $e_A,e_B$ given by this estimate and the triangle inequality. Suppose $b_*=|B_h|-e_B>0$. On a bounded region $|w|<L$ containing $D$ and the anchors, a physical-area bound $dA_g\le B_L\,dA_{\mathbb C}$ suffices. Young's convolution inequality with the kernel $1/(\pi|w|)$ cut at radius $2L$ gives $\|\mathcal C(\nu-v)\|_{L^2(|w|<L)}\le4L\eta$. Outside this ball put $R_D=\sup_D|w|<L$, so $|\mathcal C(\nu-v)(w)|\le\sqrt{|D|}\eta/[\pi(L-R_D)]$. For total area $A$, consequently
$$
 I=4L\sqrt{AB_L}\,\eta+
 \frac{A\sqrt{|D|}\eta}{\pi(L-R_D)}
$$
bounds the physical integral of $|f-\tilde f|$ over the whole sphere. Normalization by $(f-A)/B$ incurs integral chord error at most $[2I+A(2e_A+e_B)]/b_*$. The last exact round rotation does not change this bound. Multiplication by a real harmonic's chord Lipschitz constant gives the corresponding physical-area moment error. The $B_L$ bound is available from the explicit hard metric on the exterior and a true upper bound on $\sqrt{EG-H^2}$ on the two compact soft disks. Computing residuals or coefficients on sampled nodes supplies numerical prices. Certified bounds in these formulas require the true coefficient between those nodes and a controlled integration error.

The opposite procedure, fixing the chart and minimizing just the observed density's angular variation, can overlook its metric distortion. On the 26-step input the uncorrected seed had order-six objective $.00926168$ and the direct two-field correction gave $.60173802$. The two-disk formulation prices that missing change through the Beltrami equation. It computes the global conformal registration of a given shape. Finding a shape with all its nonaxis moments zero and an adequate continuous tube remains a further geometric existence problem.
