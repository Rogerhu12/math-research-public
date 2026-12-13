# Arbitrarily many pairwise noncongruent exact embeddings of one thick sphere metric

**Proved.** For every integer $n\ge2$ there is a single metric on a connected closed material sphere with at least $n$ pairwise noncongruent $C^2$ isometric embeddings in $\mathbb R^3$. Every one has
$$
                     D<2.80,\qquad \operatorname{reach}\ge .34 .
$$
The embeddings have a nonzero marked effect of first order in a small amplitude $e>0$, and can be chosen with positive **unmarked** distance between every two. With $n$ even, the half-period pair in the list has marked displacement $>.90e$. The construction works for all sufficiently small $e>0$ depending on $n$, with a metric that may depend on $e,n$. Moreover, one may independently move the whole northern part of each of the $n$ embeddings by any sufficiently small rigid motion while leaving the respective southern parts fixed, with a new common metric only in an intervening annulus.

This is a finite list of exact embeddings, including all the caps. There is no assertion of a continuous exact motion between them. The smallness condition is not uniform, and the displacement estimate does not reach the required fraction of initial diameter.

The argument uses the [single-mode resonant sphere](./R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md), its [nonlinear exact half](./R940-a-whole-nonlinear-isometric-half-sphere-and-the-single-waist-equation-with-sharp-linear-order.md) and the [small-amplitude waist estimates](./R940-the-full-half-sphere-exactly-matches-any-first-N-waist-modes-and-closes-with-an-exponential-tail.md). The matching tool is the [shared-jet stress lemma](./R940-one-shared-intrinsic-jet-removes-the-finite-stresses-with-power-bounds-near-coinciding-poses.md), together with the [whole-circle gluing construction](./R940-a-fixed-entrance-and-independently-movable-complete-exit-collars-at-any-finite-set-of-times.md). To apply these results we must keep the special geometry at both ends while gaining genuinely independent directions and enough independent interior metric derivatives. The short nonconstant part of the negative profile is essential to the proof below.

## Two actual solutions on a common band

Keep $b=1.65$, $q=2.20$, $w=10^{-5}$, the conical length $X$ and coordinates $x,\theta$ of the resonance proof. On the northern open ramp $x_a<x<x_b$ write
$$
     \beta(x)=\sqrt{-B(x)}=b((x_b-x)/w)^{1/4},\quad
     A^2=1+f'^2,\qquad dv=A R^2\,dx,\qquad R=1/f .
$$
Here $v$ is meridian arclength measured from a chosen interior latitude. The metric is $dv^2+R^2 d\theta^2$. Make the following change on a compact subinterval of the open ramp and its southern reflection:
$$
        dv^2+F^2d\theta^2,\qquad F=R+e^2 p(v,\theta) .                  \tag{1}
$$
Use a smooth function $p$ with finitely many angular frequencies, cosines of multiples of $2n$. It will be polynomial in $v$ near the chosen latitude. For now it is arbitrary. For each fixed $p$ the metric is strictly negatively curved throughout the modified part at sufficiently small $e$. It is invariant under shifts of angle $\pi/n$.

Start on the north at the same conical edge as in the nonlinear half-sphere proof. Use its exact solution on the pole side, the cone and the beginning of the negative ramp, with even cosine input $a_j$ and $a_2=e$. At a fixed latitude of the open negative ramp before the support is encountered, return to ordinary material coordinates. Integrate through (1) to the waist by the strictly hyperbolic Cauchy problem. Continue also beyond the waist up to the corresponding short band on the south. Only a compact subset of the strictly negative region is used for this Cauchy step, and the reference solution is noncharacteristic on its entire length. For sufficiently small data this follows by a finite covering by short existence intervals and continuous dependence from the reference. At $x_a$ the coefficient $B$ has a corner. Use the angular Cauchy system on each side with common trace. Its coefficients are continuous across that latitude and it gives continuous second form there. All maps are $C^2$ across it. In compact subbands of the open ramps the maps are smooth. The same construction reflected gives a solution from the south going past the northern band. Both solve exactly the same metric there.

