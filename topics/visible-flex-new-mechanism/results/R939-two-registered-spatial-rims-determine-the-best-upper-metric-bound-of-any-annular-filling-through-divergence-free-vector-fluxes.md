# The two registered spatial boundary curves determine the least possible upper metric bound of any annular filling

Let $D=[0,1]\times(\mathbb R/2\pi\mathbb Z)$ carry a continuous positive definite material metric $g$, bounded above and below. The two boundary traces $f_0(u),f_1(u)\in\mathbb R^3$ give the actual positions in one common world frame, at the actual registered material angles. Assume they admit a Lipschitz extension. Write $DY$ with three rows and two columns. Integrals over $D$ use coordinate measure $dq\,du$. A matrix stress $\sigma$ used below is a contravariant density relative to this measure.

The least upper stretch over every extension of these same positions is
$$
 \Lambda=\inf_{Y|_{\partial D}=f}\left\|\,\|DY g^{-1/2}\|_{\rm op}\,\right\|_{L^\infty(D)}.
$$
For uniform positive definite bounded measurable $\sigma$ let $H_\sigma$ be the three-coordinate weak solution of $\partial_i(\sigma^{ij}\partial_j H_\sigma)=0$ with those two Dirichlet traces. Then
$$
 \boxed{\displaystyle
 \Lambda^2=
 \sup_{\sigma,\,\int_D\operatorname{tr}(\sigma g)=1}
 \int_D\operatorname{tr}(DH_\sigma\,\sigma DH_\sigma^T).} \tag{1}
$$
The ellipticity constants of individual stresses can vary in the supremum. The extension attaining the least upper stretch can be taken Lipschitz.

To prove the equality, include all positive semidefinite stresses bounded by $nI$ with the same normalization. This is a convex weak-star compact set. Choose $n$ large enough that it contains a fixed normalized constant positive stress. On the affine $H^1$ space of extensions, the integral $E(\sigma,Y)=\int\operatorname{tr}(DY\,\sigma DY^T)$ is convex and weakly lower semicontinuous. For each $Y$ it is linear and weak-star continuous in $\sigma$. The convex minimax theorem therefore exchanges the infimum in $Y$ and supremum in the bounded stress set. The resulting values increase with $n$ and are at most $\Lambda^2$. The fixed positive stress and Dirichlet Poincaré inequality bound an associated sequence of near-minimizing extensions in $H^1$. A weakly convergent subsequence has the prescribed trace. For every stress from an earlier bounded set, lower semicontinuity bounds its energy on the limit extension by the limiting minimax value. Localized positive semidefinite tests in all rational directions now give $DY^TDY\preceq (\lim_n\inf_Y\sup_\sigma E)g$ almost everywhere. Thus the limit has a Lipschitz representative and attains the claimed upper bound. Replacing a semidefinite stress by $(1-\delta)\sigma+\delta\sigma_0$ gives minimum energy at least $(1-\delta)\inf_Y E(\sigma,Y)$. Letting $\delta$ decrease proves (1) with individual uniformly elliptic stresses. The minimax interchange above uses the one-compact-set corollary on page 174 of Maurice Sion, “On general minimax theorems,” *Pacific Journal of Mathematics* 8 (1958), 171–176. [Publisher PDF](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf)

## A certificate using just one divergence-free spatial flux

Write $F=(F_0,F_1)$ with each column in $\mathbb R^3$ and $\partial_q F_0+\partial_u F_1=0$. Subscripts on $f_i$ designate the two ends. The boundary pairing is
$$
 B_f(F)=\int_0^{2\pi}\big(f_1(u)\cdot F_0(1,u)-f_0(u)\cdot F_0(0,u)\big)\,du .
$$
For $F\in L^2$ with weak divergence zero it is equivalently the integral of $F:DY$ against any $H^1$ extension. Trace duality and (1) give
$$
 \boxed{\displaystyle\Lambda=
 \sup_{\operatorname{div}F=0,\ F\ne0}\frac{|B_f(F)|}{\int_D\|F g^{1/2}\|_*}.} \tag{2}
