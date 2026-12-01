# R449. An exact finite deformation of the marked b11c annulus with positive circular normal curvature and a radius-.74 normal tube

For the same fixed metric \(\mathtt{b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db}\), both material annuli \(1\le r\le R=51/50\) admit an exact \(C^2\) embedded isometric family indexed by \(1/10\le f\le1/5\). The circular normal curvature on the outer rim is positive at every material angle, at every parameter. The unmarked region has absolute principal curvatures below .117794. The annulus including the original normal marks and its two boundary circles has reach at least \(37/50\). A chord joining two distinguished upper markers shortens by more than \(5.17709\,10^{-6}\); the two endpoint images are noncongruent.

These are bounded physical inputs for the same fixed six-chart problem. A closed extension must still pay its own full metric residual, normal tube, diameter and material displacement.

## Exact position and periodic closure

Retain R446's \(\ell(\xi)=\sin(3\xi)/64,\ w=(\cos^2\ell+\ell_\xi^2)^{1/2},\ du=w\,d\xi/k,\ \lambda_0=\sqrt{k^2-1}\), its original ruling slope \(\beta_0\), and \(L=\pi/3\). Use the \(C^4\) step \(S\) with derivative \(630x^4(1-x)^4\) between zero and one, constant past the two endpoints. On \(0\le u\le L\), let \(g=S((u-.04)/.11)\) and define
\[
 C=1-g+fg,\quad B=(1-g)\beta_0+g b\sin(3u),\quad \lambda=\lambda_0 C,\quad \beta=B/C .
\]
Only \(f\) is a motion parameter. The scalar \(b=b(f)\) is fixed by closure. Extend \(\lambda\) evenly and \(\beta\) oddly at both reflection axes. Begin with \((e,T,n)=(e_x,e_y,e_z)\), \(\gamma(0)=R e_x\), and integrate
\[
 e'=T+\lambda\beta n,\quad T'=-e+\lambda n,\quad n'=-\lambda(\beta e+T),\quad\gamma'=RT .
\]
Use material and physical rulings \(q=R e_r+s(e_r-\beta e_\theta)\) and \(Y=\gamma+s(e-\beta T)\). Direct differentiation sends the planar frame \(e_r,e_\theta\) at the ruling foot to the orthonormal spatial frame \(e,T\). The bare Gram is exactly planar. The original normal bump \(b_j(q)n\) on each of the four marked disks supplies the complete marked tensor, including its mixed term. Indeed \(\lambda,\beta\) agree identically with the original data for \(|u-2jL|\le.04\). At \(|u-2jL|=.04\), the original derivative bound \(12.3\) gives \(|\beta_0|\le.492\), hence \(|s|<.021\) and the physical-material polar angle shift is below .011. The whole radius-.003 support fits strictly between the two protected rulings. Uniqueness for the frame ODE gives a proper rigid motion of the original marked patch. The positive material Jacobian and positive radial discriminant below give a degree-one global parametrization on every material circle.

Let \(M_0,M_L\) be reflections in the affine planes through \(\gamma(0),\gamma(L)\), perpendicular respectively to \(T(0),T(L)\). Reflecting the arc and reversing its parameter acts on \(e,T,n\) by \(Me,-MT,Mn\). The even and odd extensions satisfy the same frame equations, including the position derivative. The closure equation is \(T(0)\cdot T(L)=1/2\). The planes then meet at an angle \(\pi/3\), so their product is an affine rotation through \(2\pi/3\). Its third power is the identity, proving closure of the integrated positions and frame with matching derivatives. No translation period is omitted.

## Uniform root and marked chord

