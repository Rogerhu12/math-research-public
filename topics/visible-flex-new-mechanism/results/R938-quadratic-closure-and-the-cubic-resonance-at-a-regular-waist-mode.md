# Quadratic closure at a true regular waist eigenmode and its cubic solvability integral

Consider the true waist-to-pole material metric \(dt^2+p(t)^2du^2\) in [the Poisson waist and regular transfer](R938-a-Poisson-oval-clock-and-the-regular-pole-transfer-of-its-first-mode.md). Here \(t\) increases from the straight collar towards the north pole, \(p(0)=1,\ p'(0)=0\), and the final open disk is a genuine unit spherical disk of radius \(d\), with \(p=\sin r,\ t=t_p-r\). On the annulus write \(h=p'\), \(\sigma=\sqrt{1-h^2}>0\), \(l_0=\sigma/p,\ n_0=-p''/\sigma\). Orient normal curvature so the sphere has both principal curvatures \(+1\). Near the pole use its smooth disk chart. The result applies to piecewise smooth \(C^2\) reference meridians with these properties and to smooth dependence of the *trial family* on the time parameter \(s\) through the indicated orders. The coefficients below multiply \(s^j\) without factorials.

Suppose the unit waist datum \((A,F)=(1,0)\) in the homogeneous Fourier problem of order two gives a true regular pole solution. Suppose the analogous order-four datum has nonzero \(F+4A\) at the genuine spherical interface. Allow the waist to follow a smooth, reflection-symmetric, strictly convex planar oval path, with its own arclength material parameter, the same terminal marked oval, and the same first derivative \(c\cos 2u\) of waist curvature. Then the entire quadratic isometry problem on the closed reflected initial surface is solvable. The statement concerns the actual second time jet, including smoothness at both poles. It is conditional on a continuum root and the specified nonresonance. It gives no finite-amplitude isometry or thick admissible numerical example.

For such a quadratic solution, the real cubic order-two compatibility is a single explicit integral in the first and second coefficient fields. Vanishing is necessary for a third time jet. If order six is nonresonant as well, vanishing is sufficient for a third jet in this even Fourier construction. Choosing a new cubic coefficient in the waist's order-two Fourier mode cannot change the integral.

## A forced Fourier system

The exact annular equations in the circumferential and inward meridional orthonormal frame are
\[
 (pl)_t=m_u+h n,\qquad (p^2m)_t=p n_u,\qquad ln-m^2=-p''/p.
\]
See [the exact two-trace and scalar Gauss construction](R938-exact-Fourier-matching-of-both-cap-shape-traces-and-scalar-Gauss-reconstruction.md). A coefficient of harmonic \(k>0\) is written \(L\cos ku,M\sin ku,N\cos ku\). If products of previously found coefficients give \(N=-(n_0/l_0)L+E\), then
\[
 A=\sigma p L,\quad F=k p^2 M,\qquad
 A'=\sigma F/p^2+\sigma hE,\quad
 F'=k^2p n_0 A/\sigma^2-k^2pE.                         \tag{1}
\]
This uses \(\sigma'=h n_0\). At frequency zero take \(A=\sigma p L,\ M=0,\ A'=\sigma h E\). On the true spherical disk a homogeneous regular mode of frequency \(k\ge2\) has \(A(r)=A(d)[\tan(r/2)/\tan(d/2)]^k,\ F=-kA\). The first-order physical fields \(L,M,N\) used below include \(c\). The associated normalized homogeneous order-two pair is designated \(A_1,F_1\), with initial data \(1,0\), so \(L=c A_1/(\sigma p)\), \(M=cF_1/(2p^2)\), \(N=-n_0L/l_0\). The formulas also hold on the straight collar.

## The full quadratic solution

The second-order forcing contains only zero and four. Set
\[
 E_0=(M^2-LN)/(2l_0),\qquad E_4=(-M^2-LN)/(2l_0).       \tag{2}
\]
The zero-frequency coefficients \(l_{20},n_{20}\) are completely determined:
\[
 \sigma p\, l_{20}=\frac{p^2}{8}
 \left[(hL+M)^2-\frac{(hL-M)^2}{3}\right],\qquad
 n_{20}=-(n_0/l_0)l_{20}+E_0.                            \tag{3}
\]
To prove this without angular regularity assumptions beyond those in the equations, put \(U=phL,\ V=p M\). For a first homogeneous mode of frequency \(k\), differentiation gives
\[
 (U+V)'=(k-1)(hM+p n_0L/\sigma),\qquad
 (U-V)'=(k+1)(hM-p n_0L/\sigma).
\]
The derivative of \(((U+V)^2/(k-1)-(U-V)^2/(k+1))/8\) is \(hp(M^2+p n_0L^2/\sigma)/2=\sigma hE_0\). The waist value is zero. This proves (3) for \(k=2\) and accounts for the entire zero sector.

Put \(\rho=\tan(r/2),\ \lambda=2/(1+\rho^2)\), so \(p=\lambda\rho\) on the disk. Regularity at order one gives \(M=N=-L\) there, in particular \(E_4=0\). Solve (1) at frequency four on the annulus for a particular pair with zero waist data, using (2). Denote its \(F+4A\) at the real interface by \(b\); denote the same trace for unit homogeneous waist data by \(a\ne0\). Choosing the *actual quadratic waist curvature coefficient* to be \(c_4=-b/a\) gives \(F_4+4A_4=0\). Set \(l_{24}=A_4/(\sigma p),\ m_{24}=F_4/(4p^2),\ n_{24}=-(n_0/l_0)l_{24}+E_4\). This propagates a smooth regular order-four mode to the pole.

