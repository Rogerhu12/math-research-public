# R4492 — The individual native first-orbit Fermat value has an explicit square class at every real cyclotomic embedding

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-individual-native-first-orbit-fermat-value-has-an-explicit-square-class-at-every-real-cyclotomic-embedding.md)。以下保留全部证明正文。

# The individual native first-orbit Fermat value has an explicit square class at every real cyclotomic embedding

Fix $q=19$ or $37$ and the cubic character $\nu_q$ belonging to the original rank-two curve. Let $p$ be sufficiently large and inert in $K=\mathbf Q(\sqrt{-3})$, $e=p+1$, $F=\mathbf Q(\mu_e)$, $H=F^+$, with the marked $\tau=[D\bmod p]$. Put
$$
 \beta_q={L(1/2,d\bar\nu_q)\over L(1/2,d)},\qquad
 A_q(p)={L(1/2,du^{-1}\bar\nu_q)\over L(1/2,du^{-1})},
 \qquad u=\tau/\bar\tau,\quad d=D/\sqrt N .
$$
In particular $A_q(p)=M_2/M_0$ contains the genuine moving numerator. For each of the two fixed cubic labels choose $b_q$ to be the positive $\sqrt[3]{q}$ or $\sqrt[3]{q^2}$ according to the reciprocity rule below. The final comparison on the fixed curve identifies the choice as $b_q=\sqrt[3]q$ in both cases. Write $q=\lambda\bar\lambda$, $r=\tau(\lambda)/\tau(\bar\lambda)\in\mu_e$, and put
$$
                    X_q(p)={\beta_q A_q(p)\over b_q^2}.
$$

Then $X_q(p)$ lies in $H$, and, whenever it is nonzero, its square class in $H$ is
$$
        [X_q(p)]=[2+r+r^{-1}]
        =
        \begin{cases}
        1,&(q/p)=1,\\
        [\,2+\zeta_e+\zeta_e^{-1}\,],&(q/p)=-1,
        \end{cases}                                                     \tag{1}
$$
where $\zeta_e$ is any primitive $e$th root. The second class is nontrivial and adjoins exactly $\mathbf Q(\mu_{2e})^+/H$. All finite places of $H$ above $p$ have local field $\mathbf Q_p$. At each such place $v$, use $v(p)=1$. For nonzero $X_q(p)$ the valuation is even, and its first nonzero residue satisfies
$$
              \left(\frac{\ \overline{p^{-v(X_q(p))}X_q(p)}\ }p\right)
                            =\left(\frac qp\right).                     \tag{2}
$$
In particular the product of the two individually normalized values at $19$ and $37$ is a square in $H$ if and only if $(19\cdot37/p)=1$ when both are nonzero. They are simultaneously nonzero outside the [known exceptional inert primes](../notes/2026-12-14-only-doubly-logarithmically-many-exactly-zero-marked-first-orbit-fermat-values-on-each-logarithmic-scale.md). Their valuations at the marked place are $2t_q$, with the original $t_q=\frac12v_p(\mathcal R_{q,p}(\rho^{-1}))$. Other embeddings can have different even valuations. Formula (2) specifies the sign of the first nonzero residue and does not bound its depth. A valuation of two at the *marked* place suffices for the whole usual-primary criterion.

### The fixed cubic eigenline

We use $s_q,Z_q,\xi_q$ from the [indefinite-curve comparison, (1)–(4)](../notes/2026-12-14-one-weight-one-artin-form-on-the-indefinite-shimura-curve-of-discriminant-three-times-the-prime-reads-both-original-fermat-colors.md). Recall that $s_q$ is nonzero at every prime under consideration and that $Y_q=\xi_q Z_q/s_q$ is real. It is a ratio of two toric periods on the **same translated vector** in ${\rm JL}({\rm AI}\,\tau)$ on the indefinite curve of discriminant $3p$. The toric characters are $\chi\nu_q^2$ and $\chi$, with $\chi=d\tau^{-1}$. The local degree factors, the CM differential and the determinant of the translating element coincide in numerator and denominator.

Take $\sigma\in G_F$. Since $3\mid e$, it fixes $K$, the two old cubic characters and the phase $\xi_q$. Its action on $\mu_{p^2-1}$ is some exponent $k=1+em$. Hence
$$
             \tau^\sigma=\tau\,(\omega^m\circ N)
$$
with $\omega$ the rational cyclotomic Teichmüller character. This is an identity of global finite characters: on good ideals it follows from $D(\mathfrak a)\overline{D(\mathfrak a)}=N\mathfrak a$, which determines the finite characters. The corresponding determinant twist of the eigenform is canceled on the torus by the opposite twist of the algebraic character $D\tau^{-1}$. The same compact and archimedean lines are carried to each other, by multiplicity one as in the indefinite-curve comparison. On a full determinant level this is multiplication by the finite character on determinant components. No factor from the translated determinant remains in the quotient, since both periods use the very same translate.

