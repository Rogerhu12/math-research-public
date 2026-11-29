# R858. Continuous ordered normal balls across the two Enneper seams

The inputs are the marked R851 or R855 physical shell, its actual retained meridian Fourier tensor, and one complete retained spatial and design vector. A successful calculation concerns that vector and that shell. The two projective signs of every ordered chord are required at the same radius. This paper provides the covering theorem and the directly computable branch tests. No R851 or R855 terminal is presumed to have passed these tests.

## 1. A local matrix test that also proves immersion

Use coordinates $(t,s)$ on a genuine open surface patch, with $s$ in radians. Let $B$ be a closed convex rectangle in one lift of these coordinates, possibly split internally at material knots. The position $X$ and all its first and second derivatives must be continuous on this rectangle. Bounds may use the hull of separately verified one-sided jets across the internal pieces. Let $\mathcal J$ be a convex enclosure of all $DX$ there, $\mathcal H$ enclose the three world-valued second partial derivatives, and $\mathcal C$ enclose $X_t\times X_s$. A positive lower bound $\ell$ on the length of every actual cross product is required. With $C\in\mathcal C,\ H\in\mathcal H,\ J\in\mathcal J$ require both matrices
$$
 \ell J^TJ-\tau\,e\, C\cdot H\succeq0,\qquad e=+1,-1 .                 \tag{1}
$$
For injectivity on each accepted box also require a positive lower bound on the minimum singular value of $J\in\mathcal J$. It suffices to test two diagonal lower bounds and the minimum of their product minus the squared maximum absolute off-diagonal bound. Changes of the two coordinates by a common nonsingular constant matrix preserve the criterion when all three enclosures are transformed.

For $u,v\in B$, write $d=v-u$, $\bar J=\int_0^1 DX(u+hd)\,dh$ and $C=C(u)$. Then
$$
 X(v)-X(u)=\bar Jd,\quad
 2C\cdot[X(v)-X(u)]=\int_0^1 2(1-h)\,C\cdot D^2X(u+hd)[d,d]\,dh .
$$
The nonnegative density on the right has integral one. Apply (1) with this *one* $\bar J$ to all the Hessians in the integral. Since $|C|\ge\ell$ one gets
$$
 |X(v)-X(u)|^2-2e\tau n(u)\cdot[X(v)-X(u)]\ge0,\quad
 n=C/|C| .
$$
Interchanging $u,v$ proves the reverse ordered test on the same box. The bound on $\bar J$ gives local injectivity even for labels on a shared seam. Positive definite (1) holds after sufficient subdivision near each point where the immersion is regular and $\tau\max|\kappa_i|<1$: the pointwise limiting matrix is $|C|(g-e\tau\,\mathrm{II})$. Subdivision alone provides no certificate at equality.

For disjoint parameter blocks use the two actual position intervals and the normal interval at each source, or the squared sphere distances $|X(v)-(X(u)+e\tau n(u))|^2-\tau^2$. A signed threshold includes both signs, both orders, and a positive position-separation bound for distinct labels off the local atlas. A position gap at least $2\tau$ pays all four signed inequalities. These are independent of the angular parametrization. In particular a proof at fixed ($t$, raw $s$) transfers to the actual material angular mark only after the same mark is proved single-valued and increasing. The statements here use no estimate based on a finite mesh nearest neighbor.

## 2. The actual paid representation and its seam test

Read the complete original book identity, the mode count, the ordered native knots $t_i$, the real and imaginary parts of both residual components $c_{k,i,0},\ldots,c_{k,i,5}$ and the exact spatial and design vector. Test the full energy-free metadata association before consuming any field. The mode factor is $1$ at zero and $2$ otherwise, and only the real part of $c_ke^{iks}$ contributes. At each internal knot first compare **exact binary-rational coefficients**. For a cell of duration $h$ the left triplet is
$$
 c_0,\qquad 5(c_1-c_0)/h,\qquad
 20(c_2-2c_1+c_0)/h^2 .
