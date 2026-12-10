# R1596. An explicit thick closed mirror sphere with complete angular pole lines and a polynomially bounded complementary inverse

**Status: proved.** There are three specified closed, embedded material spheres with reach greater than one tenth their actual initial diameter. On each of these same spheres the regular homogeneous and forced infinitesimal bending problems separate into explicitly known equations at **every** angular integer $j\ge2$. The resonant integers are exactly $j=2+4m$, $m\ge0$, with alternating meridian parity. All other regular lines meet both waist coordinate axes at a uniformly positive angle. The forced complementary Green kernel below has a bound $150j$ on its entire half-line. This gives an infinite collection of genuine first fields and an explicit compatibility equation in each resonant sector. Nonlinear integrability and finite amplitude remain open.

## The physical sphere and its polar regularity

Let $b$ be the even solution of
$$
 b''=\tfrac14\operatorname{sech}^2x\, b,\qquad b(0)=1,\quad b'(0)=0 .
$$
For $L>0$ set $v=x/4$, $r=b(x)\operatorname{sech}v$, $z=4L\tanh v$, and take the surface $(r\cos q,r\sin q,z)$, $x\in\mathbb R$, $q\in\mathbb R/(2\pi\mathbb Z)$, with both limiting poles included. The radius is positive and the height is strictly increasing. The inverse-radius meridian coordinate of [R1585](R1585-bounded-unit-waist-response-of-two-regular-bending-modes.md) satisfies
$$
 d\tau=\frac{dz}{Lr^2}=\frac{dx}{b^2}.
$$
The short interval in $\tau$ at the pole represents a genuine flat point of this physical meridian.

On $x\ge0$, positivity and the Volterra equation give $1\le b(x)\le\cosh(x/2)$. The tangent-line inequality for the square root gives $\cosh(x/2)\le(3+\cosh x)/4$. Therefore
$$
 \tfrac14\tanh x\le b'(x)\le b'(+\infty)
 \le(3+\pi/2)/16<.29.
$$
Here $\int_0^\infty\operatorname{sech}x\,dx=\pi/2$ follows by substituting the exponential. Integrating the lower bound gives $b\ge1+\log(\cosh x)/4$. The equation now gives $b=cx+d+O((1+x)e^{-2x})$ with the first two differentiated bounds and $1/4\le c<.29$. Put $w=e^{-x/4}$. Then $r\asymp xw$, $r_x/r\to-1/4$ and $4L-z=O(w^2)$. Differentiation yields $z_r=O(r/x^2)$ and $z_{rr}=O(x^{-2})$. Thus in the polar horizontal Cartesian chart the height is twice continuously differentiable and its Hessian vanishes at the pole. Reflection gives the same result at the other pole.

## Whole-body diameter and reach

