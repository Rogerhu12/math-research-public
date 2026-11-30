# R1161. A support-normal obstruction to the R1159 terminal, two separated return windows on the full R1151 shell, and a nonplanar periodic continuation on a fixed 2.74 of the channel

Write $g$ for the actual first form of the original affine R1151 sphere. The affine map is $L=\operatorname{diag}(1.003,.997,1)$, and $L_h$ is its horizontal block. The new thickness threshold is $0.1D_0$ with $D_0<9.84$. All the following statements use this same $g$.

* The prescribed R1159 terminal ellipse cannot be joined isometrically to the actual pointwise fixed open lower grip, even by a fully spatial surface with completely free second form elsewhere. There is a deficit of positive intrinsic curvature on a specified *whole annulus*. The obstruction also applies to positive-reach, vanishing-relative-error refinements retaining these data.
* If both R1151 caps retain their prescribed end poses, the two unprescribed channel curves at the original zero of the angle must have respectively a point below $.010$ and a point above $J+2d_{\pi/2}-.010$. Every pair of points satisfying those opposite inequalities has wrapped material angular separation greater than $.18$ radians. Each of these two actual space curves must have vertical oscillation greater than $.084$. The intermediate image, position of the turn, and upper and lower curve planes are free in this result.
* There are alternative, genuinely nonplanar, periodic Cauchy curves of the same $g$ with three separated lows, exact frames and position periods, shape operator norm below $.58$ at the middle circle and a support triangle strictly wider than the grip. For a single sufficiently small nonzero amplitude there is an exact periodic isometric continuation throughout $.01\le l\le 2.75$, with a signed normal product of radius $.987$ on that full material interval. The continued field starts at the original one. The two required cap attachments and the macroscopic final displacement are still open for this alternative. Its construction uses the original incidence branch.

## 1. Where the curvature is available

The bottom cap of R1151 has outer radius $A=1.04$, edge height zero and, in the annulus used below, slope
$$
 z'(r)=-\tan\omega\,P((r-A+.55)/.55),\qquad
 \omega=.272+10^{-7},\qquad P(v)=10v^3-15v^4+6v^5 .
$$
The pointwise fixed grip contains $r<1.036$. In particular the full circle $r_g=1.035$ and an open material neighborhood of it are in the grip. Write $z_g=z(r_g)$. Then
$$
 0<z_g<.005\tan\omega<.00140,\qquad z'(r_g)<-.27.                 \tag{1}
$$
The marked disks at the poles do not enter this annulus.

Measure $l$ from the lower cap, increasing outwards on the first channel, and from the top cap, also increasing outwards towards the turn, on the other. The *original* outward-channel meridian has tangent angle
$$
 \alpha_0(l)=\Theta(l-2.83)+10^{-7}(2P(l/3.11)-1).
$$
Here $\Theta$ is the R1151 symmetric smoothing of the slope-$1/1.01$ clipped line. It agrees exactly with the original line throughout $|l-2.83|<1.01(.272)-10^{-6}$. Strict increase in the open channel and the bound on the second summand show that the sole zero satisfies
$$
          2.829999<l_z<2.830001 .
$$
The curvature of the pre-affine rotational channel is $\alpha'_0\sin\alpha_0/r_0$, which is negative throughout $0<l<l_z$. Reflecting the channel to measure it outwards from the upper cap preserves curvature sign. Thus, from the circle $r_g$ to the material circle $l_z$ on either side, all positive curvature of $g$ is in the $.005$ cap rim. The taper and the channel join in their actual common physical jets.

For a radial graph the absolute normal solid angle between slope magnitudes $m_1,m_2$ in monotonically increasing order is $2\pi[(1+m_1^2)^{-1/2}-(1+m_2^2)^{-1/2}]$. On this rim the two slopes are $\tan\omega(1-P(.005/.55))$ and $\tan\omega$. Bounding the derivative of $(1+m^2)^{-1/2}$ by $m$ gives
$$
  \int_{\text{rim before }L} K_+\,dA\le
            2\pi\tan^2\omega\,P(.005/.55)<4.0\,10^{-6}.
