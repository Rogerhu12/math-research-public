# R2783 — One fixed prime reference and simultaneous lossless good-prime recovery at every large divisor of a tame row

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-prime-reference-and-simultaneous-lossless-good-prime-recovery-at-every-large-divisor-of-a-tame-row.md)。以下保留全部证明正文。

# One fixed prime reference and simultaneous lossless good-prime recovery at every large divisor of a tame row

Let $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{2025}$. Use the fine old ray of [the single residual CM condition](../notes/2026-12-12-a-single-residual-cm-condition-isolates-the-original-row-at-eighty-nine-and-gives-nonuniform-prime-limits-at-every-depth.md) and write $\psi_B((\pi))=\pi$ on it. Fix a rational prime $s_0$ on that ray with one marked prime of $K$ above it. Write $\pi_0=\psi_B(\mathfrak s_0)$ and fix $\zeta\in\mu_3(K)$ of order three. Then
$$
                   c_0=\operatorname{Tr}_{K/\mathbf Q}((\zeta-1)\pi_0)
$$
is a nonzero integer. Otherwise $\pi_0/\bar\pi_0$ would be a unit, despite its nonzero valuation at $\mathfrak s_0$. One may choose $s_0$ with $Q_{s_0}$ of infinite order: the [fixed marker at 89](../notes/2026-12-11-one-fixed-marker-at-eighty-nine-and-a-primitive-integer-numerator-at-every-depth-on-a-positive-density-semigroup.md) allows any fixed abelian old ray enlargement prime to 89, and gives $89\mid\operatorname{ord}(Z_{s_0})$ and $Q_{s_0}^2\equiv Z_{s_0}^{12}\bmod\pi_0$.

For a fine row $q>s_0$ put $a=a_q(B)$, $D_q=(q+1)^2-a^2$ and
$$
      L=L_Y(q)=\prod_{t>Y,\ t\mid q-1}t^{v_t(q-1)},\qquad
      \mathscr Q_Y=\{q\text{ on the fine ray}:\gcd(L,aD_q)=1\}.
