# Principal and asymptotic transport on arbitrary closed contact sets

**Proved.** Use the [limiting contact records](./R940-zero-length-contact-sets-including-distant-double-normals-do-not-hold-the-floor.md), strict diameter and displacement margins, and separation of the extremal signs on $A$, as before. For **each** joint limit assume:

* The limiting image $S$ is smooth near the compact contact set $A$. The endpoints $J$ of the separated tight chords have zero length.
* The subset of $A$ where the two principal curvatures equal $1/R,-1/R$ in some order has zero length. The subset of $A$ with Gauss curvature zero also has zero length.
* In positive curvature $A$ contains no open surface patch. In negative curvature $A$ contains no nonconstant open arc of an asymptotic line, meaning an integral curve of a zero normal curvature direction.

Then $e_*=0$. There is **no** local covering or rectifiability hypothesis on $A$. In particular the proof allows a large closed set of positive area with no interior. We make no assumption that the second derivatives of any approximants converge. Smoothness in this statement only concerns the limiting unmarked surface near the active set.

## One-dimensional transport of measures

Here is the local measure fact used below. In an open rectangle in coordinates $(s,z)$ suppose $m$ and $\nu$ are locally finite signed measures with
$$
                       \partial_s^k m=\nu,\qquad k=1\ \text{or}\ 2 .
$$
Locally $m$ has measures on the transverse coordinate times densities in $s$ of locally bounded variation. More precisely on any relatively compact smaller rectangle there is a finite positive measure $\omega$ in $z$ so that
$$
                       dm=f(s,z)\,ds\,d\omega(z),
$$
with the stated regularity for $\omega$-almost every $z$.

For a proof work first on an intermediate rectangle where both measures are finite. For $k=1$ integrate the measure $\nu$ from the left endpoint in the $s$ variable, obtaining a measure-valued cumulative function $s\mapsto H(s,\cdot)$ in $z$. For $k=2$ integrate this cumulative once more. In either case the distribution $H(s,dz)\,ds$ has the prescribed derivative. Its difference from $m$ is a polynomial in $s$ of degree less than $k$ with measure coefficients in $z$. Indeed for each transverse test the difference is a polynomial distribution by elementary integration, and the coefficients are measures by recovering them with $k$ fixed smooth longitudinal tests whose moments form an invertible matrix. Use as $\omega$ the projection of $|\nu|$ plus the variations of these coefficient measures. For the first cumulative one may take Radon–Nikodym densities of the positive and negative cumulatives on rational $s$ simultaneously. Each family is nondecreasing, between zero and one outside one common $\omega$-null set. Left limits give the correct open-interval cumulatives for every $s$ by monotone convergence. They have bounded variation. This proves the representation also for the second integral and polynomial terms.

Consequently a nonzero positive part of $m$ on the rectangle entails a longitudinal open subinterval in its positive support. Indeed on a positive set of transverse parameters there is a continuity point of the bounded-variation representative where it is positive. If $m$ is nonpositive off a relatively closed set $C$, then some whole such subinterval lies in $C$. For almost every parameter the density is nonpositive almost everywhere outside the corresponding slice of $C$, by Fubini, and the slice complement is open. This last formulation avoids any reliance on the pointwise values of transverse densities at exceptional parameters.

## Normal variation and principal directions

Suppose there is no strict releasing field on one of these records. Use the measures $T,F,\lambda$ and (1) of the [arc proof](./R940-a-focal-arc-cannot-carry-the-required-second-derivative-pressure.md). Its first projection argument, signed-distance test and contraction apply unchanged without an arc hypothesis. All nonzero contacts are double normals since otherwise there is an arc of nonzero contacts. The diagonal pressure $F$ has zero mass over zero-length sets and sees only directions of true signed curvature $1/R$. Write $N$ for a local smooth normal and $n=\epsilon N$, $\epsilon=\pm1$. For clarity we derive the scalar equation on a smooth patch. Extend $V=fN$ off $S$ constantly on small normal segments, working with compact supports in the patch and a cutoff in the normal coordinate. Then
$$
       u\cdot DV u=-\epsilon f/R,\qquad
       n\cdot D^2 V[u,u]=\epsilon(\nabla^2_S f[u,u]-f/R^2)
