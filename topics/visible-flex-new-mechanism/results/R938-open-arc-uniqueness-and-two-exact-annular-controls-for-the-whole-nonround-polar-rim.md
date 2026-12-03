# An open arc determines a positive round material disk, and two annular controls match its complete rim

Let the true polar disk have metric $\sigma=dr^2+\sin^2r\,du^2$, $0\le r\le R<\pi/2$, $R>0$. Orient its continuous second form positively. Write $(l,m)$ for its tangential and mixed entries in the orthonormal rim frame $(\partial_u/\sin R,-\partial_r)$. All arc comparisons use the same material labels. On every nonempty open arc these two continuous functions determine the complete marked $C^2$ disk up to rigid motion. If both entries are constant on the arc, the only possibility is the ordinary unit sphere with $(l,m)=(1,0)$ everywhere.

For the actual annular design this has a constructive counterpart. Two smooth radial controls on the last annular interval suffice to meet the *entire* rim of a chosen nonround disk in the half-turn and reflection class. They preserve exact Codazzi, all inlet data, and can match the third entry at exit. The explicit embedded disk below has a signed normal tube of radius at least $2/3$ at the stated material radius. The resulting fixed-metric boundary value problem has only the scalar Gauss equation on the remaining annulus. Its solvability, the diameter and the two-sided reach of a completed body still require proof.

## 1. Unique continuation at the regularity of the actual surface

Put $c=\cos R$, $s=\sin R$, $q=\tan R$, $\xi=\tan r\,e_r(u)$, $W=\sqrt{1+|\xi|^2}$ and $\mathbf n=(1,\xi)/W$. A $C^2$ isometric immersion on the closed disk has a continuous second form satisfying Codazzi in distributions and Gauss pointwise. For example the frame of its tangent derivatives and normal is $C^1$. The identity for the exterior derivative of its connection follows by differentiating that frame in distributions, or approximating the frame in $C^1$ on each compact chart. Tangential and normal components give precisely Gauss and weak Codazzi. The metric here is smooth, including at the material pole in a Cartesian chart, and $\det_\sigma b=1$. A consistent normal gives $b>0$ including at the rim.

The continuous Cartesian-valued one-form $d\mathbf n\circ b^\sharp$ is weakly closed. Its tangential exterior derivative is the Codazzi defect and its normal exterior derivative vanishes by symmetry. It has a $C^1$ primitive $Z$ on the simply connected disk. Locally this follows by smoothing closed forms on smaller disks and taking their normalized primitives to the limit. The patches differ only by constants, and the primitive extends with its first derivatives to the smooth rim by integrating the original continuous form. Then $h=Z\cdot\mathbf n$ satisfies $dh=Z\cdot d\mathbf n$ and hence belongs to $C^2$. Differentiating $Z=h\mathbf n+d\mathbf n(\nabla_\sigma h)$ gives $b=\nabla_\sigma^2h+h\sigma$. In gnomonic coordinates $H=Wh$ satisfies $D^2H=Wb$ with $b$ expressed in the coordinate frame, and
$$
 D^2H>0,\qquad \det D^2H=(1+|\xi|^2)^{-2}.
$$
The translation freedom in $Z$ is addition of an arbitrary affine function to $H$. On the true circle, $G(u)=\nabla H(qe_r(u))$ has derivative
$$
 G'=s(l e_\theta-cm e_r).
 \tag{1}
$$
Indeed $D^2H(e_\theta,e_\theta)=c l$ and $D^2H(e_r,e_\theta)=-c^2m$. These formulas use only the continuous two-jet. [Gnomonic disk and full rim identities](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md)

Consider two positive disks with the same $l,m$ on a connected open arc. By (1), subtract an affine function from $H_1-H_2$ so the new difference $w$ and its full plane gradient vanish on that arc. The determinant difference gives
$$
 A:D^2w=0,\qquad
 A=\int_0^1\operatorname{cof}\big((1-v)D^2H_2+vD^2H_1\big)\,dv .
$$
$A$ is continuous, symmetric, bounded and uniformly positive on the compact disk. Each column is divergence-free in distributions since the two-dimensional cofactor of a Hessian involves only second derivatives with opposite mixed signs. Thus $\operatorname{div}(A\nabla w)=0$ weakly. One way to justify the product at $C^2$ is to test column divergence against a component of $\nabla w$ times a smooth compactly supported test function, using $C^1$ approximation.

Choose a small ball about an interior point of the rim arc, meeting the material circle only inside the arc. On the union of the open disk and the ball, extend $w$ by zero and take $A=I$ outside the disk. The extension is in $W^{1,2}$ and the extended bounded measurable coefficient remains uniformly elliptic. To verify the weak equation across the circle, multiply an arbitrary test function by a cutoff which rises from zero to one across an inner boundary strip of thickness $\eta$. On the part of the strip in its support the extra flux integral is bounded by $C\sup|A\nabla w|$, using strip area $O(\eta)$ and cutoff derivative $O(1/\eta)$. Its limit is zero because the full gradient vanishes on the arc; a compactly supported test in the joined domain meets no other boundary segment. The extension solves the divergence equation on the connected open union and vanishes on its exterior open part. Alessandrini's planar strong unique continuation theorem, with the lower order terms set to zero, gives $w=0$ on that entire union. Its hypotheses are precisely a real measurable elliptic matrix with both matrix and inverse bounded and a $W^{1,2}$ weak solution. The theorem applies to the joined problem even though $A$ can jump across the material rim. [G. Alessandrini, *Strong unique continuation for general elliptic equations in 2D*, Theorem 1.1 and (1.1)–(1.4)](https://arxiv.org/pdf/1004.4527)

