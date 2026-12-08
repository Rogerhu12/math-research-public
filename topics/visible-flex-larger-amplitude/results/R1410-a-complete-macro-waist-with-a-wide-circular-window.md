# R1410 — A complete monotone macro waist with a rigorously wide circular window

Status: a new exact smooth planar waist input and certified necessary budgets, **not a closed receiver or a complete flex**. The whole function below is the input. Retaining a few of its Fourier coefficients does not retain its circular window.

Put \(R=22/25\), \(C=17/5\), \(K_*=20561/10000\), \(\epsilon=1/125\), \(d=3/20\), \(L=\pi/2\), and
\[
 l=C^{-1},\quad u=C/K_*,\quad
 \theta=L\frac{u-R}{u-l},\quad H=\theta+d,\quad
 \mu=\frac{\theta-\epsilon H/2}{1-\epsilon},\quad \delta=H-\mu.
\]
Let \(\eta(v)=0\) for \(v\le-1\), \(1\) for \(v\ge1\), and
\(\eta(v)=(1+\exp(-2v/(1-v^2)))^{-1}\) inside. Define the radius of curvature on one normal-angle quadrant by
\[
 \rho(\phi)=l+(u-l)\{(1-\epsilon)\eta((\phi-\mu)/\delta)
                  +\epsilon\eta(2\phi/H-1)\},\qquad 0\le\phi\le L.
\]
The rational certificate verifies \(0<\delta<\mu<H<L\). Since each CDF has a symmetric density, its mean is respectively \(\mu,H/2\); their mixture has mean exactly \(\theta\). Fubini therefore gives \(\int_0^L\rho\,d\phi=uL-(u-l)\theta=RL\). The clock \(dq=\rho\,d\phi/R\) maps this quadrant exactly to \(0\le q\le L\).

Integrate the tangent \((-\sin\phi,\cos\phi)\) with \(ds=\rho\,d\phi\), then reflect across both planar axes. The endpoint flatness of \(\eta\) makes this a smooth closed strictly convex two-axis symmetric curve with constant material speed \(R\). The second CDF is strictly increasing throughout \(0<\phi<H\), eliminating an unwanted positive-width low-radius plateau. There is an exact high-radius circular arc for \(H\le\phi\le L\). The two opposing arcs have full material width
\[
 W=2u(L-H)/R>1.980363826243643>\pi/2.
\]

## A quadrature-free bound for the two-axis difference

The positive semiaxes are \(a=\int_0^L\rho\sin\phi\,d\phi\) and \(b=\int_0^L\rho\cos\phi\,d\phi\). For a random variable \(X\) with the mixed CDF above, Fubini gives
\[
 a-b=(u-l)\mathbb E f(X),\qquad f(x)=\sin x+\cos x-1,\qquad \mathbb E X=\theta .
\]
If \(U\) has CDF \(\eta\), then for \(0\le v<1\),
\(v/(1-v^2)\ge\operatorname{atanh}v\): both vanish at zero and the derivative difference is \(2v^2/(1-v^2)^2\ge0\). Thus \(\eta(v)\ge(1+v)/2\). Symmetry yields
\(\Pr(|U|>v)\le1-v\), hence \(\mathbb E U^2\le1/3\).
The variance of \(X\) is at most
\[
 V=(1-\epsilon)\delta^2/3+\epsilon H^2/12
 +(1-\epsilon)(\mu-\theta)^2+\epsilon(H/2-\theta)^2.
\]
Since \(f''\ge-\sqrt2>-3/2\), Taylor's inequality and the zero mean of \(X-\theta\) give
\[
 a-b\ \ge\ (u-l)\{f(\theta)-3V/4\}
 \ >\ 0.542662375607624.
\]
No numerical quadrature, sampling error estimate or unproved Fourier tail enters this lower bound.

The pure BigInt certificate uses Machin's identity with alternating arctangent sums of 12 and 4 terms, then 12 sine/cosine terms and their signed remainders. Every operation before outward decimal display is exact rational interval arithmetic. Its enclosing expression for \(V\) is [.008987416578753,.008987416578754]; the lower-gap expression lies in [.542662375607624,.542662375607625]. The latter interval encloses the proved lower-bound expression, not the unknown exact gap.

## What the input pays, and what it does not

At a genuine geodesic plane-mirror waist \(m=0\), \(n=1/\rho\) and \(\ell=K_0\rho\). If \(|K_0|\le K_*\), both principal curvatures there have magnitude at most \(C=3.4\). This is a **waist** bound, not a bound for the full cap and shoulder.

