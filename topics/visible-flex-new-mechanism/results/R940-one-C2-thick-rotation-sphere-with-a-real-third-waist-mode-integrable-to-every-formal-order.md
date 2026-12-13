# One thick rotation sphere with a real third waist mode integrable to every formal order

**Proved.** There is a single $C^2$ embedded rotation sphere $X_0$ with planar geodesic waist of length $2\pi$, and one sequence $X_d\in C^2(S^2,\mathbb R^3)$, $d\ge1$, such that
$$
    X(e)=\sum_{d\ge0}e^d X_d,\qquad dX(e)^T dX(e)=g=dX_0^T dX_0
$$
as formal series. The formal waist speed in outward normal angle $\eta$ is $1+e\cos(3\eta)+O(e^2)$. The surface and jets have a horizontal mirror, three vertical mirrors and threefold rotational symmetry. The poles of $X_0$ are flat. The diameter is less than $2.56$ and reach is greater than $.34$.

In particular there is a $C^\infty$ curve in $C^2$ with this Taylor series. For the real motion along that curve from $-a$ to $a$ with $a>0$ sufficiently small the same diameter and reach bounds hold at every time and
$$
  \delta_{\rm mat}\ge a/4-O(a^3),\qquad
  \delta_{\rm E}\ge a/8-o(a).
$$
The relative error against this single $g$ is $O_m(a^m)$ uniformly for every $m$. Neither the size of the formal coefficients nor the error at fixed $a$ under refinement is controlled. This gives no genuine isometric motion or thirty-percent bound.

The [prescribed finite order construction](R940-every-prescribed-order-of-the-real-waist-amplitude-on-a-smooth-thick-sphere-of-diameter-below-275.md) used the second angular frequency and kept a positive limiting polar curvature at each finite step. To keep all orders here, the terminal rates tend to zero and the successive added layers accumulate at the two poles. Frequency three has enough decay for the low-order fields at each addition. A separate rescaling recovers a nonvanishing highest-frequency coupling on the new layer.

## 1. The equations with threefold symmetry

We use the notation and proofs of Sections 1 and 3–7 of the finite order construction. In this paper an index $j$ has angular frequency $3j$, and we write $\sigma=3/2$. In the equations for $U,V$ replace $2j$ by $3j$ everywhere. In particular $V$ is still the coefficient of $iv$, and the fundamental initial coefficient is $U_{11}=-1/2$. Products obey the same rule for indices and parity. The imposed mirrors and the threefold rotation allow no frequency one. The planar waist closes since its tangent rotates by $2\pi/3$ in each third of the material circle. We use the same zero higher fundamental waist coefficients and the same scalar odd rows $F_d$. A smooth finite-stage reference can be normalized by centering the waist, choosing one meridian in the $xz$ plane and reflecting in $z=0$.

At a constant end $B=Q^2$, $y=\exp(-Q(x-x_0))$, the regular finite-order rule works in powers of $y$ as in the [integer frequency construction](R940-even-and-odd-waist-resonances-and-their-quadratic-displacement-of-the-polar-axis.md). For the present $C^2$ claim one can also see the needed bound directly. All positive-order $U,V$ are $O(y^3)$. This holds at linear order by exclusion of the growing solutions. Inductively the source $H$ is $O(y^6)$, since $1+p^2=O(y^{-2})$. The nonhomogeneous terms in the two ODEs are $O(y^4)$. The mean is integrated from infinity. All positive frequencies are at least three, so a decaying homogeneous part plus the usual variation of constants gives $O(y^3)$, allowing one free stable datum per frequency. The induced changes of the normal derivative tend to zero at the pole, by the factors $f\sqrt{1+p^2}$ and $f^2$. This is sufficient for frame integration through the pole, as in the [fourth-order proof](R940-changing-the-real-waist-amplitude-on-a-fixed-thick-sphere-through-fourth-order.md).

The [reciprocity formula](R940-reciprocity-at-every-higher-harmonic-of-the-signed-waist-amplitude.md) holds with weights
$$
                       w_j=\frac{1}{3j((3j)^2-1)} .
$$
Indeed its component equation uses the actual frequency, and the homogeneous rigid rotation ambiguity is still absent. An invariant rotation vector would have to be parallel to the polar axis by the threefold symmetry and perpendicular to it by a vertical reflection. The product and pairing argument is otherwise unchanged.

