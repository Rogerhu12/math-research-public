# An alternating opposite matrix and a stronger lower bound at the isolated nonreal cubic contact

We give a reciprocity law for arbitrary primes $q\ge5$ at which $2$ is a cube, then apply it to [the opposite linear system](R2119-a-linear-system-on-the-opposite-primes-with-one-variable-per-split-prime.md) and [the simultaneous comparison of both supports](R2119-coupling-both-supports-by-the-same-choices-of-cubic-roots.md). In the application $3\parallel p+1$, $m=\pm1$ represents $(p+1)/3\bmod3$, and the integral actual B2 point on the odd pure cubic unit line has
$$
                   J=6912c^3D,\qquad D=1-c^3 .
$$
Use the hypotheses of those calculations, including the same orientation, opposite product $L$, and prime set $\mathcal P=\{p\}\cup\{q:q\mid L\}$.

For any finite list of distinct primes $q\ge5$ at which $2$ is a cube use
$$
       F=\mathbf Q(t),\qquad t=\sqrt[3]2,\qquad
       M=\mathbf Q(\omega),\qquad K=FM,\qquad
       \sigma\in\operatorname{Gal}(K/M),\quad \sigma t=\omega t.
$$
Choose a linear factor at each $q$ in $F$ and a generator $\alpha_q$ of that prime with norm $q$. Put
$$
       B_q^*=\sigma^2\alpha_q/\sigma\alpha_q,\qquad
       q\equiv\pm2^{m_q}\bmod9,\qquad m_q\in\mathbf F_3 .
$$
Use the exponent $\ell_q$ of the cubic residue symbol with respect to $\omega$ at one prime of $K$ over the chosen factor. Let $f_q$ count these primes, one for inert $q$ in $M$ and two for split $q$. Since $\bar B_r^*=(B_r^*)^{-1}$ the two choices give equal exponents on these elements. Define a matrix over $\mathbf F_3$ by
$$
                       A_{qr}=f_q\ell_q(B_r^*)+m_q m_r .            \tag{1}
$$

**Theorem.** For every such choice $A$ is alternating. In the original application take the factors selected by the same actual norm representative as in the opposite system. Then
$$
                    Ah=0,\qquad h_p=m,\qquad h_q=v_qL\bmod3
                                                  \quad(q\mid L).
                                                                    \tag{2}
$$
If $L$ has an odd number of distinct prime factors then $A$ has nullity at least two, in particular zero Pfaffian. There is also a restriction which needs no root selections:
$$
       \#\{q:q\mid L,\ q\mid c^2+c+1,\ p\notin\mathbf Q_q^{\times3}\}
                                                          \ne 1.    \tag{3}
$$
Every split $q\mid L$ with $p$ locally cubic satisfies
$$
                      q=x^2+27p^2 y^2,\qquad x,y\in\mathbf Z,
                           \qquad q\ge27p^2+1.                      \tag{4}
$$
Thus (4) applies in particular to the unique prime of $L$ dividing $c^2+c+1$ if there is exactly one. Other opposite primes and the entire direct support may still be present.

## 1. A one-dimensional local pairing

Write $B(x)=\sigma^2x/\sigma x$. On the completion of $K$ at its unique prime above three, write $\langle u,v\rangle$ for the exponent of the cubic Hilbert symbol, with the convention that away from three a unit in the first slot and uniformizer in the second give the cubic power residue exponent. Consider
$$
                   (x,y)\longmapsto\langle B(y),x\rangle
                                            \quad(x,y\in\mathcal O_{F_3}^\times),
$$
where $F_3=\mathbf Q_3(t)$. This is symmetric. Indeed the adjoint of $\sigma$ for the alternating pairing is $\sigma^2$ since $\sigma$ fixes $\omega$, so the operator $\sigma^2-\sigma$ in additive notation is skew-adjoint.

The space of units of $F_3$ modulo cubes has dimension three, by the local unit group structure and the absence of $\mu_3$ in this degree-three field. Its norm map to rational three-adic units modulo cubes is nonzero, as $N(1+t^2)=5$. The two-dimensional kernel has basis
$$
                              t-1,\qquad 1+3t .
$$
Indeed their norms are $1,55$, both cubes at three. The first class equals $[3]$ since $(t-1)(1+t)^3=3$, and is nonzero since $\mathbf Q_3(\sqrt[3]3)\ne F_3$ by independence of $[2],[3]$ over $\mathbf Q_3(\omega)$ (use valuations for $3$ and the quadratic norm for the noncube $2$). Its image by $B$ is trivial modulo cubes. In contrast
$$
                 B(1+3t)=1+\theta^3 t/(1+3\omega t),
                                \qquad\theta=1+2\omega ,
$$
defines a nontrivial unramified cubic. Substitution of a cube root $1+\theta z$ gives the separable irreducible residue equation $z^3-z=-1$ over $\mathbf F_3$, since $t$ reduces to $-1$. This proves independence. The latter unramified class pairs trivially with every unit. Hence the displayed symmetric pairing vanishes on the norm kernel in both variables. It factors through the one-dimensional rational unit norm space, with the same proportionality constant for all $x,y$.

## 2. Computing the reciprocity law including the diagonal

