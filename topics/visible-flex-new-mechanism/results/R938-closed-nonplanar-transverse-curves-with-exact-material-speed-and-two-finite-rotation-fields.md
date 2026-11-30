# Closed nonplanar transverse curves with exact material speed and two finite rotation fields

Use the normal plane $(E,N)$ and tangent $T$ of [the helical mother](R938-a-thick-helical-sphere-and-a-plane-turn-with-the-same-labelled-curvature-and-area-form.md). Write a vector as $(w,z)\in\mathbb C\times\mathbb R$ in this frame, with $E\times N=T$. The first input is a circle of material radius $\rho>0$, parametrized by $\phi$ with unit tangent $(i e^{i\phi},0)$. We construct complete spatial replacement curves of the same length with the same speed at **every** material angle. There is no numerical integral or truncated transformed Fourier series in this construction.

## One complete latitude

Rotate that tangent by $b$ about the in-plane unit axis with argument $-\phi+d$. For $c_\pm=(1\pm\cos b)/2$, the resulting unit tangent and its centered periodic primitive are
$$
 V_w=i c_+e^{i\phi}-i c_- e^{-3i\phi+2id},\qquad V_z=\sin b\cos(2\phi-d),
$$
$$
 \Gamma_w=c_+e^{i\phi}+\frac{c_-}3e^{-3i\phi+2id},\qquad
 \Gamma_z=\frac{\sin b}{2}\sin(2\phi-d).
$$
Rodrigues' rotation formula gives the first display; termwise differentiation of the second returns it. Thus $Y=C+\rho\Gamma$ is exactly closed and $|Y_\phi|=\rho$. If $0<|b|<\pi/2$, the projected chord between two parameters is at least $\cos b\,|e^{i\phi}-e^{i\psi}|$ in the normalized curve: use $|z^3-w^3|\le3|z-w|$ on the unit circle. In particular the section is embedded. A plane normal annihilating every $V$ must have zero axial component by its second angular harmonic and zero horizontal components by its first harmonic. Furthermore $\Gamma_z(\phi)+\Gamma_z(\phi+\pi)$ is nonconstant. The simple unit-speed curve cannot be centrally symmetric: the central involution of a simple closed curve would preserve arc length and have no fixed point, hence act on this circle of parameters by the half-period.

The true maximum of $|\Gamma''|^2$ is $1+8c_-$. Indeed its squared length depends affinely on $\cos(4\phi-2d)$. At cosine $1$ it is $(1+2c_-)^2$. At cosine $-1$ it is $(1-4c_-)^2+4\sin^2 b=1+8c_-$. The latter is larger for $0<c_-<1$. The curvature of the actual radius-$\rho$ space curve is therefore at most $\sqrt{1+8c_-}/\rho$.

## A second independent rotation and its exact primitive

Rotate the full vector $(V_w,V_z)$ through angle $a$ about the horizontal axis with argument $4\phi+e=\theta$. Put $D_\pm=(1\pm\cos a)/2$. The complete components are
$$
 W_w=D_+V_w+D_-e^{2i\theta}\overline{V_w}
             -i\sin a\, e^{i\theta}V_z,\qquad
 W_z=\cos a\,V_z+\sin a\,\Im(e^{-i\theta}V_w).
$$
These are the components of an orthogonal rotation, so $|W|=1$. The original horizontal frequencies are $1,-3$ and the original axial frequencies are $-2,2$. In the new horizontal component the conjugate term contributes $7,11$, and the axial term contributes $2,6$. In the new axial component the last term contributes $\pm3,\pm7$ in addition to $\pm2$. Thus **neither component has a zero mode**. For each coefficient $W_m$, take $\Gamma^{(2)}_m=W_m/(im)$. This real spatial primitive is periodic and has zero center of mass. Its first angular derivative is the actual unit tangent. The amplitudes and phase offsets in these formulas may be independent smooth functions of the axial coordinate and time. Derivatives up to second order in either variable follow by differentiating these same finitely many coefficients.

For a fixed nonzero small $b$, nonplanarity and failure of half-period symmetry persist for sufficiently small $a$, by evaluating the original nonzero determinant of three tangents and the nonconstant even harmonic. Embeddedness also persists: a horizontal perturbation with coefficients $h_m$ changes any projected chord by at most $\sum |m|\,|h_m|\,|e^{i\phi}-e^{i\psi}|$. At $a=0$ the margin is $\cos b$. The two rotations give independently observable first variations at $a=b=0$, with axial tangent harmonics of orders three and two respectively.

