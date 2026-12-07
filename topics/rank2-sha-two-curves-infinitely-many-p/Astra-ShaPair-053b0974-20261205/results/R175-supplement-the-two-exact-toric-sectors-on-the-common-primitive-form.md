# The two different toric characters in the marked tests on the common form of level 548

**Status: proved.** This identifies the exact two original toric sectors and their operators; it supplies no simultaneous nonvanishing assertion.

Keep the conventions of [R175](R175-both-original-mellin-derivatives-on-one-primitive-cm-tangent.md). Write $K=\mathbf Q(i)$, $\delta=11-4i$, $d=137\cdot 219$, $j=3$, $l=73$, $c=4j\cdot137$, $z_*=i/(4d)$, and $\epsilon=\chi_{-4}\chi_{137}$. The primitive form is $G=\theta_{\eta_\delta}$, of nebentype $\epsilon$, and $F=H_{\pm,m}$ is either of its two original pure branches at nonnegative integral weight parameter $4\mid m$. Its weight is $k=m+1$. The following calculation also holds for either ordinary stabilization at a split study prime prime to $2d$. At the places $3,73$ it exhibits the two actual marked tests of R175 as the sectors
$$
       (1,1),\qquad(\chi_{-3}\circ N,\ \chi_{73}\circ N).
$$
The second factor is the quadratic character of the ratio of the two split coordinates. We specify the unaveraged constants before identifying the sectors.

## The two complete finite orbits

Write $u=-(4\cdot219\cdot37)^{-1}\pmod{137}$,
$a(n)=e_{137}(un)\epsilon_2(n)$, with $\epsilon_2(n)=1$ for $4\mid n$ and $-1$ otherwise. Write $M_a$ for the coefficient multiplier and $V_tF(z)=F(tz)$. Set
$$
\begin{split}
 E_3F(z)&=F(z)-F(z+1/3)-F(z+2/3)+3^k F(9z),\\
 E_{73}F(z)&=\sum_{b\bmod l}\chi_l((cb)^2+1)\,F(z+b/l)
                         +l^kF(l^2z).
\end{split}                                                     \tag{1}
$$
The zero values of $\chi_l$ are included. The exact fixed operator of R175 obeys
$$
      K_* B_*(m)F=-\frac{K_*}{288}\, M_a E_{73}E_3F,
                 \qquad K_*=-4\cdot 288/\sqrt{438}.             \tag{2}
$$
This is an identity of forms, evaluated with the original $z_*$ marking. In particular the factor $1/288=1/(4\cdot72)$ remains in its comparison to the original unit Mellin series.

Indeed $\epsilon_3(n)=-1/2+(3/2){\bf1}_{3\mid n}$ on the R175 Gaussian norms. Inertness of 3 makes $3\mid N\alpha$ equivalent to $\alpha\in3\mathbf Z[i]$, and $\eta_\delta(3)=(3\mid137)=-1$. Thus $M_{\epsilon_3}F=-\tfrac12(F+3^kV_9F)$. The exact Hecke equation at 3 reads
$$
     F(z)+F(z+1/3)+F(z+2/3)+3^k F(9z)=0.
$$
It follows from $a_3=0$ and $\epsilon(3)=1$, by taking $T_3 F$ at $3z$. Consequently $M_{\epsilon_3}F=-E_3F/4$. This step retains both opposite entries; it suppresses odd characters by their opposite signs and suppresses the constant character by $T_3 F=0$.

In R175 the formula
$$
 L(n)=\frac{1}{72}\sum_{t\bmod l}\chi_l(t(t-1))
                       e_l\!\left((t-1/2)n/(2i_l\cdot3\cdot137)\right),
                    \qquad i_l=46,
$$
also gives $L(0)=-1/72$, by the quadratic sum. Putting $t=1/2+2i_l\cdot3\cdot137\,b$ shows that $72M_L$ is the finite translation sum in $E_{73}$, since $\chi_l(-1/4)=1$. The supplementary $V_{l^2}$ in R175 is exactly the infinity term: $\eta_\delta(73)=(73\mid137)=1=\epsilon(73)$. Finally $M_{\epsilon_3}$ commutes with $V_{l^2}$, since $l^2\equiv1\bmod3$. This proves (2) in the indicated order. The multiplier $M_a$ reads the final index. In particular one does not interchange its additive translation at 137 with an uncompensated degeneracy.

Here are the labels at the marked curve. The common parent of the two stars is $3l z_*=i/(4\cdot137)$. A rational translation $v/N$ occurring in $M_a$ has $N\mid4\cdot137$; on the parent it adds $3l v/N$, which vanishes modulo both star primes. In particular the old 137 mark of the parent is $219 u=-(4\cdot37)^{-1}\bmod137$, exactly the R165 horizontal mark. For finite indices $a_3,b$ the combined additive label on the parent is $la_3+3b\bmod3l$. At 3 the four lines in the residue algebra $\mathbf F_9$ have representatives $4\cdot137\cdot l a_3+i$ and $1$ for infinity, modulo rational scalars. Their norm characters are $+,-,-,+$ in the order in (1), since their finite norms are $1+(4\cdot137\cdot l a_3)^2$. This is the quadratic character on the simply transitive $\mathbf F_9^\times/\mathbf F_3^\times$. At $l$ the two coordinates give the nonaxis slope
$$
      s_b=(cb+i_l)/(cb-i_l),\qquad s_\infty=1 .
