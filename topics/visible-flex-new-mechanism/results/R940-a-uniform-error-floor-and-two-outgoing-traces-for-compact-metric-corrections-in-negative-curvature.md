# A uniform error floor and two outgoing traces for compact metric corrections in negative curvature

**Proved.** In a single regular asymptotic chart, small corrections with a fixed smooth increment and no change near the boundary have a quantitative obstruction measured in the **uniform norm of the metric alone**. This applies to arbitrary spatially $C^2$ maps, including repeated use of [the two-wave construction](./R940-an-exact-two-wave-cell-and-a-global-small-metric-correction-in-negative-curvature.md). It does not require an upper frequency cutoff.

Let $X$ be a smooth immersion on a closed coordinate rectangle $Q$ with first form $G$ and second form
$$
 B_{uu}=B_{vv}=0,\qquad B_{uv}=k(u,v),\qquad |k|\ge k_0>0.
$$
Let $h$ be a fixed smooth symmetric tensor supported in the interior. Put
$$
 Y=X+W,\qquad H=G(Y),\quad \Delta=H-G,\quad R=\Delta-e h,\qquad r=\|R\|_\infty .
$$
Require $W\in C^2_c(Q^\circ)$, $\|W\|_{C^2}\le\gamma\le\gamma_0$, with $\gamma_0>0$ sufficiently small depending only on $X,Q$. The support of $W$ can approach the boundary. Norms use these fixed coordinates. For $0<e<e_0$ we have
$$
       \int_Q |dW|^2\le C\big(e^2+\gamma^{3/2}\sqrt r\big).                    \tag{1}
$$
Constants may depend on $X,Q,h$ and are uniform for bounded $C^2$ norms of $h$.

There is a direct test of two scalar functions on intervals, given below, for whether the **linearized** metric equation $2\operatorname{sym}(dX^\top dV)=h$ has a smooth compactly supported solution. If it fails then for some $c>0$ and all sufficiently small $e$
$$
                    r\ \ge\ c\min\{ e,\ e^2/\gamma^3\}.                      \tag{2}
$$
If it passes then a single smooth change of size $O(e)$ in $C^2$ realizes error $O(e^2)$, with the same boundary fixation. Passing the linearized test alone makes no assertion of exact nonlinear solvability.

Consequently a nonzero signal of the two-wave type failing the test cannot be refined to arbitrarily small error at fixed $e$ within this chart and $C^2$ budget. For example, a cost $\gamma=O(e^\delta)$ with $\delta<1/4$ and a failed test gives a necessary lower bound of order $e^{2-3\delta}$, whereas the cited one-step upper bound under its positivity assumptions is of order $e^{3/2-2\delta}$. There is a gap between these exponents. The argument also applies if the support is in a nonrectangular domain compactly contained in such a chart. Formulas local in $Q$ below can be used directly on other bounded domains with characteristic coordinates if $W$ vanishes near the whole boundary.

## A weak bound for curvature from a uniform metric error

Write $D(H)=K_H\det H=\det B_Y$. For the induced metric of a $C^2$ immersion we use the extrinsic right side as a continuous representative. Intrinsically the density $K_H\sqrt{\det H}$ is the coordinate curl of a connection form $\omega(H)=A(H)\partial H$, where $A$ denotes smooth matrix-dependent coefficients and $\partial H$ the two first derivatives. Indeed take the oriented orthonormal frame obtained by Gram-Schmidt from the coordinate frame. Its connection form has this expression by the Christoffel formula and the curvature identity follows by differentiating the two frame vectors, with the sign chosen according to orientation. The identity for $C^2$ immersions in distributions follows by spatially smoothing the immersion locally and passing to the limit on compact subsets. Multiplication by $\sqrt{\det H}$ is valid by the same approximation.

In particular let $G_*=G+e h$. For any compactly supported $C^2$ test $\varphi$ on the coordinate interior,
$$
 \left|\int_Q (D(H)-D(G_*))\varphi\right|\le C r\|\varphi\|_{C^2}.              \tag{3}
$$
In fact the formula for $D(H)$ after one integration by parts has terms of the forms
$$
       A_1(H)\partial H\,\partial\varphi,\qquad
       A_2(H)\partial H\,\partial H\,\varphi .
