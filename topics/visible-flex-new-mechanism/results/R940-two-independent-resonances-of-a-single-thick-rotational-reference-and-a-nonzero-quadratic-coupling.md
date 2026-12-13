# Independent second and fourth resonances of a thick sphere, with nonzero quadratic coupling

**Proved.** There is a smooth sphere of revolution of diameter below $2.01$ and reach at least $.231$, with equatorial geodesic of length $2\pi$, satisfying the following conditions.

1. Each half has a positive waist region, one strictly negative belt with two simple zeros of curvature, and a positive region ending on an ellipsoidal pole. The profile is analytic near the waist and on the entire negative belt including positive collars at both ends.
2. With $\gamma/\pi=\sqrt{2/75}$, the negative optical length is $2\gamma$. Both the unshifted and shifted arithmetic gaps of the [positive-waist reference](R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md) hold.
3. The scalar geometric equation $Y''=j^2 B Y$ with a regular pole has exactly two resonant positive integer frequencies with even waist, $j=2,4$, and none with odd waist. The two zeros are jointly transverse to changes supported in the last positive region. The determinant bound of order $1/j$ holds at high frequencies for either waist parity.
4. Let $\phi,\psi$ be the two even solutions at $j=2,4$, normalized to have value one at the waist. With $f''=B f$, $f(0)=1$, $p=f'$, $p(0)=0$ as in the [second-order embedding calculation](R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md), we have
$$
         I_4=\int_0^\infty
           \left(-2(1+p^2)\psi+\frac{fp\psi'}8\right)
           \left(B\phi^2-\frac{(\phi')^2}4\right)\,dx>849 .                \tag{1}
$$
This is the mode-four solvability integral forced by two copies of mode two. The nonzero value prevents a pure mode-two first derivative from extending to second order with the metric fixed. The metric controls allow the two resonances to be separated.

**Nearby one-resonance examples.** Among nearby profiles with the same optical data and only the even mode-two resonance, the quadratic coefficient $C$ of the fourth normal-angle speed harmonic can be made arbitrarily large with either sign. The parameter neighborhoods here concern the rotational references. No uniform size of their finite-amplitude branches follows.

## Two exact frequencies in a block profile

Put
$$
 a=9/5,\qquad H=1/2,\qquad d=8/5,\qquad T_1=11/40,\qquad T=2\gamma-T_1 .
$$
Before smoothing, use four successive constants $a^2,-d^2,-b^2,q^2$ on intervals of lengths $H,T_1/d,T/b,\infty$. The constants $b,q$ will be positive. For frequency $j$ use the pair $(Y,Y'/j)$, first initialized to $(1,0)$. A constant negative block $-k^2$ of length $s/k$ acts by
$$
       \mathcal M_{k,j}(s)=
             \begin{pmatrix}
                \cos(js)&\sin(js)/k\\-k\sin(js)&\cos(js)
             \end{pmatrix}.
$$
The positive formula uses $\cosh,\sinh$ in place of $\cos,\sin$ and a plus sign in the lower left.

Denote the two pairs after the first two blocks by $(u,v)$ at $j=2$ and $(w,z)$ at $j=4$. Choose $b$ to be the positive root of
$$
            (uw\sin 2T)b^2+(vw-uz)(\cos2T)b+vz\sin 2T=0.                  \tag{2}
$$
Indeed the determinant of $\mathcal M_{b,2}(T)(u,v)^t$ and $\mathcal M_{b,4}(T)(w,z)^t$ vanishes by (2), as follows by expanding and using the difference of the angles. Denote the resulting pairs by $(Y,U)$ and $(Y_4,V)$. Then $q=-U/Y=-V/Y_4$ gives the decaying solutions in the last block. The shooting equalities are exact consequences of these choices.

The [integer interval script](../scripts/r940_check_a_thick_two_resonance_profile_and_its_nonzero_quadratic_coupling.js) uses Node with no dependencies. It gives the following values within $10^{-8}$ for each rounded entry.
$$
 \begin{array}{c|rr}
 &\text{value}&\text{derivative divided by frequency}\\ \hline
 2\text{ after two blocks}&4.37926363&1.91611784\\
 4\text{ after two blocks}&26.63975451&-11.18319267\\
 2\text{ after three blocks}&5.07863289&-1.61638902\\
 4\text{ after three blocks}&-30.21799684&9.61755640
 \end{array}
$$
The leading and constant coefficients in (2) lie in $(116,117)$ and $(-22,-21)$, respectively. In particular there is exactly one positive root and
$$
       .400087709<b<.400087710,\qquad
       .318272466<q<.318272467 .
$$

For (1), use on each of the first three blocks the constant
$J=B\phi^2-(\phi')^2/4$ and the function
$$
                  Q_B=\psi'(f^2+5p^2/B)-16fp\psi .
$$
As in the second-order calculation, $Q_B'=64(p^2\psi-fp\psi'/16)$. Also $(\psi(\phi^2)'-\psi'\phi^2)'=-8\psi J$, with zero boundary terms because both modes have zero derivative at the waist and decay at the pole. Since $J=0$ on the last block we obtain
$$
          {\cal N}:=\sum_{i=1}^3 J_i\,\Delta_i Q_{B_i}/8=-4 I_4.
$$
Here the changes of $Q$ use the two endpoints within each individual block. The three contributions to $\mathcal N$ lie in $(76.20965,76.20967)$, $(-3548.67026,-3548.67025)$ and $(76.21232,76.21233)$. With the unrounded data this yields
$$
           849.062067620<I_4<849.062067621,\qquad
          112.391575416<{\cal N}/Y_4<112.391575417.                        \tag{3}
$$
This last quotient gives the numerator for the normalization in which the fourth mode has value one at the start of the polar end.

The script propagates integer intervals of scale $10^{36}$ with outward division and multiplication. It uses Machin's formula for $\pi$ as in the positive-waist calculation. It evaluates the elementary sine, cosine and hyperbolic counterparts for arguments in $(0,1)$ by 20 terms of the corresponding series plus twice the absolute next term as an error bound. For the hyperbolic series all subsequent ratios are below $1/2$. The double-angle formulas twice then give the higher frequencies. The square root in (2) and the other roots use integer square roots with one extra unit at the upper endpoint.

## Geometry of the block limit

For the reference radius $1/f$ and height $Z=\int_0^x f^{-2}$ the frequency-one transfer above gives $f,p$. On each finite block the increment of $Z$ is the upper right matrix entry at $j=1$ divided by the product of the two endpoint values of $f$. This follows by taking the ratio of two fundamental solutions with unit Wronskian. The three finite endpoints have values as follows, with errors less than $10^{-8}$.
$$
 \begin{array}{c|rrr}
          &f&p&Z\\ \hline
 1&1.43308639&1.84773011&.39794326\\
 2&1.69282935&1.15566166&.46790158\\
 3&3.20854824&.38258966&.78192467
 \end{array}
$$
With $F,P$ the last values of $f,p$, the remaining height increment is $1/[F(qF+P)]$ by taking the limit in the same ratio formula. The height of the pole lies in $(1.003944456,1.003944457)$.

Here $p>0$ throughout the open upper half away from the waist. On the negative blocks this follows from the displayed values and the positive initial values of $f,p$ at each block, since each phase is below $\pi/2$ and $p$ decreases. The squared radius from the origin has derivative $2(Z-p/f)/f^2$. On the first block $Z-p/f=(1/a-a)\tanh(ax)\le0$. On each negative block this difference increases by differentiation. At the last join $Z-P/F>0$ and $1+P^2-q^2F^2>0$, so it continues to increase since $p^2-q^2f^2$ is constant. The radii from the origin at the three finite joins are less than $.804,.754,.842$ respectively. This proves that the maximal radius is the height of the pole.

The angular curvature $n=f/\sqrt{1+p^2}$ starts at one and has derivative $p(1-Bn^2)/\sqrt{1+p^2}$. Thus it decreases on the first block, increases on the negative blocks, and increases to $1/q$ on the cap. Its three join values lie in $(.682,.683),(1.107,1.108),(2.996,2.997)$ respectively. The absolute meridian curvature is $|B|n^3$. Its respective upper bounds on the four blocks are $3.24,3.480,4.308,3.142$, using the unrounded bounds for the script. In particular there is slack for a uniform absolute rate bound of $4.32$ on the smoothed sphere. The diameter has slack for $2.01$.

## Analytic belt and simultaneous controls

Keep the first zero at $H$. Write $\ell=T_1/d+T/b$ and $\theta_*=(T_1/d)/\ell$. For a large integer $k$ put
$$
 \begin{aligned}
     D_k(u)&=b^2+(d^2-b^2)\frac{1-\tanh(k(u-\theta_*))}{2},\\
     B_k&=-D_k(u)[1-(2u-1)^{2k}],\qquad
          u=(x-H)/\ell_k,\\
     \ell_k&=2\gamma\left(\int_0^1
             \sqrt{D_k(u)[1-(2u-1)^{2k}]}\,du\right)^{-1}.
 \end{aligned}
$$
Thus $\ell_k\to\ell$, the optical length stays fixed and there are exactly two simple zeros in this belt. Extend the analytic formula into the adjacent positive regions over $u$-width $k^{-2}$ each, then over a further width $k^{-2}$ smoothly blend it with the constant regions, by the positive-waist construction. The coefficients remain bounded and converge to the blocks in $L^1$ on compact sets. At each jump, values on any sequence shrinking to the jump belong in the limit to the closed interval between the two one-sided values. Consequently by continuous dependence of $f,p,Z$ and the ellipsoidal end, the strict geometric inequalities persist. The same normal-layer argument as for the positive-waist reference gives reach at least $.231$, since $.231\cdot4.32<1$.

On a fixed compact interval strictly inside the last positive region, allow two independent smooth coefficient changes, vanishing near the endpoints of that compact interval. The variation of the terminal matching row for $j=2,4$ with waist data fixed is a nonzero multiple of
$$
                            h\longmapsto\int h(x)e^{-2jqx}\,dx .
$$
To see this at the block limit, for a varied coefficient $h$ and mode solution $y$ take the derivative of the Wronskian in $x$ to get $(y\dot y'-y'\dot y)'=j^2 h y^2$. Beyond the last change, $y$ is the decaying solution at the resonance. Thus its Wronskian with the variation is a nonzero multiple of the variation of the row $y'+jq y$ at a common terminal station. The two functionals are independent on test functions. Choose two changes with invertible matrix. The rows and their finite-parameter derivatives converge by the integral equations on compact intervals. Hence for all sufficiently large $k$ one can restore both zeros by parameters tending to zero, and the transversality persists. This is the finite-dimensional implicit function theorem with a continuous external parameter, here $1/k$ together with zero.

After these changes the modes still decay in a common final interval. In particular $J=0$ there, and the integral in (1) converges by the same compact-interval dependence, using $L^1$ convergence of the coefficients. Thus the strict bound in (1) persists.

Apply the cubic coordinate variation of the [positive-waist calculation](R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md) on the negative interval and both analytic collars, smoothly cut off in the positive regions, and restore both resonances by the two terminal controls. The restoration is disjoint from the varying analytic interval. With $P_0(s)=75s^2-2$ and $s=\gamma/\pi$, this gives the shifted gap condition
$$
              C_{\rm ph}+\frac5{72\gamma}
                  \notin\{-\pi m/(16 P_0'(s)):m\in\mathbb Z\}.
$$
Indeed in the notation there, the changes of the Schwarzian potentials at zero parameter are $-3(\psi_i')^2$ on both halves. Turning-point coordinates here are denoted by $\psi_i$, independently of the mode $\psi$. The same integral-polynomial argument at $4js$ gives the unshifted bound. The proof of (7) of that calculation therefore gives the high-frequency bound on the whole belt with either waist parity.

To remove any remaining finite resonances, first leave an open constant terminal interval beyond all controls so far. Use new changes supported in that interval. The same Wronskian argument and the independence of the exponentials for distinct frequencies give a direction annihilating the two desired rows but none of the finitely many others, and a two-dimensional correction transverse to the desired rows. The two parities at the same frequency cannot both be resonant by independence of the waist data and uniqueness of the decaying line. As in the previous construction, the correction has zero first derivative and a small nonzero parameter suffices. The high-frequency estimate is uniform under these changes. The geometry and the strict coupling bound also persist. This proves the double-resonance statement.

## Nearby simple resonances

For changes in a final constant positive interval normalize the decaying fourth mode $Y$ to equal one at a fixed station further out. The transverse row for this frequency can equally be taken as $Y'(0)$, by the Wronskian with the solution from the waist. Keep the mode-two row zero and vary $Y'(0)$ near zero as a real parameter. In (1) of the second-order embedding calculation the numerator
$$
                   8\int_0^\infty (p^2Y-fpY'/16)J\,dx
$$
is then continuous. At the double resonance it is a nonzero multiple of $I_4$ since $Y$ is a nonzero multiple of $\psi$ and $\int\psi J=0$. Consequently the coefficient of the fourth harmonic has a simple pole at the double resonance. In particular arbitrary sufficiently large positive and negative values occur on the two sides by continuity. All other nonvanishing rows stay nonzero by the finite and uniform high-frequency tests. The embedding-jet statement for a single resonance now applies to each such fixed profile. No finite-amplitude conclusion is implied by the divergence of this second-order coefficient.
