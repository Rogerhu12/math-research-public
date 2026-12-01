# Two rotating cap regions, the physical height between them, and strict separation of the closed images

Let $X$ be a compact embedded $C^2$ sphere in $\mathbb R^3$, with bounded interior $\Omega$. Fix a unit vector $e$, a transverse origin $c$, and write $x-c=u+ze$ with $u\perp e$. Choose $f\in C^2(\mathbb R)$, constant separately on the two terminal height intervals. For $0\le s\le1$ set
$$
 \Phi_{s,c}(x)=c+ze+R_e(sf(z))u .
$$
This is a volume-preserving diffeomorphism of all space, with inverse obtained by changing $s$ to $-s$. It acts by the specified genuine rigid rotations throughout the two cap regions. The material at intermediate heights belongs to the original body, including all of its noncircular cross sections. In a time-dependent donor the height is always read on the donor at that same time. Smooth clocks and compatible position and spatial two-jets at the joins are understood throughout.

## The finite three components and both principal curvatures

Write $Jv=e\times v$, $a=Ju$, $b_i=e\cdot X_i$, $b_{ij}=e\cdot X_{ij}$, $w=sf'(z)$, and $v=sf''(z)$. Apply the inverse of the pointwise rotation to the new physical derivatives. Their values are
$$
 T_i=X_i+w b_i a,\qquad
 H_{ij}=X_{ij}+w(b_iJX_j+b_jJX_i+b_{ij}a)
              +w^2b_ib_j Ja+v b_i b_j a .
$$
These expressions follow by twice differentiating the position itself. The cross product $W=T_1\times T_2$ is affine in $w$, since the two increment vectors are parallel. It is nonzero at regular donor labels since the space map is invertible. With $N=W/|W|$, $G_{ij}=T_i\cdot T_j$ and $L_{ij}=N\cdot H_{ij}$, the full principal bound at this point is exactly
$$
 -K G\preceq L\preceq K G.
$$
For each fixed $w$ these are two affine matrix tests on $v$. Their intersection on the real line can be empty, a point, an interval, or unbounded. If $b_i b_j N\cdot a$ vanishes identically this test is constant in $v$.

For the finite metric tolerance choose a basis orthonormal for the actual prescribed $g$ and, when $b\ne0$, take its second vector along the $g$-gradient of height. Denote $B=|\nabla_g z|$, $M_{ij}=X_i\cdot X_j$, and $c_i=X_i\cdot a$ in this basis. The transformed matrix has entries
$$
 C=M_{11},\quad F(w)=M_{12}+w Bc_1,\quad
 E(w)=M_{22}+2w Bc_2+w^2 B^2|a|^2 .
$$
For $\ell=1-\eta$, $d=1+\eta$, $0<\eta<1$, when $\ell<C<d$ the two spectral tests are equivalent to
$$
 \ell+\frac{F(w)^2}{C-\ell}\le E(w)\le d-\frac{F(w)^2}{d-C}.
$$
At either endpoint $C=\ell,d$ they require $F(w)=0$ and $\ell\le E(w)\le d$. Outside this closed interval they fail. If $b=0$, the original tangents give the complete metric test. Thus both inequalities use only quadratic polynomials of the rate, including their equality cases. Separate height-dependent rates cannot be assigned to different points with the same true height. The common $f$ and its first two derivatives must describe one position function. The pole charts and every surface seam use this very same ambient formula. The earlier [spherical-direction construction](../scripts/r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals.py) uses a bounded angular coordinate. Here $z$ is a linear coordinate of the physical point.

For a frozen donor with $g=X^*\delta$, there is a quantitative limitation at an ordinary label. In the unit height-gradient direction its diagonal strain over $s\in[0,1]$ is $Ls+As^2$, $A=f'^2 B^2|a|^2$. If $A>0$, the smallest possible uniform magnitude over all $L$ is $(3-2\sqrt2)A$, attained when $L=-2(\sqrt2-1)A$. Indeed evaluate at $s=\sqrt2-1$ and $1$ to exclude a smaller bound, or differentiate the quadratic and balance the opposite endpoint and interior extremum. Thus
$$
 |f'(z)|\,|u|\,|\nabla_g z|\le (1+\sqrt2)\sqrt{\eta}.
$$
On any true height range where $A_*(z)=\sup_{X(p)\cdot e-c\cdot e=z}|u(p)|\,|\nabla_g z(p)|$ is positive and $1/A_*$ integrable, integration bounds the terminal twist difference by $(1+\sqrt2)\sqrt\eta\int dz/A_*$. This explicit bound applies to the frozen-donor pure twist. The previously established [fixed-coordinate rigidity](R938-a-closed-isometric-path-preserving-one-labelled-cartesian-coordinate-is-rigid.md) covers the exact full-path statement. Independent space and material corrections can change the labelled height.

## Labelled amplitude from both cap regions

Choose finite probability weights in each cap, then give the cap groups weights $p_l>0$ summing to one. Compare the actual initial positions $x_{li}$ and the terminal donor positions $y_{li}$. Center each group separately to obtain $\tilde x,\tilde y$. If $R_l$ is the constant terminal rotation there, form
$$
 H=\sum_l p_l R_l\sum_i w_{li}\tilde y_{li}\tilde x_{li}^{\,T},
 \qquad
 A=\sum_{li} p_l w_{li}(|\tilde x_{li}|^2+|\tilde y_{li}|^2).