$$
Indeed for any Lipschitz extension one has $F:DY\le\|F g^{1/2}\|_*\|DY g^{-1/2}\|_{\rm op}$. Conversely $F=DH_\sigma\sigma$ has boundary pairing $E(\sigma,H_\sigma)$. Its denominator is bounded by the integral of the product of the Frobenius norms of $DH_\sigma\sigma^{1/2}$ and $\sigma^{1/2}g^{1/2}$, hence by $\sqrt{E(\sigma,H_\sigma)}$ for a normalized stress. Formula (1) proves (2), including the zero-energy case. On this annulus every such flux can be represented by a constant spatial vector $c$ and a periodic $H^1$ stream function $\Psi$,
$$
 F_0=c+\partial_u\Psi,\qquad F_1=-\partial_q\Psi .
$$
The constant is the conserved average of $F_0$. Integrating the zero-mean part in $u$ and then adjusting the angular mean of $\Psi$ in $q$ gives the representation. Smoothing the periodic stream in $H^1$ preserves the constant and approximates both integrals of (2). Thus smooth test fluxes suffice.

For $g=\lambda(q)^2dq^2+P(q)^2du^2$ the denominator integrand in (2) is precisely
$$
 \sqrt{\lambda^2|F_0|^2+P^2|F_1|^2+2\lambda P|F_0\times F_1|}.
$$
A single explicitly given stream and an upper bound for this denominator, together with a lower bound for its oriented boundary pairing, give a bound for every filling. If an actual embedding has $I\preceq(1+\epsilon)g$, it must have $\epsilon\ge \Lambda^2-1$. An error of at most $\eta_i$ in the full Euclidean position on boundary $i$ costs at most $\sum_i\eta_i\int|F_0(i,u)|du$ in the numerator. Quantitative use requires the actual donor parameters, material phase and metric chosen for the filling. A free pose, phase or reference has to be examined over its full admissible set before excluding that class.

For one fixed elliptic stress the alternative lower test
$$
 E(\sigma,H_\sigma)\ge 2 B_f(F)-\int_D\operatorname{tr}(F\sigma^{-1}F^T)
$$
follows by completing a square. A discrete Dirichlet minimizer generally gives an upper bound for that minimum energy. A true divergence-free trial flux and outward integration of the last inequality or (2) give the complementary lower bound. If a known immersion $X$ already satisfies $\operatorname{div}(DX\sigma)=0$, the cross term vanishes exactly for every finite change $V$ of zero trace. Hence $E(\sigma,X+V)=E(\sigma,X)+E(\sigma,V)$.

The infimum here allows arbitrary interior maps and constrains only their upper metric. A hard open collar fixes extra data. One can apply the test to the free annulus cut at its two prescribed inner boundaries, while retaining the separate collar metric bound. Attaining this one-sided extension condition still leaves lower stretch, immersion, second-jet matching, a global normal tube, and registration over the whole motion to verify.

## The actual conormals constrain the weak mean-curvature equation at a fixed nonzero tolerance

Along both true open collars assume that the realized metric is exactly $g$. Let $A_g=\sqrt{\det g}\,g^{-1}$, let $n$ be the coordinate outward normal, and prescribe the spatial conormal density $j=DX\,A_g n$ from the two hard surfaces. On a rotational metric $g=\lambda^2dq^2+P^2du^2$ this is $-P T_0$ on the first rim and $+P T_1$ on the second, where both unit radial tangents point toward increasing $q$. For a smooth spatial test $\Phi$ and a divergence-free $F$ set
$$
 C(\Phi,F)=\int_{\partial D}\Phi\cdot j\,du-B_f(F).