More concretely, write each normalized period as a sum of translate ratios $f(tg_q)/f(t)$ on the base CM orbit. This quotient is an algebraic function of the base CM point, as in the comparison. Conjugating the section contributes the same determinant factor at $g_q$ in both sums. Shimura reciprocity translates the CM basepoint and all its torus translates by the one idele $t_\sigma$, in the convention in which the conjugated CM point is represented by $t_\sigma$ times the original point. On reindexing the compact torus averages, their relative change is exactly $\nu_q^{-2}(t_\sigma)$. Principal ideles and the archimedean component do not affect this finite character. Thus
$$
                      \sigma(Y_q)=\nu_q^{-2}(t_\sigma)\,Y_q.            \tag{3}
$$
This also holds if $Y_q=0$. A convention using inverse reciprocity changes both the rule for $t_\sigma$ and the description of the cubic eigenline.

The cubic ring-class subextension cut out by $\nu_q$ is $K(\sqrt[3]q)$. Indeed $q=1\bmod9$ is a cube in $\mathbf Q_3^\times$, and $K(\sqrt[3]q)/K$ is cyclic of degree three, tamely ramified at the two places over $q$, and unramified elsewhere. It is anticyclotomic, so its cubic character is trivial on the diagonal rational ideles (conjugation fixes these and inverts the character). Its conductor divides $q$, giving a ring-class character; the split conductor ring class group is cyclic of order $(q-1)/3$ since $K$ has class number one and unit index three. This proves uniqueness. Moreover this nonabelian $S_3$ extension of $\mathbf Q$ meets the abelian field $F$ in $K$ alone. In particular its cubic character still has full order on $G_F$.

Choose $b_q$ to span the fixed eigenspace of this extension with character $\sigma\mapsto\nu_q^{-2}(t_\sigma)$ under the indicated reciprocity. The two nontrivial eigenvectors are precisely $\sqrt[3]q$ and its square up to factors in $K$. Both are real with the stated choice of roots. This description uses only the fixed CM reciprocity type and the original old label, so the same positive choice works for every inert $p$. By (3), $Y_q/b_q\in F$. Its reality gives $Y_q/b_q\in H$.

### A real square over the minimal angular field

Put $A=q-\overline{D(\lambda)}$. The explicit spherical mean of the same comparison yields
$$
       (q-1)^2s_q\overline{s_q}
                      ={(rA+\bar A)^2\over qr}.
$$
Indeed $s_q=(\tau(\lambda)A+\tau(\bar\lambda)\bar A)/
(\sqrt q(q-1))$ and $\tau(\lambda),\tau(\bar\lambda)$ are on the unit circle. The primitive same-vector formula there gives
$$
 X_q(p)={ (rA+\bar A)^2\over q^2r}\,(Y_q/b_q)^2
       =(2+r+r^{-1})\left[
             {rA+\bar A\over q(1+r)}\,{Y_q\over b_q}\right]^2.          \tag{4}
$$
Here $r\ne-1$ for all sufficiently large $p$: at the marked prime it reduces to $D(\lambda)/\overline{D(\lambda)}$ and $D(\lambda)+\overline{D(\lambda)}\ne0$ for a split prime $q>3$. The bracket in (4) is in $H$, since $r$ conjugates to $r^{-1}$ and $Y_q/b_q$ is real. Thus (4) proves the first equality in (1) without taking square roots separately in different completions.

In the cyclic norm-one group of order $e$ one has $r^{e/2}=(q/p)$. Indeed if $\alpha=\tau(\lambda)$ then $\tau(\bar\lambda)=\alpha^p$ and $\alpha^{p+1}$ reduces to $q\bmod p$. If $r=s^2$ with $s\in\mu_e$, then $2+r+r^{-1}=(s+s^{-1})^2$ is a nonzero square in $H$. For any two nonsquares $r_1,r_2$ with $r_1/r_2=s^2$ in $\mu_e$ and neither equal to $-1$, the ratio of their three-term expressions is the square of $(1+r_1)/(s(1+r_2))\in H$. For primitive $\zeta_e$ a square root is $\zeta_{2e}+\zeta_{2e}^{-1}$, with $\zeta_{2e}^2=\zeta_e$. The nontrivial automorphism of $\mathbf Q(\mu_{2e})^+$ over $H$ sends this root to its negative, since $e$ is even. This proves (1).

Finally $p=-1\bmod e$ splits completely in $H$. At every one of its places over $p$ the reduction of $r$ still has its full prime-to-$p$ order, and $2+r+r^{-1}$ is a unit. If $\bar r$ denotes that reduction in $\mathbf F_{p^2}$, then
$$
  \left((1+\bar r)^2/\bar r\right)^{(p-1)/2}
     =(1+\bar r)^{p-1}\bar r^{-(p-1)/2}
     =\bar r^{-(p+1)/2}=(q/p).
