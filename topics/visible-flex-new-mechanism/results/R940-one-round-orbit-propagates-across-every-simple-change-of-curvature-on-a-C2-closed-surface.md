# One round orbit propagates across every simple change of curvature on a $C^2$ closed surface

**Proved.** Consider a $C^2$ embedded sphere or torus with material metric
$$
              ds^2+R(s)^2d\theta^2,\qquad \theta\bmod 2\pi .
$$
On the sphere the two terminal circles shrink to the two poles. On the torus allow a skew period $X(s+L,\theta)=X(s,\theta+\gamma)$. Assume $R>0$ and $C^3$ away from any poles. Suppose every zero of $K=-R''/R$ away from the poles is simple. If **one** nonpolar angular orbit is a Euclidean circle, then the entire angular action is by spatial rotations around one line. In the torus case $\gamma=0$ modulo $2\pi$. The conclusion also holds if an orbit in a positive region has even an open circular subarc.

In particular adding any number of separated negative belts does not permit a nonrigid angular shift with an exactly round inlet. No absolute curvature bound, mirror or regularity at the poles beyond the stated embedding hypothesis is needed. The proof is local across every turn, so even an accumulation of turns at the poles is allowed. There is no quantitative estimate for approximately circular orbits. A zero interval of curvature or a higher-order zero with vanishing angular rate would need separate analysis.

The [one-belt proof](R940-one-round-orbit-or-a-round-positive-subarc-forces-the-entire-circle-action-to-be-rigid.md) propagates into negative curvature at this regularity. It uses both ends to treat the positive piece. Here we prove uniqueness into a positive annulus **from just one end**. In particular the positive annulus may itself have two parabolic ends and the second trace may initially be unknown. We use only the continuous shape fields of the actual immersion. The [smooth kernel test](R940-a-positive-collar-detects-the-whole-unbordered-geometric-kernel-through-any-number-of-simple-turns.md) concerns linearized unknowns in a smoother setting.

## Common data

Put $T=X_s$, $E=X_\theta/R$, and write $k,m,n$ for the meridian, mixed and angular entries of the unit normal derivative $dN$. Use $w=R'/R$. The equations are
$$
    kn-m^2=K,\qquad
       (Rn)_s-m_\theta=R'k,\qquad (R^2m)_s=(Rk)_\theta .                     \tag{1}