Put \(S_0 e_r=e,\ S_0 e_\theta=T,\ S_0e_z=n\). Then \(S_0'=S_0[\omega]_\times\), \(\omega=\lambda_0(C e_r-B e_\theta)\), a horizontal angular velocity affine in \(f,b\). The residual \(e_y\cdot(S_0(L)-I)e_\theta(L)\) contains only even-degree ordered products. Its two-letter term is exactly
\[
 -\int_{0<u<v<L}(\omega(u)\cdot e_x)(\omega(v)\cdot e_r(L))\,du\,dv .
\]
The consumer computes all nine coefficients on 512 cells in the original spherical variable. Across cells it multiplies the Taylor-enclosed one-letter means. Within each cell it uses the actual coefficient boxes times half the squared cell width. If \(m_i\) majorize the three integrated coefficient norms and \(m=m_0+|f|m_1+|b|m_2\), the absolute omitted even tail is bounded by \(m^4/[24(1-m)]\), and its \(b\)-derivative by \(m_2m^3/[6(1-m)]\). These follow by bounding ordered products and marking one differentiated factor. All trigonometric values, roots, rational partitions and Taylor remainders are outward enclosed.

On 128 adjacent closed \(f\)-intervals, the residual has opposite signs on a pair of enclosing \(b\)-edges and its derivative lies in \([.00004188456,.00006417612]\). At common \(f\) endpoints the brackets are verified to be contained in both uniqueness rectangles. Hence a single smooth root continues throughout the stated interval. A separate order-four enclosure of the actual matrix and position integration gives endpoint \(b\)-brackets \([.30984,.30986]\) and \([.69024,.69026]\). For the first two distinct marked centers \(p=\gamma(0)-.01e(0)\) and its rotation through \(2\pi/3\), the chord has length \(2|T(L)\cdot(\gamma(L)-p)|\): \(p\) lies in the first mirror plane; its distance to the intersection axis is \(|T(L)\cdot(\gamma(L)-p)|/\sin L\). The two chord lengths are respectively in \([1.74936928032,1.74936929284]\) and \([1.74936408209,1.74936410323]\). Both bumps vanish at the centers. The distinct Hölder exponents identify their centers, so their distance change rules out congruence even after reflection.

## Both principal curvatures and the complete boundary normal cone

Throughout the full radius and parameter domain the ruling discriminant exceeds .5089684 and \(J=R+s(1-\beta'+\beta^2)>.6707418\). The bare second form has one zero eigenvalue and one \(\lambda(1+\beta^2)/J<.117794\); in particular the rim's unit circular normal curvature is \(\lambda/R>0\). The integral of \(\|\omega\|\) on each of the six congruent angular cells is below .019373. Along the shorter path from zero to any foot the budget is \(d<.05812\). The horizontal projection of the linear ordered term vanishes on horizontal inputs. This yields \(\|D(\Pi Y-\mathrm{id})\|\le d^2/[2(1-d)]\). On marks add \(\|Db_j\|+|b_j|\|Dn\|\), using R446's .000116 and \(5.666\,10^{-9}\) bounds and the current bare curvature. The resulting estimate on the entire annulus is \(\epsilon<.001910\), giving injectivity by the intrinsic planar detour factor \(\pi/2\).

Suppose two points at Euclidean distance \(d_X<1.48\) were nearest to the same exterior point at distance \(t<.74\). Their planar material chord is shorter than \(1.48/(1-\epsilon\pi/2)<1.48446\). The shortest material path has length at most \(1.14\) times that chord: replace only the part cut by the inner unit disk by its minor arc and use \(\sin(1.14x)\ge1.14x-(1.14x)^3/6>x\) for \(0<x\le1.48446/2\). Hence the path length is at most \(1.14d_X/(1-1.14\epsilon)\). Along its straight pieces the bare physical acceleration is below .117794, with an additional .136 on the protected marks by the original mark second derivative estimates. The intervening circular arc is unmarked; its orthogonal intrinsic and normal components give acceleration at most \(\sqrt{1+.117794^2}\). The initial path velocity is admissible, so the projection on the displacement to a nearest exterior point is nonpositive even at either boundary. Integration along this tangent-continuous path gives
\[
 1\le t\sqrt{1+.117794^2}\,[1.14/(1-1.14\epsilon)]^2<.97259,
\]
a contradiction. This proves the stated two-sided reach including both edges.

The complete directed calculation runs with \(\mathtt{node\ 3f95\_strong\_waist\_positive\_variable\_collar.cjs\ 512\ 128}\). Its source binds the original R446 frame and Taylor kernel by SHA-256. [Directed consumer at 11531061](../scripts/3f95_strong_waist_positive_variable_collar.cjs) · [Original normal-mark bounds and rectangular Frenet family](R446-finite-frenet-isometric-marked-annulus.md)
