# A whole normal field with the measured waist, a shallow spherical rim, and both registered spatial meridians

**Scope.** This constructs a normal field and a compatible tangent frame, with the stated sampled-axis positions and endpoint jets. The integral $\int N_z\,dA_g$ below uses the fixed intrinsic area measure. Until the full torsion equation vanishes it is not the area projection of an isometric full position. For the finite analytic round-ended clocks, [R927 applied backwards](R938-reversing-the-full-circular-Cauchy-data-excludes-the-shallow-round-ended-clock.md) rules out that torsion-free completion with the noncircular incoming waist.

This construction extends [the six physical meridians](R938-one-shallow-spherical-receiver-clock-tests-six-registered-hairpin-meridians-and-their-three-projected-moments.md) at a fixed phase, even before their two terminal position equations have been solved. It uses the complete nonlinear angular trace of the moving waist. It gives a genuine periodic Gaussian normal and parallel frame. Two scalar position equations per mirror, one explicit area adjustment, and the remaining whole-annulus torsion are distinguished below. The estimates are conditional on the particular positive metric and incoming fields chosen; no successful numerical fit is assumed.

Write $s$ for unit meridian arclength, $0\le s\le S_*$, $v=-p'=\sin\beta$, $p>0$, and suppose $|v|<1$. Let $i=0,1$ denote the physical meridians at the two mirror longitudes $0,\pi/2$. Their prescribed smooth headings satisfy $|\theta_i|<\pi/2$, $\theta_i'=g_i\beta'$, $g_i>0$, and the true initial and terminal data of the preceding construction. Put
$
 Y_i=\sin\theta_i,\qquad j_i=g_i\cos\theta_i/\cos\beta.
$
Then $Y_i'=v'j_i$, $j_i>0$, $Y_i(0)=0$, $Y_i(S_*)=v_*$, $j_i(S_*)=1$. At the waist the complete smooth even inverse density $j_w=du/d\alpha>0$ has $\langle j_w\rangle=1$ and $j_w(\alpha_i)=j_i(0)$. All angular functions below are even about both mirrors and $\pi$-periodic; brackets denote normalized angular average.

## A positive whole-angle extension with true data at both ends

Choose two nonnegative smooth angular cutoffs $c_i$ equal to one on a neighborhood of their respective mirror and disjointly supported. Put $c_o=1-c_0-c_1$ and $\mu_i=\langle c_i\rangle$. The two positive numbers $\mu_i$ may both be made arbitrarily small. Set
$
 j_o=\frac{1-\mu_0j_0-\mu_1j_1}{1-\mu_0-\mu_1},\qquad
 Y_o=\frac{v-\mu_0Y_0-\mu_1Y_1}{1-\mu_0-\mu_1}.
$
Compactness gives finite upper bounds for the $j_i$ and a positive gap between each of $|v|,|Y_i|$ and $1$. Choose the two cutoffs so $j_o>0$ and $|Y_o|<1$ throughout. The fields
$
  j^*=\textstyle\sum_{i=0,1,o} c_i j_i,\qquad
  Y^*=\textstyle\sum_{i=0,1,o} c_i Y_i
$
satisfy $j^*>0,\ |Y^*|<1,\ \langle j^*\rangle=1,\ \langle Y^*\rangle=v,\ Y^*_s=v'j^*$. On both mirrors they are the prescribed functions. At $S_*$ they equal the constant fields $1$ and $v_*$. Here $Y_o'=v'j_o$ follows directly from the displayed formula.

Now $d=j_w-j^*(0,\cdot)$ has zero mean and vanishes at both mirrors. Take a cutoff $k_0(s)\in[0,1]$ equal to one near zero, supported in $[0,\delta]$. Since $v_*>0$, choose a smooth bump $b_0$ compactly supported in an interior interval where $v'>0$, with $\int v'b_0=1$. Set $k=k_0-b_0\int v'k_0$ and $F(s)=\int_0^s v' k$. Then
$
      j=j^*+kd,\qquad Y=Y^*+Fd .
