# R1150. A floating terminal frame lowers the whole metric error on the R1148 sphere, and the original lip measures its thickness under the revised criterion

Use precisely the R1148 material sphere, its zero position and its induced metric. Changing the actual terminal frame and the whole centerline decreases the supremum of the relative quadratic-form error from above $.27$ to below $.165$. Both angular and mixed rows stay exact on the full wall. The new terminal still has held distance above $.2D_0$ from the whole original image, both complete caps keep their metrics, every cap-to-cap chord is within its original spatial budget, and all signed normal products through $.222$ are embedded. There is a genuine remaining error above $.10$ on the new field. The comparison does not solve the one-part-per-million problem.

The topic README was revised on 2026-11-30 in commit f6dc4bfb0030c53b4450fd2dc01eb3d42aab4395. The required reach at all phases is now $.1D_0$. We prove below that even the *initial sphere* here has reach below $.036D_0$. The original scientific design associated with this comparison remains prepared and unexecuted. The manuscript records its actual geometric improvement on that fixed metric and the reason to change the initial sphere for the revised problem.

## 1. The initial sphere and the true position

In the horizontal plane take $n=(\cos a,\sin a)$, $T=(-\sin a,\cos a)$ and
$$
 h=(\cos^2 a+.001^2\sin^2a)^{1/2}
    +(.0005^2\cos^2a+.020^2\sin^2a)^{1/2},\qquad c=h n+h'T .
$$
Let $C_h=c+.266n$. For $|z|\le3.13$ the wall position is $(C_h+en,z)$, with
$$
 Z=3.06,\quad \nu=\pi/2.04,\qquad e=.166\sin^4(\nu(z+Z))\quad (|z|\le Z),
 \qquad e=0\quad (|z|>Z).
$$
Write $p=e'$, $H=h+h''+.266+e$. We use $H>.266,\ |p|<.333,\ |p'|<1.576,\ C_h\cdot n>.285,\ |(C_h)_y|\le.287$; these follow by differentiation of the two ellipse supports and the displayed sine power. For $P(q)=10q^3-15q^4+6q^5,\ j=P(v/.010),\ d_v=\int_0^vP(s/.010)ds,\ q_v=v-d_v$, the two lips have positions
$$
 \left(c+\left[.026-d_v+.24(1-j)/\sqrt{j^2+(1-j)^2}\right]n,\ 
 \ \pm\left[3.13+q_v+.24 j/\sqrt{j^2+(1-j)^2}\right]\right)
 \quad (0\le v\le .010).
$$
At the final end of each lip attach the filled disk bounded by $c+.021n$ at height $\pm3.375$. These are the radius-$.24$ outer parallels of the convex core ends of R1148. The original reference metric is the pullback on each complete chart. On the wall it is $H^2da^2+(1+p^2)dz^2$. The upper and lower faces have Cartesian charts including their centers. The fixed open lower grip is $-.98<x<.56,\ |y|<.012$. The whole original diameter satisfies $6.75\le D_0<7.12$ by the opposite face centers and the support bounds of R1148 §4. Specifically the unmodified convex core is inside the centered ball of radius $\sqrt{3.14^2+1.046^2}$ before its $.24$ offset, and all changed wall points have norm at most $\sqrt{3.06^2+1.452^2}$.

For $t\in[0,1]$ set $\sigma=.55t^2$, $a_0=1-\sqrt{1-\sigma^2}$, $l_0=\sqrt{1-a_0^2/4}$, $C=.288$, $R=.28$ and $W=2Z-R=5.84$. In this paper $a_0$ is scalar and $a$ is the angular material coordinate. Define a rising clock $w$ as follows. It is zero for $z\le-Z$, equals $(R/W)(x^3-x^4/2)$ for $x=(z+Z)/R\in[0,1]$, equals $(z+Z-R/2)/W$ for $-Z+R\le z\le Z-R$, and satisfies $w(z)=1-w(-z)$ on the upper ramp. It is one above $Z$. Then $0\le w'\le 1/W<.17124$, $|w''|\le1.5/(RW)<.918$. The value, first and second derivatives match at each join. The primitive $I_j(z)=\int_{-Z}^z w(s)^j ds$ for $j=1,2$ is zero below $-Z$ and affine above $Z$. In particular $I_1(Z)=Z$. Define in the world $y,z$ plane
$$
 \Gamma_y=\sigma I_1-C\sigma^2 l_0^{-3}(w^2/2+a_0w^4/4),\qquad
 \Gamma_z=z-a_0I_2-C\sigma l_0^{-3}(w-a_0^2w^5/5).
 \tag{1}