## 2. A starting profile and the geometric estimates

Use $B=-1$ until $t=\arctan(1.9)/3$, then $B=Q^2$ with $Q=1.9$. The first row is zero, simply in $Q$. For every $j>1$ the denominator is $-\sin(3jt)+Q\cos(3jt)\ne0$. Indeed $\arctan(1.9)/\pi$ is irrational. Otherwise twice the cosine of twice that angle would be a rational algebraic integer, whereas $2(1-1.9^2)/(1+1.9^2)$ is not integral.

At the join $f=\cos t,\ p=-\sin t,\ z=\tan t$. Here $.362<t<.363$, $.934<f<.936$, $z<.38$, and $D_*=1+p^2-1.9^2 f^2<-2.02$, constant on the end. Also $z-p/f<.76$. The same quadratic-in-height bound as in the finite order construction gives squared radius about the origin at most
$$
                     .934^{-2}+.38^2+.76^2/2.02<1.28^2 .
$$
On the negative interval $n=f/\sqrt{1+p^2}\le1$. On the positive end its maximum is $\sqrt{f^2-p^2/Q^2}<.918$ using the join data. Thus the absolute principal rates $n,|B|n^3$ are below $2.80$. The decimal checks follow for instance from the alternating expansions for sine and cosine through degrees nine and ten with the first neglected term.

At each insertion write $Q$ for the current terminal square root. Replace part of that end, starting at $Y=\exp(-2Q(x-x_0))=\epsilon$, by $B=-Q^2$ for length $h/Q$ and then by a new positive end with square root $\nu Q$, where
$$
               \nu=1.01,\qquad h\ \text{near}\ 
                    h_*=\frac{\pi/4+\arctan\nu}{3k},\qquad k\ge2 .
$$
There may also be a small smooth perturbation with compact support inside the new positive end. With the same barred variables as in Section 3 of the finite order construction the limiting entry ratio $\bar p/\bar f$ is $Q$. Its minimum over the added region at the unperturbed crossing is $Q\tan(\pi/4-h_*)>.575 Q$. In fact $h_*<.263$, and the ratio is increasing on the new positive tail. Thus the limiting rates in the added region are bounded by
$$
                       \frac{1}{.575 Q},\qquad
                       \frac{1.01^2}{.575^3 Q}.
$$
The larger is less than $2.85$ for $Q>1.89$. Choose the additions and changes small enough at each step to keep all rates below $2.90$, and the new region's rates below $6/Q$. The terminal square root after $m$ insertions is $\nu^m$ times the adjusted initial one, which stays above $1.89$. The geometric inequalities persist after retuning and smoothing as in the finite order proof. Keep the cumulative increase in diameter smaller than half the initial slack, using summable allowances.

## 3. The matching step at a prescribed $k$

Start with independent rows through $F_{2k-3}$, and nonresonance at every index $j>1$. We verify the changes in the additional-layer proof. We continue to work at finite order in this section.

### Transfer on the long interval

Write $t=-\log Y$ on the old constant end, $0\le t\le T=-\log\epsilon$. Use $A=(U-V/Q)/2$, $C=(U+V/Q)/2$. With $a=A/Y,\ c=C/Y$ the two signed rates in the equations in $t$ are
$$
                      -(\sigma j-1),\qquad \sigma j+1 .                     \tag{1}
$$
The scaled mean has rate $+1$. Thus the bounds and convergence in Section 4 there apply, with strictly stronger forward decay at every positive index. At the new layer the limiting homogeneous incoming vector for the growing datum has $V=QU$. The discrepancy at exit is now
$$
       Q\big((1+\nu)\cos(3jh)+(\nu-1)\sin(3jh)\big) .
$$
This has a simple zero at $h=h_*$ for $j=k$. There are no other zeros at that angle for integer $j>0$. In fact $(\pi/4+\arctan\nu)/\pi$ is irrational by the same rational algebraic integer argument as above. The value of $U$ at exit for the crossing, with unit incoming $U$, is $\cos(3kh_*)+\sin(3kh_*)>0$.