$$
Indeed $P(v)\le10v^3$ for these $v$. The normal map under the affinely transformed immersion is $n\mapsto L^{-T}n/|L^{-T}n|$. Its sphere Jacobian is $1/(\det L\,|L^{-T}n|^3)$, bounded by $1.003^3/\det L<1.02$; the curvature sign is preserved. In particular each of the two intrinsic annuli satisfies the separate budget
$$
       \int_{\mathcal A^\pm} K_+\,dA_g<4.1\,10^{-6}.               \tag{2}
$$
Here and below an outer cut anywhere from $0$ to $l_z$ has the same bound. No comparison to a later surface of revolution is involved once the intrinsic quantity has been computed.

## 2. Support directions and the actual failed terminal trace

For a compact immersed annulus let $h_b(X)=X_z+b\cdot X_h$, $b\in\mathbb R^2$. If every minimizer on it is interior for all $|b|<d$, each corresponding direction $v_b=(b,1)/\sqrt{1+|b|^2}$ is one of the two unit normals at an interior contact point. At such a point the Hessian of $h_b$ is semidefinite and therefore $K\ge0$. Counting both orientations and using the area formula for the Gauss map gives
$$
        2\pi(1-(1+d^2)^{-1/2})\le 2\int_{\mathcal A}K_+\,dA_g.    \tag{3}
$$
More generally the same bound on the right holds for the solid angle of any measurable subcollection of directions with all minima interior. Using maxima instead of minima reverses the height test and has the same estimate. Self-overlap of a projection, or several minimizing points in different parts of the annulus, does not weaken (3).

The final R1153 ellipse, retained exactly in R1154 and R1159, has original radius $r_*=r_0(3.11/2)<2.541$, horizontal image $r_* L_he_r(\phi)$, and constant final height $Z_*=Y_{\pi/2}(3.11/2)$. To bound that height, the final center of the angle transition is $.28$ and the whole odd transition lies strictly between $0$ and $3.11/2$. Subtracting the $\pm\sin(.272)$ step function, its integral over the complete symmetric transition is zero. The weak background changes the height integral by at most $10^{-7}(3.11/2)$. Thus
$$
       Z_*\ge (3.11/2-.56)\sin(.272)-10^{-7}(3.11/2)>.266 .        \tag{4}
$$
In particular throughout $|b|<.10$ every outer-edge height $h_b$ is greater than $.266-.10(2.55)=.011$. At the grip edge the minimum is at most $z_g<.00140$, by central symmetry of that prescribed edge. The derivative of $h_b$ towards the interior of the annulus at *each* grip-edge point is bounded above by
$$
            z'(r_g)+|b|\,|L_he_r|<-.27+.1003<0.                  \tag{5}
$$
The position and this derivative are fixed by the actual open grip. Equations (4),(5) exclude *both* boundaries as a minimizing location, at every one of these tilts. The left side of (3) is greater than $.031$, while (2) bounds its right side by $.0000082$. This proves the asserted impossibility for this actual prescribed terminal. Neither its normal nor its transverse second derivative is needed for the contradiction. The argument allows arbitrary extra pieces of surface beyond either boundary, since the minimum is taken on the *material annulus*. A fixed diameter assumption is unnecessary for the exact obstruction.

There is a limiting version at the regularity required for refinement. A $C^{1,1}$ isometric immersion of this same smooth, or piecewise smooth with the actual shared jets, annulus has a locally Lipschitz normal map. Omit the material area-zero set at which the position fails to be twice differentiable, the Gauss identity fails, or a chart seam is met. Its normal image has area zero; use countably many compact coordinate neighborhoods. The almost-everywhere Gauss equation follows by differentiating the orthonormal frame equations distributionally for the Lipschitz frame. Products of bounded first derivatives give the corresponding two-form, so the smooth intrinsic curvature on each piece agrees almost everywhere with $\det II/\det g$. At a remaining support minimum the twice differentiable scalar height has positive semidefinite Hessian. For the measurable set where $K\ge0$ the area formula bounds the two normal images by $2\int K_+dA_g$. This proves (3) at the limiting regularity too.

