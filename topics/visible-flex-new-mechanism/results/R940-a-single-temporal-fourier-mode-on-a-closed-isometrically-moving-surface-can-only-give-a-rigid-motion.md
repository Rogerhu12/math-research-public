# A single temporal Fourier mode of a closed isometric surface can only give a rigid motion

Let $M$ be a connected compact surface without boundary. Suppose the material position in $\mathbb R^3$ is
$$
 F_t=A+B\cos t+C\sin t,\qquad A,B,C\in C^1(M,\mathbb R^3).
$$
If its first fundamental form is one positive definite metric for every $t$ in an open interval, there are a fixed unit vector $\nu$ and translations $v_t$ such that $F_t=\operatorname{Rot}_{\nu}(t)F_0+v_t$, or the motion consists entirely of translations. In particular the marked displacement modulo rigid motions vanishes. This concerns the time dependence of the complete position field; there is no angular Fourier restriction on the material surface. Exact agreement at five distinct phases modulo $2\pi$ already suffices, since each metric entry minus the common value is a trigonometric polynomial of degree at most two.

## The complex differential and its axis

Put $W=B+iC$ and extend the spatial dot product complex bilinearly. The second and first harmonics of the metric identity respectively give
$$
 dW\cdot dW=0,\qquad \operatorname{sym}(dA\cdot dW)=0.
$$
The identities hold at every material point, and the time-polynomial identity extends the same positive metric to every real $t$. A totally isotropic subspace of $\mathbb C^3$ has dimension at most one: it is contained in its orthogonal complement for a nondegenerate bilinear form. Wherever $dW\ne0$ its image is therefore one complex null line $\mathbb C\zeta$. Write $dW=\zeta\omega$ locally. The first-harmonic identity gives $(dA\cdot\zeta)\odot\omega=0$, hence $dA\cdot\zeta=0$. For a nonzero null generator the real and imaginary parts have equal positive length and are perpendicular. Their oriented unit cross product $\nu$ is invariant under changing the complex generator. It depends continuously on the material point, and $dA$ takes its values in the real line $\mathbb R\nu$.

If $dW$ tends to zero at a boundary point of its nonzero set, then that point has $\operatorname{rank} dA\le1$ by continuity. But $dF_t=dA$ there, contrary to immersion. Connectedness therefore gives either a spatially constant $W$, which only contributes translations, or a nowhere-zero $dW$.

On the open set $dA\ne0$, the rank of $A$ is one. There are local $C^1$ coordinates $(u,v)$ with $A=A(u)$ and $A'(u)\ne0$. Up to a locally fixed sign $\nu$ is $A'(u)/|A'(u)|$. The oriented $\nu$ determines the complex null line uniquely, so the line can depend only on $u$. It is in fact constant locally. Choose two close fixed $v_0,v_1$ so that $V(u)=W(u,v_1)-W(u,v_0)$ is nonzero near the point under study. Such a choice exists because $dF_0(\partial_v)=dB(\partial_v)\ne0$. Both $V(u)$, by integration in $v$, and $V'(u)$, by subtracting the two $u$-derivatives, belong to the same line. Thus $V'(u)$ is a complex multiple of $V(u)$ and its projective direction is constant. This argument requires only $C^1$ coefficients.

## Compactness forces one spatial axis

On the open set $U=\{\operatorname{rank}dB=2\}$, choose a component $j$ with $\zeta_j\ne0$. Here the real and imaginary parts of $\omega$ are independent. Hence $z=W_j$ gives local complex coordinates. For every component $W_k$ we have $dW_k=(\zeta_k/\zeta_j)\,dz$. The Cauchy–Riemann equations make $W_k$ holomorphic, and changes of the chosen coordinate are holomorphic with nonzero derivative. The complex line $[dW]$ is therefore a holomorphic map to projective space on each connected component of $U$.

A component on which the line is nonconstant can have no open subset with $dA\ne0$, by the preceding local constancy and holomorphic uniqueness. Hence $dA=0$ throughout such a component. At each point of its closure we still have $dA=0$, so immersion of $F_0$ requires $\operatorname{rank}dB=2$. The component is thus closed in $M$ as well as open. It would fill $M$, and all the $W_k$ would be holomorphic functions on a compact connected Riemann surface. They would be constant, a contradiction.

