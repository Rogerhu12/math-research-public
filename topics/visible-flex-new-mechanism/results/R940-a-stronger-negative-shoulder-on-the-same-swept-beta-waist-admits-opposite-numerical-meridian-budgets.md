# A stronger negative shoulder on the same swept Beta waist admits opposite numerical meridian budgets

The protected waist is the same curve as in [the complete proof for the previous mouth](R940-the-true-transverse-beta-rim-has-complete-rolling-center-exposure-and-a-closed-thick-reflected-sphere-with-a-moving-circular-seat.md). The swept arc, the opposite material landmarks, the planar curvature and the initial frame have the same mathematical definitions. We change the intrinsic and physical negative shoulder. Material meridional arclength is \(z\), material waist arclength is \(u\), and \(g=dz^2+J(z)^2du^2\), with \(J(0)=1,J'(0)=0,J''=-KJ\). The selected new prescription is
\[
d=3/5,\quad a=9/25,\quad\delta=1/131072,\qquad
K(z)=-d^2\ (0\le z\le a),\qquad
K(z)=-d^2[1-((z-a)/\delta)^4]\ (a\le z\le a+\delta).
\]
The end has \(K'=4718592/25\). The constant negative segment clears the forced weak circular sector because \(da=.216>.205\). The old \(d=1/2,a=.42\) mouth violated the equal-length condition for any positive radial pair in the [full diameter range supported by the quarter witness](R940-two-complete-meridian-lengths-are-linear-in-the-physical-support-of-a-positive-cap-on-the-true-transverse-beta-rim.md). Its length gap is greater than .00103593 on the first part of that range and greater than .01194882 on its last part.

## Actual constant-segment return

Run 48542018315, job 149136286755, artifact 16402669795, ZIP SHA-256 `6a37e52e5a1e5be13f02ce7c354670566b7c77e2564cca50f315af3f55a2edef`. The source and parameters are pinned at `44b373da1d50e5a49f9fce8f85122b2df224ad63`. The new unit-asymptotic calculation used seven physical curvatures and six physical exit levels on 4096 angles. It developed the selected \(d=.6,a=.36\) on 12288 independent angles. The retained `true-unit-asymptotic-numerical-exit-on-the-new-stronger-beta-shoulder.npz` has SHA-256 `cabe89ac2e687a38438903c96b40c8e04683bcef7d05a59aa39b52208a3f205c`. Its coordinate is the waist's unit asymptotic parameter. It includes the sampled position, normal, and the fixed-frame shape entries \(k,m\) on the constant negative surface. This return ends at \(z=a\).

At the chosen rolling radius .296, the sampled focal ratio is .917403, the largest norm of an inward rolling center is 1.133077, and its smallest normal support exceeds .0132104. The two axis normal latitudes are approximately \(-.041154,-.540268\). A bank of point donors under all sampled tangent planes with ball radius 1.166 produced \(L_x-L_y=-.04341643\) for a weak-axis donor of height 1 and \(+.77549926\) for a strong-axis donor of height .65. The integral is over each full normal meridian. For the first donor the two lengths are about 1.717987 and 1.761403. The changed negative profile therefore supplies candidates on both sides of the necessary equal-length relation left open by the old mouth's exclusion. These are discrete measurements at the constant-segment exit. Ordered exposure, both length signs and the radius budget at the parabolic exit require their own full-interval computation.

## Directed input for the complete new exit

Uniform dilation by \(s=6/5\) of this new physical surface yields normalized constant curvature \(-1/4\). In the scaled problem the waist radius is \(s\rho\), the terminal level has scaled depth \(sa=.432\), and the normalized unit-characteristic period and physical initial positions are recomputed from that scaled waist. Dividing the resulting positions by \(s\) and multiplying shape eigenvalues by \(s\) recovers the original surface. The true radial and angular derivatives use the same homothety. This use of the characteristic inequalities is independent of the numerical arrays of the earlier \(d=1/2\) mouth.

The terminal strip uses its own common characteristics and genuine \(K'_*\). The normalized and physical gauges are related before allocating the material error terms. For a normalized periodic abscissa \(x\) of length \(L\), the speed in the final material curve, relative to \(x/L\), is
\[
J_b\,\frac{du_b}{d(x/L)}
  =\frac{J_b}{J_a}\exp\!\left(-\int_a^b C_u/J\,dz\right)
       \frac{2L\cos f}{s\cos\psi}.
\]
Here \(C=m/k,\ \cos\psi=v>0\), \(A+B=2\cos f\,T_{\rm principal}\) in the normalized system, and the derivative inside the exponent is evaluated along the same common characteristic. This speed lets a whole-cell test integrate ordered pairs in either order. Write \(Y=X-.296N\). Along the rim the relevant derivatives, divided by this positive material speed, are \((1-.296k)T-.296kC V\) and \(k(T+C V)\) for \(Y\) and \(N\) respectively. A direct separated-pair test uses \((Y_i-Y_j)\cdot N_i\). For nearby points an exact integration over the intervening material triangle uses \(Y'(\xi)\cdot N'(\eta)\) with the two possible orderings. Multipliers on the first and last partial cells range independently in \([0,1]\); complete interior cells retain their entire signed contributions. A positive diagonal derivative gives strict exposure for distinct points of a common cell.

For smooth convex supports agreeing on the two common boundary jets, each mirror length is affine in support. Two true opposite signs would allow their convex interpolation to satisfy both lengths with one cap while preserving common boundary data and a common inward rolling ball. Radial equality of the full interior metric remains a separate global equation.

The new directed donor calculation includes a centered ball of radius .001 in each center hull and explicitly checks separation from every contact plane. Whenever these checks close, support above .001, up to the stated smoothing tolerance, gives an isotropic positive-flow margin over the full positive cap. Convex interpolation preserves that margin.

## A full angular moment on arbitrary positive rotational disks

Parameterize the intrinsic metric from pole to mouth by \(dl^2+C(l)^2d\theta^2\), with the angular period \(2\pi\). Write the outward positive shape operator in the orthonormal angular and meridian directions as \((k,m;m,n)\). Let \(a=\langle k\rangle_\theta,\ b=\langle n\rangle_\theta\). In this orientation averaged Codazzi gives \((Ca)'=C'b\). The same formula holds on reversing the meridian arclength. With \(K=-C''/C\) it gives the exact identity
\[
W=(Ca)^2+(C')^2,\qquad W'=2CC'(ab-K).
\]
The identity applies to a \(C^2\) immersion and \(C^2\) radial metric on the open disk with continuous second form. Distributional Codazzi suffices: angular derivatives integrate to zero and the averaged equation gives \(Ca\) continuously differentiable. The limit at a regular pole is \(W=1\). No physical reflection assumption enters this argument.

At every positive circle, \(k>0\) and \(n=(K+m^2)/k\). Consequently
\[
ab-K=a\langle m^2/k\rangle+
  \frac K2\left\langle\frac{(k(\theta)-k(\phi))^2}{k(\theta)k(\phi)}
    \right\rangle_{\theta,\phi}\ \ge0 .
\]
If the principal radii are at least \(r\), this gives \(ab-K\ge ar\langle m^2\rangle+Kr^2\operatorname{Var}(k)\). The opposite inequality is \(ab-K\le(1/r-a)(a-rK)\le(1-r^2K)^2/(4r^2)\): each positive shape matrix has trace at most \(1/r+rK\), and the trace estimate survives averaging. Thus on each subinterval with \(C'\) of one sign, the actual variation of \(W\) bounds the weighted angular variance in both shape entries. Equality throughout an open interval where \(C'\ne0\) forces \(m=0\) and \(k,n\) constant on each circle there. In particular \(W\ge1\) between the pole and the first maximum of \(C\). If \(C'<0\) between that maximum and a mouth with moment \(W_*\), then \(C_{\max}^2-C_*^2\ge4r^2(1-W_*)_+\).

The new terminal computation evaluates \(Ca=(2\pi)^{-1}\int kJ\,du\) with its own directed spatial speed and \(C'=(J'/J)C\) with the exact strip bound. Thus neither angular bin width nor the asymptotic parameter itself is used as a substitute for the true material weight. These inequalities are necessary for the specified positive radial realization. The two meridian lengths and this moment leave further interior shape conditions open.