We record why the two halves can be made to agree through **any fixed Taylor order** despite (1). At the waist use the mixed normal entry in the original material angle, with the scale $R^2$ of the half-sphere proof. By symmetry it is a sine series of even modes, with no constant term. The angular change of the half-sphere proof does not change the linearized mixed entry at zero since the reference one vanishes. Thus at $e=0$ the derivative in $a$ is exactly its diagonal multiplier $M_j(X)$ from (7) there. For even $j\ge4$ it is nonzero at $X_*$, and $M_2(X_*)=0$, $M'_2(X_*)\ne0$. The reference solution at zero input has zero mixed entry at every $X$.

At order $k\ge2$, choose the coefficient of $e^{k-1}$ in $X-X_*$ to cancel the second mode. Its coefficient is $M'_2(X_*)$ because $a_2=e$. Choose the coefficients of $e^k$ of all $a_j$, $j\ge4$, to cancel the other modes by the corresponding $M_j(X_*)$. Start with no other order-one modes. Every step involves only finitely many frequencies. Indeed, in the analytic cap iteration all linear equations respect the modes and the nonlinear Taylor coefficients involve finite sums, products, derivatives and inversions about angular constants. This applies also to the inverse of the transported angular coordinate by formal substitution. The subsequent angular Cauchy equations in the negative region have rotation-invariant linear part and finite-mode forcing at each order. Reflection of $\theta$ and shift by $\pi$ preserve the required symmetries. The new term $e^2p$ in the metric does not change the two coefficients used for the induction.

The actual inputs used at order $L$ are polynomials through these orders, with all other entries zero. The analytic estimates for the full cap and the cone with varying $X$ are those in (1) of the small-amplitude waist proof. On compact negative subbands the finite-order expansions hold in all fixed finite angular norms. This follows also by differentiating the first-order hyperbolic equations in the parameters and integrating the resulting linear systems, allowing one extra angular derivative per differentiation. The remainder after order $L$ is $O(e^{L+1})$ for every fixed norm, with spatial derivatives in both variables on the smooth subbands. No convergence of the infinite formal input is required.

The actual waist has mixed entry $O(e^{L+1})$. Its unit meridian tangent is constant to this order along the waist since the intrinsic geodesic curvature is zero. Reflect the northern solution in the plane through one waist point perpendicular to its meridian tangent there, with reversal of the material meridian coordinate. The waist positions and frames agree to $O(e^{L+1})$ by integration in angle. The two pure normal entries match and the mixed entry changes sign. Thus by the same Cauchy dependence the northern solution and this reflected solution agree to $O(e^{L+1})$ in every required norm on the chosen northern band. The two are individually **exact** on their domains. This choice of the reflection also fixes the placement of the actual southern pole.

## Separation and the curves that must be crossed

Make $n$ copies of these pairs of solutions by replacing $\theta$ by $\theta+j\pi/n$, $0\le j<n$, and rotating the outputs back through $-j\pi/n$ about the reference vertical axis. The metric on the common band is unchanged. For the northern copies examine both asymptotic lines written as $\partial_x+q_\pm\partial_\theta$. At zero the roots are $\pm\beta$. From the normal entries of the half-sphere proof, before adding (1),
$$
     q_\pm=\frac{-A^2 R^2 m\pm\beta}{A R n_{\rm ang}}
             =-A^2 Q\ \pm\ \beta(1+A^2P).
$$
Here $m,n_{\rm ang}$ are the mixed and angular entries of the normal differential and $P,Q$ are in the transported angular coordinate. Use this identity only through first order, which is unchanged by (1). Let $P_2,Q_2$ now denote the real linearized amplitudes for unit input at the cone. They satisfy
$$
      P_2'=-2Q_2,\qquad Q_2'=2\beta^2 P_2,\qquad
      P_2(x_b)=1,\quad Q_2(x_b)=\lambda_2/2 .
