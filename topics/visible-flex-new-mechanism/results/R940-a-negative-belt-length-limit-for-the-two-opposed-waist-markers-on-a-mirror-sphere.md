# The available negative belt for a large displacement of opposed waist markers

**Proved.** Consider the three-reflection setup of the [closed sphere with angular motion](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md). Let $D$ be its diameter and suppose the reach is at least $r=D/10$. Suppose the two marked half widths of the planar waist differ by at least $3r$. If the waist has Gaussian curvature $-b^2<0$, the distance $s_*$ to the first nonnegative parallel satisfies
$$
                     b s_* < \sqrt{2/7}.                                      \tag{1}
$$
In the profiles starting with $f=\cos(bx)$ this bounds the phase length of that entire initial interval by $\arctan\sqrt{2/7}<.491$. In particular the [.549 initial phase in the large waist calculation](../notes/R940-a-shooting-test-at-an-order-one-waist-mode-with-polar-and-two-sided-normal-checks.md) must be changed if this pair of half widths is to reach the target, even allowing arbitrary changes in the higher harmonics and the later cap.

The bound is for this specific witness to the material amplitude. Other marks can give larger displacements. We include a more precise test below to allow for negative profiles which vary rapidly away from the waist.

## Assumptions and normalization

Use $s$ for arclength in the metric $ds^2+R(s)^2 d\theta^2$ from the waist, $R(0)=1$, $R'(0)=0$, with angle of period $2\pi$. The waist is a single simple convex planar curve in the horizontal plane, of half widths $a\ge c$ on the horizontal coordinate axes. Reflection in that plane fixes the waist and reverses $s$. The two vertical coordinate reflections act on angle by $\theta\mapsto-\theta$ and $\theta\mapsto\pi-\theta$ in a suitable choice of origin. Thus the two radial directions are principal along their respective fixed meridians, and the waist tangent is principal along the entire waist. The embedded sphere is $C^2$, and its Gaussian curvature is negative from the waist through $0\le s<s_*$. The normal $N$ is exterior, and the curvature convention uses $dN$.

The waist meets each horizontal axis at the two opposite marks $\pm a$ or $\pm c$. Its normal in its plane points outwards, as is also seen by following a horizontal axial ray from infinity to the first intersection. Indeed any point of the surface in this plane is fixed by the reflection, hence belongs to the waist by injectivity. The angle shift $\pi/2$ exchanges the two opposed pairs. The triangle inequality gives an alignment-independent displacement of at least $a-c$.

Every center $C=X-rN$ obeys $|C|\le4r$. To see this, the closed internal tangent ball of radius $r$ is in the closed bounded region by reach, using a limit from smaller radii. The opposite ball also belongs to that region by the three reflections. The region has diameter $D$ since the endpoints of a diameter must be on its boundary. This gives $2|C|+2r\le D$. Reach also bounds both absolute principal curvatures by $1/r$.

## The waist

Write $W$ for the planar radius of curvature as a function of the normal angle $\eta$. It is positive and finite since the product of the two principal curvatures there is strictly negative. The other principal curvature is $-b^2W$, so
$$
       r\le W\le 1/(rb^2),\qquad M=1/(rb^2)-r.
$$
On the first quadrant put $v=W-r$ and
$$
      X=a-r=\int_0^{\pi/2}v\sin\eta\,d\eta,\qquad
      Y=c-r=\int_0^{\pi/2}v\cos\eta\,d\eta .
$$
The formulas follow by integrating the planar tangent $(-\sin\eta,\cos\eta)$ times $W$. We have $0\le v\le M$ and $X-Y\ge3r$, so $M>0$ and $Y>0$. The center bound gives $X\le4r$. Write $X/r=3+w$ with $0<w\le1$, thus $Y\le rw$.

For a fixed $Y$, the largest $X$ occurs for $v=M$ on an interval ending at $\pi/2$ and zero elsewhere, by the monotonicity of $\tan\eta$. More explicitly subtract the two $v$ functions, use that their integrals against $\cos\eta$ agree, and subtract the threshold value of $\tan\eta$ from the ratio. Integrating the extremal gives
$$
      X^2\le 2MY-Y^2,\qquad
      M\ge\frac{X^2+(rw)^2}{2rw}.
