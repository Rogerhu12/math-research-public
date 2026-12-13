# R2865 — Arbitrary independent physical pair values at every large study prime while both axes vanish and the complete mixed sum retains its law

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-arbitrary-independent-physical-pair-values-at-every-large-study-prime-while-both-axes-vanish-and-the-complete-mixed-sum-retains-its-law.md)。以下保留全部证明正文。

# Arbitrary independent physical pair values at every large study prime while both axes vanish and the complete mixed sum retains its law

Use $K=\mathbf Q(\sqrt{-3})$ and the curves $A,B,C$ of coefficients $225,2025,25$. Keep the full diagonal-unit tables $T^d,S^d$ of [the simultaneous unit pairs](../notes/2026-12-13-simultaneous-unit-pairs-at-prescribed-positions-in-the-full-two-conductor-sum-with-its-exact-conditional-primary-law.md), for $d=q,qr$. Thus $S$ has the form
$$
             S_j=T_j+\eta\sqrt{-3}\,(T_{j+t(\beta)}-T_{j-t(\beta)})
$$
with fixed $\eta\in\{0,1\}$ and $t(s)$ marking the reduction of $s/\bar s$. Choose $\gamma=1$ or $\sqrt{-3}$ so that $\gamma(S_j+S_{-j})$ is rational, by the real-sign reflection. The sign is the same at both supports by use of the same real origins and the same two old tests. A fixed old clearing may also be included in $\gamma$. Only integrality at the study place is needed.

**Theorem.** For each $h\ge1$ there are fixed $\eta,\beta$ and $\alpha_1,\ldots,\alpha_h$ with all the generators at distinct split rational primes, such that for **every sufficiently large** study $p$ of either type and every $m=p^a$ the following hold. Mark the two order-$m$ angles with values in $R=\mathbf Z/m$. Choose arbitrary positions of these $h+1$ slopes in both angles. Independently choose arbitrary $z_1,\ldots,z_h\in R$.

There is a positive-density set of regular split $q$, and for each of these a positive-density set of regular split $r$, with the prescribed positions and
$$
                 \gamma(S^{qr}_{t(\alpha_i)}+S^{qr}_{-t(\alpha_i)})
                                    \equiv z_i\bmod m\qquad(1\le i\le h).   \tag{1}
$$
Here $q$ can be chosen before prescribing the values $z_i$. At both primes the first obstruction on the **entire** usual $m$-Selmer group vanishes. With $x_j,y_j$ the two projected labels, put
$$
                       M=\sum_{j\in D_{qr}} x_jy_j S^{qr}_j .
$$
The two complete individual linear sums are zero modulo $m$. For each such $q$, even conditional on (1) in the Frobenius sets constructed below, the truncated valuation of the complete sum $M$ has natural density law
$$
                 \min\{a,v+\nu_a Z\},\qquad Z\text{ uniform in }R,\qquad
      v=\tfrac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|                         \tag{2}
$$
with $v=\infty$ if the primary is infinite. For example one may take the positions $(1,i)$ and prescribe every one of the $h$ individual pair contributions to $\gamma M$. This controls values, beyond their property of being units. The support sizes of the full tables still grow.

## Separate new systems for one common even reading

Start with the infinitely many retained short conductors used in [the newform argument](../notes/2026-12-13-genuine-newforms-on-a-fixed-physical-cm-slope-and-unit-readings-at-short-conductors-for-many-distinct-order-primes.md) on which the primitive large-order Fourier component of $T$ is nonzero. Choose a fixed split prime generator $\beta$ outside the old support. Its label generates the large prime quotient for all but a negligible set of the short conductors. Indeed if $p_0=P^+(q-1)>X^{3/5}$ at $X/2<q\le X$, failure forces $q$ to divide $N(\beta^n-\bar\beta^n)$ for $n=(q-1)/p_0\le X^{2/5}$. The total logarithmic size of these nonzero integers is $O_\beta(X^{4/5})$, whereas the short family has order $X/\log X$ members on the dyadic interval. Here we use [the retained short family](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md) before the newform selection, whose large-factor exponent is even greater than $2/3$. If the even part at the primitive component vanishes, the odd part there is nonzero and the difference of the two translations makes it an active even part. Hence one choice of $\eta$ gives nonconstant even readings for infinitely many $q$.

For a variable split prime generator $\alpha$ of norm $l$, apply the [fixed weight-two systems](../notes/2026-12-13-the-fixed-weight-two-system-at-every-squarefree-conductor-and-the-exact-new-prime-residue-of-an-entire-old-angular-moment.md) to the rational readings
$$
                          Y_\alpha(d)=\gamma(S^d_{t(\alpha)}+S^d_{-t(\alpha)}).
$$
This uses only the slopes from $\alpha,\bar\alpha$ and their products with $\beta,\bar\beta$. We have
$$
      Y_\alpha(q)=\sum_\nu k_\nu a_q(f_\nu),\qquad
      Y_\alpha(qr)=\sum_\nu k_\nu(a_q(f_\nu)-h_q)(a_r(f_\nu)-h_r),           \tag{3}
