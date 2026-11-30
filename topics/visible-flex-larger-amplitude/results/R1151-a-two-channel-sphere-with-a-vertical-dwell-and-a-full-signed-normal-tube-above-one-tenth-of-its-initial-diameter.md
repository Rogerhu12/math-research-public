# R1151. A two-channel sphere with a vertical dwell, a full signed normal tube above one tenth of its initial diameter, and a fixed three-row comparison

The topic README revision of 2026-11-30 requires $\operatorname{reach}\ge .1D$. The ten-channel R1147 comparison has a different fixed metric and only its previously stated tube. This paper constructs a new five-chart, two-channel sphere and proves the stronger tube, the open grip, the held displacement and the Euclidean quotient separation on this one field. Every time and every surface point are included. The actual full relative metric error is below $.027$ and is above $.010$ at a specified end-phase material point. A finer evaluation of this unchanged comparison cannot remove that error. The subsequent spatial solve has to retain the new fixed initial metric.

## 1. The complete initial input and all phases

Use horizontal radius and axial height $(r,z)$, in these length units:
$$
 A=1.04,\quad S=3.11,\quad a=.272,\quad R_c=1.01,\quad
 \delta=10^{-7},\quad\eta=10^{-6},\quad \omega=a+\delta.
$$
Write $P(v)=10v^3-15v^4+6v^5$ on $[0,1]$, extended constantly on both sides. Its first two derivatives vanish at both ends; $\max P'=1.875$. Write $\Theta$ for the convolution of $\max(-a,\min(a,x/R_c))$ with the even unit-integral kernel $(15/16)(1-y^2)_+^2$ on $|y|\le1$, scaled to width $\eta$ (zero outside this support). Thus $\Theta$ is odd, nondecreasing, with slope at most $1/R_c$, and its two constant regions start outside $|x|\le R_c a+\eta=.274721$. The notation for the kernel here and below always means the indicated polynomial on its support, and zero elsewhere.

For $0\le t\le\pi/2$ let
$$
 c(t)=S-.28-(S-.56)2t/\pi,\qquad
 \alpha_t(l)=\Theta(l-c(t))+\delta[2P(l/S)-1],\quad 0\le l\le S.
$$
The two endpoint angles are fixed at $-\omega,\omega$ and the first two angle derivatives vanish there. On the open interval $\alpha_l>0$ and at each fixed material label $\alpha_t$ is nondecreasing with time. Define
$$
 R_t(x)=\int_0^x\cos\alpha_t(l)\,dl,\quad
 Y_t(x)=\int_0^x\sin\alpha_t(l)\,dl,\quad B_t=A+R_t(S),\quad d_t=Y_t(S).
$$
The first channel is $(A+R_t(l),Y_t(l))$. The second has coordinates $(A+R_t(S-l), J+2d_t-Y_t(S-l))$. It starts at $(B_t,J+d_t)$ and ends at $(A,J+2d_t)$. Both are true meridional unit-speed maps on one fixed material interval. The same angular parameter $\phi\pmod{2\pi}$ is used on all five charts. The lengths of the caps and of the following turn are independent of time.

Connect the channels by the following single outward U-turn starting at $(B_t,d_t)$. Its data on $0\le v\le1$ are
$$
 \psi=\omega+(\pi-2\omega)P(v),\qquad
 (dr,dz)=(\cos\psi,\sin\psi)[(.002+1.70\,k(v))dv+1.015\,d\psi].
 \tag{1}
$$
Here $\zeta=.002$ and $k(v)=(35/(32\zeta))(1-((v-1/2)/\zeta)^2)^3$ on $|v-1/2|\le\zeta$, zero outside. It is symmetric, nonnegative, $C^2$, and integrates to one by direct expansion. Throughout its support $|\psi-\pi/2|<(\pi-2a)1.875\zeta<.00975$. Thus the extra length is spent nearly vertically. It contributes almost its entire length to the clearance between the two caps, at a radial cost below $.0083$. Symmetry makes the radial displacement of the whole turn zero, and
$$
 J=2(1.015)\cos\omega +\int_0^1(.002+1.70k(v))\sin\psi\,dv,\qquad
                         3.654<J<3.661.                       \tag{2}
