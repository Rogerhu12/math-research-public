# The all-orders horizontal reduction and a global Cartier primitive for the Heegner differential

Let $p\equiv-1\bmod360$ be sufficiently large and $e=p+1$. Keep the fixed CM point, old character, elliptic parametrization and tangent used to define
$$
                  \alpha=dG,\qquad G(z)=\sum_{n\ge1}H_n z^n,\qquad H_1=0
$$
in the [divided Heegner coefficient formula](2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md). The characteristic-zero primitive is normalized by $G(0)=0$ and $z$ is the algebraic Gauss--Manin horizontal coordinate with the two CM eigenlines as axes. Its marked residue $\bar H_{e+1}$ is nonzero exactly when the finite rank-zero companion of the original coefficient-$225$ curve has length two. We give its complete horizontal coefficient system and a global integration by parts on the actual modular curve.

## One scalar in all the horizontal coefficients

Use the conjugate center $x^\sigma$ obtained by Frobenius on the full old level. In this subsection write $H_n^\sigma=\sigma H_n$. Choose the strict integral Honda parameter $u$ of the height-two deformation in the conjugate CM marking. The special formal group with its unramified quadratic embedding can be framed by the height-two Honda module with parameter $\pi=-p$: over the completed strict unramified base the two fundamental embeddings are conjugate, and one chooses the one for the target of relative Frobenius. Indeed the special fiber with that CM action is a height-one formal module over the unramified quadratic integer ring; over the algebraically closed residue field such modules of a fixed structure embedding are isomorphic. Its conductor-zero lift is the canonical CM lift. The choice fixes the signs in the next formula. Write $x=u^e/p$. In this normalization the horizontal Hodge coordinate satisfies
$$
             z^\sigma=c\,u L_1(x)/L_0(x),\qquad
             L_0,L_1\in W[[x]],\qquad
             \bar L_0=1-x,\quad\bar L_1=1 .                             \tag{1}
$$
Here $W$ is the strict unramified integer ring, and $c$ is a unit because both $du$ and the chosen $dz^\sigma$ are primitive differentials on the deformation space at the CM lift. The two CM axes agree under crystalline/de Rham comparison, so the only projective-coordinate freedom in (1) is this scalar. The coefficient proof of (1) is the even/odd Honda recurrence in [the full horizontal reduction, equation (4)](2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md). It is a statement about the framed one-dimensional deformation space; it applies to the present Morita factor independently of the weight or the elliptic map being tested. In particular it does not transfer a weight-one modular form into (1).

Write $G^\sigma(u)=\sum_{j\ge1}d_j u^j$. Since the transported $\alpha$ is integral, $j d_j\in W$. Project the formal identity to degrees congruent to $1\bmod e$, divide by $pu$, and set $y=x(L_1/L_0)^e$. The result is
$$
       \sum_{m\ge1}p^{m-1}c^{1+me}H_{1+me}^\sigma\,y^m
          =\frac{L_0(x)}{L_1(x)}
                 \sum_{m\ge1}p^{m-1}d_{1+me}\,x^m .                       \tag{2}
$$
Dividing by $pu$ is valid here because $H_1=d_1=0$ exactly. The right side is integral at all degrees. For $m=2$ the denominator $1+2e=2p+3$ is a unit; for $m\ge3$, $1+me<p^{m-1}$ shows $v_p(1+me)\le m-2$. After reduction only $m=1$ of the inner sum on the right survives. The series $y$ in $x$ has integral compositional inverse. Thus the left side of (2) has integral coefficients and reduces to
$$
          d_{e+1}\,x(1-x),\qquad y=x/(1-x)^{p+1}.                         \tag{3}
$$
Here $d_{e+1}=c^{e+1}H_{e+1}^\sigma$. This uses the vanishing linear term and the fact that $z^\sigma/u$ has only degrees divisible by $e$ in $u$.

For every $m\ge1$ we obtain
$$
 \overline{p^{m-1}c^{1+me}H_{1+me}^\sigma}
       =(-1)^{m-1}m\binom{(p+1)m}{m}\,\overline{c^{e+1}H_{e+1}^\sigma}.       \tag{4}
$$
Indeed $x(1-x)=y\,dx/dy$ in characteristic $p$. Integral Lagrange inversion for $x=y(1-x)^{p+1}$ gives coefficient $(-1)^{m-1}\binom{(p+1)m}{m-1}$ in $y\,dx/dy$. The displayed residue follows since $pm+1$ is always a unit. In particular (4) also applies at $p\mid m$. For every $1\le m<p$ the binomial residue is one. All the displayed normalized coefficients on this range are simultaneously units or simultaneously in the maximal ideal. For arbitrary $m$ the additional zero residues are exactly those forced by the factor $m$ and the base-$p$ carries in $m+pm$ when $\bar H_{e+1}\ne0$. The single scalar in (3) comes from the actual projected Heegner point and the vanishing of the *whole* first angular differential at the specified CM point. The equality is coefficientwise and does not require evaluation of the horizontal chart at the quasi-canonical lift.

## The primitive on the original elliptic curve

On the fixed neat old cover $X$, (1) of the divided coefficient paper has the form $\alpha=\Phi^*\omega_C$ for a fixed algebraic map $\Phi:X\to C$. Indeed each coefficient in the old sum is in $\mu_6\subset\mathcal O_K^\times$ and acts on $C$ by its CM automorphism. Use elliptic addition to sum these translates of $f\circ g_a$, then translate the result by a fixed point to take the CM center to the origin. Pullback of an invariant differential through elliptic addition gives the sum in (1) of that paper. The rational denominators of a fixed old test may first be cleared; doing so changes all residues only at finitely many primes. Outside finitely many places the map, the curve, and the finitely many points used below have good integral models.

