# R2799 — Two genuine angular shells away from the level recover the full self order at every large divisor without a regularity sieve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-genuine-angular-shells-away-from-the-level-recover-the-full-self-order-at-every-large-divisor-without-a-regularity-sieve.md)。以下保留全部证明正文。

# Two genuine angular shells away from the level recover the full self order at every large divisor without a regularity sieve

Use the fine old ray, fixed level $N$, $K=\mathbf Q(\sqrt{-3})$ and $B=E_{2025}$ of [the common cubic rotation](../notes/2026-12-12-one-fixed-prime-reference-and-simultaneous-lossless-good-prime-recovery-at-every-large-divisor-of-a-tame-row.md). On a fine row $q$ let $a=a_q(B)$ and $L=\prod_{t>Y,\ t\mid q-1}t^{v_t(q-1)}$ for a sufficiently large fixed $Y$. For any integer $n$ put
$$
   P_{q,n}=\prod_{\substack{Na'+Nb'=n\\a'b'\ne0,\ \pi_q\nmid b'}}
                            (b')^{w(a',b')}\bmod\pi_q .
$$
Its multiplicative index at $t^h\mid L$ is $a_n(F_q)$, the actual singly depleted angular coefficient. The self reading is $d_q=\ell_q(Q_q\bmod\pi_q)$. Use the same integer table and marking in both definitions.

Given any finite collection of these rows, choose a fine good prime $u_q$ for each row from the positive-density class specified below. There is then a common positive-density set of fine good primes $s$, different from all $u_q$ and row primes, for which simultaneously on every row
$$
 \boxed{\quad
     P_{q,s}^{q+1}P_{q,su_q}^{-z_q}
           =Q_q^{\,k_q}
       \quad\text{in }\mathbf F_q^\times/(\mathbf F_q^\times)^L,\qquad
     k_q=z_q\left(1-\frac{3(q+1)}{q+1+z_q a}\right)
                      \in(\mathbf Z/L)^\times .\quad}                     \tag{1}
$$
The exponent $z_q^2=1\bmod L$ is computed from $a$ and $q$. For each $t\mid L$ choose $\delta=\pm1$ with $\delta a\not\equiv-2,4\bmod t$ and set $z_q=\delta\bmod t^{v_t(L)}$ by the Chinese remainder theorem. Such a sign always exists: neither forbidden residue is zero for $t>5$, and their sum is $2$, whereas the sum of two opposite residues is zero. Both $q+1+\delta a$ and $\delta a-2(q+1)$ are units at $t$. Hence (1) compares the exact order at every retained prime, including the levels $a\equiv0,2,-2\bmod t$. The two tested indices $s,su_q$ are coprime to the level prime $q$. One can choose $u_q$ arbitrarily large, with any prescribed return angle on its own row modulo $L$. No bound on its least size is asserted.

## The integral signed component at a singular row

Write $F=F_q$, $f=f^*$ for the original progression projection of $B$, $i(f)=f(z)$ and $j(f)=qf(qz)$. The normalized Fricke operator $W$ at $q$ interchanges $i,j$, and $W^2=1$ since $q\equiv1\bmod N$ with identity old marking. Consider $F^\delta=F+\delta WF$, in the $\delta$-eigenspace of $W$ over $\mathbf Z/t^h$. The integral projector onto this sign is $(1+\delta W)/2$. The [two original traces](../notes/2026-12-12-the-two-old-traces-of-the-actual-tame-logarithmic-form-and-the-original-diagonal-as-its-entire-old-trace.md) give
$$
       \operatorname{Tr}_q F^\delta=\delta d_q f,\qquad
       \operatorname{Tr}_q((i+\delta j)f)=(q+1+\delta a) f.
$$
Suppose $S=q+1+\delta a$ is a $t$-unit. On this signed space its entire component at absolutely irreducible residual systems induced from $K$ is
$$
                  \frac{\delta d_q}{S}(i+\delta j)f.                      \tag{2}
$$
In fact on any $q$-new constituent of sign $\delta$ the unramified Steinberg twist at $q$ has value $-\delta$. This is the weight-two identity $W=-U_q$ on the new space, with trivial old diamond at $q$. Its arithmetic Frobenius trace is $-\delta(q+1)$. Every induced residual system from $K$ would instead have trace $a\bmod t$ on the fine ray, by [the weight-two inertia and old-conductor argument](../notes/2026-12-12-a-single-residual-cm-condition-isolates-the-original-row-at-eighty-nine-and-gives-nonuniform-prime-limits-at-every-depth.md). The unit condition separates the two values. At the fixed old level exclude the finitely many congruences at which an old non-$K$-CM system acquires an irreducible induced reduction: equality with its quadratic twist modulo infinitely many coefficient primes forces equality of all good traces in characteristic zero, hence a quadratic self-twist and CM by $K$. The old $K$-CM systems have absolutely irreducible induced reductions for the remaining $t$. Consequently the integral summand of this signed space supported on the induced residual maximal ideals consists rationally just of the signed old $K$-CM packets. The degeneracy $i+\delta j$ splits integrally there by the trace divided by $S$, and exhausts this torsion-free summand. Applying the trace gives (2). The other summand of the actual signed form lifts in its integral complement by good reduction at $t$. Its packets all have noninduced residual semisimplification. The opposite Fricke sign can contain level-raised induced residual packets; see [the exact denominator on the unsigned space](../notes/2026-12-12-the-exact-integral-hecke-denominator-of-the-original-cm-projector-at-every-large-divisor-of-the-tame-level-minus-one.md).

Use the common pro-three element $\gamma$ of the common cubic rotation theorem cited above. It fixes the fine old field and the cyclotomic field, acts by a primitive cubic scalar $\zeta$ on the true CM representation over $K$ at every retained $t$, and fixes the complementary representation fields. Its field argument applies verbatim to all the complementary packets just specified: its input consists of systems whose residual semisimplification is noninduced from $K$, including old constituents as needed. Equivalently take their common compositum in that argument. All finite character ratios on the relevant old $K$-CM packets are trivial on the fine field subgroup. Thus on them the Galois trace changes from $2$ at the identity to $\zeta+\bar\zeta=-1$ at $\gamma$. On each complementary packet the change is zero. The trace operator at the identity is $2I$, and $a_1(F)=a_1(WF)=0$ by the definition of the shell and the first-slot support of the Fricke transform. Since $a_1((i+\delta j)f)=1$, taking arithmetic Frobenius at a good prime $s$ in the class of $\gamma$ gives
$$
             a_s(F+\delta WF)=-\frac{3\delta}{S}\,d_q,\qquad
             a_s(f)=-1\pmod {t^h}.                                      \tag{3}
$$
Here and below Chebotarev is imposed in finite joint quotients over the fine ray, choosing sufficiently high precision in the constituent lattices for equality on the integral lattice. It supplies one $s$ on all finitely many rows and all divisors of their $L$'s. One may impose several eligible signs in (3).

## Moving the Fricke coefficient to a good shell

On the whole weight-two space one has the integral correspondence identity
$$
       \mathcal T(g_q)+(q+1)W
               = i\,\operatorname{Tr}_q(W\,\cdot)+j\,\operatorname{Tr}_q ,
                                                                            \tag{4}
$$
where $g_q$ is an arithmetic Frobenius lift at $q$ and $\mathcal T$ denotes the packetwise Galois trace. On $i f_0$ the two sides are $i T_q f_0+(q+1)j f_0$ for any old form $f_0$. On $j f_0$ they are $(q+1)i f_0+j T_q f_0$. On the new space the two traces vanish, and $\mathcal T(g_q)=-(q+1)W$ by the same Steinberg calculation. This verifies (4) on the entire characteristic-zero space, and its right side and $W$ preserve the lattice at $t$. Any inertia translate of the lift has the same trace on the old and new packets, by the invariant Steinberg flag.

Choose $u_q$ good realizing this local lift simultaneously on the finite joint quotient for this row at every $t^h\Vert L$. As in [the arbitrary return-angle realization](../notes/2026-12-12-one-good-hecke-operator-removes-the-entire-new-space-and-recovers-the-original-tame-diagonal-with-an-arbitrary-return-angle.md), local inertia at the marked component allows any return angle modulo $L$. It fixes the old ray data, and the trace in (4) is unchanged. The good Hecke operator $T_{u_q}$ therefore realizes the integral reduction of $\mathcal T(g_q)$ at all the indicated precisions, with $u_q$ fine and $u_q\equiv q\bmod L$. Apply (4) to $F$ to get
$$
                     (q+1)WF=d_q f-T_{u_q}F .
$$
At a good index $s\ne u_q$ the last term has coefficient $a_{su_q}(F)$. Inserting the coefficient into (3), and using $a_s(f)=-1$, gives
$$
       (q+1)a_s(F)-\delta a_{su_q}(F)
               =\delta\left(1-\frac{3(q+1)}{q+1+\delta a}\right)d_q .
$$
Taking the chosen signs at all prime powers and passing from additive indices to the intrinsic cyclic quotient proves (1).

A version with just one auxiliary prime and allowing one index divisible by $q$ follows from the actual trace $WF=d_q f-U_q F$. In (3) it gives
$$
            a_s(F)-\delta a_{qs}(F)
                   =\delta\left(1-\frac{3}{q+1+\delta a}\right)d_q .
$$
Here the sign is chosen to avoid $\delta a\equiv-2,1\bmod t$, again always possible. Both versions transfer the full order without an exceptional-trace sieve. Infinitude of study primes with nonzero original self reading would follow from unbounded prime support in the indicated **actual** two-shell products. That support statement remains open.