$$
Its physical curvature is $\psi'/[.002+1.70k+1.015\psi']\le1/1.015$, with zero curvature and zero curvature derivative at each mouth.

Close the bottom at $z(A)=0$ and the top at $z(A)=J+2d_t$ by radial disks. Their slopes are respectively $-\tan\omega\,P((r-A+q)/q)$ and $+\tan\omega\,P((r-A+q)/q)$ with $q=.55$. Add a downward lower mark and an upward upper mark, of respective radii $.075$ and $.11$, with absolute height $10^{-7}(1-r^2/R_m^2)_+^3$. Each mark is in the original planar interior. The slope formula in the rest of the disk gives an absolute height change from the edge at most $(q/2)\tan\omega+10^{-7}<.077$. The common endpoint positions, tangents, curvatures and curvature derivatives in physical meridional arclength agree across the four joins. Revolve this curve and apply the fixed linear map $L=\operatorname{diag}(1.003,.997,1)$ to every phase. This is the actual Cartesian family $F_t$ and $g_*=(F_0)^*e$. Its five material regions are the bottom disk, first channel, outward dwell turn, second channel and top disk. The angular and mixed jets at every join agree by these common meridional data. The poles use ordinary Cartesian horizontal charts. The marks are $C^2$ with nonzero jump of the third normal derivative. All other points are $C^3$, including the endpoints of the dwell support. Convolution, positive turn speed, fixed profiles and their common arclength charts give continuity of $t\mapsto F_t$ in $C^2$. The global normal product proof below also proves embedding.

## 2. Complete initial diameter and true held and quotient distances

The odd transition lies fully inside the interval. Consequently
$$
 |d_t-(S-2c(t))\sin a|\le\delta S,\qquad
 .685<d_{\pi/2}<.686,\quad -.686<d_0<-.685,\quad
              |Y_t(x)|\le S\sin\omega<.837 .
 \tag{3}
$$
The signed vertical change is monotone at every fixed material subinterval. The nonnegative surplus $\cos\Theta-\cos a$ has whole integral at most
$$
 (2/3)R_ca^3+2a\eta\sin a .
$$
Indeed the unclipped interior gives $2R_c(\sin a-a\cos a)$, and convolving a monotone profile of total variation $2a$ over width $\eta$ changes its $L^1$ norm of the difference by at most $2a\eta$. On the relevant angle range cosine is $\sin a$-Lipschitz. It follows that $B_0<1.04+3.11\cos a+.01356<4.050$.

Center an initial enclosing ball on the axis at $z_m=d_0+1.015\cos\omega+.85$. For points of the U-turn, split the meridian radius-height vector relative to this center into the vector of length $1.015$ supplied by its circular part, and the remaining center displacement. Its constant horizontal part is $B_0-1.015\sin\omega$, and the contribution of the dwell to its centered height is in $[-.85,.85]$ since $\sin\psi>0$. The dwell's horizontal displacement is nonnegative and at most $(1.70/2)\sin(.00975)<.0083$ by symmetry. The remaining seed vector has length at most $.002$. Hence the distance to this same axial center is below
$$
 \sqrt{(4.050-1.015\sin\omega)^2+.85^2}+1.015+.0083+.002<4.901.
 \tag{4}
$$
Each initial channel has radius at most $4.050$ and $|z-z_m|<2.01$ by (2),(3) and its true position. The two marked caps satisfy the same bounds. They lie inside the ball (4) too. We may use $D<2(1.003)(4.901)<9.84$ for the *entire* affine initial image, including every slanted pair. There is no assumption about the diameter at later times.

