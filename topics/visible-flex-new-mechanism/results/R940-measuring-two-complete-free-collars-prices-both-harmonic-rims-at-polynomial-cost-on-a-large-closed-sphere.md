# Two complete free collars price both true harmonic boundary clocks at polynomial physical cost

Take the single prepared large thick sphere from the [fixed-disk clock estimate](R940-one-large-thick-sphere-controls-both-harmonic-rims-through-degree-N-at-single-exponential-physical-cost.md). On its free annulus allow a normal graph on that central disk and on two **complete** straight cylindrical collars adjacent to the hard rims. For each integer \(N\ge1\) these graphs can realize, exactly and simultaneously throughout the movie, all prescribed changes of the modulus, relative mean rim angle, and real Fourier modes 1 through \(N\) of both true harmonic rim clocks, within a ball
\[
                         \|y\|_2\le c(1+N)^{-p}.
\]
The constants are independent of \(N\) and time. The linear right inverse into \(C^k\) has norm at most \(C_k(1+N)^{p_k}\). The nonlinear \(C^2\) physical size is at most \(C(1+N)^p\|y\|_2\) on a suitably smaller ball. At every \(N\) actual open collars of width \(c_0(1+N)^{-2}\) are kept unchanged beside both hard disks. Their width decreases with \(N\). The prescribed macro placements survive exactly. The original \(D_0<9.69\), reach \(>1\), and simultaneous terminal material \(>3.11\) and positive unmarked motion survive after restricting the ball by a fixed factor.

## Which measurements a full physical cylinder supplies

In the [physical adjoint identity](R940-a-single-physical-macroscopic-two-disk-sphere-can-control-all-finite-harmonic-rim-data-on-its-free-annulus.md) let the dual Fourier data and modulus have combined Euclidean norm one. In the current true conformal cylinder \(w=s+i\theta\), write the resulting quadratic differential \(q=f(w)dw^2\). Put \(n=N+1\). The two actual rim data and the real mean of \(f\) determine the dual, hence \(\sup|f|\ge c_1>0\). From the finite Fourier formula with hyperbolic-sine factors one has
\[
 \sup_{\rm cyl}|\partial_w^j f|\le C_j n^{j+1/2}, \qquad
 \sup_{\delta\le s\le I_t-\delta}|\partial_w^j f|\le C_{\delta,j}
                                                              \tag{1}
\]
for fixed positive interior distances. The second inequality follows because each normalized boundary mode is damped there by \(C_\delta e^{-|k|\delta}\); it uses the compact positive range of the genuine moduli. All constants are uniform in time. The first inequality at \(j=0\) and \(1\) also follows by comparing each boundary multiplier with \(\coth(|k|I_t)\) and \(\operatorname{csch}(|k|I_t)\).

