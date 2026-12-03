# R350. Simultaneous exact second/fourth cancellation with a thick turn and a global half-disk normal tube

**Theorem.** The two true terminal height rows in the oscillatory-annulus construction can be canceled simultaneously while the turn has meridian width \(0.4R\), where \(R\) is its physical reference trigger radius. The entire exactly isometric embedded disk obeys
\[
 D_{\rm half}<3R,\qquad |\kappa_i|<5/R,\qquad
 B(X(p)\pm .14R\,N_p,.14R)\cap X(M)=\varnothing
\]
for every \(p\), including its boundary (open balls). The projected terminal support has a nonzero second harmonic of order \(|q|\), and all the remaining nonconstant height is \(O(q^3)\) in \(C^2\). This is still a half disk with an unproved higher-mode and macroscopic-stroke condition. The all-pairs normal balls above concern its actual geometry.

The complete proof uses [R346](R346-fixed-width-geodesic-shoulder-and-normal-ball-margin-for-an-exact-polar-disk.md) for the true wide angular strip and finite-shoulder evolution, and [R348](R348-exact-planar-outer-shoulder-and-its-single-mixed-trace-matching-equation.md) for the meaning of the complete remaining seam.

## A. Exact Gram identities and the finite node lemma

### A.1. The exact second-order radial equations