$$
Both are positive on this short ramp, by (7) of the resonance proof or by its explicit positive mode continued from the waist. Define
$$
                  \gamma=\arctan\frac{Q_2}{\beta P_2},
       \qquad \gamma'=2\beta-\frac{\beta'}{\beta}\sin\gamma\cos\gamma>2\beta .
$$
The two first variations in copy $j$ are
$$
 \pm A^2\sqrt{\beta^2 P_2^2+Q_2^2}
            \cos(2\theta+2j\pi/n\ \pm\gamma).
$$
The reference values are independent of the angle, so no derivative of the angular registration is needed.

Within either sign the leading coincidences of two different copies are precisely curves
$$
                  2\theta+(i+j)\pi/n\ \pm\gamma\ \in\pi\mathbb Z .
$$
Identical curves from different pairs count only once. Their slopes in $x$ are $\mp\gamma'/2$, strictly different from **both** reference speeds. Choose the central latitude $x_*$ so no two opposite-sign curves intersect on it, possible by strict monotonicity of $\gamma$. Shrink the open band so the distinct curves are disjoint on its closure, and use $v=0$ at $x_*$. On every compact subset away from these curves all directions have mutual separation at least a fixed positive multiple of $e$ for small positive $e$. The curves themselves can be used for transverse Cauchy matching with uniform noncharacteristic bounds even at $e=0$.

## Realizing the common jet on the actual half solutions

Choose a point $(0,\theta_*)$ off these curves with $\sin(2n\theta_*)\ne0$. First take the formal solutions just constructed with $p=0$. Their $2n$ directions at the point are distinct over the field of formal Laurent series by their first variations. Apply the first part of the shared-jet stress lemma, with $q=2$ in its amplitude convention. It prescribes finitely many spatial Taylor entries of a single function $p$ at this point, all with at least two transverse derivatives. With the free angular Cauchy jets of the forms held at the $p=0$ series, the resulting finite stress test has a nonzero maximal minor in the formal amplitude series. This calculation uses the curvature jets through Gauss-Codazzi. It does not yet say the actual free entries will stay fixed when we shoot from the poles.

Represent the finite prescribed jet by a polynomial
$$
               p_0(v,\theta)=\sum_{r=2}^{r_*}v^r P_r(\cos(2n\theta)).
$$
This is possible since $\cos(2n\theta)$ is a local coordinate at the chosen point. It gives exactly the same intrinsic jet at each shifted copy, including those which were first rotated back. Take a smooth cutoff $\chi$ equal to one on $[-1/2,1/2]$, zero outside $(-1,1)$ and set
$$
                      p_h=\chi(v/h)p_0 .
$$
All the prescribed jets are unchanged. For every fixed number of angular derivatives the functions $p_h,\partial_v p_h,\partial_{vv}p_h$ are bounded respectively by $O(h^2),O(h),O(1)$ and supported in length $2h$.

We claim that the free second form entries and their pure angular derivatives at $v=0$ on the **actual formal shots** for $p_h$ converge coefficient by coefficient to those for $p=0$ as $h\downarrow0$. To see this, first use any fixed finite number of polynomial input coefficients. On the ramp propagate the covariant entries $L=h_{\theta\theta},M=h_{\theta v}$ of the second form, denoting the form by $h_{ab}$ only in this calculation. The last entry is
$$
                   h_{vv}=(M^2-F F_{vv})/L.
$$
The evolution in $v$ of $L,M$ uses the angular derivatives of $M,h_{vv}$ and connection terms. It uses **no** third transverse derivative of $F$. At every fixed formal order one has the reference linear system for the two new coefficients, with known forcing from lower orders and the given metric. There are finitely many angular modes at this order, in a list independent of $h$, since only the radial cutoff changes. In the resulting finite linear ODEs the terms involving $p_h$ have bounded coefficients supported in length $2h$. Their net change is $O(h)$ by integration, including on any prefix of the interval. Other forcing differences tend uniformly to zero by induction and the linear integral estimate. This applies to every fixed angular derivative, and also after propagation to the waist. Now perform the recursive choice of the input coefficients. At each fixed step the same nonzero scalar divisors are used, so the choices converge to the original ones as well. This proves the claim.

