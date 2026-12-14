# R3482 — Three genuine first angles on the highest Euler primitive recover the entire original tame table without losing an old derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-three-genuine-first-angles-on-the-highest-euler-primitive-recover-the-entire-original-tame-table-without-losing-an-old-derivative.md)。以下保留全部证明正文。

# Three genuine first angles on the highest Euler primitive recover the entire original tame table without losing an old derivative

Keep $E:y^2=x^3+225$, $N=24300$ and $\kappa=-1/N$. Use the unshifted genuine even modular elements $\Theta_Q$ of this curve on $G_Q=(\mathbf Z/Q)^\times$. For squarefree $Q$ write $d_Q$ for their highest **Euler primitive**, defined by the integral triangular decomposition below. Let $q$ be an arbitrary good old prime and $M$ any product of powers of sufficiently large primes different from $q$. At each new good prime $v\equiv1\bmod M$, $j_v:G_v\to\mathbf Z/M$ is an index onto the order-$M$ quotient. Put $B_v=j_v(\kappa)$, and let $R$ act on the old coordinates by $x\mapsto\kappa/x$.

There exist successive positive-density choices of three primes $l,r,s$ and index conventions for which the following equality holds in the **full** old group ring over $\mathbf Z/M$:
$$
                     (1+R)Z(d_{qlrs})=u\Theta_q,                      \tag{1}
$$
where $Z$ applies the three first-index readings $j_l,j_r,j_s$ to the three new factors. The explicit scalar
$$
                u=-2B_s j_l(s)j_r(s)(a_l-2)(a_r-2)                    \tag{2}
$$
is a unit. Each argument of $Z$ on the left is already in the integral tensor product $I_q\otimes I_l\otimes I_r\otimes I_s$. In particular, on the three new axes the reading factors through the tensor product of their actual first augmentation quotients. The coordinate $q$ remains the entire old vector prior to taking any particular moment.

When $M\mid q-1$ the original second coefficient of the right side is $uH_q\bmod M$, with no extra old derivative. The original $q$ can have identity Frobenius on $E[M]$ and a primitive two-point Kummer wedge. No inverse of $a_q-2$ is used. This improves the [two-new-angle derived Euler face](../notes/2026-12-14-two-genuine-mixed-tame-angular-readings-recover-one-derived-euler-face-of-the-whole-original-symbol-including-the-identity-frobenius-branch.md) at the old trivial character by retaining the second coefficient directly. The earlier [prescribed alternating matrices on all old faces](../notes/2026-12-12-prescribed-alternating-matrices-multiply-the-genuine-modular-symbol-moments-on-every-face-of-an-old-auxiliary-conductor.md) concern $389\mathrm a1$, transverse Selmer conditions and a Kolyvagin system at single-unipotent auxiliary primes. Here the input is the actual CRT cusp measure of $E_{225}$, its Fricke involution and its unmodified Hecke norms. The proof checks the highest Euler primitive at the four-prime conductor.

## The triangular local data

All three new primes are one modulo $qM$. Their actions on $E[M]$ are $-I,-I,I$ in the order $l,r,s$. Require
$$
\begin{gathered}
     B_l=B_r=0,\quad B_s\in(\mathbf Z/M)^\times,\qquad
     j_l(q)=j_r(q)=j_s(q)=0,\\
     j_l(r)=j_r(l)=j_s(l)=j_s(r)=0,\qquad
                  j_l(s),j_r(s)\in(\mathbf Z/M)^\times .
\end{gathered}                                                        \tag{3}
$$
We give the independence argument since cyclotomic conditions at precisely the primes whose radicals are in use cannot simply be discarded. At each step first choose the rational congruences modulo the old $q$, $M$ and any previously chosen new primes. These prescribe $j_l(r)=0$, and the chosen unit values for $j_l(s),j_r(s)$. The congruences together with Frobenius $\pm I$ on $E[M]$ are compatible. In the Eisenstein CM field prescribe a ray generator one at the fixed Hecke conductor, $\pm1$ at both components of $M$ or at the inert component as appropriate, and choose its residue separately at $q,l,r$ when present to have the prescribed rational norm. Residue norms at unramified rational primes are surjective in both splitting types. The ray theorem gives degree-one primes realizing those residues and CM Frobenius. Equivalently this provides an element in the finite Galois compositum of the elliptic division field and the required rational cyclotomic fields with exactly the stipulated restrictions.

