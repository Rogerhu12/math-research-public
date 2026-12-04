# A moving receiving latitude on the same spindle changes both mirror endpoints with a uniform hard-piece diameter and normal radius

Use the exact $h=.94$, $S=.35$ spindle with its proved positive-to-flat taper of width $2^{-38}$ and the marked ruled continuation. Keep the exact negative shoulder in its original pose. Denote by $P_*$ and $v$ the terminal taper radius and its outward derivative, by $H$ the vertical coordinate of the pole, and by $P$ the radius of the latitude at which the middle bridge meets the ruled piece. The same three-dimensional donor supplies every choice in

$$
 .43\le P\le .70,\qquad 1.205\le H\le1.22.
$$

**Proved.** On this closed rectangle both polar pieces and both shoulders, including the waist, lie in the centered ball of radius $H$. Their union has diameter exactly $2H$. The retained material pieces have pairwise disjoint signed normal fibers of radius $.25$, including pairs across distinct retained components. On both mirror meridians the moving receiving position is affine in $P$, its incoming unit tangent is constant, and the reciprocal of its circumferential curvature is affine in $P$. These are statements about the retained pieces. A middle bridge must attain the complete circle in its actual pose and close every remaining metric and normal inequality.

## Uniform bounds for the retained pieces

The original shoulder estimate gives its squared radius at most
$$
s_0^2+[1.114+.64(s_0b-b^2/2)+2.43(s_0-b)^2/2]^2,qquad
s_0=.24,\quad b=.0175 .
$$
This is less than $1.205^2$. For the core take $t_0=.22524$, $k=3.68$ and $d=\cos(kt_0)/(2S^2 k)$. The proved bound $|X|^2-H^2\le t^2(1-2Hd+d^2t^2)$ is nonpositive throughout $0\le t\le t_0$. At $H=1.205$ the bracket is strictly negative using $\cos(kt_0)\ge1-(kt_0)^2/2$ and $d\le1/(2S^2k)$. The taper has $|X_h|<.2254+2^{-38}$ and $0<X_z<H-.065+2^{-38}$, also giving $|X|<H$. These estimates and the shoulder's own signed tube were derived for the original physical donors. [Retained ball and core descent](R938-the-two-retained-spindle-caps-and-shoulders-fit-inside-the-ball-through-the-actual-poles.md)

Write a ruling as $X=\gamma(\alpha)+\sigma D(\alpha)$. Since $P_*>.21$ and $v>.798$, the bound $0\le\sigma\le(P-P_*)/v$ gives $\sigma<.615$ on the rectangle. The original ruling estimates yield
$$
 0<H-.077-.648\sigma<X_z<H-.065-.532\sigma,\qquad
 |X_h|<.226+.856\sigma .
$$
Subtracting $H^2$ from the squared upper bound gives a convex quadratic in $\sigma$ which decreases with $H$. At $H=1.205$ both rational endpoint values at $0$ and $.615$ are strictly negative. Each retained pole is on the boundary of the ball and the two poles are antipodal. The proved individual tube bound extends to all cuts by restriction. On every ruled point, each signed offset of size at most $.25$ has height greater than $1.205-.077-.648(.615)-.25(.831)>.521$. The corresponding core and taper offsets have height greater than $1.205-.103-.25>.85$. All shoulder offsets have absolute height at most $.49$. Reflecting the upper pieces gives the disjoint lower bounds. [Taper, ruling inequalities and signed normal fibers](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md)

## The same full circle and its mirror derivatives

At launch put $D=T-\beta e$, $\beta=m/\ell$, using the outward meridional direction $T$, the positively marked angular direction $e$ and the spindle convention $N_\alpha=P_*(\ell e+mT)$. Reflection gives $\beta=0$ at each marked mirror. There $T_\alpha=v e$, $\gamma_\alpha=P_*e$ and
$$
 D_\alpha=(v-\beta'_i)e,\quad
 \sigma=(P-P_*)/v,\quad
 X_i(P)=\gamma_i+\sigma T_i .
$$
The material circumferential tangent on this mirror remains $e_i$. The Gauss normal is constant along its ruling. Differentiating in the launch angle at the mirror gives the circumferential curvature
$$
 \ell_i(P)=\frac{P_*\ell_i(P_*)}{P_*+\sigma(v-\beta'_i)} .
$$
The denominator is the strictly positive ruling Jacobian at that mirror. Reversal to the incoming meridian changes $T_i$ to $-T_i$. A change of global normal multiplies every $\ell_i$ by the same sign. In particular, the ratio of the two values of $P\ell_i(P)$ between any two cuts is independent of that convention. For a middle material with the mirror factorization $p''=w c_0c_1 a$, $n_i=w c_i b_i$, the one-sided true angular curvature is $-c_{1-i}a/(P b_i)$. Holding the terminal values of $a,c_0,c_1$ fixed makes the terminal multiplier $b_i$ proportional to $1/[P\ell_i(P)]$. The new material must end at the new $P$ with derivative $-v$ and second derivative zero.

For every original material angle, let $F(s,u)$ be the actual outward ruled map on the fixed donor. Its full receiving circle and its incoming radial derivative are $F((P-P_*)/v,u)$ and $-F_s((P-P_*)/v,u)$. Thus variation of the cut gives $\partial_P X=-X_{s,\mathrm{in}}/v$, $\partial_P X_{s,\mathrm{in}}=-X_{ss,\mathrm{in}}/v$ and $\partial_P X_u=-X_{su,\mathrm{in}}/v$. An independent height change translates the complete emitting disk and adds exactly $e_z$ to its position derivative. The accompanying numerical operator restores the full registered finite donor from its archived taper variables, inverts its material angle, and evaluates the position and either derivative at the same cut. Its finite data and the exact analytic donor are separately specified. [Uniform ruled-cut evaluator](../scripts/r938_vary_the_receiving_latitude_on_the_same_complete_ruled_spindle_in_its_original_material_labels.py)
