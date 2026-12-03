# R271. Constructive full-angle C² refinement of the same exact zero-period 988d annulus

**Proved.** Keep the marked metric $g_*$, the complete material annulus $a=9/500\le r\le b=1283/5000$, the two nonconstant physical height traces of R257, and the entire outer height fixed. The remaining scalar inner translation is an unknown of the **same** problem, whose other equation is zero angular rotation defect. For this fixed problem there is an explicit terminating search for finite, periodic, globally $C^2$ embedded spatial maps $X_n$. Their exact induced metrics converge uniformly to the original metric, and $X_n$ converges in $C^2$ to the particular exact embedded isometry proved in R257. Both the radial mesh and the angular space can be required to strictly refine at each level.

The search uses rational arithmetic, finite interval enclosures of elementary functions and the original equations. It does not presuppose a convergent floating-point Newton iteration. It is an existence and effective-refinement theorem for this actual marked annulus; the exhaustive search is not asserted to be an efficient numerical solver, or to have been executed at its arbitrarily small prescribed tolerances.

The binary64 inner mean used by the 626-cell R261 trial is an approximation to the scalar unknown. This theorem does **not** freeze that approximate mean and then assert that its possibly nonzero exact period disappears. The original physical $g_*$, the domain and both prescribed nonconstant traces never change.

## 1. The fixed target and its open elliptic interval

Use the convex height sign $U=-Z$, including the one fixed physical vertical origin. Put
$$
 \mathcal P(U)=\det_g\nabla_g^2U-K_g(1-|\nabla_gU|^2),\qquad
 R(U)=E^2\mathcal P(U),\qquad E=1+w^2.
$$
Thus $R=EF$ in R243–R268. Let $\varphi_a,\varphi_b$ be the exact finite trigonometric boundary functions of R257, with the scalar inner translation separated from $\varphi_a$. Write $U_\tau$ for the strictly convex Dirichlet solution with traces
$$
 U_\tau(a,\theta)=\varphi_a(\theta)+\tau,\qquad
 U_\tau(b,\theta)=\varphi_b(\theta).
$$
All boundary words, the six physical polar controls and the original meridian are the 988d ones in R257. In particular the outer 194-word trace has SHA-256 1629f4ae88d3884f9751ff3431eaf62c49a5057445baed515899ab4ccf8b2e04.

R257, using R240's finite-regularity argument, gives an open interval of these strictly convex solutions containing a unique parameter $\tau_*$ of zero period. They belong to $C^{3,\alpha}$ for some $\alpha>0$, across the original material window joins. Their gradients are strictly below .083. Fix once and for all a rational compact parameter interval $J$ inside this existence interval, with $\tau_*$ in its interior and strict opposite period signs at its endpoints. Such a $J$ is supplied by the strict R257 comparisons. For example one can enlarge the fine certified interval about its exact dyadic trial mean, while staying within the already established open existence interval. No later search changes $J$ or the underlying problem.

For a spacelike convex field set
$$
 s=U_r,\quad t=U_\theta/r,\quad D=1-s^2/E-t^2,\qquad
 \Omega(U)=\frac{1+s t_\theta/(1-t^2)}{\sqrt{ED}}.
$$
For an exact solution, flatness of $g-dU^2$ makes
$\sigma(U)=\langle\Omega(U)(r,\cdot)\rangle-1$ independent of $r$.
On a boundary of fixed height trace,
$$
 \frac{\partial\Omega}{\partial s}
   =\frac{s+Et_\theta}{(ED)^{3/2}}>0,
$$
since the numerator is $rE$ times the positive tangential covariant Hessian entry. The maximum principle and the outer Hopf lemma give
$$
 \tau_-<\tau_+\quad\Longrightarrow\quad
 U_{\tau_-}<U_{\tau_+}\ \text{inside},\qquad
 \sigma(U_{\tau_-})>\sigma(U_{\tau_+}).
$$
Comparison is on the positive-Hessian, spacelike branch. Integrating the linearization of
$\log\det_g\nabla^2U-\log K_g-\log D$ along a segment in that branch gives a uniformly elliptic equation without a zeroth-order term, which justifies the comparison used below.

## 2. Finite certificates with no unknown exact function in their acceptance test

Use nested rational subdivisions of the original radial material cells. A trial is a finite sum of $\cos(2k\theta)$ with rational, piecewise-quintic radial coefficients. Shared endpoint value, first derivative and second derivative make it globally $C^2$. Its piecewise derivatives through order three have a finite bound; jumps of the third derivative are permitted. At either physical end the prescribed nonconstant trigonometric trace is imposed symbolically, without sampling it back from a grid. The outer constant is also exact. The inner constant of a trial $W$ is a rational number $\tau_W$.

