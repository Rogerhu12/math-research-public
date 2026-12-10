# The Gauss domain is fixed by the real outgoing chiral boundary

Use the complete admitted hard family through the [transverse parabolic circle](R940-the-open-chiral-shoulder-reaches-a-transverse-parabolic-port-with-a-single-scalar-matching-condition-for-the-positive-disk.md). Take the outward normal $N=T\times V$ in the material orthonormal frame, with $V$ the inward unit meridian and $X_u=JT$. The period of $u$ is $2\pi$. The following conclusions put a global restriction on every positive-curvature complementary disk, regardless of how its radial metric is chosen after the exit.

## Enclosing the true normal curve

Write $a=1/3.143$, $b=1.01810/(.241^2-.13424^2)^{1/2}$ and $D=.70281$. On $0\le\ell\le L=.282$ the two original characteristic variables obey $a\le r,s\le b$, with $d=\sqrt{-K}$ nondecreasing and $0\le d\le D$. Consequently
$$
 a d^2\le |n|=2d^2rs/(r+s)\le b d^2,\qquad
 |m|=d|r-s|/(r+s)\le d.
$$
The meridian turns by at most $bd(\ell)^2\ell$ from the upward unit vector. Hence $V_z\ge\cos(bD^2L)$ and $|N_z|\le bd(\ell)^2\ell$. The frame evolution $T_\ell=-mN$ gives $|T_z|\le bd(\ell)^3\ell^2/2$. In addition $N_\ell=mT-|n|V$, so
$$
 (N_z)'\le-d^2\{a\cos(bD^2L)-bD^2L^2/2\}.
$$
The brace is positive. Integrate the known lower function $d^2\ge .996^2(.49)(1-e^{-125\ell})^2$. Through the subsequent taper of width $w=1/625000$ each frame vector changes by less than $3.459w$. Thus at the real parabolic end $N_z<-.018$, $V_z>.759$, $|T_z|<.071$. Also $|q|=|m/k|\le D(b-a)/2+.02030$, $k\ge1/(b+.028884)$.

The projected azimuth $\phi$ of the outward normal now has a uniform positive derivative. The horizontal component never vanishes because $V_z>0$; in fact this holds all the way from the waist. With the signed convention $N_u=J(kT+mV)$ one obtains
$$
 \phi_u={Jk(V_z-qT_z)\over 1-N_z^2}>.12 .
$$
The winding number is inherited from the original strictly convex waist. The entire outgoing normal circle is therefore a simple graph $N_z=z_b(\phi)$ below the horizontal great circle. Write $D_N$ for the open northern side of this graph.

## Any strictly positive filling has exactly this Gauss image

Suppose an oriented $C^2$ isometric disk matches the real terminal frame and second form and has $K>0$ in its interior. Its Gauss map is a positive local diffeomorphism there. With the boundary orientation given by increasing $u$, the integer degree in the northern component exceeds that in the southern component by one. Both are nonnegative, since preimages of a point away from the boundary are finite and positively oriented. The radial metric gives
$$
 \int_{\rm cap}K\,dA=2\pi(1+J'_*)<4\pi .
$$
Indeed $K=-J''/J$, and $J'=-1$ at the regular pole in the inward arclength convention. The area formula now excludes any positive southern degree, as that would already require area at least $4\pi+|D_N|$. No interior point can map to the boundary graph, since its local open image would meet the southern component. It follows that the Gauss map is a diffeomorphism onto $D_N$ in the interiors and a homeomorphism of their closures. In particular $|D_N|=2\pi(1+J'_*)$. This argument permits rank one at the joining circle; injectivity of a local diffeomorphism at that boundary was never assumed.

## Necessary contact inequalities and a constructive boundary coordinate