Specifically suppose closed $C^2$ embeddings, with this pointwise grip, have relative metric error tending uniformly to zero against this one $g$, a common positive lower reach bound, and uniformly converging terminal position traces equal in the limit to (4) with its stated horizontal coordinates. After anchoring translations, uniform Lipschitz bounds give a subsequential continuous material limit. For two close material points with intrinsic $g$ distance $d$, the true almost-isometry compares *all* path lengths. On each closed image a minimizing geodesic has spatial curvature at most $1/r$ from its actual reach $r$. Project its two tangent halves on its middle tangent and pass to the limit as in R1157 §2. The limiting chord lies between $2r\sin(d/(2r))$ and $d$. Applying these inequalities along a reference geodesic at $-h,0,h$ bounds the position second difference by $C h^2$. In a regular chart the bounded Christoffel symbols and the material Lipschitz bound transfer that estimate to straight coordinate differences. Weak second derivatives are bounded by polarization, so the limit is $C^{1,1}$ and its first form is $g$ by the first-order chord bounds. The fixed grip and the prescribed limiting outer positions survive. This contradicts (2)–(5). It excludes a same-input sequence tending to zero with these retained positions and a common positive reach. It supplies no numerical lower metric-error threshold at one part per million for an arbitrary finite spatial competitor.

## 3. Both exits when the middle is fully free

Now release *all* intermediate curves and keep the lower grip and the prescribed R1151 upper cap in its terminal position. For the upper cap it suffices to keep the open neighborhood of $r_g$ in its specified pose. Denote the marked upper rim height by
$$
                Z_H=J+2d_{\pi/2}>5.024 .
$$
The upper cap has reflected profile, of height $Z_H-z_g$ at its grip-sized circle. Let $\Gamma_\pm(\phi)$ be the two actual spatial images of the material circles $l=l_z$, with $-$ for the bottom channel.

Every point of each frontier has horizontal radius below $3.90$. Indeed join it, at its own material longitude, to the prescribed $r_g$ by the original cap and the full outgoing meridian up to $l_z$. Its length in $g$ is at most $1.003[(.005)\sec\omega+l_z]$. This bounds the actual world distance, however the intervening material is immersed. Add $1.003r_g$ at the starting point. The same argument works from the specified upper cap.

If $\min_\phi(\Gamma_-)_z\ge.010$, then for all $|b|<.002$ the outer height is at least $.010-.002(3.90)=.00220>z_g$. The minimum on the grip edge is at most $z_g$ and its derivative into the annulus is strictly negative by (5). Yet the left side of (3) at $.002$ exceeds $.0000125>2(4.1\,10^{-6})$. Thus
$$
      \min_\phi(\Gamma_-)_z<.010,\qquad
      \max_\phi(\Gamma_+)_z>Z_H-.010>5.014.                      \tag{6}
$$
The second inequality follows by the reflected height test from the upper cap. The argument also bounds the solid angle of directions in which either frontier fails to attain the corresponding grip-edge extremum. In particular a height excursion at an unrelated material section is insufficient on its own.

There is one fixed annular piece between the two frontiers. Before the affine map, its arclength coordinate $u$ has length
$$
       L_c=2(3.11-l_z)+1.702+1.015(\pi-2\omega)<4.904,
$$
and its metric is $du^2+r(u)^2 d\phi^2$ with $r(u)<4.901$ by the initial complete-body bound R1151 (4). For any two specified longitudes on the two boundaries let $\delta_\phi\in[0,\pi]$ be their shorter circular difference. The genuine material path whose angular label changes linearly with $u$ has length in the fixed affine metric at most
$$
             1.003\sqrt{L_c^2+4.901^2\delta_\phi^2}.              \tag{7}