$$
where $h_s$ is the common rational horizontal term of that result. The first identity uses $\sum k_\nu=0$. The level away from $l$ divides a fixed integer $N$, and the moving level is only $\Gamma_0(l)$ with unramified central character there. Indeed the moving map marks only its cyclic kernel and all additional level from $\beta$ is fixed. Thus the $l$-new terms are Steinberg up to unramified twist. They are non-CM and cannot be twists of old terms, by their monodromy. A character relating any two such new terms, allowing coefficient conjugacy, is unramified at $l$ by the conductor of a ramified twist of Steinberg. Away from $l$ it has uniformly bounded conductor. For example its square is a quotient of central characters with conductors dividing $N$, and a ramified twist at a good prime is impossible. At a fixed place the conductor of a character with bounded-conductor square is bounded, by the open image of squaring on local units.

Choose a fixed modulus $N_0$ divisible by all these bounded conductors, by the old levels needed for $Y_1$, and by the discriminant of $K$. Pass to one fixed reduced class $c\bmod N_0$ still containing infinitely many nonconstant even samples. For clarity the prime support of $N_0$ can be restricted to the fixed bad and level primes. For the differences $Y_\alpha-Y_1$ the old terms belong to a single fixed finite-dimensional system. On more samples than its dimension, prescribe by the split Chinese remainder theorem an $\alpha$ with a nonzero difference at one sample and zero differences at all the others, in turn. Use degree-one primes in the ray classes with distinct norms avoiding any given finite set. The diagonal sample matrix forces at least one choice with a nonzero total new contribution at a sample. Repeat with fresh levels to obtain $h$ choices. At each one group the new terms by finite twists over the algebraic closure. At least one twist group, with representative $f_i$, has
$$
                K_i(c)=\sum_{f_\nu=f_i\otimes\chi_\nu}
                                         k_\nu\chi_\nu(c)\ne0.           \tag{4}
$$
Here duplicate systems are combined, and the sum uses the indicated embedding of coefficients. The representatives for different $i$ lie in different twist and Galois orbits, since their monodromy primes differ.

## Perfect groups inside the coefficient systems