The two original tensors now agree on the disk. Along any material path from a common basepoint their actual $C^1$ orthonormal frames solve the same linear ordinary differential equation with continuous coefficients. A single Euclidean isometry aligns their positions and frames at the basepoint and then on the entire disk. An orientation convention can be fixed at the basepoint or one can allow all of $O(3)$.

If $(l,m)$ is constant on an arc, compare the tensor with each small material rotation. There is an open arc of overlap, so the result just proved gives rotation invariance on the complete disk. Small rotations generate the whole circle. Average $H$ over rotations. The Hessian transforms as $Wb$, hence the average has exactly the same Hessian as $H$ and is radial. For its radial derivative $P(\rho)$, smoothness at $\rho=0$ gives $P(0)=0$ and positivity gives $P(\rho)>0$ for $\rho>0$. The determinant equation gives $(P^2)'=2\rho/(1+\rho^2)^2$. Thus $P=\rho/\sqrt{1+\rho^2}$ and $H=W$ up to an affine function. The actual marked disk is a piece of the unit sphere. This criterion applies at the strictly positive spherical end; it does not propagate boundary data backwards across a mixed-curvature annulus.

## 2. A nonround physical target with an explicit full normal tube

For a target suited to the mild shoulder take $a=9/10$ and $R=\pi/2-181/400$. More generally the following immersion works for $1/2<a\le1$ with $R<\pi/2$. Use a material latitude $v$ and longitude $\phi$ relative to an equatorial center,
$$
 \sin v=\sin r\sin u,\qquad
 \phi=\operatorname{atan2}(\sin r\cos u,\cos r),\qquad
 \cos v\cos\phi\ge c .
$$
Let $e(v)=\sqrt{1-a^2\sin^2v}$, $I(v)=\int_0^v e(x)\,dx$ and put
$$
 X_a=(a\cos v\cos(\phi/a),a\cos v\sin(\phi/a), I(v)).
$$
Its metric is $dv^2+\cos^2 v\,d\phi^2=\sigma$ and the material center is regular. Its two principal magnitudes are $a\cos v/e$ and $e/(a\cos v)$. At $r=R$ set $d^2=1-s^2\sin^2u$, $e_b^2=1-a^2s^2\sin^2u$. In our circumferential and inward frame the positive second form has rim entries
$$
 l_*=\frac{a\cos^2u}{de_b}+\frac{e_b c^2\sin^2u}{ad^3},
 \qquad
 m_*=\frac{(1-a^2)c\sin u\cos u}{ad^3e_b},
 \qquad n_*=\frac{1+m_*^2}{l_*}.
 \tag{2}
$$
The inward derivative reverses the sign of the outward mixed entry. For $a<1$ this analytic shear vanishes at the axes, varies on every open interval and has the required odd reflection and half-turn periodicity. The largest principal magnitude on the disk is $\Lambda=\sqrt{1+(a^{-2}-1)/c^2}$. At $a=9/10$, $c=\sin(181/400)>.436$ by $x-x^3/6$, so $\Lambda<3/2$. [Physical spindle and both principal directions, equations (2)–(11)](../../visible-flex-larger-amplitude/results/R1245-a-finite-all-angle-negative-shoulder-on-an-actual-macroscopic-spindle-disk.md)

Here the whole signed normal tube of the disk can be checked directly. Caution concerning boundary conventions: this is injectivity of the normal parametrization based at disk points, as needed on a patch of the eventual closed surface. In cylindrical coordinates about the spindle axis the positive outward unit normal is $e(v)e_{\rm cyl}+a\sin v\,e_z$. The offset at distance $b$ has angle $\phi/a$, radius $P=a\cos v+b e(v)$ and height $Z=I(v)+ba\sin v$. When $|b|<1/\Lambda$, both $P>0$ and $Z_v=e+ba\cos v>0$. Since $2R/a<2\pi$, the cylindrical angle fixes the actual $\phi$. Its material domain is an interval $-V(\phi)\le v\le V(\phi)$. At a fixed height and $\phi$ the admissible values of $b$ are an interval since $|Z|\le I(V)+ba\sin V$. Along this interval,
$$
 \left.\partial_b P\right|_{Z,\phi}
 =e+\frac{a^2\sin^2 v}{e}
 =\frac1e>0 .
$$
At a degenerate endpoint $V=0$ the same assertion follows directly from $P=a+b$. Thus the angle, height and radius determine $b,v,\phi$ uniquely, and the normal map is regular by the two strict principal-radius bounds. In particular the true target disk admits all offsets $|b|<2/3$. This computation does not test a normal from the disk against one based on a distant shoulder.