$$
The two axes have zero weight. The other 72 slopes run over $\mathbf F_l^\times$ once, and $\chi_l(s_b)=\chi_l((cb)^2+1)$. In either star the classical infinity value is $\epsilon(r)r^k F(r^2z)$ relative to a finite value; both nebentype values equal one here. In the mixed finite/infinity cells the isogeny at the other prime acts by an invertible diagonal change of coordinates: for instance $V_9$ multiplies both the $l$-numerator of the shift and its imaginary coordinate by 9. Their ratio stays $s_b$. Equivalently the two local isogenies commute on the other prime's Tate module with its transported marking. The common projective image of $i$ has trivial value under both quadratic characters, since $N(i)=1$ and $\chi_l(-1)=1$. Formula (2) uses the complete orbits before removing any common stabilizer. The original 137 test is unramified at both places; the original vector and all its 2- and 137-operators there are spherical, and the level-zero CM parent is fixed by both compact tori. This gives its trivial pair of characters.

## The rest of the marking and the ordinary tangent

If a full ring-class interpretation is used, the quadratic genus extension matching these two local tests is $\tau=(\chi_{-3}\chi_{73})\circ N_{K/\mathbf Q}$. Its 2-component is unramified with value $-1$ at $1+i$. At 137 the horizontal eigencharacter is the same $\eta_{\bar\delta}$ as in the R165 selector: in the parent lattice the reduction of the lower-right coordinate of $a+bi$ is $a-37b$. At 2 put the original dyadic factor next to $F$ before performing the two stars: this is allowed because both square degeneracies are odd squares and preserve the norm classes modulo four. It reads $-1+2\cdot2^m V_4$, since $\eta_\delta(2)=1$. The horizontal translation at 137 remains outside, as in (2). Apply the fixed local table of the [full R165 toric projection](R165-supplement-the-full-finite-toric-projection-of-the-two-original-operators.md) at the conductor-four base. In its normalization the $j=0,2$ entries are $(\epsilon_h/2,1/2)$ for the given genus extension and $(1/2,1/2)$ after the remaining genus twist $\chi_8\circ N$; here $\epsilon_h=(\chi_{-3}\chi_{73})(2)=-1$. The common normalized adelic translation attached to $2^mV_4$ has factor $1/2$. Thus the two resulting local evaluations are $1,0$. The hypotheses of that table are unchanged: the horizontal numerator $R$ is $0\bmod4$, the coefficient of the local lattice is $4$ times an odd unit, and the primitive $\eta_\delta(1+i)=+1$. Its $j=0,2$ entries are independent of this last sign. The square 4 has trivial passive odd diamond factors. The underlying order of conductor four in $K$ has class number two. Consequently the two stars do not leave a hidden sum of base genus twists. In the $T$-period convention $\int F(tg)\xi^{-1}(t)\,dt$, the selected character is $\xi=\theta_1^{m+1}\eta_{\bar\delta}^{-1}\tau$ in unitary normalization, where $\theta_1$ is the unitary CM character of $E_1$. Indeed its central restriction matches the nebentype and its finite types are exactly those just calculated; the only remaining finite choice was the conductor-four character separated by the dyadic table. For example the two base-change characters on the $+$ family are $\theta_{30003}^{-1}$ and $\theta_{219}^{-(2m+1)}$, and on the $-$ family they are $\theta_{219}^{-1}$ and $\theta_{30003}^{-(2m+1)}$, up to simultaneous complex conjugation of the unitarized convention. Here $\theta_e=\theta_1(\chi_{-e}\circ N)$ for these two odd twists, interpreted through the original CM twist on $K$. This describes the characters of the two factors; (2) and R175, with their specified old scalars, give the actual signed evaluations.

For the dyadic calculation write $s=(-1)^{m/4}$. In the unitary local model the unramified inducing character changes at 2 by $\mu_m(2)/\mu_0(2)=s$: the normalized CM value at $1+i$ is an odd eighth root of unity. The factor $\xi_m^{-1}/\xi_0^{-1}$ is trivial on $\mathcal O_{K,2}^{\times}$ (the finite CM values there lie in $\mu_4$) and has value $s$ at $1+i$. On the $j=0$ chart with $z$ odd, $N(1+zi)=1+z^2$ has valuation one and $1+zi$ has $(1+i)$-valuation one, so the two new factors multiply to $s^2=1$. On its even-$z$ part both are one. On the $j=2$ support $z\in4\mathbf Z_2$, the only extra unramified translate factor is $\mu_m(4)/\mu_0(4)=s^2=1$. Thus the two table entries used here hold for every $4\mid m$, including $m\equiv4\pmod8$.

All coefficient identities on ordinary branches extend from weights $m\in(p-1)\mathbf Z_{>0}$ by continuity on the original weight disk. For either $r=3,73$, $r^k$ in (1) means $r(1+T)^{\ell_p(r)}$. In particular the derivative of these changing operators cancels in the difference of the two equal weight-zero stabilizations when $\chi_{137}(p)=1$. With $\phi^*\omega_*=dz$ and Igusa frame $\phi\iota$ exactly as in R175, the second test on $D_{137}$ therefore still equals $-b_0^{-1}\Omega_p d_0 M'_{219}(0)$; the first equals $b_0^{-1}\Omega_p M'_{137}(0)$. Here $b_0=1/(2\sqrt2i)$ and $d_0$ is R175's fixed nonzero algebraic constant.

The three quadratic self-twists of the Klein form are $\chi_{-4},\chi_{137},\chi_{-548}$. At 3 each is unramified and trivial on the norms of $K_3^\times$, whose valuations are even. At 73 the characters are all trivial because $73\equiv1\bmod4$ and $(73\mid137)=1$. In particular their pullbacks by the determinant preserve both displayed compact toric types. Away from the tame bad primes the common Hecke algebra also commutes with both compact tori. Neither these twists nor these Hecke operators identify the two marked tests. The two local character projectors are orthogonal away from $2,3$, where their finite orbit sizes are invertible. Knowing the nonzero primitive eigenform, or a different toric character's period, does not give a simultaneous nonvanishing implication for the two signed evaluations.