At the initial time the upward axial variation on the part of one channel where $\sin\alpha_0>0$ is less than $.040$. To see this integrate the positive part of the unsmoothed sine over the last segment. The bound before smoothing is $(.28-R_c a)\sin a+R_c(1-\cos a)$; allowing the smoothed front and weak background adds at most $2a\eta+\delta S$. The outward channel therefore stays below $.040$, the turn below $J+d_0$, and the returning channel below $J+d_0+.040$. The upper cap is below $J+2d_0+.077<J+d_0$, and the lower cap is below $.077$. At the final time the actual upper rim has height $J+2d_{\pi/2}$. The final positive vertical support minus the initial support is therefore at least
$$
                  2d_{\pi/2}-d_0-.040>2.015>.2D .
$$
The vertical coordinate is unchanged by $L$, so this is a Hausdorff lower bound for the two whole images. The entire lower disk is pointwise fixed. Its open subset $r<1.036$ has affine diameter $2(1.036)(1.003)>2.07>.2D$.

The geometric non-$C^3$ set consists of the two marked elliptic circles. Their different semiaxes distinguish them even under reflections. Their centers have axial separation changing by exactly $2(d_{\pi/2}-d_0)$, with positive separation in both phases. No Euclidean isometry matches the entire two images. Compactness of orthogonal matrices and boundedness of translations in any minimizing sequence give $\delta_{\rm E}>0$.

## 3. The whole signed reach, including the opposing polar disks

Before applying $L$, push the oriented meridian along its signed unit normal $(-z_l,r_l)$ by $h\in[-1,1]$, where the derivatives are with respect to physical arclength on each piece. Its new meridian derivative equals $(1-hk)(r_l,z_l)$. We have
$$
 |k| \le 1/1.01+3.75\,\delta/S<1
$$
on the channels. The U-turn has $|k|\le1/1.015$; on the cap taper $|k|\le1.875\tan\omega/.55<.96$. On the disjoint polar mark pieces the two absolute graph Hessian eigenvalues are below $30(10^{-7})/.075^2<.001$. Both regular polar graphs have angular curvature less than one as well: the derivative with respect to horizontal radius of the sine of the graph tangent angle equals its meridional curvature. Integrating from a pole, where that sine vanishes, bounds its absolute value divided by radius by the cap curvature bound. On the channels $r\ge1.04>1$, and the turn lies at $r\ge B_t>1$. Thus no radius of an offset crosses the axis except at its own pole and no principal direction is focal on this signed interval.

Both offset channel graphs have strictly monotone radii and cover precisely $[A+h\sin\omega,\,B_t-h\sin\omega]$. At common material arguments $x,S-x$ their radii still agree. The upper-minus-lower gap there is
$$
                J+2\int_x^S\sin\alpha_t(l)\,dl-2h\cos\alpha_t(x).
$$
The integral is smallest at the initial time for each $x$. At that time $Y_0$ is convex on its whole interval, since $\partial_l\alpha_0>0$, and $Y_0(0)=0$, $Y_0(S)=d_0<0$. Therefore $Y_0(x)\le0$ and the tail integral is at least $d_0>-.686$. The gap is strictly greater than $3.654-1.372-2>.28$.

The outer turn stays at radii at least the common upper radial endpoint; its signed radius has one radial extremum and its height is strictly increasing since $\sin\psi>0$ and $1-hk>0$. The two caps cover the complementary radial range from the pole to $A+h\sin\omega$. Outside the polar marks their signed radii agree at matching base radii, by the opposite graph slopes and opposite radial orientations. Even without this last identity, at any common offset radius the vertical gap is at least
$$
         J+2d_t-2(.077)-2>3.654-1.372-.154-2>.12 .