$$
at $F$-points. Indeed $D_N V=0$, and along the surface geodesic of velocity $u$ the normal projection of the second derivative of $N$ is $-|D_uN|^2$. The second-order term and the tangential term of the focal test combine to
$$
             L_V=-\epsilon\big(R\nabla_S^2 f[u,u]+ f/R\big).          \tag{1}
$$
All other terms in the identity are measures against $f$ because $T$ is tangential and $\lambda$ acts on values. In particular there are **no** arbitrary first derivatives on its right side.

## Localizing by the rolling center, also at umbilics

Work in a patch avoiding simultaneous opposite saturation, small enough to have only one sign on the support of $F$. Use that choice as the normal $N$, so $\epsilon=1$, and put $C(x)=x+RN(x)$. For each saturated $u$,
$$
                        D C\,u=0,\qquad \nabla_S^2 C[u,u]=0.           \tag{2}
$$
For the second assertion write $B=-DN$ on the tangent plane. Then $DC=I-RB$ there. The ambient normal component of the Hessian along $u$ vanishes because $(I-RB)u=0$. Its tangential part is $-R(\nabla_u B)u$. For every tangent $w$,
$$
       \langle(\nabla_u B)u,w\rangle
                   =\langle(\nabla_w B)u,u\rangle=0.
$$
The first equality follows from the full symmetry of the covariant derivative of the second fundamental form (commute the ambient partial derivatives in normal coordinates). The second follows by parallel transporting $u$ in direction $w$ and using the maximum $1/R$. This proof does not assume simplicity.

Consequently replacing $f$ by $f\,\chi(C)$ in (1) just multiplies its value by $\chi(C)$, for **any** smooth function of the center. The same is true for all zeroth-order terms. Thus every identity with compactly supported $f$ holds as an equality of signed measures pushed to the center space. It still holds with arbitrary bounded Borel multipliers in that space.

Restrict now to the complement of centers of separated tight chords. This loses no $F$-mass. Indeed the omitted centers are the compact set of midpoints of the double normals, and any point sharing a center with another point of $S$ supplies an actual nonzero tight chord in the record. In particular it belongs to $J$, over which $F$ has zero mass. To justify the record assertion, every site and normal of $S$ is approximated with its chosen sign on the images, by Hausdorff convergence and the normal ball test, and every other site is approximated along the same subsequence.

On the remaining centers there is a unique foot $p(c)$ on $S$ for any center in the range of $C$ on the compact support in question. This is a bounded Borel function since limits of nearest points are nearest points. Use $f(x)=\rho(x)|x-p(c)|^2/2$ in the pushed identity. This is legitimate by expanding the square into the finite list of ordinary smooth tests $\rho,\rho x_i,\rho |x|^2$ and using their Borel multipliers. In taking derivatives $p(c)$ is a constant. At the matched foot the value and first derivatives vanish, whereas the Hessian on every unit tangent is $\rho(x)$. Thus all terms vanish except $-R\int\rho\,dF$ on the retained centers. This proves that $F$ vanishes on the patch. A countable cover and the null-length simultaneous set give $F=0$ globally.

## The first-order system

It follows from the projection observation in the arc proof that $T$ vanishes on all zero-length sets. On the smooth region near $A$ normal fields in the equilibrium equation give twice the contraction of $T$ with the second fundamental form equal, up to sign, to the normal force $\lambda$ supported on $J$. Since $T$ has no mass there, both vanish. The force is normal so it vanishes as a vector measure, which eliminates the original positive chord measure by testing with $x$. Thus near $A$ we have
$$
                        \operatorname{div}_S T=0,\qquad \mathrm{II}:T=0 ,
$$
in the distributional sense. Away from $A$ the stress is negative semidefinite by its definition.

In a patch of negative curvature let $U,W$ be smooth unit choices of the two asymptotic lines. The algebraic contraction equation gives
$$
               T=U\otimes U\,\alpha+W\otimes W\,\beta