$$
The right triplet uses $c_5,5(c_5-c_4)/h,20(c_5-2c_4+c_3)/h^2$. Store every difference before deciding whether the donor already has exact shared residual jets and two zero seam triplets. The native constructor and an FFT on each coefficient do not prove the identities. Given a mismatch, define a new spatial representative by taking the rational arithmetic mean of the two incoming triplets for each internal knot and using the exact zero triplet at both outer ends of the residual. Hermite reconstruction gives six unique new controls. The original binary tensor remains the parent. For each cell and each $p+b\le2$ the original-to-reconstructed cylindrical jet change is bounded by
$$
 \sum_k (2-\mathbf1_{k=0})k^b
 \max_j\!\left[\,\left|{5!\,\Delta^p d^{\rm re}_{k,j}\over(5-p)!h^p}\right|
                  +\left|{5!\,\Delta^p d^{\rm im}_{k,j}\over(5-p)!h^p}\right|\,\right] ,
$$
where $d$ is the change of controls and the imaginary zero mode is discarded. The helper permits the looser sum of the two separate maxima. The same Bernstein envelope controls every intermediate point on the source cell.

Complete the central patch with its exact Hermite base. At the hard core end use the actual polynomial
$$
 U(\zeta)=\zeta-\bar\zeta^3/3,\qquad Z=\Re\zeta^2,\qquad
 \zeta=(T+At)e^{is},\quad T=3/4 .
$$
Here $A$ is the prescribed inner traversal rate and the positions and both radial derivatives are differentiated from this single expression. At the opposite end take the value and derivatives of the same outer curve that is actually selected for the follow-up. Use the normalized horizontal direction $U((T+At[1-S(t/.025)])e^{is})/|U|$ through the ghost, then the constant-radius expression, with $S$ the original quintic cut off as prescribed. These formulas retain the angular drift in all six world jets.

The complete follow-up may choose the original R734 axial reference height on the deep material: with $d=(1-t)\,\mathrm{CUT}/(1-t_0)$ and positive scale $b$, use
$$
 R=R_b-bd,\qquad Z=Z_{\rm top}-b\int_0^d W(\xi)\,d\xi .
$$
This position is a newly paid spatial representative even if its difference from a stored finite-shift primitive is very small. The frozen target metric and all its chosen design coefficients remain the original input. Read or enclose the original finite-shift height, slope and second derivative independently to account for this difference. Alternatively use a continuously reconstructed cubic slope primitive with both sides of every material knot matched exactly and verify the same endpoint bounds. A finite binary seam discrepancy can never be removed merely by adding its magnitude to the declared reach.

All surviving tensor-product controls of the spatial vector must be included, with the original fixed index ordering and both radial and height channels. For a nonzero R851 logarithmic wave the old positive floor in $\log\max(1-t,10^{-12})$ freezes its value while its reported derivatives keep varying. An original literal $C^2$ conclusion at that internal circle needs its actual matching traces. The follow-up uses the uncapped phase on every $t<1$, the factorized base $64t^3(1-t)^{10}/(1-t_0)^7$ beyond the cut, and zero value, first and second traces at $1$. R855's corrected source has those literal formulas. Report any changes of field identity, world jets and the three Gram components. An estimate for a canonical reconstruction does not qualify the prior binary surface.

## 3. Finite coverage of both physical seams and the infinitely deep collar

In the central patch, split at the native $t_i$, the actual cutoff and switch breakpoints, and the finitely many relevant centers of the logarithmic local columns. Restrict the corrected Bernstein polynomials before differentiation. The local and angular basis functions are finite, and the ghost's denominator is bounded below by $T(1-(T+.0075)^2/3)$. In each true quadrant use $u=\tan((s-q\pi/2)/2)\in[0,1]$ to enclose $\cos(ks),\sin(ks)$ by rational midpoint rotation and a rigorous angular-width allowance. Derivatives for (1) are still with respect to $s$, multiplying each complex mode by $ik$. Adjacent rectangles across a quadrant boundary share the same lifted $s$ after an exact full-period translation, so their coordinate hull includes the whole straight connector used in (1).

For $t<0$ near the hard inner rim, use the above core expression with $T+At>0$. Its $0,1,2$ transverse derivatives agree identically in $s$ with the reconstructed shoulder. Differentiating the identical boundary expressions gives the mixed and angular traces. This constructs one $C^2$ rectangle through that seam, including connectors that cross it. For the center of the disk use Cartesian material coordinates: the cross product is oriented and nonzero at $\zeta=0$. The core–core ordered normal balls may alternatively be accounted for by the midpoint estimate of R853. Only the mixed core–shoulder boxes then require the polar overlap.

