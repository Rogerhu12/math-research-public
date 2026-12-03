# R343. The actual logarithmic polar correction of bf5e cannot have one phase-invariant metric

**Proved.** This is an obstruction for the registered expression and a repair specification. It does not rule out another static cap or an exact closed visible flex. The two original proofs of the geometry are held10/R293 and R300.

Let $a$ be the true unmarked flat cuff radius in held10/R220 and R293. On the entire open logarithmic ramp $a<r<e^6 a$ the unmarked bf5e cap is
$$
X(r,\theta)= (r\cos\theta,r\sin\theta,z_{\rm rad}(r))+H(r)P(r\cos\theta,r\sin\theta),\qquad
H=S_5(\log(r/a)/6).
$$
Its exact Cartesian correction $P$ is the complete macro polynomial minus the rotational polynomial, as defined in `scripts/resume_980f70e5/keep_extended_taylor_port.cjs`, function `deepGeometry`. The additional vertical placement is constant in angle. All four marks have disjoint support from this ramp. In the following computation no file of rounded fitted sample points occurs.

Write $e_\theta=(-\sin\theta,\cos\theta,0)$. Then
$$
G=|X_\theta|^2=r^2+H A+H^2 B,\qquad A=2r\,e_\theta\cdot P_\theta,\quad B=|P_\theta|^2 .
$$
Each Fourier coefficient of $A,B$ is an ordinary polynomial in $r$. The quadratic height component of $P$ is
$$
-\frac K2[(\lambda-1)x^2+(\lambda^{-1}-1)y^2].
$$
Both horizontal corrections start in degree three. The actual cutoff is $S_5(t)=10t^3-15t^4+6t^5$, strictly positive for $0<t<1$. Here $K=2304076008151647/5668530730983664>0$ and $\lambda$ is $1887837746971938391/2251799813685248000$ plus the exact binary64 word `-0x1.b4a65cdec9010p-15` in the R291 bf5e control `parameters/common-lobatto48-raw128-r64-full/keep-shared-cap/joint-full72-axis-return-cap.json`. The first rational lies strictly between $4/5$ and $9/10$, while the negative increment has absolute value less than $2^{-14}$, so $0<\lambda<1$. Consequently the cosine-four coefficient of $B$ has leading term
$$
[B]_4=-K^2(\lambda-\lambda^{-1})^2r^4/8+O(r^6).
$$
It is a nonzero polynomial. If the fourth coefficient of $G$ vanished throughout the real open ramp, $A_4+H B_4=0$ there. Since $H$ is a nonconstant polynomial in $\log(r/a)$ on that interval, this is impossible. More explicitly, put $r=ae^s$ and group the supposed identity as $\sum_n e^{ns}(c_n+d_n S_5(s/6))=0$. Real-analytic continuation gives it for all real $s$. Divide by the highest exponential and let $s\to+\infty$. Its coefficient polynomial must vanish identically, and descending induction gives $d_n=c_n=0$ at every degree, contrary to the term just computed.

There is thus a material radius in that fixed open ramp at which the angular metric component has a nonzero fourth Fourier coefficient. The original phase $X_\alpha=R_\alpha X(r,\theta-\alpha)$ transports $G$ by angular translation. The phase $\pi/4$ reverses that fourth Fourier coefficient, so the two phase tensors differ. For any common positive reference metric the maximum of the two relative errors is strictly positive; this statement is independent of choosing a better or freely designed meridian. The correction must be changed as a function, including its angular content. The certified $6.00171258471\cdot10^{-12}$ remains a valid upper bound and is not a numerical value for this obstruction.


## Registered source identity and repair consequence

All the following paths are fixed at `37dd8d5d35c1c86c6c84d56f72a76c214d27987a`. The complete polynomial, rather than a fitted trace, is used.

| Input | Immutable source |
|---|---|
| Actual cuff and logarithmic switch | [held10/R220](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/results/R220-nonaxisymmetric-fixed-cuff-cap-levels-on-the-original-entire-deep-metric.md) |
| Current bf5e deep cap and six polar controls | [held10/R293](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/results/R293-the-complete-bf5e-cap-below-the-original-tolerance.md) |
| Exact polynomial construction and deepGeometry | [keep_extended_taylor_port.cjs](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/scripts/resume_980f70e5/keep_extended_taylor_port.cjs), Git blob `6cb3290159c61bdaa20b46b04ad784234ca9dfe2` |
| Exact binary increment of lambda | [joint-full72-axis-return-cap.json](https://github.com/Rogerhu12/math-research-public/blob/37dd8d5d35c1c86c6c84d56f72a76c214d27987a/topics/visible-flex-held-10pct/scripts/resume_980f70e5/parameters/common-lobatto48-raw128-r64-full/keep-shared-cap/joint-full72-axis-return-cap.json), Git blob `23788b912884c81479721c208686c4b755ec06f7` |

The source's build starts with horizontal components $x+O(r^3),y+O(r^3)$ and quadratic height $-K(\lambda x^2+\lambda^{-1}y^2)/2$. Every later iteration adds even height degree at least four and odd horizontal degree at least five. The deepGeometry function subtracts the rotational polynomial with quadratic height $-K(x^2+y^2)/2$. This verifies the exact leading term and the $O(r^6)$ order above without evaluating or discarding any higher coefficient. The argument remains valid for the north or south placement and for every fixed marking supported inside the true cuff. The phase $\pi/4$ occurs at $t=1/2$ in the registered family.

A new candidate must change the deep spatial formula, not merely its reference tensor, rounding, or sampling. The free-metric target of [R342](R342-a-wide-static-geometric-target-with-a-free-rotational-metric.md) permits that change on the entire cap and shoulder. No lower bound for the defect beyond strict positivity, and no obstruction to another exact static realization in that window, is asserted here.
