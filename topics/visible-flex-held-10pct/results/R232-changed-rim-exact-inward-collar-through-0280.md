# R232. An exact inward collar of the changed analytic rim through radius 0.280

For the changed spatial curve 9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7, the exact cap-side Gauss–Codazzi solution exists from the true rim \(R=0.295_{\rm binary64}\) down to \(r=7/25\). Its position and both spatial derivatives agree at \(R\) with R224's analytic outgoing cone for **this same curve**. Together they give a single embedded \(C^2\) annulus over \(7/25\le r\le r_c\), with zero metric error for the fixed \(g_*\). No marker lies in this annulus. The inward segment has \(|\kappa_i|<0.491\), positive support \(>1.2175\), and radius \(<1.3844\). R224 bounds the outgoing segment more tightly.

The R225 lower witness on the preceding R224 finite interior lies at \(r=.28629046484752085\), inside this new exact region. To use this annulus in a closed flex one still needs an interior ending at **its own** full material two-jet at \(7/25\). R229–230 supply a fixed-metric inner disk through .018 with variable anisotropy. Neither a match over the remaining .018–.280 interval nor the connection to the inner shoulder past \(r_c\) is asserted here.

## Exact input and signed angular bounds

The raw trigonometric functions have Cartesian cosine, sine and cosine components of degree at most 176. All binary source words enter as exact dyadic rationals. The 13 actual signed coefficients come from the keep annulus receipt acbedf77, which binds field 7e6ea4c0, geometry 80c24803 and unmarked metric c9ab1417. The original supports and relative-window convention are those of affine_macro_model.py. The marked metric is R212's 8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991.

Write \(P=\Gamma'\cdot\Gamma'\), \(h=\Gamma'\times\Gamma''\), \(H=h\cdot h\), \(J=h\cdot\Gamma'''\), \(A=3P'H-PH'\), \(\mu=\langle\sqrt P\rangle\), \(E_R=1+W^2\), \(Q=E_R\mu^2H-P^3\). The material angle satisfies \(d\psi/d\theta=c=\mu/\sqrt P\). The exact R208 Frenet computation applies to this input with its own negative radial branch. For \(n=II_{\theta\theta}/r<0\), \(m=II_{r\theta}\), \(f=\log(-16n)\), \(v=m/n\), it gives
\[
 f_0=\tfrac12\log\!\frac{256Q}{E_RP^3},\qquad
 v_0=\frac{E_R\mu P^{3/2}}H\left(\frac{J}{\sqrt Q}-\frac A{2Q}\right).
\]
All Laurent products before point evaluation are exact. On the closed raw-angle strip \(|\Im\psi|\le .075\), the verifier bounds the real part of \(P\) below by .08702497, of \(H\) by .00755298, and of \(Q\) by \(9.16015\,10^{-7}\). For \(P\) use the exact zero frequency minus the absolute weighted nonzero sum. For \(H,Q\) enclose the real minimum on the 2,048 equally spaced angles by subtracting \((22/(7N))\sum |j|\,|\hat F_j|\) from the least lower evaluation. Subtract the finite complex-strip deviation using \((1-.075)^{-|j|}-1\). For \(Q\) include the rigorous interval error from \(\mu^2\). The square-root and logarithm branches are consequently fixed. On this strip \(1/4<16|n|<4\); the arguments of the logarithms of \(P,Q\) have absolute value below \(\pi/2\). Both \(|f_0|\) and \(|v_0|\) are bounded by 64.

For the mean speed, enclose the trapezoid mean by the strip alias bound \(2\sup|\sqrt P|e^{-.075N}/(1-e^{-.075N})\). Compute true grid values of \(f_0,v_0\) with directed \(2^{-160}\) interval arithmetic. Repeated positive square roots generate the primitive trigonometric root grid. For the logarithm use \(a=(u-1)/(u+1)\) for \(u=256Q/(E_RP^3)\); the code checks \(|a|<1/2\), and the tail of \(\sum_{j=0}^{79}a^{2j+1}/(2j+1)\) is below \(2^{-160}\). For each even frequency through \(K=640\), a directed real cosine or sine sum includes the alias error \(128e^{-(N-K).075}/(1-e^{-N.075})\). In the norm \(\|h\|_s=\sum|\hat h_j|e^{s|j|}\) and its derivative \(D_sh=\sum |j|\,|\hat h_j|e^{s|j|}\), \(s=.035\), the geometric tails beyond \(K\) are less than \(2.391\,10^{-8}\) and \(1.5910\,10^{-5}\), respectively. The resulting full bounds are
\[
 F_0<.421391,\quad D_s f_0<1.038645,\quad V_0<.205095,\quad
 D_s v_0<.657953,\quad \|c\|_s<1.000000136.
\]
Here \(F_0=\|f_0\|_s\) and \(V_0=\|v_0\|_s\). The bound for \(c\) follows by the binomial norm series using the positive mean of \(P\) and its weighted fluctuation. No angular sample replaces the omitted modes.

## Propagation and reconstruction