The old rows converge in $C^1$ and are retuned as before. Here and below this convergence includes derivatives in the finitely many profile and layer parameters. For clarity, with any fixed number of previously solved orders strictly below $k$, their scaled positive-order fields become small uniformly far out on the old end and in the new region. In (1) the forward decay is at least $1/2$ and the backward decay at least one. The sources are at least quadratic in positive-order scaled fields. At first order the entering free scaled term at $T$ is $O(e^{-T/2})$. The nonresonant right condition bounds the returning term by a constant times this size. Inductively if earlier fields are $O(e^{-t/3})$, the sources are $O(e^{-2t/3})$. Forward integration gives $O(e^{-t/3})$, including the bounded left data. The relation at $T$ gives $O(e^{-T/3})$ at the right for the returned components and the mean, by the finite scaled transfers and the regular terminal rule with no constant forcing. Backward integration preserves $O(e^{-t/3})$. Boundedness of the left data here is exactly the invertibility argument using the old denominators and the backward factor in Section 4 of the finite order proof. The constants can depend on the old profile and $k$. On the new infinite end the polar estimate of Section 1 applied to barred data gives the same smallness for $\bar U/y^2,\bar V/y^2$ in the new radial variable $y$. This estimate concerns a fixed finite step as $T\to\infty$.

### Rescaling at the highest index

For $d=j$ multiply $a,c$ by $\exp(j(\sigma-1)t)$ as well. The nonlinear equations at those entries have the same source rule in the new variables because degrees add. The two rates become
$$
                   -(j-1),\qquad (2\sigma-1)j+1 .
$$
Across the new layer and its end use the barred $U,V$ divided further by $\epsilon^{j(\sigma-1)}$. In particular at the exit the unscaled size for a unit new coefficient in the highest index $k$ is
$$
                             r_*=\epsilon^{1+k(\sigma-1)} .
$$
All bounds on the highest-index system in Section 4 there now hold. Indeed every nonlinear source on the preceding constant interval still contains a backward factor, by $Q^2 U^2-V^2=4Q^2 AC$ in the positive highest-index series. The directed integrals therefore converge to the corresponding half-infinite preceding interval with a nonzero free first-order input. The right terminal condition uses $\nu Q$ in place of $Q$.

Prescribe $U=r_* b_*$ at the exit on both sides in the highest entry $(k,k)$. The unscaled difference in $V$ has the form $r_*(D b_*+P)$, with $D,P$ converging in $C^1$ and the unperturbed limiting $D$ having the simple crossing above. The fundamental difference at the original cut is $J_0+L b_*$. As in Section 4 there, $J_0$ tends in $C^1$ to the old next row and $L$ tends to zero. For this latter calculation in the ordinary barred units the imposed datum is bounded since $r_*/\epsilon\le1$, so the ordinary directed estimates suffice.

### The return coupling is nonzero

Use Section 5 there on the new positive end, in the extra rescaled highest-index variables. With a fresh $Y=\exp(-2\nu Q(x-x_{\rm exit}))$ the regular unperturbed terms are
$$
                       U_j=C_jY^{\sigma j},\qquad V_j=-\nu Q U_j .
$$
Here $C_1\ne0$ and the coefficient $g_2$ of $Y$ in $\bar p^2$ is positive since the exit ratio is below $\nu Q$. In the linearized equation (7) there replace $Q$ by $\nu Q$, $2j$ by $3j$. Put $d_*=-g_2 C_1$. The highest terms of the coefficient of $W_i$ in row $j>i$ and of the perturbation in row $j$ are respectively
$$
 2\nu Q(3j-1)d_*^{j-i}Y^{(\sigma+1)(j-i)},\qquad
 C_1(3j-1+\mathbf1_{j=1})d_*^{j-1} Y^{(\sigma+1)j-1}.
$$
Indeed each additional factor in the reciprocal with maximal power uses the fundamental $Y^\sigma$ and the $Y$ term in $\bar p^2$. These expansions are polynomials in $\sqrt Y$. For the adjoint extracting row $k$, the homogeneous exponent in variable $Y$ is $\sigma i$. The highest term at $i$ has exponent $\sigma k+(\sigma+1)(k-i)$ and coefficient $A_i d_*^{k-i}$, where
$$
         A_k=1,\qquad (2\sigma+1)(k-i)A_i=\sum_{l>i}(3l-1)A_l .