$$
Here the last $2$ pays both unit offsets in full, including the small unequal marks. The two radially separated ranges meet only at the intended channel joins; the positive height bounds exclude all other identical pairs there. This proves simplicity of each entire signed meridian. The reflected meridian across the axis is a simple closed plane curve with regular continuation at both poles. Its normal offsets form a nested family: around any fixed level compact embeddedness gives a tubular chart in which nearby signed levels lie strictly on their prescribed sides, because their normal velocity has constant nonzero sign. Subdividing any compact interval of signed parameters into such neighborhoods gives globally disjoint signed levels by transitivity of nesting of the bounded planar regions. Revolution of the positive-radius halves and the two polar charts give the injective whole signed normal product. A nearest-point chord to a closed embedded surface is normal, proving pre-affine reach at least one.

For completeness, the two signs also transfer to $L$ for all pairs. The pre-affine tube gives $\operatorname{dist}(q-p,T_pM)\le |q-p|^2/2$ for every $p,q$, by testing the two normal balls of radii $s<1$ and taking $s\uparrow1$. The left hand side increases under $L$ by at most $\sigma_{\max}=1.003$, while the new chord length is at least $\sigma_{\min}=.997$ times the old length. The transformed surface thus satisfies the same two-sided chord inequality with
$$
                       r_L=.997^2/1.003>.9910>.1D .
$$
If a point at distance $d<r_L$ had two different nearest feet, equal squared distances at the two feet would contradict this chord inequality. This proves the required whole geometric bound for *every* phase of the explicit input, with the actual revised normalization.

## 4. The actual same-input metric, all entries and the positive error floor

In physical meridional arclength $l$ and original angle $\phi$ the three pulled-back entries are
$$
  1+(.003^2+.006\cos2\phi)r_l^2,\quad
    -.006\sin2\phi\,rr_l,\quad (1+.003^2-.006\cos2\phi)r^2 .
 \tag{5}
$$
These use the same material chart in every phase. In the reference frame $\operatorname{diag}(1,1/r_0)$ the initial matrix is at least $.997^2I$. No radial drift occurs on the polar disks, while the turn carries the actual endpoint drift $B_t-B_0$. The partial-integral comparison of §2 with the two weak backgrounds gives at every mark of every channel
$$
 |r_t-r_0|\le d_r=(2/3)R_ca^3+2a\eta\sin a+2\delta S\sin\omega<.01356 .
$$
Where there is drift $r_0\ge1.04$, the outward sign of $r_l$ does not change and $|r_{t,l}-r_{0,l}|\le1-\cos\omega<.0371$; the derivative itself does not change on the turn. In the same diagonal frame, putting $u=.01356/1.04$, the absolute values of the three difference entries are bounded by
$$
 .006009\sin^2\omega,\qquad .006(u+.0371),\qquad
                     1.003^2(2u+u^2).
$$
The maximum symmetric row sum divided by $.997^2$ is below $.027$. On a regular polar chart the cap is just translated so there is zero error.

At the final time choose the true material mark $l=S/2$ on the first channel. The full front is to its left, whereas initially the front was entirely to its right. The radius excess there is at least
$$
 2R_c(a^3/3)(1-a^2/6)-2a\eta\sin a-2\delta S\sin\omega>.0133 .
$$
This uses $\sin a-a\cos a=\int_0^a x\sin x\,dx$ and the same convolution estimate. At this mark $r_0\le1.04+S/2=2.595$; testing the angular vector in the *actual* initial Gram quotient gives an error greater than $.010$. All these conclusions use this one fixed material sphere and parameter interval. The older ten-channel small error is not transferred to it.

A nonsymmetric physical solver may perturb the two channels and the dwell, retaining the actual initial surface and the actual pole charts. Its sampled six jets, normal chords, principal curvatures and meshes are finite observations. The whole normal-product proof here applies to the explicit field above. A chosen nonzero spatial correction has its own global geometry and its own tests; it does not inherit that proof. The open grip and the old-versus-new vertical support witness remain valid for corrections that keep the initial surface and both polar disks fixed at their specified poses.
