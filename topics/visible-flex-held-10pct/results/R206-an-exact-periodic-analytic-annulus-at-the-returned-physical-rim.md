# R206. A periodic embedded analytic annulus for the fixed metric at the returned physical rim

**已证明。**

Let $R,W$ be the exact binary64 parameters $0.295,0.06395095586840946$ of the signed M48, 4693-node field $9e5971a6\ldots$. Use its 48 prescribed cosine coefficients $H_j$ and the genuine same-height M48 shoulder's 49 radial slope corrections $s_j$ and 49 radial second coefficients $d_j$. Indices $j>0$ represent frequency $2j$. These are exact real numbers defined by the recorded binary64 words. The shoulder summary, raw and physical states have SHA-256 prefixes $5bd254a1,83c40f5c,a113270c$. The fixed physical metric is $25b77868\ldots$.

There is a real analytic embedded annulus for this **exact metric** on
$$
 R\exp(-3/512000)\le r\le R,\qquad \theta\in\mathbb R/(2\pi\mathbb Z).
$$
Its material width exceeds $1.72850549\,10^{-6}$. In the disk's positive vertical orientation its height $Z$ at the outer rim satisfies exactly
$$
 Z(R,\theta)=\sum_{j=1}^{48} H_j\cos(2j\theta),\quad
 Z_r(R,\theta)=W+s_0+\delta+\sum_{j=1}^{48}s_j\cos(2j\theta).
$$
A single, uniquely determined mean correction in the certified interval obeys
$$
 3.00356750\,10^{-11}<\delta<3.00357056\,10^{-11}.
$$
The outer mixed height derivative agrees with the angular derivative of the prescribed finite slope. Throughout the whole outer circle,
$$
 \left|Z_{rr}(R,\theta)-d_0-\sum_{j=1}^{48}d_j\cos(2j\theta)\right|<8.745\,10^{-11}.
$$
The solution uses an infinite angular function space and has a uniform complex angular strip of width $1/160$ for its normalized derivatives. Its horizontal projection is single-valued and embedded throughout the specified radial interval. The shoulder data in this theorem are its signed finite coefficient lists. An extension to the inner cap, the remaining shoulder, and a closed flexible surface requires further work.

## Original first-order Cauchy equations

Write $x=\log(r/R)$, $w=w(r)$, $A=w_x/w$, $E=1+w^2$, and $g=E\,dr^2+r^2d\theta^2$. Set $a=Z_\theta/(rw)$, $p=Z_r/w-1$, $S=1+p+E a_\theta$ and $D=1-w^2(a^2+(1+p)^2/E)$. The first-order system in the analytic radial variable is
$$
 a_x=p_\theta-(1+A)a,\qquad
 p_x=\frac{E(p_\theta-a)^2-A(2p+p^2+(1+p)a_\theta+w^2a^2)}{S}.             \tag{1}
$$
The first identity gives $(rw a)_x=rw p_\theta$. Recover $Z$ by integrating $Z_x=rw(1+p)$ from the specified height. Then $Z_\theta=rw a$. In the original material coordinates its three covariant Hessian entries are
$$
 \frac{w}{r}\left[p_x+\frac{A(1+p)}E\right],\quad
 w(p_\theta-a),\quad \frac{rw}E S.
$$
Consequently the second equation of (1) is exactly $\det\nabla^2_g Z=K_g\det(g)\,D$, using $K_g\det(g)=w^2 A/E$. This verifies the undivided physical equation independently of angular projection.

The real initial data are $a_0=\partial_\theta\sum H_j\cos(2j\theta)/(RW)$ and $p_0(\theta)=(s_0+\delta+\sum s_j\cos(2j\theta))/W$. Both are $\pi$-periodic. The regular metric near this rim is $w=RK e^x f(e^{2x})$, $K=15W/(8R)$, $f(v)=1-2v/3+v^2/5$. Thus $w(0)=W$ and $A=(1-e^{2x})^2/f(e^{2x})$, in particular $A(0)=0$. All thirteen original modification windows end below $R(1-3/1000)$. The formula gives the analytic extension used in the proof.

## Holomorphic majorant with a concrete radial width

Take $T=3/1000,\ \sigma=1/10,\ B=1/100$. Uniformly at every real angle $\theta_0$, use the polydisc
$$
 |x|\le T,\quad |\theta-\theta_0|\le\sigma,\quad
 |a-a_0|,|p-p_0|\le B,\quad
 |a_\theta-a'_0|,|p_\theta-p'_0|\le B/\sigma.                  \tag{2}
$$
The verifier includes every real $|\delta|\le10^{-10}$. On (2), $|S|>.5258497$. On its real part $D>.9926122$. After multiplying both right sides of (1) by $T/B$, their complex moduli are less than .514014.