Take one non-CM representative from every orbit under twisting and Galois conjugacy among the finitely many systems of (3). Use [Loeffler, Theorem 3.4.2](https://arxiv.org/pdf/1411.1789) on those representatives. For all sufficiently large $p$, the simultaneous image contains the full product of the norm-one groups
$$
                     \prod_f\prod_{\lambda\mid p}
                                 \mathrm{SL}_2(\mathcal O_{F_f,\lambda}),
                                                                            \tag{5}
$$
in suitable bases, with cyclotomic character one. Here $F_f$ is the fixed field of the inner twists. All these coefficient rings are unramified and the quaternion algebras split at the retained primes. Indeed the openness in the theorem gives the entire local compact factors outside a fixed finite set. The Tate or dual conventions may be exchanged, since this inverts determinants while preserving the special linear groups. We use the convention with trace $a_s(f)$ at a good prime.

At finite depth every factor in (5) is perfect: elementary unipotents generate over the local ring and are commutators with a diagonal matrix whose squared entry differs from one by a unit. Therefore the full product at each depth can still be varied while fixing **any** finite solvable Galois extension. To check this, the quotient of the full image by the image of the kernel of that extension is solvable, and the perfect product maps trivially to the quotient. This includes all CM systems modulo $m$, the twisting characters, the angular and radical data and the class-two field over the CM torsion field. It also allows varying a single factor while fixing all other representatives. The representation copies corresponding to one embedding of $F_f$, after choosing extensions of this embedding, differ only by twists, by the definition of the inner-twist field. Every embedding occurs in the product description, with zero coefficients permitted if a conjugate system was absent in (3).

## The first Frobenius and simultaneous active coefficients

Require $q\equiv c\bmod N_0$. Take the CM action on $A[m]$ to be a Teichmüller element of norm one and order larger than six, of order prime to $p$. This is compatible with the fixed old progression and a choice of lift to the fixed old cubic extension. Indeed inertia at the primes of $K$ above $p$ generates the full CM torus modulo $m$, by the local unit action of the type-one character, and fixes these old fields. The other two curves differ by cubic characters, so all three are regular. The action fixes $\mu_m$. Over the CM torsion field the class-two test field $U$ of [the involution construction](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md) is a $p$-extension unramified away from $2,3,5,p$. The specified old and torsion action has order prime to $p$ for large $p$. Lift it with order prime to $p$ on the compositum with $U$, by taking a complement over its cyclic subgroup.

This condition gives the same zero first obstruction as the involution condition. In the cochain proof cited above replace doubling by multiplication by the prime-to-$p$ order $b$ of Frobenius on the compositum. The relevant old radicals over the torsion field lie in $U$. Frobenius fixes their radicands and $\mu_m$, so its translations are killed by $b$ and vanish. The new angle is locally trivial at the old places. Regularity makes Frobenius minus one invertible on $A[m]$, allowing the same normalization to zero of the two Selmer cocycles there. The normalized primitive on the $b$-th power is zero since it factors over $U$ on the torsion kernel. On the cyclic subgroup its value at this power equals $b$ times its value at Frobenius, because the normalized cocycles vanish and the multiplier is one. Thus the paired obstruction vanishes on the entire finite Selmer group.

For the prescribed positions of the $\alpha_i,\beta$ adjoin $m$th roots of the corresponding ratios. At each distinguished prime the old field has bounded ramification index, the CM torsion and $U$ are unramified, and just the corresponding ratio has valuation one before old base change. Inertia therefore supplies all the independent translations over the previous field. These conditions together are solvable, so (5) is available.

At the second prime we will require $r\equiv1\bmod N_0$. For each selected $f_i$ the coefficient of its trace at $r$, grouping exactly its twists in the chosen embedding, is
$$
               C_i(q)=K_i(c)a_q(f_i)-
                       h_q\sum_{f_\nu=f_i\otimes\chi_\nu} k_\nu .          \tag{6}
$$
It can be made nonzero modulo a place above $p$ simultaneously for all $i$. Exclude the finitely many primes of the denominators and of the nonzero numbers in (4). After fixing the soluble data, the indicated component of $a_q(f_i)$ ranges over the traces of $G H$ for an invertible residual matrix $G$ and $H$ in the indicated special linear factor. This trace is nonconstant even for $H\in\mathrm{SL}_2(\mathbf F_p)$: the two elementary unipotents detect either off-diagonal entry, and diagonal matrices suffice for invertible diagonal $G$. The term $h_q$ stays fixed modulo $m$ by the CM actions. Thus (6) can be made a unit, using distinct independent factors. All this uses a fixed place on an algebraic closure for reduction and the corresponding places for the $f_i$. We have specified nonempty finite Frobenius conditions for $q$ before asking for any of the $z_i$.

## Arbitrary values at the second prime

Over a fixed such $q$, take the involution condition for $r$, mutual splitting of the order-$m$ angles, trivial action on the fixed old cubic field and $r\equiv1\bmod N_0$. The scalar $-1$ on $A[m]$ over the old data is again supplied by the CM inertia at $p$. The other conditions before the slope radicals are obtained by lifting to an involution through the $p$-extension including $U$, the $q$ angle and the ratio radical for $q$, exactly as in the simultaneous unit pairs proof. The new slope positions may now be imposed by independent inertia, since the added $q$ fields are unramified at those fixed supports. All of this remains solvable over $\mathbf Q$, taking the conjugate fields as well.

For each $i$ choose the local factor $F_{f_i,\lambda}$ used in (6), and write its integers as $W$. At $r$ all the inner twists of $f_i$ are trivial by the progression. Its matrix is therefore over $W$ in the split inner-twist description, with determinant one modulo $m$ by the nebentype and multiplier. Multiplication by the factor in (5) allows every trace $t\in W/m$ (use the determinant-one companion matrix). The corresponding change of (3) from trace zero is
$$
                             \sum_\tau C_{i,\tau}(q)\,\tau(t),             \tag{7}
$$
where $\tau$ runs over the embeddings of this unramified field, grouping the systems above that embedding. The selected embedding has the unit coefficient (6). Distinct embeddings on the residue field are linearly independent over the algebraic closure by independence of characters, so (7) is nonzero modulo $p$ as a map. Its values lie in $R$: all the choices at fixed other factors are actual Frobenius possibilities by (5) and Chebotarev, and the underlying readings are rational and integral at $p$. Reduction in an unramified coefficient extension preserves the inclusion of $R$. Thus this additive map is onto at every depth. None of the other $h-1$ readings contains this orbit, since it has nonzero monodromy at the fresh prime of $\alpha_i$. Vary the factors independently. This proves (1).

## The conditional count

Both first obstructions have been killed. The proof of [the mixed-entry law](../notes/2026-12-13-one-mixed-brandt-entry-on-two-axes-with-zero-first-terms-detects-the-whole-usual-primary-and-has-an-exact-density-law.md) uses the first-prime involution only for regularity, local splitting of its angle at the old places, and the vanishing of its first obstruction. All three hold here. Equivalently the arbitrary-first-prime version applies with first valuation $a$. Projecting to $R^2$ as in the simultaneous unit pairs theorem shows that the complete mixed sum has the same valuation as the original Brandt coefficient since both lower terms vanish. In particular this remains true on multiplication by the old translation unit.

For the uniform count on the new Frobenius sets, choose the first entry of the translating triple commutator in inertia over $q$ giving a generator of the $q$ angle. It fixes all the fixed-level systems modulo $m$, the old progression field and the extra slope radicals. Indeed $q$ avoids all their ramification primes. Hence the triple commutator itself fixes them, including the full data for (1), and still translates the mixed pairing by arbitrary elements of $R$. Neither of the other entries of the commutator has to lie in the kernel of the fixed-level systems. The same permutation proof thus applies to each permitted fiber. For rational primes the existence of the stated markings means the union over allowed conjugate Frobenius elements, and the invariant valuation count applies on this union. This proves (2).

The construction shows in particular that under a vanishing complete mixed sum the complementary contributions would have to realize arbitrary residues opposite to any of these prescribed finite subtotals. It does not exclude that cancellation for a growing table.
