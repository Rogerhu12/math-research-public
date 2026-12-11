# An integrated angular curl controls the registered metric

Let \(X(a,u)\) be one regular physical cap away from the pole. Write its actual first form as \(g=E\,da^2+2F\,da\,du+G\,du^2\) and \(d=EG-F^2\). The waist is \(u=0\); \(a\) has period \(P\) and \(w=2\pi/P\). In the current cap \(P=8\). Use a fixed target disk with metric \(g_0=df^2/W(f)+W(f)d\theta^2\), with \(W>0\) for \(0\le f<A\) and a regular pole at \(A\). A proposed physical potential \(\Phi\) is zero on the waist, lies in \((0,A)\) in the interior, and tends to \(A\) only at the pole. The following test evaluates the whole material metric of this proposed placement. The [exact hemisphere Green construction](R940-a-single-hemisphere-Green-function-prices-the-entire-circle-action-and-yields-a-physical-negative-stress-direction.md) and [Green-to-uniform metric bound](R940-the-whole-Green-coarea-price-controls-the-uniform-registered-metric-and-the-entire-open-panel-seat.md) address exact harmonic potentials or their full level sets. Here \(\Phi\) need not be harmonic in a conformal variable.

### A signed primitive with the actual waist trace

Put \(Q=|d\Phi|_g^2,\;q=Q/W(\Phi)>0\). With orientation \(da\wedge du\), take \(\omega=-*d\Phi/W\), namely
\[
 \omega_a=(E\Phi_u-F\Phi_a)/(W\sqrt d),\qquad
 \omega_u=(F\Phi_u-G\Phi_a)/(W\sqrt d).
\]
Its curl \(C=\partial_a\omega_u-\partial_u\omega_a\) satisfies
\[
 C=-\sqrt d\left(\Delta_g\Phi/W-W'Q/W^2\right).
\]
This follows by writing \(d\omega=-d(*d\Phi/W)\). It uses only two physical position jets, two potential jets and the first derivative of \(W\). For \(C^2\) positions and potentials the formula is classical on each regular annulus. Let \(\theta_b(a)\) be the prescribed increasing waist clock, with \(\theta_b(a+P)=\theta_b(a)+2\pi\). In a uniform waist parameter it is \(wa+c_b\). In a support chart using the normal angle, the uniform arclength clock is \(S_t(a)/C_0\), where \(S_t\) is true accumulated waist arclength and \(2\pi C_0\) its perimeter. Choose the true material angle by integrating radially:
\[
 \Theta(a,u)=\theta_b(a)+\int_0^u\omega_u(a,v)\,dv,\qquad
 d\Theta-\omega=\delta\,da,\qquad
 \delta=\theta_b'(a)-\omega_a(a,0)+\int_0^u C(a,v)\,dv .
\]
The formula includes mismatch of the physical waist flux. Its integral is signed. Bounding the full primitive avoids derivatives of the norm error \(q-1\). Periodicity of \(\omega_u\) gives the correct angle period.

### Exact two eigenvalues and a sufficient uniform bound

The same formulas hold after a periodic angular correction \(\Theta_c=\Theta-b(a,u)\) by using
\(\xi=\sqrt W\,(\delta\,da-db)\). In the \(g\)-orthonormal coframe
\(e^1=d\Phi/\sqrt Q,\ e^2=W\omega/\sqrt Q\), write \(\xi=A_1e^1+A_2e^2\).
For the map \(M=(\Phi,\Theta_c)\), its target coframe has matrix
\[
 B=\begin{pmatrix}\sqrt q&0\\ A_1&\sqrt q+A_2\end{pmatrix}.
\]
In particular \((M^*g_0,g)\) has positive generalized eigenvalues \(\lambda_-,\lambda_+\) when \(\sqrt q+A_2\ne0\). They are the roots of
\[
 \lambda^2-\big(2q+2\sqrt q A_2+|\xi|_g^2\big)\lambda+
          q(\sqrt q+A_2)^2=0 .
\]
The intended orientation is \(\sqrt q+A_2>0\) in this coframe. For roundoff near equal roots, compute the larger root first and divide the product by it. After material registration the physical map is \(F=X\circ M^{-1}\). Its spectrum relative to the fixed \(g_0\) consists of the **reciprocals** \(1/\lambda_+,1/\lambda_-\). Thus the relative spectral error at the point is
\[
 \max\{1-1/\lambda_+,\ 1/\lambda_- -1\}.
\]
A convenient sufficient test, for \(\eta=|\xi|_g<\sqrt q\), is
\[
 (\sqrt q-\eta)^2\ge(1+\epsilon)^{-1},\qquad
 (\sqrt q+\eta)^2\le(1-\epsilon)^{-1}.
\]
Indeed, \(B-\sqrt q I\) has operator norm \(\eta\), so the two singular values of \(B\) have these bounds before squaring. Without a correction \(\eta=\sqrt{WG/d}\,|\delta|\). With a correction use the full inverse metric on both components, including the radial derivative. The determinant and the computed spectrum can be tested directly when the sufficient norm bound is too coarse.

### Registration, pole and certification

If the map has this orientation everywhere in the punctured cap, its derivative is invertible there. On the waist assume regularity up to the boundary, including inward increase of \(\Phi\) and the prescribed degree-one waist clock. Compactness and the hypotheses on \(\Phi\) make the punctured interior map proper onto the open target annulus. It is a covering, and its degree on the angular generator is one. It is therefore single-valued in both directions. At the exact values \(q=1,C=0,\omega_a(a,0)=\theta_b'(a)\), with \(b=0\), this gives equality of the two metrics.

At the pole use physical polar radius \(r\), \(\alpha=wa\), and regular target radius \(r_f=\sqrt{2(A-\Phi)}\). One sufficient regularity test is \(r_f=Lr+O(r^3)\), \(L>0\), and \(\Theta=\Theta_0(a)+O(r^2)\). These expansions require derivative estimates through order two: applying \(\partial_r^i\partial_\alpha^j\) to an \(O(r^k)\) remainder must give \(O(r^{k-i})\) for \(i+j\le2\). Let \(\chi(r)=1\) near zero and vanish before the waist, and put
\[
 b=\chi(r)(\Theta_0(a)-wa-c).
\]
The bracket is periodic, and \(d b\) includes both \(\chi(d\Theta_0-w\,da)\) and \((\Theta_0-wa-c)d\chi\). The Cartesian material map is then \(L R_c x+O(|x|^3)\) with its first and second derivative remainders, hence extends as a \(C^2\) diffeomorphism at zero. If the exact angular trace is \(wa+c\), this correction vanishes identically. For a general leading physical polar jet, its radial and angular parts must instead give the same invertible Cartesian linear map. This is the [regular polar correction](R940-a-fixed-regular-polar-material-correction-and-its-exact-relative-gram-tensor.md) applied to the curl primitive. For a \(C^2\) *registered physical embedding*, also verify \(C^2\) regularity of the constructed clock on the regular annulus, for example from smooth physical inputs there; the spectral test by itself only uses its first derivative.

A directed finite evaluation needs an enclosure of the waist coefficient and the signed integral on each radial material line throughout each angular and time cell. Include the truncation error, the actual \(W(\Phi)\), and the full pole correction in \(\xi\). Near \(W=0\) use regular Cartesian jets or a weighted enclosure through the polar limit. A finite grid of curl values, or a small finite residual of the potential norm, alone gives no such bounds.