Write $C:y^2=x^3+D_0$, $D_0=225$, $m=(p-1)/2$, and use bars for reductions. The Cartier operator on the differential $\bar\alpha$ is zero as a global differential. A rational primitive on the elliptic curve itself is
$$
      R_p(x,y)=\frac{1}{2y^p}\sum_{j=0}^m
              \binom{m}{j}D_0^{\,m-j}\frac{x^{3j+1}}{3j+1},
           \qquad dR_p=\frac{dx}{2y}.                                   \tag{5}
$$
Every denominator in the sum is a unit. The exponents $3j+1$ are below $2p$ and none equals $p$ since $p\equiv2\bmod3$. Differentiating (5) gives $(x^3+D_0)^m dx/(2y^p)=dx/(2y)$. The pole divisor of $R_p$ is exactly $p$ times the sum of the three nonzero points of $C[2]$. At infinity each numerator monomial divided by $y^p$ vanishes to order $3p-2(3j+1)\ge1$. At $x_0^3=-D_0$, the numerator before the factor $1/2$ is
$$
       x_0 D_0^m\sum_{j=0}^m\frac{(-1)^j\binom mj}{3j+1}
            =x_0D_0^m\frac{3^m m!}{\prod_{j=1}^m(3j+1)}\ne0.             \tag{6}
$$
The identity follows by integrating $(1-t^3)^m$ formally over $0\le t\le1$ over $\mathbf Q$, or by partial fractions, and then reducing. The local parameter $y$ at each such point vanishes simply. It follows that $R_p\circ\bar\Phi$ is a global rational primitive of $\bar\alpha$, with pole set contained in the reduction of the fixed finite set $\Phi^{-1}(C[2]\setminus\{0\})$. The order at each of those points is multiplied by its ramification index for $\bar\Phi$. This provides the primitive with its poles and normalization without solving a reduction-dependent linear system on $X$.

## Global residue formula with fixed supports

Here use $X$ for the curve and $T$ for an algebraic function providing a local parameter at the CM center $x_0$. Work first over the fixed number field of all old data, enlarging it once. Choose a point $z_0$ different from $x_0$ and outside the finite inverse image of the nonzero two-torsion. One may take $T$ to have its only pole at $z_0$, a simple zero at $x_0$, and fiber over zero reduced. For instance the complete linear system with pole bound $d[z_0]$ and prescribed first jet at $x_0$ separates values and first jets away from $x_0$ for $d>2g(X)+4$, by Riemann--Roch. A generic member then has the required property, after extension of the field if necessary. Use Riemann--Roch interpolation again to choose $I$ with its only possible pole at $z_0$, with $I(x_0)=1$ and $I=0$ at all other zeros of $T$. Apply the same fixed Galois conjugation to these data as to the CM center when placing them in characteristic $p$. All these properties persist away from a fixed finite set of primes.

At the chosen mark write $\alpha=g(T)\,dT$. Use the polynomial $D_p(T)$ of constant term one from the divided Hecke fiber (8) of the previous paper, normalized there by its constant Eisenstein coefficient. Define on the characteristic-$p$ curve
$$
                    K_p= I^{2p}\frac{\overline{D_p(T)}^2}{T^{p+2}} .
$$
Then the residue $c_p=[T^{p+1}]\bar g\,\overline{D_p}^{\,2}$ which tests $\operatorname{length}B_C=2$ satisfies the two global identities
$$
 \begin{aligned}
  c_p&=-\operatorname{Res}_{z_0}\big(K_p\,\bar\alpha\big),\\
  c_p&=\sum_{z\ne x_0}\operatorname{Res}_{z}
                   \big((R_p\circ\bar\Phi)\,dK_p\big),\\
  dK_p&=2 I^{2p}T^{-p}\frac{\overline{D_p(T)}}{T}
                            \,d\!\left(\frac{\overline{D_p(T)}}{T}\right).
 \end{aligned}                                                          \tag{7}
$$
In the second identity the only possible contributions are at $z_0$ and the fixed inverse images of the three nonzero two-torsion points. To verify this, $I^{2p}=1+O(T^p)$ at the center, and $\bar g=O(T^3)$ as in the divided coefficient calculation. Hence this factor changes no residue there. At other points of the same zero fiber $I^{2p}$ cancels the pole of order $p+2$, and $K_p$ has no other possible poles except at $z_0$. The residue theorem gives the first identity. The residue of $d((R_p\circ\bar\Phi)K_p)$ vanishes at every point, and $d(R_p\circ\bar\Phi)=\bar\alpha$. Applying the residue theorem once more gives the second identity, with the stated sign. The formula for $dK_p$ uses that both $I^{2p}$ and $T^{-p}$ are $p$th powers. Exact differentials have zero residues in every characteristic, including at the poles of order divisible by $p$ in (5).

Thus the single Heegner residue controls the all-orders reductions in (4) and is expressed by a global exact differential with a fixed set of polar marks. The degrees of $D_p$ and the pole orders of $K_p$ increase with $p$. Fixed polar support alone does not give a bound independent of $p$ on the values in (7).
