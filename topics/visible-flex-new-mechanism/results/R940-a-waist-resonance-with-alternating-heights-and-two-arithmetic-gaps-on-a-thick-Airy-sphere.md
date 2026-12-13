# A thick Airy sphere with an alternating-height waist resonance

**Proved.** There is a closed $C^2$ sphere of revolution with waist length $2\pi$, diameter below $7.95$ and reach at least $.90$. At the waist it is analytic with an even profile. Its Gaussian curvature is strictly negative from the waist to a single simple zero on each half and positive beyond. In the angular mirror class invariant under a quarter turn followed by waist reflection, the linear transfer problem of nonzero frequencies has just one resonance. It has frequency two and changes the two opposite pairs of waist heights with **opposite signs**. The resonance has a transverse positive-profile control. The coordinate problem has the phase bound for either parity, and the nonresonant geometric Green functions satisfy the two estimates of the [Airy inverse](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md), equations (8) and (9).

We give an Airy construction using a projective change of its longitudinal coordinate, then smooth the reflected waist. The smoothing keeps the optical length exactly fixed. It changes a Robin boundary term for infinitely many modes, so a high-frequency estimate uniform over its width is included. This gives a linearized starting point for larger motions with nonplanar waists. No assertion on the finite amplitude of a nonlinear solution follows here.

## Profile, symmetry and normalization of the kernel

Use the [rotational transfer variables](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md). With $Z$ height and $R$ radius, $dx/dZ=R^{-2}$, $f=1/R$ and $f_{xx}=B f$. At $x=0$ take $f=1$, $f_x=0$, $Z=0$. Use the constants and transformation
$$
 \gamma=\pi/\sqrt8,\quad a=(3\gamma/2)^{2/3},\quad \sigma=.3,\quad
 M=1+2(t+a),\quad x=\frac{t+a}{\sigma M},
 \qquad B(x)=\sigma^2 M^4 t\quad(-a\le t\le T).
$$
After $T$ use constant $B=q^2$ with $q=\sigma M(T)^2\sqrt T$. Extend the upper shape in the lower half by reflection. The initial reflected profile is $C^2$. Its refinement near the waist will be given below. The negative optical length is $\int_{-a}^0\sqrt{-t}\,dt=\gamma$.