$$
If the actual immersion satisfies $(1-\epsilon)g\preceq I\preceq(1+\epsilon)g$ and each absolute principal curvature is at most $B$, with $0\le\epsilon<1$, it necessarily satisfies
$$
\begin{aligned}
 |C(\Phi,F)|\le{}&
 2B(1+\epsilon)\int_D |\Phi|\,dA_g\\
 &+\sqrt{1+\epsilon}\int_D
  \|(D\Phi A_g-F)g^{1/2}\|_*\,dq\,du\\
 &+\sqrt{1+\epsilon}(k-1)\int_D
  \|D\Phi g^{-1/2}\|_*\,dA_g,\qquad
  k=\sqrt{(1+\epsilon)/(1-\epsilon)}.\tag{3}
\end{aligned}
$$
Indeed, integration by parts on the actual surface gives the exact identity
$$
 C(\Phi,F)=\int_D \Phi\cdot\Delta_I X\,dA_I+
 \int_D (D\Phi A_I-F):DX\,dq\,du .
$$
The first integrand uses the actual mean-curvature vector, whose norm is at most $2B$. Also $dA_I\le(1+\epsilon)dA_g$. For the second integral insert and subtract $D\Phi A_g$. The two singular values of the normalized conductivity $g^{1/2}A_Ig^{1/2}/\sqrt{\det g}$ are reciprocals and belong to $[1/k,k]$. The actual normalized derivative satisfies $\|DXg^{-1/2}\|_{\rm op}\le\sqrt{1+\epsilon}$. Matrix trace duality proves the last two bounds. Thus (3) uses no derivative estimate for the metric error.

When $\Phi=0$, (3) gives the first-order spatial bound. If $\Phi$ is a $g$-harmonic vector test take $F=D\Phi A_g$. The middle integral then vanishes. In the conformal coordinate $t=\int_0^q\lambda/P$ the harmonic fields are the ordinary harmonic functions on the flat periodic strip. For every positive angular Fourier order the two radial basis functions are $\sinh(k(T-t))/\sinh(kT)$ and $\sinh(kt)/\sinh(kT)$, with the linear radial functions at angular order zero. Their conormal boundary pairings use the actual physical positions and oriented tangents at the same material phases.

There is also a sharp joint interpretation at fixed $g$. For numbers $L,H\ge0$, consider a vector-valued map with the given spatial traces and conormal densities such that $\|DYg^{-1/2}\|_{\rm op}\le L$ and $|\Delta_gY|\le H$ almost everywhere. Such a weak map exists if and only if, for every pair of tests above,
$$
 |C(\Phi,F)|\le H\int|\Phi|\,dA_g+
 L\int\|(D\Phi A_g-F)g^{1/2}\|_*\,dq\,du.\tag{4}
$$
For sufficiency choose an unknown $3\times2$ matrix $V$ and spatial vector $W$ in the two weak-star compact $L^\infty$ balls $\|V\|_{\rm op}\le L$, $|W|\le H$. To each pair of tests assign the linear functional
$$
 (V,W)\longmapsto\int_D (D\Phi A_g-F):(V g^{1/2})\,dq\,du
                   +\int_D \Phi\cdot W\,dA_g .
$$
Its supremum is precisely the right side of (4). The joint image of the two balls in the product of all test coordinates is compact and convex. Excluding the target values would separate by a finite linear combination of tests, which is again a single allowed pair. Thus (4) gives a common $(V,W)$ satisfying every test equality.

Taking $\Phi=0$ implies $Vg^{1/2}-DY_f$ is orthogonal to every divergence-free flux for a fixed lifting $Y_f$ of the prescribed trace. The gradient subspace of $H^1_0(D;\mathbb R^3)$ is closed by Poincaré and its orthogonal complement is precisely the divergence-free fields. The smooth stream approximation above includes the constant radial flux in this assertion. Consequently $Vg^{1/2}=DY$ for the required Sobolev extension. Taking $F=0$ identifies $\operatorname{div}(DY A_g)=\sqrt{\det g}\,W$ and the required weak boundary flux $j$. The gradient bound gives a Lipschitz representative. Conversely integration by parts proves (4) for any such map. These two convex bounds on a spatial map do not impose $DY^TDY=g$. In (3) the lower metric, curvature and fixed hard conormal assumptions come from the actual immersion.
