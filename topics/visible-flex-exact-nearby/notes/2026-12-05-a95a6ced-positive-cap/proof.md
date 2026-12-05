# A physical-potential comparison with an exact nonumbilic polar cap

Continue the positive-disk conventions and the actual existence class of [R399](../../results/R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). Inward meridian arclength is $y$, $v=a_y$, $b=v/a$, and $r=L-y$ is distance to the regular pole. The outward mixed tensor entry is $-q_\theta/a^2$.

## The comparison and its rim derivative

On an annular region of positive curvature take a differentiable approximation $\hat q$ and set
$$
 A=\hat q_y/a,\qquad B=\hat q_\theta/a^2,\qquad C=(K+B^2)/A .
$$
Suppose $A>0$. For a radial weight $W$, put $f_y=aW$, and for $t=\pm1$ write $A_t=A+tW>0$. The exact scalar residual from R399 satisfies
$$
 \begin{split}
 F[\hat q+t f]-F[\hat q]
  &=t\left\{-\partial_y\left(\frac{a C W}{A+tW}\right)-a'W\right\},\\
 A_t^2 F[\hat q+t f]
  &=a' A_t(K+B^2)+a A_t(K'+2B B_y)\\
  &\qquad -a(K+B^2)(A_y+tW')-A_t^2(B_\theta+a'A_t).
 \end{split}
$$
These are identities of the supplied trial. Substitution of $aC_t=a(K+B^2)/A_t$ proves both formulas. The second identity tests the full residual without division by a small principal entry.

Suppose the actual disk exists as in R399, the trial has its entire boundary primitive $Q$, $f=0$ on the rim, and these two trials extend to global upper and lower comparisons. Then $\hat q-f\le q\le\hat q+f$ in the normalization with rim value $Q$. At the rim their angular derivatives all agree. The inward derivatives and the Gauss equation give the complete pointwise output enclosure
$$
 \frac{K+B^2}{A+W}\ \le\ C_{\rm actual}\ \le\ \frac{K+B^2}{A-W}.
$$
This applies on a genuine strict cut. To pass pointwise to a simple root one must additionally control the estimates as the cut decreases, including on the zero mixed-curvature axes.

For a numerical design with local residual forcing, the linear response of the first displayed identity is $-(lZ)'-bZ$, with $l=C/A$ and $Z=aW$. Its backward integration can account for the size and radial support of the trial residual. Only the signed nonlinear test itself proves the comparison. The elliptic sign is $F[H_+]\ge0$ for the upper function and $F[H_-]\le0$ for the lower.

## Exact constant-curvature disks with a prescribed positive polar shape

On the spherical tail $K=R^{-2}$ of R395 and for $k>0$ set
$$
 q_k(r,\theta)=\frac Rk\left[
 \cos(r/R)\sqrt{\frac{1-k^2\sin^2(r/R)\sin^2\theta}
                      {1-\sin^2(r/R)\sin^2\theta}}-1\right].       \tag{1}
$$
It is a smooth genuine positive-disk potential as long as $r<\pi R/2$ and $k\sin(r/R)<1$. Its normalizations are $q_k(0)=0$ and polar principal entries $1/(kR),\,k/R$ in the two reflection axes. Varying $k$ realizes any positive symmetric polar shape of determinant $R^{-2}$ after choosing the axes.

To prove (1), take the local surface of revolution with meridian arclength $s$ about its equator, radius $g(s)=kR\cos(s/R)$ and axial derivative $\sqrt{1-g_s^2}$. Its first form is $ds^2+g^2d\phi^2$, and its circular and meridional positive curvatures are $C_e=\sqrt{1-g_s^2}/g$ and $A_e=R^{-2}/C_e$. The metric is intrinsically spherical by longitude $\lambda=k\phi$ and latitude $s/R$. Take the center on the equator at $\lambda=0$ and $h=R^2\cos(r/R)$. Then $h=R^2\cos(s/R)\cos\lambda$, $h_y=a$, and angular integration of $dq=II(\nabla h,\cdot)$ gives $q+C_{\rm add}=(R/k)\sqrt{1-k^2\sin^2(s/R)}\cos\lambda$. Its $s$ derivative is $A_e h_s$, fixing the same constant choice. The geodesic-polar identities
$$
 \sin(s/R)=\sin(r/R)\sin\theta,\qquad
 \cos\lambda=\cos(r/R)/\cos(s/R)
