# The initial narrow spindle forces a sharp turn of the ball centers, and the outward surface can make that turn below curvature 2.70

Use the five wider-shoulder spheres with radius $r=.36$, common intrinsic spherical radius $S=b_0/h_0$ and cap cut $\alpha=h_0q_0$. The defining decimals are $b_0=1.0726640446073425$, $h_0=.7896890059432246$, $q_0=.5147716563010207$. The new initial spindle has extrinsic parameter $h=.445$, pole height $H=1.50$, and $b=Sh$. The intended slab is $|y|\le W=.558$. The material polar disk and an open collar are retained. We study the center $C=X-rN$ of the inward ball, with $N$ the outward normal. The general center tube construction only needs an **upper** bound on the signed vertical turning rate. Adding a lower bound has a quantitative geometric cost at this particular true mouth. [Intrinsic polar disk and actual material labels](R939-two-oppositely-rotated-supports-widen-the-entire-waist-and-preserve-a-common-negative-shoulder-metric-and-two-visible-endpoint-gaps.md) · [Horizontal center support and its normal offsets](whole-horizontal-support-shapes-with-a-convex-reach-constraint-and-their-true-spherical-area.md)

## A width bound from a single physical meridian

Let $y=k(Z)$ be the center support in the fixed narrow horizontal direction at physical center height $Z$, put $v=k'/\sqrt{1+(k')^2}$, and write $k_1=k(Z_1)$, $v_1=v(Z_1)<0$. Suppose $v_Z\ge-C$ and the section continues over $[Z_1-|v_1|/C,Z_1]$. Integrating backward gives $v(Z_1-t)\le v_1+Ct$. Since $s/\sqrt{1-s^2}$ is increasing, integration to $t=|v_1|/C$ gives
$$
\max k\ \ge\ k_1+\frac{1-\sqrt{1-v_1^2}}{C}.
$$
The same lower estimate with the integral truncated at the available length applies to shorter segments. If all closed radius-$r$ balls at the centers lie inside a surface contained in the slab, then $k\le W-r$. Consequently, for $W>r+k_1$,
$$
C\ \ge\ \frac{1-\sqrt{1-v_1^2}}{W-r-k_1}.
$$
A proposed center can also impose $k\le W-r$ directly. These inequalities use the signed meridian of the inner surface. When the narrow plane is a reflection plane, it is a principal plane. Its outward-surface curvature at a center turn $c=-v_Z\ge0$ is $c/(1+rc)$.

## Evaluation at the true cut

Set $A=b-r$. On the zero axial latitude of the spindle the true contracted meridian is the circle $(y,Z-H+b)=A(\sin\psi,\cos\psi)$. At the full material mouth the narrow mirror is at $\psi=\alpha/h$. It also gives the minimum center height over the full disk. Indeed the [contracted cap minimum calculation](R939-the-lowest-point-of-every-contracted-widening-disk-is-on-a-material-mirror-but-the-first-two-center-bridges-fold-at-their-physical-joints.md) requires
$$
\frac{Sh\cos\alpha\sqrt{1-h^2\sin^2\alpha}}{1+h^2\cos^2\alpha}>r.
$$
The factor as a function of $h^2$ has its minimum at an endpoint of $[.445^2,.97^2]$ by the derivative calculation there. Its two endpoint values exceed $.4682$ and $.6230$ respectively. Therefore the same fixed lower cut used in the five new spatial inputs is
$$
Z_1=H-b+w,\qquad w=A\cos(\alpha/h)-.0025,\qquad
k_1=\sqrt{A^2-w^2},\qquad v_1=-w/A .
$$
The subtraction leaves a genuine open cap neighborhood. For the initial member,
$$
.244460104<A<.244460107,\quad .146859045<w<.146859052,\quad
.195430707<k_1<.195430717,\quad .60074850<|v_1|<.60074856.
$$
These intervals follow from rational multiplication and division of the input decimals, the alternating sine and cosine series through degree 16 with the next term as remainder, and squaring the proposed positive root endpoints. They also hold if each input decimal is first rounded to its nearest binary64 value.

In particular any lower rate bound $v_Z\ge-17$ over the final $.036$ of the joining interval forces $r+\max k>.56722$. The same fixed interval contains the required integration segment for every $C\ge17$. Slab half-width $.558$ requires a negative center turning magnitude exceeding $78.05$ somewhere in that interval. Even half-width $.560$ forces a magnitude exceeding $43.89$. For example, to infer the first strict bound without any assumption on a maximizing rate, suppose $v_Z\ge-78.05$ throughout and apply the first inequality with $C=78.05$. Its right-hand side exceeds $.198$. In the reflection plane a true radius-$.36$ surface making that turn has principal curvature exceeding $2.6823$ somewhere.

## A smooth local curve with width and curvature room

The negative center turn is physically attainable in this mirror. Write $t=Z_1-Z$, $V(t)=v(Z_1-t)$, $a=1/A$, $C=90$, $\delta=10^{-4}$. Start from $V(0)=v_1$ and prescribe $V_t$ as follows.

1. Retain the actual circle with $V_t=a$ for length $\delta$.
2. Increase $V_t$ smoothly from $a$ to $C$ over length $\delta$.
3. Keep $V_t=C$ for the unique positive length that closes the total integral of $V_t$ to $|v_1|$ after the last interval.
4. Decrease $V_t$ smoothly from $C$ to $0$ over length $\delta$, then continue with $V=0$.

A smooth step flat to all orders at both ends makes both transitions. The three nonconstant-speed or donor intervals consume at most $3C\delta<|v_1|$, so the central length exists. The actual circle is preserved on an open interval beyond the prescribed port. Recover $k$ by integrating $-V/\sqrt{1-V^2}$ in $t$. This curve meets a vertical cylinder meridian on an open side with constant support. Since $0\le V_t\le C$,
$$
r+\max k
\ \le\ r+k_1+\frac{1-\sqrt{1-v_1^2}}{C}
+3\delta\,\frac{|v_1|}{\sqrt{1-v_1^2}}
\ < .55789 .
$$
Here the main integral follows by inserting the factor $V_t/C$ and integrating in $V$. The term with $1-V_t/C$ is supported on the other three intervals. The actual outer principal bend along the constructed meridian is at most $90/(1+.36\cdot90)<2.695$ where it bends. Its center turn has $v_Z\le0$, so $1-dv_Z\ge1$ throughout this new portion for every $0\le d\le2r$. The outward parallel remains in the stated width because the horizontal component of the outer normal is at most one.

This construction pays the whole weak-axis exit from the true cap to a constant support, with both physical curvature and slab slack. The independent angular curvature, the full lower-to-upper bridge, and the induced metric of the entire motion require additional estimates. A soft lower-turn penalty of 17 in the first five-center computation can trade its slack against the slab. Its failure to satisfy both would have no force against a center satisfying the genuine one-sided condition.