For an actual embedded labeled D2 mirror double realizing this entire waist, the quarter-shift witness in R1409 gives material error at least \(a-b\). Thus the safe strict same-body diameter bound \(D<2.71\) gives \(\delta_{\rm mat}>D/5\). It remains necessary to construct that whole receiver with its full positive cap, returns, all-time reach and exact common metric. A different computed body's favorable diameter cannot be used. The exact circular window can be used for the marked-patch construction only after its actual collar continuation and all matching hypotheses have been paid.

## Pure source and actual execution

Sources: [analytic input and finite reader](../computations/reverse_6b811939/balanced_waist_target.js), [rational certificate](../computations/reverse_6b811939/balanced_waist_certificate.js). Run the latter with Node for a small temporary receipt. Its complete V8 execution returned 732 UTF-8 bytes including final LF, SHA256 eb1a562f5349f2c496114baf5605155785f74bed8b3e1dfecc9e2c9bb8901262. Native execution of this new kernel has not been claimed.

The separate reader uses the existing complete Cauchy waist module: 32768 normal-angle Simpson panels and 4096 material points. Its actual run gave gap .545564060400564 and first four nonconstant even normal-curvature coefficients [.9925290457899,.8006201801267,.5399481711783,.2743214427962]. These are design diagnostics; the rational certificate establishes the weaker strict lower bound above. Temporary generated arrays and receipts are not repository inputs.


## A second complete waist in material curvature

The following input is different from the normal-angle profile above. It improves the high-mode behavior without replacing a full circle by finitely many Fourier coefficients. Fix \(R=22/25,\ c_+=17/5,\epsilon=1/125,L=\pi/2,\sigma=13/200\), and choose \(0<c_-<1/R<c_+\). Put
\[
 \Delta=c_+-c_-,\quad A=L(1/R-c_-)/\Delta,\quad
 H=A+7/25,\quad \mu=(A-\epsilon H/2)/(1-\epsilon),\quad b=H-\mu.
\]
Let \(\beta(x)=e^{-1/x}\) for \(x>0\), zero otherwise, and \(S(x)=\beta(x)/[\beta(x)+\beta(1-x)]\). Write \(F_{c,w,\sigma}\) for the normalized CDF of
\[
 e^{-(q-c)^2/(2\sigma^2)}S((w-|q-c|)/(w/5)).
\]
This is an exact smooth density supported on \([c-w,c+w]\), symmetric about \(c\). On the whole material quadrant set
\[
 n(q)=c_-+\Delta\{1-(1-\epsilon)F_{\mu,b,\sigma}(q)
                       -\epsilon F_{H/2,H/2,H/5}(q)\}.
\]
The rational kernel verifies \(0<b<\mu<H<L\) for every row below. If \(V\) has this mixed distribution then \(\mathbb EV=A\), and the tangent angle is
\[
 \phi(q)=R[c_+q-\Delta\mathbb E(q-V)_+],\qquad \phi(L)=L .
\]
Integrating \(R(-\sin\phi,\cos\phi)\) and reflecting in the two axes gives the complete smooth closed strictly convex constant-speed waist. The secondary density is positive on \(0<q<H\); hence \(n\) strictly decreases there. Its only positive-width circular plateau in this quadrant is \([H,L]\), with full reflected material window \(W=2(L-H)\).

For a centered Gaussian \(Z\), multiplication by a nonnegative decreasing function of \(|Z|\) cannot increase variance: the covariance of \(Z^2\) and that weight is nonpositive, as follows by applying \((x^2-y^2)(w(|x|)-w(|y|))\le0\) to two independent copies. Consequently
\[
 \operatorname{Var}(V)\le V_*=(1-\epsilon)[\sigma^2+(\mu-A)^2]
 +\epsilon[(H/5)^2+(H/2-A)^2].
\]
Let \(\phi_*\) be the sharp-step angle obtained by taking \(V=A\). Jensen gives \(\phi_*\ge\phi\), and exact integration of the positive parts gives
\[
 \int_0^L(\phi_*-\phi)\,dq=R\Delta\operatorname{Var}(V)/2 .
\]
The function \(\sin x-\cos x\) is \(\sqrt2\)-Lipschitz. Therefore, with \(\theta=Rc_+A\), the actual semiaxes obey
\[
 a-b\ge(1/c_--1/c_+)(\cos\theta+\sin\theta-1)
              -R^2\Delta V_*/\sqrt2 ,
\]
\[
 a\ge(1-\cos\theta)/c_++\cos\theta/c_-
              -R^2\Delta V_*/2 .
\]
These are bounds on the entire analytic curve, independent of quadrature resolution.