Near either hard rim use a *physical* isothermal coordinate \(\zeta=x+i\phi\) on the fixed round cylinder, with \(x=0\) at the rim and \(x>0\) into the free annulus; select the angular sign to make it oriented. The axial arclength is \(ax\), where \(a=2.20\). In these coordinates the trace-free second form is real and nonzero. Thus on a whole collar the normal-response density is a smooth, uniformly nonvanishing real multiple of \(\operatorname{Re}Q\), where \(q=Q(\zeta)d\zeta^2\). The transition from \(\zeta\) to the true \(w\) is holomorphic to the rim and extends across the straight boundary by reflection (subtract the constant real part on it). The two first derivatives, their inverses where appropriate, and higher derivatives on a slightly shorter collar are uniformly bounded by compact smooth dependence. In particular, \(\sup|Q'|\le Cn^{3/2}\) up to \(x=0\), and the boundary values of \(Q\) determine those of \(f\) by uniformly nondegenerate factors.

Choose a fixed interior \(x_*>0\) in each collar, and smooth cutoffs \(0\le\chi_n\le1\) equal to one for \(2h\le x\le 2x_*\), supported where \(h<x<3x_*\), with \(h=\epsilon_0 n^{-2}\). Shrink \(x_*\) inside the physical cylindrical region once. Add a fixed smooth cutoff equal to one on a smaller disk where the central measurement has \(|\Delta\arg B|>0\). These three supports are disjoint. Denote their summed cutoff also by \(\chi_n\), and let
\[
       b=\|\sqrt{\chi_n} L_t^*\lambda\|_{L^2}
\]
for the normalized dual data \(\lambda\), using fixed smooth material area on each support. The tied material and physical cylinder coordinates on these near-rim collars differ only by rigid angle and translation: in the paired-cylinder construction the twist profile was chosen identically zero near both ends. Choose all collars inside these open intervals.

Since \(\operatorname{Re}Q\) is harmonic, its interior \(L^2\) bounds on radius-\(h/2\) disks give
\[
 |\operatorname{Re}Q|\le C h^{-1}b,\qquad
 |\nabla\operatorname{Re}Q|\le C h^{-2}b \quad(3h\le x\le x_*).
\]
The Cauchy–Riemann equations give the same bound on the gradient of its imaginary part. Integrate along the cylinder, allowing one full angular circumference and a bounded axial displacement. With \(c_i=\operatorname{Im}Q(x_*,0)\) for each end, we obtain
\[
                       |Q-i c_i|\le C h^{-2}b
                 \quad(3h\le x\le x_*).                              \tag{2}
\]

## The two remaining constants are uniformly detected in the interior

For normalized dual data on all of these movies, \(b\to0\) implies \(c_1,c_2\to0\) uniformly in time and degree (here the subscripts denote the two collar constants). Otherwise choose a sequence violating this assertion, pass to a convergent subsequence of times, and exploit the interior estimate (1) on every compact subannulus. One may use the variables \(W=e^w\), whose outer radii converge and whose compact subannuli exhaust the limit. The true normalized coordinate changes on the fixed central disk and collar midpoints converge smoothly on compact subsets. The normal family thus has a holomorphic interior limit \(q_\infty\). The central \(L^2\) measurement tends to zero. On that disk \(\operatorname{Re}(e^{-i\psi}q_\infty/d\zeta^2)=0\). Identity (3) of the fixed-disk estimate and \(\Delta\psi\ne0\) imply \(q_\infty=0\) there and then on the whole interior. Evaluating at the two fixed collar midpoints gives \(c_i\to0\), a contradiction. In particular a fixed threshold \(b_0>0\) makes both constants smaller than any one prescribed sufficiently small constant, independent of \(n\).

The remaining strip \(0\le x\le3h\) costs at most \(3Ch n^{3/2}\) when (2) is continued to the actual boundary using (1). Choose \(\epsilon_0\) small enough once so this loss, after both coordinate conversions, is less than one quarter of the uniform lower bound for \(\sup|f|\). Its maximum is on the boundary. Choose \(b_0\) likewise for the two constant terms. It follows from (2) that \(b\ge c h^2\), after also reducing \(c\) to cover \(b\ge b_0\). Thus the measured Gram matrix \(L_t\chi_nL_t^*\) has smallest eigenvalue at least \(c n^{-8}\).

The normal graph right inverse is again \(\chi_nL_t^*(L_t\chi_nL_t^*)^{-1}\). On the true collars (1) bounds its differentiated adjoint density; the cutoff derivatives of order \(j\) cost at most \(C_j n^{2j}\). On the central support all derivatives required are bounded independently of \(n\). For instance \(C_k n^{2k+9}\) suffices for the \(C^k\) norm of this right inverse, including all cutoff and Gram factors. Taking \(k=5\), smooth elliptic dependence of the true modulus and the two continuous rim maps bounds the second derivative of the composed nonlinear map by \(C n^{38}\). The Fourier projection costs only a fixed factor by Parseval. Restricting the data radius by \(c n^{-38}\) suffices for contraction with derivative the identity at zero and for the geometric clearances, after choosing \(c>0\) small. If a prescribed continuous change vanishes at any time, the selected graph vanishes there as well.

Thus all frequencies up to order \(c'\delta^{-1/38}\) can be controlled at data scale \(\delta\) along one genuine macroscopic closed motion. The exponent is a sufficient bound. This estimate concerns the two entire lists of finite boundary observations and modulus. The interior conformal density and the baseline hard relative half turn are separate requirements for the one-ppm problem.
