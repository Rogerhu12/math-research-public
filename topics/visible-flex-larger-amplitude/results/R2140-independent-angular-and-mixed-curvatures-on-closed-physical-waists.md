# R2140. Independent angular and mixed second forms at finitely many marks on an actual closed waist

**Proved on the R2132 waists.** Fix either clock, and choose any finite set of material angles distinct modulo $\pi$. All sufficiently small independent changes in both $(\mathrm{II}_{qq},\mathrm{II}_{xq})$ at these marks are attained by analytic closed, centrally symmetric waist curves with the same material metric and compatible frames. They have actual isometric Cauchy collars of positive width. The opposite marks acquire the changes prescribed by central symmetry. The construction gives explicit tangent directions for a coupled search that had kept the incoming mixed component identically zero.

Write $v=\sqrt{g_{qq}}$, $a=g_{xq}/v$, $b=\sqrt{g_{xx}-a^2}$, $T=X_q/v$, and let $k_g$ be the signed waist geodesic curvature for the material conormal pointing toward increasing $x$. At the balanced waist $v,b$ are $\pi$-periodic, while $a,k_g$ are antiperiodic under $q\mapsto q+\pi$. This follows either by applying the material isometry $(x,q)\mapsto(-x,q+\pi)$ to tangent and positive conormal, or by the original endpoint jets. The R2132 tangent is antiperiodic. Its vertical derivative agrees with the original waist and its horizontal heading turns by $\pi$ in a half-period. By R1972 its angular second form is minus its horizontal speed times its new positive heading rate. In particular $k_n=\mathrm{II}_{qq}/v^2<0$ uniformly.

For any sufficiently close analytic unit tangent $\widetilde T$ with the same antiperiodicity, suppress tildes and put
$$
 K=T_q/v,\qquad k_n=-\sqrt{|K|^2-k_g^2},\qquad
 D=\frac{k_g K-k_n(T\times K)}{|K|^2},\qquad N=T\times D .
$$
These formulas give a unit conormal $D$, with $K\cdot D=k_g$ and $K\cdot N=k_n$. Also $D$ is periodic in a half-turn and $N$ antiperiodic. Integrating $vT$ produces a closed waist which may be translated so opposite points are negatives. The choice $X_x=aT+bD$ gives all three metric coefficients and the correct signed geodesic curvature on the waist. The compatible frame supplies
$$
 n=v^2 k_n,\qquad m=N\cdot(aT+bD)_q .
$$
Indeed the tangential components of $X_{qq}$ are fixed by $v_q,k_g$ and those of $X_{xq}$ by $a_q,b_q$ and the tangential frame connection. These are the intrinsic Gauss formula components for the given material metric. The displayed normal components complete the angular frame equation.

At a selected mark consider two variations of $T$. Both have value zero there. If the first satisfies $\delta T_q=N$, differentiation at fixed $k_g$ gives $\delta n=v(K\cdot N)/k_n=v$. If the second has $\delta T_q=0$ and $\delta T_{qq}=D$, then $\delta n=\delta D=\delta N=0$ there. Differentiating $(K\cdot D)_q=(k_g)_q$ gives $K\cdot\delta D_q=-1/v$. The unit-length and orthogonality constraints make $\delta D_q$ a multiple of $N$. Consequently $\delta m=-b/(v k_n)$, which is nonzero. Thus the two directions give a triangular invertible matrix at this mark.

For explicit simultaneous directions let $\Pi(q)=I-T(q)T(q)^{\mathsf T}$. At the $i$th mark put $s=q-q_i$ and
$$
 p_i(q)=\prod_{j\ne i}\frac{\sin^4(q-q_j)}{\sin^4(q_i-q_j)},\qquad
 u_i=p_i\sin s\,\Pi N(q_i),\qquad
 w_i=\tfrac12p_i\sin^2 s\cos s\,\Pi D(q_i).
$$
Both fields are antiperiodic, have the stated jets at $q_i$, and have zero jets through order two at all other selected marks. Normalize $T+\sum_i(\lambda_i u_i+\mu_i w_i)$ pointwise. Its first parameter derivatives at zero are exactly the displayed fields. The finite-dimensional derivative of the map to all marked $(n,m)$ is block diagonal with the invertible triangular blocks just computed. The inverse function theorem gives exact prescribed values in a neighborhood. Compactness preserves the strict negative chart globally for sufficiently small controls. The periodic, strictly hyperbolic Codazzi problem and development of [R2000](R2000-the-entire-balanced-waist-is-strictly-hyperbolic-for-the-two-codazzi-equations.md) now produce the collars. Their widths need not reach the terminal latitude of the strip. The boundary values and intervals in this conclusion concern the true launch circle.