$$
Galois conjugating a root of unity only raises it to an exponent coprime to the even integer $e$, preserving the last sign. Equation (4) gives (2) after removing the even valuation of its square factor. At the distinguished place the fixed $b_q,\beta_q$ are units and the moving quotient has valuation $2t_q$ by the original full-primary comparison.

The [classical extreme-period formula](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md) concerns powers of the infinite-order Hecke character and a rational square at classical weights. The [definite first-orbit formula](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md) treats the product of both moving twists. Formula (4) concerns the individual native finite angular value itself in the growing real orbit field, with both the cubic descent and the real cyclotomic square class accounted for.

### Fixing the cubic root on the original elliptic curve

For both labels one has $b_q=\sqrt[3]q$ and $\beta_q\in\sqrt[3]q\,\mathbf Q^\times$. Consequently **(1) and (2) hold for $A_q(p)/\beta_q$ itself**. The change from this ratio to $X_q(p)$ is the fixed rational square $(\beta_q/\sqrt[3]q)^2$.

Indeed $D\bar\nu_q$ belongs to the rank-zero cubic $F_{q^2}$, whereas $D$ belongs to $F_1$. On the rational models $y^2=x^3-432m^2$ the positive real isomorphism from $F_1$ to $F_m$ sends $(x,y)$ to $(m^{2/3}x,my)$ and pulls its displayed invariant differential back to $m^{-1/3}\,dx/(2y)$. Passing to Néron differentials changes this by a nonzero rational factor. The central modular symbol of either of these rational elliptic curves divided by its real period is rational, and both are nonzero by the fixed rank-zero central evaluations. Taking $m=q^2$ gives $\beta_q\in q^{-2/3}\mathbf Q^\times=\sqrt[3]q\,\mathbf Q^\times$.

To determine the choice in (3), choose a single large inert $p$ with $19\cdot37$ coprime to $p^2-1$ and with both marked moving numerators nonzero. Such primes exist, for example in the positive-density progression $p\equiv2\bmod 3\cdot19\cdot37$ after removing the sparse exact zeros cited above. At a place of $K$ over either $q$, its inertia fixes *all* of $\mu_{p^2-1}$, the old coefficient roots of order dividing six, and the torsion of $F_1$ of order prime to $q$, since $F_1$ has good reduction there. We use inertia on the fixed elliptic curve, where the two period ratios admit the following common comparison.

On the lattice $\Omega\mathcal O_K$, write $D((a))=\epsilon(a)a$ and $\theta(a)=[a/\bar a]$. After conjugating the ideal in the low Hecke sum, its numerator $L_K(D\bar\nu_q,1)$ has lattice summand $\bar\epsilon(a)\nu_q((a))/a$. For the moving numerator use the [primitive first-orbit formula](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md) and the last section of the indefinite comparison: its summand is $\epsilon(a)\theta(a)\nu_q((a))/a$. Both have exactly the same $q$-weight in the same orientation. Splitting each lattice sum by its own conductor gives a sum of these finite weights times $E_1^*(\Omega a/m)$ with the same differential of $F_1$; an integer multiple $m$ of the conductor can be used, with any Euler factors for introduced primes restored. Only $3,q,p$ are needed. All introduced Euler factors away from the ramified $q$-character are fixed by the chosen inertia, as are the primitive passive denominators of conductors supported at $3,p$. The factor $\Omega$ is removed in each ratio. Equivariance of the torsion evaluations requires no choice of a frame from a ramified field: at a nonzero $m$-torsion point $P$ take $n>1$ with $n\equiv1\bmod m$. Then on the fixed elliptic model, with its fixed invariant derivation,
$$
           \partial\log\Psi_n(P)
             =nE_1^*(nP)-n^2 E_1^*(P)=(n-n^2)E_1^*(P),
$$
by the sigma multiplication formula. This gives an algebraic, Galois-equivariant description of each value in that differential.

For $\sigma$ in this inertia the action on $F_1[q]$ is multiplication by one unit $t_\sigma\bmod q$ of the split CM algebra. On the other division factors in both sums it is the identity. Reindexing the two primitive $q$-rows therefore acts by the same character $\nu_q(t_\sigma)^{-1}$ on $\beta_q$ and on $A_q(p)$. This argument uses the same elliptic curve for the two sums; it does not require a separate Shimura-curve frame to be unramified. On $\sqrt[3]q$ inertia acts by a character of exact order three, since $X^3-q$ is Eisenstein locally. From $\beta_q\in\sqrt[3]q\,\mathbf Q^\times$ and the nonzero identity $\beta_q A_q(p)/b_q^2\in H$ it follows that $b_q^2$ transforms as $(\sqrt[3]q)^2$ on inertia. Here $H$ is unramified at $q$ by the choice of $p$. Squaring is bijective on the cubic-character group, so the positive choice in (3) is $\sqrt[3]q$. That choice was independent of $p$, giving the assertion at every study prime of the theorem.