$$
The squared labelled maximum displacement after a common orthogonal motion and translation is at least $A-2\|H\|_*$. Indeed the maximum bounds the weighted mean square, and centering independently in each group relaxes its common translation. Maximizing the remaining trace over all $O(3)$ gives the nuclear norm. This remains valid for tilted cap planes, different initial and terminal cap shapes, and singular covariance matrices. With one true global centering one obtains the ordinary sharper certificate including centroid motion. These quantities bound an absolute displacement on the complete body. A lower bound divided by a sampled initial diameter still requires an upper bound on the actual initial diameter to certify the normalized target.

For example, take two equally weighted congruent circular point designs in planes perpendicular to $e$, each centered and having covariance $r^2(I-ee^T)/2$. With opposite quarter-turns the two cross-covariances cancel. The lower bound is $\sqrt2\,r$, using only rigid motion within each cap. This example assumes the stated initial and final relative geometry. A new candidate with unrestricted spatial corrections uses its real labelled endpoints and both handednesses.

## Positive image separation from transverse axis motion

Use complex coordinates in $e^\perp$ and the uniform volume probability law on any bounded donor interior $\Omega$. Let $Z$ and $U$ be the vertical and complex horizontal coordinates in a fixed reference frame. At a terminal profile put $k=\exp(i f(Z))$. With transverse axis center $c\in\mathbb C$ the transformed point is
$$
 (kU+(1-k)c,\;Z).
$$
The volume-preserving property gives this very law for the uniform interior of the transformed surface. Its centered second moment $I(c)=\operatorname{tr}\operatorname{Cov}(kU+(1-k)c,Z)$ is unchanged by any ambient orthogonal motion and translation of that surface. Along $c=c_0+\lambda v$ it is exactly
$$
 I(c_0+\lambda v)=I(c_0)+L\lambda+\lambda^2 |v|^2(1-|\mathbb E k|^2).
$$
This follows by expanding the variance of the complex horizontal variable and using $|k|=1$. The last coefficient is positive if $k$ is nonconstant up to volume-null sets. In particular if the two cap regions occupy volume fractions $a_+,a_->0$ where the two constant angles differ by $\gamma$, the identity $\operatorname{Var}(k)=\mathbb E|k-k'|^2/2$ for independent draws gives $\operatorname{Var}(k)\ge4a_+a_-\sin^2(\gamma/2)$.

Fix any initial embedded image with centered second moment $I_0$. From the second difference at $\lambda=-h,0,h$, at least one of these three actual transformed surfaces satisfies
$$
 |I(c_0+\lambda v)-I_0|\ge \tfrac12 h^2|v|^2(1-|\mathbb E k|^2).
$$
The conclusion applies even when the donor is a subsequent physical state. An isometry of the boundary would carry its bounded interior to the bounded interior of the other embedded sphere, preserving $I$. At the indicated phase the infimum Hausdorff distance over all rigid motions is therefore positive. A sequence of congruent copies at distances tending to zero would have bounded translations, hence a convergent subsequence of the orthogonal matrices and translations and an exact congruence.

These three observations can belong to one time family. After reaching an actual donor and terminal profile, hold both fixed through an interval, and move the transverse axis smoothly through the three centers there. A quintic clock flat through order two at both joins gives the same physical time regularity as the surrounding pieces with matching constant end data. Arbitrarily close centers suffice for strict separation. For this fixed-donor portion, however, the real positions are affine in $\lambda$. The centered second difference of its three induced metric tensors is exactly $2h^2 |v|^2 f'^2\,dz\otimes dz$. Each metric within relative $\eta$ of a single $g$ implies $h^2 |v|^2 f'^2|\nabla_g z|^2\le2\eta$. Thus keeping the sweep at a fixed positive width on a regular transition obstructs arbitrarily accurate convergence. A space solver can release all three positions and continue to require a genuine positive inertia difference at one physical time. Reducing $h$ to zero without another positive limiting discrepancy gives no uniform image-separation conclusion.

For direct measurement on any subsequent closed $C^2$ body let $V$ be its volume, $m$ its volume centroid and $n$ its outward normal. The divergence theorem and the transport formula give
$$
 I={1\over5V}\int_{\partial\Omega}|x-m|^2(x-m)\cdot n\,dA,\qquad
 \dot I={1\over V}\int_{\partial\Omega}(|x-m|^2-I)\,\dot X\cdot n\,dA .
$$
The centroid derivative integrates to zero when differentiating the centered moment. Subtract the initial derivative as well if that end moves. For a fixed chart this last integral is a linear row on all genuine Cartesian coefficients and vanishes on pure tangential changes. A sampled quadrature difference requires an error enclosure before it certifies a strict discrepancy of the full images. The analytic three-center identity needs no quadrature sign if its embedded-volume and nonconstancy hypotheses hold. Neither moment argument asserts the metric threshold or the rolling inequalities; both are read on all affected portions of the same physical family.