For a radial reference \(X_0=(a e_r,z)\), use \(r=a\) wherever \(a\) increases, denote \(w=dz/dr\), and take the nonconstant first-order material displacement in the cylindrical frame to be
\((U\cos2\theta,-U\sin2\theta/2,f\cos2\theta)\).
The Gram equations give \(U'=-wf'\), \(3U=rwf'-4wf\), and \((wf')'=4w'f/r\). At order \(q^2\) (Taylor coefficient without factorial), write the fourth harmonic as \((U_4\cos4\theta,V_4\sin4\theta,g\cos4\theta)\). A first-order radial displacement independent of angle, if present, contributes no fourth harmonic. Write
\[
 P=-3U'^2/16-f'^2/4,\qquad B=9U^2/16+f^2,\qquad
 S=-15UU'/8-2ff'-2B/r .
\]
The three Gram rows, including the squares of the first-order variation, give
\[
 U'_4+wg'=P,\qquad U_4+4V_4=B/r,\qquad
 rU'_4=-15U_4-16wg+S .
\]
For example \(\partial_\theta X_1=(-3U\sin2\theta/2,0,-2f\sin2\theta)\) in the cylindrical frame. The fourth cosine of its squared norm equals \(-9U^2/8-2f^2\); the fourth sine of \(X_{1r}\cdot X_{1\theta}\) equals \(-3UU'/4-ff'\). These recover the angular and mixed equations above after differentiating \(B/r\). Eliminating \(U_4\) gives
\[
 (wg')'-16w'g/r=\mathcal R/r,\qquad
 \mathcal R=16P+rP'-S'.
\]
In terms of \(v=f'\), the expanded forcing is
\[
 \mathcal R=-2(1+w^2)(f/r-v)^2+
 w'\big[10f^2w/r+8f^2/(rw)-4fvw-4fv/w+rv^2/(2w)\big].
\]
In particular for \(w=cr\) it factors as \(-(4w^2+3)((rv)^2-4f^2)/(2r^2)\) and vanishes on either pure \(r^{\pm2}\) reference seed. For constant \(w=W\) and \(f=F+Gr\) the actual fourth coefficient equals \(C+Dr-(1+W^2)F^2/(Wr)\). These identities use only exact Gram coefficients for an invariant metric; the rotational second-order change of the metric has no fourth component.

### A.2. An oscillatory annulus with a slower forced fourth response

Cut the actual Hu disk in its right positive cone. Insert a short fixed smooth family of meridians agreeing with that cone on the entering germ and agreeing with \(w=w_1(p)r^p\) on an open outgoing germ. Normalize the latter's starting radius to 1. One can interpolate the logarithmic slope \(d\log w/d\log r\) from 1 to \(p\) by a fixed smooth cutoff, which gives \(w_1(p)>0\). Let \(p\) vary in \(J=[-.30,-.18]\). The transition has positive slope \(w>0\) throughout, while \(w'\) may change sign. The finite prescribed-strip Gauss–Codazzi continuation of the fixed-turn construction gives true small-\(q\) solutions through this fixed transition uniformly over \(J\), with uniform smooth expansions. Only this fixed entering transition needs a preselected wide angular strip from the Hu cone. Neither the length of the negative annulus nor its fourth-order input is chosen before choosing the Hu data.

On the exact power-law portion put \(x=\log r,\ h=(1-p)/2,\ \omega_j=(-j^2p-h^2)^{1/2}\). All \(\omega_2,\omega_4\) are strictly positive on \(J\). The nonzero first-order solution and its \(\log r\) derivative are
\[
 f=K e^{hx} A,\qquad f_x=K e^{hx} V,\qquad
 A=\sin(\omega_2 x+\phi),\quad V=hA+\omega_2\cos(\omega_2 x+\phi),
\]
where \(K(p)>0,\phi(p)\) are continuous with a continuous lifted phase on \(J\). The incoming pair cannot be zero by linear ODE uniqueness and the nonzero Hu kernel trace. For fourth height the radial equation becomes
\[
 g_{xx}+(p-1)g_x-16pg=r\mathcal R/w .
\]
The right side is exactly the sum of two trigonometric polynomials of frequencies \(0,2\omega_2\): the first has prefactor \(K^2 e^{-2px}/w_1\), the other \(K^2 w_1\) and no exponential. For the first summand the polynomial is
\[
 F(A,V)=-2(A-V)^2+p(8A^2-4AV+V^2/2).
\]
This follows by separating the expanded \(\mathcal R\) into its \(1\) and \(w^2\) parts and using \(2h=1-p\). Since \(0<-2p<h\) on \(J\), neither driven exponent meets the homogeneous roots \(h\pm i\omega_4\). There are accordingly unique particular solutions of these same two trigonometric-exponential forms, and the homogeneous residual is \(e^{hx}(B_4(p)\cos\omega_4x+C_4(p)\sin\omega_4x)\). All coefficients are continuous in \(p\).

At a first-order second-mode node \(\omega_2 x+\phi=n\pi\), the coefficient of \(K^2 e^{-2px}/w_1\) in the first particular solution equals
\[
 G(p)=-{(p^2+14p+1)(11p^2-154p-37)\over16(p-7)(33p^2+22p+5)} .
\]
For an explicit algebra check put \(\omega=\omega_2,\ \alpha=-2p,\ b=-3p-1,\ c=2p(p-7)\). The unknown periodic factor \(Y\) obeys \(Y''+bY'+cY=F\). If \(F=F_0+F_c\cos(2\omega x+2\phi)+F_s\sin(2\omega x+2\phi)\), its value at the node is
\[
 F_0/c+{(c-4\omega^2)F_c-2\omega b F_s\over(c-4\omega^2)^2+4\omega^2 b^2}.
\]
Here write \(F=A_s\sin^2+A_c\cos^2+A_{sc}\sin\cos\), with
\(A_s=-2(1-h)^2+p(8-4h+h^2/2),\
 A_c=(-2+p/2)\omega^2,\
 A_{sc}=\omega[4(1-h)+p(-4+h)]\).
Substitute \(F_0=(A_s+A_c)/2,\ F_c=(A_c-A_s)/2,\ F_s=A_{sc}/2,\ \omega^2=-4p-h^2\) to obtain \(G\).

There are one sufficiently large integer \(n\) and two parameters \(p_-<p_+\) for which the *full* \(g\) takes opposite strict signs at the simple \(f=0\) nodes \(x_n(p)=(n\pi-\phi(p))/\omega_2(p)\). To prove this, first suppose the homogeneous amplitude is nonzero at some \(p\). Choose a closed subinterval where it is bounded away from zero and its phase is continuous. The continuous node phase \(\omega_4 x_n+\psi\) sweeps intervals of length tending to infinity, because \(\omega_4/\omega_2\) is strictly monotone on \(J\). Indeed its square is \((16-k)/(4-k)\) with \(k=(1-p)^2/(-4p)\), strictly monotone there. Pick two parameters whose fourth cosines are \(+1,-1\). Uniformly on this subinterval the forced terms have size \(o(e^{hx_n})\) as \(n\) grows. In the remaining case \(B_4=C_4=0\) everywhere on \(J\). Then \(G(-.30)<-.19\), \(G(-.18)>.05\), \(K^2/w_1>0\) uniformly, and the other particular solution is bounded; the leading \(e^{-2px_n}\) is unbounded at both ends. This proves the sign assertion without any assumption on the incoming true fourth-order data. Fix these parameters and \(n\); all subsequent radii are finite.

### A.3. Proper nonlinear evolution through this finite but possibly long strip

On the open power-law section the rotational radial reference has \(a''>0\) and \(c=\sin\beta>0\) in meridian arclength. The nonlinear Gauss–Codazzi principal matrix in \((c,m)\) has distinct real eigenvalues \((m\pm\sqrt{aa''})/(ac)\). On the compact range through all the nodes and a small margin, the radial eigenvalues are separated by a positive number; all constants may depend on that fixed range. The initial actual nonradial data from the transition have a fixed positive angular analytic strip and \(O(q)\) perturbation there. There is no circular requirement to start with a strip growing with the possibly large \(n\). To verify this, diagonally conjugate the reference principal matrix by a real smoothly varying, angular-independent invertible matrix on the compact interval. In the resulting variables for the difference from the radial state the system reads
\[
 W_s=\Lambda(s) W_\theta+B(s)W+A_1(s,W)W_\theta+C_2(s,W).
\]
Here \(\Lambda\) is real diagonal, \(A_1=O(W)\) and \(C_2=O(W^2)\) in each periodic Fourier algebra. The term \(ij\Lambda W_j\) makes zero contribution to the upper derivative of the sum of component absolute values at mode \(j\). The norm on a decreasing strip therefore has loss bounded by \((\rho'+C\|W\|_\rho)\||\partial_\theta|W\|_\rho\), plus \(C\|W\|_\rho\). Choose \(-\rho'>0\) small enough to spend only half the input strip on the whole finite range, then \(q\) small enough for Gronwall to absorb the loss. The Fourier projection limit, uniqueness and finite smooth expansions in smaller strips follow as in the finite-width proof; Taylor to third order needs just a finite further reserve. Equivalently the negative region is strictly hyperbolic, with small perturbation on this already fixed time interval. The actual profiles are then \(C^2\)-close to the radial embedded graph over the entire compact disk. The initial expansion has only mode two at order one, and no mode above four at order two, by Hu §10.3, Proposition 4.2, rotation-equivariance and the quadratic Gram rows. These finite-order frequency properties persist through all collars.


The strict node signs give a compact rectangle by writing $x=x_n(p)+y$ and choosing a sufficiently small fixed $|y|\le\delta$: the first-mode signs on the horizontal faces and the fourth-coefficient signs on the vertical faces are strictly opposite. Part B applies this coefficient lemma to $g_-$ before choosing the scale.

## B. A fixed thick turn with full geometry

### B.1. Choose the oscillation length *before* shrinking the whole reference slope

Among Hu's scaled input profiles use \(w_\lambda=\lambda w_*\), with the controls and kernel normalized as in new-mechanism/R520. In a common radial chart the first-order height coefficient \(f\) is independent of \(\lambda\). The order-two height-four coefficient on the complete original Hu annulus has the exact decomposition
\[
 g_\lambda=\lambda^{-1}g_-+\lambda g_+ .
\]
Indeed the radial operator on the fourth angular coefficient is \(\lambda L_{4,w_*}\). In the expanded forcing of Part A, substitution \(w=\lambda w_*\) separates it into \(R_-+\lambda^2R_+\) since \(w'/w\) is unchanged. The order-two variation in the true profile \(w_q\) is rotational and therefore contributes no fourth Fourier component. The two true scaled-branch coefficients at, for example, \(\lambda=1,2\) can be linearly combined to define \(g_-,g_+\) without assuming any new inhomogeneous solvability at singular endpoints. For every other \(\lambda>0\) the difference solves the homogeneous fourth equation with the same admissible end conditions. Proposition 4.2 gives its vanishing. The fourth coefficients from the smooth branch belong to the required endpoint space because they are derivatives in \(q\) of Hu's branch in its stated weighted topology. The same decomposition propagates across the fixed taper into the power-law annulus by the radial ODE and uniqueness. Here the unscaled interpolation and \(w_1(p)>0\) are fixed once and for all.

Apply the original oscillatory dichotomy to \(g_-\) alone. Its forcing on the negative power annulus is precisely the \(K^2e^{-2px}/w_1\) part in Part A. Its homogeneous coefficient is arbitrary. If it is nonzero somewhere then the monotone phase ratio yields both signs, and if it vanishes identically the explicit \(G(-.30)<-.19<G(-.18)\), with \(G(-.18)>.05\), yields both signs. Fix the resulting finite node number \(n\), compact parameter box \((p,y)\) with \(x=x_n(p)+y\), and trigger-radius range \(R=e^x\). On the horizontal faces the unscaled \(f\) has strict opposite signs and on the vertical faces \(g_-\) has strict opposite signs. These are now fixed data independent of the subsequent \(\lambda\). The entire inner cap and negative annulus before the trigger have reference graph slope and spatial Hessian \(O(\lambda)\) in these fixed coordinates; even after normalization by any \(R\) in the chosen finite range this estimate tends to zero.

### B.2. Uniform angular-strip budget for a finite-width terminal bend

Use the terminal normalized meridian coordinate \(y=s/R\in[0,d]\), \(d=.4\), resetting the letter \(y\) on the terminal meridian. Its starting radius is \(a(0)=R\), \(\beta_i=\arctan(\lambda w_1(p)R^p)>0\), and required entering derivative is
\(v_i=R\beta_s(0)=p w(1+w^2)^{-3/2}=O(\beta_i)\), negative. Set \(\ell=\beta_i\) for sufficiently small \(\lambda\), and let \(\chi\) be a fixed smooth nondecreasing cutoff from 0 to 1 on \([0,1]\), equal to 1 thereafter. Define
\[
 \beta_y=v_i+(k-v_i)\chi(y/\ell),\qquad
 \beta(0)=\beta_i,\qquad \beta(d)=\pi/2 .
\]
The last equality determines \(k\to(\pi/2)/.4<4\) uniformly. Put \(a_s=\cos\beta\) and \(z_s=\sin\beta\). The initial value of \(a''\) matches the power-law profile and the final parallel is intrinsically geodesic. For sufficiently small \(\lambda\), \(a/R\in[1,1.4]\), \(|\beta_y|<4.2\), and there is a uniform absolute \(c_*>0\) such that
\[
 \sin\beta(y)\ge c_*(\beta_i+y),\quad
 \sin\beta(t)\le C\sin\beta(y)\quad(0\le t\le y\le d).
\]
Indeed on the first interval of length \(\beta_i\) the angle falls by at most \(O(\beta_i^2)\), and on the remainder it increases at slope \(k\). These bounds are uniform for every sufficiently small initial angle and every \(p\in[-.30,-.18]\), independent of the as-yet-unspecified oscillation length.

The loss of analytic angular strip on this shoulder is uniformly bounded in \(n,\lambda\). In the arclength Gauss–Codazzi evolution for \((c-\sin\beta,m)\) conjugate by the diagonal weight \((1,\sqrt{\sin\beta})\), multiplying \(m\) by \(\sqrt{\sin\beta}\). The two nonzero entries of the radial derivative matrix in the normalized clock are then \(R/(a\sqrt{\sin\beta})\) and \(-\beta_y/\sqrt{\sin\beta}\). Its absolute matrix norm has integral at most
\[
 C\int_0^{.4}(\beta_i+y)^{-1/2}\,dy\le C'
\]
with an absolute \(C'\). Differentiating the weight in time only gives a zeroth-order coefficient; its finite norm bound can depend on fixed \(\lambda,n\). For small perturbations the nonlinear principal matrix differs from the reference by at most one in the Fourier algebra norm, for fixed \(\lambda,n\) as \(q\to0\). The decreasing-strip Wiener estimate from R346 thus spends at most \(C'+2\) angular width. On the fixed entrance from the right Hu cone to the negative power interval, the unweighted radial matrix entries \(1/a,\ -\beta_s/\sin\beta\) have fixed bounds independent of \(\lambda\), since the latter equals \(-w'/[w(1+w^2)]\). The same perturbation argument applies there. On the strictly negative piece the real diagonalized reference spends arbitrarily little strip, as previously proved, however long that fixed interval is. Thus one can choose a priori an input Hu cone of sufficient angular width for all these operations **before** calculating \(g_-\), \(n\) and the small \(\lambda\). The relative-length interpolation at the entrance can be fixed at a chosen normalized unit scale before deciding the Hu log buffer, just as in R346. Time smoothness of these cutoffs suffices for the Fourier evolution; no holomorphic time cutoff is used. Fourier Galerkin estimates on smaller remaining strips give true exact solutions throughout, uniformly on the compact parameter box at fixed \(n,\lambda\), with \(C^3\) Taylor control in \(q\). Smallness thresholds for \(q\) need not be uniform in \(\lambda,n\).

### B.3. The two side-sign tests survive the macroscopic shoulder

For any Fourier harmonic \(j\ge2\), the homogeneous first-variation system in the terminal clock is
\[
 U_y=-(j^2-1){R\over a}\cos\beta\,U-j^2{R\over a}\sin\beta\,f,\qquad
 f_y=-{\cos\beta\over\sin\beta}U_y .
\]
Let \(A_j\) denote the outgoing \(f\) from initial data \((U_i,f_i)=(0,1)\). Uniformly \(1\le A_j\le C_j\) for \(j=2,4\) and small \(\lambda\). More generally
\[
 f_E=A_j f_i+O_j((1+|\log\beta_i|)|U_i|).
\]
To verify the upper bounds, integrate the first scalar equation with its bounded decaying integrating factor. One obtains
\(|U(y)|\le |U_i|+C\int_0^y\sin\beta(t)|f(t)|\,dt\).
In the second row the coefficients of \(U,f\) are bounded by \(C/\sin\beta,C\), respectively. The double-integral contribution in its integrated inequality is bounded by \(C\int_0^y |f(t)|\,dt\) since \(\sin\beta(t)/\sin\beta(y')\le C\) for \(t\le y'\). Also \(\int dy/\sin\beta=O(1+|\log\beta_i|)\). Apply Gronwall. For \(A_j\)'s lower bound, initially \(wf_r=j^2 w/R>0\) by the mixed Gram equation. During the sole initial decreasing part \(w\) loses at most \(O(\beta_i^2)\); there \(r\) stays comparable to \(R\) and \(|f|\le C_j\) by the just-proved bound. Thus the identity \((wf_r)'=j^2w'f/r\) keeps \(wf_r>0\). Thereafter \(w\) is increasing, so \(f\) remains positive and nondecreasing, including its regular terminal limit. This proves \(A_j\ge1\).

For first-order mode two the actual incoming \(U_i=O(\lambda)\) on the fixed parameter box by \(3U_i=rw f_r-4wf\). All constants below may depend on that box. Its outgoing first-order height is \(A_2 f_i+O(\lambda(1+|\log\lambda|))\). Its value and both \(U_y,f_y\) are bounded independently as \(\lambda\downarrow0\): use the integral bound on \(U\), the ratio of earlier to later \(\sin\beta\), and \(|U_i|/\sin\beta\le C\). Thus the entire first-order inhomogeneous quadratic forcing of the arclength fourth Gram rows is bounded in the normalized coordinates independent of \(\lambda\). Explicitly,
\[
 aU_{4,s}=-15a'U_4-16z'g+S_s,\qquad
 a'U_{4,s}+z'g_s=P_s,
\quad S_s=-15UU_s/8-2ff_s-2(a'/a)B,\quad
 P_s=-3U_s^2/16-f_s^2/4 .
\]
Here the subscript on \(S_s,P_s\) names their arclength versions, not derivatives of the radial expressions. The first inhomogeneous row is accordingly bounded and the second after elimination is \(O(1/\sin\beta)\). The same integrated estimate just proved bounds their total effect on \(g_E\) by \(O(1+|\log\lambda|)\). Furthermore the incoming \(U_{4,i}\) is bounded since
\(15U_{4,i}=rw g'_i-16wg_i+S-rP\), with \(g_i,g'_i=O(1/\lambda)\). Hence
\[
 g_E=A_4\big(\lambda^{-1}g_-(R)+\lambda g_+(R)\big)
          +O(1+|\log\lambda|).
\]
The horizontal and vertical face signs therefore survive uniformly for all sufficiently small \(\lambda\). Fix one such value. At fixed \(\lambda,n\) the *actual* terminal Fourier coefficients divided by \(q\) and \(q^2\) converge uniformly to these first/second coefficients (there is no fourth mode at first order). At small nonzero \(q\), Poincaré–Miranda on the same compact box gives simultaneous true \(F_2=F_4=0\). The only higher-frequency height through order two is mode four by Hu §10.3 and rotation-equivariance, so the full remainder after projecting off modes \(0,2,4\) is \(O(q^3)\) in \(C^2\) on the fixed true band. Noncircularity is stable without a limiting lower bound in \(\lambda\): for the now fixed meridians, the \((U,f)\) fundamental matrix and its inverse are bounded on the compact box and the incoming pair never vanishes. Consequently at a true zero, \(f_E=O(q)\) forces \(|U_E|\ge c_{\lambda,n}>0\). This gives the nonzero horizontal second support coefficient of order \(|q|\).

### B.4. Global normal balls on the actual full half

Normalize each candidate by its own trigger radius \(R\). A comparison convex closed body is obtained from a flat unit disk followed by the same width-\(.4\) turn with \(\bar\beta(0)=0,\ \bar\beta_y=\bar k\chi(y/\ell),\ \bar\beta(.4)=\pi/2\), then reflection in its planar geodesic. The two radial half meridians have angle and angle derivative \(O(\lambda)\) apart, since \(v_i=O(\lambda)\), \(k-\bar k=O(\lambda)\); the positive \(\ell\) is the same. The true radial reference core before the turn tends to a horizontal flat disk in \(C^2\), uniformly after these normalizations since \(n\) and its trigger box were fixed before \(\lambda\). Reparametrize the \(O(\lambda^2)\) total meridional-length difference before the turn in a preceding positive-width collar, preserving the arclength clock across its joins. The comparison closed surfaces have both principal curvatures at most \(4.3\), using \(\bar\beta_y\le4.2\) for sufficiently small \(\lambda\) and \(\sin\bar\beta/(a/R)\le1\). They are convex \(C^2\) surfaces, so their rolling-ball radii are at least \(1/4.3\). Their diameter is at most \(2\sqrt{1.4^2+.4^2}<2.92\). The actual radial halves have curvature \(<4.5\) and are \(C^1\)-close to the comparisons as \(\lambda\to0\), uniformly in the box; on each fixed choice the true small-\(q\) solutions are moreover \(C^2\)-close to their radial halves.

For detail on uniformity as the initial smoothing ramp shrinks, these normalized comparisons converge in \(C^1\) to the same embedded flat disk with a linear-angle turn; this limit is \(C^{1,1}\). Uniform \(C^1\) closeness and curvature \(<5\) suffice for the actual ordered normal-ball test at radius \(.14\). Away from a fixed small diagonal neighborhood use compact separation of the limit embedding, the comparison inequality at \(1/4.3\), and convergence of normals and positions. Near the diagonal choose convex local half-disk coordinate charts for the parameter disk with metric derivative of the limiting \(C^1\) immersion almost constant. In each sufficiently small chart the image of the straight parameter segment has length at most \(1.1\) times its chord, uniformly for the \(C^1\)-nearby immersions. Along any such path of length \(L\) with arc parameter \(t\), \(|N(t)-N(0)|\le5t\), so \(2|N(0)\cdot(X_1-X_0)|\le5L^2\le 5(1.1)^2|X_1-X_0|^2\). This is stronger than the requisite coefficient \(1/.14\). Compact embedding and the strict diameter bound likewise persist. Finally undo the normalization to recover the theorem. The comparison double is used only for these geometric estimates and does not imply that the actual waist is planar.


## Original sources and independent algebra audit

The reference scaling is [new-mechanism/R520 §1, pinned at df686075](https://github.com/Rogerhu12/math-research-public/blob/df686075fdc173207f4e6d3afc0e96f481d85746/topics/visible-flex-new-mechanism/results/R520-arbitrarily-thick-exact-flexes-from-scaled-annular-reference-data.md), including the rescaled compact border, unchanged kernel and complete higher-mode no-kernel property for every fixed positive scale. Hu [2611.00534v1](https://hexagonmath.org/pdf/2611.00534v1), Proposition 4.2 and §10.3 supply the actual smooth branch and its order-two frequency content.

The [independent algebra checker](../notes/astra-529dca28-thick-two-mode-algebra.py), verified with SymPy 1.14.0, differentiates the complete Gram rows, verifies the fourth forcing and both pure-cone cancellations, derives the exact power-law node expression and proves its endpoint signs and the geometric scalar margins using exact symbolic or rational arithmetic. It reads no previous scientific fields. Complete 283-byte stdout SHA-256 `dc00c463600e9d1a7d3dbb21ace56eb9340813884afd869811a4c8124ffba7e3`; source SHA-256 `823e0c90dbc8d117a7a8b0a58cc02e06c397bb5f0fe125eb30b0d209a0a9938c`. The temporary executor reset was handled using the identical full workspace drafts, without a prefix or changed mathematical input.

The resulting disk has two exact scalar height conditions. Its complete remaining odd matching function is still unresolved, and the permitted nonzero $q$ is not given a macroscopic quantitative lower bound. These half-disk normal balls and two-mode zeros do not alone give the closed-surface completion.
