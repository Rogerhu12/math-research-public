# The full latitude frame of a positive-curvature band bounds the length available for a large opening tilt

Let a true regular annulus in three-space realize the rotational metric \(ds^2+r(s)^2du^2\) with \(2\pi\)-periodic \(u\). Its spatial embedding need not have rotational symmetry. Suppose its principal curvatures are bounded in absolute value by \(B>0\), as is necessary for reach at least \(1/B\). At any latitude with positive intrinsic \(K=-r_{ss}/r\), put \(Z=r_s^2,\ \mu=(B+K/B)/2,\ \epsilon=(B-K/B)/2\). Then
\[
 \operatorname{dist}\!\left(\sqrt{Z+r^2\mu^2},\,\mathbb Z\right)\le r\epsilon .
\]
This tests the actual frame along one entire closed latitude. It needs \(C^2\) position, a twice differentiable radial radius with the displayed Gauss identity, and the first and second fundamental forms on that latitude.

Indeed in the true oriented orthonormal frame \(U=F_s,T=F_u/r,N\) at fixed \(s\),
\[
 U_u=r_sT+r\,II(T,U)N,\quad
 T_u=-r_sU+r\,II(T,T)N,\quad
 N_u=-r\,II(T,U)U-r\,II(T,T)T .
\]
Here \(II=\langle F_{ij},N\rangle\) in the indicated frame. Positive \(K\) means both principal curvatures have the same sign \(\sigma\) along the entire circle and magnitudes in \([K/B,B]\). Replacing \(II\) in the ODE by \(\sigma\mu I\) gives a constant body generator of rotation speed \(\sqrt{Z+r^2\mu^2}\). The axial-vector norm of the body generator error is \(r|(II-\sigma\mu I)T|\le r\epsilon\). The true frame returns after \(2\pi\). The rotation angle of the constant-generator endpoint relative to the identity is bounded by the integral of this error by the bi-invariant rotation-angle metric (differentiate the relative rotations). Dividing by \(2\pi\) gives the formula.

If the radial foliation reaches one true planar circular collar covered exactly once, the integer set in the first formula can be replaced by the **odd integers**. The loops of oriented material frames vary continuously with the radius. On that flat collar the frame turns once in \(SO(3)\), so its lift from the identity in the double cover \(SU(2)\) ends at \(-I\) at every latitude. The constant-generator lift has quaternion angle \(\pi \sqrt{Z+r^2\mu^2}\). Its round unit-quaternion distance to \(-I\) is \(\pi\operatorname{dist}(\sqrt{Z+r^2\mu^2},2\mathbb Z+1)\), and the integral error of the two lifted flows is at most \(\pi r\epsilon\). This parity information persists without any spatial rotational symmetry. In the explicit 3.34–3.65 comparison below the maximum allowed winding remains three. Near a radius of two the parity can exclude a spurious even winding.

## The large opening also excludes the original nearly horizontal two-mode central profiles

Use units \(B=1\), the actual flat tilted inner opening of radius \(a\in[2.095,2.175]\) centered at height 3.04, and the static flat outer opening \(b=3.65\), at height zero. Suppose a monotone radial metric contains a central interval from 2.19 to \(R\in[3.34,3.65)\) that is the comparison graph with \(|h_r|\le.004\). Its starting \(Z_R\) at the outer tail is at least \(1/(1+.004^2)\) and at most one. We show that the entire intrinsic radial path remains much shorter than the required \(3.04+a\ge5.135\), even when the missing bridge can be nonaxisymmetric. The same hypotheses with \(b=3.4\) were already excluded by the [intrinsic estimate](R940-two-prescribed-angular-Dirichlet-modes-fit-on-a-short-physical-annulus-with-a-uniform-gap-to-every-other-mode.md) using \(|K|\le1\) alone.

On the outer tail consider \(Z\le1\). For \(K>0\), the comparison rotation speed plus its error is at most
\[
 r\mu+\frac{Z}{2r\mu}+r\epsilon\le3.65+1/3.34<4 .
\]
Thus the integer allowed by the frame inequality is at most three. The lower end of its interval is at most three. Squaring \(\sqrt{r^2\mu^2+Z}\le3+r\epsilon\) gives
\[
 K\le\frac3r-\frac{Z}{r(r+3)} .
\]
For \(K\le0,\ 0\le Z\le1\), the same inequality holds directly. Since \(dZ/dr=-2rK\), comparison from \(R\) yields the explicit lower envelope
\[
 Z(r)\ \ge\
 F(r)=(r+3)^2\left[\frac{Z_R}{(R+3)^2}+\frac6{r+3}-\frac6{R+3}\right].
\]
Where \(Z\le1\) this follows by differentiating \(Z/(r+3)^2\); where \(Z>1\) the decreasing positive part of \(F\) is already below one. The inequality is also automatic after \(F\le0\). The flat outer opening and \(|K|\le1\) give the second lower bound \(Z(r)\ge r^2-q^2,\ q=\sqrt{3.65^2-1}\). The positive root of \(F\) is
\[
 r_* = R+\frac{Z_R/6}{1-Z_R/[6(R+3)]}.
\]
It exceeds \(q\): on the specified interval the expression increases in both \(R\) and \(Z_R\) (the negative contribution to its \(R\) derivative is less than .001). At \(R=3.34,\ Z_R=1/(1+.004^2)\), the first expression exceeds 3.5111, whereas \(q<3.5105\). Both comparisons follow by squaring positive rational quantities. Between \(R\) and \(r_*\), \(F'=-6+2F/(r+3)<-5.68\), whence \(F(r)\ge5.68(r_*-r)\). Also \(r_*-R<.172\). Thus the radial integral up to \(\min(r_*,b)\) is bounded by \(2\sqrt{.172/5.68}<.35\). The rest is at most \(2\sqrt{(b-q)/(2q)}<.29\), using \(r^2-q^2\ge2q(r-q)\). In particular \(Z\) cannot vanish anywhere in the tail, and its **whole** meridian length is less than .64.

The inner tail beginning at the genuine flat opening has \(Z\ge1-(2.19^2-2.095^2)>.59\), and hence length below .124. The central interval has length at most \((3.65-2.19)\sqrt{1+.004^2}<1.461\). Every point of the inner circle has a radial path to the outer circle of length less than 2.225. The inner circle actually contains a point of height \(3.04+a\) while the entire outer circle is at height zero. This contradicts the length bound irrespective of the angular registration. The calculation excludes the stated **exact** monotone-radius and nearly horizontal central interval for the large as well as the small hard pair. It uses the two actual bound signs of the shape operator and the closedness of a full latitude. A single \(C^0\) relative metric error does not transfer these pointwise curvature identities, and paths that reach a different radius range or turn before the stated central interval are not covered.

## A different spectral choice releases physical width

Two adjacent central bending frequencies \(n,n+1\) still produce angular order one in their product. In the short radial construction replace the first two Dirichlet energies by \(n^2,(n+1)^2\), choose \(T=\pi/\sqrt c\) for an integer nonsquare \(c>(n+1)^2\), and keep the reference potential \(1/4\). The Cauchy overlap proof applies verbatim. The fixed-radius compression limit of that construction is
\[
 \frac{n(n+1)}{(n-1)(n+2)}
 \prod_{m\ge3}\frac{cm^2+1/4}{cm^2-3/4}.
\]
For \(n=6,c=53\) it is below \(1.05\exp(.4/(53-1/12))<1.059\). The other integer angular frequencies remain separated on the finite central interval. The actual meridian beyond it and its hard terminal pose still need to be constructed; no curvature or distance conclusion about that new complete body follows from the compression factor alone.
