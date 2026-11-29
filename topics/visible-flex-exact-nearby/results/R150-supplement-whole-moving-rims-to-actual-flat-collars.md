# An exactly moving disk-shaped spherical-direction bump and two genuine developable terminal collars

**Proved.** This is a two-boundary result. There is a smooth family of embedded, commonly isometric compact annuli, a fixed open grip, and a compact subannulus on which the diameter is at most $2\sqrt2+2\,10^{-9}$, the grip diameter is at least $1$, the held endpoint Hausdorff distance exceeds $0.1795$, and every member has reach at least $0.10$ as a closed subset including its boundary. Both whole moving boundary circles of the subannulus have genuine smooth continuations to common intrinsically flat collars. Their spatial affine periods close. Their intrinsic rotational holonomies are nonzero. The reach and held bounds just stated concern the specified subannulus. The terminal circles still require filling.

## Closed spatial periods and the body

Write $c_\beta=\cos\beta,\ s_\beta=\sin\beta,\ e=(\cos\phi,\sin\phi,0),\ e_\perp=(-\sin\phi,\cos\phi,0)$. Put $q=2^{-1/2}$. Let $f_0(x)=(1+\cos(\pi x/1.2))/2$ for $|x|\le1.2$, zero outside. Convolve with any nonnegative even smooth unit-mass bump supported in $[-.012,.012]$, obtaining $f$. Set
$$
\beta_t(\phi)=\pi/4+.09 f(\phi-c_t),\qquad c_t=1.65+2.10t,\quad0\le t\le1,
\quad d=c_\beta e+s_\beta e_z .
$$
Periodize in longitude. Let $\sigma=\int_0^\phi w\,d\phi,\ w=(c_\beta^2+\beta_\phi^2)^{1/2}$, and use $\sigma\bmod\Lambda$ as common material variable. Translation of the bump preserves the total length $\Lambda$, with $4.02<\Lambda<4.53$. Write $T=d_\sigma,\ B=d\times T,\ T_\sigma=-d+\kappa B$. We have
$$
 |\beta_\phi|<.118,\quad |\beta_{\phi\phi}|<.309,\quad
 \kappa=\frac{c_\beta\beta_{\phi\phi}+s_\beta(c_\beta^2+2\beta_\phi^2)}{w^3}>.19 .
$$
Indeed $c_\beta\ge\cos(\pi/4+.09)>.640,\ w<.718$, giving a numerator larger than $-.309q+q\cos^2(\pi/4+.09)>.071$. Direct differentiation also gives
$d_{\phi\phi}=-w^2d+(\beta_{\phi\phi}+s_\beta c_\beta)e_\beta-2s_\beta\beta_\phi e_\perp$, hence $|d_{\phi\phi}|<.98$.

We arrange $\alpha'(\sigma)=A(\sigma)d+B$ to have zero vector period for every $t$. In a bump chart $x=\phi-c_t$, subtract the corresponding constant-latitude integrands. The horizontal components of $\int d\,d\sigma,\int B\,d\sigma$ point along $e(c_t)$, by evenness, with scalar coefficients
$$
 D_1=\int(c_\beta w-q^2)\cos x\,dx,\qquad
 D_2=\int[-(s_\beta c_\beta-q^2)\cos x+\beta_\phi\sin x]\,dx .
$$
Here $B\,d\sigma=d\times d_\phi\,d\phi$. On the support, $\cos x>0$ and $c_\beta w\le c_\beta^2+\beta_\phi^2/2$. If $b=\beta-\pi/4$, $c_\beta^2-\tfrac12=-\sin(2b)/2\le-.994b$. On $|x|\le.6$, $b\ge.09(1+\cos(.612\pi/1.2))/2>.0435$. Thus $D_1\le-.994(.0435)(1.2)\cos(.6)+2.424(.118)^2/2<-.025$. Take $A_*=-D_2/D_1$. The vertical integral $V_*=\int(A_*d+B)\cdot e_z\,d\sigma$ is independent of $t$.

