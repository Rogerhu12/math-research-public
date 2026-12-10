# R1546. Finite endpoint curvature capacity of a signed cap on the actual quarter-screw band

**Status: proved within the stated scope.** Three directed lower bounds apply at the actual hard edges. They give a physical-area obstruction at sufficiently small positive sleeve widths, under specified support and curvature hypotheses. A separate directed graph bound covers the specified spherical polar graft. The measurements at width $.0025$ and the full-cap metric fits in the accompanying ledger are finite numerical diagnostics.

## 1. Two finite endpoint moments

Fix two times $i,j$ of an isometric family on a compact material cap $M$, with the same first form $g$. Register the centers separately to zero. Use outward unit normals $n_a$ and $dn_a=dX_aS_a$. Write
$$
 \Delta=S_j-S_i,\qquad T=(\operatorname{tr}_g\Delta)I-\Delta,\qquad D=\det\Delta,\qquad p_a=X_a\cdot n_a .
$$
Both endpoint operators are Codazzi with determinant $K$. In dimension two $\operatorname{div}_gT=0$. Since $\operatorname{tr}(S_iT)=-D$ and $\operatorname{tr}(S_jT)=D$, the normal part of the ambient derivative gives
$$
 \operatorname{div}_g(dX_iT)=Dn_i,\qquad
 \operatorname{div}_g(dX_jT)=-Dn_j .
$$
For the outward unit material conormal $\nu$, the two directly measured boundary moments therefore equal
$$
 V_i=\int_M Dn_i\,dA=\int_{\partial M} dX_i T\nu\,ds,\qquad
 V_j=\int_M Dn_j\,dA=-\int_{\partial M}dX_j T\nu\,ds .
$$
Applying the product rule to $X_i\cdot dX_iT-X_j\cdot dX_jT$ cancels the common $\operatorname{tr}T$ and gives the third boundary value
$$
 B=\int_M(p_i+p_j)D\,dA
 =\int_{\partial M}(X_i\cdot dX_i T\nu-X_j\cdot dX_j T\nu)\,ds .
$$
The identities apply to spatial $C^2$ immersions. The shape operators are continuous, the metric and first derivatives of the immersions are $C^1$, and contracted Codazzi holds distributionally by commuting the coordinate derivatives of $X$ and $n$. The product rules with $C^1$ coefficients follow by local regularization. The flux identity follows by integrating on interior domains and taking the limit to the $C^1$ rim, where its continuous integrand has a trace. R1429 records the related closed-surface vector and scalar endpoint identities. Here the boundary data are evaluated at fixed separated times on the specific R1524 band.

Let $r>0$ bound both centered supports below wherever $D<0$, and let $M_+$ bound $p_i+p_j$ above wherever $D>0$. Set $L_\pm=\int_M\max(\pm D,0)dA$. For $V=\max(|V_i|,|V_j|)$ one has $V\le L_++L_-$ and $B\le M_+L_+-2rL_-$. Consequently
$$
 L_+\ \ge\ \max\left(0,\frac{2rV+B}{M_++2r}\right)
 \ \ge\ \max\left(0,\frac{2rV-|B|}{M_++2r}\right).                 \tag{1}
$$
The first bound uses the actual sign of $B$ for the stated orientation.

## 2. Physical area at fixed spatial curvature

Assume $|S|\le C$ at both endpoints and that they lie on a strong-$C^2$ path with a single metric. On $K>0$ the two operators stay definite with the same sign by continuity. Then $D=2K-\operatorname{tr}(\operatorname{adj}(S_i)S_j)\le0$ by the arithmetic-geometric mean after conjugation by the positive square root, changing both signs if necessary. On $K=-k<0$ write the initial eigenvalues as $a,-b$, $ab=k$. In principal coordinates, for fixed terminal eigenvalues $u,-k/u$, the largest $D$ is attained when like signs are aligned. This follows by writing the squared cosine and sine of the angle between principal axes in the trace formula. The aligned value is $k(u-a)^2/(ua)$. The terminal positive curvature lies in $[k/C,C]$, and the function is convex in $u>0$. Thus
$$
 D_+\le\max\left\{\frac{k(C-a)^2}{Ca},\frac{k(C-b)^2}{Cb}\right\}
 \le (C-k/C)^2\le C^2 .                                             \tag{2}
$$
At $K=0$ both symmetric operators have rank at most one. Their difference has $D_+\le C^2$ by the rank-one determinant formula. Thus the physical area of $\{K\le0\}$ on the cap is at least the right side of (1) divided by $C^2$. One can replace $C^2$ integrated over the signed region by (2) pointwise if its initial spectrum is known. The curvature bound includes all attachments. A reach lower bound implies the corresponding principal-curvature bound, while centered support is a separate assumption.