$$
At $\delta_\phi=0$ this is less than $4.92$, and at $\delta_\phi\le.18$ it is below $5.000$. A point below $.010$ and one above $5.014$ have world distance strictly greater than $5.004$. Thus *every* such pair in (6) has $\delta_\phi>.18$. Moreover at the longitude of any high upper point the lower height exceeds $5.014-4.92=.094$, and at the longitude of any low lower point the upper height is less than $.010+4.92=4.930$. Combined with (6), each of the two frontiers must have vertical oscillation exceeding $.084$. This uses one whole true material path, including the dwell and both tails; there is no assumption on their eventual shape. The assertions apply to any exact isometric configuration of the material with the stated cap anchors, hence also to a limiting configuration obtained under the compactness hypotheses of §2. They impose no such restriction at an unanchored upper cap with a different pose.

## 4. A closed spatial alternative on the actual incoming ellipse

We next give actual data that can have support in several separated directions and have a strictly noncharacteristic angular trace. This releases the final R1159 circle, as required by §2. Return to $l_*=1.555$. Let $s$ be the genuine arclength of its original affine ellipse, $P_*$ its period, $T_0$ its tangent, $N_0$ its inward planar Frenet normal, and $e_z=T_0\times N_0$. From the bounds on $r_*$ and the two singular values of $L_h$,
$$
 15.88<P_*<16.02,\qquad \sigma=6\pi/P_*,\qquad 1.176<\sigma<1.188 .
$$
For a fixed angle $\xi$ and $0\le e\le.035$ prescribe
$$
 q=e\cos(\sigma s+\xi),\quad h=\sqrt{1-q^2},\quad
 T=hT_0+q e_z,\qquad C_s=T.                                      \tag{8}
$$
Keep the original marked horizontal starting point and choose the additive height so $C_z=z_c+e\sin(\sigma s+\xi)/\sigma$, with $z_c=Y_0(l_*)$ for the continuation below. It starts at the original curve. Exactly $T(s+P_*/2)=-T(s)$, so position closes in all three coordinates. The tangent is a unit vector and its horizontal projection has positive speed and the same positive turning as the original ellipse. That projection is an embedded strictly convex curve. For $e>0$ the space curve is nonplanar. A plane containing it cannot be vertical because of its horizontal projection. For another plane there would be a constant horizontal vector $d$ with $q=h\,d\cdot T_0$ throughout the curve. The left side changes sign six times in one period, whereas the tangent direction in the right side turns once. The remaining case $d=0$ contradicts $e>0$.

The horizontal displacement from the original marked ellipse is bounded by $P_*(1-\sqrt{1-.035^2})<.010$ at every material mark. For $e>0$ the three low points have precisely the same height and lie one-third period apart. Their original longitude gaps are at most $(2\pi/3)(1.003/.997)<2.108$. For any horizontal support direction, one of the three original unit radii makes angle at most $1.054$ with the pulled-back and normalized direction $L_h^T d/|L_h^T d|$. It follows that the horizontal triangle of the three actual low points contains the entire disk of radius
$$
              2.536(.997)\cos(1.054)-.010>1.23
$$
about the original axis. When the low-point height is below $z_g$, these points alone give a lower-edge competitor for every tilted minimum of §2: the support function of their triangle dominates that of the anchored ellipse $r_gL_he_r$. Our chosen $z_c$ has this property. This checks the actual support test on this incoming curve, without prescribing the unattainable horizontal reflected end from §2. It does not impose (6) on the two distinct cuts $l_z$.

Here are the full jets at (8). In the normal plane of $T$ use $N_0$ and $D=-qT_0+h e_z$, with $T\times N_0=D$. Then
$$
 T_s=\mathcal A N_0+\mathcal B D,\quad
 \mathcal A=h\kappa_0,\quad \mathcal B=q_s/h,\quad
 \kappa=\sqrt{\mathcal A^2+\mathcal B^2},\quad
 \nu=\arg(\mathcal A+i\mathcal B).
$$
Set $N=\cos\nu\,N_0+\sin\nu\,D$, $B=T\times N$. The actual torsion is $\tau=\nu_s+\kappa_0 q$, since $(N_0)_s\cdot D=\kappa_0q$. The fixed geodesic curvature is $k=\kappa_0/\sqrt{1+v_0^2}$ from R1154 (1); it is a prescribed material function, not the Euclidean curvature of the later loop. Put
$$
 d=-\arccos(k/\kappa),\quad W=\cos d\,N-\sin d\,B,\quad n=T\times W,
 \qquad
 a=-\sqrt{\kappa^2-k^2},\quad b=\tau-d_s,\quad c=(K+b^2)/a .      \tag{9}
