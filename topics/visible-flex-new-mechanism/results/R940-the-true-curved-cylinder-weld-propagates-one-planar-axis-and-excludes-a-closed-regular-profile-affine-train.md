# A regular train cannot close by changing its oblique cylinder cuts

**Proved for the stated class.** The [smooth unlike-angle crossing](R940-a-curved-four-arm-crossing-welds-to-a-different-angle-by-an-exact-arclength-profile-and-closes-each-flat-face.md)
pays the individual faces. Its complete strips have a different
global obstruction. This also applies to asymmetric crossings and
to finite chains of the earlier [profile-affine transfers](R940-a-curved-generating-edge-locks-the-axis-of-a-finite-translation-grid-and-a-profile-affine-strip-transports-the-whole-changing-edge.md).
It does not assume that every patch uses the same scaling axis, that
its original generator is retained as the cut, or that a closed strip
has the combinatorics of a rectangular torus.

## What one full curved cylinder weld fixes

On an open material cylinder let $w$ be arclength perpendicular to
the rulings. Suppose the same oriented transverse tangent has two
descriptions, one on each side, of the form
$$
 T_i(w,t)=\sqrt{1-M_i(t)^2 h_i(w)^2}\,V_i(t)
             +M_i(t)h_i(w)n_i(t),\qquad i=1,2 .
$$
Use orthonormal frames in the transverse plane. The square roots and
$M_i$ are strictly positive, the $h_i$ are fixed smooth functions, and
$h_i'$ is nonzero on a subinterval. The cylinder rulings are intrinsic
to the actual nonflat cylinder there, as the kernel of its second form.
Thus the transverse arclengths agree up to a fixed sign and origin,
absorbed above. Assume $M_1$ takes at least two different values.

The squared reciprocal curvature of the same marked profile is
$$
 \frac1{\kappa^2}=\frac{M_i^{-2}-h_i^2}{(h_i')^2}.
$$
Fixing one $w$ gives $M_2^{-2}=A M_1^{-2}+B$ with $A>0$. Comparing
two different phases at each $w$ then gives
$(h_2')^2=A(h_1')^2$ and $h_2^2=A h_1^2+B$. On a connected interval
where $h_1'\ne0$, integration gives $h_2=\pm\sqrt A h_1+c$;
the second identity forces $c=B=0$. Hence the two tangent coefficients
are identical up to the sign of the second. Two nonparallel tangents
force $V_2=V_1$ and $n_2=\pm n_1$. With independent transverse
orientations, this proves equality of the **unoriented** $V$ lines.
The conclusion needs no zero of $h$ on the welded arc.

## Applying the weld to different regular arms

Consider a finite cyclic chain of arms on a marked isometric family.
Each arm has, in its own frame and its own phase parameter $t_i$,
the spatial form
$$
 Y=\gamma(x)+f(y)\xi(x)+b_{t_i}(y)V,\quad
 b_{t_i}'=\sqrt{1-t_i(f')^2},\quad
 \gamma'=T,\quad \xi=G T+m n,\quad \xi'=vT,
$$
where $\gamma$ is unit speed in $V^\perp$,
$m=\sqrt{t_i+C-G^2}>0$, $C'=2vG$, and $1+vf>0$.
The data $G,C,v,f$ are fixed, smooth and bounded on their compact
material intervals. A constant sign of $m$ can equally be absorbed
in $n$. Assume the actual phase interval is regular, including
$b_{t_i}'>0$. At the welded open collars $G,C$ are constant and $v=0$.
The physical cut may be oblique. There the metric shear is removed by
$\sigma=x+G f(y)$; the transverse speed is
$\sqrt{1+(C-G^2)(f')^2}$, independent of phase. In the preceding
lemma the parameters are exactly
$$
 M_i^2=t_i+C-G^2,\qquad
 h_i=\frac{f'}{\sqrt{1+(C-G^2)(f')^2}}.
$$
Require a genuinely curved varying transverse arc at every weld.
The lemma shows successively that, taking one nonconstant phase
coordinate $t$ as the first, all subsequent $t_i=A_i t+B_i$ with
$A_i>0$. The $V$ lines in space agree at every weld, although the
$T,n,\xi$ directions and their local coordinates may all change.

Suppose the chain carries a simple closed regular longitudinal
material leaf, following constant $y$ across each arm and the
straight ruling direction on the welded collars. This is exactly
the center leaf of an embedded cyclic train of the symmetric
four-arm crossings with aligned centers. More generally the
projection $V\cdot Y$ is constant along every such leaf, and
strictly monotone in the transverse label in each arm. Thus whenever
the continuation makes a full return into its starting transverse
interval it has the original label. In particular one cannot obtain
a drifting return on a tube by using an oblique seam shear.

The resulting physical leaf is planar at every phase, perpendicular
to the common line. Its tangent on an oriented arm is $T$ up to
a constant traversal sign. Differentiating $\xi$ gives signed
curvature $(G'-v)/m$ for $\gamma$. The leaf speed factor $1+vf$
cancels from the signed total turn. Therefore the whole signed turn
has the form
$$
 \mathcal T(t)=\sum_i\epsilon_i
 \int_{a_i}^{b_i}
 \frac{G_i'(x)-v_i(x)}
 {\sqrt{A_i t+B_i+C_i(x)-G_i(x)^2}}\,dx
$$
with fixed marked limits, signs $\epsilon_i=\pm1$, and zero turn
on any extra straight pieces. The common orientation can be chosen
continuously on an interval. There is no free corner angle because
the physical first derivatives already coincide on the welds.

Each summand extends as a real analytic function on the entire
right ray from any interior regular phase: the radicands only
increase and the binomial expansions converge uniformly on a
neighborhood of each point of that ray. The sum tends to zero
as $t\to+\infty$. This continuation is used only on the scalar
turn formula. It does **not** require that $b_{t_i}$ still be real
or that a physical surface exist there. A regular simple closed
plane curve has signed total turn $2\pi$ or $-2\pi$, constant along
the family. Since the actual $t$ contains an interval, the real
analytic identity would hold on that ray, which is impossible.

## Direct check on the new smooth faces

For the symmetric crossing take the longitudinal $x$ leaves and
use the shared $|Q|$ of the strip. Its arm turn in a chosen orientation
is, up to a fixed sign,
$$
 2\arctan\left(\frac{|k|}{\sqrt{1-k^2}}
              \sqrt{1+1/Q^2}\right).
$$
This follows from the oriented angle of $A'$ at its two constant
plateaus: its tangent there has components $\sqrt{1-a^2},\pm a$.
The sum for any finite number of unequal corners is analytic in
$z=\sqrt{1+1/Q^2}>0$ and tends to zero as $z\downarrow0$.
Thus no such embedded cyclic train can close on a nontrivial interval
of $Q$ even when every single planar face closes identically.

This retires the **regular planar train**, not the already verified
open disks, not general nonplanar changing profiles, and not arbitrary
smooth isometric bendings. A further input must permit a genuine
loss of the propagated line or leave the regular train hypotheses.