Choose a nonzero nonnegative even bump $h$ in a short interval centered at longitude .15, wholly inside $0<\phi<.30$; evenness is about .15. On this interval $\varphi=\sigma/q=\phi$ for the entire family. Extend $m=h''+h,\ j=m'$ by zero. Set $A=A_*+\lambda m(\varphi)+j(\varphi)$, where $\lambda=-V_* /(q^2\int h\,d\varphi)$. Both added functions have vanishing first complex Fourier moment in $\varphi$, and $\int j=0,\ \int m=\int h$. Their contributions therefore cancel precisely the remaining vertical period. Also $A^2$ is nonconstant: otherwise the smooth $A$ is constant, whereas the nonzero odd part $j$ cannot be canceled by the even part. Integrate with $\alpha_t(0)=0$.

Take $U$ fixed, arbitrarily large, with $U>10^6$, such that $a_t=\alpha_t/U$ and its first two $\phi$-derivatives all have norm $<10^{-9}$ uniformly, and $A$ is dominated by $.19(1+U^2)$. This is possible by compactness. The body is
$$
 X_t(\sigma,v)=a_t(\sigma)+v d_t(\sigma),\quad1\le v\le2,\qquad
 g=(v^2+(1+A^2)/U^2)d\sigma^2+2(A/U)d\sigma\,dv+dv^2 .