$$
For clarity, to compare the second terms one needs to avoid a derivative of $\partial H$. Work first with the curvature **density** and test it against $\sqrt{\det G_*}\varphi$. Changing the factor from $\sqrt{\det H}$ to $\sqrt{\det G_*}$ costs $O(r)\|\varphi\|_\infty$ since the density is uniformly bounded by the second derivative bound on $Y$. In the density comparison only first terms occur. Change $A(H)$ to $A(G_*)$ at cost $O(r)\|\varphi\|_{C^1}$ using the uniform first derivative bound on $H$. The remaining derivative of $H-G_*$ integrates by parts against smooth coefficients. This proves (3).

Also $|D(H)-D(G)|\le C\gamma$ and $|D(G_*)-D(G)|\le Ce$. Extend a compactly supported $C^1$ test $\psi$ by zero. Mollification at radius $d\le1$ approximates it within $Cd\|\psi\|_{C^1}$ with $C^2$ norm at most $C d^{-1}\|\psi\|_{C^1}$. For tests approaching the chart boundary one can multiply this mollification by a cutoff vanishing within $d$ of the boundary and equal to one at distance $2d$, using scaled first and second derivative bounds. The same estimates persist since the test has size at most $C d\|\psi\|_{C^1}$ on that collar. For a rectangle use a product of interval cutoffs. Equivalently extend the smooth reference chart a fixed small distance beyond the domain and extend $W,h$ by zero. Thus
$$
 \left|\int_Q (D(H)-D(G_*))\psi\right|
   \le C\big(r/d+(\gamma+e)d\big)\|\psi\|_{C^1}.                             \tag{4}
$$
Using $d=\min(1,\sqrt{r/(\gamma+e)})$, and $r\le C(\gamma+e)$, the bracket is bounded by $C\sqrt{r(\gamma+e)}$. Use a limit at $r=0$.

## Transport without third derivatives of the unknown immersion

We give the proof of (1). If $\gamma\le e$ it is immediate, so assume $\gamma>e$. Let $N$ be the normal of $X$. Write
$$
 p=\frac{N\cdot W_u}{2k},\qquad q=\frac{N\cdot W_v}{2k},\qquad
     a=u+q,\quad b=v+p,\qquad J=(1+q_u)(1+p_v)-q_v p_u .
$$
Extending the perturbations by zero, this is a $C^1$ diffeomorphism of the plane fixing the complement of $Q$, with $J$ uniformly close to one. The perturbation of the identity has Lipschitz constant bounded by $C\gamma$. A tilde indicates the transported function of $(a,b)$.

Put $Z=|dW|$. The matrix $(N\cdot Y_{ij})$ is
$$
 k\begin{pmatrix}
        2p_u&1+2p_v\\
        1+2q_u&2q_v
   \end{pmatrix}+O(Z).
$$
Its determinant is $D(H)+O(Z)$ since $N_Y-N=O(Z)$ pointwise and $Y_{ij}$ are uniformly bounded. Moreover $p_v-q_u=O(Z)$ by equality of mixed derivatives. On the other hand
$$
 J\widetilde p_b=p_v+p_v q_u-p_u q_v,\qquad
 J\widetilde q_a=q_u+p_v q_u-p_u q_v .
$$
It follows from the determinant that, at corresponding points,
$$
 \widetilde p_b=\frac{D(G)-D(H)}{4k^2 J}+O(Z),\qquad
 \widetilde q_a=\frac{D(G)-D(H)}{4k^2 J}+O(Z).                               \tag{5}
$$
Here $D(G)=-k^2$. In particular there is no derivative of $R$ in the lower order error of (5).

For the tangential part let $A_{ij}=X_i\cdot W_j$ in the original coordinates. Then $Z\le C(|A|+|p|+|q|)$ and
$$
 \partial_m A_{ij}
  = X_{im}\cdot W_j-W_i\cdot Y_{jm}
     +\tfrac12(\partial_m\Delta_{ij}+\partial_j\Delta_{im}-\partial_i\Delta_{jm}).
                                                                                \tag{6}