$$
The latter uses $Y\le rw<X$. Consequently
$$
              (br)^2\le\frac{2w}{9+8w+2w^2}\le \frac2{19}.                 \tag{2}
$$

## The inward center of the major meridian

In its vertical plane let the outward horizontal coordinate be first. The upward meridian starting at the long axis has tangent $(\sin u,\cos u)$ and normal $(\cos u,-\sin u)$ with $u(0)=0$. The angular principal curvature on this meridian remains positive before $s_*$ because it starts positive and cannot vanish at negative Gaussian curvature. Thus
$$
                     u'=-k=|K|/n\ge r|K|>0.
$$
The angle stays strictly below $\pi/2$, even at the endpoint. At a first hit the horizontal component of the center would be at least $X+r>4r$.

For $s\le s_*$ put $I=\int_0^s\sin u(t)\,dt$. The horizontal component of $C$ is $X+r(1-\cos u)+I$, the vertical one is $\int_0^s\cos u(t)\,dt+r\sin u$. Since $1-\cos u(t)\le\tan(u(s)/2)\sin u(t)$ we obtain
$$
 s\ \le\
  \sqrt{16r^2-[X+r(1-\cos u)+I]^2}-r\sin u+\tan(u/2) I .                   \tag{3}
$$
The right side decreases in $I$: the negative derivative from the square root has magnitude at least $3/\sqrt7>1$ and $\tan(u/2)<1$. Substituting zero for $I$ gives $s_*^2\le16r^2-X^2$. From (2)
$$
 (b s_*)^2\le \frac{2w(7-6w-w^2)}{9+8w+2w^2}<\frac27.
$$
Indeed $9-41w+44w^2+7w^3>0$, as replacing $w^3$ by its tangent at $21/50$ gives a positive quadratic with negative discriminant. This proves (1). On the cosine profile $ds/dx=\sqrt{1+f'^2}/f^2\ge\sec^2(bx)$, so an initial phase length $\beta$ requires $bs_*\ge\tan\beta$, as claimed.

## Refined profile test

The quadrant mass is $\mu=\int v=\pi(1-r)/2$. Since $\mu\le X+Y\le5r$ and $3r\le X\le\mu$, one need only consider
$$
              \frac{\pi}{10+\pi}\le r\le\frac{\pi}{6+\pi}.
$$
Let $T=\mu/M\le\pi/2$ and $d=X-Y$. Concentrating $v$ at its upper bound next to $\pi/2$ maximizes $d$, giving $d\le M(\sin T+\cos T-1)$. At fixed $\mu,d$, the smallest $X+Y$ occurs with $v=M$ on the two end intervals and zero in the middle. Indeed in the increasing variable $z=\sin\eta-\cos\eta$ the integrand multiplier for the sum is $\sqrt{2-z^2}$. Subtract the line through its values at the two cut points. The difference is nonnegative on the middle interval and nonpositive on the end intervals. The line integrates equally against any two admissible densities because both moments are fixed. Such cut points exist by sliding the allocation of total length $T$ continuously from one end to the other. The case $T=\pi/2$ would give $d=0$.

For lengths $T/2+h$ at the major end $\eta=\pi/2$ and $T/2-h$ at the opposite end, integration gives
$$
 d=2M(\cos(T/2)-\sin(T/2))\sin h,\quad
 (X+Y)_{\min}=2M[1-(\cos(T/2)-\sin(T/2))\cos h].
$$
Thus a necessary lower bound is
$$
              X\ge X_0=M+3r/2-\sqrt{M^2(1-\sin T)-9r^2/4},
$$
using monotonicity in $d\ge3r$. In (3) one can replace $X$ by $X_0$, $u$ by $U(s)=r\int_0^s|K|$ and $I$ by $\int_0^s\sin U(t)\,dt$. For the angle substitution first replace $\tan(u/2)$ by $1$ if desired. To keep the sharper term, use the decreasing dependence on $I$ first. At fixed smaller $I_0=\int_0^s\sin U(t)\,dt$ we have $I_0\le4r-X\le r$. The derivative in $u$ of the right side is at most
$$
              -r[(3/\sqrt7)\sin u+\cos u]+I_0\sec^2(u/2)/2\le0 .
$$
Failure of this test anywhere on the initial negative interval rules out the specified marks at that diameter, independently of what positive cap is attached.
