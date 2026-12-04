# The true Smyth cap stays inside the origin ball at the translated wide-meridian endpoints

The complete upper registered disk out to polar arclength $.486$ lies in the origin ball of radius **1.528** whenever its pole height is between $1.442$ and $1.471$. This includes the three poses in the [wide physical-speed construction](../scripts/r938_close_every_wide_meridian_at_its_pulled_back_metric_speed_and_remeasure_the_complete_physical_bridge.py). Reflection gives the same bound on the lower disk. This estimate uses the analytic pole IVP with the stored dyadic $W,c$ and physical scale $P=.37$.

Let $a$ be arclength from the pole, $Z=X\cdot e_z$, $H_p=Z(0)$, and $h=c/P$. The [registered half-unit disk estimate](R938-the-registered-positive-polar-disk-is-embedded-and-transverse-to-the-thickness-flow-through-a-half-unit-of-meridian.md) gives $1.58<h<1.586$, $.1941<W<.1942$, $X_{aa}=-nN$ with $n=h(1-e^{-w}\cos(2u))$, $|N_a|<3.068$, $N_z>0$ and
$$
 q\le 2ha,\qquad .1941-\tfrac14 q^2\sinh W\le w\le W .
$$
In particular $w\ge .1941-.492a^2$. Since $1-e^{-w}\ge w-w^2/2$, uniformly in the angle,
$$
 n\ge 1.58(.1752-.492a^2),\qquad
 N_z\ge 1-4.707a^2 .
$$
The first lower bound stays positive. Where the second lower bound becomes negative the product of the two still bounds $nN_z$ from below because the actual product is nonnegative. Use $Z'(0)=0$ and integrate twice to obtain
$$
 H_p-Z(a)\ge 1.58\left[.1752\frac{a^2}{2}
 -(.492+4.707\cdot.1752)\frac{a^4}{12}
 +4.707\cdot .492\frac{a^6}{30}\right]\ge .097a^2 .
$$
The last inequality already follows after dropping the positive sixth-order term and substituting $a^2\le .486^2$ in the remaining coefficient. Since $H_p-a\le Z$ and $|X_h|\le a$, the vertical coordinate is positive. The polynomial $s+(H_p-.097s)^2$ increases on $0\le s\le.486^2$ and increases with $H_p$ on the stated range. Thus
$$
 |X|^2\le .486^2+(1.471-.097\cdot .486^2)^2<1.528^2 .
$$
The argument covers every meridian and all radii inside the retained receiving rim at $a=.485627911022494$.

The entire protected shoulder and waist have $|z|<.312$, using the $.01$ half-height and the retained shoulder arclength $<.302$. Every upper cap point has $z\ge1.442-.486=.956$. Thus the distance from either true cap to the central hard pieces exceeds $.644$. For every ball radius $r\le .32$, a point on either such piece is consequently outside the open radius-$r$ normal balls based on the other, in both orders. The two reflected cap pieces are even farther apart. This pays only these cross-piece pairs. Their separate normal tubes, the new free annulus, and its contacts still require the corresponding geometric estimates. The finite Fourier polar collar used in the numerical worlds and the analytic disk have separate errors at their seam.