A portable choice is $M_+=2P$. If the entire initial surface is a closed radial sphere with $p_i\ge r$ and $|X_i|\le R_0$, its spherical parametrization has differential norm $\le R_0^2/r$. This follows from $X_i(\omega)=\rho\omega$ and the radial angle $\omega\cdot n=p_i/\rho$. Hence $\operatorname{diam}_{g}\le\pi R_0^2/r$. If the terminal surface is also a radial sphere about its registered center, the Euclidean distance of each terminal point from zero is bounded by that intrinsic diameter, using the opposite ray. Thus one may use $P=\pi R_0^2/r$ for both. A smaller $M_+$ can instead use the material distance from the signed region to measured rim anchors.

## 3. The new hard-edge computation and a strict thin-sleeve obstruction

Take $h_0=3/16$ and $j=27/32,7/8,1$ in the true closed R1524 Frenet branch. Use the northern oblique cut $s=.08+\ell(q)$ with cap on the increasing-$s$ side. For outward spatial normal equal to minus R1524's Frenet surface normal the matrix of $dn$ is the R1524 second-form matrix. At a shared point it has time-independent off-diagonal and its only changing entry is $\Delta\kappa/f$, $f^2=1+s^2\tau^2$. The conormal measure has $s$-component $-f\,dq$, independently of the slant. Therefore
$$
 T\nu\,ds=-\Delta\kappa\,\partial_s\,dq,\qquad
 V_i=-\int_0^{2\pi}\Delta\kappa(q) B_i^{\rm Fr}(q)\,dq .