The angular derivative of the second rotation matrix has operator norm at most $8|\sin(a/2)|$: differentiating its conjugation by the fourth angular rotation gives the cross-product operator of $4(e_T-Qe_T)$ followed by $Q$. Consequently the curvature of the realized loop is bounded by
$$
 \rho^{-1}\{\sqrt{1+8c_-}+8|\sin(a/2)|\}.
$$
For example $|b|\le.20$, $|a|\le.015$ on the complete cylindrical radius $\rho=.105$ give numerator at most $1.04+.060<105/94$. This gives two nonzero amplitudes available within the necessary individual-curve curvature budget for $\tau=.094$ on a **geodesic** latitude; it is not a surface principal-curvature bound. Near smaller tapering circles it is the surface normal component, rather than the entire curvature of the space curve, that is bounded by reach.

## Radial propagation and the remaining two metric coefficients

For the same fixed helical metric, including its two rounded caps away from their poles, write
$$
 ds^2=H(u,\phi)^2du^2+\rho(u)^2(d\phi+\omega(u)du)^2,\quad
 \rho=\sqrt{R^2-p_\sigma(|u|-L/2)},\quad \omega=(12/5)\kappa,\quad
 H^2=(1+\kappa\rho\sin\phi)^2+\rho'^2 .
$$
This follows from the actual initial position; $\rho'$ and $\kappa$ have disjoint supports. For any regular evolving latitude let $l$ denote **its own** arc length, $s=|X_\phi|$, $V=X_\phi/s$ and $\mathbf k=V_l$. Where $k=|\mathbf k|>0$, set $J=\mathbf k/k$, $B=V\times J$, $c=-\rho'/(\rho Hk)$. The two possible transverse discovery equations are
$$
 X_u=\omega X_\phi+H\{cJ+\epsilon\sqrt{1-c^2}\,B\},\qquad \epsilon\in\{-1,1\}.
$$
This applies the [spatial-latitude Frenet calculation](R940B-the-second-form-forced-by-a-complete-spatial-latitude.md) to the nonorthogonal, angle-dependent target. For an exact immersion set $U=(X_u-\omega X_\phi)/H$. Then $U\perp V$, $|U|=1$. Differentiating the scalar speed using $U_\phi\cdot V=-sU\cdot\mathbf k$ yields
$$
 s_u=\omega s_\phi-Hs\, U\cdot\mathbf k .
$$
At $s=\rho$ this forces $U\cdot\mathbf k=-\rho'/(\rho H)$, proving the two branch formulas and the necessary $|c|\le1$. Conversely a sufficiently regular solution of a branch has $(s/\rho)_u=\omega(s/\rho)_\phi$. The characteristic substitution on each full periodic circle propagates $s=\rho$ from one complete latitude. The transverse equation then gives the exact remaining first-form coefficients. This calculation supplies neither existence up to both caps nor equality at a free sign change. At $k=0$ the undivided compatibility is used. The material pole requires a regular two-dimensional chart.

In particular on the constant-radius sleeve the two discovery velocities are $\omega X_\phi\pm H B$. In a Cartesian fit the signed residuals $|U|^2-1$, $U\cdot V$, and $\rho H\,U\cdot\mathbf k+\rho'$ can be evaluated directly on the same six position traces, including candidates close to a zero of curvature. The angular formula may be switched off in open neighborhoods of the two poles and the two marked points, where the original chart and marked endpoints can be retained; it may also be translated and rotated by a moving frame depending on $u,t$. These choices preserve the exact transverse speed of the explicit family. Further unrestricted additive spatial corrections change that speed and must be measured. The complete fixed-metric problem still includes both radial coefficients, pole and cap matching, the ordered ball tests, and both registered displacement conditions on the same surface.

## Simultaneous curvature feasibility and genuine whole-sphere perturbations