Over $\mathbf Q(\mu_M)$ adjoin the $M$th radicals of $\kappa$ and of the already marked positive primes $q,l,r$ as applicable. These Kummer coordinates are independent: at each marked positive prime the valuation of its own radical base is one and all the others have valuation zero; at five the valuation of $\kappa$ is $-2$, coprime to $M$. The corresponding coordinate inertia has full order $M$ at each such prime because the other unit-root equations there are étale. At the good marked primes $q,l,r$ the elliptic division field is unramified, so inertia in the preceding division-cyclotomic compositum is central, by restricting to its elliptic and cyclotomic factors. In any common subfield the Kummer inertia at these primes is also inverted by complex conjugation. Its image has odd order and must vanish. At five the elliptic division field has inertia of bounded order from fixed potential good reduction outside $M$; the rational cyclotomic moduli in use have no factor of five. Taking $M$ coprime to that fixed inertia bound kills the remaining coordinate inertia in the intersection. The two extensions, both taken with $\mathbf Q(\mu_M)$ included, therefore intersect in just that field. Prescribe the radical coordinates to be zero except for a generator on $\kappa$ at the final step. This gives (3) by Chebotarev, choosing a place and an index convention at each new prime. In particular the two directed orders of the power-residue readings between $l,s$ or $r,s$ have not been identified.

## Recovering the old element from one conductor

First take the trace that forgets $s$ on $\Theta_{qlrs}$ and read the mixed $j_lj_r$ coefficient. By the genuine Euler relation this trace is
$$
              (a_s-[s]-[s]^{-1})\Theta_{qlr}
                          \quad\text{on }G_q\times G_l\times G_r .
$$
Since the old class of $s$ is one and $a_s=2\bmod M$, the doubly unshifted term cancels. The two first-shift terms also cancel between $[s]$ and $[s]^{-1}$. Translating both indices simultaneously in their product leaves the constant contribution $-2j_l(s)j_r(s)$ times the full $l,r$ augmentation of $\Theta_{qlr}$. This is precisely $(a_l-2)(a_r-2)\Theta_q$, since both old residues are one. Denote the resulting old mixed vector by $Y$.

In the full four-prime table Fricke sends all four labels $t$ to $\kappa/t$ simultaneously and preserves their modular-symbol weight. On the three new angles it replaces the product $uvw$ by $(-u)(-v)(B_s-w)$. Therefore
$$
                       (1+R)Z(\Theta_{qlrs})=B_s Y
                                                =u\Theta_q.          \tag{4}
$$
Here the $u$ on the right is (2). The factors $a_l-2$ and $a_r-2$ are each $-4\bmod M$.

## Elimination of every lower Euler seed

For the [squarefree Euler decomposition](../notes/2026-12-14-one-fixed-fricke-stable-set-of-genuine-cusps-realizes-every-punctured-second-symbol-and-its-prime-data-extend-through-all-exact-squarefree-euler-norms.md) write $i_S^Q$ for insertion of identity labels at primes outside $S$. For a prime $v\mid Q$ use the residue tuple $v^{(Q)}$ with identity in its own coordinate and residue $v$ everywhere else. Then
$$
       \Theta_Q=\sum_{S\mid Q} i_S^Q(d_S)
                 \prod_{v\mid Q/S}(a_v-[v^{(Q)}]-[v^{(Q)}]^{-1}).
$$
If a summand omits $s$ from its seed, every factor in its expansion has zero $s$-angle by (3), including the one for $s$ itself. Its triple reading is zero. If $s\mid S$ and $l\nmid S$, the only rational prime available with nonzero $l$-angle would be $s$, whose Euler factor is absent. Thus the $l$-angle is zero throughout. The same argument works for a missing $r$. The only remaining proper seed at $Q=qlrs$ is $d_{lrs}$. Because all the new indices of $q$ are zero, its contribution to $Z$ is $(a_q-2)Z(d_{lrs})$ supported at the identity old label.

To compute this last scalar, repeat (4) without the old prime $q$. The old involution is the identity, and the right side contains $\Theta_1=F(0)=0$ for the original positive-rank curve. At this three-prime conductor the same triangular argument kills every proper seed even before Fricke symmetrization. Thus $2Z(d_{lrs})=0$ modulo $M$ and $Z(d_{lrs})=0$. This proves $Z(\Theta_{qlrs})=Z(d_{qlrs})$ and (1).

For every $m$ one may choose a fixed good old prime $q$ with an invertible characteristic-zero $m$-minor of $(f_q(a_i b_j))$, by the [fixed original symbol placement](../notes/2026-12-14-one-fixed-full-rational-modular-symbol-minor-occurs-with-every-prescribed-angular-pattern-at-split-primes-of-every-auxiliary-galois-field.md). Away from its fixed determinant divisors, (1) supplies an $m$-minor invertible at every study prime simultaneously in the old Fricke-symmetrized genuine triple first-jet tensor. Without applying $1+R$, its old translation rank is at least $m/2$ at each such prime since inversion and translation preserve circulant rank. On the varying original $q$ of the primary-group test, the relevant old second coefficient itself is still $uH_q$. The high old rank at fixed $q$ supplies no independent nonvanishing of that particular coefficient as the study prime varies.