At level $n\ge1$, set
$$
 \rho_n=2^{-n-60}.
$$
Enumerate finite rational packets consisting of $W$, a rational number $B\ge1$, two parameters $\tau_-<\tau_+$ in $J$, and four auxiliary fields $A_-,A_+,L,H$ in such finite spaces. All fields retain the original even and $\pi$-periodic symmetries. Accept only a packet with certificates of the following strict inequalities and exact boundary identities.

1. All five fields are spacelike and have positive covariant Hessian. For $W$, certify $|\nabla_gW|<.083$, $\|W\|_{W^{3,\infty}}<B$, and
$$
 \|R(W)\|_\infty<\frac{\rho_n}{1+B},\qquad
 \|\partial_\theta R(W)\|_\infty<\rho_n,\qquad
 |\langle\Omega(W)(a)\rangle-1|<\rho_n .
$$
The $W^{3,\infty}$ norm here is the maximum of all coordinate derivatives of orders at most three, cell by cell, in the fixed $(r,\theta)$ cylinder.

2. The two period witnesses have the exact Dirichlet traces belonging to $\tau_-$ and $\tau_+$, respectively, and satisfy
$$
 \mathcal P(A_-)<0,\quad
 \langle\Omega(A_-)(b)\rangle-1>0,\qquad
 \mathcal P(A_+)>0,\quad
 \langle\Omega(A_+)(b)\rangle-1<0 .
$$
Require $\tau_-<\tau_W<\tau_+$.

3. The height barriers satisfy $\mathcal P(L)>0$, $\mathcal P(H)<0$. On $r=a$ their heights lie, respectively, below $\varphi_a+\tau_-$ and above $\varphi_a+\tau_+$; on $r=b$ they lie below and above $\varphi_b$. Finally certify throughout the annulus
$$
 L<W<H,\qquad
 (1+B)^2\|H-L\|_\infty<2^{-3n}.
$$

These tests refer only to finitely specified fields and the original coefficients. At any level require the radial mesh to contain the preceding mesh and at least one bisection of each preceding cell, and require its angular cutoff to exceed the preceding one. Larger finite spaces are allowed in the search.

The signs in item 2 are deliberate. Comparison gives $A_-\ge U_{\tau_-}$, so at the outer boundary $A_{-,r}\le U_{\tau_-,r}$. The positive slope derivative of $\Omega$ yields $\sigma(U_{\tau_-})>0$. Similarly $A_+\le U_{\tau_+}$ gives $\sigma(U_{\tau_+})<0$. Therefore
$$
 \tau_-<\tau_*<\tau_+.
$$
Item 3 and comparison then imply
$$
 L<U_{\tau_*}<H,\qquad
 \|W-U_{\tau_*}\|_\infty
 <\varepsilon_n:=\frac{2^{-3n}}{(1+B)^2}.
$$
Thus the acceptance rule really encloses the fixed true solution. A tiny residual alone is not the acceptance criterion.

## 3. Why each search terminates

For clarity, this is a concrete countable search: order all rational packet encodings, finite material/angular box partitions and arithmetic precisions by total encoding length. Check each finite encoding in that order. There is no potentially endless attempt to decide a zero inequality on one bad packet.

After multiplication by the positive known factors $r$ and $E$, all derivative, convexity and $R,\partial_\theta R$ tests are inequalities between finite signed radial/trigonometric polynomials, on cells containing no original metric join. Rational Bernstein conversion and successively refined rational interval enclosures for the material circle certify any strict inequality with positive margin. Boundary identities are exact coefficient identities. Bounds for $\Omega$ and its mean use positive lower bounds for $D,1-t^2$, integer square-root enclosures and interval quadrature. They converge as the boxes and precision are refined. Accordingly every strictly valid finite packet has some finite certificate in this enumeration.

Here is the density and strictness argument establishing that a valid packet exists for every level, even after the requested mesh and frequency refinements. On a fixed annulus, angular trigonometric approximation followed by quintic Hermite interpolation on a sufficiently fine nested radial mesh approximates any $C^{3,\alpha}$ function in $C^2$, and its piecewise derivatives through order three in the uniform norm. Approximate the finitely many jets by rationals with sufficiently high precision. Prescribed trigonometric boundary traces are retained exactly; rational inner constants may approach their actual values. This also preserves positive Hessian and the strict spacelike/gradient margins.

