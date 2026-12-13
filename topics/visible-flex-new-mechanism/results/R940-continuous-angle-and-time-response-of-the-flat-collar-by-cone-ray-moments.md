# A whole interval of angles and times from one metric control on the developed annulus

**Proved.** There is a whole-strip counterpart to [finite spacetime frame control](./R940-one-conformal-control-steers-arbitrary-finite-spacetime-frames-through-a-moving-flat-collar.md). On a flat material collar
$$
                 dr^2+(\alpha r)^2 ds^2,\qquad s\bmod 2\pi,\qquad
                 r_0\le r\le r_1,\quad \alpha>0 ,
$$
use a conformal metric change with log factor supported strictly between the ends. For its linear response, consider **all** outgoing lines of signed impact $|l|\le L<r_0$. The closure of the attainable scalar line integrals in each $C^k$, $k$ finite, can be computed exactly. In suitable angle coordinates the angular mean must be even in $l$. At the original slope $19/20$, additional restrictions occur precisely at nonzero angular frequencies $19j$. The actual moving thick belt admits an arbitrarily small design change to an irrational slope. Then the angular mean condition alone suffices. There is no restriction on the other angular modes of the scalar line function in this closure.

These statements lead to simultaneous, uniform approximations of position and frame **responses** on the whole material circle and whole real time interval. Both tangent coordinates must still be derived from a single function of the developed line. The result does not convert independent positional demands at every time into a freely prescribable line function. Nor does density give a bounded inverse.

## The line variables

In the development the polar angle is $\alpha s$. Lift a line through the exit at $s$ with direction making angle $\beta$ with the outgoing radius, $|\beta|<\pi/2$. Put
$$
        l=r_1\sin\beta,\qquad \sigma=s+\beta/\alpha\bmod 2\pi .
$$
At radius $r$ its material angle is $\sigma-\alpha^{-1}\arcsin(l/r)$, by conservation of the signed perpendicular distance from the origin. Along the line, arclength divided by radial increment is $(1-l^2/r^2)^{-1/2}$. Thus for a real control $p$ the function in the preceding exit formula is
$$
      H(\sigma,l)=\int_{r_0}^{r_1}
       p\big(\sigma-\alpha^{-1}\arcsin(l/r),r\big)
                \frac{dr}{\sqrt{1-l^2/r^2}} .                           \tag{1}
$$
It is enough to allow trigonometric polynomials in $s$ with smooth coefficient functions supported in any fixed open interior radial interval. The formula is intrinsic to the material collar and is well-defined on the cover even when the developed cone angle is incommensurate with a full turn.

For $p$ in mode $m$, put $\lambda=m/\alpha$. Equation (1) gives the angular coefficient
$$
      H_m(l)=\int p_m(r)K_\lambda(l/r)\,dr,\qquad
             K_\lambda(z)=\frac{\exp(-i\lambda\arcsin z)}{\sqrt{1-z^2}}.
$$
If $K_\lambda(z)=\sum_{n\ge0}a_n z^n$, then
$$
 a_0=1,\quad a_1=-i\lambda,\qquad
 a_{n+2}=\frac{(n+1)^2-\lambda^2}{(n+1)(n+2)}a_n .                    \tag{2}
$$
This follows by differentiating the equation
$(1-z^2)g''-zg'+\lambda^2g=0$ for $g=\exp(-i\lambda\arcsin z)$ and using $g'=-i\lambda K_\lambda$. At zero frequency the same recursion follows from the binomial series. In particular there is a direct test for each jet at $l=0$:
$$
                 H_m^{(n)}(0)=n!a_n\int r^{-n}p_m(r)\,dr .           \tag{3}
$$
For finitely many frequencies and orders, any values with the forced zeros and real conjugation symmetry can be met **exactly** at this linearized level. For each mode use the finite Gram matrix of the required distinct functions $r^{-n}$ against an interior bump positive on an interval. It is positive definite by polynomial independence.

## The precise closure

At $m=0$ the range is dense among even functions. At a nonzero frequency with $\lambda$ not an integer it is dense in the full one-variable space. When $N=|\lambda|$ is a positive integer the restriction is
$$
 \frac{H_m(l)+(-1)^{N-1}H_m(-l)}2
          \text{ is a polynomial of degree at most }N-1 .           \tag{4}