There are nonzero values of *both* rotation amplitudes for which every complete spatial ring in the cylindrical band also passes the necessary local **second-form** test, before enforcing radial propagation. This test includes the torsion of each space curve. Use $\tau=.094$, $Q=R/\tau=105/94$, and the dimensionless quantities $c_*=|W_\phi|$, $w_*=\det(W,W_\phi,W_{\phi\phi})/c_*^2$ and $k_*=K_gR^2$. Then $-105/107\le k_*\le105/317$. At a geodesic latitude the [forced second form](R940B-the-second-form-forced-by-a-complete-spatial-latitude.md), multiplied by $R$ and expressed in the orthonormal material frame, has diagonal entries $\epsilon(c_*^{-1})(k_*+w_*^2)$ and $\epsilon c_*$, and off-diagonal entry $-w_*$. Indeed a change of angular coordinate with derivative $\omega\,du$ diagonalizes the material form and the radial speed may depend on angle. Taking the normal component of the angular derivative of the binormal gives the same mixed term, regardless of this radial speed. The signed principal bound is equivalent to $|k_*|\le Q^2$ and
$$
 -(Q+c_*)(c_*+k_*/Q)\le w_*^2\le(Q-c_*)(c_*-k_*/Q).
$$

Take $|b|\le.040$, $|a|\le.002$. The single-turn minimum speed of the tangent derivative is $1+2c_-\ge1$. After the second rotation the two derivative estimates above give $.992\le c_*<1.010$. Write $Q_j$ for the two rotating-axis matrices and $s_1=2|\sin(b/2)|$, $s_2=2|\sin(a/2)|$. At angular frequency $m=-1,4$ respectively, $\|Q_j'\|\le|m|s_j$, $\|Q_j''\|\le2m^2s_j$; the second bound follows by differentiating the same skew-generator commutator. Since $V_0''=-V_0$ for the starting unit tangent,
$$
 |W''+W|\le 4s_1+40s_2+8s_1s_2\le .24064,\qquad
 |w_*|\le |W''+W|/c_*<.243 .
$$
Here $c_*+k_*/Q>0$, $Q-c_*>.107$ and $c_*-k_*/Q>.694$. Their last two lower bounds have product greater than $.243^2$. This proves strict principal feasibility of each prescribed ring for both orientations. It does not identify the radial acceleration of an arbitrary interpolated shell with the one supplied by the Gauss equation.

There also exist *actual whole*, embedded, nonplanar-section families on this same initial metric with both required displacement bounds and reach at least $.094$, and with exact transverse coefficient. To see this, choose smooth amplitude profiles supported in the open cylindrical band, zero at initial time, and nonzero on an interior terminal interval. Scale the two amplitudes towards zero, with the second sufficiently small relative to the first to retain the nonzero tangent determinant and even primitive harmonic on that interval. One can for example first fix any sufficiently small first amplitude, then choose a sufficiently small nonzero second amplitude using openness. Keep the original centerline, moving frame and cap maps. Since there is an unaltered neighborhood on both sides of the supports, the single finite angular primitive times $R$ gives a global $C^2$ sphere joined to its original caps. Its $C^2$ distance from the analytic mother tends to zero uniformly in time. Its transverse metric is exact and both marked material chords are unchanged. In the stated rectangle the centered primitive changes in norm by at most $(\pi/2)(|a|+|b|)$: its derivative change is at most $|a|+|b|$, and the average shorter circular distance to a fixed point on the parameter circle is $\pi/2$. The terminal image diameter increases by at most $R\pi(.042)<.014$, still well below the initial diameter lower bound $.913$.

For uniform reach, in any regular coordinate chart consider distinct nearby labels $x,x+\lambda v$ with $|v|=1$. In the ordered ratio $2|n(x)\cdot d|/|d|^2$, divide both numerator and denominator by $\lambda^2$. The denominator tends uniformly to $|DX(x)v|^2$, bounded below on a finite compact chart cover, while the rescaled normal component is exactly
$$
 \int_0^1(1-s)\,n(x)\cdot D^2X(x+s\lambda v)[v,v]\,ds .
$$
These expressions are continuous under uniform $C^2$ perturbations also at $\lambda=0$. For separated labels the mother chords have a positive uniform lower bound by compactness, injectivity and continuous time. Both statements also ensure injectivity and immersion for sufficiently small perturbations. The supremum of the ordered ratios therefore stays strictly below $1/.094$, since the mother bound is $1/.102$. Closest-point comparison gives the claimed reach. This last assertion establishes an open neighborhood of zero in the full profile $C^2$ norm; the entire amplitude rectangle without derivative bounds was used only for the preceding latitude test. The axial and mixed Gram coefficients of this actual family remain to be solved.