On every component of $U$ the line is consequently constant. At every point outside $U$ the immersion condition gives $dA\ne0$; there the first part already proved local constancy. It follows that $\nu$ is globally constant. We have $dC=\nu\times dB$, $dB\cdot\nu=0$ and $dA\in\mathbb R\nu$. The differential of $F_t$ is therefore the fixed-axis rotation of $dF_0$ through angle $t$. Integrating on connected $M$ gives the asserted time-dependent translations. Noncompact minimal associated families illustrate the role of compactness. [Classical associated minimal deformations](https://amsacta.unibo.it/2448/1/new-rigidity.pdf).

## The same obstruction survives fixed-metric spatial refinement at positive reach

Suppose $g$ is a fixed smooth metric on $M$. Consider closed embedded single-harmonic families as above whose material metrics differ from $g$ by relative errors $\epsilon_j\to0$ uniformly in space and time. Suppose their reach is bounded below throughout the phase interval by $0.1D_j$, where $D_j$ is their initial diameter. Then their maximal marked displacement modulo rigid motions, divided by $D_j$, tends to zero.

Indeed $D_j$ is bounded above by the intrinsic diameter. It is bounded away from zero as well. Write $\rho_j=.1D_j$. The initial embedded open normal tube of half-width $\rho_j/2$ has volume at least $\rho_j\,\operatorname{area}(F_{j,0})/4$ by the two curvature factors. This tube is contained in a ball of radius $D_j+\rho_j/2$ about any initial marked point. The areas tend to the positive area of $g$, which gives a uniform positive lower bound on $D_j$. This tube estimate uses the $C^2$ approximants of the problem.

Subtract $F_{j,t}(p_*)$ at each time for one fixed material point. Uniform spatial Lipschitz bounds at three independent phases and the fixed invertible three-by-three temporal interpolation matrix give uniformly bounded equicontinuous coefficients of all centered families. Arzelà–Ascoli yields a simultaneous subsequential uniform limit $A+B\cos t+C\sin t$. The same argument applies after a fixed phase-origin shift if the supplied interval starts elsewhere.

Let $r>0$ be a common lower reach bound. For nearby points with $d=d_g(p,q)$, the chord and the induced path distance give in the limit
$$
 2r\sin(d/(2r))\le |F_t(p)-F_t(q)|\le d .
$$
For the lower inequality one uses the positive-reach metric distortion bound on the approximants and passes to the limit. Pairs with $d$ sufficiently small have chord $<2r$. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8).

This two-point estimate supplies the required regularity without uniform material second derivative bounds on the approximants. Along a short unit-speed minimizing $g$-geodesic $\gamma$ the parallelogram identity gives
$$
 |F_t(\gamma(h))+F_t(\gamma(-h))-2F_t(\gamma(0))|^2
 \le 4h^2-4r^2\sin^2(h/r)=O(h^4).
$$
In a smooth local coordinate chart, geodesic endpoints differ from the two symmetric coordinate increments by $O(h^2)$. Each $F_t$ is Lipschitz there. Each scalar component thus has all centered second differences bounded in absolute value by a constant times squared coordinate distance. Adding or subtracting a sufficiently large quadratic makes the component respectively convex or concave in a smaller chart, giving $C^{1,1}$ regularity. Taking a short-distance limit in the chord inequalities now gives $dF_t^\top dF_t=g$. Three independent phases supply at least $C^1$ coefficients. The exact rigidity theorem applies to the limit. Uniform joint convergence and the positive lower diameter bound contradict a subsequence with a positive normalized material displacement, even if the maximizing endpoint phase changes with $j$.

Neither result places a bound on a particular field reported at a single nonzero numerical tolerance. The fixed temporal model and the fixed-metric refinement in the last statement matter. A different time parametrization with the same single angular variable and a nontrivial interval of attained angles is covered by the exact theorem. Several independent temporal harmonics or the moving curvature distributions of the stadium construction remain separate mechanisms.
