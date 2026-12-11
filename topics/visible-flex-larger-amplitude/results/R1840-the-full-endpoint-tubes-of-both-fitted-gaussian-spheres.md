# The full endpoint tubes of both fitted Gaussian spheres

**Status: proved for both endpoints of each actual physical input.** In each of the two R1824 angular fits, words 0 and 2, both closed physical endpoints have reach at least $.333$. Their true initial diameter, the material witness and their signed volume difference were bounded in R1832. Consequently both actual pairs have the same first fundamental form at the two ends, embedded $C^2$ endpoint images that differ modulo all Euclidean motions, material displacement exceeding $.2D_0$, and endpoint reach greater than $.1D_0$. The intervening metric and tube in the fits remain open. These are the two Gaussian-bump mothers with shear entry near $.0004$.

## The offset test

Put $W=\operatorname{diag}(1,1,.12)$ and $r_*=.333$. We check on each oriented sphere $F$, with its outward unit normal $n$, that
$$
 |S_F|<1/r_*,\qquad (WF)\cdot n>r_*\,n\cdot Wn. \tag{1}
$$
For $|s|<r_*$, the differential of $F_s=F+s n$ is nonsingular and the same continuously oriented unit normal is $n$. At every point $(W F_s)\cdot n>0$. Each nonzero orbit of $y'=Wy$ crosses the ordinary unit sphere exactly once, since the norm increases strictly from zero to infinity. Projection along these orbits is a local diffeomorphism from each $F_s$ to the sphere. Compactness and connectedness make this covering a diffeomorphism. On a fixed orbit parameterized by $\exp(aW)y_0$, differentiation with respect to $s$ gives $a'(s)(WF_s)\cdot n=1$, since material gauge terms are tangent. Thus all the offsets are mutually disjoint and embedded. Every nearest point to a compact regular surface lies on its normal ray. This proves unique projection at distance below $r_*$.

## The compact latitude interval in the two actual ambient frames

Let $P=X+Y$ and $M=X-Y$ be the true unboosted maps of R1832, and write
$$
 \widetilde P=CP+SM,\qquad \widetilde M=S^\top P+DM,\qquad
 C=(I+SS^\top)^{1/2},\quad D=(I+S^\top S)^{1/2}.
$$
$S$ denotes the complete frozen binary64 matrix of the chosen word. The physical maps are isometric to one another by the finite boost identity. For every $0\le x\le4$ the directed producer uses each exact $S$, enclosing both positive square roots through the same three matrix Taylor terms and norm remainder as R1832. In the moving $(e_r,e_q,e_z)$ basis it adds to the unboosted position, first and second derivatives their small actual linear perturbations. The derivative vectors are first computed as Cartesian derivatives expressed in that moving basis. Rotating each vector to the fixed world frame before applying the matrix is therefore exactly the derivative of the boosted physical position.

With $U=F_x,V=F_q,N=V\times U$, the support test is
$$
 (WF)\cdot N\,|N|>r_*\,N\cdot WN.
$$
We test $|N|>0$ and $(WF)\cdot N>0$ separately. For both signs the two leading diagonal entries and determinant of
$$
 r_*^{-1}\begin{pmatrix}U\cdot U&U\cdot V\\U\cdot V&V\cdot V\end{pmatrix}
 \ \pm\ \frac{1}{|N|}\begin{pmatrix}N\cdot F_{xx}&N\cdot F_{xq}\\N\cdot F_{xq}&N\cdot F_{qq}\end{pmatrix}
$$
are strictly positive. Every physical azimuth is included, allowing the minute off-diagonal asymmetries of the actual matrices. On $x<0$ use $F(-x,q+\pi)=-F(x,q)$, which holds for both unboosted maps, and hence after every linear boost. This transformation preserves (1). The eight compact bands, four per word, cover all their closed latitude and azimuth intervals. None of the three separate tests left an unresolved box.

## The remaining latitudes and the two limiting poles

On $4\le x\le8$, $8\le x\le16$ and $x\ge16$, a separate directed budget proved the stronger unboosted inequalities $|S|<2.94$ and $(WF)\cdot n>.48\, n\cdot Wn$ on the original unboosted pair. The $M$ check is equivalent to the $P$ check by its quarter-turn isometry in the unboosted frame. Each finite interval contains 1024 closed meridian cells. The tail uses 64 closed ranges of $k=hG^2$, down to zero, together with the complete polar material radius interval and all angular values.

