# R1765 — Independent prime divisors of the same integral Heegner orbit denominator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)。以下保留全部证明正文。

# Independent prime divisors of the same integral Heegner orbit denominator

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$ and the fixed marked map $f$ and center $x$ of [the class-number-one orbit](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md), normalized to kill $f(x)$. Take good primes $q$ split in $F$ and inert in $K$, away from the marking level. Set $H_q=F[q]$, $m=q-1$, and write $\operatorname{Gal}(H_q/F)=\langle\sigma\rangle$ of order $m$. Use **one actual downward neighbor** and put $P_q=f(x_q)$. In the torsion-free quotient it belongs to
$$
       A_q=\ker\big(N:E(H_q)_{\rm tf}\longrightarrow E(F)_{\rm tf}\big),
       \qquad N=\sum_{i=0}^{m-1}\sigma^i .
$$
Indeed the two horizontal neighbors return to $x$ and the others form this one orbit, so the trace is zero by the Hecke relation. Here and below the subscript $\rm tf$ denotes quotient by torsion. Let $z=\sigma-1$ and define the ordinary positive integers
$$
       d_q=\operatorname{ord}_{(A_q\otimes\mathbf Q)/A_q}(z^{-1}P_q),
       \qquad
       e_q=\operatorname{ord}_{(A_q\otimes\mathbf Q)/A_q}(z^{-2}P_q)
$$
where order one is used for the zero class. The two denominators are well-defined since $z$ is invertible rationally on the trace kernel. They are independent of the generator and the chosen downward neighbor. In fact any other generator gives the same ideal $(z)$ and changing the neighbor translates $P_q$. We have
$$
                        d_q\mid e_q\mid 2(q-1),\qquad d_q\mid q-1 .       \tag{1}
$$

For each sufficiently large prime $p$ write $g_p=v_p(\gamma_p)$, possibly infinite, for [the original alternating scalar](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md). For any **finite** set $\mathcal P$ of those primes and positive integers $t_p$, we have the relative natural density
$$
 \boxed{\qquad
    \Pr_q\Big(\prod_{p\in\mathcal P}p^{t_p}\mid d_q\Big)
       =\prod_{p\in\mathcal P} p^{-g_p-t_p}
                              \frac{p^2(p+1)}{p^3-1} .
 \qquad}                                                          \tag{2}
$$
An infinite valuation gives a zero factor. The probabilities are within the specified family of rational primes $q$. One may also condition on any fixed compatible reduced progression of modulus prime to all $p\in\mathcal P$. In particular the valuations of the same integer $d_q$ are independent for any finite list of sufficiently large primes. In addition,
$$
        v_p(d_q)\le v_p(e_q)\le \max\{v_p(q-1)-g_p,0\}.                 \tag{3}
$$

Here is a consequence making no choice of study prime and requiring **one point at one conductor at a time**. For $Y\ge11$ let $\mathcal R_Y$ be the above primes $q$ with $q\equiv3\bmod 4$ and $q-1$ having no odd prime factor at most $Y$. The following conditions are equivalent.

* Infinitely many sufficiently large $p$ have $\gamma_p\ne0$.
* For arbitrarily large $Y$, some $q\in\mathcal R_Y$ satisfies $4P_q\notin z^2 A_q$.
* For every $Y$, a positive lower relative density in $\mathcal R_Y$ satisfies $2P_q\notin zA_q$.
* For every integer $k\ge1$, a positive lower relative density of the original $q$ has $d_q$ divisible by at least $k$ distinct primes.

Each implies finiteness of the original usual primary for infinitely many $p$, by [the scalar criterion](../notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md). This does not prove that a denominator escapes the indicated fixed small bound in the sifted family.

## Integral denominators and prime-power projection

Put $D=\sum_{i=0}^{m-1}i\sigma^i$, $D_2=\sum_{i=0}^{m-1}\binom i2\sigma^i$. Then on $A_q$,
$$
                  zD=m,\qquad zD_2=\left(\binom m2-m\right)-D .
$$
This follows by shifting the summation index, with norm terms discarded. Thus $mA_q\subset zA_q$, and $2m=2\left(\binom m2-m\right)z-2z^2D_2$ shows $2mA_q\subset z^2A_q$. This proves (1).

Fix $p$ large. Suppose $p^a\Vert m$, $a\ge1$. In the $p$-adic completion project to the invariants of the subgroup of order $m/p^a$ by averaging. On the complementary summand $z$ is a unit as an operator, since the group-ring norm for that subgroup is its order modulo $z$ and kills the summand. On the invariant summand we have the completed trace kernel for the unique degree-$p^a$ field $D_q/F$, and $P_q$ projects to a $p$-unit times its full trace $R_q$ to $D_q$. Indeed taking invariants here commutes with quotienting by torsion and completion by the prime-to-$p$ averaging, and $N$ on these invariants is the lower norm times $m/p^a$. Consequently both $p$-parts of the denominators are computed using $R_q$ in that lower trace kernel.

Since $a_q(E)=0$, the local acyclicity required by [the simultaneous split scalar formula](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md) holds for every such $p$. Put $M=E(\mathbf Q)^\wedge_p$ and let $l_q$ denote the mixed functional modulo $p^a$ against the old negative generator. Set $c_q$ equal to the largest $c\le a$ for which $l_q(M)\subset p^c(\mathbf Z/p^a)$. By the first derivative formula and injectivity of the connecting map on the point quotient by $z$,
$$
                      v_p(d_q)=\max\{a-g_p-c_q,0\}.                  \tag{4}
