# The last radius-spline knot excludes the frozen small-core metric for every registered thick completion

**Proved.** The small-core target used in runs [47280432575](../notes/2026-12-04-47280432575-an-independent-positive-radial-length-opens-the-small-core-diagonal-window.md), [47283058434](../notes/2026-12-04-47283058434-twelve-whole-image-steps-on-one-fixed-independent-lapse.md) and [47285954320](https://github.com/Rogerhu12/math-research-public/actions/runs/47285954320) is incompatible with the required reach and the true relieved waist. The conclusion holds for the smooth-shoulder version of the target as well as for every compatible registration in the coefficient boxes below. The contradiction holds for any spatial location, angular registration or rigid pose of the inner disk and every choice of the definite sign on the offending positive-curvature circle. The three saved spatial images and the full negative shoulder remain usable seeds for a *different* metric.

## The necessary mean and the known diameter

Let $P$ be the circumference coefficient in physical meridian arclength $s$, and write $\ell,n$ for the circumferential and meridional normal curvatures. With either global normal, $J=P\langle\ell\rangle$ satisfies $J'=P'\langle n\rangle$. The complete planar strictly convex waist with vertical conormal gives $|J(0)|=1$. If the principal curvatures are bounded in magnitude by $B$, then on a whole circle with $K>0$ the sign of $\ell$ is constant and $|\ell|\ge K/B$. Consequently
$$
 P K\ \le B\{1+B\,\mathrm{TV}(P;\text{waist to circle})\}.
 \tag{1}
$$
The mean follows by distributional Codazzi for $C^2$ immersions. Both meridian orientations give the same total variation. The target reach $D/10$ implies $|\kappa_i|\le10/D$. The unchanged long axial waist chord is longer than $2$: its half-length exceeds $.36(2.56/\pi)+.7518>1$. We can therefore use $B=5$ regardless of the cap height. [Full mean identity and curvature-sign argument](R938-the-mean-latitude-shape-excludes-the-short-broad-pulse-before-any-spatial-fit.md) · [Exact waist and shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

## Pointwise bounds on the last span

The actual fixed clock has $x=r^2$, $y=(x-c)/(1-c)$, $c=.075$, and
$$
 g=\frac{h(x)}{q(x)^2}\,dr^2+\frac{r^2}{q(x)^2}\,du^2,\quad
 P=\frac r q,\quad v_0=1-\frac{2xq_x}{q},\quad
 K=\frac{4[q(q_x+xq_{xx})-xq_x^2]+q^2v_0 h_x/h}{h}.
 \tag{2}
$$
Let $x_*$ be the actual penultimate knot of the cubic spline for $q$, nominally $.9075$. Between that knot and $1$, all but one of its free controls vanish identically in the basis. Thus
$$
 q=a+bx+C_5y^5+C_6y^6+C_7y^7+
       \frac{d(1-x)^3}{(1-k_7)(1-k_8)(1-x_*)}.
 \tag{3}
$$
Here $a=.46$, $b=.77$, $k_7=.63$, $k_8=.778$ and $d=.0573721805016416$. The nominal decimals for $a,b,c,k_7,k_8,x_*$ may each be changed by $10^{-12}$ in the following strict arithmetic, in particular to their stored binary64 values. Use
$$
 .4167<C_5<.4169,\quad -.7712<C_6<-.7709,\quad
 .3451<C_7<.3454,\qquad .0573<d<.0575 .
$$
The archived base coefficients are $.41677834105042416,-.7710842330211959,.345216783636549$. The very same intervals also enclose the exact base from the smooth shoulder. Explicitly insert the previously enclosed
$$
 P_A\in [.819060593877,.819060593879],\quad
 P'_A\in [.038044266929,.038044266931],\quad
 P''_A\in [.173313221664,.173313221666]
$$
in $Q=1/P_A,\ D=(1+P'_A)Q/2,\ D_2=D^2/Q-D-P''_A/4$, then in
$$
 E_0=Q-a-b,\quad E_1=(D-b)(1-c),\quad E_2=D_2(1-c)^2,\qquad
 (C_5,C_6,C_7)=(21E_0-6E_1+E_2/2,-35E_0+11E_1-E_2,15E_0-5E_1+E_2/2).
$$
These are interval substitution into rational expressions. No annular frame or sampled shooting value is used to identify the true shoulder. [True scalar shoulder certificate, §§3–4](R938-the-true-smooth-shoulder-generates-the-excluded-early-cut-long-polar-clock.md) · [Fixed cubic spline and curvature formula](../scripts/r938_select_an_independent_radial_length_from_the_saved_complete_smaller_core_metric.py)

For $x_*\le x\le1$ one has $.89999999999<y\le1$. The quadratic
$5C_5+6C_6 y+7C_7 y^2$ lies between $-.14$ and $0$. For its lower bound subtract $(6\cdot.7712)^2/(28\cdot.3451)$ from $5(.4167)$. Convexity and evaluation at $.89999999999$ and $1$ give the upper bound. Thus the derivative of the polynomial portion of (3) lies between $.618$ and $.771$. On the last span the spline derivative lies between $-.195$ and zero. Since $1.2205<q(1)<1.222$, integration gives, throughout the span,
$$
 .42<q_x<.771,\qquad 1.147<q<1.223,\qquad -1<v_0<1 .
 \tag{4}
$$
At $x_*$ the polynomial second derivative is
$$
 \frac{y^3}{(1-c)^2}(20C_5+30C_6 y+42C_7y^2)>-.65 ,
$$
by the boxes and $|y-.9|<10^{-11}$. The spline second derivative is $6d/[(1-k_7)(1-k_8)]$. Hence $q_{xx}(x_*)>3.53$ and (4) gives $v_0(x_*)<.38$.

All six free cubic coefficients for $h-1$ equal $.24$ and the outer three vanish. The derivative B-spline controls are the successive control differences times $3$ divided by their knot spans. At $x_*$ the initial positive jump has no support; the sole potentially nonzero derivative control is the terminal negative jump, nominally $-3(.24)/(1-.71325)$. Nonnegative basis functions then give
$$
 1\le h\le1.241,\qquad -2.52<h_x\le0 .
$$
In particular $q^2v_0 h_x/h\ge-1.223^2(.38)(2.52)$. If $v_0$ is negative this term is nonnegative. Substituting in (2) yields
$$
 K(x_*)>
 \frac{4[1.147(.42+.90749\cdot3.53)-.90751(.771)^2]-1.223^2(.38)(2.52)}
      {1.241}>10,\qquad P(x_*)>\frac{.952}{1.223}>.77.
 \tag{5}
$$
This proof uses the sign and size at a real material latitude; the affirmative sampled read $15.116354666840063$ is an independent diagnostic. Cubic splines are $C^2$ at the knot, and the strict inequalities persist on an open interval immediately to its right. The proof therefore does not depend upon assigning a second derivative to a nonsmooth curvature extremum.

On the polar side $|dP/dr|=|v_0|/q<1/1.147$. Its total variation from $r=1$ down to $\sqrt{x_*}$ is less than $.048/1.147<.042$. On the true negative shoulder $P$ is increasing and its total change is at most $.823-2.56/\pi<.009$. Thus the right side of (1) is below $5(1+5\cdot .051)=6.275$, whereas (5) gives $P K>7.7$. This excludes an exact thick completion before any shape fitting or pose registration.

It also excludes a sequence of complete embeddings on the same fixed material whose uniform relative metric errors tend to zero, with the required reach and with the true original shoulder fixed (or converging on its open collar after one rigid registration). Apply the [positive-gap compactness and weak Codazzi argument](R938-the-mean-latitude-shape-excludes-the-short-broad-pulse-before-any-spatial-fit.md) on a smooth circle just to the right of $x_*$. The physical waist fixes $J(0)$, and the positive-curvature regularity upgrade holds on that open circle, where $K$ is strictly positive and locally Lipschitz. The contradiction has strict room throughout an open interval. This argument gives a positive gap without locating it relative to the single numerical tolerance $10^{-6}$.

## Selecting a replacement on the saved complete positions

At fixed positive $q$ let $z=1/h$. Keep $z=1$ on the two hard collars, or keep its prescribed two-jets there for an exact $C^2$ metric join. Then the **exact** curvature satisfies
$$
 K_z=z\,K_q-q^2 v_0 z_x,\qquad K_q=4[q(q_x+xq_{xx})-xq_x^2].
$$
The reach curvature bound $-B^2\le K_z\le B^2$ and the signed-mean upper bound $P K_z\le B(1+B\,\mathrm{TV}(P))$ are all affine inequalities on one chosen spline for $z$. Total variation only depends on the given $P(r)=r/q(r^2)$. The latter upper bound is automatic when $K_z\le0$. At any fixed relative metric tolerance the two-by-two Loewner tests of an actual saved world give an interval for $h$ on each ring; intersection with $h>0$ and taking reciprocals gives an interval for $z$. Thus angular fit, principal-curvature compatibility and the whole-latitude mean can enter *one* convex lapse selection before new full spatial steps. Exact or directed bounds are needed to certify the continuum inequalities. A repaired lapse changes the target and the meridian lengths; its true hard-rim and tilted geodesic conditions must be tested again. These constraints do not supply an isometric middle annulus or a global tube.
