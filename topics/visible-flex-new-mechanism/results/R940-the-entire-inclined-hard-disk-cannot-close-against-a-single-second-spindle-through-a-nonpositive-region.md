# The entire inclined hard disk cannot close against a single second spindle through a nonpositive region

**Two-pose obstruction.** Consider the [full inclined hard disk](./R940-every-latitude-of-the-full-inclined-spindle-patch-survives-on-one-calibrated-nonconvex-movie.md),
$$
 |v|\le 1.025,\qquad |s|\le S(v)=\arccos\frac{-.157+.29|\sin v|}{\cos v},
$$
with its prescribed endpoints $a=1,.66$. Use the same conditions as the [two support patches](./R940-two-positive-support-patches-of-any-spindle-completion-must-approach-by-more-than-eight-tenths.md), namely closed connected $C^2$ embeddings, $D_0\le 2.002$, initial reach at least $.2$, and $G_1\le(1.000002)^2G_0$. Allow the initial positive part of the first disk to extend further, provided all its outward normals satisfy
$$
                     n_x\ge -.158+.29|n_z| .                    \tag{1}
$$
This leaves a strict margin for a thin collar of the given hard disk if its initial normals are the radial ones.

Suppose every other point of strictly positive initial Gaussian curvature lies on a single second spindle, possibly only a subset of its chart. This means that in fixed material coordinates $(w,t)$ the second piece, up to separate ambient rigid motions, has positions
$$
      (b\cos w\cos(t/b),\,b\cos w\sin(t/b),\,Z_b(w)),\quad
      Z_b'(w)=\sqrt{1-b^2\sin^2w},\quad |w|\le\pi/2 ,            \tag{2}
$$
with the same height primitive up to one additive constant per pose. Allow **any $b_0,b_1>0$** where (2) is defined. The axis need not be the first spindle axis. The region between the two pieces may have any topology with $K_0\le0$. These assumptions are incompatible.

## The required external motion on the enlarged disk

Use the actual two equatorial ends of the inclined disk, at $v=0,\ s=\pm s_*$,
$$
 s_*=\arccos(-.157)\in(1.72844,1.72846).
$$
Their terminal separation is $1.32\sin(s_*/.66)<.660$. Replace the two direction rectangles of the previous proof by
$$
 e_\pm=(\cos v\cos s,\ \pm\cos v\sin s,\ \sin v),\quad
    1.731<s<1.735,\quad |v|<.01 .
$$
They lie outside (1), while their antipodes lie in the hard disk. For any supporting points $q_\pm$ with these outward normals and the corresponding equatorial ends $p_\pm$,
$$
 e_\pm\cdot p_\pm>.999928,\qquad
 |q_\pm-e_\pm|^2\le 2.002^2-4e_\pm\cdot p_\pm<.0911^2,\qquad
 |e_\pm-p_\pm|<.012 .
$$
The initial intrinsic distance from each supporting point to its end is less than $.105$, by the projection and chord argument of the previous proof since $.4\sin(.105/.4)>.1031$. Consequently
$$
 |q_+-q_-|>2\cos(.01)\sin(1.735)-.1822>1.790,\qquad
 |q'_+-q'_-|<.660+2(1.000002)(.105)<.871 .                     \tag{3}
$$
Thus the two support sets must approach by more than $.919$. Choose regular directions of the initial Gauss map in these rectangles, so that all maximizing points have $K_0>0$. By (1) they are on the second piece. This already excludes $b_0=b_1=1$.

## The missing polar directions force an incompatible axis

The polar-direction test uses the observation from the global construction that both missing poles of a second spindle would have to be supplied by the original hard disk. Let $u$ be the initial second axis. On (2) the outward unit normal at a supporting point is
$$
 N=\sqrt{1-b^2\sin^2w}\,e_{\rm rad}+b\sin w\,u .
$$
Indeed the displayed choice gives positive circular curvature for the convention $dN$, so it is the exterior choice at a maximum. Here it suffices to use the formula on the open strictly positive initial locus outside (1). Its circular curvature has magnitude
$$
               \frac{\sqrt{1-b^2\sin^2 w}}{b\cos w}.
$$
If $b_0<1$, the second initial normal image omits neighborhoods of $u,-u$ immediately. For $b_0=1,b_1<1$, the displayed curvature would be unbounded as $|w|\to\pi/2$ at the terminal pose, impossible on the compact $C^2$ surface. Hence $|w|$ stays bounded away from $\pi/2$. For $b_0=1,b_1>1$ this follows from the domain of (2). For $b_0>1$, approach to either normal pole would require $b_0|\sin w|\to1$ with $\cos w$ bounded below. Then the circular curvature would tend to zero. The other principal curvature is its reciprocal in magnitude, since (2) has metric $dw^2+\cos^2w\,dt^2$ of curvature one, with the two displayed coordinate curves principal. This contradicts bounded curvature of the initial surface. Thus in every remaining case no sequence of exterior supporting normals of the second piece can approach either pole.

Approximate $u$ and $-u$ by regular directions within the omitted neighborhoods. Their supporting points must satisfy (1). Passing to limits yields
$$
          |u_x|+.29|u_z|\le.158,\qquad
          |u_y|\ge\sqrt{1-(.158/.29)^2}>.838 .
$$
If $b_0>1$, choose $n=(0,-u_z,u_y)/\sqrt{u_y^2+u_z^2}$. Both $n$ and $-n$ violate (1) strictly since $|n_z|\ge |u_y|>.838$. Approximate them by regular directions still violating (1). Their supports are on the second piece, and $b_0\sin w$ tends to zero at both since $n\cdot u=0$. Thus $w\to0$ and the two circular radial unit vectors tend to $n$ and $-n$, respectively. The support separation tends to $2b_0$. The initial diameter gives $b_0\le 1.001$ in this case as well.

Take regular directions in the two rectangles sufficiently close to $v=0,\ s=1.733$. Their dot products with $u$ have opposite signs and magnitudes greater than $.80$, since $.838\sin(1.735)-.158(.165)>.80$. Thus $u\cdot e_\pm=b_0\sin w_\pm$ implies that the two material sines have opposite signs with magnitudes exceeding $.80/1.001>.79$.

In the terminal frame, integrate the height derivative between these latitudes. The allowed endpoint coordinates require $b_1\le 1/.79$ even if it exceeds one. With $y=\sin w$ the axial separation alone is bounded below by
$$
 \int_{-.79}^{.79}\frac{\sqrt{1-b_1^2y^2}}{\sqrt{1-y^2}}\,dy
     \ \ge\ \int_{-.79}^{.79}\sqrt{1-y^2/.79^2}\,dy
     =.79\pi/2>1.24 .
$$
This contradicts (3). In the usual range $b_1\le1$ the integrand is at least one and the bound improves to $1.58$. No restriction on the range of the second longitude was needed. All decimal comparisons follow from the sine and cosine series through degrees 15 and 16 with next-term remainder.

The argument leaves open a positive complementary piece with a different material dependence, or several positive pieces moving independently. It uses the whole-surface metric inequality in (3), whereas the calibrated receivers in the cited construction only have that inequality on part of the surface.