$$
There are no logarithms since the forcing exponents exceed the homogeneous exponent. Thus the highest power in the last moment is $(2\sigma+1)k-1$, with nonzero coefficient by positivity of $A_i$. It exceeds the exponent $2\sigma k$ for the impedance moment and the powers of the lower moments. The same small real perturbation argument gives nonzero $P$ at the limiting simple zero of $D$.

At the positive-$\epsilon$ crossing the exact reciprocity equation is now
$$
                   U_{11}(x_0)L=\frac{8}{9k^2-1}\,r_*^2 P .
$$
This is nonzero. Section 6 there therefore applies without a size assumption on the newly solved coefficient. It gives a simple root of $D J_0-LP$ away from $D=0$ when the old next row is nonzero. If necessary first use the preliminary layer in that section, with the same change of terminal rate, so the old next row becomes nonzero. Hence the new row is independent, and the earlier data of orders strictly below $k$ can be disturbed as little as desired away from the poles. The root may require very large data in order $k$ itself.

## 4. Avoiding every unintended resonance

We give details because the order is no longer prescribed in advance. Use real analytic parameter dependence of finite transfers, allowing smooth spatial transition functions. On each finite part with fixed parameter interval the ODE coefficients are analytic in the parameters with a uniform local complex neighborhood. For the scalar linear systems this gives analytic transfers by iterated integration. The inhomogeneous finite jet systems follow recursively, and the constant-end rule uses the same parameter dependence, either by the polynomial rule or by integrating with a fixed exponential variable. Compactly supported perturbations and smoothed transitions use fixed smooth profiles on rescaled intervals, with values and interval lengths analytic in the parameters. Only the lengths and analytic coefficients vary. The old constant interval added at each stage has length analytic for $\epsilon>0$. No assertion of analyticity at $\epsilon=0$ is needed.

At the start choose a sufficiently short smoothing length, retuning the fundamental. Every other denominator is analytic in this length and nonzero at zero length, so only countably many lengths are excluded. The individual denominators can be computed without solving for any other index. At each limiting layer crossing take the small positive-end perturbation above while analytically retuning $h$ for the crossing. For each $j\ne k$ the homogeneous limiting discrepancy is nonzero at zero perturbation. Choose the small perturbation avoiding all their zeros and keeping $P\ne0$.

On the final simple-root branch at $\epsilon>0$ the solved parameters are real analytic. More explicitly the earlier equations have an invertible derivative uniformly near their limiting solution, and the last pole-cleared equation has a simple root uniformly near its limit. The local analytic implicit functions agree by uniqueness on one sufficiently small open interval $0<\epsilon<\epsilon_0$. For each $j>1$ other than $k$ the actual denominator cannot vanish identically on this interval. After normalization its limit is a nonzero multiple of the limiting discrepancy. Indeed its incoming homogeneous coefficient is dominated by its growing part on the long interval, with a nonzero multiplier from old nonresonance at that fixed index. The new index $k$ is already nonresonant at the solved root. The countable union of discrete exceptional sets leaves arbitrarily small permissible $\epsilon$. For a preliminary layer the same argument applies jointly in $(\epsilon,h)$ on a small connected open rectangle adjacent to $\epsilon=0$. Each exceptional zero set is closed with empty interior, since for $j\ne k$ one can take the limit at the chosen crossing angle, and for $k$ one can use a nearby angle. The Baire theorem permits avoiding them in the open set where the next row is nonzero and $D\ne0$. Finally use the initial smoothing argument again with all solved rows retuned. This proves the nonresonance assertion needed for induction. It need not hold in the final infinite limit.

## 5. Passing to one sphere in $C^2$

We spell out the diagonal passage. At a stage with independent rows through $F_{2k-1}$ integrate the compatible jet at least through degree $k$. The frequency calculations above supply all entries needed for that degree, and any unused higher index can also be solved by nonresonance at the completed stage. The flat frame equations give actual coefficient maps, normalized by the same waist and mirrors. At later stages always use the same gauge.

