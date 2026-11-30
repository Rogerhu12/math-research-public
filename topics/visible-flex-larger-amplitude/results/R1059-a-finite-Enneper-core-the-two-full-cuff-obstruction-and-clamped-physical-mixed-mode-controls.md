# R1059. A real finite-angle Enneper annulus, the obstruction for both rotating three-harmonic cuffs, and a clamped physical escape from its two mixed constraints

A reciprocal Enneper end has all three genuinely radial metric entries on a complete angular circuit and across a finite radial interval. Its two boundary curves have different first-harmonic plane inclinations but are not planar rigid rims. We examine a complete periodic extension that allows all three spatial frame rotations, a free radial shape profile and material spin through both cuffs. Its angular Gram row is exact for every profile. For the actual interval and tolerance of this project **no** such extension with circular planar rims can contain the specified core; even without that core its actual disk-to-exterior inclination would be less than .028 radians. The estimates require no preassigned bound on the radial speed or on the frame clock. We then release the physical shape class, keep both full seam collars exactly, and solve a genuine continuous two-row control problem on the finite core. This addresses the mixed identities responsible for the obstruction; the other angular harmonics and the radial metric remain to be solved for that enlarged class.

## A finite embedded full-angle isometric interior and its actual traces

In the plane \(z=r e^{is}\), take \(c=.40\) and \(u=2.30\le r\le v=4.10\). Use the three real Cartesian coordinates
\[
 W=X_1+iX_2=z+\frac{c^2}{3\bar z^3},\qquad X_3=-2\,\Re(c/z).
                                                                    \tag{1}
\]
These are the real parts of a holomorphic null primitive with differential \((1-g^2,-i(1+g^2),2g)\,dz,\ g=c/z^2\), with the second coordinate convention in (1) obtained as \(\Re[-i(z-c^2/(3z^3))]\). Both complex periods vanish directly from the displayed single-valued primitive. The induced metric is
\[
       (1+c^2/r^4)^2(dr^2+r^2ds^2)
\]
on the actual ring and at every material rotation. The two principal curvatures in absolute value are \(4|c|/[r^3(1+c^2/r^4)^2]<.132\). For example the upward unit normal written in real coordinates is \((-2\Re g,2\Im g,1-|g|^2)/(1+|g|^2)\), from the two conformal tangent vectors; differentiating gives the stated curvature. The horizontal projection is injective: for \(|z|,|w|\ge u\), the difference of the reciprocal cubes has norm at most \(3u^{-4}|z-w|\). Thus \(|W(z)-W(w)|\ge(1-c^2/u^4)|z-w|\).

