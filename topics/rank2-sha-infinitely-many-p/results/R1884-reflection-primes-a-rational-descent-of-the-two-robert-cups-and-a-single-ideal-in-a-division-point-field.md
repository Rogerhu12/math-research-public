# R1884 — Reflection primes, a rational descent of the two Robert cups, and a single ideal in a division point field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-reflection-primes-a-rational-descent-of-the-two-robert-cups-and-a-single-ideal-in-a-division-point-field.md)。以下保留全部证明正文。

# Reflection primes, a rational descent of the two Robert cups, and a single ideal in a division point field

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and $A=K(\sqrt[3]{10})$. Let $c$ be a fixed complex conjugation and let $S_0$ be the old and study set, taken stable over $\mathbf Q$. Throughout $p$ is any sufficiently large good inert study prime, $b=p^a$, $R_a=\mathbf Z/b$, $O_a=\mathcal O_{K,p}/b$, and $T_b=E[b]$. We choose the auxiliary rational prime $q$ **inert** in $K$. Its square Frobenius in the fixed cubic construction gives a test over $\mathbf Q$. The first-order and secondary readings each have one scalar coordinate over $R_a$.

## Normalizing the actual two cubic columns

Let $z_\nu=e_\nu z_A$, for the two nontrivial characters $\nu$ of $\operatorname{Gal}(A/K)$, where $z_A$ is the original smoothed Robert class. The fixed cubic comparison gives two nonzero $x_\nu=e_\nu x\in A$, independent of $p$, with marked singular values $u_p(p+1)\iota_p(x_\nu)$ at the study place fixed by $c$, where $u_p$ is a common unit in $K_p$. The singular coordinate uses the invariant differential defined over $\mathbf Q$. Since $c$ conjugates both the cubic group and its scalar characters, it preserves each $\nu$-line. In particular $c(x_\nu)/x_\nu\in K^\times$ has norm one. Choose once and for all $d_\nu\in K^\times$ with $c(d_\nu x_\nu)=d_\nu x_\nu$, by Hilbert 90. Discard finitely many primes dividing these factors.

Each global relaxed $\nu$-summand is a free $\mathcal O_{K,p}$-line and is detected by its singular coordinate. Indeed its fixed rank-zero companion has zero usual $p$-primary group for these $p$; the finite-level Euler characteristic and duality give one free line, and the Robert coordinate is a unit. These statements are proved in [the fixed-field ideal calculation](../notes/2026-12-11-ideal-norms-in-the-fixed-robert-translation-field-for-the-one-sided-prime-test.md). Consequently
$$
                 z_\nu^+=u_p^{-1}d_\nu z_\nu,\qquad
                 x^+=z_\chi^+-z_{\chi^{-1}}^+
$$
are $c$-invariant classes on this realization. Equivariance at the chosen study place follows from the rational differential; equality there implies equality on the global line. Thus the two factors changing the relative normalization are fixed algebraic numbers, and there is only one common varying unit. The two new columns still split off jointly modulo the full usual group. We use these normalized columns in all the comparisons below.

## The inert auxiliary ray and its local contributions

Choose a marked rational Frobenius $\gamma$ acting as $c$ on $A$, on the fixed old ray and on $E[b]$, such that $q\equiv-1+b\pmod {pb}$. The place $\lambda=(q)$ of $K$ has residue field $\mathbf F_{q^2}$. There are three places of $A$ above $\lambda$. In this marking one of them, $w_0$, is fixed by $c$, the other two are exchanged, and $\operatorname{Fr}_{w_0}=\gamma^2$ on the unramified data. Require $\gamma^2$ to fix the $b$th roots of the $S_A$-units and the old principalizers in the fixed strict-dual construction. At $w_0$ require that the two evaluations of $z_\nu^+$ at $\gamma^2$ equal one fixed basis of $T_b^+=T_b^{c=1}$ over $R_a$.

Here all the prescriptions are compatible. Start with the actual order-two complex conjugation on the finite stable torsion and radical fields. Modify at depth $p^a$ in the CM Cartan to give the indicated determinant: reduction of the norm of $1+bv$ modulo $pb$ is $1+b\operatorname{Tr}(v)$. This modification can fix the old ray and radical data at precision $b$ by the same disjointness used for the split auxiliary primes (the new Cartan digit has trivial conjugation character and the $S_A$-unit translations have the cyclotomic character). The resulting square still fixes the roots required at precision $b$. In the further first-order translation group one can prescribe arbitrary simultaneous evaluations on the two columns and the usual group. If a marking is changed from $\gamma$ to $t\gamma$, its square changes its evaluation on any $c$-invariant column by $v+c v$, with $v$ the evaluation of $t$. This is onto the real line since $2$ is invertible. A first-order evaluation of $\gamma^2$ on an invariant column is itself real, by conjugation with $\gamma$; inner changes of representative have no effect on the evaluation as the square acts trivially on $T_b$. Thus the required values on the two columns are achieved without any condition on the usual group. These assertions are in finite normal quotients and give positive-density prime populations, with the same marked Chebotarev convention as in [the split density formula](../notes/2026-12-11-the-one-sided-vanishing-density-of-the-two-fixed-cubic-robert-cups-and-the-usual-primary-corank.md).

