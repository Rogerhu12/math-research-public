# A macroscopic pole stroke forces the waist to leave every fixed conormal cap

**Proved.** Give the closed sphere the fixed two-mode metric of [R1594](R1594-one-thick-matched-sphere-and-the-waist-antipode-obstruction.md) and use its actual initial diameter $D_0$. Let a $C^2$ isometric embedding have reach at least $.1D_0$ and increase the chord between its two material poles by at least $4.71$, as prescribed in [R1599](R1599-two-finite-parabolic-caps-on-the-thick-matched-sphere.md). Along its material waist let $T$ be the unit angular tangent and $E$ the unit meridian tangent, oriented from the lower to the upper pole. For every fixed unit vector $e$ there is a waist point with $E\cdot e<7/8$. More quantitatively,
$$
 \oint_{\rm waist}|II(E,T)|\,dl>4\arccos(7/8)>2.02,\qquad
 \oint_{\rm waist}II(E,T)\,dl=0 .
$$
Thus each sign contributes more than $2\arccos(7/8)$ to the absolute integral. In particular a spatial reflection fixing the whole equator and interchanging the two material hemispheres cannot realize this stroke. These conclusions allow independent rigid poses and shapes of the two polar caps. They bound the required bending of the intervening material annulus. Its complete isometric realization remains open.

## The waist fits in a ball whose radius is smaller than its intrinsic circle radius

Write $s$ for proper distance up a meridian, $S$ for its distance from a pole to the waist, and $r_W$ for the intrinsic waist radius. The exact input has $S<6.941$ and $5.693<r_W<5.754$. The initial equatorial circle implies $D_0\ge2r_W$. [R1594](R1594-one-thick-matched-sphere-and-the-waist-antipode-obstruction.md)

The initial half pole chord is greater than
$$
 .16875+.5(.297)+(2.9561-1.25)(.297)+.5(.16)
       +(4.364-3.4561)(.16)+1.45=2.4992257 .
$$
The first summand is the parabolic cap rise. On the first slope drop the vertical component of the unit meridian tangent is a convex combination of the values corresponding to the increasing parabolic slope and the first cone slope $>.297$. The smaller cone slope bounds the rise per unit radius from below. The second drop likewise has slope at least its smaller cone slope $>.16$. The other summands use the two exact radial cone lengths, their lower bounds, and the turn rise $>1.45$. [R1588](R1588-two-slope-drops-match-physical-modes-two-and-three-on-a-mirrored-sphere.md) and [R1599](R1599-two-finite-parabolic-caps-on-the-thick-matched-sphere.md)

Let $d$ be the terminal pole chord. Thus $d>9.7084514$. Every waist point has a meridian arc of length $S$ to each pole. The mean of the squares of its Euclidean distances to the poles equals its squared distance from the pole midpoint plus $d^2/4$. The whole spatial waist lies in the midpoint ball of radius $R=(S^2-d^2/4)^{1/2}$. Direct squaring yields
$$
 R/r_W<\sqrt{6.941^2-(9.7084514/2)^2}/5.693<.872<7/8 .
$$
This ball bound is independent of the choice of projection plane.

## Full curvature gives an upper bound on the total turning of the waist

Write $p=r_s$, so $0\le p\le1$ on the increasing-radius half and $p=0$ on the waist. Fix a continuous normal $N=E\times T$ in the annulus and set $(\ell,m,n)=(II(E,E),II(E,T),II(T,T))$. Angular brackets denote the uniform angular average. The two Codazzi equations give
$$
 (r^2\langle n\rangle)_s=rp\langle\ell+n\rangle,\qquad
 (r^2\langle m\rangle)_s=0 .
$$
Indeed $rn_s=m_q+p(\ell-n)$ and $rm_s=\ell_q-2pm$. These equalities hold weakly for $C^2$ embeddings: commute distributional mixed derivatives of the $C^1$ orthonormal frame on each open annulus, or equivalently integrate the smooth frame identities against a test function after local mollification. Angular periodicity cancels both angular divergence terms. The averaged right sides are continuous, so the integrated identities hold at each ordinary latitude. Boundedness of $II$ and $r=0$ fix the pole terms to zero.

