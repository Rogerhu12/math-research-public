# A compact odd resonance between an elliptic waist and a regular pole

**Proved.** There is a smooth rotational reference sphere with diameter below $2.001$, reach above $.250$, geodesic waist of length $2\pi$, positive curvature there, and one separated negative belt with simple ends on each side. There is a **single** resonant integer frequency among both choices of waist parity, namely the odd waist solution of frequency two. The profile is analytic on a neighborhood of each negative belt, constant in the coefficient below near the waist and ultimately constant on the positive tail. Both optical gaps of the two-turn problem hold.

In the physical angular and mixed variables of the [positive-waist construction](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md), normalize the initial mixed sine coefficient to one. The infinitesimal displacement at a certain off-waist station has radius and height changes
$$
              (U,V)\cos(2\theta),\qquad
      U>.870,\quad V>.837,\qquad 2\sqrt{U^2+V^2}>2.414 .
$$
The two axial waist heights have derivatives $\mp 1/6$ in this normalization. Thus the first-order material test away from the waist exceeds the waist-height test by a factor greater than $7.24$. The corresponding displacement on the full sphere has the combined quarter-turn and side-interchange symmetry. This is a linear result. Its normalization does not bound the interval on which one can continue the mode.

## Profile and geometry

Use $f''=Bf$, $f(0)=1$, $p(0)=f'(0)=0$, $z'=f^{-2}$, $z(0)=0$. On the half-sphere the rotation has radius $1/f$, axial coordinate $z$ and angle $\theta$. For the odd solution write $Y'=2W$, $W'=2BY$, $(Y,W)(0)=(0,1)$. Set
$$
     \alpha=217\sqrt2/2000,\quad \gamma=\pi\alpha,\quad
       \tau=2\gamma,\quad d=.545 .
$$
A signed rate $a$ and a phase $h$ specify $B=a|a|$, length $h/|a|$. Start with three successive blocks
$$
            (1.43,1.06),\qquad (-.627,d),\qquad(-.311,\tau-d).
$$
The last two have the same sign and form a single negative belt. Thereafter take $B=q^2$, $q=-W/Y$ evaluated at the end of the third block. This gives the decaying boundary condition exactly.

Here are elementary enclosures. Each printed component has error below $.000001$. The row marked $*$ stops after $.73$ of block two, measured from its beginning.

| end | $f$ | $p$ | $z$ | $Y$ | $W$ |
|---|---|---|---|---|---|
| 1 | 1.616413 | 1.816039 | .549415 | 2.871016 | 4.225585 |
| $*$ | 2.612336 | 1.281535 | .695752 | 6.823387 | 1.671073 |
| 2 | 2.883783 | 1.027533 | .726792 | 7.303109 | .358230 |
| 3 | 3.978727 | .573633 | .840835 | 5.740625 | −1.448987 |

To reproduce the bounds, write $b=|a|$ and use $c,s=\cos h,\sin h$ on the negative blocks, $\cosh h,\sinh h$ on the positive one. The new values are
$$
 \widehat f=cf+sp/b,\quad \widehat p=cp+asf,\quad
 \widehat z=z+s/(bf\widehat f),\quad
 \widehat Y=(2c^2-1)Y+2csW/b,\quad
 \widehat W=(2c^2-1)W+2acsY .
$$
One may use the decimal lower endpoints $3.141592653589793,1.414213562373095$ with width $10^{-15}$ for $\pi,\sqrt2$, respectively. The first follows by Machin's formula with twenty alternating terms in each arctangent, the second by squaring. Evaluate through degree 20 at the lower phase endpoint, with error at most $4(1.07)^{21}/21!$ plus four times the phase width for each elementary function. These rules with rational endpoints give the table and, writing $F,P,Z$ for the third endpoint,
$$
 .252408<q<.252410,\qquad
      1.00011< Z+[F(P+qF)]^{-1}<1.00013,\qquad
        10.66<F^2-P^2/q^2<10.67 .
$$

All three blocks have $p\ge0$, since the first increases $p$ and on the next two $f>0$ by the positive endpoint values and phases below $\pi$. In particular the height formulas are valid, and the tail with $P>0$ continues to grow in $f$. For $n=f/\sqrt{1+p^2}$ the absolute principal rates are $n$ and $|B|n^3$. The sign of $n'$ is that of $p(1+p^2-Bf^2)$. On the first block $n\le1$, on the negative blocks the maxima are at their respective right ends, with $n<2.012,3.452$. Thus the largest absolute rate before the tail is below $3.981$. On the end $1+p^2-q^2 f^2>0$, so $n\le1/q<3.963$ and the second rate is at most $1/q$ as well.