$
Both means, both mirror values and $Y_s=v'j$ survive; $F(S_*)=k(S_*)=0$. On the initial support, $j$ differs uniformly from the convex combination $(1-k_0)j^*(0)+k_0j_w$ by $o(1)$. Outside it the correction is bounded by $\|d\|_\infty\|b_0\|_\infty\int_0^\delta |v'|$. Similarly $\|Fd\|_\infty$ tends to zero, using the fixed norm $\int |v'b_0|$. Thus one fixed sufficiently small $\delta>0$ preserves the strict full-angle regularity. This construction uses the whole true function $j_w$, whatever the size of its angular derivatives. It gives $j(0)=j_w$, $Y(0)=0$ on the complete waist. If the given scalar fields have the zero first gain jets used at the ends, then $j_s=0$ there as well. All choices can be made uniformly on a compact family of phases **if** the supplied meridians and margins depend smoothly and uniformly on that family.

Let $A$ be the odd periodic primitive of $j-1$ and $P$ the odd primitive of $Y-v$. They satisfy $P_s=v'A$, and $A(S_*)=P(S_*)=0$. With $u=\alpha+A,\ r=\sqrt{1-Y^2},\ \phi=vA-P$, use
$
 N=(r\cos\alpha,r\sin\alpha,Y),\qquad
 {\cal L}=r\cos\phi+(Y_\alpha/r)\sin\phi,\qquad
 {\cal M}=-r\sin\phi+(Y_\alpha/r)\cos\phi .
$
The [parallel-frame construction](R938-a-broad-fixed-polar-receiver-pays-all-projected-moments-of-the-moving-closed-hairpin.md) yields the actual equality $N^*\omega=K\,dA$, and a registered tangent-plane isometry $\mathcal E$ equal at the ends to the waist and spherical frames. Here $\mathcal E$ is a one-form taking values in world vectors. Its trace-divergence identity gives $\int(\operatorname{tr}(\mathcal E^{-1}dN))N\,dA=2\pi R e_z$ on the upper cylinder, annulus and disk together. Independently, $\int KN\,dA=\pi e_z$ follows by integrating $Y Y_s$ from 0 to 1, including the true disk. The horizontal integrals vanish by the half-turn. These two vector identities do not require zero torsion, or require that the actual trace average equal the auxiliary pointwise choice made in the scalar design.

## The true integrated position on the mirrors, including the terminal angular second derivative

At fixed original $u$ define one periodic world position $X$ by integrating the registered radial unit frame vector $f=\mathcal E(\partial_s)$ from the true waist cylinder. Its complete angular discrepancy is
$
   (pe-X_u)_s=\frac{\mathcal T}{j}N,\qquad
 \mathcal T=p{\cal L}A_s-pj^2v'\sin\phi/r+{\cal M},
 \quad e=\mathcal E(p^{-1}\partial_u).
$
At a mirror $A=P=\phi=Y_\alpha=0$, so $\mathcal T=0$. The registered $f$ there equals $-\sin\theta_i\,e_r+\cos\theta_i\,e_z$. The positions, both first derivatives, $X_{ss}$ and $X_{su}$ of this same $X$ on each mirror are therefore exactly the meridian data. Equality of $X_{uu}$ needs one more derivative of the compatibility equation. Fixed-$u$ angular differentiation gives at a mirror
$
 (pe-X_u)_u(S_*)=\int_0^{S_*}\mathcal T_\alpha N/j_i^2\,ds,\qquad
 r\,\mathcal T_\alpha=p r^2(j_i)'-(v j_i-Y_i)(r^2+p j_i^2v')+Y_{\alpha\alpha}.       \tag{1}
$
In particular a genuinely torsion-free field would have to realize the corresponding $Y_{\alpha\alpha}$ all along each mirror. The following correction only claims the two terminal vector equations.

At mirror $i$ take a smooth even periodic $w_i$ with $w_i=w'_i=0,\ w_i''=1$ there, identically zero near the other mirror, and $\langle w_i\rangle=0$. Such functions can have arbitrarily small sup norm: multiply $(\alpha-\alpha_i)^2/2$ by a bump of angular width $\epsilon$, reflect periodically, and subtract its $O(\epsilon^3)$ mean times a fixed integral-one bump away from both mirrors. For a smooth $b(s)$ compactly supported where $v'\ne0$, add
$
                 \delta Y=b\,w_i,\qquad \delta j=(b'/v')\,w_i