$$
The two terms preceding the metric derivatives are $O(Z)$. The constant coefficients of the three derivatives in (6) will allow a direct integration by parts.

Choose a sufficiently large fixed $D_0$ and set $w=\exp[-D_0(u+v)]$, $\widetilde w_0=\exp[-D_0(a+b)]$. Their ratio at corresponding points lies between $1/2$ and $2$ if $\gamma_0$ is sufficiently small after $D_0$ is fixed. We use $C$ for constants independent of $D_0$ and $C_{D_0}$ when dependence is allowed.

Multiply the first equation (5) by $\widetilde w_0\widetilde p$ and integrate in $(a,b)$. The left side is $(D_0/2)\int \widetilde w_0\widetilde p^2$. The curvature term is tested in the original coordinates against
$$
            \psi=\frac{\exp[-D_0(u+q+v+p)]p}{4k^2}.
$$
In particular the change of area cancels the denominator $J$, and $\|\psi\|_{C^1}\le C_{D_0}\gamma$. By (4) the $D(G_*)-D(H)$ part costs at most $C_{D_0}\gamma^{3/2}\sqrt r$. The smooth part $D(G)-D(G_*)$ costs at most $C\int w Z^2+C_{D_0} e^2$ by the scalar product inequality. Repeat with $\widetilde q$ and use boundedness of the remaining coefficients. This gives
$$
 D_0\int w(p^2+q^2)
       \le C\int w Z^2+C_{D_0}\big(e^2+\gamma^{3/2}\sqrt r\big).
$$
Multiply (6) with $m=u$ by $w A_{ij}$ and sum over components. Integrate the $e h$ term directly and the $R$ term by parts. Since $\|A\|_{C^1}\le C\gamma$, the latter costs at most $C_{D_0}\gamma r\le C_{D_0}\gamma^{3/2}\sqrt r$. We have used $r\le C\gamma$ here. Thus
$$
 D_0\int w |A|^2
       \le C\int w Z^2+C_{D_0}\big(e^2+\gamma^{3/2}\sqrt r\big).
$$
Take $D_0$ larger than the fixed absorption constant in these inequalities. The positive minimum of $w$ now gives (1).

## The exact linear test and the error floor

Write $Q=[0,U]\times[0,V_0]$ and $P_i=X_i\cdot V$. The two diagonal linearized equations are
$$
 \partial_u P_u-\Gamma^j_{uu}P_j=h_{uu}/2,\qquad
 \partial_v P_v-\Gamma^j_{vv}P_j=h_{vv}/2 .                                    \tag{7}
$$
Prescribe $P_u(0,v)=P_v(u,0)=0$. Solve (7) by integration along the respective coordinate segments. This is a contraction in the sup norm weighted by $\exp[-D_0(u+v)]$ for sufficiently large $D_0$. Smoothness follows by differentiating the integral equations. More explicitly, at each derivative order, derivatives transverse to the integration direction satisfy the same integral estimate with derivatives on the coefficients of lower order in the unknown. Derivatives involving the integration direction follow from (7) at one lower order. This can also be implemented by contraction in each $C^m$ norm weighting successive derivative orders by successively smaller constants and enlarging $D_0$ if needed.

The test is
$$
                      P_u(U,v)=0,\qquad P_v(u,V_0)=0.                         \tag{8}
$$
Indeed, with (8), solve (7) backwards with these terminal data. Forward uniqueness gives vanishing in strips at the two incoming sides disjoint from $\operatorname{supp} h$, by integrating in those same strips. Backward uniqueness gives vanishing at the two outgoing sides. Now recover
$$
 f=\frac{\partial_uP_v+\partial_vP_u-2\Gamma^j_{uv}P_j-h_{uv}}{2k},
             \qquad V=dX\,G^{-1}P+fN .
$$
All components are smooth with compact support and the mixed equation holds by construction. The necessity of (8) follows directly by taking the two components of any compactly supported solution. This proves the linear equivalence and the stated quadratic upper bound by $Y=X+eV$.