The meridian identities needed even at narrow transitions are
$$
 r_z=\frac{b'\cosh v-b\sinh v/4}{L},\qquad
 r_{zz}=\frac{b\cosh^3v}{L^2}
             \left(\frac{\operatorname{sech}^2x}{4}-\frac1{16}\right).
$$
The magnitudes of the principal curvatures are $|r_{zz}|/(1+r_z^2)^{3/2}$ and $1/(r\sqrt{1+r_z^2})$. The actual whole diameter is $2\max\sqrt{r^2+z^2}$ by central symmetry. As in the parallel-sphere argument of [R1586](R1586-a-closed-fourth-order-isometric-jet-and-a-macroscopic-cylindrical-bend.md), laterally signed normal offsets of size $<1/C$ are disjoint embedded monotone-height spheres whenever $C$ bounds both curvatures. The derivative of each meridian offset is a positive multiple of the original meridian tangent and its parallel radius stays positive. At a fixed nonpolar height its radius changes strictly monotonically with the offset. The pole heights supply the remaining endpoint comparison. Consequently the reach is at least $1/C$, including for these $C^2$ flat poles.

The [directed source](../scripts/r1596/solvable_sphere.py) covers $0\le x\le12$ by 12288 intervals at 96 bits. For a step of length $h$, monotonicity and $b'<.29$ enclose $b$ on the full step between the initial lower endpoint and its upper endpoint plus $.29h$. Multiplying by the positive endpoint range of $\operatorname{sech}^2x/4$ bounds $b''$ throughout. The two Taylor integral remainders then enclose the next values of $b,b'$. Absolute upper endpoints and a nonnegative lower endpoint for $|r_z|$ give the two curvature upper bounds without squaring a signed uncertain lower value. Each returned scalar is checked to be finite.

On the remaining ray $x\ge12$, $b\ge3.825$, $\tanh v\ge\tanh3$, and $b'\coth v<.292$. Hence $|r_z|\ge \sinh(v)(b/4-.292)/L$. The two curvature upper bounds there are
$$
 \frac{L b}{16\tanh^3(3)(b/4-.292)^3},\qquad
 \frac{L}{b\tanh(3)(b/4-.292)} .
$$
Both decrease for $b\ge3.825$ and are below $.35$ for $L\le.40$. The majorant $(1+.29x)/\cosh(x/4)$ for the radius decreases on $x\ge12$ and starts below $.447$. This covers the complete exterior and both poles. The following are strict, rounded outwards.

| $L$ | Whole diameter upper | Curvature upper | Upper for $CD$ |
|---:|---:|---:|---:|
| $.35$ | $3.28851$ | $2.94057$ | $9.67004$ |
| $.38$ | $3.44410$ | $2.65690$ | $9.15055$ |
| $.40$ | $3.55487$ | $2.50290$ | $8.89744$ |

The [nine-scale computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48542561751) produced sphere.json with SHA-256 76d08d2821324fc8bc8c0ae6a8d3d02ecb47be757b88c7dd90a5982da620cc3c. The remaining tested scales $.23,.25,.27,.29,.31,.33$ returned upper products $15.220,13.638,12.420,11.471,10.725,10.136$, respectively. These upper bounds do not decide tenth reach for those six scales.

## Both regular poles in every integer mode

In R1585 notation let $g=1/r$ and $Q=-g_{\tau\tau}/g$. For angular integer $j\ge2$ an actual separated infinitesimal bend has horizontal coefficients $A\cos(jq),-(A/j)\sin(jq)$ in the rotating frame and vertical coefficient $f\cos(jq)$. With $A=rh/(j^2-1)$,
$$
 h_{\tau\tau}+j^2Qh=0,\qquad
 j^2f=-r A_z-(j^2-1)r_z A .
$$
The three strain equations also give $f_z=-r_z A_z$. Angular translation gives the sine companion. For any $h$ put $Y=bh$. Direct differentiation using $d\tau=dx/b^2$ gives $Y''=(b''/b)Y+h_{\tau\tau}/b^3$. For $h=g$ one has $Y=\cosh(x/4)$. It follows that $Q/b^4=\operatorname{sech}^2x/4-1/16$ and the angular equation becomes
$$
 Y''+\left(\frac{j^2-1}{4}\operatorname{sech}^2x-\frac{j^2}{16}\right)Y=0,\qquad
 A=\frac{Y\operatorname{sech}(x/4)}{j^2-1}.
$$
Write $\nu=(j-1)/2,\ \mu=j/4$. With $s=\tanh x$ this is the associated Legendre equation. Its decaying right-pole line is the Ferrers solution $V_j(x)=\mathsf P_\nu^{-\mu}(\tanh x)$. Its hypergeometric representation gives $V_j=e^{-\mu x}(1+O(e^{-2x}))/\Gamma(1+\mu)$, with derivatives. An independent solution grows like $e^{\mu x}$ by reduction of order and makes $A$ unbounded at the pole. In the regular solution $A=O(w^{j+1})$, $f=O(xw^j)$. For $a=0,1,2$, the radial derivatives of order $a$ are respectively $O(r^{j+1-a}/x^{j+1})$, $O(r^{j-a}/x^{j-1})$. This follows from the differentiated expansions and $(d/dr)=(1/r_x)d/dx$. Cartesian differentiation includes the same powers of $1/r$ for the fixed angular harmonics $j,j\pm1$. In particular the height Hessian tends to zero even at $j=2$. These fields are $C^2$ at each regular pole.

The two waist values are classical Ferrers formulas,
$$
 V_j(0)=\frac{2^{-\mu}\sqrt\pi}{\Gamma((1-\nu+\mu)/2)\Gamma(1+(\nu+\mu)/2)},\qquad
 V_j'(0)=\frac{-2^{1-\mu}\sqrt\pi}{\Gamma((-\nu+\mu)/2)\Gamma((1+\nu+\mu)/2)} .
$$
See [NIST DLMF 14.5.1–2](https://dlmf.nist.gov/14.5#i) and [the Ferrers hypergeometric representation](https://dlmf.nist.gov/14.3#i). Reflection of the meridian implies that the regular line extends at both poles precisely when one of these two quantities vanishes. Indeed the reflected profile spans the opposite regular line, so proportionality at the origin is equivalent to a coordinate-axis Cauchy vector. Thus $j=2+4m$. For even $m$, $V_j'(0)=0$, and for odd $m$, $V_j(0)=0$. In particular $V_2$ is proportional to $\sqrt{\operatorname{sech}x}$. The resulting infinitely many angular fields are nonrigid and linearly independent by their angular harmonics and the nonzero separated amplitudes.

For the remaining integers put $d=(j-2)/4$, $U=j/8+1/4$, $W=3j/8+1/4$. Reflection of the gamma function gives
$$
 \frac{V_j'(0)}{j V_j(0)}
 =\frac{2}{j}\tan(\pi d/2)
 \frac{\Gamma(U+1/2)}{\Gamma(U)}
 \frac{\Gamma(W+1/2)}{\Gamma(W)} .
$$
Logarithmic convexity and the gamma recurrence give
$x/\sqrt{x+1/2}\le\Gamma(x+1/2)/\Gamma(x)\le\sqrt{x}$ for $x>0$. Since $U,W\ge1/2$, the factor multiplying the tangent is between $\sqrt3/8$ and $1/\sqrt2$. The nonzero finite tangents at these residue classes have magnitudes between $\sqrt2-1$ and $\sqrt2+1$. This is a uniform angular transversality estimate for both symmetry boundary conditions.

## A bound for the complete half-line complementary inverse

Let $q_j=(1-j^{-2})\operatorname{sech}^2x/4-1/16$. Normalize the right regular line $v_j$ by $v_j(0)^2+(v_j'(0)/j)^2=1$. For the left boundary choose $u(0)=1,u'(0)=0$ or $u(0)=0,u'(0)=j$ as appropriate. In a transverse sector the preceding estimates give $|W(u,v_j)|\ge j/20$. This also holds at a coordinate-axis resonance if the opposite boundary is used. On the allowed segment $[0,x_*]$ up to the unique zero $x_*<2$ of $q_j$, the energy $y'^2+j^2 q_jy^2$ decreases because $q_j'\le0$. For both solutions it starts at most $j^2$, so $|y'|\le j$, $|y|\le1+2j$. On $[x_*,\infty)$ the decaying line has one sign and decreasing magnitude, by $v_j''=j^2|q_j|v_j$ and its positive decaying asymptotic up to a constant sign. Since $-q_j\ge1/25$ on $x\ge3$, comparison with the decaying exponential gives $|v_j(y)/v_j(x)|\le e^{-j(y-x)/5}$ for $y\ge x\ge3$. For instance compare $v_j$ to the exponential with the same value at $x$ and apply the one-dimensional maximum principle with zero limit at infinity.

The Green kernel, up to the Wronskian sign convention, is $u(\min(x,y))v_j(\max(x,y))/W$. If $x\le y$ and $x\le x_*$ the preceding bounds apply directly. For $x_*\le x\le y$, reduction of order expresses $u(x)/v_j(x)$ as its initial ratio at $x_*$ plus a signed $W\int_{x_*}^x v_j(s)^{-2}\,ds$. The absolute kernel contribution of the initial ratio is bounded by $20(1+2j)^2/j$. The integral term through $s=3$ is bounded by $3$ since $|v_j(x)v_j(y)/v_j(s)^2|\le1$ there. After $3$ the exponential comparison bounds it by $5/(2j)$. Both portions apply also when $x$ lies before $3$, by cutting the integral at its actual endpoint. Consequently $|G_j|\le150j$ throughout for all $j\ge2$. Integration of $G''=-j^2q_jG$ over a length $1/j$ interval, allowing the unit jump in the first derivative at the source, gives $|\partial_xG_j|\le 400 j^2$ for either one-sided derivative. These constants give polynomial rather than exponentially growing bounds on this completed physical meridian.

For a smooth compactly supported meridian forcing $f_j$, $Y(x)=\int G_j(x,y) f_j(y)\,dy$ satisfies $\|Y\|_\infty\le150j\|f_j\|_1$, $\|Y'\|_\infty\le400j^2\|f_j\|_1$, the chosen left boundary, and the regular homogeneous condition beyond the support. At a resonant parity choose the opposite left boundary for this construction. The Wronskian identity at $0,\infty$ then gives the originally required left boundary exactly when $\int_0^\infty v_j f_j=0$. This fixes one representative by suppressing its original homogeneous coefficient. The same kernel bounds apply to integrable sources as scalar bounds; physical pole regularity must also be checked for a noncompactly supported nonlinear source. Together the two parities account for the entire sphere. This is an explicit complement to the infinite resonant family, not an inverse for its unpaid nonlinear scalar compatibility conditions.

## The quadratic-time flat-pole condition for the primary mode

The flat pole puts a genuine additional restriction on this first explicitly solvable example. There is no exact fixed-metric curve twice differentiable in time as a map into spatial $C^2$ embeddings through this reference with first velocity the nonzero primary $j=2$ field (or any of its angular translates and an ambient rigid velocity). This concerns the prescribed primary starting velocity. The other angular modes and general strongly $C^2$-continuous movies are outside this assertion.

Use the top graph, upward normal, and the fixed horizontal material Cartesian axes. Let $c=\lim b'(x)>0$. Normalize the primary $Y=(\operatorname{sech}x)^{1/2}$, $A=Y\operatorname{sech}(x/4)/3$. With $w=e^{-x/4}$ the expansions with two radial derivatives above give
$$
 r\sim2cxw,\quad z-4L\sim-8Lw^2,\quad
 A\sim (2\sqrt2/3)w^3,\quad f\sim(c\sqrt2/(8L))xw^2 .
$$
In particular the height functions of the initial graph and the primary variation have leading terms $-2Lr^2/(c^2x^2)$ and $\sqrt2 (X^2-Y^2)/(32Lcx)$, with $X,Y$ the horizontal material coordinates. Differentiating uses $r\partial_r x=-4+O(1/x)$. The initial slope is $O(r/x^2)$ and the horizontal variation is $O(r^3/x^3)$ with the corresponding differentiated bounds. Its contribution to the normal variation of the second form is of lower order. Thus in a fixed oriented, asymptotically Cartesian orthonormal material frame,
$$
 II_0=x^{-2}\big[-(4L/c^2)I+o(1)\big],\qquad
 II_1=x^{-1}\big[(\sqrt2/(16Lc))\operatorname{diag}(1,-1)+o(1)\big].
$$
Both tensors vanish at the pole. A putative exact curve has $II_t=II_0+tII_1+t^2 II_2+o(t^2)$ in spatial $C^0$. Gauss away from the pole gives $\operatorname{cof}(II_0):II_2+\det II_1=0$. Multiply by $x^2$ and pass to the pole to see that $\operatorname{tr}II_2(p)$ is nonzero.

The trace-free part of $II_2(p)$ is zero. Rotate the bending curve by a quarter material turn and the compensating ambient rotation fixing the base. Its first field changes sign. The two quadratic metric sources consequently coincide, and the difference of their second position coefficients is a true global infinitesimal bend. Their second shape difference is its linearized second form, since the terms quadratic in the first velocity also coincide. The only part of a tensor at the pole transforming by minus one under this quarter turn is its trace-free two-component part; angular projection onto frequency two preserves $C^2$ regularity and commutes with linearization. All global frequency-two first bends were classified above and their linearized second forms at the pole vanish. It follows that the second tensor at the pole is quarter-turn invariant and hence scalar. Its trace is nonzero, so its determinant is nonzero. At that pole, however, $K=0$ for the fixed metric and both lower shape coefficients vanish. Dividing $\det II_t(p)=0$ by $t^4$ gives $\det II_2(p)=0$, a contradiction. Time differentiability beyond second order has not been used.