$
with the quotient extended as zero outside the support. No end, mirror heading or angular mean changes. In (1) the change of the terminal vector is **exactly** $\int bN/(rj_i^2)\,ds$ in the radial plane of that mirror; at the other mirror it is zero. Pick two nonnegative radial bumps on intervals with $v'\ne0$ on which the normal directions are disjoint subintervals of a single open semicircle. They give two independent column vectors. Such intervals exist: $\theta_i$ rises continuously from 0 to $\beta_*>0$, one can choose two distinct regular values strictly between them with their increasing crossings, and $\theta_i'=g_i\beta'$ ensures $v'\ne0$ around each crossing. The determinant is an integral of the sine of their ordered angle difference times positive weights. A $2$ by $2$ linear solve cancels the old terminal vector at each mirror. The required radial coefficients depend only on the old vector and the four chosen radial bumps, not on the angular widths. Choose the latter after the solves so $j>0$ and $|Y|<1$ survive. The two complete mirror meridians still have their assigned positions and first derivatives, and all four rim tips now have exactly the registered angular second derivative of the target *frame*. When the meridian position equations $r_i(S_*)=P$ and their common height hold, these are the six Cartesian jets of one sphere in that same pose at its four tips. No assumption about the sign of $\mathcal L$ off the mirrors was used.

## An actual area correction which leaves all these jets in place

The fields just constructed have finite separable angular span: constants, the three fixed cutoffs, $d$, and the two angular functions in (1) suffice. This is a finite span of **true functions**, not a finite-frequency projection of the initial trace. Choose a nonzero smooth half-turn and mirror-even $w$ supported away from the two mirrors and orthogonal in angular $L^2$ to the whole span, including constants. To construct it, take more disjoint symmetrized test bumps inside an angular subinterval than the dimension of the span, and solve the finite homogeneous moment system. Disjoint supports preserve a nonzero solution. The new odd primitive of $w$ vanishes on both mirror axes, by evenness, half-periodicity and zero mean.

For a compact radial bump $b$ on a regular open subinterval of $K\ne0$, again add $\delta Y=a b w$, $\delta j=a b' w/v'$. This does not change (1), either axis, the waist or the sphere; it preserves $\int KN$ and the full trace-divergence identity. The **actual** change of the remaining vertical projected area equals
$
 \begin{split}
 \Delta\int N_z\,dA
  &=2\pi a^2\langle w^2\rangle\int p\, b b'/v'\,ds\\
  &=\pi a^2\langle w^2\rangle\int (K'/K^2)b^2\,ds .                    \tag{2}
 \end{split}
$
Indeed the two linear terms vanish at each $s$ by angular orthogonality, and $v'=pK$. The integration by parts is restricted to the support away from zeros of $K$, so there is no end or resonance term. The formula also holds for piecewise smooth $K$ when the compact support lies in one smooth piece. In particular if $K'$ has each sign on two regular regions then actual area changes of both signs in a nontrivial interval are possible without changing the registered ends or mirror jets. A simple certified amplitude for a proposed bump is any $a$ satisfying
$
 |a|\|w\|_\infty\|b\|_\infty < \inf(1-|Y|),\qquad
 |a|\|w\|_\infty\|b'/v'\|_\infty <\inf j .
$
The extrema may be restricted to the actual supports. For disjoint radial supports the increments add. If the required difference from the true waist area belongs to the resulting interval, (2) fixes one amplitude by a scalar square root. A large prescribed area deficit must still pass this finite capacity test; a change of sign of $K'$ alone need not pay it.

This gives a constructive whole-angle initial field for a subsequent torsion solve. The rapid angular variation permitted in the mirror-jet correction can increase the physical angular shape derivative. No principal-curvature or thickness estimate is inferred from the size of the changes in $j,Y$. A complete solution still needs $\mathcal T=0$ or a controlled actual Gram estimate on the full material, a single attached disk at **all** registered labels, and the global normal-radius and diameter bounds throughout the phase family.