$$
The scalar $B$ is zero at this boundary. In its integrand the two terms $s|B^{\rm Fr}|^2$ cancel. Under the improper quarter map $J$, $\Gamma-O$ transforms by $J$ and $B^{\rm Fr}$ by $-J$, while $\Delta\kappa$ repeats. Thus the remaining integrand changes sign. Write $\kappa_h=1+c(h)+A(q)+hE(q)$. The spatial rotation derivative of the periodically closing Frenet frame has derivative $(c'(i)+E)B_i^{\rm Fr}$ as proved in R1539. Its integral vanishes and hence
$$
 V_i=-[c(j)-c(i)-(j-i)c'(i)]\int_0^{2\pi} B_i^{\rm Fr}\,dq .
$$
At $i=3/16$ use the directed R1539 enclosures $c'(i)\in-.773\pm.000934$ and $\int B_{i,x}^{\rm Fr}\in-1.624\pm.000313$ in the original Frenet gauge. An orthogonal registration preserves the vector norm. For each time, the producer refines a dyadic trial root, checks its displacement within $.002$ of the R1524 tube center, and then encloses the exact error by $25|G|$ using $G_c>1/25$ on that tube. The secant slope used only to choose the trial root need not itself certify any derivative. The original directed scalar rows give

| $j$ | Strict lower bound on $|V_i|$ |
|---|---|
| $27/32$ | $.203923815022$ |
| $7/8$ | $.219911026820$ |
| $1$ | $.288196078521$ |

For sufficiently small positive R1530-type signed and succeeding positive widths, the conormal moments converge to these hard values. In material Fermi coordinates the conormal measure uses only the two boundary shape entries in the angular row, the positive angular length, and the spatial position and frame. Those quantities converge by the uniform rescaled R1530 Cauchy development. Its normal-normal shape entry may have a different limit when the prescribed Gaussian curvature changes. For $j=7/8$ choose the widths small enough that $V>.218$ and $|B|<.0003$. Every hypothetical common-metric radial completion with both supports $\ge.19$, initial radius $\le1.304$ and endpoint $C\le1/.19$ must then have
$$
 \operatorname{area}_{g}\{K\le0\ \text{on the free cap}\}>.00005263 ,
$$
by (1) with $P<28.116$. This is the cap **after** both prescribed bands. It excludes concentrating all the allowable signed curvature in any free subset of smaller area under the stated hypotheses. The width threshold in this statement is existential. It does not certify the finite $.001+.0015$ calculation.

## 4. A spatially certified polar graft

Take the upper sphere of radius $.31$ centered at height $.23$ and apex $H=.54$. In its tangent plane write $\rho^2=x^2+y^2$, $\rho_o=.00165$, $L=3.7$, and $\chi=6t^5-15t^4+10t^3$ with $t=\operatorname{clamp}(\log(\rho_o/\rho)/L,0,1)$. For $k=1.6$ and $2.1\le\lambda\le3.1$, set
$$
 R_\lambda(u)=\cosh(\sqrt{k}u)/\lambda,\quad
 x(u)=\int_0^u\sqrt{1-R_\lambda'(v)^2}\,dv,\quad
 z_\lambda(x,y)=H+\sqrt{R_\lambda(u(x))^2-y^2}-1/\lambda .
$$
The graph is $z=(1-\chi)(H-\rho^2/(\sqrt{.31^2-\rho^2}+.31))+\chi z_\lambda$. At the retained center it is the exact negative-curvature surface of revolution with metric $du^2+\cosh^2(\sqrt{k}u)dv^2$ in its own material parameters $(u,v)$, where $y=R_\lambda(u)\sin(\lambda v)$. The signed graph transition is a spatial $C^2$ join. Equality of the full transition metric across times is a separate equation.

On the transition annulus uniform directed boxes give $|S|<4.974024$ and $(X\cdot n)>.53999598$. The producer uses 10 closed parameter intervals, 80 closed logarithmic-radius intervals and 72 closed angular intervals in one reflected quadrant. It divides first derivatives by $\rho$ and height differences by $\rho^2$ before combining the cutoff terms. Its matrix norm bound is $|\operatorname{tr}H/2|+\sqrt{|(H_{11}-H_{22})/2|^2+|H_{12}|^2}$ for the graph Hessian, with absolute ball upper endpoints taken before squaring. This bounds the shape norm since the graph first form dominates the identity and its normal factor is at least one. The support is bounded directly by $(z-xz_x-yz_y)/\sqrt{1+|\nabla z|^2}$. All 57,600 boxes pass explicit finiteness checks. The elementary interval envelopes for $|u|<.00166$ use the positive power series for $\cosh$ and $\sinh(v)/v$ and the positive lower bound on $x'(u)$ in this interval.

Inside $\rho_o e^{-L}<.000041$ the same bound holds for the exact central graph. Its principal curvature magnitudes are $x'/R_\lambda$ and $kR_\lambda/x'$, both $<3.11$ there. The explicit graph derivative satisfies $|\nabla z|<4\rho$ there (differentiate the square root and use $R_\lambda\ge1/3.1$, $x'>.999998$). Integration along planar radii gives $|z-H|\le2\rho^2$, and the support exceeds $.53999998$. The whole chart $\rho\le.00165$ has area $<.000009$. Indeed on the transition the two unblended graph gradients have norm $<4\rho$, their height difference is $<4\rho^2$ and $|\rho\chi'|\le1.875/L$; these bounds give $|\nabla z|<7\rho$. This chart alone is too small for the strict obstruction of Section 3 under its conditions.

## 5. Registered finite-width measurements

At true input $i=3/16,j=7/8$ the unvalidated spatial integration used signed width $.001$ and an additional $.0015$ region of $K=.035$. The finest of the original $Q=96,192,384$ rows measured $V_{i,z}=-.26494321507$, $V_{j,z}=-.33388941359$, $B=.008161140455$. It independently integrated the two prescribed regions, obtaining $\int D_+=.000140391986$ and $\int D_-=.005630351645$ there. Its transfer residuals were $8.44\,10^{-8}$ (initial vector) and $6.28\,10^{-7}$ (scalar). Inserting these exterior values in the weaker orientation-independent bound in (1) gives a screen of $.000075703$ for the remaining signed **physical area** at the preceding support, radius and curvature budgets. A solver that provides verified finite-width errors can sharpen that screen using the positive sign of $B$. Both the directed thin-width conclusion and this finite screen concern exact isometry; a quantitative obstruction at nonzero Gram tolerance would also need a stability bound.

The original narrow-sphere and broader oblate fits allowed independent three-dimensional cap motion on the soft interior while preserving the true rim and prescribed interior receiver. For the oblate generator $a=.032,b=.00025$, outer graph radius $.022$, logarithmic width $1.4$ and $\lambda_i=1.45$, the sampled initial signed area is about $.000831$ and its pointwise (2) capacity integral is $.003580821$. At the first step $1/4096$ the independent 176-center slow fit measured maximum Gram error $.000434924$ and maximum curvature $5.12222$. These are actual fixed-initial-metric fits on the stated cap; the surface elsewhere still fails the requested metric accuracy. The original budgets, including the failed pole inversions and the separate long translation strips, are listed with their complete source and return identities in the ledger.

The initial diameter of the particular symmetrized 49-by-8192 finite cloud and its log-sum support is covered by R1545. That certificate, the spatial polar graph certificate, and the finite-area obstruction do not yet give one full closed movie with the prescribed common metric and normal tube.