$$
Then $T_s=kW+a n$ and $W_s=-kT+b n$ exactly. All the frame columns are themselves periodic. In the orthonormal material tangent basis with first vector $T$, (9) gives all three entries of the shape operator, with $ac-b^2=K$. The actual material $l$ tangent is $X=pT+mW$, $p=g_{ls}$, $m=-\sqrt{g_{ll}-p^2}$. Thus all three Gram entries are the original ones. The three second position derivatives are given by the genuine Gauss formula applied to $II$ and the Christoffel symbols of $g$; $C_{ss}$ and $X_s$ from these formulas are precisely the derivatives of the actual traces. At $e=0$ this recovers the unreflected original frame, position, and all six jets.

We include bounds on the whole operator. Here $.389<\kappa_0<.400$, $.277<v_0<.282$, $|(v_0)_s|<.00070$, and $\sqrt{-K}<.0002$ by R1154 §1. Differentiating its ellipse formula $\kappa_0=\det L_h/(r_*|L_he_\phi|^3)$ gives $|(\kappa_0)_s|<.0030$. For (8), $h>.9993$, $|q_s|<.042$, $|q_{ss}|<.050$, $|h_s|<.0015$. Consequently $\mathcal A>.388$, $|\mathcal A_s|<.0037$, $|\mathcal B|<.043$, $|\mathcal B_s|<.0503$, $|\nu_s|<.131$, and $|\tau|<.146$. Write $\Gamma=\kappa/\kappa_0$ and $c_0=k/\kappa_0$. The identity $\Gamma^2=1-q^2+(\mathcal B/\kappa_0)^2$ gives $.9993<\Gamma<1.007$ and $|\Gamma_s|<.017$. Moreover $|(c_0)_s|<.00019$, $\sqrt{\Gamma^2-c_0^2}>.26$, and
$$
 |d_s|=\left|\frac{(c_0)_s-(c_0/\Gamma)\Gamma_s}
                         {\sqrt{\Gamma^2-c_0^2}}\right|<.067 .
$$
In particular $.101<|a|<.121$ and $|b|<.214$. The real principal curvatures have opposite signs with product $-w^2=K$. Their maximum absolute value is bounded by $|a+c|+w$, and therefore by
$$
            .121+\frac{.214^2+.0002^2}{.101}+.0002<.58.           \tag{10}
$$
The finite-amplitude estimate (10) is on the complete incoming loop. Its size alone does not control all subsequent transverse derivatives.

## 5. A single fixed material length of exact full three-row continuation

For the family (8),(9) one can actually cover the whole interval $I=[.01,2.75]$ around $l_*$ for sufficiently small $e>0$. No characteristic crossing occurs on this chosen compact domain: the original $K<0$ and the original circumferential normal curvature $a_{\rm orig}<0$ there, with both inequalities uniform by compactness. These are evaluated in the true physical affine metric. For example the sign of $a_{\rm orig}$ follows by projecting the actual ellipse normal against the surface normal, whose horizontal normal component has magnitude proportional to $|\sin\alpha_0(l)|$ everywhere in $I$. The explicit whole original surface solves Gauss–Codazzi on a slightly bigger compact interval with the same strict signs.

For detail use a material orthonormal frame $e_1=H^{-1}\partial_\phi$ and $e_2$ in the direction of the $W$ in (9). Write $\partial_l=p_1e_1+p_2e_2$, where $H>0$ and $p_2$ has constant nonzero sign. These coefficients depend only on the one $g$. Writing $U=(a,b)$, eliminate $c=(K+b^2)/a$ in the two Codazzi equations. Their principal parts are $e_2(a,b)=(e_1 b,e_1 c)$, so the evolution in $l$ has principal matrix
$$
  U_l=\frac1H\left[p_1 I+p_2
  \begin{pmatrix}0&1\\-(K+b^2)/a^2&2b/a\end{pmatrix}\right]
  U_\phi+\mathcal S(l,\phi,U).