Identify the source spheres by signed meridian arclength $s$ divided by half-length $L$ and by material angle. On either cap take fixed Cartesian coordinates with radius $v=1-|s|/L$ and angle $\theta$. For one fixed stage, replacing a far cap and retuning changes $L$ arbitrarily little since the cap length is $O(\sqrt\epsilon)$, and the old profile parameters converge. The length estimate follows by integrating $\sqrt{1+p^2}/f^2$ in the scaled region and using the explicit constant tail. Require these changes summable with $L$ bounded above and away from zero. On compact sets off the poles the old reference and its matched jet through any degree $d<k$ converge in $C^2$ as that insertion moves out. This follows from bounded-interval transfer and the frame equations, including the change of arclength variables. Smoothing after retuning can be made arbitrarily small here. For the initial finite region start with smooth profiles, and on an added cap the reference rates at the transitions obey the same bounds by monotone interpolation. For positive orders use the small scaled fields of Section 3 through the transitions, with fixed-stage constants. In particular one does not need $C^2$ convergence of a discontinuous-curvature block profile to its smoothing.

Here are explicit tail controls permitting the simultaneous choices.

1. On the current terminal cap the reference rates tend to $1/Q$, and the positive-order normal derivative coefficients tend to zero. At the next insertion the reference rates on the new region are below $6/Q$. Far enough along the preceding constant interval they too are below $6/Q$. The positive-order coefficients through any degree $d<k$ can be kept below any prescribed tolerance throughout this far part and the new region, by Section 3. Indeed $f\sqrt{1+p^2}U$ and $f^2V$ are bounded by the scaled fields times fixed-stage constants there. The meridian entry follows from Gauss by polynomial division around the positive reference angular rate, which has a fixed-stage positive lower bound on this tail. These estimates can first be imposed with slack and then preserved by sufficiently short smoothing.

2. The metric and frame equations are uniformly controlled in the fixed Cartesian coordinates near the pole. If the reference rates on a polar disk have magnitudes at most $K_*$, write $u=Lv$ for distance to the pole, $R$ for the radius. Then $|R_{uu}|\le K_*^2 R$, $R(0)=0$, $R_u(0)=1$, so $|R/u-1|+|R_u-1|\le C K_*^2 u^2$ using $R\le u$. From the metric $du^2+R^2d\theta^2$ its Cartesian matrix in the $v$ chart is $L^2 I+O(K_*^2 v^2)$, with first derivatives $O(K_*^2 v)$. This follows by writing the radial and angular projectors, whose derivatives are $O(1/v)$. Thus its Christoffel symbols are $O(K_*^2 v)$. If all orthonormal normal derivative coefficients through order $d$ have magnitude at most $K_*\le3$, the same bound times a uniform constant holds for the formal second fundamental form in this chart. The Gauss–Weingarten equations for $dX_i,N_i$ through $i=d$ are a finite linear system along any radial segment. Their derivatives are bounded by $C_d K_*$ times the maximum frame size through that degree, by metric comparability and the Christoffel bound. Consequently if the frame sizes on the boundary are at most $M$, then on a disk of radius $v_*$ they are at most $C_d M\exp(C_d K_*v_*)$, and the Cartesian second derivatives of $X_i$ are bounded by $C'_d M K_*$ there for $v_*\le1$. Here the frame is the pair of Cartesian derivatives and the normal, with their series coefficients. The constants use the common bounds on $L$.

3. Use fixed compact charts away from the polar charts. At the $m$-th insertion let $k$ be the current target, which tends to infinity because there is at most one preliminary insertion per target. Take the preceding terminal polar disk small enough that the old reference and all old frame coefficients through $k-1$ satisfy item 1 there, with tolerance at most $1/Q$ in positive orders. The disk can be chosen inside $v<2^{-m}$ inside the polar chart. Keep these bounds with a fixed enlarged constant on this disk after insertion, for instance $K_*=7/Q$ for all sufficiently late steps. To do so choose the start of the old far part from the uniform bound of Section 3 and then take the insertion sufficiently far beyond it. Allow a small overlap when identifying disks by $v$. On the complementary compact set require changes of frame and position through order $k-1$ in $C^1$ below $2^{-m}$, and changes of position in $C^2$ below $2^{-m}$. The preliminary insertion, if present, uses the same tolerances. These are finitely many specifications at each step.

For each fixed $d$, beyond a finite stage the preceding requirements apply through $d$. The old global maximum of position and frame sizes through that degree, increased by one, say $M_m$, satisfies
$$
                    M_{m+1}\le (1+C_d/Q)M_m+C_d 2^{-m}