In \(x=\log(r/R)\), write \(E=1+w^2,\ q=rww_r/E,\ k=256q e^{-2f},\ \ell=(v^2+k)/E\). The signed system is
\[
 f_x=c(v f_\psi+v_\psi)+\ell,\qquad
 v_x=c(v v_\psi-kf_\psi)+(q-1)v-v\ell .
\]
For increasing time \(t=-x\) reverse both signs. Project the complete nonlinear right sides onto the raw Fourier indices \(|j|\le M\) and start from the projected exact rim data. Set \(\alpha=1/4\) and let \(G\) bound the sum of the weighted norms of the two increments with weights \(\alpha,1\). At the start of each physical cell use \(Y=G+.001\), \(F=F_0+Y/\alpha\), \(V=V_0+Y\), \(Q_c=\sup|q|\), \(K_c=256Q_c e^{2F}\), \(L=V^2+K_c\), and \(C\ge\|c\|_s\). Decrease the strip at rate
\[
 d=C\bigl(V+\max(\alpha,K_c/\alpha)\bigr)+.001.
\]
The negative derivative of the exponential weights absorbs all differentiated unknown increments by the submultiplicative Wiener inequality. The remaining upper Dini derivative is at most
\[
 C\big[(\alpha V+K_c)D_s f_0+(\alpha+V)D_s v_0\big]
 +\alpha L+(1+Q_c)V+VL .
\]
The verifier uses 1,500 radial cells, each at most \(10^{-5}\) wide, respecting the true .285 window endpoint. Every cell uses the signed original cubic-window factors \(64z^3(1-z)^3\) and their derivatives. Their relative terms multiply the original baseline \(w_0\). For a cell \([l,h]\), multiplying the last display by \((h-l)/l\) gives an increment strictly below .001, so the entire cell stays inside \(Y\). Apply the upper endpoint update and subtract \(d(h-l)/l\) from the strip. At \(r=.281\) the remaining strip exceeds .00926289. At \(r=.280\) it exceeds .00355053, with total \(G<.036281\). The original \(q\) can change sign inside this covered interval; these estimates never divide by \(q\).

These estimates are independent of \(M\). On any sufficiently small fixed pair of strictly interior strips, Cauchy's estimate bounds first derivatives by the larger norm divided by the strip gap. Projection tails of the complete nonlinear right sides on the smaller strip decay exponentially with \(M\). In the difference equation the differentiated difference has coefficient at most \(d-.001\); strip shrinkage absorbs it. All other coefficient differences have bounded Lipschitz factors on the larger interior strip, by the bounded state and derivatives there and the exponential product inequality. Grönwall's inequality gives Cauchy convergence of the entire Galerkin sequence and uniqueness in the bounded analytic class, as in R210. Derivatives converge on a further interior strip. The piecewise polynomial coefficients are continuous through the window endpoint. Passing to the integral equation and setting \(n=-e^f/16,\ m=nv,\ rII_{rr}=(m^2+q)/n\) recovers the original unprojected Gauss and Codazzi equations.

Starting with R224's normalized position, transverse Frenet vector and signed normal, integrate the radial Gauss–Weingarten equations. Gauss and Codazzi make the angular compatibility defect solve a homogeneous radial equation with zero initial value, as in R208. The resulting position and frame are periodic and induce the actual \(E\,dr^2+r^2d\theta^2\); the outer two-jet agrees with the ruled sheet. For geometry use \(|n|\le e^F/16\), \(|m|\le |n|V\), \(|T_x|\le|m|\), \(|\nu_x|\le|m|+|n|L\) and \(|X_r|=\sqrt E\). The two row sums of the second form in the orthonormal material basis are bounded by \((e^F/(16r))\max(L+V,1+V)\). Summing the true radial cells gives normal change below .001751, upward normal component above .99512, and the curvature bound above.

In horizontal projection the true raw position and angular unit tangent initially differ from \(Re(\psi)\) and \(e'(\psi)\) by their signed raw Fourier sums, using the actual speed bounds. Adding the propagated changes bounds the differences by .015288 and .002504 throughout the inward strip. In particular \(\det(X_h,T_h)>.2789\), so each slice winds once with strictly increasing polar angle. At fixed projected polar angle its radius increases with \(r\) by the positive horizontal Jacobian \(r\sqrt E\,\nu_z\). This proves embedding and orders the new circles strictly inside their common rim; the R224 outward circles lie outside it. The positive support and radius bounds follow from R224's changed-rim support and the integrated position and normal changes.

[Original changed-rim verifier](../scripts/resume_980f70e5/raw100_codazzi_entrance.cjs). Run with Node.js. Its defaults read the existing raw-100.json and null-original-returns/keep/annulus-final.json by paths relative to the source; optional first and second arguments select copies with the same SHA-256 identities. The program checks the original inputs and writes the generated enclosures to stdout.

The verifier SHA-256 is 4011e119700325ab818883facb2472bf4fa0819280e9b50d983f9f43298b6c81. The generated full enclosure from these two exact inputs hashes to 49c8aeb85a10a309211d5c8160cc313ca3f7fa391ea63faa1f36c9cca77b8040.