For $t>1$ sufficiently close to the outer seam extend into the true flat annulus with
$$
 \rho=R_b+B(t-1),\qquad Z=Z_{\rm top},\qquad
 (X,Y)=\rho\,U(Te^{is})/|U(Te^{is})|,\qquad B=b\,\mathrm{CUT}/(1-t_0).
$$
This chart extends a positive distance into the stationary flat region. After rotating the entire active part backwards, a stationary rotational ring retains every azimuth. The true raw marks on this ring are periodic and free of zeros in their angular derivative. A virtual continuation only outside the actual flat radial interval cannot pay a physical pair. On the stationary bottom use Cartesian base coordinates across every mark boundary with the original $(1-|x-x_j|^2/r_j^2)_+^{5/2}$; the graph is $C^2$ even where its third derivative need not exist.

There are infinitely many genuine R734 subintervals accumulating at the outer hard circle. For $d\le d_0$ on the mother cell $L/2\le d\le L$ one has $|W|\le8L^3$, $|W'|\le8L^3[10/L+C(1+|\log L|)/L^2]$ with the original narrow transition widths. Thus $Z-Z_{\rm top}=O(d_0^4)$, $Z_t=O(d_0^3)$ and $Z_{tt}=O(d_0(1+|\log d_0|))$ uniformly through all deeper cells. For the true shifted cubic primitive use rigorous Bernstein bounds on the one-sided slopes of the stored cubics or their shared replacement; the given Hermite endpoint formulas and each true transition width provide the same $o(1)$ second-derivative bound. Each spatial log wave times the true deep cutoff has radial derivatives through order two bounded by explicit constants times $D^{10-p}$ for $0<D=1-t\le D_0$ and $p\le2$. The finitely many local wavelets vanish beyond their last actual support. The angular harmonics cost $k^b$ for $b$ angular derivatives. Bound these terms using the actual finite vector. One closed interval including $t=1$ then covers all remaining depth; success requires the resulting boxes to pass (1) or the far test. A cutoff by iteration count is insufficient.

## 4. The complete closed-shell pair ledger

The active–active normals rotate together. The inactive unmarked part consists of selected pieces of a convex parallel body $K+\overline B_a$, $a=.070$. For an outward normal $n(x)$ the supporting plane and the interior tangent ball of radius $a$ pay both signs and both orders at $\tau<a$. Removing the unused flat top interior only removes tested pairs. The R855 vertical cylinder and both C² joins belong to this same parallel body. For pairs wholly on the marked flat bottom, the global graph extended by zero gives both signs directly from $\tau\sup\Vert D^2h\Vert<1$. For the disjoint marks the latter follows for example from $20h_{\rm mark}/r_{\min}^2=1.25$ as a Hessian bound. Each marked support lies at horizontal radius $<.23$, a distance $>2\tau$ from the stationary rim and top annulus.

For every active block explicitly verify separation from all stationary marked supports for all relative phases, for example with the cylinder containing every mark and its true vertical height range. For the other static pieces use exact full-azimuth extrema in both ordered signs against the true circle, the continuous stationary meridian intervals, and both closed flat radial intervals. The wall meridians in R855 include the entire vertical segment. For example the squared distance from an active sphere center $X+e\tau n$ to a rotational circle $(r,z)$ has azimuthal minimum
$$
 (\lVert X_h+e\tau n_h\rVert-r)^2+(X_z+e\tau n_z-z)^2 .
$$
In the reverse order the squared distance to a centered orbit of normal-ball centers is $(\lVert X_h\rVert-|r+e\tau n_r|)^2+(X_z-z-e\tau n_z)^2$. Subtract $\tau^2$ in each formula. On the top flat patch near the physical seam, use the joint chart of §3 with actual neighboring azimuths. On the rest of that patch and the curved static pieces use the ordinary far test; a tiny chord is never discarded by a floating cutoff. When the unmarked rotational reductions apply they cover the continuous motion. The stationary marks retain their orientation, hence the separate all-phase mark tests.

