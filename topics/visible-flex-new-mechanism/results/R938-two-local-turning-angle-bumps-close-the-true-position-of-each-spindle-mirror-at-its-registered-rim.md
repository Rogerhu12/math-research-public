# Closing both true mirror positions and headings on a fixed material meridian

Fix the material length $L$, the positive radius $p(s)$ and the full placement of both hard rims. The two registered mirror planes have their true oriented horizontal coordinate and the same vertical coordinate. In each plane use the signed unit tangent $T(\theta)=(\sin\theta,\cos\theta)$ and the signed unit normal $N(\theta)=(\cos\theta,-\sin\theta)$. The suffix heading is the prescribed continuous lift. Let $\theta\in C^1[0,L]$, $f=\theta'$, and set
$$
Q(s)=Q_0+\int_0^s T(\theta(t))\,dt .
$$
Assume the initial position and heading are exact. The desired terminal data are $Q_B,\theta_B$. On true open end collars suppose $f$ and the circumferential curvature $\ell$ already agree with their required intrinsic signed profiles; these include the values or one-sided continuations at a zero of $f$. The following construction addresses the shooting errors $Q(L)-Q_B$ and $\theta(L)-\theta_B$. It applies independently in the two planes, on the same $p,L$ and with the same fixed placement.

Choose a smooth cutoff $0\le\chi\le1$ equal to zero on the left end collar and one on the right, with derivative supported compactly in one open interval where $f$ has a fixed strict sign. Put $d=\theta_B-\theta(L)$ and $\bar\theta=\theta+d\chi$. This fixes the terminal heading exactly and leaves $f$ on both collars unchanged. The residual position error is
$$
e=\left|Q_0+\int_0^L T(\bar\theta)\,ds-Q_B\right|
\le |Q(L)-Q_B|+|d|\int_0^L\chi\,ds .
$$
Use two nonnegative smooth bumps $\psi_1,\psi_2$ of positive integrals $m_1,m_2$, compactly supported on disjoint ordered intervals $I_1<I_2$ outside the collars. Take them in a genuine open interval with $f$ strictly of one sign. Require that on the full product of the two supports either
$$
 \sin(\bar\theta(s)-\bar\theta(t))\ge\eta>0
 \quad\hbox{or}\quad
 \sin(\bar\theta(s)-\bar\theta(t))\le-\eta<0 .
$$
Such windows exist in any strict turning interval of positive length for $\bar\theta$, by first selecting two nearby, distinctly directed tangents and then shrinking their disjoint neighborhoods. The cutoff derivative can be supported away from both windows. A useful numerical certificate bounds both heading ranges from the true integral of $f$ and tests the sine over their difference. Set
$$
j=\frac{m_1m_2\eta}{\sqrt{m_1^2+m_2^2}},\qquad M=\int_0^L(\psi_1^2+\psi_2^2)\,ds.
$$
If $2Me<j^2$, a unique pair of corrections in the closed ball $|a|\le 2e/j$ gives the exact physical endpoint
$$
 Q_0+\int_0^L T(\bar\theta+a_1\psi_1+a_2\psi_2)\,ds=Q_B .
$$
Indeed the Jacobian $J$ at zero has columns $\int\psi_i N(\bar\theta)$. Its determinant is the double integral of $\psi_1(s)\psi_2(t)\sin(\bar\theta(s)-\bar\theta(t))$. Thus $|\det J|\ge m_1m_2\eta$ and $\|J\|\le\sqrt{m_1^2+m_2^2}$, so $\|J^{-1}\|\le1/j$. Write $F$ for the displayed displacement minus $Q_B$. In any two unit parameter directions the second derivative is the integral of $-T$ times the two directional scalar bumps, whose Euclidean norm is bounded by $M$. On the ball of radius $r=2e/j$ the map $a\mapsto a-J^{-1}F(a)$ then has image norm at most $(e+Mr^2/2)/j\le r$ and Lipschitz constant $Mr/j<1$. The case $e=0$ uses $a=0$ directly. This proves an exact root with the three real heading and position conditions in each plane. Directed bounds on $e,d$, a lower bound on $j$, and an upper bound on $M$ suffice.

**End jets and signed shape.** The corrected curve has unit speed in the original $s$. It has the intended position, tangent and radial second derivative $fN$ at both ends. Where planar end curves are prescribed on open collars with the same signed $f$, backward or forward integration from the matching point gives agreement throughout each collar. At a material mirror of the metric $ds^2+p^2du^2$, the transverse unit vector $E$ lies on the fixed perpendicular axis with the registered sign. The remaining traces there are $X_u=pE$, $X_{su}=p'E$ and $X_{uu}=-pp'T+p^2\ell N$. Thus the two end frames and all six hard traces are preserved at the prescribed points. This statement uses the given collar values of $\ell$ even when $K=f=0$ at an endpoint. Equality of the true spatial end data presupposes true registered end inputs in these formulas.

Set $I=\operatorname{supp}\chi'\cup\operatorname{supp}\psi_1'\cup\operatorname{supp}\psi_2'$ and assume $m=\min_I|f|>0$. The rate change has uniform bound
$$
b=|d|\|\chi'\|_\infty+
(2e/j)\sup_s\sqrt{\psi_1'(s)^2+\psi_2'(s)^2}.
$$
For $b<m$ the original turn signs and their zero sets are preserved. If the original model writes $f=wc_i b_i$ with $b_i>0$, the new multiplier on $I$ is $b_i(1+\delta f/f)$, extended by its old value off $I$. On $I$ the curvature required by Gauss is $\widetilde\ell=K/(f+\delta f)$, so its change is bounded by $\|K\|_{\infty,I}b/[m(m-b)]$. Off $I$ keep the original $\ell$. The same material $K=-p''/p$, both prescribed end jets of $p$, and $L$ are unchanged. At a reflection mirror the mixed curvature is zero; strict axis curvature headroom can therefore be checked directly from these two changes. The whole-curve displacement and frame angle are bounded by $Lh$ and $h$, respectively, where $h=|d|+(2e/j)\sup_s\sqrt{\psi_1^2+\psi_2^2}$. Other strictly open constraints may be carried over only after checking their margins against the relevant perturbation bounds.

For the two mirrors this is a six-scalar exact registration on a common metric. The bump coefficients modify the physical rate within the chosen supports, which may leave a previously used finite polynomial family. A subsequent complete-surface construction must consume these actual corrected traces. Exact endpoint matching by itself settles neither a latitude-frame obstruction nor the existence or thickness of the surface between the mirrors.