For $k=2j$, set $u_j=H_j/(RW)$, $p_j=s_j/W$, and weight each nonconstant absolute coefficient by $e^{k\sigma}$. Cosines and sines on the polydisc are bounded by that weight. The program uses the rational upper bound $(1-k\sigma/128)^{-128}$, rounding upward. If $\eta=2T/(1-2T)$, then $|e^{2x}-1|\le\eta$, and
$$
 8/15-4\eta/15-\eta^2/5\le |f(e^{2x})|\le8/15+4\eta/15+\eta^2/5.
$$
This gives $|w|<.064338,\ |A|<.00006853$. To bound $S$ the program first combines the actual coefficients $p_j-(1+W^2)k^2u_j$, then allows the change in $E$ and all independent perturbations in (2). Its bounds also give $|a|<.326311,\ |p|<.295481$. These numerical constants are outward relaxations of rational inequalities.

Fix $\theta_0$, write $\xi=x/T,\ \zeta=(\theta-\theta_0)/\sigma$, subtract the full initial functions $(a_0,p_0)$, and divide their increments by $B$. The resulting $h=(h_1,h_2)$ satisfies $h_\xi=F(\xi,\zeta,h,h_\zeta)$, $h(0,\zeta)=0$. Its two right sides are holomorphic and bounded by one on the unit polydisc in these six variables. Cauchy's inequalities bound each Taylor coefficient by one. A coefficientwise majorant in the corresponding independent formal variables is therefore
$$
 (1-\xi-\zeta-h_1-h_2-h_{1,\zeta}-h_{2,\zeta})^{-1}.
$$

Put $z=\zeta+64\xi$. Let $P(z,v)$ solve
$$
 P=\frac{1}{64(1-z-2v-2P)} .
$$
For $|z|\le1/4,\ |v|\le1/16,\ |P|\le1/16$, the right side has modulus at most $1/32$ and Lipschitz constant at most $1/8$ in $P$. Iteration from zero yields an analytic $P(z,v)$ with nonnegative Taylor coefficients. Its Lipschitz constant in $v$ is at most $1/7$, by the same denominator bound and absorption of the $P$-difference. On $|z|\le1/4$ the Picard map $V\mapsto\int_0^z P(s,V(s))ds$ preserves the ball $|V|\le1/16$ and is a contraction with constant at most $1/28$. It gives an analytic $V$ with nonnegative coefficients, $|V|\le1/128,\ |V'|\le1/32$. Now
$$
 64V'(z)=(1-z-2V(z)-2V'(z))^{-1}.
$$
Coefficientwise $\xi+\zeta$ is bounded by $z$, and the zero initial series is bounded by $V(\zeta)$. Induction on the $\xi$-degree in the Taylor recursion of the two equations proves that $V(\zeta+64\xi)$ bounds both components of the solution series in absolute coefficients. Spatial differentiation preserves coefficientwise domination. The series converges and solves the equations on $|\zeta|+64|\xi|<1/4$. The same recursion gives uniqueness of analytic germs. There $|h|\le1/128,\ |h_\zeta|\le1/32$, so the solution remains inside (2).

The real-angle neighborhoods glue by uniqueness on their common initial angular intervals and by the analytic identity theorem. Translation by $\pi$ and complex conjugation preserve the system and initial values, giving a real periodic solution. Choose $|x|\le T/512,\ |\operatorname{Im}\theta|\le\sigma/16$, centering at $\operatorname{Re}\theta$. The majorant argument has $|\zeta|+64|\xi|\le3/16$. On the entire material collar $S>.5258497$, since $S$ is positive initially and cannot vanish, and $D>.9926122$. The material width satisfies $R(1-e^{-T/512})\ge R(T/512)/(1+T/512)$.

For each normalized angular function $a,p$ the complex Fourier coefficient of frequency $k$ has modulus at most $.327\exp(-|k|/160)$ by contour shift. Only even frequencies occur. Keeping $2j$ for $|j|\le M$ incurs a uniform real error at most
$$
 \frac{.654\,\exp(-2(M+1)/160)}{1-\exp(-2/160)} .
$$
Additional fixed angular derivatives are controlled by inserting powers of $2j$ in the summable tail. This is convergence on the constructed analytic annulus.

## Closing both planar monodromies

The horizontal metric $h=g-dZ^2$ is positive definite since $D>0$. On the graph of $Z$ in $(\mathrm{annulus},h)\times\mathbb R$ the induced metric is $g$, the squared vertical normal component is $D$, the ambient tangent sectional curvature is $K_hD$, and the second form is $\nabla_g^2 Z/\sqrt D$ for the upward normal. The Gauss equation and the proved undivided equation give $K_h=0$. On the simply connected covering strip, parallel horizontal frames and integration give a planar local isometry of $h$.