Choose $\tau_-<\tau_*<\tau_+$ as close as required. By strict monotonicity, the exact solutions there have strictly positive and strictly negative periods. They admit arbitrarily small strict super- and subsolution perturbations with the same boundary heights. One direct justification avoids an additional nonlinear existence theorem. The derivative of $\mathcal P$ at either solution has the form
$$
 \mathcal L\psi=A^{rr}\psi''+b^r\psi'
$$
on radial test functions, with $A^{rr}>0$ and bounded coefficients. Choose $C>\sup |b^r|/A^{rr}$. On the centered radial interval take the negative function, zero at both ends, whose derivative is
$$
 \psi'(r)=
 \operatorname{sign}(r-m)\frac{e^{C|r-m|}-1}{C},
 \qquad m=(a+b)/2.
$$
It has $\psi''-C|\psi'|=1$, hence $\mathcal L\psi>0$. It is $C^2$, piecewise smooth, and can be smoothed and approximated while retaining the strict inequality and zero end values. Sufficiently small positive and negative multiples of this perturbation provide strict sub- and supersolutions. Their boundary period signs are unchanged. Rational approximation, with the exact rational boundary traces at $\tau_\pm$, produces $A_-$ and $A_+$ of item 2.

To obtain the full height barriers, one may use the same small strict perturbations at $U_{\tau_*}$, with additional constant translations. Constants do not alter $\mathcal P$, convexity, gradients or periods. Choose these translations to put the entire lower and upper fields strictly below and above a sufficiently close trial $W$, and to cover the two small parameter excursions $\tau_\pm-\tau_*$ on the boundary. Their total height separation can be made arbitrarily small.

Finally choose an integer $B$ larger than a fixed bound for the $C^3$ norms of these approximations to $U_{\tau_*}$. With this $B$ held fixed while improving the approximations, all three residual/period quantities of item 1 tend to zero and the barrier separation tends to zero. Thus the coupled tolerance involving $(1+B)^2$ is attainable. This argument establishes finite termination at every requested level; it does not assume a known numerical bound for the true $C^3$ norm.

## 4. Genuine C² convergence of the heights

Let $C_*<\infty$ bound the $C^3$ norm of $U_{\tau_*}$. For a $C^2$, piecewise $C^3$ function $f$ on the fixed cylinder, elementary one-sided second differences near the boundary and centered differences in the interior give
$$
 \|D^2f\|_\infty
 \le C_{\mathcal A}
 \left(\|f\|_\infty+
       \|f\|_\infty^{1/3}\|f\|_{W^{3,\infty}}^{2/3}\right).
$$
For example a second difference with step $h$ bounds a pure second derivative by $4\|f\|_\infty/h^2+2h\|D^3f\|_\infty$. Choosing $h$ proportional to the cube root of their ratio gives the displayed inequality. Mixed derivatives follow by polarization; periodic angular charts and inward radial differences keep its constant fixed. A common $C^2$ jet at every radial join makes the piecewise third-derivative bound a genuine $W^{3,\infty}$ bound, with no measure-valued jump term.

Apply this to $f=W-U_{\tau_*}$. With the actual accepted $B$,
$$
 \varepsilon_n^{1/3}(B+C_*)^{2/3}
 \le 2^{-n}\max(1,C_*)^{2/3}.
$$
It follows that $W_n\to U_{\tau_*}$ in $C^2$, including both boundary jets. The first derivatives and heights obey the same conclusion. This is why the height tolerance is tied to the trial's full third-derivative bound: an arbitrarily oscillatory small-height approximation alone would not suffice. The scalar inner outputs $\tau_{W_n}$ converge to the one fixed $\tau_*$.

## 5. Full spatial maps and their actual metrics

Restore $Z_n=-W_n$ and the same physical vertical origin. Apply the exact radial development of R261, not a replacement metric or a rescaled circumference. In its notation,
$$
 Z_{n,r}=s,\quad Z_{n,\theta}/r=t,\quad
 L=r\sqrt{1-t^2},\quad
 A=-st/\sqrt{1-t^2},\quad B_h=\sqrt{ED}/\sqrt{1-t^2},
$$
and use
$$
 \gamma_r=c=(A\Omega-(B_h)_\theta)/L,\qquad
 Y_r=A T+B_h N.
$$
The inner initial angle subtracts the scalar mean of $\Omega(a)$, exactly as in R261, and its horizontal curve is centered by the same antipodal prescription. Consequently every finite $X_n=(Y_n,Z_n)$ is exactly periodic in the material angle. The $\pi$-symmetry makes the horizontal half-period antipodal. The defining integrals are of specified computable functions; interval quadrature can evaluate any point or finite mesh to any requested accuracy without changing the definition.