$$
at late steps. Indeed inside the chosen disk integrate the frame system radially from its boundary. Its increase in each component is at most $C_d M_m/Q$ by item 2 and the boundary estimates. The position increase from moving along that radius costs at most $C_d 2^{-m}M_m$, which can also be absorbed in $C_d M_m/Q$ since $Q$ grows by $\nu$ per insertion up to a bounded factor. Thus $M_m$ stays bounded as $\sum_m 1/Q<\infty$. The second derivatives of the old and new maps separately on that disk are bounded by $C_d M_m/Q$. The changes of values and first derivatives there are bounded by the boundary changes plus $C_d M_m/Q$ by integration. Off that disk the changes already have a summable bound. Hence every fixed coefficient is Cauchy in $C^2$ on the common source.

The reference limit is a regular sphere. Near the poles the metric estimate of item 2 gives a positive limit with $L>0$ and the second derivative bounds give zero second fundamental form at the poles. Away from the poles the profile keeps positive radius and strictly increasing height on the upper meridian. To make the latter assertion explicit, at each step on the compact region outside the two chosen disks also limit the reductions of radius and of the positive meridian height derivative to a relative fraction $2^{-m-1}$ there, possible by compact convergence. This covers every nonpolar point from some step on. The symmetry and the increasing heights give embeddedness. The rate bound $\le2.90$ passes to the limit. The ordered normal layer proof of the finite order construction therefore gives reach greater than $.34$, since $2.90\cdot .34<1$. The diameter bound follows by the reserved slack. Passing each coefficient of the polynomial metric identity to the limit uses only finitely many derivatives of the maps of order one for that coefficient, and gives the single metric $g$ asserted above.

## 6. Actual smooth curves with flat error

Use a scalar smooth cutoff equal to one near zero and supported on $[-1,1]$ to sum the formal coefficients in $C^2$. In the $d$-th term $e^d X_d$ shrink the cutoff radius until the derivatives in $e$ through order $d-1$ of that term with cutoff are bounded by $2^{-d}$ in $C^2$. For each fixed order this gives convergence of derivatives and the prescribed Taylor coefficients at zero. The resulting curve has metric error flat at zero and retains the reflections and rotation. Its strict geometric margins persist by $C^2$ openness with slack. To see this directly, compare the tangent balls at a radius between $.34$ and the reference reach. The uniform curvature margin handles nearby points by Taylor expansion, and separated pairs retain strict separation inequalities at a slightly smaller radius by compactness.

The planar support equation $h+h''=W$ in normal angle gives $\partial_e h|_{e=0}=-\cos(3\eta)/8$, with no translation by threefold symmetry. The three marks at $\theta=0,2\pi/3,4\pi/3$ form an equilateral triangle whose circumradius has derivative $-1/8$. Their radii at $-a$ and $a$ therefore differ by $a/4+O(a^3)$ in absolute value. Any registration pays at least this much in maximum displacement by comparing the minimal enclosing balls of these triples.

Finally compare the images at $-a$ and zero. For a compact $C^2$ embedded reference, a rigid image of it at Hausdorff distance $O(a)$ can be written using a rigid motion $I+O(a)$ after composition on the right by a symmetry. Here are details. Take a nearest symmetry in the Euclidean norm on rotation matrices and translations (or in any equivalent local coordinates on the rigid group). The minimizing motions have bounded translation, and all limit points as $a\to0$ are symmetries. After right composition by the inverse of a nearest symmetry, if the deviation from the identity were much larger than $a$, divide by that deviation and take a converging subsequence. The resulting nonzero infinitesimal rigid field is everywhere tangent, by the signed distance expansion at the reference. Its flow preserves the reference by uniqueness of the flow on the embedded surface. Composing that flow for the size of the deviation with the chosen symmetry gives a closer symmetry, a contradiction. In this argument right composition and its inverse have uniformly bounded Lipschitz constants on the compact sets involved.

Register the reference to the image at $-a$. The identity already gives distance $O(a)$. Along any subsequence of optimal registrations one may thus extract a first-order rigid field after the symmetry adjustment. The signed distance expansion at each marked waist point of the image at $-a$ gives a lower bound to first order by the difference of normal velocities there. The rigid field has radial component $b\cos\theta+c\sin\theta$ on the reference waist. Its average on the three indicated marks is zero, whereas the radial change from the jet is $1/8$ at each. The maximum absolute difference is at least $1/8$, which proves the stated Hausdorff estimate. This controls the image change of the flat-error curve without asserting any convergence of exact isometries.