Apply cubic Hilbert reciprocity to $(B(\alpha_r),\alpha_q)$ over $K$. Its contribution away from three is
$$
                       f_q\ell_q(B_r^*)+f_r\ell_r(B_q^*) .           \tag{5}
$$
Indeed the positive valuations of $\alpha_q$ contribute the first term. The divisor of $B_r^*$ is the difference between the translates by $\sigma^2$ and $\sigma$ of the divisor of $\alpha_r$. The first-slot valuations therefore contribute the exponent on $\sigma^2\alpha_q/\sigma\alpha_q$ at the original primes over the selected factor of $r$, by alternation and transport of residue symbols. These two computations hold also at $r=q$ because the three translates of the selected factors are disjoint. All other finite places outside three have two units, and the complex places contribute zero.

Section 1 shows (5) is a constant times $m_qm_r$. To calibrate use $q=r=5$, $t\equiv3\bmod5$, and $\alpha_5=1+t^2$. The ratio $B_5^*$ reduces to $(1-\omega)/(1-\omega^2)=-\omega$ and its residue exponent is $-1$ since the exponentiation uses $(25-1)/3=8$. Thus (5) is one modulo three and $m_5^2=1$. Consequently
$$
                   f_q\ell_q(B_r^*)+f_r\ell_r(B_q^*)=m_qm_r .
$$
This proves alternation of (1).

## 3. An orthogonality relation on just the nonreal factors

For the actual selection we have $f_q\ell_q(\omega)=m_q$ by reduction modulo nine. Also $\sum h_qm_q=1$, since $m_p=m$ and $L$ is a local cube at three by [the forced orientation](R2119-the-forced-ternary-orientation-on-the-odd-pure-cubic-unit-line.md). Thus (1) of the opposite system, evaluated directly at the selected factors and multiplied by $f_q$, is precisely (2). The nullity claim follows from even rank and $h\ne0$.

For each $q\mid L$ put $s_q$ equal to the exponent of $c$ relative to $\omega$ at the chosen prime. At an inert prime $s_q=0$. Let $U$ be the sum of the actual Dirichlet components on the split direct support, as in the simultaneous comparison. Its first equation (2), expressed at the selected prime of each $q\mid L$, gives
$$
              A_{qp}=f_q\ell_q(\omega^m B_p^*)
                          =-U(q)+f_qs_q\ell_q(p) .
$$
Here the residue degree of the selected prime multiplied by $f_q$ equals two, and the change in the exponent of $B_p^*$ under a change of root is already included in the selected symbol. By alternation $h^{\mathsf t}A=0$. Since $L$ is a local cube at all the direct defects by (5) of the forced orientation, $U(L)=0$. Therefore
$$
                         \sum_{q\mid L} h_q f_q s_q\ell_q(p)=0 .     \tag{6}
$$
Only primes dividing $c^2+c+1$ contribute since $c^3\equiv1\bmod q$. Such primes here are split and $s_q\ne0$, as $q\ne3$. Their contributions are independent of all choices, since conjugation changes both $s_q$ and $\ell_q(p)$ in sign. A nonzero summand occurs exactly when $p$ is locally noncubic. This proves (3).

## 4. Removing every unit ambiguity from the split Frobenius

Use the models of the forced orientation,
$$
       B:y^2=x^3+3cD x +D(1-2c^3),\qquad
       A_C:y^2=x^3-D/L^2,\qquad B[p]\simeq A_C[p].
$$
Suppose $q\mid L$ is split and $p$ locally cubic. So is two, and hence $D/L$ is a local cube by (5) of that result. Put $h=v_qD=v_qL$ and remove $q^h$ from $D,L$ to give units $D_0,L_0$. On the reductions after scaling by $q^{h/6}$ and $q^{-h/6}$, respectively, the two constants are $-D_0$ and $-D_0/L_0^2$. Their product is a sixth power. The linear coefficient on the first reduction vanishes.

Identify each special curve geometrically with $A_1:y^2=x^3+1$. A Frobenius lift fixing $q^{1/6}$ has the two operators $\eta_1\Pi,\eta_2\Pi$ on $p$-torsion, where $\Pi\in\mathcal O_M$ is Frobenius of $A_1$, and the two sixth-root twist factors satisfy $\eta_1\eta_2=1$ by multiplicativity and the product just computed. The opposite inertia exponents force the intertwiner to be conjugate-linear on the common CM field modulo $p$, since $3\nmid h$. This is the split calculation of [the Cardano comparison](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md), §3. Thus $\overline{\eta_1\Pi}=\eta_2\Pi\bmod p$ gives $\bar\Pi=\Pi\bmod p$.

The curve $A_1$ has full two-torsion over $\mathbf F_q$ by splitting and full three-torsion by the same splitting and cubeness of $2$, using the points $(0,1)$ and $(-(\sqrt[3]2)^2,\sqrt{-3})$. Therefore $\Pi\equiv1\bmod6\mathcal O_M$. Indeed its difference from one kills the six-torsion and factors through multiplication by six on the ordinary CM curve. Write $\Pi=1+6(a+b\omega)$ with $a,b\in\mathbf Z$. The congruence modulo $p$ forces $p\mid b$. Taking norms gives $q=(1+6a-3b)^2+27b^2$, with both terms nonzero since $q$ is a prime greater than three. This proves (4).