$$
It is smooth and commonly isometric. A whole initial $\sigma$-interval before longitude .30 is fixed, including all $v$. By taking its closure as grip, its diameter is at least $1$ and the grip has interior. The first shape bound follows from $d(s)\cdot d(s')\ge0$ at these latitudes. At $v=2,\phi=c_1$ in the final shape the latitude is at least $\pi/4+.09(1+\cos(.012\pi/1.2))/2>\pi/4+.08997$. Every initial baseline direction makes angle at least .08997 with this direction. Every initial bumped direction is separated in longitude by at least $2.10-1.212=.888$ and at most $3.312$ before taking the shorter circular distance, so even its perpendicular horizontal chord component gives a spherical angular separation greater than .08997 (use $1-d\cdot\tilde d\ge c_\beta c_{\tilde\beta}(1-\cos\Delta\phi)$). Distance to the entire initial radial ray is thus at least $2\sin(.08997)$ before the two $a_t$ errors. The fixed grip has noncoplanar quadruples since $K=-U^{-2}(v^2+U^{-2})^{-2}<0$. Only the identity fixes it pointwise, proving the held bound.

For completeness, within the body $g^{vv}=1+A^2/(1+U^2v^2)$. The two intrinsic scalars $K,|\nabla K|^2$ have independent differentials wherever $(A^2)'\ne0$. Thus a smooth compact connected completion has finite intrinsic isometry group: every Killing field vanishes on an open patch, hence everywhere, and the compact Lie isometry group has zero-dimensional identity component. If every time were congruent as a whole image, finitely many intrinsic isometries would be available; for each, its ambient motion is uniquely specified by the four held labels. The continuous family would have a finite image as parametrized maps, hence be constant. This proves positive maximum full-Euclidean quotient displacement for any such completion preserving the nonconstant parametrized family; it does not guarantee a prescribed pair of times.

## Reach of the body

For any ambient point within .10, a nearest parameter longitude lies in the open interval of radius .158 about its horizontal longitude: the perpendicular distance from a horizontal vector of radius at least .640 to the argument of the point bounds the sine of their angle by $(.10+10^{-9})/.640$; their dot product is positive. If two minimizing longitudes existed, every intermediate longitude is within .158 of one of them. Keeping that nearest endpoint's $v$ shows the minimized residual norm at every intermediate longitude is at most $.10+2(.718)(.158)+2\,10^{-9}<.328$. Let $v_*(\phi)=\operatorname{clip}_{[1,2]}((p-a)\cdot d)$ and $R=a+v_*d-p$. The reduced half-squared distance has Lipschitz derivative. On free intervals its second derivative is the Schur complement in the $v$ variable, and on clipped intervals it is the unreduced $\phi\phi$ derivative. The same lower bound holds almost everywhere, by the Lipschitz chain rule for the clip:
$$
 (v_* .640-10^{-9})^2-.328(.98v_*+10^{-9})-(10^{-9}+.328\cdot .718)^2> .02
 \quad(1\le v_*\le2).
$$
This uses $d'\perp d$, with prime here denoting $\phi$-derivative. Strict convexity excludes two minimizing longitudes. At a given longitude the clipped minimizer is unique. The same argument at distance zero and positivity of the displayed metric prove embedding. Compactness then gives the asserted reach including both boundary circles.

## From each actual circle to a flat collar

Write $u=Uv$. Up to sign the unit normal is $(-T+uB)/\sqrt{1+u^2}$, and its $\sigma\sigma$ second form entry is
$$
 h_{\sigma\sigma}=\frac{-A+(1+u^2)\kappa}{U\sqrt{1+u^2}} .
$$
(The sign chosen for this formula fixes the preceding normal.) Thus each real rim has nonvanishing normal curvature in its tangent direction, uniformly in time after $U$ has been fixed.

Use common *outward* Fermi coordinates at either complete moving rim, $g=dr^2+b^2dx^2,\ x\bmod\Lambda$, with $r=0$ on the rim and $x=\sigma$ there. The initial $b,b_r$ are inherited from the true metric. The curvature on the rim is a negative constant $-k_*^2$, depending on the chosen rim. First insert an arbitrarily short strictly negative smooth preparatory collar. The actual ruled formulas already continue across the rim. In this Fermi chart let $k_{\rm old}(r,x)=\sqrt{-K_{\rm old}}$ on that true extension, and prescribe
$$
  k(r,x)=(1-\chi(r/\epsilon))k_{\rm old}(r,x)+\chi(r/\epsilon) k_* ,
$$
where $\chi=0$ near zero and $1$ near one. Solve $b_{rr}=k^2 b$ with the inherited data and solve the strictly hyperbolic Gauss--Codazzi Cauchy problem there. This yields the old immersion on the overlap by uniqueness. To see the small width can be chosen without circular dependence, $k_{\rm old}(0,x)=k_*$, so the spatial $C^m$ norms of $k$, $1/k$ and $k_r$ remain uniformly bounded for each fixed $m$ as $\epsilon\downarrow0$. All initial data and $k_*$ were fixed before $\epsilon$. The same local symmetric energy estimate displayed below, now with the bounded $k_x$ sources, gives a width uniform over these coefficients and $t$. In fact the added $q$-equation term for $k_x\ne0$ is $-p^2 k_x/(bk)$, and the $p$-equation acquires $-qp k_x/(bk)$. This step matches *all* initial jets. The shape entry $N$ below stays bounded away from zero by shortening the collar.

Translate the outer end of this preparation to $r=0$ for the next calculation. Set $k(r)=k_*\psi(r/\delta)$ where $\psi=1$ initially, smooth nonincreasing, positive up to $1$, and identically zero from $1$ onward. Prescribe $b_{rr}=k^2 b$ again. In the orthonormal Fermi frame $e_1=\partial_r,\ e_2=b^{-1}\partial_x$, write $L=h_{11},M=h_{12},N=h_{22}$, $f=b_r/b$. Codazzi reads $M_r=e_2L-2fM,\ N_r=e_2M+f(L-N)$. With $q_1=M/N,\ n=1/N,\ p=kn$, Gauss reads $L=N(q_1^2-p^2)$, and exact substitution for $r<\delta$ gives
$$
\begin{split}
(q_1)_r&=(q_1(q_1)_x-pp_x)/b-fq_1(1+q_1^2-p^2),\\
p_r&=(q_1p_x-p(q_1)_x)/b-fp(q_1^2-p^2-1)+(k'/k)p,\\
n_r&=(q_1n_x-n(q_1)_x)/b-fn(q_1^2-p^2-1).
\end{split}
$$
The angular principal matrix for $(q_1,p)$ is real symmetric. In each integer $H^m$ energy the entire last coefficient contributes $(k'/k)\|p\|_{H^m}^2\le0$, since $k$ is spatially constant. For $m=4$, differentiating in $x$, integrating the symmetric principal part by parts, and using one-dimensional product estimates bounds the remaining energy derivative by $C(1+\|(q_1,p)\|_{H^4})^C$. The constants depend on the common initial norms and bounded spatial derivatives of $b,b^{-1},f$. Those are bounded independently of short $\delta$ by the scalar ODE for $b$. Choose $\delta$ smaller than the resulting scalar ODE lifespan. Standard symmetric hyperbolic local existence on each compact $r<\delta$, with this continuation bound, gives a solution all the way up to $\delta$. At higher orders the tame estimate is linear in the high energy with coefficients controlled by the lower norms and the corresponding fixed higher spatial derivatives of $b,f$; thus all spatial norms remain bounded up to this endpoint. These energy bounds also apply to differences and parameter derivatives, with lower-degree forcing from already bounded lower derivatives, giving smooth parameter dependence uniformly on the common collar.

The *unweighted* $n$ equation is a scalar transport equation with bounded smooth spatial coefficients and multiplicative zero-order term. It preserves the sign of its initially nonzero data and bounds $|n|$ above and below uniformly. Uniqueness on compact subintervals identifies $p=kn$. Replacing $p$ by $kn$ now makes the $q_1,n$ right sides nonsingular and bounded in all spatial norms; this gives smooth limiting spatial data at $\delta$. Continue for $k=0$ by scalar quasilinear transport for $q_1$, then linear transport for $n$, for a common short positive width. Since $k$ is smooth and flat at $\delta$, the equations for $q_1,n$ give equality of all temporal, transverse and spatial jets there. Reconstruct $N=1/n,\ M=q_1/n,\ L=(q_1^2-k^2n^2)/n$. They give real, smooth, common-metric surface data through an open intrinsically flat terminal collar.

Integrate the Euclidean Gauss--Weingarten moving frame and position from the actual initial cut. The associated Euclidean affine connection has zero curvature by Gauss--Codazzi, including its translational component by the torsion equation. The based affine transport around a parallel circle is conjugate via radial transport to that around the initial cut. The latter is identity because it is the frame and position of an actual single-valued ruled annulus, hence the new embeddings are single-valued, with their true positions and first two jets along the seam. Perform this independently on the two ends of the same anchored body. The new strips are embedded for sufficiently short widths: their first derivatives stay uniformly close, in each boundary graph chart, to those of the true smooth continuation, by the uniform shape and metric bounds. Compactness gives finitely many such charts and positive separation for pairs outside common local charts, uniformly for the compact $t$-interval. This concerns spatial embedding only; no reach constant is assigned to the continued surfaces. The original grip remains fixed.

For intrinsic holonomy, use the coframe $(du+A\,d\sigma,\sqrt{1+u^2}\,d\sigma)/U$ on the original body. Its connection one-form is $\pm[u/\sqrt{1+u^2}]\,d\sigma$; the tangent angle of a rim relative to this frame has zero winding since its second component has constant sign. Consequently the total signed geodesic curvature at a cut has absolute value $\Lambda u/\sqrt{1+u^2}$. In Fermi coordinates the signed integral is $\pm\int b_r\,dx$ and changes by at most $\int |K|b\,dr\,dx$ on the preparatory and flattening strips. Shrink the widths so this change is $<.05$. The terminal flat connection therefore has rotational angle of absolute value between $3.9$ and $4.65$ before reduction modulo $2\pi$. Its Euclidean *intrinsic development* cannot be that of a contractible loop in a flat disk, even though the *spatial ambient frame and position* close exactly. This is why the result yields two real flat ends and keeps the global cap or return problem open.

The symmetric-hyperbolic existence result used above is T. Kato, [The Cauchy problem for quasi-linear symmetric hyperbolic systems](https://doi.org/10.1007/BF00280740), Arch. Rational Mech. Anal. 58 (1975), 181–205. All constants in the extension steps are allowed to depend on the fixed $U$, cuts, and actual initial data.