The ray character $\eta:G_A\to R_a$ at $w_0$, normalized to one on a compatible tame generator, is unique with this normalization and is locally zero on $S_A$. This follows from the ray exact sequence since $v_p(q^2-1)=a$, the units become $b$th powers there, and $p$ does not divide the old class number. The prescribed radicals of the principalizers ensure vanishing on old and study Frobenius. On this ray line $c\eta=q^{-1}\eta=-\eta$, because $w_0$ is fixed, arithmetic Frobenius of the residue quadratic extension raises the tame generator to $q$, and the character with its specified inertia value is unique.

Over $K$ set $S=S_0\cup\{\lambda\}$ and take the difference of the actual two cubic cups
$$
 X_q=\operatorname{Cor}_{A/K}(x^+\cup\eta)
    =\sum_{\nu=\chi,\chi^{-1}}\operatorname{sgn}(\nu)
       \operatorname{Cor}_{A/K}\big(z_\nu^+\cup e_{\nu^{-1}}\eta\big).
$$
Here the signs are $+1,-1$ in the displayed order; the equality is character projection under transfer. Each summand without sign is anti-invariant under $c$. At $\lambda$ they have the same primitive finite–tame evaluation, coming from $w_0$ only, and their other local evaluations vanish. Thus $X_q$ is locally zero. Multiplication by the CM endomorphism $\delta$ converts each anti-invariant class to an invariant one without changing its additive order. Since $2$ is invertible these classes descend uniquely to $H^2(G_{\mathbf Q,S},E[b])$. The two individual descended classes have the same primitive value in the rank-one $R_a$-module $H^2(\mathbf Q_q,E[b])$ by restriction and local duality; their difference descends to the locally zero subgroup. The local group has rank one since the rational Frobenius acts as $c$ on $T_b$ and the Weil pairing identifies the dual coefficient with $T_b$.

## Distribution of the square Frobenius and its secondary value

Write $Y_a$ for the strict old group over $K$ with coefficient $T_b$. The real part $Y_a^+=Y_a^{c=1}$ identifies via restriction with the strict group over $\mathbf Q$. The degree two is prime to $p$ globally and at all nonsplit places. The CM action gives $Y_a=Y_a^+\oplus\delta Y_a^+$ as $R_a$-modules, compatibly with arbitrary finite exponents. The old evaluation at $\gamma^2$ restricted to $Y_a^+$ is a uniform $l:Y_a^+\to T_b^+\simeq R_a$. Indeed each such homomorphism extends by scalars to $O_a$, then to the entire first-order module by the split-column and finite-duality result. The square adds its real trace, with factor two on the required real component. All fibers are equicardinal by multiplication by first-order lifts. Adding $\lambda$ leaves as strict group precisely $\ker l\oplus\delta\ker l$.

The restricted Poitou–Tate pairing of $X_q$ vanishes on $\ker l$ because the scalar local invariant is unchanged by $c$. On $\delta\ker l$ it is uniform on the entire additive dual. To see the latter assertion, fix a generator $y\in\delta\ker l$ at its correct order $b'\mid b$. Its smaller-precision lift exists by the old local and global $H^0$ vanishings. Take $c$-eigen cocycle representatives of $x^+$ and $y$ with signs $+,-$, using projection by $(1\pm c)/2$ on cochains for the order-two complex conjugation. On the old group over $A$ take $dh_y=x^+\cup_e y$; local triviality of $y$ and the prime-to-$p$ class number give such a primitive. Take it $c$-odd by the same projection. The fixed strict-dual calculation reduces the pairing to $\pm h_y(\gamma^2)$, since both first-order classes vanish at $w_0$, $\eta$ vanishes on $S_A$, and all other terms there are unramified. Ambiguity by the Kummer class of an $S_A$-unit is removed by the imposed square Frobenius splitting.

