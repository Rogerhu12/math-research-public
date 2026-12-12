# R2629. Waist spacing required to interpolate the thirteen verified spheres

Use the R2698 common initial metric and the thirteen complete positions verified in R2846. Adjoin their initial position. For the two material waist marks at $q=0,\pi$ let $m(P)$ be half their Euclidean chord length. Their common reference half-waist has length $L<\pi(1.554+.0077)<4.91$ by R2159, R2694 and R2798. The span from initial to final satisfies $\Delta>.6649-.000574924-.000670495-2(.00038)>.66289$. Here R2118 measures this very chord, R2151 bounds each endpoint position change, and R2798 pays the last two perturbations. A uniform displacement bound $d$ changes a half-chord by at most $d$.

Consider a continuous path $F=\sum_i w_i A_iP_i$ through the endpoint radii. Each $A_i$ may be an independent time-varying Euclidean isometry. The scalar weights are constant over material, sum to one, and satisfy $\sum|w_i|\le W$. Write $\epsilon$ for the maximum input relative Gram error and $\tau$ for the proposed path error. Any radius gap $g$ without an input radius in its interior, traversed in full by the path, satisfies
$$
 g\le L\sqrt{\epsilon+\tau+
 2\sqrt{1+\tau}(\sqrt{1+\tau}+\sqrt{1+\epsilon})(W-1)/(W+1)}=:G(W).
$$
In particular a library of $N$ positions including the two endpoints requires $N\ge1+\lceil\Delta/G(W)\rceil$.

**Proof.** At the midpoint of the gap write $v_i=(A_iP_i\circ\gamma)'$, $v=(F\circ\gamma)'$ along the reference unit-speed half-waist. If the negative weight mass is $\beta$, the normalized positive and negative means $A,B$ satisfy $v=(1+\beta)A-\beta B$. When $\beta=0$ omit $B$. Each input endpoint-chord vector differs from the output chord vector by at least $g$. Cauchy–Schwarz therefore gives $g^2/L^2\le L^{-1}\int E_+|v_i-v|^2$. The integrand equals $E_+|v_i|^2-|v|^2+2v\cdot(v-A)$. Use $1-\tau\le|v|^2\le1+\tau$, $|v_i|^2\le1+\epsilon$, and $v-A=\beta(v-B)/(1+\beta)$. Since $\beta/(1+\beta)\le(W-1)/(W+1)$ this proves the bound. A continuous scalar chord crosses every intermediate radius.

For convex weights the full gap profile also follows. If $a<m(F)<b$ are consecutive input radii, write $m=m(F)$ and $m_i=m(P_i)$. The triangle inequality gives $\sum w_i m_i\ge m$, and $m_i^2\ge(a+b)m_i-ab$. The integrated tangent variance bounds the endpoint-chord variance divided by $L^2$, hence $\epsilon+\tau\ge4(\sum w_i m_i^2-m^2)/L^2\ge4(m-a)(b-m)/L^2$.

At $\epsilon=\tau=10^{-11}$, convex interpolation permits gaps below $2.196\cdot10^{-5}$ and needs **over 30,100 true positions**. Even $W=1+10^{-8}$ requires over 950. With only the present fourteen positions some traversed gap exceeds $.66289/13>.05$. A convex path there incurs over **100 ppm** of relative error, and reaching $10^{-11}$ would require $W>1.00005$. These are necessary tests. Interpolating corrections to a moving base, as in R2798, uses different positions and is outside this bound.