Put $v=\gamma_\theta-\Omega$ and $e=Y_\theta-LT$. The original curvature and torsion identities are
$$
 v_r=c_\theta-\Omega_r,\qquad
 |v_r|=\frac{r|R(W_n)|}{(ED)^{3/2}},\qquad
 e_r=v(B_hT-AN),\qquad e(a)=0.
$$
The actual radial Gram entry is exactly $E$. Since $1\le E<1.005$, $|\nabla Z_n|<.083$, and $|v(a)|<\rho_n$, the complete annulus satisfies
$$
 \|v\|_\infty<1.034\rho_n,\qquad
 \sup\frac{|e|}{r}<13.75\rho_n,\qquad
 \|g^{-1/2}(X_n^*g_{\mathbb R^3}-g)g^{-1/2}\|_\infty<50\rho_n.
$$
Indeed $1.011(b^2-a^2)/2<.034$ and
$1.003(b-a)(1.034)/a<13.75$; R261's spectral estimate is $3x+x^2$ with $x=\sup|e|/r$. These are full-domain bounds for the exact finite spatial definition, not bounds only at collocation points. They decrease to zero under the stated fixed problem.

The finite maps are embedded by R261's proof: positive convex angular Hessian, the same gradient bound, exact antipodal symmetry, and these much smaller $v,e$ bounds give positive horizontal polar-angle derivative and positive horizontal Jacobian. At fixed horizontal polar angle the horizontal radius increases with the material radius. This proves injectivity of the whole annulus.

There is also actual spatial $C^2$ convergence. The height convergence controls $L,A,B_h,c$ and the required first derivatives of $L,A,B_h$. Thus $\gamma_n,Y_n,Y_{n,r},Y_{n,rr}$ converge. The uniform bound for $v$ gives $\gamma_{n,\theta}\to\Omega_*$ and $Y_{n,r\theta}$ converges. For the last component differentiate the curvature identity in $\theta$:
$$
 |(v_\theta)_r|
 \le C_{\mathcal A}\bigl(|R_\theta|+(1+B)|R|\bigr)
 \le C_{\mathcal A}'\rho_n.
$$
Here derivatives of $ED$ use only height derivatives of order at most two and the fixed coefficients, and the denominator is uniformly positive. The initial $v(a)$ is constant in $\theta$. The angular first derivatives of $B_hT-AN$ are uniformly bounded by the already proved height $C^2$ convergence and by $\gamma_\theta=\Omega+v$. Differentiating $e_r$ now gives $e_\theta\to0$. Therefore
$$
 Y_{\theta\theta}
   =L_\theta T+L\gamma_\theta JT+e_\theta
$$
converges too. No third radial derivative at a join is used in the spatial $C^2$ conclusion. The limit is exactly the R257 isometry, in its one fixed center, phase and vertical placement.

Uniform convergence to zero of the actual metric errors, with explicit decreasing certified upper bounds, is the assertion here. If a genuine strict comparison with a particular nonexact finite level is desired, its continuous nonzero Gram error has a positive lower bound at some rational material point. Enumerating points and interval quadrature finds such a witness; the next search can require $50\rho_n$ to be below that witness. Thus a strictly decreasing subsequence of actual errors is obtained whenever the preceding level is not already exact. This does not substitute an upper-bound comparison for a lower bound on an earlier actual map.

## 6. The neighboring spatial seams are not removed

R257 proves for this same exact target
$$
 7.6336\,10^{-8}
 <\|Z_{*,r}(b)-s_{\rm rim}\|_\infty
 <7.7497\,10^{-8}.
$$
The $C^2$ convergence above preserves this nonzero limiting outer slope discrepancy. Consequently this theorem cannot close the whole cap merely by refining its fixed Dirichlet problem. The R261/R263 and inner-core interfaces still need their own actual spatial joins, or a jointly solved new common curve. No statement about a complete closed surface, its reach, or the full time family is inferred from this annular result.

[Exact same zero-period annulus and true slopes](R257-exact-988d-annulus-and-signed-physical-slope-feedback.md) · [Finite-regularity existence and period monotonicity](R240-an-exact-positive-Darboux-annulus-with-two-physical-angular-traces.md) · [Exact finite spatial development and full Gram bound](R261-spatial-annular-refinement-from-the-original-Darboux-residual.md) · [Covariant spatial second derivatives](R268-support-and-covariant-curvature-of-the-marked-positive-annulus.md)