Consequently the chosen finite minor, computed through its first nonzero formal order in the ideal point construction, tends to the calculated series to that order. Indeed all other spatial derivatives of the forms in the minor are obtained by the Gauss-Codazzi recursion from the converging free entries and the fixed prescribed metric jets at the point. Equivalently one can compute the stress matrix directly from $h_i$ and $\Gamma$, without the absolute placement of the maps. Choose **one fixed** sufficiently small $h>0$ with a nonzero formal minor and fix $p=p_h$ henceforth. We do not pass to a shrinking cutoff while solving the nonlinear matching problem.

Inside $|v|<h/2$ the formal spatial coefficients are analytic. At each order the finite angular ODEs have analytic coefficients and forcing on this interval. The frame and position share that regularity by integration, or use only the intrinsic quantities and the second forms. The initial values for this interval need not depend analytically on the spatial variables outside it. Use a smaller closed band containing $v=0$ in its interior. The second part of the shared-jet stress lemma now gives polynomial bounds for the differential inverse on any fixed compact subset off the leading coincidence curves. To use the lemma take a finite input order at least as large as needed to detect its first nonzero coefficient; increasing the order never changes the lower Taylor data.

## Closing the complete material sphere

On a band in this last interval take the northern solutions on the side towards the north pole and the reflected solutions on the side towards the south pole. Before gluing, allow separate translations of the northern solutions by $j e^{L+1}$ times the vertical unit vector, and more generally independent small proper rigid motions of this order. The two end prescriptions for each copy differ from one another by $O(e^{L+1})$ in any fixed smooth norm on the band. The northern and southern pairs live on the same material band, and all pull back exactly (1).

Use the crossing-tube construction of the whole-circle proof, now along the **leading** coincidence curves, only once per distinct curve. Its uniformity here is worth specifying. The normal curvature along each curve is separated from zero already at the reference surface by $\gamma'>2\beta$. The six smooth curve controls therefore have a bounded right inverse at the reference, still bounded as $e\to0$ for each of the finitely many copies. Keep metric (1) on each tube. Correct the end position and frame after interpolating the two free entries, then continue transversely on a fixed smaller tube. The sizes and finite-norm estimates in these steps are uniform for small $e$ by the noncharacteristic bounds at zero, smooth ODE dependence and the linear estimates for differences of the hyperbolic systems. The changes from the northern copy remain $O(e^{L+1})$ in any required fixed finite norm, taking sufficiently many derivatives in the input estimates. The disjoint tubes and end collars are thereby joined exactly for all $n$ copies.

Interpolate the maps over the remaining separated region as in the whole-circle proof. They differ from the northern solutions by $O(e^{L+1})$ there too. Their first form differences are supported in a fixed compact set of first-order separated directions, with a larger compact buffer still off the curves. The purpose of the stress inverse is to absorb this remaining error on the buffer. We detail why a **finite** choice of $L$ suffices.

* First choose the formal solution, the metric perturbation, the band and the leading tubes as above. The inverse order and the power bound for the singular value on the buffer are fixed by the nonzero formal minor and its leading spatial coefficient. In particular they are independent of later Taylor orders. At any fixed derivative level the approximations have bounded norms as $e\to0$ with a constant allowed to depend on the chosen truncation order.
* In (2) of the whole-circle proof use its fixed integers $d,A,B$ for the prolonged inverse, taking the low regularity large enough also for the singular value estimate. On a ball of radius $c e^p$ about the northern tuple in the required low norm the two constants in those estimates can be taken at most $C_L e^{-p}$, increasing $p$ as needed. This follows from the polynomial bound in the shared-jet lemma and the rational differential formula, with interpolation as there. The exponent depends on the finite test orders, not on $L$. In particular one need not assume high derivatives of the maps are bounded throughout the iteration.
* Start the smoothing iteration at $N_0=e^{-a}$ with a fixed sufficiently large $a$ (here and below $e$ is the small positive amplitude). In the notation of that proof the low changes are bounded by $C_L e^{-p}N^{-7d+1}$, the high changes by $C_L e^{-p}N^{33d}$ and the new residual by $C_L e^{-2p}(N^{-15d+1}+N^{-14d+2})$. Increase $p$ first to cover any fixed coefficient factors. Taking $a>10(p+1)$ gives the same induction with residual bound $N^{-8d}$ and high bound $N^{24d}$, keeping total changes within the low ball and the supports in the buffer. The sum of the low changes can also be taken $o(e^2)$. Now take $L$ larger than $8ad+p+10$ and all the required finite Taylor orders. For this fixed $L$ the initial residual $O(e^{L+1})$ satisfies the starting inequality for all sufficiently small $e>0$. This order of choices absorbs all finite constants $C_L$.