Take $C=5/r_W$. Reach gives $|k_i|\le 10/D_0\le C$. At Gaussian curvature $K$ one has $|\ell+n|\le C+K/C$ by the two inequalities $(C\pm k_1)(C\pm k_2)\ge0$. Integrating the first equation and using $K=-p_s/r$ yields the pointwise-in-latitude bound
$$
 |r^2\langle n\rangle|\le Cr^2/2+(1-p^2)/(2C).
$$
The interior of the adjoining final turn has $K>0$ in a connected full angular annulus. Its definite second form therefore has one sign, which persists weakly on the limiting waist. Since this latitude is geodesic, $dT/dl=nN$ and its total absolute curvature is $2\pi r_W|\langle n\rangle|$. At $p=0$ this is at most $\pi(5+1/5)=5.2\pi$. The second averaged identity gives the asserted exact signed mixed integral.

## Odd turning number of the projected material tangent

Suppose $E\cdot e\ge c=7/8$ on the waist. Orthogonality of $T,E$ gives $|T-(T\cdot e)e|\ge c$, so the projection into $e^\perp$ is a regular closed plane curve. Its signed angle derivative is
$$
 \alpha'(l)=\frac{(T\times T_l)\cdot e}{1-(T\cdot e)^2}
            =\frac{n\,E\cdot e}{1-(T\cdot e)^2}.
$$
It has one sign, and $|\alpha'|\le |n|/(E\cdot e)\le |n|/c$.

The waist frame $(E,T,N)$ is a loop representing the nontrivial element of $\pi_1(SO(3))$. Indeed all the positive-radius latitude frames from this loop to a small polar circle are homotopic; at the pole the frames converge uniformly in angle to the fixed polar tangent frame rotated once. When $E$ stays in the open hemisphere about $e$, deform it to $e$ by normalized linear interpolation. Project $T$ orthogonally to the varying first column and normalize to construct the second column. This is well-defined throughout: no interpolated first column can be parallel to $T$, since its scalar product with the original $E$ is strictly positive. At the end, the second column is the normalized plane projection of $T$. A loop of frames with fixed first column and with the second making $k$ complete turns has class $k\bmod 2$ in $SO(3)$ (lift the rotations to unit quaternions). Hence the planar turning number is odd.

Its absolute total angle is at most $5.2\pi/c<6\pi$. With monotone tangent angle the only possible odd winding is $+1$ or $-1$. A closed regular plane curve with monotone tangent angle covering one turn traverses its convex boundary once. One can see this directly by taking any tangent as the horizontal direction: signed height above that tangent first increases and then decreases to its initial value, hence that tangent is supporting. Straight segments cause no change to this conclusion. The projected boundary lies in a disk of radius $R$, so its perimeter is at most $2\pi R$ by the planar perimeter-width formula. But its projected length is at least $2\pi r_W c$. The strict midpoint-ball bound contradicts this. This argument also covers a reflected placement of either polar disk.

## Integrated mixed curvature

On the geodesic waist $dE/dl=mN$. Thus its spherical conormal curve has length $L=\oint |m|\,dl$. Suppose $L\le4\arccos c$. Choose endpoints $A,B$ dividing that spherical curve into two parameter arcs of equal length (the constant case is immediate). They are not antipodal. For any point of either arc, let $a,b$ be its spherical distances to $A,B$ and $\delta$ their mutual distance. Then $a+b\le L/2$, $|a-b|\le\delta$. Its scalar product with $e=(A+B)/|A+B|$ is
$$
  \frac{\cos a+\cos b}{2\cos(\delta/2)}
  =\frac{\cos((a+b)/2)\cos((a-b)/2)}{\cos(\delta/2)}
  \ge\cos(L/4)\ge c .
$$
This contradicts the directional result. A planar reflection that realizes the material hemisphere interchange has $E$ in its constant negative eigendirection all along the waist, so it is excluded. No smoothness of the time parameter or restriction on angular frequencies has been used. [Two-sided finite-position and boundary-tensor computations](../notes/2026-12-10-r1608-mixed-caps-and-framed-annuli.md)