$$
For (3) multiply all the traces at this precision by $p^{\max(a-g_p,0)}$. Their first derivatives all vanish. The second-moment proof of the same formula applies verbatim to these scaled points, since the trace identities, interpolation and the lift of the negative generator used there are unchanged by common scaling of the points. Thus the scaled traces are divisible by $z^2$ in the completed trace kernels. This proves (3), including $g_p=\infty$.

## Simultaneous uniformity in the rational plane

For the finitely many $p$ under consideration, prescribe $v_p(q-1)=a_p\ge1$. We show that, conditional on these prescriptions and the stated progression, the norms of the two-coordinate rows $l_q|_M$ are distributed as for independent uniform vectors in $(\mathbf Z/p^{a_p})^2$. We give details of the joint Chebotarev argument since independence would not follow from individual attainability of rows.

Use orientated primes above $q$ in a finite Galois extension containing the data below. For each $p$ use a primitive $p^{a_p}$-th root of unity to normalize the tame character by its power residue symbol on the first residue factor, with the negative on the conjugate factor. This determines the ring class character since $F$ has class number one. Changing the orientations only multiplies the corresponding row by a unit. For each $p$ use the two fixed rational point classes and the negative generator, their cocycles and the two cup primitives of [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). These are finite data. Include all division fields through $p^{a_p+1}$, the cyclotomic field of the extra progression, $FK$, and the radicals needed to record the unramified tame character values at places supporting any of these cochains, at the study places and at bad places.

More precisely, at split fixed places use $p^{a_p}$-th roots of ratios of generators of the prime ideal and its conjugate. Their Frobenius multipliers determine the unramified values by reciprocity. At rational inert or ramified places the ideal classes are fixed by conjugation and the values vanish. Thus two new primes with the same fixed-place radical data give a difference character trivial at every fixed place. The comparison of rows follows by applying (2) and (3) of the split prescription to this difference, as in [the two-prime density argument](../notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md). The obstruction is linear in the character by the simultaneous split formula. At either new prime the local correction uses $(\rho_p(\operatorname{Frob})-1)^{-1}$, which exists since the trace is zero and the determinant is one modulo $p^{a_p}$. There is no need for Frobenius to be scalar or to fix $K$. The two conjugate terms add with a fixed unit factor under the chosen normalization. This proves finite dependence, and proves that changing just the two primitive evaluations by a vector changes the row by that vector times a fixed unit.

Let $\Omega$ be the compositum of $FK$, all the indicated division fields and the cyclotomic field of the progression. It is abelian over $FK$ by complex multiplication. On $G_\Omega$ the simultaneous vector translations at a given $p$ still fill three copies of $E[p^{a_p}]$. Indeed they do so over $FK(E[p^{a_p}])$ by the matrix-unit argument of the split prescription applied to the three independent point classes. Restriction to $G_\Omega$ leaves this image unchanged since the translation quotient lost on restriction would be a quotient of an abelian extension over $FK$ with trivial conjugation action, whereas a lift over $FK$ of the scalar $-1$ acts by negation on translations. The quotient must be zero. The simultaneous translation image for all $p$ is the product of these images by the coprime orders.

For a chosen $p$ take $a,b\in G_\Omega$ with translations zero at the other study primes. At $p$ take translations of $a$ equal to arbitrary multiples of a first symplectic basis vector on the two rational classes and zero on the negative class. Let $b$ translate only the negative class by the other symplectic basis vector. Their commutator fixes all the radicals above, since those extensions over $\Omega$ are abelian. It also has zero vector translations at every prime. On the two cup primitives it adds the prescribed two coordinates up to a common sign, by the cup differential on the commutator, and it makes no change to the other study primes' primitives. Left multiplication by this commutator on Frobenius elements preserves all progressions and the corrections involving the vector cocycles. It therefore shifts just the indicated row by an arbitrary vector. This is a bijection of the finite Frobenius set under consideration. Taking a finite normal closure over $\mathbf Q$ and averaging the orientations of primes above a rational prime gives the asserted independent uniform law for the contents $c_q$ by Chebotarev.

## Distribution and consequences

The valuations $a_p\ge1$ have joint probabilities $\prod_p p^{-a_p}$ by the Chinese remainder theorem and the prime number theorem in progressions. Here the fixed splitting requirements use only $3,11$. Given $a=a_p$, the probability in (4) of $v_p(d_q)\ge t$ is zero if $a<g_p+t$, and otherwise it is
$$
                         1-p^{-2(a-g_p-t+1)}.
$$
Thus for finite $g_p$ the corresponding factor in (2) is
$$
           \sum_{a\ge g_p+t}p^{-a}(1-p^{-2(a-g_p-t+1)})
                         =p^{-g_p-t}\frac{p^2(p+1)}{p^3-1}.
$$
Passage to these infinite sums is valid since for each fixed $p$ the event $p^A\mid q-1$ has relative density $1/\varphi(p^A)$. This tends to zero and there are only finitely many primes in the list. This proves (2).

The sifted family $\mathcal R_Y$ is a nonempty union of reduced progressions, for example by using $3\bmod 4$, $2\bmod 3$, $3\bmod11$ and $2$ modulo every other odd prime through $Y$. If infinitely many $\gamma_p$ are nonzero, apply (2) with one such $p>Y$ on these progressions. This gives the third condition. The third implies the second since $e_q$ has $2$-part at most $4$ and $d_q$ has $2$-part at most $2$. If only finitely many $\gamma_p$ are nonzero, (1) and (3) force $e_q\mid4$ throughout $\mathcal R_Y$ as soon as $Y$ contains these primes and all the fixed exceptions. Finally the fourth condition follows from the first by using any $k$ good primes in (2), and it forces the first by (1) and (3). This proves the equivalences.