Index the complete active squares and cross pairs, the self-diagonal included. At each division reuse the saved true source jets keyed by donor, canonical reconstruction, chart, parameter box, precision and depth. Close a pair only by a recorded analytic class, a strictly separating far inequality or (1) in a common patch. Persist every returned subdivision and the unprocessed frontier. At any finite budget an unfinished pair remains open. With a verified atlas, positive immersion on every chart, separation of every distinct material pair outside those local charts and both ordered normal-ball inequalities, the compact injective $C^2$ closed immersion has reach at least $\tau$. Indeed two different nearest labels at distance $h<\tau$ would give $\Delta\cdot n=\pm|\Delta|^2/(2h)$ at one nearest label, contradicting the corresponding certified sign. All uniform diameter, material metric error, unaligned motion and holding requirements retain their separate obligations.


## 5. The material six-jets of the same certified spatial object

The canonical raw surface just defined retains the donor's complete spatial vector and frozen design. The new material angular mark is the **continuous** normalized circumference primitive with zero at $s=0$. It generally differs from the previous 129-node trigonometric primitive. Put $v=|Y_s|$, $I(t,s)=\int_0^s v(t,\xi)\,d\xi$ and $C=I(t,2\pi)$. A positive interval lower bound on $v$ gives $\beta=2\pi I/C$, with $\beta(0)=0$, $\beta(2\pi)=2\pi$, and $\beta_s>0$. All material angles are covered by the raw atlas. At the hard core seam $v$ and its first two radial derivatives are independent of $s$ by the true Enneper conformal data and their identical angular derivatives. At the hard outer seam the angular speed is $R_b\omega'(s)$; its first radial derivative is $B\omega'(s)$ and its second is zero. Thus the two marks are the identity and the true outer azimuth, respectively, with the required transverse traces.

For every coefficient of $Y_{tt}$ take its actual angular derivative, including the normalized horizontal direction and all trial columns. At internal meridian knots the shared second-jet functions agree identically in $s$, hence also after this derivative. At the infinitely deep seam the trial remainder of radial order two is $O((1-t)^8)$ even after a single angular derivative of every one of the finitely many modes. The axial term has no angular derivative. Consequently $Y_{tts}$ exists continuously through these seams, without requiring a continuous third radial derivative. Compute
$$
 v_t=\frac{Y_s\cdot Y_{ts}}v,\qquad
 v_{tt}=\frac{|Y_{ts}|^2+Y_s\cdot Y_{tts}-v_t^2}{v}.
$$
The interval code integrates $v,v_t,v_{tt}$ on each complete true angular cell with the positive chart weight $2/(1+u^2)$, retains all cumulative enclosures, and uses
$$
 \beta_t=\frac{2\pi}{C}(I_t-I C_t/C),\qquad
 \beta_{tt}=\frac{2\pi}{C}(I_{tt}-I C_{tt}/C)-2(C_t/C)\beta_t .
$$
Differentiating $\beta_s=2\pi v/C$ gives the mixed and angular second derivatives. The implicit inverse then gives all six world material jets, including both radial differentiations, and all three components of the relative Gram matrix. Structural material constants originally calculated from the frozen design are recomputed once and charged with their own identity. The selected material coefficients and source functions are never fitted to the reconstructed world object. If the all-angle or radial interval budget remains open the software records its extent. The multiple complete-rotation bounds for moving points against stationary marks are only sufficient for the required quarter-turn family. A negative result using a wider relative-phase interval alone does not exhibit a failure on the smaller family.


## 6. One explicit continuous target and the old finite material readouts

The accepted R851 record stores the ten binary64 design coefficients. The producing entry describes its material as the positive outer $W$ and the central $m_0,R_0$ with the named logarithmic basis. It does not serialize every real-number evaluation rule or rounding convention. R858 therefore fixes the following full real target as the interpretation of that stored design. This is its first completely explicit continuous identity. The original finite evaluator and the new whole-real definition have distinct identities. Only actually retained finite rows are compared. Every later R858 or R859 mesh uses the same target.

For the primary target, let $t_0,R_b,R_o,I,L,\gamma$ be the exact rational values of the IEEE-754 binary64 literals $.82,1.02,.22,.60,1.52,.30$ in the bound R851 source. Put $T=3/4$, $c=1/512$, $S=R_b/R_o$, $B=Sc/(1-t_0)$. Perform **all subsequent arithmetic in the reals**, including products, divisions, power basis conversions, square roots, integrals and exponentials. The ten retained coefficient values, in their original order (five for $m$, five for $D$), are the exact dyadic rationals represented by their bytes. No design is reselected. A second comparison evaluates the displayed decimal root constants as exact rationals. It is a distinct rounding-sensitivity check. Every strict scalar exclusion reported from their interval hull holds for the primary target, irrespective of this interpretation.