$$
The lower-order term includes the connection and $K_\phi/a$. The two speeds differ by $2|p_2|\sqrt{-K}/(H|a|)$ on the whole compact reference state. The matrix has a smooth uniformly positive symmetrizer on a sufficiently small neighborhood of this compact state, obtained from its two eigenprojections. The algebraic denominators are bounded away from zero there. This specifies a genuine angularly periodic evolution with the material meridional label as evolution variable. The former clipped angle was convolved; the resulting coefficients on this interval are continuously differentiable in $l$ as required for the symmetrizer energy and smooth to all orders in $\phi$. No assumption of analytic dependence at a support endpoint of the convolution is needed.

For clarity, commute up to two periodic angular derivatives with the equation for $U-U_{\rm orig}$, and use the symmetrizer. On a fixed small $H^2(S^1)$ neighborhood, one-dimensional Sobolev embedding bounds the first angular derivative in $L^\infty$. The principal derivative cancels after integration by parts, the commutators are bounded by the smooth coefficient derivatives and the $H^2$ loss-free product estimate, and differentiation of the symmetrizer in $l$ costs only first derivatives of the solution. The original state has bounded angular derivatives through order three. This gives $|E'|\le C E$ for the symmetrized difference energy, uniformly on the reference $l$ interval, in both time directions. For instance, the differentiated source $(M(U)-M(U_{\rm orig}))(U_{\rm orig})_\phi$ is bounded by $C\|U-U_{\rm orig}\|_{H^2}$. Standard periodic symmetric hyperbolic local existence through smoothing and this estimate, followed by the usual continuation criterion in $H^2$, extends to both endpoints for all $0\le e\le e_0$ for one $e_0>0$. Indeed the middle data in all these norms differ by $O(e)$ and the finite factor $\exp(C|I|)$ is absorbed *once* when choosing $e_0$. The same argument may be made on a fixed slightly larger interval within $0<l<l_z$ to give open neighborhoods of the two asserted boundary circles. The available $e_0$ here is nonquantitative. The value $.035$ is the explicit ring bound; it has not been proved admissible throughout $I$.

The full frame and position reconstruction on the universal cover uses the Levi-Civita connection of $g$ and this genuine $II$. Its compatibility is exactly Gauss and Codazzi. The integrated initial columns $T,W,n$ and initial spatial curve (8) were periodic with no translation. The reconstructed frame and position after one angular deck shift solve the same first-order system with identical initial state and hence coincide. The resulting Cartesian $F$ has the *three* exact target entries throughout $I$. The energy estimate and the frame equations give convergence in $C^2$ to the original piece as $e\to0$ and continuous $C^2$ dependence on the amplitude. Restrict $e_0$ once more. On this same compact piece $F_e$ then has an injective signed sheet normal product for $|z|\le.987$. In fact the original signed product is injective on the larger full closed shell for a radius above $.991$; (10) on a single curve is not being used to infer this. The original normal-product differential on a slightly enlarged compact piece at distances up to $.987$ has smallest singular value bounded strictly away from zero by nonfocality. The new normal-product map is uniformly $C^1$ close there, giving uniform local injectivity on small coordinate balls. Pairs outside these neighborhoods have a positive original image separation by compactness and global injectivity, which persists by the $C^0$ bound. This handles both signs and all angular pairs. It is a sheet statement with respect to the normals of this piece; interactions with any eventual new caps would have to be bounded on that full field.

The $2.74$ interval and the one $g$ here are fixed before the small nonzero amplitude is chosen. It does not include $l=0$, $l_z$, or the positive-curvature tail of the original $3.11$ channel. In particular it does not supply the separated finite excursions (6) on the two actual frontiers or solve either cap return. Equations (2)–(7) rule out continuing the earlier reflected final trace to the fixed grip and specify boundary information that a spatial continuation with the original two terminal caps would have to meet.