$$
Let $Q=(\sigma w,1-a_0w^2)$, $L=|Q|$, $U=Q/L=(\sin\phi,\cos\phi)$ and $E=(\cos\phi,-\sin\phi)$. On the *entire original position* set
$$
                       f_t(x,y,z)=x e_x+\Gamma(z)+yE(z),\qquad F_t=f_t(F_0).
 \tag{2}
$$
The initial $F_0$ on the right is the actual reference just specified. This is a Cartesian ambient formula on a neighborhood of the material sphere and agrees to order two across every change of surface chart. It is $C^2$ in space and strongly continuous in that topology down to the identity at $t=0$. The lower end is pointwise fixed and the complete upper end is now rotated and translated. On both ends (2) is an actual spatial isometry, since $w$ is constant there and $|Q|=1$.

## 2. The three metric entries and the finite improvement

The identity $\sigma^2=2a_0-a_0^2$ gives
$$
 L^2=1-a_0^2w^2(1-w^2),\quad l_0\le L\le1,\qquad
 k=\phi'=\sigma(1+a_0w^2)w'/L^2,\qquad
 m=L[1-C\sigma(1+a_0w^2)w'/l_0^3] .
 \tag{3}
$$
Direct differentiation of both entries of (1) yields $\Gamma'=mU$. This uses $(1-a_0 w^2)(1+a_0w^2)=1-a_0^2w^4$ in the vertical entry. Since $L^3\ge l_0^3$, $m+Ck\le L$. Uniformly $a_0<.165,\ l_0>.99659,\ k<.111$, and
$$
 m\ge l_0[1-.288(.55)(1.165)(.17124)/l_0^3]>.9647 .
$$
For the derivative bounds from (3) use $|L'|\le a_0^2 w'/l_0<.0048$, the derivative numerator bound $\sigma[2a_0(w')^2+(1+a_0w^2)|w''|]$, and the derivative of $L^{-2}$ in $k$. These give $|m'|<.181,\ |k'|<.601$. For example $|k'|\le.55[.33(.17124)^2+1.165(.918)]/.99659^2+2(.111)(.0048)/.99659<.601$.

Write $Y=(C_h+en)_y$ on the wall; on the rest use the actual original $y$ coordinate. As $|Y|\le.453$, $A=m-kY>.914$ and $A\le1+.111(.453-.288)<1.019$. The three columns of (2) in original Cartesian coordinates are the orthogonal vectors $e_x,E,AU$. In particular
$$
                         g_t=g_0+(A^2-1)\,dz\otimes dz.
 \tag{4}
$$
Here $dz$ is the restriction of actual world height on the original surface. On the wall only the $zz$ row changes, the relative error is $|A^2-1|/(1+p^2)$, and on both complete caps the error is identically zero. Equivalently $\lVert dz\rVert_{g_0^*}\le1$ everywhere. Since $1-.914^2<.165$ and $1.019^2-1<.039$, the claimed whole upper bound follows.

There is an explicit surviving discrepancy. At $t=1,\ z=-1.53$ and $n=e_y$ one has $e=.0415,\ Y=.3285$ and $k\ge.55/W>.094$. Thus $A\le1-(.288+.3285)(.094)<.9421$. The actual relative radial error is at least $(1-.9421^2)/(1+.333^2)>.10$. R1148 §3 gives its prior comparison above $.27$ on the same original material metric. The reduction changes the spatial axis and terminal pose; it uses no change of denominators, material labels, or axial length convention.

## 3. The macroscopic terminal, cap chords and the Euclidean quotient

For any segment joining two original cap marks, the whole Cartesian segment has $|y|\le.287<C$. In that slab $(2)$ has all singular values at most one because $m+Ck\le1$ and $m-kY>0$. Integrating along the segment proves the terminal and intermediate chords between every pair of cap marks are bounded by their original Euclidean chords and hence by every original material path between them.

The entire lower grip stays fixed and has diameter $>1.54>.2D_0$. At $t=1$, the upper rim point with $n=e_y,\ z=3.13$ has $y=\Gamma_y(Z)+.07(.55)+.287\sqrt{1-.55^2}$. Its distance to the entire zero-phase image is bounded below by the difference between this $y$ coordinate and $.453$. Since
$$
 \Gamma_y(Z)=.55(3.06)-.288(.55)^2l_0^{-3}(1/2+a_0/4)>1.634 ,
$$
the distance exceeds $1.45>.2(7.12)$. In particular the held-frame Hausdorff criterion uses the full original surface. In the previous cap-shadow test of R1146, a direction with $.569<v_y<.60,\ -.060<v_z<-.050$ now has $v\cdot U_{\rm upper}=.55v_y+\sqrt{1-.55^2}v_z>.26$. The tilted upper cap no longer supplies the same sign of the old endpoint directional derivative.

For each axial section $\Omega(z)$ of the filled original sphere, the ambient Jacobian in (2) is $m-kY>0$. These sections are symmetric in $Y$. The map is injective throughout the filled region. In fact on any extended strip $|Y|<.69$, at fixed $Y$ the vertical component has strictly positive derivative $(m-kY)\cos\phi$ and covers the entire vertical line. At fixed vertical height the derivative of the new horizontal $y$ coordinate with respect to original $Y$ is $1/\cos\phi>0$, by the implicit equation for $z$. Thus the volume change is exactly $\int(m-1)|\Omega(z)|dz$. For $\sigma>0$ it is strictly negative since $w'>0$ throughout the central open interval and $m<1$ there. The two boundary images enclose unequal volumes and hence cannot be congruent even with reflection. An approximating sequence of Euclidean motions with Hausdorff error tending to zero would have bounded translations and compact orthogonal factors, giving an exact congruence in the limit. This proves positive Euclidean-quotient distance.

## 4. Normal products for all actual pairs

Extend the side straight to both infinite ends in the true end frames, for this paragraph only. In (2) let $n_h=n_xe_x+n_yE$ and $T_h=T_xe_x+T_yE$. Then $F_a=HT_h$, $F_z=pn_h+AU$, $B^2=A^2+p^2$, and the outward unit normal is $N=(An_h-pU)/B$. The entries of the true shape form in the orthonormal frame $T_h,F_z/B$ are
$$
  -A/(HB),\qquad kpT_y/B^2,\qquad
  [Ap'+(A^2+2p^2)k n_y-p(m'-k'Y)]/B^3 .
 \tag{5}
$$
For the last entry differentiate $F_z$ and use $E'=-kU,\ U'=kE,\ Y_z=pn_y$. Their absolute values are respectively below $3.76,.045,2.3$: for the last entry use $1.576/.914^2+1.1(.111)/.914+.333(.181+.601(.453))/.914^3<2.3$. The factor $1.1$ bounds $(1+2v^2)/(1+v^2)^{3/2}$ for $|v|\le.333/.914$. All signed offsets $P_\ell=F+\ell N$ are regular for $|\ell|\le.223$.

To rule out distant pairs as well, solve $(P_\ell-\Gamma(z'))\cdot U(z')=0$. Its value at the original $z$ is $-\ell p/B$. For $|z'-z|\le.18$ the $E(z')$ component of $P_\ell-\Gamma(z')$ has magnitude below $.453+.223+.111(.18)^2/2<.678$. The last term integrates the change of direction of $U$ along an axis of speed at most one. The derivative of the equation is $-m(z')+k(z')(P_\ell-\Gamma(z'))\cdot E(z')<-.888$. The unique nearby root $\bar z$ therefore satisfies $|\bar z-z|\le .223|p|/(.914\cdot.888)<.276|p|<.18$. The globally injective chart of §3 on $|Y|<.69$ makes these roots agree on overlaps.

Let $V=P_\ell-\Gamma(\bar z)$, transverse to the axis at $\bar z$. The estimate from projecting the true integrated axis displacement against $N$ is
$$
 V\cdot N\ge (.285+e)A/B-.223-
       [ .276/.914+(.111/2)(.276)^2]p^2
 \ge .285/\sqrt{1+(.333/.914)^2}-.223-.307(.333)^2>0 .
$$
In particular $V$ is nonzero. At fixed $\ell$, the map to $(\bar z,\arg V)$ in the transverse planes is a local diffeomorphism: the omitted transverse radial coordinate direction is not tangent to the surface because $V\cdot N>0$. It is proper by the bound for $|\bar z-z|$, hence is a covering of the connected cylinder. At either straight infinity $C_h+\ell n$ is a strictly convex curve enclosing zero and has one point on each directed ray, so the covering has degree one. Each signed offset is a single radial graph. Its radius at fixed $\bar z$ and direction has $\ell$ derivative $1/(N\cdot\widehat V)>0$ because the variation following a material point has normal component one and rematching the angle adds a tangent vector. Thus two distinct signed levels cannot meet either.

Finally cut at original $z=\pm3.10$. At the cuts there are straight collars and $p=k=0$. In the full axial chart at fixed $X',Y'$ the projection onto $U_{\rm cut}$ has derivative $(m-kY')\cos(\phi-\phi_{\rm cut})>0$. Each inner side product is therefore on the appropriate side of its actual cut *plane*. The outer cap of that cut is the parallel of the convex core through a positive distance $.24+\ell$, taken in its own rigid frame. Its normal has the outward axial sign on the lip and face, so its normal product stays on the terminal side of its cut plane. Both definitions agree on a straight overlap. The two outer caps also cannot meet each other: all points of the bottom cap product are below its bottom cut in world vertical height. The top cut axis height is at least $-Z+.9647\sqrt{1-.55^2}(6.12)>1.86$; its full rigid cap product has horizontal-in-frame transverse $y$ magnitude below $.287+.223=.510$, and its axial advancement is nonnegative. Its world vertical height is consequently above $1.86-.55(.510)>1.57$. Joint injectivity for all signed levels through $.222$ on the closed sphere follows. Every nearest point on a closed embedded regular surface is reached along a normal. This proves reach at least $.222$ at every phase on the actual family, with the old $.03D_0$ margin.

## 5. The intrinsic limitation of this zero sphere under the new README

At the core lip midpoint $v=.005$ the meridian speed is $\sqrt{(1-j)^2+j^2}$, and the unsigned curvature is $j'/[(1-j)^2+j^2]^{3/2}$. Here $j=1/2,\ j'=1.875/.010$. The meridian is a principal direction: on the core lip the angular tangent is $T$, perpendicular to the meridian normal plane for every $v$, and the derivative of the unit normal in the meridian direction remains in the meridian plane. Exterior parallel distance $.24$ therefore adds precisely $.24$ to this positive convex radius. The actual regular principal radius at zero is
$$
            .24+\frac{(.5)^{3/2}}{187.5}<.242 .
$$
The reach is bounded above by every absolute principal radius, for instance by taking a nearby material point in that principal direction in the ordered normal-chord inequality $2r|(F(q)-F(p))\cdot N(p)|\le |F(q)-F(p)|^2$ and passing to the limit. With $D_0\ge6.75$ this gives $\operatorname{reach}(F_0)/D_0<.036$. It applies to *every* continuation keeping the prescribed zero sphere. The new requirement $.1D_0$ already fails before there are unknown positive-phase coefficients.

## 6. Exact analytic source and historical scope of the finite design

The complete polynomial carrier is **scripts/resume_20261130/r1150_tilted_polynomial_carrier.py**, 1613 bytes, Git 2f3ffc768cc1028477a26700e6461d9de10c0166. Its integrals are analytic primitives of the *same* clock. For example the lower ramp for $I_2$ is $R(R/W)^2[x^7/7-x^8/8+x^9/36]$. Together with the original R1148 shape it differentiates one Cartesian function to obtain its position, first derivatives and all three second derivatives, including lip seams and face centers. The proposed additions are smooth three-dimensional Cartesian functions of the common original coordinates with a true grip cutoff and a $t^2$ factor. They fix the whole initial position and leave the rest of the terminal cap poses and shapes free. The tube proof in §4 is for the displayed carrier; a corrected position has its own normals and curvatures.

The complete historical parameter specification is **computations/run143-curvature-reserve-wave-mount-parameters.json**, 8840 bytes, Git 6111be91d1eb66d5b391a44d3bd13855112b488a. It records the exact identities of all ten scientific sources, the original three families, six genuine optimization stages per family, three frozen-word refinement levels and three fixed-metric refits per family, and 69 final phases with seven whole meshes per family. Its original target and radius parameters belong to the earlier standard. The proposed native and doubled evaluations, whole sampled metric and curvature, ordered normal chords, contacts, full held and shape comparisons, and source/mesh identity collection have no numerical outputs in this result. This design was prepared and never run. Its limits are already settled by (4) at positive phase for the carrier and by the zero-phase curvature computation for the revised thickness criterion.
