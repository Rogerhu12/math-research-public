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