Write $h(n)=X(n)\cdot n$ on $D_N$. Then $X=hn+\nabla h$ and $\mathcal R=\nabla^2_{S^2}h+hI$ has the two positive radii of curvature for its eigenvalues. The complete boundary traces of the support function are determined by the physical circle: $h=N\cdot X$ and $\nabla h=X-(N\cdot X)N$. Suppose a shorter great-circle segment of length $0<s<\pi$ joins two boundary normals $n_a,n_b$ and lies in $D_N$ between them. Along its unit-speed parametrization $n(t)$ the function $F=h(n(t))-X_a\cdot n(t)$ has zero value and derivative at the initial endpoint and satisfies $F''+F=\mathcal R(\dot n,\dot n)$. For a true physical reach $\ge r$, the right side is at least $r$, and hence
$$
 (X_b-X_a)\cdot n_b\ \ge\ r(1-n_a\cdot n_b).
$$
One can derive the same inequality by first integrating on interior truncated segments and then taking limits, since $h$ and its gradient extend continuously to the boundary. Without a uniform radius, strict positivity of the right side on interior subsegments yields a strict positive left-hand side. This test invokes only normal pairs whose connecting spherical arc lies in the known northern domain. Requiring it for **all** pairs is a stronger sufficient boundary condition for the following initialization.