If (8) fails, take smooth terminal weights $T_1(U,v),T_2(u,V_0)$ pairing nontrivially with these traces and solve backwards
$$
  \partial_u T_1+\Gamma^u_{uu} T_1+\Gamma^u_{vv} T_2=0,\qquad
  \partial_v T_2+\Gamma^v_{uu} T_1+\Gamma^v_{vv} T_2=0 .
$$
This is the same type of integral system. The functional
$$
          \Lambda(h)=\int_Q (T_1 h_{uu}+T_2 h_{vv})\,du\,dv
$$
is twice the terminal pairing and annihilates all compactly supported linearized metric changes. Use
$\Delta=2\operatorname{sym}(dX^\top dW)+dW^\top dW$. Then
$$
 e|\Lambda(h)|\le C\left(r+\int_Q |dW|^2\right)
                 \le C'(r+e^2+\gamma^{3/2}\sqrt r).
$$
Absorbing the $e^2$ term gives (2). The same argument with any bounded annihilating test needs no terminal construction or particular shape of the domain. On small rectangles, taking terminal data equal to one yields both $T_i>0$ by the integral estimate. Hence any nonzero diagonal nonnegative increment in the asymptotic coordinates fails the test there.

There is also a useful stronger test for errors resolved at a known length scale. If $R$ is spatially $C^2$, the same energy proof with the curvature difference bounded directly by $C(e+\|R\|_{C^2})$ gives
$$
                  \|dW\|_{L^2}\le C(e+\|R\|_{C^2}).
$$
For a failed test with $r=o(e)$ one necessarily has $\|R\|_{C^2}\ge c\sqrt e$. Thus under an additional bound $\|R\|_{C^2}\le C r/\lambda^2$ at $\lambda=\sqrt e L\le1$ the necessary error is at least $c e^{3/2}L^2$. No such derivative assumption entered (1) or (2).

## The entire strictly negative part of a reverse circular bend

Use the portion of a circular tube with
$$
       G=J^2 ds^2+dv^2,\quad J=1-\kappa\cos v,\quad
       B_{ss}=-\kappa J\cos v,\quad B_{sv}=0,\quad B_{vv}=1,
       \qquad 0<\kappa<1,\quad |v|<\pi/2 .
$$
One can work on any bounded sector separated from $|v|=\pi/2$, without a small bound on its length or opening angle. Indeed $s\pm\int_0^v(\kappa J\cos z)^{-1/2}\,dz$, with $J$ evaluated at $z$ inside the integral, are global characteristic coordinates there. Use (1) in these coordinates, integrating on the transformed domain and extending the compactly supported changes by zero. All constants may depend on separation from the degenerate edges.

Write $Q_1=\kappa J\cos v$ and $M=(\kappa J\cos^2 v)^{-1}$. With $P_i=X_i\cdot W$ we have the pointwise identity
$$
 \begin{aligned}
 M(\Delta_{ss}+Q_1\Delta_{vv})={}&
       2\partial_s(MP_s)+2\partial_v(\sec v\, P_v)\\
       &+M(|W_s|^2+Q_1|W_v|^2).
 \end{aligned}                                                              \tag{9}
$$
This uses $\Gamma^v_{ss}=-J J'$ and $M J J'=(\sec v)'$. Consequently the fixed smooth positive weights $M,M Q_1$ on each truncated sector annihilate the linearized compact changes. Any nonzero smooth two-wave increment positive in both asymptotic directions wherever its cutoff is nonzero has positive integral against these weights. Indeed the two asymptotic vectors $\partial_s\pm\sqrt{Q_1}\partial_v$ sum their diagonal evaluations to $2(h_{ss}+Q_1 h_{vv})$. Thus (2) applies throughout this sector. For example take $\kappa=1/2.1$ and any compact changes inside $0<s<4.515$, $0<v<\pi/2$ with a fixed upper separation of their supports from the top.

The result specifically concerns perturbations compactly supported in the chart with a smooth fixed increment, or with a uniform derivative bound and nonvanishing test. In (9), allowing motion of the section at the right or of the upper rim gives real boundary terms. Neither (2) for the compact problem nor its application here eliminates corrections driven by such data. The argument also leaves open rough common targets, changes of the incoming frame, and constructions extending out of the hyperbolic region.