## 3. Two ordered radial controls meet all three true exit traces

Let $g=dt^2+p(t)^2du^2$ on an annulus $0\le t\le T$, with $t$ increasing toward the disk. Assume $p>0$ smooth and $p(T)=s$, $p'(T)=-c$, $p''(T)=-s$, as required at a $C^2$ join to this material sphere. Use the chosen class in which $l,n$ are even and $m$ is odd in $u$, all $\pi$-periodic. The entry $n$ is the meridian second form. The two exact Codazzi equations are
$$
 (p^2m)_t=p\,n_u,\qquad
 (p l)_t=m_u+p'n .                                  \tag{3}
$$
They transport the full inlet tensor forward for any prescribed smooth $n$ matching its inlet value. Given an existing such transported tensor, first adjust $n$ by a smooth angular multiplier near the far end which vanishes on the inlet and makes $n(T,\cdot)=n_*$. Compute the resulting exit $p^2m,pl$ by (3). These are the baseline for the next correction. If both sides are to match smoothly and $p$ extends as the exact round formula across a collar, one can instead prescribe the entire known meridian entry on that terminal collar and place both controls immediately before it.

Write $B_k$ for the $\sin ku$ coefficient of $p^2m$, $C_k$ for the $\cos ku$ coefficient of $pl$ and $N_k$ for the $\cos ku$ coefficient of $n$. For even $k\ge2$ the desired residuals at $T$ have the physical normalization $\Delta B_k=s^2(m_*-m(T))_k$, $\Delta C_k=s(l_*-l(T))_k$. For a change $f$ in the meridian coefficient, (3) gives
$$
 \delta B_k=-k\int_0^T pf,\qquad
 \delta C_k=\int_0^T p W_k f,\qquad
 W_k(t)=\frac{p'(t)}{p(t)}-k^2\int_t^T p(v)^{-2}\,dv. \tag{4}
$$
Indeed the $k\,\delta B_k/p^2$ contribution to $C_k'$ is integrated a second time. At the true rim $pp''-p'^2=-1$, so a fixed preceding open interval can be chosen with $pp''-p'^2>-2$ and $p'<0$. Choose nonnegative smooth functions $f_1,f_2$ of disjoint compact support there with the first support strictly earlier, a positive gap $d_0$ between supports, and $\int p f_j=1$. They are independent of $k$. Write $w_{jk}=\int p f_j W_k$. If $p_{\max}$ is the maximum of $p$ on their intervening interval, then
$$
 W_k'=\frac{pp''-p'^2+k^2}{p^2},\qquad
 w_{2k}-w_{1k}\ \ge\ \frac{d_0k^2}{2p_{\max}^2}>0 .
 \tag{5}
$$
Set $S_k=-\Delta B_k/k$ and add $x_{1k} f_1+x_{2k} f_2$ to $N_k$, where
$$
 x_{1k}=\frac{w_{2k}S_k-\Delta C_k}{w_{2k}-w_{1k}},
 \qquad
 x_{2k}=\frac{\Delta C_k-w_{1k}S_k}{w_{2k}-w_{1k}} .
$$
Both terminal traces now agree exactly. Their coefficients obey $|x_{1k}|+|x_{2k}|\le C(|\Delta B_k|/k+|\Delta C_k|/k^2)$ for a constant depending only on the chosen radial geometry and pulses, since $|w_{jk}|\le C'(1+k^2)$. Smooth complete circle data therefore give smooth full corrections by absolute convergence with every derivative. The mean shear is already zero by the odd reflection. The mean of $pl$ changes by $\int p'\delta n_0$ and can be set to its true target using $f_1$ since $\int p'f_1<0$. No first harmonic occurs in this explicitly chosen class. Since the pulses have compact support away from either end, $n(T,\cdot)$ and the inlet Cauchy data stay as prescribed. In the optional exactly spherical terminal collar both circle traces likewise agree throughout it, by integrating the linear equations (3) backwards with identical $n$.

This gives a direct parametrization for a full-cap search. Fix (2), apply (4)–(5) to an arbitrary angular meridian trial field after prescribing its two endpoint values, and append the actual embedded spindle. The resulting continuous symmetric tensor on the capped material annulus satisfies weak Codazzi everywhere, including across the rim, with the entire spatial disk and its regular pole available exactly. It matches all three second-form data from the far side of the mixed annulus to the round material disk. The scalar equation
$$
     ln-m^2+\frac{p''}{p}=0
$$
must still hold pointwise on the remaining annulus. If it does, its flat Gauss–Weingarten frame develops the annulus using the physical inlet registration. Monodromy at each parallel equals that at the inlet up to conjugation, and the true disk can be aligned by one motion at a rim point; along the entire rim the two frames and positions then agree by the same ordinary differential equations. The finite positive work already exhibited on part of the genuine negative shoulder remains valid wherever that tensor is kept fixed. A trial satisfying only the linear equations (3) can spend the rest of the area through its Gauss residual and gives no physical closed cap until that equation is solved. [Finite physical shoulder and its actual signed area payment](R938-finite-positive-round-disk-area-transport-on-the-actual-negative-shoulder.md)