$$
Codazzi is used in distributions. The circular data in the one-belt proof give $m=0$ and $Rn$ constant with $(Rn)^2+(R')^2=1$ at a full circular orbit. A positive open subarc already gives an entire radial positive region by the elliptic unique continuation in that proof. The negative propagation, in either direction from an interior circle or a parabolic end, is also local to one annulus and applies here.

Place a parabolic end with a circular orbit at $s=0$ and orient $s$ into the positive side. All local fields and derivatives in this proof use the indicated orientation. Choose $N$ with $k,n>0$ in the positive region. There are two possible data sets.

* If $P=Rn$ is nonzero on the initial circle, it is positive and $k=0$ there.
* If $P=0$, then $R'(0)=1$ and $k(0,\theta)=\sqrt{R(0)K'(0)}>0$. This is the [two-sided weak trace at a vanishing angular rate](R940-one-round-orbit-or-a-round-positive-subarc-forces-the-entire-circle-action-to-be-rigid.md#when-the-angular-rate-vanishes-on-the-initial-circle), reversing $s$ to enter the positive side. Its proof needs only (1), the circular data and the simple sign change.

## Positive propagation with nonzero angular rate

Use the reciprocal coordinates of the one-belt proof while $P>0$ near zero. Write
$$
       W=P^{-1},\quad V=R^2m/P,\quad
      \theta_s=-V/R^2,\quad\theta(0,\eta)=\eta,\quad H=P\theta_\eta .
$$
That construction integrates $P\,d\theta$ to give a $C^1$ flow even for continuous $P,m$. After composition, $H>0$ is continuous with continuous $s$ derivative. In these coordinates the equations are
$$
 \begin{aligned}
       H_s/H&=w(R^2 K W^2+V^2/R^2)=b,\\
        (HW)_s&=-R^{-2}V_\eta,\qquad (HV)_s=R^2 K W_\eta .
 \end{aligned}                                                             \tag{2}
$$
Define the radial comparison $W_0=(1-(R')^2)^{-1/2}$, $V_0=0$, valid on a short strip because $R'(0)^2<1$. Its derivative satisfies $W_0'=-b_0 W_0$ with $b_0=w R^2 K W_0^2$.

For $s>0$ set
$$
      \mu=R^4 K,\qquad \lambda=\mu'/(2\mu),\qquad
                 U=(W-W_0,V/\sqrt\mu).
$$
Restrict to an interval with $\mu'>0$. In the inner product with density $H\,d\eta$ the angular operator
$$
      A=\frac{\sqrt\mu}{R^2 H}
               \begin{pmatrix}0&-1\\1&0\end{pmatrix}\partial_\eta
$$
is symmetric by periodicity. Write $\Pi$ for projection onto the second component. Equations (2) give
$$
    U_s=A U-\lambda\Pi U+B,\qquad
    B=\big(-bW+b_0W_0,-b V/\sqrt\mu\big),\qquad |B|\le C |U| .               \tag{3}
$$
Indeed the difference in the first component is bounded by a constant times $\mu |W-W_0|+V^2$. The constant in (3) is uniform down to the initial circle. Until first derivatives have been justified, use (3) multiplied by $R^2 H/\sqrt\mu$ with the time derivative understood by the product rule in distributions.

Put $\mathcal E=\langle U,U\rangle$, $Q=\langle A U,U\rangle$. On inner intervals,
$$
 \begin{aligned}
     \mathcal E'&=2Q-2\lambda\|\Pi U\|^2+2\langle B,U\rangle
                                           +\langle bU,U\rangle,\\
     Q'&=-2wQ+2\|AU\|^2+2\langle AU,B\rangle .                             \tag{4}
 \end{aligned}
$$
For the second identity the coefficient in $H A$ contributes $(\lambda-2w)Q$, whereas $2\langle AU,-\lambda\Pi U\rangle=-\lambda Q$ by integration by parts. This cancellation removes the singular coefficient from $Q'$.

Here is a justification at the regularity of (1). On compact inner strips mollify the multiplied equation only in $s$. If $D=R^2 H/\sqrt\mu$, then
$$
             (D U_s)^\epsilon=D (U^\epsilon)_s+o(1)
$$
uniformly on these strips. This follows by subtracting the value of $U$ at the evaluation point, using the uniform continuity of $U$, boundedness of $D_s$ and the bounded $L^1$ norm of $t$ times the derivative of the mollifier in the difference variable $t$. The angular derivative on the multiplied right side has constant matrix. Hence $U^\epsilon$ has continuous angular derivative, and satisfies (3) with $B^\epsilon$ replaced by a continuous term converging uniformly to $B$. The computations of (4) for these functions follow by integration by parts, or by an additional approximation in angle in the quadratic expression for $Q$, where $H$ has canceled.

Multiply the second identity by $\chi^2$ for a smooth cutoff compactly supported inside the strip and integrate in $s$. Use $|Q|\le\|AU\|\|U\|$ and Young's inequality, here for the mollified fields, to bound
$$
                   \int \chi^2\|A U^\epsilon\|^2\,ds\le C_\chi
$$
independently of $\epsilon$. This gives both first derivatives of $U$ locally in $L^2$ by (3) and the invertible coefficient of the angular derivative on inner strips. Mollification therefore converges in this local first-order norm. Passing to the limit in the integrated identities gives locally absolutely continuous representatives in (4). No angular derivative of $H$ is required.

Where $\mathcal E>0$ set
$$
        F=Q/\mathcal E,\qquad
        \sigma=\|AU-FU\|/\sqrt{\mathcal E}.
$$
Almost everywhere on $F\ge0$, (4) gives
$$
        F'\ge 2\sigma^2-2C\sigma-C F+
                 2\lambda F\frac{\|\Pi U\|^2}{\mathcal E}
             \ge -C_1(F+1).                                                \tag{5}
$$
On any component of $\{\mathcal E>0\}$ fix an interior point. To its left $F$ has a finite upper bound, by integrating (5) backwards on the positive subintervals, stopping at a zero of $F$ or the chosen point. Thus $\mathcal E'\le C_2\mathcal E$. No component can start at an interior zero by Gronwall.

If the component starts at zero the initial value of $\mathcal E$ is not given. Instead put $G=\mu\mathcal E$, which tends to zero by the initial data. By (4) and the upper bound for $F$,
$$
                G'\le C_2G+\mu'\int H (W-W_0)^2\,d\eta.
$$
The integral is $o(1)$ at zero. Integrating from inner points, then letting the starting point decrease to zero, gives $G=o(\mu)$. Now $\mathcal E\to0$ and $\mathcal E'\le C_2\mathcal E$ again excludes this component. We have proved equality with the radial comparison.

This nonzero-rate argument uses only $\mu>0,\ \mu'\ge0$ on the short positive strip, and the initial value $\mu(0)=0$. It allows higher-order zeros with this monotonicity on this side.

## Positive propagation when the angular rate vanishes

In this case $k_*=k(0,\theta)=\sqrt{R(0)K'(0)}>0$. From (1) take the potential
$$
             \Phi_s=R k,\qquad \Phi_\theta=R^2m,\qquad
                              \Phi(0,\theta)=0 .
$$
It is single valued since the period of $R^2 m$ is constant and zero. Use $h=\Phi$ as time and $s=S(h,\theta)$ as its $C^1$ inverse on a common strip. The reference uses $n_0=\sqrt{1-(R')^2}/R$, $k_0=K/n_0$, $m_0=0$ for small $s>0$. The Taylor formula $1-(R')^2=R(0)K'(0)s^2+o(s^2)$ gives $k_0(0)=k_*$. Denote the reference inverse by $S_0$.

Use the [change of independent variable at a parabolic end](R940-a-tight-torus-with-a-material-circle-action-and-simple-parabolic-circles-must-be-a-surface-of-revolution.md#entering-the-negative-annulus-with-a-new-independent-variable) with positive sign. It transforms the first Codazzi equation of (1) to
$$
           \partial_h(R^2 K S_h)+\partial_\theta(S_\theta/R^2)=w(S)
$$
with coefficients evaluated at $s=S$. Put
$$
         P_1(s)=\int_0^s R^2K\,ds,\qquad
         G(P_1(s))=\int_0^s R^{-2}\,ds,\qquad W(P_1(s))=w(s).
$$
For $x=P_1(S)$ and $x_0=P_1(S_0)$ the equation reads
$$
                       x_{hh}+\partial_{\theta\theta}G(x)=W(x).
$$
Let $u=x-x_0$, and write $G(x)-G(x_0)=D u$, $W(x)-W(x_0)=B u$ using the averaged derivatives on the segment. Uniformly in angle,
$$
           D\asymp h^{-1},\qquad \frac{D_h}{D}=-\frac{1+o(1)}h,\qquad
                                   |B|\le C/h .                             \tag{6}
$$
To verify this, $P_1(s)$ is asymptotic to $R(0)^2K'(0)s^2/2$ and $S,S_0$ are asymptotic to $h/(R(0)k_*)$ with derivatives tending to the same positive constant. Thus each fixed convex combination $z$ of $x,x_0$ satisfies $z\sim c h^2,\ z_h\sim 2c h$ with the same constant, uniformly also in the combination. Since $G'(P_1(s))=1/(R^4K)$, $G'(z)\asymp z^{-1/2}$ and $zG''(z)/G'(z)\to-1/2$ by the simple zero and $K\in C^1$. Averaging gives the first two assertions, and $W'(P_1(s))=w'(s)/(R^2K)$ gives the last one.

Use normalized angular measure and denote the mean by an overbar. Let $\mathcal I$ be the periodic mean-zero primitive of a function minus its mean. Set
$$
                l=\overline{u_h},\qquad v=\mathcal I u_h,\qquad U=(u,v,l).
$$
Use the inner product with squared norm
$$
            \mathcal E=\|U\|^2=\overline{D u^2+v^2}+l^2.
$$
The mean variable is needed. The first-order equations and the symmetric angular operator in this product are
$$
 \begin{aligned}
          U_h&=A U+L,\\
          A U&=(v_\theta,-(D u)_\theta,0),\\
          L&=(l,\mathcal I(Bu),\overline{Bu}),\qquad
                    \|L\|\le C h^{-1/2}\sqrt{\mathcal E}.                  \tag{7}
 \end{aligned}
$$
The bound follows from (6) and boundedness of $\mathcal I$ on $L^2$. These fields are $C^1$ for the derivatives used in (7) off zero: $u$ and $D$ are $C^1$, $v_\theta=u_h-l$, and the distributional derivatives of $v,l$ in (7) have continuous right sides. We have $u=o(h^2)$ and $u_h=o(h)$, hence $\mathcal E=o(h^2)$.

Let $Q=\langle AU,U\rangle=2\overline{Du v_\theta}$. Differentiation and angular integration by parts give
$$
 \begin{aligned}
   \mathcal E'&=2Q+2\langle U,L\rangle+\overline{D_h u^2},\\
           Q'&=2\|AU\|^2+2\langle AU,L\rangle+2\overline{D_h u v_\theta}.
 \end{aligned}                                                             \tag{8}
$$
For the derivative of $Q$ one may first smooth the pair $Du,v$ on a compact inner strip and pass to the limit with their first derivatives.

Again use $F=Q/\mathcal E$ and $\sigma=\|AU-FU\|/\sqrt{\mathcal E}$ on each positive component of the energy. Write $p=\overline{D u^2}/\mathcal E$. The identity for $Q$ and Cauchy give
$$
         |(1/2-p)F|
             =\left|\overline{Du(v_\theta-Fu)}\right|/\mathcal E
                         \le \sqrt p\,\sigma\le\sigma .                     \tag{9}
$$
This controls how much of the norm is in the component with singular weight. Choose the strip so that $D_h/D=-(1+e)/h$ with $|e|\le.02$ and $2C\sqrt h\le.06$ for the constant in (7). When $F\ge0$ the terms in $F'$ coming from $D_h$ satisfy
$$
 \begin{aligned}
  \frac{2\overline{D_h u v_\theta}-F\overline{D_h u^2}}{\mathcal E}
       &\ge-\frac{(1-p)F+.02F+.04\sigma}{h}\\
       &\ge-\frac{.52 F+1.04\sigma}{h} .
 \end{aligned}
$$
Indeed split $v_\theta=Fu+(v_\theta-Fu)$ in the error terms and use (9). The terms from $L$ are bounded below by $-2C h^{-1/2}\sigma$. Equations (8) therefore give
$$
              F'\ge2\sigma^2-\frac{1.10\sigma}{h}-\frac{.52F}{h}
                     \ge -\frac{.16}{h^2}-\frac{.52 F}{h} .                \tag{10}
$$
Integrate backwards on positive intervals of $F$ as for (5), with factor $h^{.52}$. Again $F$ has an upper bound near a positive left endpoint of an energy component, so (8) and Gronwall exclude that case. For a component starting at zero we obtain
$$
                \limsup_{h\downarrow0}hF\le .16/.48=1/3 .
$$
In particular $F\le1/(2h)$ on a shorter interval. By (6)–(8),
$$
                  \mathcal E'\le(h^{-1}+2C h^{-1/2})\mathcal E .
$$
The initial estimate $\mathcal E=o(h^2)$ is stronger than needed. Integration from a positive starting point and passage to zero give $\mathcal E=0$, again excluding any such component. It follows that $S=S_0$, so $k=k_0,m=0$ and $n=n_0$ by (1) and the potential.

## Propagation and closure

Each of the two positive proofs gives radial data with a round orbit on a nonempty open positive substrip. Interior elliptic continuation in the one-belt proof gives radiality in the entire connected positive interval. Radiality with $m=0$ on a strip gives $E_s=0$, so the angular tangent field, hence each round orbit, persists to its nonpolar endpoints. The negative-side arguments of that proof apply at every next turn. Every compact meridian subinterval avoiding the poles meets only finitely many turns by simplicity, so this procedure covers the whole surface off the poles.

Finally $E=e'(\theta)$ for a centered unit circle $e$ in a fixed plane, and $X=C(s)+R(s)e(\theta)$ by integration. Orthogonality forces $C'$ perpendicular to that plane. The imposed torus period gives $E(\theta+\gamma)=E(\theta)$, so $\gamma=0$ modulo $2\pi$. Thus every shift is induced by rotation about the same line, as claimed.


## A version covering rounded and separated pulses

The same conclusion holds with the following enlargement of the hypotheses. On each compact nonpolar meridian interval allow locally finitely many isolated simple turns, isolated higher-order zeros with $|R'|<1$, and closed intervals where $K=0$ and $|R'|<1$. At every nonsimple end require $R^4 |K|$ nondecreasing for a short distance into each adjoining nonzero interval. The two nonzero sides of an isolated higher-order zero need not have different signs.

In fact at such an end the circular data have $n\ne0$. The first positive argument applies there. In the nonzero-rate negative proof the only use of simplicity in the energy estimate with $\mu=R^4|K|$ is to have $\mu'\ge0$ on entering the strip, with $\mu(0)=0$ and $\mu>0$ in its interior. The same integrations give the result. On a whole flat interval with $P>0$ initially, (2) gives $(HV)_s=0$, so $V=0$, then $b=0$ and $(HW)_s=0$. Hence $P$ stays equal to its positive constant initial value, and continuity extends the argument to the far end. This treats a circular orbit starting within such an interval as well. The flat case with $|R'|=1$ is excluded here.