| \(c_-\) and physical waist input | \(\sigma\) | rigorous \(a-b\) lower bound | rigorous \(W\) lower bound | \(5(a-b)\) lower bound |
|---|---:|---:|---:|---:|
| \(20561/34000\), original curvature ceiling | .065 | .545245793310160 | 1.984096577126824 | 2.726228966550800 |
| same \(c_-\) | .073 | .543569484478952 | 1.984096577126824 | 2.717847422394761 |
| \(1000/2057=(32/25)/(R^2c_+)\), \(K_0=-(32/25)/R^2\) | .065 | .637347094553578 | 1.880554885533410 | 3.186735472767894 |
| \(8625/16456=(69/50)/(R^2c_+)\), \(K_0=-(69/50)/R^2\) | .065 | .609054911256585 | 1.912785924329878 | 3.045274556282929 |

All four windows exceed \(\pi/2\). At the two new waists \(m=0,\ell=K_0/n\), so both principal curvatures are bounded by \(c_+=3.4\). The new macro gates exceed \(10/3.4=50/17\); this supplies additional design room, not a whole-body curvature or diameter bound. Each changed \(K_0,c_-\) is a new physical input, not a refinement of the old fixed metric.

Sources: [complete material input](../computations/reverse_6b811939/mirror_full_collar/material_gauss_window.js), [exact rational certificate](../computations/reverse_6b811939/material_gauss_window_certificate.js). The latter uses the same signed Machin/Taylor bounds as above and the checked upper bound \(1/\sqrt2<707106781186548/10^{15}\). Its four-row V8 receipt is 2310 bytes including LF, SHA256 94b35fbfa09dc23cb3e424766bf61cdca83f1cf5d4d2c786114e65d9d4a3933a; source SHA256 89a333276b388f92c3dfec7aa8d071e77a413d1b703fd00903c018325f08dc43. Outward intervals enclose the displayed lower-bound expressions. Generated quadrature arrays are temporary; they are not inputs.

## Why the old first saddle cannot receive the original Gaussian waist

This exclusion concerns only the first Gaussian row and the old .52 metric's first exact leaf. Put \(\alpha=1.5922131657251157,\ p=\tanh(\alpha\tau),\ r=R\cosh(\alpha\tau)^{1/\alpha}\). This law holds until
\(\tau=.3729360050360481+.0009030509045543566-.09/2>.3288\).
On the actual surviving rotational sector set \(\omega=Rc_-\); then
\[
 n=\sqrt{\omega^2-p^2}/r,\qquad m=0,\qquad
 |\ell|=\alpha(1-p^2)/(r\sqrt{\omega^2-p^2}).
\]
Its one-sided hyperbolic characteristic width is
\(\int\sqrt{p'}/\sqrt{\omega^2-p^2}\,d\tau\).
At \(p=9/20\) this is at most
\[
 {\arcsin(p/\omega)\over\sqrt{\alpha(1-p^2)}}<.9<W/2 ,
\]
and \(\tau<.305\). Thus hyperbolic uniqueness still forces an open actual rotational segment on this latitude. Simple directed bounds give \(r<.945\), \(\sqrt{\omega^2-p^2}<.2842\) and \(|\ell|>4.72\). These coarse inequalities can be checked with the positive series
\(-\log(1-p^2)=2\sum_{j\ge0}z^{2j+1}/(2j+1)\), \(z=p^2/(2-p^2)\), and the corresponding atanh series with geometric tails; \(\sin(1.01)>p/\omega\) gives the angular bound. The rational axis bound above is \(a>1.141071326707985\). Every receiver containing this waist has \(D\ge2a>2.28\), hence \(CD>10.76\). A later cap cannot repair this local violation. The already computed .52 noncircular body has a different waist and is not excluded by this statement.

An integrable replacement first leaf has \(\omega=Rc_-\), \(C_0=\alpha/(R^2c_-)\), \(\vartheta=C_0s\), and
\[
 r=R+{\omega\over C_0}(1-\cos\vartheta),\quad
 p=\omega\sin\vartheta,\quad
 K=-{C_0\omega\cos\vartheta\over r}.
\]
While the same circular sector survives, its exact principal curvatures are
\((n,\ell)=(\omega\cos\vartheta/r,-C_0)\). Its initial \(r,p,K\) agree with the old leaf, but it changes the interior metric. Taking the new rows' \(c_-=\alpha/(R^2c_+)\) makes \(C_0=c_+=3.4\). This resolves the specified local curvature obstruction only; the other angles, both full matching returns, actual closed shape and all-time tube still require the same-body construction.