$$
give (1). The local surface has a positive embedded graph at its center. The chart remains nonsingular on the asserted disk, so the tensor and its primitive are smooth there.

This gives an exact polar completion for trial inequalities without imposing any finite optical-end condition on the unknown disk. For example, take an upper annular trial $H$ with $F[H]>0$ and overlapping circles $y_1<y_2$ inside the actual constant-curvature disk. If
$$
 \max_\theta(H-q_k)(y_1,\theta)< \min_\theta(H-q_k)(y_2,\theta),
$$
choose a constant $c$ between the two numbers. Use $H$ toward the rim, $q_k+c$ toward the pole, and their minimum on the overlap. The strict crossing makes this continuous and selects each indicated branch near its end. Each branch is a supersolution. A lower comparison uses the reversed strict crossing and the maximum. The maximum principle applies across the joining set: at a negative minimum of the upper comparison minus $q$, any branch attaining the minimum is itself at a local minimum relative to $q$. The strictly signed annular branch excludes this; on the polar branch the strong comparison principle for two genuine potentials implies equality up to a constant throughout the polar disk under comparison, and the strict crossing excludes a global negative minimum there. The lower case uses the opposite inequalities.

## Root collar in characteristic coordinates

A variable prescribed circular row avoids division by $K$ at a zero of $Q'$. For any smooth positive $P(y,\theta)$, construct $H$ by the Hamilton--Jacobi equation
$$
 H_y=f(y,\theta,H_\theta),\qquad
 f(y,\theta,p)=\frac{a^2K+p^2/a^2}{P(y,\theta)},\qquad H(\epsilon)=Q .
$$
For labels $\xi$ the equations are $\theta'=-f_p,\ p'=f_\theta$, with $\theta(\epsilon)=\xi,\ p(\epsilon)=Q'(\xi)$. Along them $H'=f-pf_p$. The label derivatives $j=\theta_\xi,\ w=p_\xi$ satisfy $j'=-f_{p\theta}j-f_{pp}w,\ w'=f_{\theta\theta}j+f_{\theta p}w$ with initial $(1,Q'')$. While $j>0$ this gives an entire single-valued potential and
$$
 F[H]=P_y-w/(j a^2)-bf.
$$
After checking strict signs and overlaps with the inner comparisons, rim differentiation bounds its actual $aC$ directly by the two selected $P(\epsilon,\theta)$ values. For a conclusion on the limiting root one needs uniform signed checks and uniform overlaps as $\epsilon\downarrow0$. All these tests concern true functions on continuous cells. The frozen 48-mode polynomial represents an exact example of a boundary datum for R399; it does not stand for the full negative trace.

## Fixed input, finite trial, and metric enclosure

The [constructor](design.mjs) uses the exact 48 signed decimals of R399. It prescribes $Q=a_*^2\sum b_n\cos(n\theta)/n$ at the specified strict cut near $y=.01649258$. Its binary64 output selects real numbers exactly equal to the corresponding dyadic values. The jobs compare the digest of their entire common input. The residual proof does not use an estimated collocation convergence rate.

The specified cut is within the actual existence range. For $0\le y\le .0166$ the initial state, concavity, and the R395 profile give $1.14<a<1.16$, $0<a_y<.568$, and $K<.13$: the initial polynomial is below $.114$ and its blending cutoff is below $10(.010000000001)^3$ throughout. Removing this interval from the first R399 upper gain may cost at most $.0166(1.16)^2(.13)/.215<.014$, leaving more than $.24$. The lower comparison loses at most $.0166(1.16)^2(.13)/.82<.004$. Both clocks decrease. The resulting circular bounds give $C>.215/1.16$, $C<4/1.14$ and $A\le(.13+.25^2/1.14^4)/C$, so $A+C<4.5$. R399's cofactor and continuation arguments therefore apply at this cut.