The resulting maps match both end collars exactly and induce precisely one metric also on the buffer. The rest of the sphere consists of the actual solutions from the respective poles. In particular the modifications are confined to a compact strictly negative annulus apart from the prescribed placements of the ends. The metric stays strictly negatively curved there by smallness in high enough norms relative to the reference. This produces the common metric on the whole closed sphere. For fixed sufficiently small $e$ all choices of independent smaller rigid motions at the northern ends work by the same inequalities.

## Thickness, labels and noncongruence

Every map, in the common material coordinates of the [formal sphere construction](./R940-one-formal-branch-to-all-orders-breaks-ambient-rotation-on-the-thick-sphere-with-the-isolated-second-mode.md), tends in $C^2$ to the reference as $e\to0$. Indeed the true halves do so, the reflections converge to the reference reflection, and all gluing changes tend to zero in that topology. The smooth metric perturbation is fixed before reducing $e$. There is no change of the two curvature transitions near either pole. The normal map stability proof in that construction, applied with layer $[-.34,.34]$ inside the reference reach $.35$, proves embeddedness and the reach bound on the entire images. The diameter bound follows by strictness at the reference.

At the waist the order-one half-chord variations in the two coordinate directions are $\mp e/(3A_*)$, where $.7070<A_*<.7072$ by the small-amplitude waist proof. Neither (1) nor the northern gluing changes these first variations. The southern solution contains the whole waist and the end placement of each such copy is rigid. For even $n$, copies $0,n/2$ exchange those two half-chords, proving $\delta_{\rm mat}>.90e$ for small $e$. More generally the order-one half-chord function of the starting angle $\theta$ is $-e\cos(2\theta)/(3A_*)$ by rotation equivariance of the first variation and mirror parity. Thus any two distinct copies have an order-$e$ marked lower bound by choosing a starting angle with different cosines. The reverse triangle inequality for either rigid alignment sign suffices.

Finally take the stated vertical translations. Each surface has exactly two connected open flat regions, the interiors of the two conical portions of the **metric**. The other regions have strict curvature sign up to their boundary circles, including the changed band. Any congruence of the images must take the unordered pair of flat regions to the unordered pair of flat regions, since Gaussian curvature is preserved. Take the ordinary surface-area barycenter of each flat region. Before the final translations both northern and southern regions in copy $j$ are the ones in copy zero rotated together about the reference axis: the material angle shift merely parametrizes the entire region. Their barycenter difference vector is the rotation of one common vector $b_e$, oriented from south to north. It has vertical component strictly positive by convergence to the two reference regions. After gluing their separation in copy $j$ has square
$$
                   |b_e|^2+2j e^{L+1}(b_e)_z+j^2 e^{2L+2}.
$$
No gluing correction meets either flat region. These $n$ numbers are strictly increasing, proving pairwise noncongruence. The minimum rigidly aligned Hausdorff discrepancy for each pair is positive by compactness after bounding translations. This distinguishes physical images even though only a very small change of relative placement was used.

This construction establishes the finite assertion for every $n$ with the same thickness bounds. It gives neither a common choice across unbounded $n$ nor a path at the specified macroscopic scale.