At $r=R$, write $a_g=Z_\theta/R,\ h_g=\partial_\theta a_g,\ P_0=Z_r,\ b=P_0/\sqrt E,\ e=1/\sqrt E$. The horizontal tangent angle in the orientation of [R139](R139-rim-turning-mean-slope-and-complete-cartesian-jet.md) obeys
$$
 \varphi'=L=\frac{e+b h_g/(1-a_g^2)}{\sqrt{1-a_g^2-b^2}},\qquad
 \partial_b L=\frac{h_g+e b}{(1-a_g^2-b^2)^{3/2}} .
$$
Here $h_g+eb=(W/E)S$, with real $S>.7144870$ on the candidate interval for $\delta$ at the rim. The exact periodic mean of $L$ strictly increases with $\delta$.

The verifier evaluates the true mean minus one at two rational values using 512 equally spaced material angles (256 distinct values by symmetry). To certify quadrature error, it bounds $|L|<2$ on $|\operatorname{Im}\theta|\le.1$. Indeed $|a_g|^2+|P_0|^2/E<1/16$, and the square root has the branch positive on the real circle. The Fourier coefficient bound and exact root-of-unity summation give alias error at most $4/(\exp(512/10)-1)<2.324\,10^{-22}$. A 160th positive Taylor sum provides the rational exponential lower bound. Starting with $\cos(\pi/2)=0$, six positive half-angle square roots produce the root for $\pi/128$. Rectangular real and imaginary intervals propagate all its powers with outward integer rounding on a $2^{-128}$ grid. The two strict signs, including the alias bound, give the stated unique $\delta$ by continuity. The sign intervals are recorded in the certificate.

At that $\delta$ the boundary tangent turns by $2\pi$. Its speed and turning density are $\pi$-periodic. Each half-circle rotates the tangent by $\pi$, so the second half has the negative planar velocity of the first at corresponding parameters. The developed boundary returns to its initial point and tangent. Its oriented Euclidean deck motion fixes a point and direction and is the identity. The planar development descends to the full annulus.

For every material latitude use the same R139 formula with $a_g=w a,\ h_g=w a_\theta,\ b=w(1+p)/\sqrt E$. The numerator of $L$ exceeds .9919006 by (2) and the verifier. The turning index is one by continuity, so every projected latitude is a strictly convex Jordan curve. Indeed its tangent angle parametrizes the full angle circle once. The derivative of the projection on a fixed normal has exactly two sign intervals. Its unique maximizer exposes the corresponding point of the curve; every curve point is exposed in its outward normal direction. At this point for outward normal $-Jt$, where $t$ is the unit counterclockwise tangent, the radial derivative of the support function is $\sqrt{E D}/\sqrt{1-a_g^2}>0$ by the radial frame of R139. The angular displacement of the maximizing parameter contributes no normal component. The convex regions are strictly nested, and distinct projected circles are disjoint. The projection on the closed collar, hence its graph with $Z$, is embedded.

Finally $A(0)=0$ gives $Z_{rr}(R)=(W/R)E(p_\theta-a)^2/S$. For $s(\theta)=d_0+\sum d_j\cos(2j\theta)$, form the finite trigonometric polynomial $S s-(W/R)E(p_\theta-a)^2$ with $\delta=0$ by exact rational cosine and sine product identities. Its coefficient absolute sum plus $(|\delta|/W)\sum|d_j|$, divided by the strict rim lower bound for $S$, gives the stated full-circle radial second error. The constant correction to the radial first derivative leaves the outer mixed derivative unchanged. These bounds refer to the signed finite slope and second coefficient lists.

The [verifier](../scripts/resume_a1252693/geometry/radial_exact_periodic_collar.py) and generated rational certificate `m48-exact-periodic-collar.json` bind the genuine M48 annular unit archive 15622161326 from run 46909068630 and same-height shoulder archive 15626850497 from run 46917810110. Decimal endpoints in the certificate are rounded outwards at scale $10^{30}$. The separate nonlinear original 1152-segment native at this annular unit returned in run 46917810107. It does not prescribe the inner boundary of the new exact collar.

## Reproduction and output identity

The source SHA-256 is `242511dba32d396e091b894203917e971e8440f50c5371e28eef3432d4939151`; its output SHA-256 is `894bddeb832cf01338545c3ef770646b0252fce9cdb4993d8c978b0c64caae09`. The output is regenerated, not committed. With `G` the directory `scripts/resume_a1252693/geometry` and the two original archives restored, run:

```bash
PYTHONPATH="$G" python "$G/radial_exact_periodic_collar.py" \
  --shoulder "$SHOULDER/fresh-high-shoulder" \
  --ring "$ANNULUS/level1/radial-annulus" \
  --out "$OUTPUT/m48-exact-periodic-collar.json"
```

The source checks the complete original height and slope provenance before the rational inequalities. This calculation and its full mathematical proof certify the stated local interval; the full inner cap and closed global family require continuation beyond it.
