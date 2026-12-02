# A four-kernel quartic formula for the leading seventh radial work on one mixed ray

Consider a smooth finite-parameter meridian family in the reflection sector of the [fixed-metric rotation action](R935-the-global-Cayley-rotation-action-and-the-eighth-degree-reading-of-seventh-work.md). At a center suppose the circular half-line operators have simple zero eigenvalues in modes $3,13,k,l$, where $\{k,l\}=\{21,29\}$. Use the same real angular phase throughout. The reduced reference operator on the remaining modes forced through weight four is assumed invertible after rigid gauge. This is a **finite** assumption detailed below. The result is conditional on the stated exact spectral and quartic conditions; the [four-spectrum scan](../scripts/r935_four_kernel_quartic_schur_seventh_scan.py) evaluates them numerically.

Choose a mixed primary ray $V=V_3+xV_{13}$ and the corresponding signed physical anisotropy $q$, at horizontal mean $\sigma$. Write $L$ for the reference affine part, so $\det L=(\sigma^2-q^2)^{-1/2}$. Assume the two primary quartic equations vanish and the angular second derivative of the primary quartic is nonzero. Assume the four spectral coordinates allow a smooth unfolding with
\[
 \lambda_3=\lambda_{13}=0,\qquad \lambda_k=\epsilon s,\qquad
 \lambda_l=-\epsilon(1-s), \qquad 0<s<1 ,
\]
such that the base center at $\epsilon=0$ is independent of $s$. Continue the same simple quartic ray smoothly in this unfolding, allowing the candidate reference anisotropy to be chosen with the meridian. All angular derivatives within a chosen candidate below hold its material metric, in particular $q$, fixed.

## Fixed normalization at the four-kernel center