$$
Take $Y$ sufficiently large to exceed $s_0$, the prime divisors of $c_0$ and the fixed exclusions. For every $q\in\mathscr Q_Y$, at a positive-density set of good primes $s$ splitting in the fine field one has
$$
 \boxed{\qquad
 \frac{P_{q,s}}{Q_{s_0}}\equiv Q_q^{-a c_0/D_q}
        \quad\text{in }\mathbf F_q^\times/(\mathbf F_q^\times)^L,\qquad
 P_{q,s}=\prod_{\substack{Na'+Nb'=s\\a'b'\ne0,\ \pi_q\nmid b'}}
                              (b')^{w(a',b')}\bmod\pi_q .\qquad}           \tag{1}
$$
The exponent uses the inverse of $D_q$ modulo $L$ and is a unit there. Thus the ratio of one actual singly depleted product to the fixed global reference $Q_{s_0}$ has the same order at **every** large prime dividing $q-1$, with the same valuation as the true self reading in every prime-power quotient. One may prescribe an arbitrary finite list of rows first and use **one common** $s$ for them all. We can in addition require $s\equiv s_0$ modulo the least common multiple of their $L$'s.

The natural relative density of $\mathscr Q_Y$ on the fine ray is
$$
 \prod_{t>Y}\left(1-\frac{2+2\,{\bf1}_{4\mid t-\epsilon_t}}
                              {(t-1)(t-\epsilon_t)}\right),
                  \qquad\epsilon_t=\left(\frac{-3}{t}\right).             \tag{2}
$$
The complement has relative density $O(1/(Y\log Y))$. At any prescribed finite set of sufficiently large study primes and depths the same rows can realize the genuine calibrated readings $d_q=\ell_q(Q_q)=c(t)\bmod t^h$ simultaneously. After fixing compatible such marked data with native unit factors, all the other factors of (2) survive. The old [simultaneous cyclicity sieve](../notes/2026-12-12-the-untrimmed-angular-product-on-a-simultaneously-cyclic-positive-density-family-and-the-order-two-test-in-every-avoidance-progression.md) supplies the sieve method. The extra exclusions here make both $D_q$ and $a_q(B)$ invertible throughout the retained modulus, as required for (1).

## One cubic action on all the complementary systems

For a fine $q$ and $t^h\mid q-1$, $a_q(B)\not\equiv\pm2\bmod t$, use the integral summand of [the residual CM isolation theorem](../notes/2026-12-12-a-single-residual-cm-condition-isolates-the-original-row-at-eighty-nine-and-gives-nonuniform-prime-limits-at-every-depth.md). Its actual old component is $d_q((q+1)qV_q f^*-a_q(B)f^*)/D_q$. All other constituents of a lift belong to systems whose residual semisimplifications are not absolutely irreducible inductions from $K$. In particular the complementary lift can include old packets at other residual ideals. Take $M$ to be the joint field of **all** such full complementary systems at every indicated row and retained study prime, together with $\mathbf Q^{\rm cyc}$.

There is a common pro-$3$ element $\gamma$ fixing $M$ and the fine old field, and acting by $[\zeta]$ on $T_tB$ at every sufficiently large $t$. We verify the addition of the prime-to-$t$ dihedral residual systems in this claim. Over $K$ consider the $3$-primary part of the norm-one ratio $\alpha_t/\bar\alpha_t$ from the true CM character, at all retained $t$. Their joint field has full product of cyclic $3$-Sylow groups over $K$ by local CM inertia; complex conjugation inverts the whole product. We show that its intersection with $M$ is $K$.

In any finite Galois common quotient containing $K$, the relative group over $K$ is abelian of $3$-power order with $G_{\mathbf Q}$ acting by $\chi_K$. In a finite congruence-level presentation from $M$, all kernels above full residual reduction and the upper triangular kernels in reducible residual systems have order prime to three, since all study characteristics are greater than five. They can be removed while retaining the cyclotomic factor containing $K$. In passing from the remaining irreducible linear images to projective images one loses central scalar kernels. A central kernel cannot contribute to the odd rotation group with its negative action by complex conjugation. Reducible semisimple constituents give only abelian character coordinates.

The irreducible projective images are large special or projective linear groups, or prime-to-characteristic dihedral groups. For detail on the exceptional alternative, at a prime $t$ of good weight-two level the semisimple tame inertia ratio has order $t-1$ or $t+1$, by the ordinary and niveau-two alternatives. Thus a prime-to-characteristic exceptional image is excluded for $t>7$, since the maximal element order in those groups is five. In a dihedral factor the rotation subgroup $C_n$ is characteristic, $n>2$, and conjugation on it is by the quadratic character $\chi_{K'}$ cutting out its Cartan field. Necessarily $K'\ne K$, since otherwise the residual linear system is induced from $K$: the two eigenlines of its rotation torus are preserved over that field and swapped outside it. The $3$-Sylow of $C_n$ has power filtration whose nonzero layers carry $\chi_{K'}$ over $\mathbf F_3$. This character differs from $\chi_K$. The kernel on factoring out these Sylow groups in any subdirect product cannot contribute to the common quotient: filter it factor by factor and by powers of three, obtaining subquotients of precisely these one-dimensional modules, while a rotation layer in the common quotient would carry $\chi_K$. The remaining finite dihedral coordinates have order prime to three and their removal also loses nothing in the common quotient. Finally the large projective coordinates have derived subgroup a subdirect product of nonabelian simple groups, with possible diagonal identifications. This subgroup is perfect, so their product with the abelian factors has only abelian solvable quotients (in the subdirect image pass to the stable derived group, or intersect with the product of the special projective groups). In the common quotient the relative rotation group consists of commutators with complex conjugation since squaring is invertible on it. It must be trivial.

After imposing the fixed old field an open subgroup of the full product of $3$-Sylows remains, containing the entire product outside finitely many study primes. Prescribe the ratio $\zeta^2$ at all of them, lift, and take the pro-$3$ component. The norm is one, the ratio is its square, and its actual CM action is the unique $3$-primary torsion lift since $t\ne3$. This gives the stated $\gamma$.

## The two actual coefficient readings

Choose an arithmetic Frobenius $g_0$ at the marked prime over $s_0$. For every finite collection of the row levels and prime-power precisions in (1), Chebotarev supplies a common positive-density set of good $s$ matching $\gamma g_0$ in the necessary finite quotients. Include sufficiently deep levels on the constituent representations to absorb denominators of the finite eigenbasis expansions. A lift of $g_0$ at the exceptional study characteristic $s_0$ is unnecessary after putting $s_0$ among the exclusions in $Y$. On every complementary packet the matrices of $\gamma g_0$ and $g_0$ agree. On the old twist span of $f^*$ their traces differ by exactly $c_0$, since both elements fix the finite old characters. Thus at $m=t^h\mid L$,
$$
               a_s(F_q)-a_{s_0}(F_q)
                            =-\frac{a_q(B)c_0}{D_q}\,d_q\bmod m .
$$
The fixed small prime has $a_{s_0}(F_q)=\ell_q(Q_{s_0})$ because $s_0<q$, so its shell is undepleted. The other Fourier coefficient is exactly $\ell_q(P_{q,s})$ by the definition of the actual form. The cyclotomic coordinate gives the stated congruence for $s$. Passing to all prime powers dividing $L$ proves (1) in the cyclic group, independently of the choices of generators for the additive indices.

## The prime-density calculation and the calibration

On the fine ray $\pi$ is simultaneously the chosen primary generator and the CM multiplier of $B$. For $t\mid q-1$ its residue lies in the norm-one group of order $t-\epsilon_t$. In this cyclic group the forbidden trace $\pm2$ gives exactly $1,-1$, including in the split algebra by reading the first component. Trace zero gives the two fourth roots of exact order four when they exist. Relative to the full residue Cartan, of size $(t-1)(t-\epsilon_t)$, these are exactly the forbidden residues. Full local CM inertia and the old ray give independence at any finite set of study primes outside the fixed old support.

For the infinite product the small-modulus estimate is precisely the bounded-number-of-classes ray Siegel–Walfisz estimate used in the simultaneous cyclicity sieve. For $Y<t\le(\log X)^2$ it gives the sum of the indicated local upper bounds times $\operatorname{Li}(X)$ plus $O_A(X/\log^A X)$ after summing moduli. For larger $t$ the trace is one of $0,2,-2\bmod t$. Excluding the $O(\sqrt X)$ lattice points whose integral trace is exactly one of these three integers, this implies $t\le2\sqrt X+2$ for $N\pi\le X$. Each of the at most four residue classes modulo $t\mathcal O_K$ has $O(X/t^2+\sqrt X/t+1)$ representatives in the disk, uniformly in the residue. Their sum over $(\log X)^2<t\le2\sqrt X+2$ is $o(X/\log X)$. This handles the trace-zero classes even when the fourth roots vary with $t$. The resulting absolutely convergent product gives (2), and the prime-number upper bound for $\sum_{t>Y}t^{-2}$ gives the stated complement.

For the simultaneous calibration at a given finite list of $(t,h)$ with $t>Y$, use the genuine marked division fields and CM torsion at those primes as in [the whole marked tower](../notes/2026-12-12-the-whole-marked-heisenberg-tower-survives-the-common-new-spectrum-and-recovers-the-testers-own-diagonal.md). Prescribe trivial fine ray, CM scalar $[\zeta]$ and each compact coordinate giving $d_q=c(t)$; all native traces are then $-1$ and $D_q=3$ at the prescribed precisions. Use only the finite marked division and torsion fields and the fixed old ray as the governing extension for this choice. Away from the old primes and the specified study primes it is unramified, by good reduction of the integral marked divisions. Thus inertia still gives the full independent residue Cartan at every other $t>Y$. The same absolute tail estimate bounds the omitted events inside each fixed positive-density governing condition. This proves the assertion about the remaining Euler factors and the availability of calibrated rows in $\mathscr Q_Y$.

Formula (1) gives an exact comparison to a single fixed global reference, on one common family of actual good-prime readings covering all the retained primary factors of the row. It leaves open whether these differences of angular products have unbounded prime support.