$$
for unique signed measures. Indeed these are independent tensors spanning the kernel and the coefficient maps are smooth. Test the divergence equation with $f$ times the tangent vector dual to $U$ in the frame $U,W$ using the surface inner product. The only differentiated test term is $\int U(f)d\alpha$. All other terms act on $f$ by locally finite measures. Use a flow box for $U$ and the first-order transport observation. Off $A$ both coefficients are nonpositive by negative semidefiniteness and independence of the lines. Therefore any positive part of $\alpha$ would force a nontrivial open asymptotic subarc in $A$. Interchanging the roles gives the same conclusion for $\beta$. Thus $T$ is negative semidefinite here too.

## Definite curvature

In a positive-curvature chart the system makes $T$ locally continuous as a measure density. Here are details of the elliptic step. Write $T^{ij}$ for the contravariant components as coordinate measures, incorporating the area factor if there is one. Use the algebraic relation to express the 22 component in terms of the 11 and 12 components $z$. The equation for $z$ has the form
$$
             Pz=\sum_i A_i(x)\partial_i z+B(x)z=0
$$
with smooth coefficients. Indeed the divergence equation tested on covectors has only connection terms besides the ordinary derivatives of the components. The principal symbol is injective at each real nonzero covector $\xi$. A symmetric tensor annihilating $\xi$ has rank at most one and a rank-one tensor cannot annihilate a definite form by contraction unless zero. At a fixed center, Fourier transformation therefore gives
$$
             \|\nabla w\|_2\le C\|\sum_i A_i(0)\partial_i w\|_2.
$$

For completeness localize to a sufficiently small ball, extending the leading coefficients by their constant central values plus compactly supported smooth differences as small in supremum as desired. Let $w$ be a compactly supported cutoff of $z$ there and suppose $z$ is locally in $H^s$ for an integer $s$. Then $Pw$ belongs to $H^s$. Apply the constant estimate to the multiplier
$$
             M_\delta(\xi)=(1+|\xi|^2)^{s/2}(1+\delta^2|\xi|^2)^{-1}
$$
acting on $w$, for $0<\delta<1$. The commutator $[A_i,M_\delta]\partial_i w$ is bounded in $L^2$ by $C_s\|w\|_{H^s}$ uniformly. To see it, the derivative of the multiplier is bounded by $C_s\langle\xi\rangle^{s-1}$, where $\langle\xi\rangle=(1+|\xi|^2)^{1/2}$. The difference between frequencies $\xi,\eta$, times $|\eta|$, is bounded by
$C_s|\xi-\eta|\langle\xi-\eta\rangle^{|s-1|}\langle\eta\rangle^s$
by the line integral and $\langle\eta+\theta\rangle^{s-1}\le C_s\langle\theta\rangle^{|s-1|}\langle\eta\rangle^{s-1}$. Convolution with the rapidly decreasing transform of the coefficient difference gives the bound. The same weighted convolution estimate without derivatives handles multiplication in $H^s$. Absorbing the small supremum differences times $\|\nabla M_\delta w\|_2$ thus bounds this last norm independently of $\delta$. Fatou gives $w\in H^{s+1}$. Start at $s=-2$ since localized measures have bounded Fourier transforms, and iterate on successively smaller balls to $H^2$. The Fourier transform is then integrable by Cauchy–Schwarz in two dimensions, giving continuity.

On the complement of $A$ in this chart the negative semidefinite tensor has zero contraction with a definite form, so vanishes. This complement is dense, hence the continuous density vanishes throughout.

Combining both signs of curvature and the null parabolic subset of $A$, $T$ is everywhere negative semidefinite. The ambient dilation test forces zero total trace, hence $T=0$. The pointwise separating forms on $A$ eliminate both signs of the underlying measures, as in the zero-length theorem. This contradicts the assumed failure of strict release. The uniform decrease argument therefore gives $e_*=0$.

The result concerns the active geometry of a near-minimizing sequence, not the contact sets of a single initial example. In particular it does not presuppose regularity of limiting surfaces beyond the stated local hypothesis, or produce the needed minimizing sequence with strict observation margins.