The derivative of $z^2+f^{-2}$ is $2f^{-2}(z-p/f)$. On the first block the parenthesis is nonpositive, on the negative blocks it increases, and it stays positive on the final cap since there $p/f\le q<Z$. Thus the supremum radius is below $1.00013$. The strict curvature, radius and polar inequalities persist on sufficiently close smooth profiles as specified below. On these, the ordered parallel argument in [the positive reference proof](./R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md#geometry) gives reach above $.250$. Indeed the rates stay below $3.99$ and meridian height is strictly increasing off the poles. This controls the entire normal layer.

## Analytic two-rate belt and all integer resonances

Use one analytic interval even across the change of negative rate. Write
$$
  L=d/.627+(\tau-d)/.311,\quad u_0=d/(.627 L),\qquad
  b_j(u)=.311+\frac{.316}{1+\exp(j(u-u_0))}.
$$
For integer $j$ large set
$$
 L_j=\tau\bigg/\int_0^1 b_j(u)\sqrt{1-(2u-1)^{2j}}\,du,\qquad
 B=b_j(u)^2((2u-1)^{2j}-1),\qquad
 u=(x-1.06/1.43)/L_j .
$$
Keep this formula through $j^{-2}$ of the positive side in $u$ at each turn, and join by an ordinary smooth cutoff in the next $j^{-2}$ to the adjacent positive constants. Then $L_j\to L$, both zeros are simple, the optical length is precisely $\tau$ and the analytic neighborhood includes the whole negative belt. On compact intervals the coefficient converges in $L^1$ to the blocks and similarly for the $q$ derivative. At each shrinking transition its values stay within the adjacent range up to $o(1)$. This includes the internal transition since $b_j$ lies between the two positive rates. At the outer edge of the last cutoff impose $W+qY=0$. Its derivative in $q$ tends to the positive third endpoint $Y$, so there are solutions tending to the block value of $q$. The first derivatives of $f,Y$ converge on each compact set by the integral equations, and the tail estimates are continuous in the two terminal data and $q$. This justifies the strict geometric estimates after smoothing.

Now use [the arithmetic and determinant argument](./R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md#two-arithmetic-conditions) with $P_0(t)=2000000t^2-47089$, so $P_0(\alpha)=0$. Its proof uses an integral quadratic polynomial with nonzero derivative at $\alpha$. The same short deformation $\chi(x)=x+\rho(x-x_-)(x-x_m)(x-x_+)$ near the belt, extended to the identity, preserves length after replacing $B(\chi(x))$ by the transformed coefficient $B(x)/\chi'(x)^2$. Here $x_m$ is the optical midpoint. It changes the phase correction with strictly negative derivative, so the forbidden discrete set can be avoided. Retune $q$ as before. The high-frequency estimate in that argument holds for both initial parities, since on the first positive interval both growing solutions have positive logarithmic derivative away from zero. This eliminates all but finitely many possible resonances.

On a fixed open interval within the positive constant tail, the differential of the remaining resonance condition at frequency $l$ is a nonzero multiple of $h\mapsto\int h(x)e^{-2lqx}\,dx$ on coefficient variations supported there. This follows by differentiating the Wronskian with the resonant solution. Distinct frequencies give independent functionals, and both parities at one frequency cannot decay by their mutual Wronskian. Thus, just as in the last section of that argument, the unwanted resonances can be removed by an arbitrarily small smooth variation followed by scalar correction for frequency two. The arithmetic data are unchanged. This also gives a transverse control of the preserved odd resonance, supported away from the turns and the ultimate constant end.

## The displacement

The odd solution is the regular linear mode, in the notation of the [alternating-height proof](./R940-an-exact-image-changing-thick-sphere-with-alternating-heights-on-a-material-geodesic.md). In cylindrical components use
$$
       \dot X=U\cos(2\theta)e_\rho-\tfrac12 U\sin(2\theta)e_\theta
                       +V\cos(2\theta)e_z,\qquad
                 U=\frac{Y}{3f},\qquad V=pU-W/6.
$$
Indeed $V'=pU'$ by $W'=2BY$ and $f'=p$, which gives the longitudinal equation. The angular one holds by cancellation of $U$ and twice the tangential amplitude, and the mixed one reduces to $3pU-4V=fU'$. This holds since both sides equal $2W/3-pU$. On the end $Y$ is proportional to $e^{-2qx}$, so the horizontal amplitudes are a cubic in $e^{-qx}$ times a smooth function of its square, and the vertical one is quadratic times such a function. These are regular at the pole, since the Cartesian horizontal frequencies are one and three. Extending $Y$ oddly, $W$ evenly, gives the stated exchange across the waist.

At the chosen station $*$ the enclosures give $U>.8706$, $V>.8372$ before smoothing. These strict values with the stated smaller margins persist through the profile changes. Compare material translates through a quarter turn by the orbit of the mark under the quarter-turn side interchange. Since its initial height is positive, the four-label bound of the alternating-height proof gives first-order coefficient $2\sqrt{U^2+V^2}$, allowing all improper motions as well. At the waist $U=0,V=-1/6$, which gives the claimed contrast in the signals.
