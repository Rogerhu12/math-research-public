# R446. A finite exact Frenet deformation of the full marked annulus, with a boundary normal tube

For the fixed complete metric with identity `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`, the restriction to either closed material annulus \(1\le r\le r_0=51/50\) has an exact isometric deformation for every \(0\le B\le477/1000\). The annuli are embedded \(C^2\) surfaces with boundary. Each has reach at least \(81/200\) at every parameter. Between \(B=0\) and a certified interior parameter the chord between the two upper marked centers increases by more than \(2.06025\,10^{-6}\). Their different intrinsic image regularities identify the two centers under any ambient rigid motion. The endpoint marked images therefore have positive distance modulo ambient Euclidean motions.

The theorem concerns the bounded annuli. The four remaining material regions of a closed waist, the normal tubes across their joins, and the whole closed material-displacement threshold require estimates for the chosen extension.

## Position and exact fixed metric

Use the original rolled radius \(r_0\), spherical latitude \(\ell(\xi)=\sin(3\xi)/64\), unit tangent \(T_0=\cos\ell\, e_\theta(\xi)+\sin\ell\, e_z\), speed \(w=(\cos^2\ell+\ell_\xi^2)^{1/2}\), mean speed \(k\), and material angle \(du=w\,d\xi/k\), \(u(0)=0\). Write \(\lambda=\sqrt{k^2-1}\), \(L=\pi/3\). With \(T_{0,u}=kN_0\), the original oriented frame is \(F_0=(T_0,N_0,T_0\times N_0)\). The corresponding ruling slope is
\[
 \beta_0=-k\big[(\cos^2\ell+2\ell_\xi^2)\sin\ell+\cos\ell\,\ell_{\xi\xi}\big]/(\lambda w^3).
\]
On \(0\le u\le L\), let \(\chi=S((\min(u,L-u)-.09)/.23)\), where \(S\) is zero before 0, one after 1, and \(S'(x)=630x^4(1-x)^4\) between them. Set
\[
 \beta=\beta_0+\chi(A\beta_0+4B\cos(3u)),\qquad
 \beta(u+L)=-\beta(u).
\]
The scalar \(A=A(B)\) is determined below. The physical Frenet frame and center curve solve
\[
 T_u=kN,\quad N_u=-kT+\omega H,\quad H_u=-\omega N,\quad
 \omega=-\lambda\beta,\quad \gamma_u=r_0T.
\]
Here \(H=T\times N\), and the initial frame equals \(F_0(0)\). Set \(e=(-N+\lambda H)/k,\ n=e\times T\). In ruling coordinates \(s,u\) the flat position and its true spatial image are
\[
 q=r_0e_r(u)+s[e_r(u)-\beta e_\theta(u)],\qquad
 Y=\gamma(u)+s[e(u)-\beta T(u)].
\]
The identities \(e_u=T+\lambda\beta n,\ T_u=-e+\lambda n\) show by direct differentiation that \(DY\) sends the planar orthonormal vectors \(e_r(u),e_\theta(u)\) to \(e,T\). The determinant in ruling coordinates is \(J=r_0+s(1-\beta'+\beta^2)\). The regularity estimates below give \(J>0\), positive radial discriminant and degree one on each material circle, so the same formula defines a single-valued position on the whole material annulus. At its four original marked disks the added height is the original normal height function \(b\). On \(|u-jL|\le.09\) the complete material ruling data agree with the original up to a fixed proper rigid motion of each neighborhood. The small marked supports are contained there. At the endpoints \(\pm.09\) around a symmetry angle, \(|\beta_0|\le12.3(.09)\), \(|s|<.029\); the planar polar angle is within .033 of that endpoint. The marked disks of radius .003 about the specified symmetry axes lie strictly between the two rulings. Hence \(X=Y+bn\) has exactly its original full Gram tensor on the marked disks, including its mixed coefficient. The unmarked region has its original planar tensor.

## Closure and the finite branch

Let \(Q=F(L)\operatorname{diag}(1,1,-1) F(0)^\top\). Reversing the sign of \(\omega\) on alternate cells sends \(T\) to \(QT\), \(N\) to \(QN\), and \(H\) to \(-QH\). If \({\rm tr}\,Q=0\), the orthogonal matrix \(Q\) has eigenvalues \(-1,e^{i\pi/3},e^{-i\pi/3}\). Thus \(Q^6=I,\ \sum_{j=0}^5Q^j=0\). Both the frame and the integrated spatial position close with their required derivatives.

For the validated shooting equation put \(U=FF_0^\top\). Its coefficient in \(U'=U[\delta\omega T_0]_\times\) is linear in \(A,B\). At the endpoint \(Q=U(L)Q_0\) with \(Q_0=R_z(L)\operatorname{diag}(1,1,-1)\). The consumer computes the ordered exponential through total parameter degree four by multiplying the actual ordered series on 2048 native \(\xi/L\) cells. For each cell the one-letter term is integrated with a fourth-order interval Taylor remainder. Every higher local word is enclosed by the ordered simplex volume \(h^j/j!\) times the interval products of its actual coefficients. With \(m=|A|m_A+|B|m_B\), and \(m_A,m_B\) the respective integrated operator norm majorants, the omitted trace and its \(A\)-derivative are bounded by \(3m^5/[5!(1-m)]\) and \(3m_A m^4/[4!(1-m)]\). Sums of absolute word bounds give these inequalities directly.

On the whole rectangle \(-.07\le A\le.04,\ 0\le B\le.477\), the derivative lies strictly between .00149588 and .00165523. The left and right edge traces are respectively below \(-.00008521\) and above .00006504. Therefore there is exactly one smooth root for each \(B\), with \(A(0)=0\). Sixty-four closed \(B\)-intervals enclose the complete graph of roots by signed bisection. At the transverse line
\[
 1+A=\mu\cos(.45),\qquad B=\mu\sin(.45)
\]
a separate directed propagation gives trace below \(-2.26131\,10^{-9}\) at \(\mu=1.094494\) and above \(2.12253\,10^{-9}\) at \(\mu=1.094497\). The root in between belongs to the proved branch.

Let \(p=\gamma(L)-\gamma(0)\), with \(e_0=e(0)\). The physical marked chord vector for the two centers at \(r=1.01\), angles \(0,2L\), is \((I+Q)p-.01(Q^2-I)e_0\). Both height functions vanish at their centers. A fourth-order directed local frame Taylor propagation, enclosing the fifth term on the full cell, bounds the difference of the two chord norms on the entire \(\mu\) bracket in \([.00000206025913624,.00000208098805564]\). Squaring the two norms first preserves their common baseline and bounds the difference without subtracting two separately rounded lengths. The four distinct second-derivative Hölder exponents are unchanged by the local rigid motions. Rigid motions preserve these signatures and the distances between their centers. Compactness of the orthogonal group and boundedness of near-minimizing translations give the stated positive quotient distance.

## Embeddedness and reach including the boundary

On every material radius and every parameter, the ruling discriminant exceeds .22236 and \(J>.21290\), with bare principal curvatures \(0\) and \(\lambda(1+\beta^2)/J<1.975\). The half-circle bound \(\int|\delta\omega|\,du<.07251\) uses the three identical absolute budgets along the shorter path from 0 to any generator. The relative rotation along that path differs from \(I+[\int\delta\omega T_0]_\times\) by at most \(m^2/(2(1-m))\) where \(m<.07251\). The angular axis \(T_0\) has vertical component below .016. The original isometry sends a unit material vector to a tangent with vertical component below .082, including the mark gradient on protected neighborhoods. This follows from \(|\ell|\le1/64,\ |\ell_\xi|\le3/64,\ e=(-N+\lambda H)/k\). The original marked horizontal derivative differs from the identity by less than .009 as in the earlier finite-collar proof. On the bare strip the comparison is made in the material basis at the *current* ruling foot, which has the same two original frame estimates. On each mark it is an actual constant rigid rotation. Consequently
\[
 \|D(\Pi X-\mathrm{id})\|
 <.009+.07251(.016+.082)+\frac{.07251^2}{2(1-.07251)}<.0191 .
\]

The shortest material path avoiding the inner unit disk consists of a straight chord or tangent segments joined by an inner-circle arc. For material chord \(d_0\), path length \(l\le\pi d_0/2\). The space chord \(d\ge d_0-.0191 l\) proves injectivity. If \(d<.81\), then \(d_0<.836\), and the ratio of the inner replacement arc to its chord is at most 1.033 by \(\sin(1.033x)\ge1.033x-(1.033x)^3/6\) on \(x\le.418\). Hence \(l/d\le1.033/(1-.0191(1.033))\). The space acceleration along each unit-speed material straight segment has norm at most \(1.975+.136\). The extra .136 follows from the unchanged mark bounds \(\|D^2b\|<.135208,\|Db\|<.000116,|b|<5.666\,10^{-9},\|D^2n\|<7913.383\). Along the unmarked inner circle the normal and unit tangential-plane accelerations are orthogonal, giving the common upper bound \(\sqrt{1+1.975^2}\).

At a nearest point \(X(p)\), the projection of every initial forward admissible velocity on the displacement to the exterior point is nonpositive. This includes both boundary normal cones. Two different nearest points of distance \(s<.405\) would give \(d<.81\) and, by integration along the tangent-continuous material path,
\[
 \frac{d^2}{2s}\le \frac{\sqrt{1+1.975^2}}2\,l^2 .
\]
The directed product of the right-hand factor with \(2(.405)/d^2\) is below .99528. This contradiction proves the uniform reach bound.

## Reproduction

Run the exact registered consumer from the topic's scripts directory.

```sh
node 3f95_strong_waist_dyson_frenet_rolled_collar.cjs 2048
```

Consumer `9235f159b4d2b88d9eee9738168fda8b8240afd6` locks the directed arithmetic and Taylor-jet kernel (SHA-256 `35a8f9449e4038221196b73b8fb5e0f657d4feff92702d37f2fc1f40f0b6686b`). The independent direct frame integration `b2253404c72df6915f6b42d7afb554b25b282c0a` gives observed marked chord change \(2.07064040647\,10^{-6}\) at 1536 physical steps. The earlier exact finite trajectory with only translations on the protected neighborhoods has its own definition and smaller endpoint chord change. [Original annulus and marked metric](../notes/2026-12-01-3f95-finite-isometric-embedded-marked-collar.md) · [Original tangent and nearest-boundary estimates](../notes/2026-12-01-3f95-moving-marked-annulus-boundary-reach.md)