The smoothness of the whole tensor at the polar origin follows directly from the stereographic representation in [the regular polar field](R938-a-free-regular-polar-field-and-the-global-cap-compatibility-criterion.md). There \(q_1=-c A_1(d)/\rho_d^2\) is a real constant. The quadratic Hopf coefficient of the disk is
\[
 q_2=|q_1|^2(\bar\zeta^2/4+\zeta\bar\zeta^3/6)
                   -A_4(d)\zeta^2/\rho_d^4,\qquad \rho_d=\tan(d/2).
\]
Indeed its \(\bar\partial\) is the required \( \lambda^2\partial(|q_1|^2/(2\lambda^4))\); the holomorphic term contributes precisely \(A_4=-[\, -A_4(d)/\rho_d^4\,]\rho^4\). The forced disk zero sector obeys (3): both expressions solve the same first-order equation for \(\sigma p\,l_{20}\), and both tend to zero at the pole. In particular \(l_{20}(t_p)=|q_1|^2/32\). Thus equality holds all along the genuine overlap.

For the actual waist take the Poisson clock and add \((c_4-c^{\rm Pois}_4)s^2\chi(s)\cos4u\) to its curvature, where \(\chi=1\) near zero and vanishes outside a sufficiently small neighborhood of zero. The mean remains one. Curvature is \(\pi\)-periodic, hence the angle primitive increases by \(\pi\) on a half-turn and the unit-speed curve closes. The circle at zero has a strict margin for both positivity and the bound \(1/.24\), so shrinking the support preserves both throughout this change. Fix the Euclidean gauge and arclength origin as in the marked oval. This leaves the terminal marked curve unchanged. No curvature modification is made on a previously prescribed path if that specific time schedule is an additional requirement; in that case its own \(c_4\) must satisfy \(a c_4+b=0\).

The fundamental equations now hold as polynomials in \(s\) modulo \(s^3\). Integrating the frame and position equations order by order gives the spatial two-jet. On the cylinder its initial values are the actual closed oval's two-jet. The two spatial connection curvatures (rotation and translation) vanish through order two, so angular holonomy and translation period continue to be their waist values: this also follows by differentiating the respective periods in \(t\). On the polar disk one integrates the smooth tensor above in nonsingular disk coordinates and aligns one seam frame and position. Uniqueness of the angular frame/position system gives equality all around the seam. The Gauss and metric equations then give the same second spatial derivatives on either side. Reflection through the straight belt closes the second cap. Equivalently the resulting spatial polynomial has induced metric \(g+O(s^3)\) in each fixed smooth chart. The size of its coefficients governs this local estimate.

## The genuine cubic resonance

Take the second solution just constructed, with no optional homogeneous order-two time reparametrization. At order three write \(N_{32}=-(n_0/l_0)L_{32}+E_{32}\). Gauss multiplication yields
\[
 E_{32}=\frac{M m_{24}-L(n_{20}+n_{24}/2)-N(l_{20}+l_{24}/2)}{l_0}.
                                                                    \tag{4}
\]
The coefficient at six is \(E_{36}=(-M m_{24}-L n_{24}/2-N l_{24}/2)/l_0\). For any order-two solution of (1) forced by (4), the exact Wronskian satisfies
\[
 (A_1 F_{32}-F_1 A_{32})'=-(4p A_1+\sigma h F_1)E_{32}.
\]
Its waist value vanishes for *every* cubic waist coefficient because both initial fluxes vanish. At a smooth pole \(A_{32},F_{32}=O(p^2)\), whereas \(A_1,F_1=O(p^2)\), giving the necessary condition
\[
 \boxed{\displaystyle \int_0^{t_p}(4p A_1+\sigma p' F_1)E_{32}\,dt=0.} \tag{5}
\]
On the genuine spherical disk one can construct a smooth particular third tensor directly: expand \(q_{\bar\zeta}=\lambda^2 H_\zeta,\ H=(1+|q|^2/\lambda^4)^{1/2}\) to order three. Its right-hand side is
\(\lambda^2\partial(\operatorname{Re}(q_1\overline{q_2})/\lambda^4)\), a smooth function, and a smooth \(\bar\partial\)-primitive exists on the full disk. In fact it can be obtained by integrating each polynomial monomial in \(\bar\zeta\): \(1/\lambda^4=(1+|\zeta|^2)^4/16\) and the derivative is divisible by \((1+|\zeta|^2)^2\). Project onto the two angular types forced by (4) and its order-six analogue. The difference of two such solutions at frequency two on the disk is homogeneous, with independent branches \((\rho^2,-2\rho^2)\) and \((\rho^{-2},2\rho^{-2})\). The Wronskian with \((A_1,F_1)\) annihilates exactly the regular branch because its regular coefficient \(A_1(d)\) cannot vanish. For a smooth disk particular its pole Wronskian tends to zero. Consequently (5) is also sufficient for the annular order-two cubic mode to extend to a smooth disk by adjusting its regular homogeneous coefficient. At six the independently adjustable \(s^3\chi(s)\cos6u\) waist curvature coefficient cancels the one irregular trace under order-six nonresonance, by the same linear argument as at four, now subtracting the smooth particular disk first. Angular and spatial reconstruction follow as at quadratic order, through \(O(s^4)\). These finite-jet conclusions do not control the size or convergence of higher coefficients or imply closure at the terminal material displacement.