Take a curve radius $r_0>r$ and put $Y(u)=X(u)-r_0N(u)$. If $(X_b-X_a)\cdot n_b>r_0(1-n_a\cdot n_b)$ for all distinct pairs and $1/[k(1+q^2)]>r_0$ everywhere, the curve $Y$ has strict nondegenerate supporting planes with the prescribed normals. The compact convex hull of $Y$ offset by a radius-$r_0$ ball has support $h_0(n)=r_0+\max_u Y(u)\cdot n$. Along the boundary the maximizer is unique and the directional second derivative of $Y(u)\cdot n$ at the maximizer is negative. This follows by twice differentiating the contact inequality at coincident parameters; the unshifted limiting quotient is $1/[k(1+q^2)]$. The implicit function theorem gives a smooth support near the normal curve for smooth input data. The construction of smooth ovaloids tangent to nonsingular supporting planes and close to a convex hull is also given by [Ghomi, JDG 57 (2001), Thm 1.1.1](https://ghomi.math.gatech.edu/Papers/StConvexSubmanifolds.pdf). It supplies neither a prescribed intrinsic metric nor a parabolic boundary second form.

To see what the parabolic end requires, use signed spherical distance $t$ inward from the normal curve and its inward unit conormal $e=(V-qT)/\sqrt{1+q^2}$. In this last local calculation assume sufficient smoothness of the data and use an existing regular positive support with the stated boundary value and gradient. Adding $c(u)t^{3/2}$ leaves those boundary traces fixed. Its transverse radius is $(3c/4)t^{-1/2}+O(1)$. The tangential radius at the boundary is $1/[k(1+q^2)]$, determined by the existing derivative of the physical curve and of its normal. Thus the inverse shape matrix tends to its original rank-one form. In physical coordinates a normal displacement is $\frac32c\sqrt t\,e+O(t)$, whose projection onto the physical inward meridian is $\frac32c\sqrt t/\sqrt{1+q^2}$. The resulting first Gaussian-curvature slope in physical meridian distance is $8k(1+q^2)^{3/2}/(9c^2)$. A prescribed positive slope can therefore be matched locally by choosing $c$ from this identity. The correspondence with the original boundary parameter has first shifts $du/d\ell=q/J$ and $d\sqrt t/d\ell=2\sqrt{1+q^2}/(3c)$. This calculation identifies a usable boundary input. The global intrinsic symmetry, global inequalities for a particular smoothed support, and a positive disk satisfying the exact radial Cauchy data still require their own checks.

## Testing a particular positive metric

For an oriented unit vector $e$, the signed projected area $e\cdot B$ is fixed by $B=\tfrac12\oint X\times dX$. On the spherical Gauss domain it equals $\int_{D_N}(e\cdot n)\rho(n)\,d\sigma$, where $\rho=1/K$. The complete distribution of $\rho$ with respect to spherical area follows from the metric: each material region carries Gauss measure $K\,dA$. Write $A=|D_N|$, and let $Q_e,Q_\rho$ be the increasing quantiles under the corresponding probability measures of total mass one. The integral rearrangement inequality gives
$$
 A\int_0^1 Q_e(t)Q_\rho(1-t)\,dt\ \le e\cdot B\le\ A\int_0^1 Q_e(t)Q_\rho(t)\,dt.
$$
This uses the full intrinsic curvature distribution and the actual normal boundary. It follows directly by arranging increasing step functions together or oppositely in the equal-mass case, followed by truncation and monotone approximation of the integrable weight $1/K$. A failure for one direction excludes that positive metric with these boundary traces. The code prices multiple directions on two genuine quadratures; directed global enclosures need independent quadrature remainders.

## A necessary diameter before the interior disk has been solved

At a boundary normal \(n_b\), let \(e\) be the horizontal unit vector at its azimuth and let \(e_z\) be vertical. The full meridian \(n(v)=e\cos v+e_z\sin v\), from the boundary latitude to the north pole, lies in the known Gauss domain. Integration of the same support equation from \(n_b\) to any of these interior normals gives
\[
 h(n(v))\ge r+(X_b-rn_b)\cdot n(v).
\]
For a second disk whose *boundary data* at the antipodal point and antipodal great-circle interval are the negatives of the first disk's, the corresponding two support values add to a true diameter lower bound. This uses matching antipodal hard data and positivity for both caps; the soft cap interiors can be different. Maximize over latitude after writing \(Y=X_b-rn_b\). If \(\operatorname{atan2}(Y_z,e\cdot Y)\) lies in the stated interval, the resulting diameter is at least \(2(r+\sqrt{(e\cdot Y)^2+Y_z^2})\). Endpoints give the appropriate bound otherwise. This comparison depends on the true boundary and the curvature radius and survives arbitrary radial changes inside the positive region.

For the half-turn symmetric boundary, the previously paid ordinary bound is \(X_b\cdot N_b>.0168605\), while the strictly positive *inner* support was obtained with \(P=\operatorname{diag}(1,1,.01)\). The rounded-hull trial has an independent weighted support bound. Write a supporting point as \(X=r_0n+Y_i\) with \(r_0=.30\). Half-turn symmetry makes \(Y_{i,h}\cdot n_h\ge0\) for every maximizing point: otherwise its partner strictly improves the support. This includes convex combinations of tied maximizers. The terminal world has \(0<Y_{i,z}<.504\), using \(0<X_{b,z}<.308\), \(N_{b,z}<0\) and \(|N_{b,z}|<.652\) from the meridian turn estimate. Every normal on the northern domain has \(n_z>-.652\). For \(n_z\ge0\),
\[
 n\cdot P(X-.284n)\ge .016(n\cdot Pn)\ge .00016.
\]
For \(-.652<n_z<0\) the same support is greater than \(.016[1-.99(.652)^2]-.01(.652)(.504)>.0059\). These bounds apply before smoothing; a small symmetric smoothing which controls the contact gradient in the seam neighborhood preserves a strict reserve. The diameter and strict boundary contacts must still be checked independently.

For completeness, smooth the convex support of \(Y\) by convolution with a smooth positive approximate identity on \(SO(3)\) invariant under conjugation by the half turn. It is a support function of a convex body, with vertical extrema within \(o(1)\) of the original extrema. Near the compact boundary normal curve the original support is smooth by the strict nondegenerate maximizing hypothesis, so convolution converges in \(C^2\) on a smaller fixed neighborhood. A symmetric smooth cutoff keeps the original support on a still smaller neighborhood while the rest uses the convolution. The two positive radii of the rounded support are at least \(r_0-o(1)\). For the parabolic layer one can replace \(t^{3/2}\) beyond \(t=\delta\) by \(\delta^{3/2}F(t/\delta)\), where \(F(x)=x^{3/2}\) near zero and \(F''\ge0\) is cut off smoothly for \(x>1\); \(F\) is affine thereafter. A cutoff on a fixed-width neighborhood brings the modification to zero. The harmful second-derivative and all first-derivative terms are \(O(\sqrt\delta)\). On the seam the chart \((u,\zeta=\sqrt t)\) has independent position derivatives \(JT\) and \(3c(V-qT)/(2\sqrt{1+q^2})\). These are smooth physical coordinates on the positive side; the limiting physical shape from above agrees with the true negative side's second form. Tangential second derivatives in the incoming material coordinate can be aligned by a second-order coordinate change, leaving this matched normal component. In particular this gives a constructive \(C^2\) seam for smooth boundary data under the separate global contact assumptions. It does not enforce radiality of the whole positive disk.

## Actual chiral port and long-metric prices

The [normal-domain and contact code](../scripts/r940_determine_the_entire_gauss_domain_of_the_positive_chiral_disk_and_price_its_boundary_supports.py) ran at 3f62d13f270e1372646cc2eb33e58b29f03db3aa, run 48441571570, job 148794358310. The 261385-byte artifact 16351942326 has SHA256 b01eab87a0a54d4ea28a9fbf45f3304752c20dc082cbb58ea3c1e55c92debf5c. It restores the original 3072-angle port 924e27e626841b7346bf6c9aa043f4376f006644b9184402d1795bceba05facc and the attained long reference, without replaying the hyperbolic evolution.

Directed 192-bit arithmetic gives \(V_z>.75931743,\ |T_z|<.07021791,\ |q|<1.695968,\ \phi'_N>.12515419,\ N_z<-.01859023\). The measured normal graph ranges from \(-.532369\) to \(-.044411\). Its derivative-area quadrature gives 7.11944626 against the prescribed 7.11942660, a nonzero discretization defect. Every ordered pair of distinct sampled boundary points was priced. The smallest rolling radius was .343434645, the smallest continuous-diagonal formula on the angular nodes was .345361019, and 1,612,492 pairs passed the additional nine-point internal-arc screen with minimum .34827418. These are finite circle computations. Tight continuous far-pair and diagonal bounds for the true evolved boundary have not yet been established.

For the trial \(r_0=.30\), the rounded hull gave maximum absolute centered diameter 2.81907145 on the spherical mesh, an a priori finite-owner bound 2.81908940 using \(2(r_0+\max|Y_i|)\), and minimum weighted inner support .00648105 on that mesh. At \(r=.284\) the true-form meridional necessary diameter, evaluated on the numerical boundary, was 2.81726974. The long reference's signed projected area had vertical component 2.48275508. The finer of two Gauss-measure quadratures placed the available vertical rearrangement range at [2.30563252,3.29692954]; this was the smallest margin among the 87 tested directions. The long intrinsic area was 6.76602619 and the two independently integrated Gauss masses were 7.11942684 and 7.11942548.

A separate [three-trace squared-distance solver](../scripts/r940_match_the_complete_chiral_squared_distance_cauchy_trace_while_varying_one_positive_radial_metric.py) used that same long reference and terminal port. Run 48441523558, job 148794190499, at ce115e1087bcbf66363eb66a17e6192db031cac8 retained the complete states in 14555-byte artifact 16352257064, SHA256 97eed4f9dd5d70c7bab80e98bb1dd1ae2fd005b5ad8d27e31cad85769b11fcae. The three prescribed scalar traces were kept through the regular Fourier lifting. On the full-amplitude trial sixteen accepted joint changes in the positive-disk scalar and conformal radial controls reduced independent RMS determinant residual from .65931318 to .55374657. The angular maximum was still 3.00240316, the least shape-form value was -.43966105, and the new least intrinsic curvature was -.01348131. The last iterate is a useful independently priced signed state, not a positive solution. The earlier longer reference's own strict positive geometry still belongs to that earlier reference. A completed radial noncircular cap is the remaining requirement for the common metric.