Put $F''=t F$, $F(-a)=1$, $F'(-a)=2$, and take $G$ for the solution with data $(0,1)$, primes in $t$. Then
$$
     f=F/M,\qquad f_x=\sigma(MF'-2F),\qquad Z=G/(\sigma F).
$$
Indeed $dx/dt=1/(\sigma M^2)$ and $FG'-F'G=1$. The geometric scalar in the [fixed principal operator](R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md) is taken in the $x$ coordinate with $k=B$. It satisfies $p_{xx}=j^2 B p$ at angular frequency $j$ in the homogeneous linearization. Thus put $p=Y_j/M$, and obtain
$$
 Y_j''=j^2tY_j,\qquad
 m_j(T)=Y_j'(T)+\big(j\sqrt T-2/M(T)\big)Y_j(T)=0 .                       \tag{1}
$$
This is the regular polar condition, since $p$ decays as $\exp(-jqx)$ up to a constant factor on the last interval.

Take meridian reflections at $0,\pi/2$ and the symmetry $(x,\theta)\mapsto(-x,\theta+\pi/2)$ with physical transformation the quarter turn followed by height reversal. The angular normal variation is a cosine series at even frequencies. Therefore $p(-x)=(-1)^{j/2}p(x)$ and the mixed entry, a sine coefficient equal to $p_x/j$ in the same scaling, has the opposite parity. The initial pairs $(Y_j(-a),Y_j'(-a))$ used below are $(0,1)$ for $j\equiv2\bmod4$, and $(1,2)$ for $4\mid j$.

To relate this choice to actual infinitesimal displacements, denote the angular component of such a displacement by $d(Z)\sin(j\theta)$, the radial and height components by $\mathfrak a(Z)\cos(j\theta)$ and $c(Z)\cos(j\theta)$. The metric equations give $\mathfrak a=-jd$, $jc=R d_Z+(j^2-1)R_Zd$, $c_Z=-R_Z\mathfrak a_Z$. As in the rotational transfer proof, $D=d/R$ solves the same scalar equation as $p$. More precisely with $A=\sqrt{1+R_Z^2}$,
$$
     \delta I\!I_{\theta\theta}=-j(j^2-1) A d\cos(j\theta),\qquad
                   p=-j(j^2-1)D .
$$
Indeed differentiating $-X_{\theta\theta}\cdot N$ gives the coefficient
$-[j(j^2-1)d+j^2 R_Z c+R R_Z\mathfrak a_Z]/A$, since $\delta N$ has radial coefficient $-R_Z\mathfrak a_Z/A$. The geometric scaling in that coordinate is $A R$. The regularity argument at the ellipsoidal pole in the rotational transfer proof applies unchanged. The reflected solution has the required parity of all three components. For mode two the waist changes height by
$$
                        -\frac{p_x(0)}{12}\cos(2\theta).
$$
This is nonzero for any nontrivial solution of the Dirichlet problem. It is not a rigid motion, as a rigid field on the circular waist gives only frequencies zero and one in height.

## Finite checks, geometry and the tunable mode

Take $T$ in $[.2811082600,.2811082602]$. The [integer interval script](../scripts/r940_certify_the_quarter_turn_reflection_waist_resonance_and_the_shape_of_its_Airy_sphere.js), with Node and no dependencies, gives
$$
   \begin{aligned}
    -1.14656\cdot10^{-10}&\le m_2(.2811082600)\le -1.14655\cdot10^{-10},\\
      8.0073\cdot10^{-11}&\le m_2(.2811082602)\le 8.0074\cdot10^{-11},\\
    .3409&<Y_2(T)<.3410,\qquad |m_j(T)|>.993\quad (4\le j<100,\ j\text{ even}).
   \end{aligned}
$$
At any mode-two zero,
$$
                m_2'(T)=2(4\sqrt T/M+1/(2\sqrt T))Y_2(T)>0.
$$
Thus there is exactly one mode-two zero in the bracket. Fix it, allowing a small variation in the smoothing step. Alternatively one may vary the positive $B$ in $x$ by adding a nonnegative nonzero bump supported strictly before the join. For any terminal solution of $p_{xx}=4Bp$ at the tuned profile the derivative of the matching determinant is nonzero for this change. Indeed the Wronskian of the solution with its variation, starting with fixed left data, has integral increment $4\int \dot B p^2\,dx>0$. This control is independent of the negative optical length.

The script uses integer endpoints in units of $2^{-608}$. It encloses $\pi$ by Machin's formula and alternating series, taking positive roots by integer bisection. The two power series at zero for the scalar equations have recurrence $c_{n+3}=j^2 c_n/((n+3)(n+2))$. The values and first derivatives are summed in steps of three through the first retained index at least $720$ for the mode checks and $45$ for the profile equation. For $|t|<3/2$ the ratios of consecutive absolute majorants for each tail are below $1/8$, using the larger derivative ratio $j^2|t|^3/(n(n+2))$. Twice the next bound is included. Use the unit Wronskian to impose the initial conditions at $-a$.

On 384 subintervals with equal division in $t$, including the uncertainty in $T$, the same script gives
$$
       .90<F<2.60,\quad .54<f<1.05,\quad -.02<Z<1.73,\quad
          |B f^3/(1+f_x^2)^{3/2}|<1.06 .
$$
The last bound is on the absolute meridian rate. The angular one is $f/\sqrt{1+f_x^2}$. On the final ellipsoid put $L^{-2}=f(T)^2-f_x(T)^2/q^2$, $J=L^2/q$, $Z_c=Z(T)-f_x(T)J/(qf(T))$, using $T$ for the joining station in these expressions. Then
$$
  3.041<q<3.042,\quad 2.074<L<2.075,\quad
          1.415<J<1.416,\quad 2.450<Z_c<2.451.
$$
Its squared radius from the origin is at most $L^2+Z_c^2/(1-J^2/L^2)<15.56$. Both absolute rates there are at most $L/J^2<1.04$. Consequently the diameter is below $7.90$ and all absolute rates are below $1.06$. The meridian has strictly increasing height away from the poles. Signed normal layers for $|\xi|\le .92$ have the same property and positive radius away from the poles, by the strict rate bounds. At fixed height the derivative of the layer radius with respect to $\xi$ is $\sqrt{1+R_Z^2}>0$. The two pole heights expand the range strictly in both directions as $\xi$ increases. Thus the layers are injective and pairwise disjoint, which gives reach at least $.92$.


## Two arithmetic gaps

For every integer $j\ge1$ the distance of $2j\gamma/\pi=j/\sqrt2$ from the nearest integer is bounded below by $c/j$. This follows by factoring $2n^2-j^2$ at that integer. Hence both $|\sin(j\gamma)|$ and $|\cos(j\gamma)|$ are bounded below by $c'/j$.

The scalar equation requires a shifted version. Take $\psi=j\gamma+\pi/4$ and
$$
     d_0=\frac5{72\gamma}\in(.062,.063),\qquad
     d_1=\frac2{\sqrt a}-\frac7{72\gamma}\in(1.599,1.600).
$$
For even $j\ge100$ and every $d\in[d_0,d_1]$ one has simultaneously
$$
       |j\sin\psi-d\cos\psi|>.32,\qquad
       |j\cos\psi+d\sin\psi|>.32.                                        \tag{2}
$$
Indeed each reduces to $|j\sin r-d\cos r|$ with $r=j\gamma-\pi l/4$ and $l$ odd chosen in one of the classes modulo four, $|r|\le\pi/2$. If $|j\sin r|>2$ the bound is immediate. Otherwise $|r|\le2.01/j$. The integer $P=l^2-2j^2$ is $1\bmod8$ and
$$
                  jr=-\frac{\pi P}{8\sqrt2}+\frac{\sqrt2 r^2}{\pi}.
$$
For $P\ge1$ or $P\le-7$ the distance of the first term from $[d_0,d_1]$ is greater than $.339$. The quadratic term and the replacement of $jr-d$ by $j\sin r-d\cos r$ together cost less than $.001$.

## Negative-argument Airy estimates

We use $A_{\rm Ai}$ and $D_{\rm Ai}$, the functions denoted $A,D$ in the Airy inverse proof cited above. The former is the decaying solution, the latter has initial data $(0,1)$ at zero. Set $V=j^{2/3}a$, $U=j^{2/3}T$, $\tau(v)=2v^{3/2}/3$. Put
$$
   Z_0=\sqrt\pi\,V^{1/4}A_{\rm Ai}(-V),\qquad
   W_0=-\sqrt\pi\,V^{-1/4}A_{\rm Ai}'(-V).
$$
Here $\tau(V)=j\gamma$. The estimates needed are
$$
 \left|Z_0-\sin\psi+\frac{d_0}j\cos\psi\right|<\frac{.118}{(j\gamma)^2},
 \qquad
 \left|W_0-\cos\psi+\frac7{72j\gamma}\sin\psi\right|
                                     <\frac{.118}{(j\gamma)^2}.            \tag{3}
$$
The second is (6) there. For the first use the same Volterra argument. As a function of $\tau$, $Z_0$ satisfies $Z_0''+Z_0=-(5/(36\tau^2))Z_0$ and its leading term is $\sin(\tau+\pi/4)$ with the corresponding derivative asymptotic. The kernel $\sin(s-\tau)$ integrated against this sine with factor $-5/(36s^2)$ gives the nonoscillatory term $-5\cos(\tau+\pi/4)/(72\tau)$ and the oscillatory error is at most $5/(72\tau^2)$ by integration by parts. Further terms cost at most $(5/36)^2\exp(5/(36\tau))/(2\tau^2)$.

To impose (1) on the right, take $R_j=A_{\rm Ai}+\eta_j D_{\rm Ai}$ with
$$
       \eta_j=-\frac{A_{\rm Ai}'(U)+(\sqrt U-e_j)A_{\rm Ai}(U)}
                 {D_{\rm Ai}'(U)+(\sqrt U-e_j)D_{\rm Ai}(U)},\qquad
                    e_j=\frac2{M(T)j^{2/3}} .
$$
For $j\ge100$, $U>6$, $e_j<.022$ and the denominator is at least one. The contour bound in the Airy inverse proof gives $|A_{\rm Ai}(U)|\le e^{-\tau(U)}U^{-1/4}/(2\sqrt\pi)$ and $|A_{\rm Ai}'(U)+\sqrt U A_{\rm Ai}(U)|\le e^{-\tau(U)}/(2\pi\sqrt U)$. Thus $|\eta_j|\le .08\exp(-.099j)$. Use $|D_{\rm Ai}'(-V)|\le\sqrt{2V}$ and $|D_{\rm Ai}(-V)|\le\sqrt2$ from the same energy estimate there. Replacing $A_{\rm Ai}$ by $R_j$ in the definitions of $Z_0,W_0$ gives quantities $Z_j,W_j$ differing by less than $.004/j$ each. In fact $j\sqrt{2\pi}V^{1/4}(.08)\exp(-.099 j)<.004$ from $j=100$ onwards.

For the Dirichlet condition the scaled residual is $j Z_j$ and for the Robin condition it is $j W_j+2 Z_j/\sqrt a$. By (2) and (3) both absolute values exceed $.30$. For the Robin test the additional effect of the explicit cosine correction to $Z_j$ is below $.0011$. This finishes the unsmoothed geometric gap.

## Analytic even waist with the same optical length

On a fixed short initial portion of the negative part use the increasing variable $u=\int_0^x\sqrt{-B}\,dx$, with
$$
  u=\gamma-\tfrac23(-t)^{3/2},\quad \lambda=\sqrt{-B}=\sigma M^2\sqrt{-t},
  \quad g=\tfrac12(\log\lambda)_u,\qquad
      g(0)=\frac2{\sqrt a}-\frac1{4a^{3/2}}=d_1-d_0.
$$
For a small $\epsilon>0$ multiply $g$ there by a smooth nondecreasing cutoff equal to zero for $u\le\epsilon/3$ and one for $u\ge2\epsilon/3$. Recover $\lambda_\epsilon$ by integrating back from its unchanged value at $\epsilon$. Take $x_\epsilon=\int_0^u 1/\lambda_\epsilon$ and $B_\epsilon(x_\epsilon)=-\lambda_\epsilon^2$. After $\epsilon$ use the old profile $B$ translated by the change of $x$ at the endpoint. Thus the negative optical length is exactly unchanged. Near the waist $B_\epsilon$ is constant and its reflected extension is real analytic there. Keep $f(0)=1$, $f_x(0)=0$ in solving the modified profile equation. All geometric bounds have slack for diameter $7.95$ and reach $.90$, by continuous dependence in $C^2$, including the new ellipsoid determined from the joining data. The mode-two determinant and its $T$ derivative converge, so adjust $T$ near the old value to preserve the transverse zero. On every fixed finite set of other modes the absence of zeros persists.

Here is the uniform estimate at high frequencies. On the short interval set $P=\sqrt\lambda\, p$. Its scalar equation is
$$
         P_{uu}+j^2P=V_0P,\qquad V_0=g'+g^2
$$
with the analogous $V_\epsilon=g_\epsilon'+g_\epsilon^2$ after the cutoff. The signed change $V_\epsilon-V_0$ is a nonnegative pulse $b_\epsilon=g$ times the derivative of the cutoff, up to a bounded error on $[0,\epsilon]$. Thus $\int b_\epsilon=g(0)+O(\epsilon)$ and the potentials have bounded $L^1$ norms there independently of $\epsilon$.

For use in this argument form the old right solution with **the same adjusted $T$**. In optical coordinates normalize $P$ on the old profile by the constant multiplier $\sqrt{\pi/\sigma}\,j^{1/6}$ on $\sqrt\lambda R_j(j^{2/3}t)/M$. Thus $P(0)=Z_j$ and
$$
          -P'(0)=j W_j+Z_j/(6\gamma).
$$
This identity follows by differentiating the factor $(-t)^{1/4}$ and the Airy function in $u$. For the new right solution $P_\epsilon$ impose the same value and derivative at $u=\epsilon$ in this normalization, which is possible since the profiles to its right agree up to translation. The expansions (3) are uniform as $T$ varies near its old value. Free propagation on $[0,\epsilon]$ and the integral equation with kernel bounded by $1/j$ give, uniformly,
$$
 \begin{aligned}
       P(u)&=\sin(\psi-ju)+O(1/j),\\
       P_\epsilon(u)-P(u)&=O(1/j).
 \end{aligned}
$$
Indeed the free pair $(P,P'/j)$ stays bounded, with the multiplicative effect of a potential bounded by $\exp(\int |V|/j)$. Integrating back from $\epsilon$ now gives
$$
 \begin{aligned}
 jP_\epsilon(0)&=jP(0)+\int_0^\epsilon b_\epsilon(v)
                    \sin(jv)\sin(\psi-jv)\,dv+O(\epsilon+1/j),\\
 -P_\epsilon'(0)&=-P'(0)+\int_0^\epsilon b_\epsilon(v)
                    \cos(jv)\sin(\psi-jv)\,dv+O(\epsilon+1/j).
 \end{aligned}                                                          \tag{4}
$$
The new waist conditions are Dirichlet and ordinary Neumann for $P_\epsilon$, since $g_\epsilon(0)=0$.

If either scaled residual in (4) could have magnitude below $.25$ along $\epsilon\to0$, $j\to\infty$, then in the Dirichlet case $\sin\psi=O(1/j)$, and in the Neumann case $\cos\psi=O(1/j)$. In the first case (4) therefore gives
$$
    j\sin\psi-\left(d_0+\int_0^\epsilon b_\epsilon\sin^2(jv)\,dv\right)
                   \cos\psi+o(1).
$$
In the second it gives
$$
    j\cos\psi+\left(d_0+\int_0^\epsilon b_\epsilon\cos^2(jv)\,dv\right)
                   \sin\psi+o(1),
$$
using $1/(6\gamma)-7/(72\gamma)=d_0$. Both correction coefficients lie within $O(\epsilon)$ of $[d_0,d_1]$, contradicting (2). This proves a uniform lower bound for all sufficiently small widths and sufficiently large even frequencies. Together with the finite-mode continuity this proves the required nonresonance for every sufficiently small fixed positive width.

## Green estimate in the actual longitudinal variable

After this choice use $x$ for the modified coordinate. Write $x_*$ for the sign change, $w_j(x)=(|x-x_*|+j^{-2/3})^{-1/4}$, $\Phi(x)=\int_{x_*}^x\sqrt{B(v)}\,dv$ for $x\ge x_*$ and $\Phi=0$ before it. The Green function of $\partial_x^2-j^2 B$ up to the joining station, with the regular polar condition and the indicated waist parity at $j\ge4$, satisfies
$$
 \begin{aligned}
 j^{-l-m}|\partial_x^l\partial_y^m G_j(x,y)|
 \le C w_j(x)w_j(y)\left[j^{-1}e^{-j|\Phi(x)-\Phi(y)|}
                            + e^{-j(\Phi(x)+\Phi(y))}\right]
 \end{aligned}
$$
for $l,m=0,1$ off the diagonal. To check it, on the unmodified part use the pair of solutions $D_{\rm Ai}(j^{2/3}t)/M$ and $R_j(j^{2/3}t)/M$ of the equation in $x$. In $x$ their Wronskian has magnitude $\sigma j^{2/3}|A_{\rm Ai}(0)|$. The terminal correction still has $|\eta_j|\le C e^{-2\tau(U)}$ by the Wronskian argument of the Airy inverse proof, since $\sqrt U-e_j\ge\sqrt U/2$ for high modes. There the pair, and its derivatives divided by $j$, have bounds $C j^{-1/6}w_j e^{\pm j\Phi}$ in the displayed order since $dx/dt$ and $M$ are bounded above and below and $\Phi=2(t_+)^{3/2}/3$. The bounded optical transfer used for (4) extends the same bounds through the modified segment. In the left solution obtained by subtracting a multiple of the right solution from the first member of the pair, the coefficient is at most $Cj$ by the scaled residual bounds, whether using the value or the derivative divided by $j$ at the waist. The Green formula divides this left solution times the right solution by their Wronskian, giving the claimed estimate at high frequency. For the finite remaining modes use their nonzero determinants, increasing $C$ if needed. Since $w_j$ has bounded $L^2$ norm this implies the same uniform $L^2$ inverse bound as in (9) of the Airy inverse proof.