Normalize the half-line eigenfunctions by $\int_0^\infty y_j^2\,d\xi=1$ with positive equatorial orientation. The circular tangential wave amplitudes for a primary-normalized $V_j$ are $a=u y_j$, $b=-u y_j/j$, where $u=\operatorname{sech}\xi$. Let $W$ solve the fixed second strain for $Q(V)$. For $T=B(V,W)$ use the existing meridian projection
\[
 A_j=\int_0^\infty
 \frac{j y_j(E_j+(p-1)G_j)/2+(\ell y_j-y_j')J_j}{V_{\rm mer}\,u^2}\,d\xi ,
 \qquad j=k,l .
\]
Here $E_j,J_j,G_j$ are the cosine, sine, cosine amplitudes of the three physical source components in circular variables, $V_{\rm mer}$ is the radial profile, $\ell=(\log V_{\rm mer})'$ and $p=V_{\rm mer}''/V_{\rm mer}$. Assume $A_k A_l\ne0$.

Use the quartic-work normalization in which its primary and secondary derivatives at this ray are $(j^2-1)A_j/j$. Denote this four-amplitude quartic by $\mathcal P_4$. The physical rotation action quartic is $C\mathcal P_4$ with $C=2\pi/\det L$. Indeed, through order two the metric equations are solvable for every combination of these four angular waves (the part of the quartic used below needs only the indicated mixed second fields). Testing the third strain by $V_j$ gives physical work $4\pi(j^2-1)A_j/(j\det L)$, including both hemispheres. The rotation action adjoint identity contributes one further factor $1/2$. Equivalently the factor for the normal meridian test follows from its three adjoint strain coefficients: after dividing the cosine/sine angular integrals on the full reflected sphere by $2\pi$, the $E_j$ coefficient is $(j^2-1)y_j/(\det L\,V_{\rm mer}u^2)$, the $G_j$ coefficient is $p-1$ times this, and the $J_j$ coefficient is $2(j^2-1)(\ell y_j-y_j')/(j\det L\,V_{\rm mer}u^2)$. These are the three coefficients from the normal rotation field by the adjoint identity, or directly by integration by parts in the scalar strain equation. If only the finite inverses specified below are known, $\mathcal P_4$ denotes just its terms with zero, one or two secondary amplitudes that enter this calculation. No quartic coefficient with four secondary arguments is needed.

Put
\[
 s_0=\frac{(k^2-1)A_k^2}{(k^2-1)A_k^2+(l^2-1)A_l^2},\qquad
 S=-\frac{k A_k}{s_0}\,V_k+\frac{l A_l}{1-s_0}\,V_l .
\]
In $\mathcal P_4$ take the Hessian at primary coefficients $(1,x)$ and secondary coefficients zero. Write $H_{SS},H_{xS},H_{xx}$ for its contractions with $S$ and the angular-ratio direction $V_{13}$ (the coefficient of $V_3$ fixed). Then define
\[
 \chi=H_{SS}-H_{xS}^2/H_{xx}.
\]
On the local fifth-work-zero unfolding specified below the limit of **sixteen times the effective eighth action coefficient**, multiplied by $\epsilon^2$, is
\[
 \boxed{16\pi\sqrt{\sigma^2-q^2}\,\chi}.
\]
When a six-jet of the prescribed reflection type has actually been filled, sixteen times that effective coefficient is the seventh radial work in the physical cofactor convention. Without that additional jet, the statement concerns the eighth-degree action reading. It is a comparison along candidate metrics, not a time-dependent choice of metric for a flex.

## Finite elimination through weight four

Use real primary coordinates $(r,rx)$ of weight one, and a vector $Y$ of two secondary-amplitude coordinates of weight three. These are normalized as physical first displacement fields, equivalently as **twice** the corresponding first Cayley coefficients. Use an invariant complement of these four directions and the rigid gauge; it can be chosen mode by mode in circular variables. At the center the angular separation of the Hessian follows also from $K_{LX}(Lb)=\det L\,L^{-T}K_X b$ and contraction in the rotation action. In an angular sector with a retained kernel solve the complementary equation by removing its simple null vector. Off the center use the same finite-dimensional border and its uniformly invertible complementary block. The two primary coordinates may be continued as exact primary null vectors. Secondary coordinates may be continued smoothly within their respective angular sectors; their detuned reduced quadratic coefficients need not equal the meridian eigenvalues.

Solve the complement's **Taylor equations** only through weight four by substitution and the finite linear inverses. At each weight the unknown complement field enters through the reference Hessian and all previously found terms are prescribed smooth spatial fields. No nonlinear inverse at a neighboring immersion enters. The four retained equations are not imposed in this step. The weighted complement residual starts at weight five; any missing complement coordinate of weight five or more changes the action only from weight ten, by Taylor expansion and complementary stationarity. This assertion concerns Taylor coefficients and makes no assertion about convergence of the expansion or the existence of a nonlinear complementary solution. It also explains why possible higher-order range obstructions cannot influence this particular coefficient.

The weight-one primary field has frequencies at most 13 and the weight-two source at most 28. At weight three the forced odd modes reach at most 43, and the retained secondary insertions have frequencies 21 and 29. At weight four both the primary times the cubic response, and two weight-two fields, force at most 58. The direct primary-secondary products reach at most 44. One way to see the angular count in the rotation formulation is to write $X=L X_c$ and $w=(\det L)^{-1}L w_c$ in circular polar components. The quadratic equation becomes
\[
 K_{X_c}w_c=\big[(L^{-1}L^{-T})(w_c\times dw_c)\big]\times\wedge dX_c .
\]
The one physical tensor has only angular spins $0,\pm2$. The extra coordinate factors in the Cayley gradient are finite products at each weight, with the same bound of two extra spins per product of two fields. All retained projections are within their original circular sectors. The requisite linear solves therefore concern even frequencies through 58 and odd frequencies through 43, with the four distinguished sectors bordered and other actual kernel directions appropriately excluded or their solvability established. At each of these finitely many sectors uniform smooth dependence follows by invertibility on the complement and the meridian ordinary differential equations with regular polar conditions. The limits below are uniform on any compact parameter interval with these hypotheses and uniform gaps.

The half-turn changes the signs of all four mode amplitudes and preserves the action. Weight at most eight permits precisely the following nonconstant terms after complement elimination (write $x$ for the varying primary ratio):
\[
 r^4P(x)+\tfrac12Y^T M Y+r^3h(x)^T Y+r^6B(x)
 +\tfrac12r^2Y^TH(x)Y+r^5d(x)^T Y+r^8C_8(x).
\]
All coefficient functions also depend smoothly on the candidate meridian. Lower-degree primary quadratics and primary-secondary quadratic terms vanish because the retained primaries are true null vectors. The secondary $M$ is independent of $x$ and is diagonal in the two different angular sectors. At the center, $P,h,H$ are the restriction, secondary gradient and secondary Hessian of $C\mathcal P_4$. The letters $d,B,C_8$ denote smooth higher coefficients; no sign or vanishing assumption on them is used in the leading limit.

The diagonal normalization of $M$ can be determined without identifying the rotation Hessian spectrum with the scalar meridian spectrum. In the detuned cubic equation a source with half-line projection $A_j$ gives a scalar component $A_j y_j/\lambda_j+O(1)$: separate the simple normalized eigenline in the self-adjoint meridian inverse, with bounded complement. With $\beta=b/u$, the primary-normalized $V_j$ has $\beta=-y_j/j$. Thus the divergent part of the actual **displacement amplitude** is $-j A_j/\lambda_j$. The smooth four-coordinate complement parametrization at the center is normalized by these same $V_j$; changing its basis smoothly by $O(\epsilon)$ along the unfolding alters this leading amplitude only by $O(1)$ when $s$ stays in a compact subinterval of $(0,1)$. The same amplitude in the reduced gradient equation is $-h_j/M_{jj}$. Since $h_j=C(j^2-1)A_j/j$ at the center and $A_j\ne0$,
\[
 M_{jj}/\lambda_j\ \longrightarrow\ C(j^2-1)/j^2 .
\]
The diagonal entries and eigenvalues depend smoothly on the spectral coordinates, and the entry vanishes whenever its own simple meridian eigenvalue vanishes: the complementary derivative is invertible and the zero quadratic form in the one retained angular direction is exactly the remaining kernel condition. Thus each $M_{jj}$ factors smoothly by $\lambda_j$, including first derivatives of the limiting relation along compact $s$ intervals. This also verifies the signs of the two pole restorations in $S$.

## The two eliminations and the limit

For $\epsilon\ne0$ and $s$ away from 0 and 1, solve the two secondary gradient coefficients successively. The weight-three displacement amplitude is $Y=-r^3M^{-1}h+O(r^5)$; the $r^5$ response cancels out of the eighth-degree value by stationarity of the quadratic part. Substitution gives the coefficients of $r^6$ and $r^8$ at fixed $x$ as
\[
 B_e=B-\tfrac12h^TM^{-1}h,\qquad
 C_e=C_8-d^TM^{-1}h+\tfrac12 h^TM^{-1}H M^{-1}h .
\]
The small parameter in these Taylor formulas is the load $r$ at a *fixed* chosen detuning. No uniform radius in $r$ as $\epsilon$ tends to zero is assumed.

Now take $x$ at the tracked mixed ray so $P=P'=0$ and $P''\ne0$. Since $\epsilon B_e$ has at $\epsilon=0$ the limiting expression
\[
 -\frac C2\left(\frac{(k^2-1)A_k^2}{s}
                 -\frac{(l^2-1)A_l^2}{1-s}\right),
\]
its zero at $s_0$ is simple with positive derivative. Smooth division above and the implicit function theorem provide a local $s(\epsilon)\to s_0$ with $B_e=0$. Along this graph $-\epsilon M^{-1}h$ tends to the secondary coefficient vector of $S$. In particular $h^TS=0$ in these coordinates; the normalization of $S$ fixes its magnitude as well as its direction.

At the individual fixed metric, transverse primary stationarity gives the ratio correction $-r^2B_e'/P''$ to $x$ and eliminates it from the radial eighth coefficient as
\[
 C_e-\frac{(B_e')^2}{2P''}.
\]
Multiplying by $\epsilon^2$, the bounded $C_8$, $B'$ and the term with one factor of $M^{-1}$ drop out. Differentiation with respect to $x$ keeps $M$ fixed. The remaining limit is $C(H_{SS}-H_{xS}^2/H_{xx})/2$ in the quartic-work units above. Multiplication by sixteen gives the boxed physical factor. Finite-$\epsilon$ comparisons have corrections, in general of order $\epsilon$ after this scaling; they are not exact proportionality claims at a single nonzero detuning.

## Computing the three Hessian entries and the meaning of a sign change

For $Z=S$ or $V_{13}$ solve the even second response $W_Z$ for the source $B(V,Z)$. The derivative of the cubic source with respect to $V$ in direction $Z$ is exactly $B(Z,W)+B(V,W_Z)$. Project it with $(j^2-1)\operatorname{pair}_j/j$ against $j=13,k,l$ and contract the indexed covector with the desired test direction. Thus $H_{SS}$ and both orders of $H_{xS}$ are obtained from the actual quartic, and $H_{xx}$ can also be compared with the independently recovered quartic second derivative on the primary ray. Only even solves through 44 are needed for this Hessian evaluation. This computation does not subtract two singular fifth works.

If a compact continuous path of four-kernel centers tracks the same simple primary ray, preserves the finite hypotheses, and has rigorously opposite nonzero values of $\chi$ at its endpoints, the preceding uniform expansions and the intermediate value theorem give a candidate metric on that path's small-detuning fifth-zero unfolding with zero effective eighth radial coefficient. Opposite values on two different $x$ rays do not supply this hypothesis. To infer a full six-jet or eight-jet one must additionally solve the real higher range equations or exclude their further kernels; a pure $3,13$ expansion can force frequencies up to 88 at degree six and 118 at degree eight. The bound 58 applies to computing the effective action coefficient, not to filling those higher fields. Nor does a finite jet ensure the full [nonlinear equatorial closing equation](R935-exact-northern-hemisphere-and-the-nonlinear-equatorial-closing-trace.md), a macroscopic material displacement, or fixed-load refinement of a closed family.