Let $S_5(y)=10y^3-15y^4+6y^5$ on $[0,1]$, constant outside. For $t_0\le t\le1$ put $d=c(1-t)/(1-t_0)$. On the complete mother cell $L_n/2\le d\le L_n$, $L_n=c\,2^{-n}$, set $x=L_n/R_o$ and
$$
 H=\tfrac12-\tfrac12 S_5\!\left(\frac{d/L_n-(1+x)/2}{x/2}\right)
 +S_5\!\left(\frac{d/L_n-(3/4-x)}{2x}\right)
 -\tfrac12 S_5\!\left(\frac{d/L_n-(1-x)}{x/2}\right),\qquad
 W=\frac{d^5}{32}(256/d^2)^H .
$$
Set $W(0)=0$. On that outer branch the target is exactly $m=B\sqrt{1+W^2},\ D=R_b-B(1-t)$. Here $0\le H\le1$, $0\le W\le8d^3$, and the three steps have uniformly bounded first two derivatives in their rescaled arguments. In the original $d$ these bound $H'$ by $C/d^2$ and $H''$ by $C/d^4$. Logarithmic differentiation gives $W'=O(d(1+|\log d|))$ and $W''=O(d^{-1}(1+|\log d|)^2)$. Thus $W^2$ and its first two derivatives tend to zero at the real endpoint, and the targets have the matching $C^2$ outer traces. At successive mother boundaries the same $H=1/2$ with zero first two step derivatives occurs on both sides. The finite-shift spatial primitive and its finite log-phase floor do not appear anywhere in $m,D$.

For a six-control degree-five Bernstein polynomial $P$, prescribe the value, first and second derivatives at both endpoints in a variable of total length $h$ by the control lists $(v,v+hv'/5,v+2hv'/5+h^2v''/20,w-2hw'/5+h^2w''/20,w-hw'/5,w)$. For $0\le t\le t_0$, let $u=t/t_0$, $p=u^3(1-u)^3$. Form the speed controls from the start jet $(I(1+T^2),2TI^2,2I^3)$ and the end jet of the exact outer speed above in $t$, with $h=t_0$. Set
$$
 m_0=P(u)+140\left(L/t_0-\tfrac16\sum P_i\right)p,\qquad
 \ell(t)=\int_0^t m_0(v)\,dv .
$$
The factor $140$ is the inverse of $\int_0^1u^3(1-u)^3\,du$. The radius polynomial in $\ell/L$ starts at $(T(1+T^2),(1+3T^2)/(1+T^2),4T/(1+T^2)^3)$ and has end jet $(R_b-Sc,1/v_*,ww'/(Sv_*^4))$ in $\ell$, with $w=c^4/2$, $w'=2c^3$, $v_*=\sqrt{1+w^2}$ and $h=L$. Denote it $D_0$. With $T_j$ the ordinary Chebyshev polynomial, define on the central part only
$$
 b_j(t)=64\gamma [t(1-t)]^3[1-S_5(t/t_0)]T_j(2t-1),\qquad
 m=m_0\exp{\textstyle\sum a_jb_j},\quad D=D_0\exp{\textstyle\sum b_j^{\rm design}b_j}.
$$
Here the second five design numbers are denoted $b_j^{\rm design}$. Each basis has zero value, first and second derivatives at both ends and is extended by zero after $t_0$. No wave, logarithmic cutoff or rounded polynomial convolution defines this design basis.

The original source separates spatial $v,v_1$ from material $W,W'$ in the output of `SlopePrimitive.at`. Columns four and five of the zero-based numerical tail table are $W,W'$; the reference selects those columns for its outer metric. Its central BPoly and polynomial operations were binary computations. The new consumer encloses the structurally defined controls with outward operations, integrates the Bernstein controls cumulatively and uses the exact antiderivative $u^4/4-3u^5/5+u^6/2-u^7/7$. It records the actual numerical $m,D$ from **every retained terminal work and independent radius** beside the corresponding outward real interval and the signed discrepancy. The physical shell mesh supplies its Cartesian curvature peak. Its three-dimensional arrays do not imply a third stored marked-metric table. Original unqueried microscopic radii acquire no numerical R851 readout by this comparison. A rejection derived for a reconstructed spatial field applies to the precisely fixed primary target above.