The unique R395 shooting amplitude belongs to $(3.366704016,3.366704017)$. In the whole original amplitude interval the [checker](validate.cjs) integrates $f=\partial_A a$, $f''=-K f-(\partial_A K)a$, $f(0)=f'(0)=0$. The R395 arithmetic encloses the two endpoint states and their parameter hull in 21186 steps of $1/20000$. For $f,f'$ enlarge the previous endpoint intervals by $5\Delta,15\Delta$ on the entire cell, verify these velocity bounds, then integrate the enclosed right sides. The difference of the affine profile evaluated at one and zero encloses $\partial_A K$. At the start of the spherical tail $2(a_y f'+.025af)$ is between $.78188$ and $.78665$. The energy at $3.366704014$ is at most $.99999999838006$, and the energy at $3.366704019$ is at least $1.00000000169381$. Shifting the two endpoints inwards by $2\cdot10^{-9}$ using the derivative upper bound preserves the opposite signs. Strict increase on the full original box identifies its least root.

Write $\hat q=q_0(y)+a^2U(y,\theta)$ with $q_0'=aA_0$. Each cosine coefficient of $U$ is the quintic Hermite polynomial in physical $y$ through its selected value and first two derivatives at both nodes. $A_0$ uses cubics through node values and first derivatives. The exact first-node coefficient equals $a_*^2 b_n/(a_\epsilon^2 n)$, and is zero above the prescribed boundary degree. The weight is affine between its own consecutive nodes. All its segments are split at any internal Hermite knot. These fields give
$$
 A=A_0+2a_yU+aU_y,\quad A_y=A_0'-2aKU+3a_yU_y+aU_{yy},\quad
 B=U_\theta,\quad B_y=U_{y\theta},\quad B_\theta=U_{\theta\theta}.
$$
Both closed cells adjacent to a jump of $W'$ are tested. Their potentials are $C^1$ across the jump. At an interior contact, the signed second variation on each adjoining half-plane has the requisite sign. Each one-sided quadratic form is even in its direction, giving the same semidefinite contact test at the join.

## Continuous residual arithmetic

On each radial cell use $t\in[-1,1]$ and $z=e^{2i\theta}$. The nominal real Laurent and ordinary polynomial coefficients are multiples of $2^{-82}$, with an absolute remainder on the full double domain. For every product the checker propagates $\|p\|_1e_q+\|q\|_1e_p+e_pe_q$ and one final rounding unit per output coefficient. Dense convolution uses signed 256-bit Kronecker slots, angular stride equal to the full output support, and a checked integer coefficient norm product below $2^{255}$. Odd fields are stored as $iB,iB_y$, giving the minus sign in their real products. For $p=K+B^2$ the four coefficients of $\Psi_s=(A+sW)^2F[\hat q+sf]$ are
$$
 D_0=A(a_y p+a p_y)-a p A_y-A^2(B_\theta+a_yA),\quad
 D_1=W(a_y p+a p_y)-a p W'-WA(2B_\theta+3a_yA),
$$
$$
 D_2=-W^2(B_\theta+3a_yA),\qquad D_3=-a_yW^3 .
$$
The two polynomials to be proved positive are $D_1+D_3\pm(D_0+D_2)$.

The outward R395 metric table uses the refined amplitude. Every tenth integration endpoint is an anchor. Taylor expansions for $a,a_y$ enclose their last needed derivatives on the hull of the anchor and the cell. For $K$ the actual profile gives a second-order enclosure. For $K_y$ expand the unmollified profile using an interval of $K'''$ on the whole cell, including both sides of any quintic join. The intervals used for the constant and linear coefficients contain the unmodified $K'(y_c),K''(y_c)$ as well as the mollified values: the expanded cutoff interval contains zero displacement, and its first two derivative enclosures contain the original quintic derivatives there. Select the unmodified centered coefficients in this Taylor formula. The retained interval radii accommodate that selection. Then add $10^{-8}$ once for the value of the mollified derivative at the evaluation point. Each normalized cutoff changes by at most $1.875\cdot10^{-12}$ and its derivative by at most $6\cdot10^{-12}$ divided by its physical width. Both widths exceed $.15$. In the possible leading-cutoff difference the polynomial is below $1.78$ with derivative below $17$. The Gaussian has magnitude below $3.367$ and derivative below $23$, and the tail cutoff has derivative below $13$. The product rule gives a total error less than $10^{-8}$. The constant tail is exact.

Subtract the summed norm of all positive radial powers and the propagated remainder. On the remaining angular polynomial use 512 closed intervals on $[0,\pi/2]$. At the nearest node the value and first two derivatives are evaluated, with third derivative bounded by the coefficient sum weighted by $(2j)^3$. Machin's alternating arctangent formula encloses $\pi$; 25 sine and cosine terms on $[0,\pi/2]$ leave error below $10^{-43}$. Binary64 enters the conservative norm bounds and last trigonometric comparisons. The trigonometric table entries have error below $10^{-14}$. In angular sums of at most 289 terms the usual $\gamma_n=n2^{-52}/(1-n2^{-52})$ bound gives error below $10^{-12}$ times the coefficient norm, also for the differentiated sums after their mesh-width factors. The algorithm subtracts $2\cdot10^{-11}(1+\|p_0\|_1)$ there. Fewer than 20000 coefficients enter each radial-tail sum, which has $2\cdot10^{-11}$ relative padding. Integer norm conversions carry $10^{-13}$ relative padding. Adaptive radial subdivision changes no trial field.

## Polar join and completed full-circle enclosure

Use (1) with the selected binary64 value of $k=.8807720247$, $R=\sqrt{40}$, and $x=a^2/40$. The two binomial functions of $x\sin^2\theta$ and $k^2x\sin^2\theta$ have degree-seven approximants. Their coefficient magnitudes are at most one and their input magnitudes are bounded by $.011$, so each remaining tail is less than $2\cdot10^{-15}$. Integrating $aA_0$ and the signed $aW$ between circular cuts accounts for the change in potential mean. Weight indices 526 and 946 select the complete circles, near $y=1.18069$ and $y=1.49961$. A native outward check gave an upper crossing greater than $.00004900$ and a lower crossing less than $-.00004881$. All six interval shards subsequently passed on the same trial.

On the entire actual rim the verified inequality $.0036 A(A-W)-W(K+B^2)>0$ on the whole rim gives $\|C_{\rm actual}-(K+B^2)/A\|_\infty<.0036$. The two axis enclosures use $B=0$ and $A\pm W$. This gives a pointwise enclosure of the actual entire circular row on that strict cut for R399's specified exact polynomial boundary input. It does not prescribe the actual negative trace of the finite-amplitude waist or establish the limiting seam equality.


The verified strict cut is at $y\simeq.01649258$. The lower bound for $A-W$ exceeds $.11968545$. The numerator in the $.0036$ test has lower bound $.00000559363$. Outward rounding of the axis entries gives
$$
 .59425642243685528<C(0)<.59654407583719844,qquad
 .79925051008295085<C(\pi/2)<.80339418244935035 .
$$

The [completed reference and six annular jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/47464655392) used commit `a3be7c395429f25c8caf8a49c7acb08af6b948c5`. Every job regenerated trial SHA256 `7ea2f27e7605b028157959ae4af681cb9d3bd441ca9d82204880fe4f673c6ccf`. The design and interval checker SHA256 were respectively `c5c089ad968997ac9bfa80e4082f1b234747128fd79aae4ba762e928e21416fb` and `86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914`. Reference job 145498346517 produced stdout SHA256 `b501a04050138c2feca162663c5ca9322003899ced3c18b014c5bdcc89ef37c8`. The six residue classes cover all 946 base cells. The 31 adaptive bisections gave 977 certified closed leaf cells.

| Residue mod 6 | Job | Certified leaves | Bisections | Minimum logged signed margin (approx.) | Stdout SHA256 |
|---|---:|---:|---:|---:|---|
| 0 | 145498701361 | 165 | 7 | 1.989647e-5 | `f2f04b7505ed78342ae8ed67dac60aec19e7ce8966d5bfd3784f70b0b74403a2` |
| 1 | 145498701358 | 161 | 3 | 4.161275e-6 | `54752796fa91b7939f732c4303b49b9cc52b3f79d5bc0876c92d36c447aaa73b` |
| 2 | 145498701360 | 163 | 5 | 1.989685e-5 | `65623be3c9662e9a82c42ef7920d8d24ebf3884cad9648a3c9ba3906b0e4b2ff` |
| 3 | 145498701373 | 164 | 6 | 1.989626e-5 | `19cd04cd629cb8e8d0e08fe14adf2da686077ac67e8dee8a2ddaa68dd31b89dc` |
| 4 | 145498701336 | 161 | 4 | 1.989760e-5 | `28104620d76386c09c22bc477d641e0334e61678a809698ea15c74b8a5058800` |
| 5 | 145498701409 | 163 | 6 | 1.989705e-5 | `92805e65e4990f5068565ad6763e0a22b4f3e3d5bea2690d3c92cd686e540c39` |

Both signed residual inequalities therefore hold on the continuous full annulus, and the two polar crossings close both comparisons all the way to the regular pole. This completes the claimed full-circle enclosure for the exact polynomial boundary data.