One may estimate all ordered core pairs without relying only on principal curvature. For \(f(z)=1/z\), \(|f(w)-f(z)-f'(z)(w-z)|\le |w-z|^2/u^3\) by the exact remainder \((w-z)^2/(z^2 w)\). For \(f^3\) the corresponding bound is \(8|w-z|^2/u^5\), by expanding the cube about \(f(z)\), using \(|f(w)-f(z)|\le |w-z|/u^2\) and \(\le2/u\), and including \(3f(z)^2\) times the preceding remainder. Orthogonality to the actual linear differential of (1) then bounds \(2|(Y-X)\cdot N_X|/|Y-X|^2\) above by \(2[8c^2/(3u^5)+2|c|/u^3]/(1-c^2/u^4)^2<.16\) on this finite core.

The first harmonics in (1) span the plane of \((1,0,-2c/r^2)\) and \(e_y\), so their axes tilt by more than .10 between the two stated radii: \(\arctan(.8/2.30^2)-\arctan(.8/4.10^2)>.10\). The horizontal third harmonic of size \(c^2/(3r^3)\) is real, and the actual surface normal runs through a nontrivial circle of directions on each rim since \(g=c r^{-2}e^{-2is}\). Hence this angle is **not** the inclination of two rigid planar collars. The associate phase of (1) on the whole annulus is an ambient azimuthal rotation with a material angular translation (up to choosing the sign convention for the phase). No Euclidean-quotient separation of a closed sphere is asserted on account of the core alone.

## Two true closed cuffs with their material two-jets

On the extended interval \(a=1.65\le r\le b=4.65\), consider the static Cartesian field
\[
 X=r\,S(r)\,q(k(r),s+\zeta(r)),\quad
 q=e(s)+d\,e(3s)+k\cos s\,e_z,\quad e(s)=(\cos s,\sin s,0),\quad d=k^2/12.       \tag{2}
\]
Here \(S\in SO(3)\), \(k,\zeta\) are arbitrary \(C^2\) functions; the first \(s\) in \(q\) denotes its angular argument. Choose \(k=0\) and the frame and spin constant on neighborhoods of both geometric rims, with the outer planar pose normalized to the identity. Then one can attach the actual two planes with all their jets. Formula (1) is (2) in the true middle with \(k=-2c/r^2\), constant frame and zero azimuth shift. Compact interpolants on the two nonempty cuffs can give those actual source and end jets without imposing any metric claim. For example take a smooth cutoff identically one on the closed core and zero on both rim collars, multiply \(-2c/r^2\) by it, and rotate through smooth fixed endpoint clocks on the complementary open intervals. This class really contains both complete transitions, not an implicit statement about unavailable end curves. Nothing below presupposes that arbitrary such interpolants have a target reach.

Write \(J=1+3d=1+k^2/4\). Direct squaring gives \(|q_s|^2=J^2\) independently of \(s\). Thus \(g_{ss}=r^2J^2\) is radial on the whole surface in these coordinates. Consider the ordinary static orbit \(Q_\alpha X(r,s-\alpha)\) with its material shift and any subsequent common rigid registration, \(0\le\alpha\le\pi\). All metric entries in (2) have angular period \(\pi\); \(q\) and both spatial derivatives reverse under \(s\mapsto s+\pi\). If the relative Gram error against the true initial field is \(\le\epsilon\), the actual Gram matrices at **any two** angles on the same radius are therefore within that relative tolerance (with either reference). We use \(\epsilon\le10^{-6}\).

The following fixed material coordinate choice loses no information. Make a single angular change \(s\mapsto s+\chi(r)\) so that \(\langle g_{rs}\rangle=0\) on each circle. It solves an ordinary integral with coefficient \(g_{ss}>0\), since that entry is already independent of the angle. This change commutes with every phase translation. On the constant rim collars it has constant endpoint spin; the metric comparison is a tensor comparison in the same relabeled chart at all phases. End plane normals do not change. Below \(\zeta\) denotes the resulting total spin, a dot is \(r\,d/dr\), \(t=\dot\zeta\), and \((P,Q,V)\) is the angular velocity of \(S\) in its body coordinates for this logarithmic radius. Put \(B=\max_s |X_r|\) at each radius, \(h=\epsilon B J\).

In the variable \(\theta=s+\zeta(r)\) the sine and cosine coefficients of \(g_{rs}/r\) are
\[
 \begin{split}
  [\sin2\theta]&=-k(2k+\dot k)/3-2kdQ,& [\sin4\theta]&=-kdQ,\\
  [\cos2\theta]&=4dV-2kdP,& [\cos4\theta]&=-kdP,\\
  [1]&=-kP+(1+3d^2)V+tJ^2=0.                                    \tag{3}
 \end{split}
\]
For instance the moving-frame term is \((P,Q,V)\cdot(q\times q_\theta)\); the components of that cross product are
\(-k[1+d(2\cos2\theta+\cos4\theta)]\),
\(-kd(2\sin2\theta+\sin4\theta)\) and \(1+3d^2+4d\cos2\theta\). The remaining sine term is \((q+\dot k q_k)\cdot q_\theta\). Because the mean is zero, there is an angle of zero mixed entry. Relative tensor comparison to that angle gives \(|g_{rs}/r|\le\epsilon BJ=h\), by applying the bilinear Cauchy inequality for the relative error to the two coordinate vectors. Every nonzero Fourier coefficient in (3) has magnitude at most \(2h\). In particular
\[
 |kdP|,\ |kdQ|\le2h,\quad |dV|\le1.5h,\quad
 |k(2k+\dot k)|\le18h .                                           \tag{4}
\]
Already at zero tolerance this forces \((r^4k^2)'=0\), and \(k=0\) on a true rim forces \(k=0\) throughout. The positive tolerance argument must additionally control the real speed \(B\).

## Positive tolerance without a speed or curvature hypothesis

Work provisionally from \(a\) to the first \(|k|=.1\), or to \(b\) if none. Write \(L=\sqrt{1+k^2}\), and let \(E_1=S(1,0,k)/L,\ E_2=S e_y,\ N=S(-k,0,1)/L\). In this actual orthonormal frame set
\[
 A_1=(\dot k-(1+k^2)Q)/L,\qquad A_2=(P+kV)/L,\qquad
 A_*=(A_1,A_2).
\]
The exact first-harmonic normal component of \(X_r\) is \(A_1\cos\theta+A_2\sin\theta\). Its two first-harmonic tangential columns, in the basis \(E_1,E_2\), form
\[
    \begin{pmatrix}L+\dot L&-(C_0+k^2 t)/L\\ C_0&1\end{pmatrix},
          \qquad C_0=V+t-kP.
\]
In the original body coordinates the remaining third-harmonic horizontal part has two polar coefficients \(D=d+k\dot k/6,\ d(V+3t)\), and its vertical part is \(-dQ\cos3\theta+dP\sin3\theta\). These formulas follow by differentiating the same position (2), including the angular reparametrization.

Here are bounds with enough margin to track the apparent large spin at small \(k\). From (3)–(4) and \(0\le d\le .01/12\),
\[
 d|t|<3.51h,\quad |C_0|<21.1h,\quad |C_0+k^2t|<64h,
 \quad |d(V+3t)|<12.1h,\quad |D|\le 3h+k^2/4 .
\]
In the second estimate use \(C_0=(1-J^{-2})(V-kP)-3d^2J^{-2}V\), with \(1-J^{-2}\le6.01d\); then \(6.01(1.5+2)+3d(1.5)<21.1\). In the third, the sharper \(d|t|\le[2+(1+3d^2)1.5]h<3.501h\) gives \(21.1+12(3.501)<64\). Also \(|\dot L|\le18h+2k^2\),
\[
  |dP|\le d L |A_*|+.15h,\qquad
  |dQ|\le d |A_*|+.15h+.017k^2.
\]
For the latter use \(|d\dot k|\le(|k|/12)(18h+2k^2)\), without dividing by \(k\). These bounds compare \(X_r\) uniformly to an actual first harmonic:
\[
 \left|X_r-\{E_1\cos\theta+E_2\sin\theta+
                   N(A_1\cos\theta+A_2\sin\theta)\}\right|
       \le e_0:=3k^2+120h+.17k^2|A_*| .                           \tag{5}
\]
Indeed the first tangential error is at most \(2.5k^2+(18+64+21.1)h\). The third part is at most \((.25+.017)k^2+(3+12.1+.3)h+(1+L)d|A_*|\). These sum to the right side of (5).

At a zero of the displayed normal harmonic, the true speed is at most \(1+e_0\). At its largest absolute value, the approximating vector has length \(\sqrt{1+|A_*|^2}\). Comparing radial Gram entries of the two angles yields
\[
 B\le\sqrt{1+\epsilon}(1+e_0),\qquad \sqrt{1+|A_*|^2}\le B+e_0 .
\]
These apply also if \(A_*=0\). In the provisional region \(h\le1.0025\,10^{-6}B\) and \(|A_*|\le B+e_0\). Substitution in (5) gives
\(e_0\le .03+.000121B+.0017(B+e_0)\), hence \(e_0<.033,\ B<1.034\). Now integrate (4) from the *actual* flat rim:
\[
 r^4 k(r)^2\le36\epsilon\int_a^r x^3 B(x)J(x)\,dx
                 <9.34\,\epsilon\, r^4 .
\]
This strictly precludes a first \(|k|=.1\). It holds on the complete interval. Reinserting \(k^2<9.34\,10^{-6}\) in (5) gives \(e_0<.000155\), and the two preceding speed estimates now give \(|A_*|<.026\). Finally \(\dot N\cdot E_1=-A_1/L,\ \dot N\cdot E_2=-A_2\), directly from the true frame. Its endpoint spherical displacement is at most \(.026\log(b/a)<.028\). At both ends \(N\) is the actual disk normal. In particular this conclusion excludes all the indicated finite cuffs for an end inclination of .14 or for the actual core (1), which has \(|k|>.15\) at its inner radius. There is no assumption of a finite number of radial coefficients, bounded frame speed in material coordinates, or a circular first-harmonic plane in the interior. The obstruction concerns the three-harmonic spatial representation (2) and the static orbit; freely varying Cartesian surfaces and independent physical time fields are outside it.

## Releasing the obstructing coefficients with both ends really clamped

Here is a physical shape extension that no longer has (3)'s invariant. It is helpful to distinguish changing a measured harmonic of the mixed entry from rotating the chart before measuring it. Fix a closed interval \([u_0,v_0]\) strictly inside the real Enneper core. Its first form has \(g_{rs}=0,\ g_{ss}=G(r)\), and in its actual unit normal the angular second form has a nonzero first harmonic \(b(r)\cos s\), after a single constant choice of angular origin. This follows directly from the derivative of the Gauss map \(g'= -2c/z^3\): the Hopf quadratic differential is a nonzero real multiple of \(c\,dz^2/z^3\); on \(\partial_s\) this is a real multiple of \((c/r)e^{-is}\), with zero mean curvature. One may also compute \(N\cdot X_{ss}\) from (1). In particular \(b\) has a uniform nonzero lower absolute bound on this compact interval.

Perturb the actual Cartesian position by \(hN\), where \(h=p_3(r)\cos3s+p_5(r)\cos5s\). For each true perturbed loop use its increasing angular arclength divided by its own circumference to give it constant speed, fixing the material angle zero. This is an actual circle diffeomorphism for all sufficiently small \(p\), smooth in the profile coefficients. Its angular Gram is exactly radial, at finite perturbation. Write \(B_2,B_4\) now for the ordinary sine coefficients of the **new** \(g_{rs}\) in this angular convention. For the normal first variation, \(\delta g_{ss}=-2h b(r)\cos s\); the first-order correction to its angular coordinate is \(V_s=(b/G)h\cos s\), with \(V(0)=0\). The mean here is zero. The resulting mixed entry has the leading radial-derivative term \(G V_r\). Consequently its two coefficients as a function of \((p'_3,p'_5)\) have the principal matrix
\[
        b(r)\begin{pmatrix}1/4&0\\1/8&1/8\end{pmatrix}.             \tag{6}
\]
For instance \(\cos3s\cos s=(\cos2s+\cos4s)/2\); primitive constants do not contribute to these sine coefficients. The direct normal mixed variation contains \(h\) and the old second form, with no \(p'\). Here \(N\) is taken from the smooth original core; no differentiability is borrowed from a merely \(C^2\) arbitrary immersion.

This calculation gives nonlinear control of actual continuous profiles and both physical joins. After exact arclength reparametrization the position at radius \(r\) is a smooth function of \(r,s,p(r)\) alone, with no \(p'\). Its true angular derivative has the same property, and its radial derivative is affine in \(p'\). Thus the two finite Fourier functionals are exactly \(M(r,p)p'+d(r,p)\) on the full interval, where \(M(r,0)\) is (6) and \(d(r,0)=0\). Smoothness and the uniform lower bound give a uniformly invertible \(M\) for sufficiently small \(|p|\). Given small smooth target coefficient functions on an upstream compact subinterval, continue them as zero outside their support and reserve a separate downstream open interval. Solve
\[
               p'=M(r,p)^{-1}[\tau(r)-d(r,p)],\qquad p(u_0)=0 .
\]
Ordinary finite-interval existence and continuous dependence give actual small solutions through \(v_0\). At zero the derivative of the terminal value with respect to the target is
\(\delta p(v_0)=\int P(v_0,x)M(x,0)^{-1}\delta\tau(x)\,dx\), where \(P\) is the invertible fundamental matrix of the homogeneous linear equation. For each standard basis vector \(e_i\), put one additional target \(M(x,0)P(v_0,x)^{-1}e_i\,\chi(x)\) in the reserved downstream interval, with \(\int\chi=1\). The two resulting columns are the identity. The ordinary implicit function theorem solves the two downstream target amplitudes to give \(p(v_0)=0\) for each sufficiently small prescribed upstream profile (for example in \(C^2\)). The original target is zero on both endpoint neighborhoods; forward and backward ODE uniqueness there give \(p=0\) on these neighborhoods. The actual position, angular labels and all spatial two-jets at both ports are the original physical ones. The entire deformed strip still has exactly radial angular Gram under the static orbit, and locally arbitrary sufficiently small prescribed continuous \(B_2,B_4\) on the full upstream interval, with their two downstream corrections recorded rather than discarded.

This explicit enlargement removes (3)'s forced weighted-amplitude identity locally through a physical normal change, not a chart spin. It has not solved the other mixed harmonics, the remaining radial row, or the full two-cuff problem from one rigid end to the other at the finite visible angle. No all-surface reach, held motion, unmarked quotient or numerical refinement of that unfinished extension follows from (1) or (6). The completed geometric bounds for the different sphere in R1053/R1060 remain separate.
