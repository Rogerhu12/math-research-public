# R1341. Exact noncircular isometric annuli across the whole retuned middle shoulder

**Proved.** For the fixed metric of R1339, the full material annulus \(151/1000\le v\le257/500\) has a strong \(C^2\)-continuous family of exact isometric embeddings \(X_\epsilon\), \(-\epsilon_*<\epsilon<\epsilon_*\) for some \(\epsilon_*>0\). Its zero member is the rotational R1339 annulus. Every nonzero member has a noncircular planar boundary and its spatial image admits no continuous axial rotation symmetry. After reducing \(\epsilon_*\), each has \(|\kappa_i|<3.892038\) and an injective two-sided normal map on \(|t|\le.257\). The latitude interval, metric and angular period are fixed throughout. Both physical ports are free. The theorem supplies no macroscopic lower bound on \(\epsilon_*\) or matching to a full closed body.

## Frame data on the first actual boundary

Use increasing meridian arclength \(ds=A\,dv\), and translate it so that \(s=0\) at \(v=.151\) and \(s=S\) at \(v=.514\). Put \(p=r_s,\ c=\sqrt{1-p^2}\) and \(K=-r_{ss}/r\). The R1339 rational certificate gives \(r>.9,\ |p|<.6,\ c>.8\). The compact interval has \(r\in C^2\), hence \(K\) is continuous. The proof uses no sign of \(K\). Orient the baseline frame \(B=X_s,\ T=X_q/r,\ N=B\times T\). Its angular normal curvature \(\bar n\) has constant nonzero sign and magnitude \(c/r\). Its mixed normal curvature is zero, and \(\bar l=K/\bar n\).

Take a planar unit tangent
\[
 T_\epsilon(q)=(0,-\cos(q+\epsilon\sin 2q),-\sin(q+\epsilon\sin 2q)).
\]
The vectors \(T_\epsilon(q+\pi)=-T_\epsilon(q)\) give a periodic initial curve by integrating \(r(0)T_\epsilon\). Choose its additive constant to give the desired circle at \(\epsilon=0\), continuously in \(\epsilon\). Its total turn is \(2\pi\); for \(0<|\epsilon|<1/2\) its planar signed curvature has one sign and nonconstant magnitude \((1+2\epsilon\cos 2q)/r(0)\). The circular base and its frame can be aligned by a single initial rigid motion and an angular origin choice. On this curve define
\[
 B=\frac{-p(0)T_q\ \pm\sqrt{T_q\cdot T_q-p(0)^2}\ (T\times T_q)}{T_q\cdot T_q},
 \qquad N=B\times T,\qquad
 n=T_q\cdot N/r(0),\qquad m=B_q\cdot N/r(0).
\]
Choose the square-root sign giving the increasing axial baseline tangent at \(\epsilon=0\). Then \(B\) is unit, \(B\perp T\), and \(B\cdot T_q=-p(0)\). Differentiating orthonormality gives the full angular frame equations on this closed initial curve. For any prescribed *finite* complex strip about real \(q\), these data tend to their rotational counterparts uniformly on a slightly larger strip as \(\epsilon\to0\). Indeed the trigonometric expressions and their derivatives do so, the denominator tends to 1, and the square-root radicand tends to \(1-p(0)^2>0\); use the analytic branch around this number. Consequently \(n-\bar n,m\) tend to zero in the exponentially weighted absolute Fourier norm on the prescribed strip. The dot products in this continuation are bilinear.

## A fixed-width angular analyticity estimate

Write \(u=n-\bar n,\ U=(u,m)\), set \(l=(K+m^2)/(\bar n+u)\), and \(H=l-\bar l\). In this material orientation Codazzi reduces to
\[
 U_s=\frac1r\big(\partial_q m+p(H-u),\ \partial_q H-2pm\big).
\]
At every point \(ln-m^2=K\) holds by the definition of \(l\). For \(\sigma>0\) let \(\|f\|_\sigma=\sum_j e^{\sigma|j|}|\widehat f_j|\), with component norms added for vectors, and \(D_\sigma(f)=\sum_j|j|e^{\sigma|j|}|\widehat f_j|\). The convolution inequality makes this a Banach algebra and gives \(D_\sigma(fg)\le D_\sigma(f)\|g\|_\sigma+\|f\|_\sigma D_\sigma(g)\). Put \(b=\min_s|\bar n(s)|>0\) and \(\eta=\min(1,b/4)\). When \(\|U\|_\sigma\le\eta\), the Neumann series for \(1/(\bar n+u)\) is uniformly convergent and bounded by \(1/(b-\eta)\). From
\[
 H=-\frac{K u}{\bar n(\bar n+u)}+\frac{m^2}{\bar n+u}
\]
one obtains \(\|H\|_\sigma\le C\|U\|_\sigma\) and \(D_\sigma(H)\le C D_\sigma(U)\). Here and below the finite constants in these estimates can be taken uniformly on \([0,S]\) from \(b,\eta,\max|K|,\max|p|,\min r\), independently of \(\sigma\) and Fourier cutoff.