$$
The opposite parity is unrestricted in the closure. For $\alpha=19/20$ this restricts the odd part at $m=19j\ne0$ to degree at most $20|j|-1$.

Necessity follows from (2) and convergence of the series on $|l|\le L$. To prove sufficiency in $C^k([-L,L])$, each $K_\lambda(t l)$ for $t=1/r$ with $r$ in the support interval is a limit of integrals by shrinking a smooth bump to $r$. If a continuous linear functional kills the integrals, it thus kills these kernel functions on an open interval of $t$. Its value on $K_\lambda(t l)$ is analytic for $|t|<1/L$ by uniform convergence with $k$ derivatives on compact subdiscs. It vanishes identically, so it kills every monomial $l^n$ with $a_n\ne0$. By separation of a closed linear subspace this puts each of those monomials in the closure. Polynomial approximation in $C^k$ follows by approximating the highest derivative and integrating, and symmetrization keeps each parity. Formula (2) now gives exactly the listed spaces. Finally Fejér sums in $\sigma$ converge with all joint derivatives of order up to $k$ for a $C^k$ target, by uniform continuity on the compact cylinder. Approximate their finitely many coefficients and use conjugate pairs. This proves joint sufficiency on the cylinder, and joint necessity holds since projection on an angular coefficient and parity are continuous and the allowed bounded-degree spaces are closed.

## Whole exit response on the actual movie

Choose the orientation of the developed plane so increasing angle from the positive radius is the positive material angular direction. If the outgoing unit ruling at $(s,t)$ has angle $\beta(s,t)$ from that radius, the two tangent displacement components along the ruling and its positive quarter turn are
$$
        A=H(\sigma,l),\qquad
        B=\alpha^{-1}H_\sigma(\sigma,l)+r_1\cos\beta\,H_l(\sigma,l).   \tag{5}
$$
Indeed the second component is differentiation in the direction angle at fixed exit point by the straight-line derivative formula. The arguments $(\sigma,l)$ use the actual ruling, with no change of metric between times. The original thin flat collar can be taken so short that every governing line meets the entrance with a uniform margin $|l|\le L<r_0$: the transverse component of the ruling is bounded away from zero on the compact movie. For any target $H$ in the closure in $C^{k+3}$, use the approximations in that norm in (5). The material slope functions are smooth in angle and time, with the noncharacteristic coefficient bounded away from zero. Thus the two tangent components converge in $C^{k+2}$ over angle and time. The formulas for the normal component and three frame coordinates at the end of the preceding result use at most two more angle derivatives. This gives simultaneous $C^k$ convergence of all six response components, including for $k=0$ uniform convergence across every time.

There is a corresponding small actual deformation statement. First choose a **single** approximant with a given error tolerance. Its metric perturbation at sufficiently small strength gives the six actual changes divided by strength within twice the tolerance, by differentiability of the solution with respect to that coefficient on the compact movie. Time derivatives here follow also by the uniform majorant construction with the analytic incoming phase parameter. There is no asserted lower bound on that strength as the tolerance tends to zero.

Finally, for the change of cone angle keep the original central part of the [belt with two flat ends](./R940-the-tilted-moving-belt-passes-through-positive-curvature-to-two-prescribed-flat-ends.md). Inside the increasing flat end add to $f$ the term
$$
                  \eta (v-v_*)\chi(v)
$$
where $\chi$ is zero near and before the chosen station $v_*$, then smoothly becomes one before the new control collar. Fix those positive widths first. The change is $C^2$ small as $\eta\to0$. The remaining flat part has slope $\alpha=.95+\eta$, with $r=f/\alpha$ giving exactly the coordinates used above. Take $\eta$ arbitrarily small with this slope irrational. Uniform continuation with the modified curvature and the same central data applies, and the strict thickness and diameter bounds are open under these small smooth changes. The exterior splice and the old material and unmarked tests can be retained. All common metrics in this choice are fixed through time. In particular there is an actual flat end on a thick closed carrier with no nonzero-frequency restriction (4), while the isometric continuation of the rest of that carrier is still required.
