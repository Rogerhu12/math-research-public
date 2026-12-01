# Shooting the space meridians of the retained 66-step material sphere

The marked annulus has the single frozen $y$-dependent metric $(E,F,G)$ with SHA-256 `f2ee9b72cff68b4abdc81d1d14c60533897102b656416689d239a4ed55a194a1`. H42 returned 66 cumulative spatial updates and one registration. Its independent radial chord path constrained a material-distance difference of approximately $7.640$ by a conditional graph-path length of approximately $4.330$ at the sampled initial radius; the quadrature of the radial difference was numerical. The new search retains that complete spatial field, the H39 angular map, the endpoint planes and all existing shape coefficients.

## A position field with simultaneous meridian and angle coordinates

For the retained body $X(y,p)$ let $T=X_p/|X_p|$, let $A$ be the unit component of $X_y$ perpendicular to $T$, and let $B=T\times A$. Write $m=(E-F^2/G)^{1/2}$. For a scalar angular field $\theta(y,p)$, set
$$
 V=(F/\sqrt G)\,T+m(A\cos\theta+B\sin\theta).
$$
Then $|V|^2=E$ and $V\cdot X_p=F\,|X_p|/\sqrt{G}$. These are equations for the radial derivative while the old angular derivative is held fixed. They motivate a new space field. Only the new derivatives of a single integrated position can be used in the actual metric.

On each old material meridian choose an initial angular field $\theta_0$, its unit normal-plane derivative $e_0=-A\sin\theta_0+B\cos\theta_0$, and a smooth radial window $w$ vanishing through order two on both ends. Write
$$
 \theta=\theta_0+w\,\lambda(p)\cdot e_0,\quad
 U=(1-\chi)X_y+\chi V,\quad
 C(\lambda)=\int U\,dy-\big(X_{\rm end}-X_{\rm start}\big).
$$
The derivative of $C$ is the integral of $\chi m w\,(-A\sin\theta+B\cos\theta)\otimes e_0$. A damped three-variable solve on each angular line attempts to reduce the true vector endpoint error. The available directions can have deficient rank. Finite root errors, iterations and minimum and maximum residuals are retained. The smooth right-end correction is made even when shooting only partially succeeds.

More precisely, take the radial primitive of $U-X_y$, starting at zero, and subtract its actual terminal vector times a quintic step from zero to one. This gives a displacement vanishing at both ends of every meridian. The finite implementation uses the antiderivative of one cubic spline for this step, then an odd angular Fourier interpolation and a common clamped radial window with its first and second derivatives zero on each interface. Each resulting displacement is a single $C^2$ position field. Its mixed derivative in the actual surface comes from that field. All hard disks and the original plateaus persist. Real finite trials include these meridian fields, the retained latitude primitives, the earlier Cartesian and pose controls, and new compact Cartesian fields. The replay measures full three Gram entries, curvature, both normal-ball signs, shared time-pair chords and radial paths on the fixed material.

## The finite frozen endpoint coefficients

At a flat inner radius with $x=y-y_0$, write the ideally matching position as $(r+dx)n+\frac16x^3V+o(x^3)$, up to its constant center; $d>0$, $|n|=|t|=1$ and $t=n_p$. For the defining angular rule put $A_0=\langle n\cdot V\rangle$ and $B_0=\langle t\cdot V_p\rangle$. The untapered circumferential derivative is $D_y=d+B_0x^2/2+o(x^2)$ for $D=\sqrt G$. The uncorrected Schur speed is $d+A_0x^2/2+o(x^2)$. Its soft maximum against the existing $d+O(x^3)$ floor, with smoothing width $O(x^3)$, has leading coefficient $\max(A_0,0)$. On the smooth one-sided pieces this gives
$$
 K(x)=-\frac{B_0-\max(A_0,0)}{d^2r}\,x+o(x).
$$
Here the diagonal metric is obtained from the rotational metric by a radial shift of $p$. The expansion assumes the exact flat one-sided two-jet and differentiability of the stated remainders to the indicated order, which hold for matching polynomial/Fourier endpoint data. The original smooth flat-frequency terms have vanishing derivatives of every order there. Positive linear growth next to a true planar arc would invoke [R911](R911-a-positive-curvature-boundary-budget-on-a-planar-arc.md). Identifying the continuous material at the seam is essential.

The public operation forms the exact third derivative of the literal endpoint Bernstein coefficients as $n(n-1)(n-2)\Delta^3 c/h^3$. It adds the actual pose and polynomial column differences, includes every Fourier alias of the defining equispaced quadrature, and bounds the sine and cosine of the exact binary angle by rational remainders. It also reports separately how the stored interpolated two-jet agrees with the analytic flat two-jet used by the hard branch. A sign in this coefficient calculation by itself does not certify the continuous idealization, a finite-error obstruction, or the outcome of the independent full-shell search.