In the translation group take the same commutator $u=[t,v]$ as in the split calculation, where $x^+(t)=1$, $t$ vanishes on the strict group, $x^+(v)=0$, and the strict readings of $v$ are arbitrary. It fixes every first-order coordinate. Replacing $\gamma$ by $u\gamma$ inserts $u$ and $\gamma u\gamma^{-1}$ in its square. The two contributions to $h_y$ are equal. Indeed $c h_y=-h_y$ as a $\mu_{b'}$-valued cochain while $c$ acts by inversion on $\mu_{b'}$, so $h_y(cuc^{-1})=h_y(u)$ as an actual root-of-unity value. The extra conjugation by $\gamma c^{-1}$ acts trivially on both coefficient modules; its cross terms in the primitive formula vanish since $u$ has zero first-order readings. The secondary change is therefore $\pm2 e(1,v(y))$. The fixed basis vector $1$ is primitive, and its Weil functional together with the full $O_a$-linear variation of $v$ supplies all additive readings on $\delta\ker l$, including those of smaller order. Multiplication by each such commutator permutes the fixed first-order fiber. This proves uniformity without imposing any additional Selmer splitting on the prime population.

The exact probability of zero, with the indicated marks, is consequently
$$
 D_a=\frac{1}{|Y_a^+|^2}\sum_{l\in\operatorname{Hom}_{R_a}(Y_a^+,R_a)}
                                      |\operatorname{im}l| .                         \tag{1}
$$
Put $s=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ and write the strict group over $\mathbf Q$ with coefficient $E[p^\infty]$ as $(\mathbf Q_p/\mathbf Z_p)^s\oplus N_+$. As in the split computation its $b$-torsion is $Y_a^+$, and the nonzero localization of the rank-two rational Mordell–Weil group removes one corank. Averaging the minimum of the valuations of $s$ uniform scalars in $R_a$ gives
$$
       \lim_{a\to\infty}p^{a(s-1)}D_a
           =\frac{1-p^{-s}}{(1-p^{-s-1})|N_+|},\qquad
       D_1=\frac{1+(p^r-1)p}{p^{2r}},\quad
       r=\dim_{\mathbf F_p}Y_1^+.                                             \tag{2}
$$
If the usual primary group is infinite its corank is at least two by the rational $p$-parity theorem for this even-sign curve, so $r\ge3$ and $D_1<p^{-2}$. The split auxiliary computation had threshold $p^{-4}$ with two scalar coordinates at each stage. Neither threshold provides a lower estimate on its own arithmetic population.

## An independent base for the single norm ideal at depth one

Write $B=K(E[p])$, $M=AB$ and fix a nonzero real point $P\in E[p]$. The Cartan on $B/K$ is full by the inert local CM character, and $A\cap B=K$ by total ramification there. The normalizer of the Cartan on $B/\mathbf Q$ is $k^\times\rtimes\langle c\rangle$. The point field $U=\mathbf Q(P)$ is $B^{\langle c\rangle}$, of degree $p^2-1$. It depends only on $p,E,P$ and is independent of $\eta$, the auxiliary prime, and the cubic conductor.

Pick any nonzero $h:E[p]\to\mu_p$ with $c h=-h$, as an additive functional. In the two-norm calculation form the single cyclic field $L_h/M$ from the character $h(x^+)$, and its ideal $C_h$ from the norm equation for $\eta$. Then
$$
         X_q=0\quad\Longleftrightarrow\quad
           [N_{L_h/U} C_h]=0\quad\text{in }\mathrm{Cl}_{U,S_0\cup\{q\}}/p.       \tag{3}
$$
Indeed the locally zero class over $A$ lies entirely in the base cubic component since both companions have zero usual primary group. Its restriction to $M$ is an invariant tensor for $\operatorname{Gal}(M/A)$. Contracting with $h$ gives the scalar norm ideal over $M$ by the cyclic norm calculation. A single contraction detects this tensor: the Cartan action on $\operatorname{Hom}_{\mathbf F_p}(E[p],\mu_p)$ is the faithful irreducible representation with character $\det(\psi)/\psi=\psi^p$, and its orbit on $h$ spans the whole dual. Since $X_q$ and $h$ are both anti-invariant, this scalar ideal class is $c$-invariant. It is invariant under $\operatorname{Gal}(M/B)$ as well, by cubic strict descent with the Tate and root-of-unity markings in $B$. The norm to $U$ followed by extension back to $M$ multiplies it by $6$, a unit modulo $p$. This proves (3); the set of primes inverted is the full inverse image of the single rational $q$. There is no second rational auxiliary prime in this calculation.

For ordinary ideal norms this degree reduction is sharp for the faithful Cartan pair of characters. A subgroup of $\operatorname{Gal}(B/\mathbf Q)$ with a nonzero invariant vector in this representation intersects the Cartan trivially, so has order at most two. A norm to a subfield with larger stabilizer therefore annihilates the native isotypic component identically. In particular ordinary norms to a fixed bounded-degree subfield cannot detect its vanishing as $p$ grows. Formula (3) leaves the problem of estimating a single relative ideal over the independently specified point field. No lower bound surpassing the threshold in (2) at infinitely many study primes has been proved here.