For clarity, write $r=1/G$, $u=G'/G$, and $B=P_{\rm mer}(\infty)$ for the positive limit of the material profile. The compactified profile is analytic in $T=\tanh x$ and has $P_{\rm mer}=B+O(e^{-2x})$. The tail enclosure gives $.56\le u\le.58$. The comparison follows from $u'=V-u^2$ and strict inward derivatives at both trapping boundaries, with the initial value strictly between them at $x=16$. Direct compactified derivative bounds establish $V=P_{\rm mer}^2-P_{\rm mer}'/2\le B^2$, with $P_{\rm mer}>0$ there. Comparison for the positive increasing solution $G''=VG$ bounds $G(x)$ by $\max(G(16),G'(16)/B)e^{B(x-16)}$. If $M_1$ bounds the compactified derivative, then $\int_{16}^\infty (B-P_{\rm mer})\,dx\le M_1e^{-32}$. Since $h'/h=-2P_{\rm mer}$, the resulting upper bounds for $k$ are $.036341$ and $.036325$ for words 0 and 2.

The caps are spatially $C^2$ at their actual tips. In detail $V-B^2=O(e^{-2x})$, and $(u-B)'=-(u+B)(u-B)+(V-B^2)$ implies exponential decay of $u-B$. The first and second spatial derivatives also decay by this equation and analyticity of the compactified coefficients. Now $(\log k)'=2(u-P_{\rm mer})$ is integrable with decaying derivatives. Hence $k$ has a finite positive limit, with decaying first and second $x$ derivatives. The meridian coordinate satisfies $r_x=-ur$, so for any such scalar $k$ the quantities $rk_r$ and $r^2k_{rr}$ tend to zero. The axisymmetric height has $z_r=-Lr/u$. The anisotropic height is a constant multiple of $r^2 k(u+P_{\rm mer}/2)\cos(2q)$. It therefore equals a homogeneous quadratic in $(r\cos q,r\sin q)$ plus a remainder whose second derivatives vanish at the tip. The horizontal perturbations are $r^3$ times bounded angular functions with the same scaled derivative control. These formulas give regular polar $C^2$ graphs before boosting. The linear finite boosts preserve this smoothness and have a uniform positive tangential singular value.

To transfer the stronger exterior estimates to the physical matrices, let $\sigma=\|S\|_F$ and $\eta=\sigma+\sigma^2/2$. The displacement is at most $\eta A_0$ when the two unboosted radii are at most $A_0$. The change of differential on a vector of original intrinsic norm one is at most $\eta$, since the source ends are isometric. In particular the new tangent plane is tilted from the old one by an angle with sine at most $\eta/(1-\eta)$. Here $\eta<.00358$, so the continuously oriented unit normal changes by less than $1.01\eta$. On an original unit speed geodesic, both old accelerations are normal and bounded by $2.94$. Taking the new normal component and dividing by the squared new tangent length bounds the actual spectral curvature by
$$
 2.94(1+\eta)/(1-\eta)^2.
$$
The lower margin in the second inequality of (1) is at least
$$
 .12(.48-r_*)-A_0\eta-(A_0+2r_*)\,1.01\eta .
$$
For word 0 the radius bound is $1.653184$, the curvature is less than $2.971753$ and the support numerator margin exceeds $.0033414$. For word 2 the corresponding bounds are $1.655915$, $2.956947$ and $.0099771$. The endpoints outside $x=4$ thus satisfy (1) all the way to the poles.

R1832 gives $D_0<3.312802$ and $D_0<3.315061$, respectively. Its signed volumes use the orientation $dq\wedge dx$, which agrees with the outward normal just checked on both physical endpoints. Embedded outward-oriented surfaces have signed volume equal to ordinary enclosed volume. The two volumes differ strictly for each word and ordinary volume is invariant under every Euclidean isometry. The infimum of the image Hausdorff distance over Euclidean poses is positive: a sequence with distance tending to zero has bounded translations, hence a convergent subsequence of poses and then congruent limiting images, contrary to the volume difference.
