# R938: A signed normal-strip certificate from the position and angular derivatives of one orthogonal frame

This result concerns the fixed single-moment wide-waist position with definition SHA-256 `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`. It gives a sufficient, directly verifiable test for its full normal strip, also on a prescribed earlier prefix. The numerical signs quoted at the end are measurements at finitely many material points.

## The six vectors

Use the true waist curve \(\gamma\) parametrized by positive arc length \(u\), its tangent \(e_0\), \(T_0=e_z\) and \(N_0=e_z\times e_0\), so \(\partial_u e_0=\kappa N_0\). The upper waist is at height \(h=.01\). Let \(F(t,u)\) be the fixed finite Fourier potential with its actual clamped piecewise polynomial dependence on time, and \(p(t)>0\) the fixed meridian radius. Put \(m=F_u/p^2,\ n=F_t/p\). In the original definition the orthogonal matrix \(B=(e,T,N)\) has determinant \(-1\) and
\[
 e_t=mN,\qquad T_t=nN,\qquad N_t=-me-nT,\qquad X_t=T .
\]
The original position has \(X(0,u)=\gamma(u)+h e_z\). For an ordinary triple \(v\) in a fixed, positively oriented coordinate copy of \(\mathbb R^3\), let \([v]_\times a=v\times a\), and let \(E_i\) be its coordinate vectors. Then \(\Omega=B^\top B_t=[\omega]_\times\), where \(\omega=(n,-m,0)\). Define
\[
 x=B^\top X,\quad z=B^\top e_z,\quad v=B^\top X_u,\quad w=B^\top X_{uu},
 \qquad [s]_\times=B^\top B_u,\quad b=s_u.
\]
All six are triples of *coordinates*. In particular \(b\) is the angular derivative of the coordinate vector \(s\). If \({\cal D}y=y_t+\omega\times y\), their equations are
\[
\begin{array}{lll}
 {\cal D}x=E_2, & {\cal D}z=0,\\
 {\cal D}s=\omega_u, & {\cal D}b=-\omega_u\times s+\omega_{uu},\\
 {\cal D}v=s\times E_2, &
 {\cal D}w=b\times E_2+s\times(s\times E_2).
\end{array}                                                    \tag{1}
\]
At the waist their exact initial values are
\[
 \begin{split}
 x&=(\gamma\cdot e_0,h,\gamma\cdot N_0),\quad z=E_2,\quad
 s=(0,-\kappa,0),\quad b=(0,-\kappa',0),\\
 v&=E_1,\qquad w=\kappa E_3 .
 \end{split}                                                     \tag{2}
\]
Thus the largest angular orders of the input required are \(F_{uuu}\) and \(F_{tuu}\). There is no Gauss-defect input or separate time-history integration.

Indeed, for \(S=B^\top B_u\), equality of mixed derivatives gives \(S_t=[S,\Omega]+\Omega_u\). The commutator of two cross-product matrices corresponds to the cross product of their axial vectors in the coordinate copy. Differentiating this equation in \(u\) gives the second equation for \(b\). The remaining equations follow from \(T_u=BS E_2\), \(T_{uu}=B(S_u+S^2)E_2\), \(X_t=T\), and \((B^\top)_t=-\Omega B^\top\). The true frame is smooth in \(u\) and continuously differentiable in time on the entire closed strip. The derivation holds on each source interval and the integral equations concatenate at every original knot. No \(t\)-derivative of \(F_t\) is required there.

## Physical two-jet and orientation

In the same moving coordinates the six Cartesian derivatives of the single position, in the order \(X,X_t,X_u,X_{tt},X_{tu},X_{uu}\), are
\[
  x,\quad E_2,\quad v,\quad a=\omega\times E_2,\quad c=s\times E_2,\quad w.       \tag{3}
\]
They are coordinate representations of ambient derivatives; ordinary differentiation of these coordinate triples alone would omit the frame motion. The coordinate representation of an ambient cross product is the **negative** of the ordinary coordinate cross product. In particular set
\[
 g=|v\times E_2|,\quad \nu=-v\times E_2/g,\quad P_\nu=I-\nu\nu^\top,
\]
\[
 \nu_u^*=-P_\nu(w\times E_2+v\times c)/g,\qquad
 \nu_t^*=-P_\nu(c\times E_2+v\times a)/g .                                     \tag{4}
\]
These are respectively the body coordinates of the true outward unit normal \(X_u\times X_t/g\) and of its ambient derivatives. A positive lower bound on \(g\) follows independently from the [previous continuous relative Gram bound](R938-the-fixed-fine-wide-annulus-has-continuous-Gram-error-below-one-millionth.md), since \(p>0\). It can also be tested directly.

For two coordinate vectors put \(J(\alpha,\beta)=-z\cdot(\alpha\times\beta)\) and \(H(\alpha,\beta)=\alpha\cdot\beta-(z\cdot\alpha)(z\cdot\beta)\). These are the true horizontal determinant and dot product. At every signed normal distance \(d\) form \(y=x+d\nu,\ y_u=v+d\nu_u^*,\ y_t=E_2+d\nu_t^*\). The four tests are exactly
\[
 J(y,y_u),\qquad H(\nu,y),\qquad J(\nu,y_u),\qquad -\nu\cdot(y_u\times y_t).      \tag{5}
\]
If all four have positive lower bounds on an entire upper material strip times \([-r,r]\), the [rectangular normal-map theorem](R938-a-pointwise-Cartesian-two-jet-test-for-the-global-normal-tube-of-the-wide-carrier.md) gives an injective signed normal strip of radius \(r\). This checks intersections across different signed offsets as well. When the upper side is reflected across the horizontal waist plane and joined by the genuine generalized-cylinder belt, the direction of increasing meridian is also reversed. The outward normal is the reflected outward normal, the first three tests are unchanged, and the two orientation reversals in the last test cancel. The four tests on the belt were checked in the cited theorem for \(r=.30\). One can therefore apply that theorem once to the entire combined meridional interval. This also handles intersections between the upper and lower strips. An annulus with boundary has additional edge normals when considered as a closed set; the assertion here is about normal segments perpendicular to the surface.

## Directed residual estimate for the complete continuous domain

One may construct any polynomial approximation \(\widehat x,\widehat z,\widehat s,\widehat b,\widehat v,\widehat w\) in local angle and normalized time, independently on different closed cells. The following test checks such approximations against the same fixed \(F,p,\gamma\). Define \(r_i\) by substituting the approximations into the left minus right sides of (1), using the **original** \(\omega,\omega_u,\omega_{uu}\). Let \(R_i\) bound \(|r_i|\) throughout the cell (physical time derivative), \(K_1\ge\sup|\omega_u|\) and \(S_0\ge\sup|\widehat s|\). Suppose the Euclidean error of each approximate vector at the left time boundary is at most \(e_i\), uniformly on the angular interval. For \(0\le h'\le\Delta t\) use
\[
 \begin{array}{ll}
 E_x=e_x+h'R_x,\quad E_z=e_z+h'R_z,\quad E_s=e_s+h'R_s,\\
 E_b=e_b+h'(R_b+K_1 E_s),\quad E_v=e_v+h'(R_v+E_s),\\
 E_w=e_w+h'\{R_w+E_b+(2S_0+E_s)E_s\}. 
 \end{array}                                                                     \tag{6}
\]
On the last two lines the preceding bounds are taken at the same \(h'\). They are nondecreasing. They bound the respective true coordinate errors everywhere up to that time.

To prove this, solve the homogeneous equation \({\cal D}q=0\) by its orthogonal propagator at each fixed longitude. Variation of constants bounds an error by its initial norm plus the integral of its forcing norm, without a multiplicative exponential factor. The \(b\) forcing error adds at most \(K_1 E_s\), the \(v\) forcing error at most \(E_s\). For \(w\), writing \(S=[s]_\times\) gives \(\|S^2-\widehat S^2\|\le(2|\widehat s|+|s-\widehat s|)|s-\widehat s|\). This proves (6) in triangular order. Successive time cells add an enclosure for the difference of the two approximate boundary traces before propagating their next initial error. The same argument applies if a cell is split for the sole purpose of bounding a polynomial residual.

Enclose the exact \(\gamma,\kappa,\kappa'\) of (2), not an unrelated angular truncation. For instance on the first quadrant \(\kappa\) is the prescribed mollified step, \(\kappa'=-(\kappa_H-\kappa_L)\eta((u-u_0)/\epsilon)/(\epsilon\int_{-1}^1\eta)\) on its transition and zero elsewhere. Integrate the true tangent angle \(\phi(u)=\int_0^u\kappa\). In the orientation \(e_0=(-\sin\phi,\cos\phi,0)\) the horizontal waist coordinates are \((\int_u^{\pi/2}\sin\phi,\int_0^u\cos\phi)\), using the true reflection axes. The monotone quadrant angle has endpoints 0 and \(\pi/2\), so elementary endpoint sums already give outward coordinate enclosures. The known angular symmetries allow one quadrant to be checked for (5), as a meridional mirror fixing time reverses longitude and ambient orientation together.

On each cell enlarge the approximate ranges by (6), then apply (3)–(5) by directed arithmetic. For any of the quadratic polynomials \(a+bd+cd^2\) and a normal subinterval \([l,h]\), its Bernstein coefficients are its value at \(l\), \(a+b(l+h)/2+clh\), and its value at \(h\). Positive lower bounds on all three imply a positive lower bound everywhere, including for affine cases or interval coefficients of undetermined sign. This removes the need to approximate an uncertain vertex. Every finite radius bound, denominator, body norm and accumulated error in such a calculation must be finite; intervals containing zero cannot certify strict positivity. In particular a cut at the 68th source ring may be recorded as soon as every cell through it succeeds even when a later check is inconclusive.

A finite prior measurement at all 75 stored circles of this same map gave respective minima about \(0.02219,0.14639,0.03226,0.02262\) at \(r=.30\), after minimizing over the entire normal-distance interval at each sampled point. These numbers motivate the continuous normal test and do not certify its signs between material samples. Equations (1)–(6) establish the certificate and its error accounting. A full positive interval evaluation would establish the full-prefix tube separately from the already proved continuous metric error.

The fixed six-jet definition used here is implemented in [the signed Cartesian reconstruction](../scripts/r938_recover_the_six_signed_Cartesian_jets_of_a_frozen_Codazzi_potential.py). The finite four-test reading is from run 47064954150, job 144109454549, summary SHA-256 `efce21582014b1e44a32368eb1cb40786c8c0247455db146fec2ac686721f295`.