Solve the finite-dimensional ODE obtained by projecting the entire right side onto \(|j|\le J\), using projected initial \(U\). Projection is contractive for both norms. Local existence follows from the ordinary Lipschitz bound while the reciprocal exists. Differentiating the finite weighted norm with its upper right derivative yields
\[
 \frac{d^+}{ds}\|U_J\|_{\sigma(s)}
 \le(\sigma'(s)+C_1)D_{\sigma(s)}(U_J)+C_0\|U_J\|_{\sigma(s)}.
\]
Take \(\sigma_0=C_1 S+3\) and \(\sigma(s)=\sigma_0-C_1s\). The specified initial data make \(\|U(0)\|_{\sigma_0}<\eta e^{-C_0S}/2\) for all sufficiently small \(\epsilon\). Gronwall and continuation now give every projected solution on the full interval, uniformly bounded in strip width at least 3 and below \(\eta/2\). The radial length does not shrink with the perturbation.

The uniform strip margin bounds every fixed finite number of angular derivatives on a smaller strip, and the equation bounds \(\partial_s U_J\) there. Fourier tail estimates and Arzelà–Ascoli give a subsequence converging uniformly, with its angular derivatives, on a still smaller strip and the full real \(s\)-interval. The reciprocal converges there by the same lower bound. In the integral form, the projected right sides converge uniformly to the complete right side because their discarded Fourier tails tend to zero. The limit satisfies both full Codazzi equations, is \(C^1\) in \(s\), and has \(n\) bounded away from zero. This passage uses the exact full Gauss relation for the limit; finite Fourier projection need not preserve the full frame system.

For uniqueness and dependence, compare two such limits on a strip narrower by one than \(\sigma(s)\); the uniform wider bound controls the first angular derivative of either solution there. Differentiating the difference of the two fluxes writes it as a uniformly bounded multiple of \(\partial_q(U_1-U_2)\) plus a term bounded by \(C\|U_1-U_2\|\). The same derivative-loss constant \(C_1\) may be enlarged at the outset to dominate the uniformly bounded flux derivative on the whole ball. The moving-strip inequality and Gronwall bound the difference by its initial norm times a finite constant. This also proves continuous dependence in real \(C^0\) for the fields and their angular derivatives, with another fixed strip margin. In particular the limiting real data converge to the baseline as \(\epsilon\to0\). Reality and periodicity follow by projection and passage to the limit.

For the same fixed initial \(\epsilon\), this also gives a frequency refinement of the physical annulus. On the strip of width \(\sigma(s)-1/2\), the full right side at \(U_J\) is uniformly bounded by the wider estimates. On \(\sigma(s)-1\) its discarded Fourier tail is therefore \(O(e^{-J/2})\). Compare \(U_J\) with the full solution in the difference inequality, adding this tail as a forcing and the exponentially small initial projection error. Gronwall yields uniform \(O(e^{-J/2})\) convergence in that strip; angular derivatives converge on any strictly smaller strip. Reconstruct each \(X_J\) by the radial frame ODE below from the *same* exact initial closed curve and frame. Continuous dependence of this ODE and of its first two angular derivatives gives convergence to \(X\) with two material derivatives (use \(X_{J,s}=B_J,\ X_{J,ss}=l_JN_J\)). Thus these periodic physical approximations have vanishing relative Gram error under increasing angular resolution and convergent radial integration, at fixed metric, nonzero parameter and latitude interval. No finite cutoff is treated as an exactly compatible frame.

## Reconstruction and thickness

Evolve \(B_s=lN,\ T_s=mN,\ N_s=-lB-mT,\ X_s=B\) from the initial periodic frame and curve. These ODEs preserve orientation and orthonormality. The two full Codazzi equations and \(ln-m^2=K=-p_s/r\) are exactly the compatibility of this evolution with
\[
 B_q=pT+rmN,\qquad T_q=-pB+rnN,\qquad N_q=-rmB-rnT .
\]
The angular equations hold initially; their defects solve a homogeneous linear system in \(s\), so they persist. Also \(B_q=(rT)_s\), giving \(X_q=rT\) from the initial curve. The \(s\)-ODE has periodic initial data and periodic coefficients, so \(X\) and all frame fields are single-valued after one turn. These equations give all second derivatives of \(X\) as continuous functions, yielding both the exact metric \(ds^2+r^2dq^2\) and strong \(C^2\) dependence on \(\epsilon\).

The R1339 baseline has \(|\kappa_i|<3.805\) on a compact annulus and an injective normal immersion through \(|t|\le.26\). Restrict to the compact parameter domain \(|t|\le.257\). The perturbed normal maps converge in \(C^1\); full-rank local injectivity persists uniformly in small convex coordinate neighborhoods, including one-sided boundary charts. Compactness separates the remaining pairs outside a neighborhood of the diagonal. Thus normal injectivity and the stated curvature bound persist. The same proof gives embeddedness of the annulus itself. Under a connected axial rotation group each physical boundary component would be setwise invariant. A noncircular strictly convex closed planar curve cannot be invariant under such a group, so the nonzero images are nonrotational. This construction does not join either free boundary to the inherited R1330 donor.
