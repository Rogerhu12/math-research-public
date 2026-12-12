# R2563 — Residue-degree normalization on one fixed supersingular fiber detects exactly infinitely many finite usual primaries

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-residue-degree-normalization-on-one-fixed-supersingular-fiber-detects-exactly-infinitely-many-finite-usual-primaries.md)。以下保留全部证明正文。

# Residue-degree normalization on one fixed supersingular fiber detects exactly infinitely many finite usual primaries

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $P_1=(-6,3)$, $P_2=(6,21)$. Fix the old normalizations of [the signed adelic point formula](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). Take a fixed finite old field $F\supset K$ containing the required old markings. Fix one good rational prime $t>3$ inert in $K$, one place of $F$ above it of residue field $k_0=\mathbf F_{t^{2f}}$, and one extension $i$ of this place to $\bar F$ (also denoting an associated embedding by $i$). Write $\widetilde A$ for the good reduction and $m=(-t)^f$. Arithmetic Frobenius over $k_0$ acts by $[m]$ on $\widetilde A$. Indeed the trace at $t$ is zero since cubing is a permutation of $\mathbf F_t$. Let $g$ be an arithmetic Frobenius lift at $i$.

There is one more extension $j$ of this *same* place, fixed independently of all source and study primes, with the following properties. Let $q\equiv-1\bmod120$ run over the good inert auxiliary primes different from $t$ outside the fixed exceptions, putting
$$
 M_q=F H_{90q},\qquad P_q=B D_qW_{A,q}\in A(M_q),\qquad
 D_q=\sum_{a=0}^{q}a\sigma_q^a .
$$
Here $B$ clears fixed old denominators, and the initial lines and full generators $\sigma_q$ are fixed independently of all study primes. Remove a single finite set $S$ of rational primes, containing the exceptions of the signed theorem and of the fixed Kummer data, and all prime divisors of $2t(m-1)B\mathop{\rm N}_{K/\mathbf Q}(\xi)$. Write $n_q$ for the largest divisor of $q+1$ prime to $S$. There is a unique $g$-fixed $n_q$-division $R_q$ of $P_q$. In the single fixed special fiber form
$$
                  U_q=\operatorname{red}_j R_q-\operatorname{red}_i R_q
                      \quad\in\widetilde A(\bar k_0).                   \tag{1}
$$
Both reductions use the same geometric residue algebraic closure, with $j=i\circ h$ for the fixed $h$ specified below.

For any point $y$ in the special fiber write $f(y)=[k_0(y):k_0]$, so $f(O)=1$. Define a set of points using single-source multiples only:
$$
                \Xi_t=\{\,[f(aU_q)]\,aU_q:\ q\text{ as above},
                                                    \ a\in\mathbf Z\,\}.  \tag{2}
$$
Then the following assertions are equivalent:
* The full usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite for infinitely many distinct rational primes $p$.
* $\Xi_t$ is infinite.
* $\Xi_t$ is Zariski dense in $\widetilde A_{\bar k_0}$.

The fixed exceptional set has no effect on these equivalences. Both splitting types of the study prime $p$ are included. The operation in (2) is important: one successful prime alone makes the unnormalized generated group infinite.

## The exact local orders of the actual point

For $p\notin S$ write $c(p)\in\mathbf Z_p$ for the signed coefficient from the point formula, with $2v_p(c(p))=\log_p|\Sha(A/\mathbf Q)[p^\infty]|$, allowing infinity. If $p^s\parallel n_q$ and $s>0$, define
$$
 b_{q,p}=\left(s-v_p(c(p))-
             \min_{\nu=1,2}v_p(L_{q,s}(P_\nu))\right)_+ .              \tag{3}
$$
Use valuation $s$ for a zero row entry modulo $p^s$ in (3). Put $b_{q,p}=0$ when $p\nmid n_q$, and $d_q=\prod_{p\mid n_q}p^{b_{q,p}}$. Then
$$
 \operatorname{ord}U_q=d_q,\qquad
 [M_q(R_q):M_q]=[F^{\rm ab}(R_q):F^{\rm ab}]=d_q^2.                 \tag{4}
$$
The relative conjugates over either base are $R_q+A[d_q]$. The point $\operatorname{red}_i R_q$ belongs to $\widetilde A(k_0)$, whereas the second reduction has exact residue degree $\operatorname{ord}_{d_q}(m)$, with value one at $d_q=1$.

To prove this, put $H=G_{F^{\rm ab}}$. The CM torsion fields are abelian over $F$, hence the Kummer maps of $P_1,P_2$ on $H$ are homomorphisms. For every sufficiently large $p$ their joint image is $(T_pA)^2$, simultaneously for all $p$. For the residual assertion use [the adelic translation argument](../notes/2026-12-12-one-fixed-adelic-commutator-is-visible-on-the-actual-mordell-weil-bocksteins-and-invisible-to-every-ordinary-angular-point.md): $P_1,P_2$ are independent over the CM integers and saturated at all large $p$. Restriction to $H$ preserves independence by the nontrivial CM scalar on each residual line over the abelian quotient. At a split $p$ the two residual characters are distinct, giving both joint translation spaces independently. At an inert $p$ the CM action contains an element outside $\mathbf F_p$, so the translation space is linear over $\mathbf F_{p^2}$. The image in the integral pair of Tate modules is a closed $\mathbf Z_p$-submodule, hence is full by reduction and Nakayama. Across distinct primes surjectivity follows on every finite projection by coprime orders and then by compactness.

We may therefore choose a single $h\in H$ such that
$$
      e_{p,1}=\kappa_{P_1,p}(h),\qquad e_{p,2}=\kappa_{P_2,p}(h)
$$
form a $\mathbf Z_p$-basis of $T_pA$ at every $p\notin S$. The choice involves only two fixed rational points. The old ring class fields are abelian over $K$, so $M_q\subset F^{\rm ab}$. The rational principal ideal $(t)$ splits completely over $K$ in every $H_{90q}$ by ring class reciprocity. Thus $g$ fixes $M_q$ and $P_q$ has old local field of definition at $i$. The affine action of $g$ on its $n_q$-divisions has linear part $[m]$, so $m-1$ being a unit modulo $n_q$ gives exactly one fixed division. The roots are unramified locally by good reduction and prime-to-$t$ finite étaleness. This gives the assertion on the first reduction. At the second place the difference in (1) is the reduction at $i$ of $hR_q-R_q$. This is $n_q$-torsion and specializes injectively.

For $p^s\parallel n_q$, multiplying the latter torsion difference by $n_q/p^s$ gives the evaluation at $h$ of the $p^s$-Kummer class of $P_q$. By the signed point formula it is
$$
 [B\xi]\,c(p)\bigl( L_{q,s}(P_1)e_{p,2}
                            -L_{q,s}(P_2)e_{p,1}\bigr)\pmod {p^s}.     \tag{5}
$$
This uses the equality of actual point classes in $A(M_q)/p^s$; every $p^s$-multiple has zero Kummer homomorphism at this depth on $H$. All fixed scalar factors are units at $p$. Equation (5) and the chosen basis give the first equality of (4). Varying the element of $H$ freely makes the image in $A[p^s]$ the entire $A[p^{b_{q,p}}]$, since the two translation values can vary independently in both elliptic coordinates. Coprime orders give exactly $A[d_q]$ as the joint translation image over $F^{\rm ab}$.

The same signed point congruence makes $P_q$ divisible by $p^{s-b_{q,p}}$ in $A(M_q)$. To see this, use any integral lifts of the two coefficients in the signed formula divisible by the indicated power; fixed inverted denominators are units modulo $p^s$. Combining the coprime divisions makes $P_q$ divisible by $n_q/d_q$ in $A(M_q)$. That rational division is fixed by $g$ and hence must equal $[d_q]R_q$ by uniqueness for $n_q/d_q$. This proves the matching upper bound and the orbit assertion in (4). Translating the $k_0$-rational first reduction by the point of order $d_q$ in (1) gives the residue degree of the second reduction because Frobenius is $[m]$.

## The single global Kummer field recovered by these divisions

Put $\mathcal P=\{p\notin S:c(p)\ne0\}$. One has the following equality of subfields of $\bar F$:
$$
 F^{\rm ab}(R_q:\ q\text{ as above})
   =F^{\rm ab}\bigl([p^{-\infty}]P_1,[p^{-\infty}]P_2:
                                                 p\in\mathcal P\bigr).   \tag{6}
$$
Here the notation on the right adjoins all divisions of both points at the indicated primes. Its Galois group over $F^{\rm ab}$ is $\prod_{p\in\mathcal P}(T_pA)^2$.

Indeed replace $h$ in (5) by any $\delta\in H$ to compute its action on the roots. If the two Kummer coordinates of $\delta$ vanish at every $p\in\mathcal P$, the element fixes them all. Conversely, for a fixed $p\in\mathcal P$, let $v=v_p(c(p))$. At any depth $s\ge1$ one can separately prescribe either coordinate row on $P_1,P_2$, up to a unit, at inert sources with $p^s\mid q+1$, by the [full-depth realization of rows](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). The rational point plane is a direct summand of the finite Selmer group at these primes: the divisible subgroup generated by rational points splits in the discrete Selmer group, and the chosen points generate its rational rank-two part at large $p$. When $v_p(n_q)>s$, multiply the root difference by $n_q/p^s$ to apply the formula directly at precision $s$. An element fixing every $R_q$ must therefore have both fixed-point Kummer coordinates zero modulo $p^{s-v}$ for every $s>v$. This proves (6) by equality of kernels and gives its Galois group by joint surjectivity.

## Removing every false infinity from a single successful prime

Put $G=\langle U_q:q\text{ as above}\rangle$. All its elements have order prime to $S$. Equations (3) and (5) and the same two choices of rows at arbitrarily high precision give
$$
                     G=\bigoplus_{p\in\mathcal P}\widetilde A[p^\infty].
                                                                         \tag{7}
$$
In detail, take $s=v_p(c(p))+a$ for $a\ge1$ and use the separate rows. The multiples $(n_q/p^s)U_q$ from those sources are independent points of exact order $p^a$ generating $\widetilde A[p^a]$, since $[B\xi]$ is a CM unit on the $p$-component and the two fixed Kummer vectors are a basis. Each of these generators is a multiple of a single $U_q$. Formula (3) rules out any other primary.

For $p\notin S$ put $o_p=\operatorname{ord}_p(m)$, $a_p=v_p(m^{o_p}-1)\ge1$. For a point of exact order $p^b$, scalar Frobenius gives
$$
             f(y)=o_p p^{(b-a_p)_+},\qquad
                    \operatorname{ord}([f(y)]y)=p^{\min(b,a_p)}.       \tag{8}
$$
This follows by binomial lifting at the odd prime $p$. For a point of mixed order its degree is the least common multiple of the degrees of its primary components. Formula (8) therefore bounds the normalized $p$-component by $p^{a_p}$ in all cases. Conversely (7) supplies two independent order-$p^{a_p}$ generators as single-source multiples, for which $f(y)=o_p$ is a $p$-unit. Consequently
$$
                          \langle\Xi_t\rangle
                      =\bigoplus_{p\in\mathcal P}\widetilde A[p^{a_p}].
                                                                         \tag{9}
$$
If $\mathcal P$ is finite then (9) bounds (2) by a finite group. If $\mathcal P$ is infinite then (2) contains points of infinitely many distinct prime orders by (7) and (8). On an integral algebraic curve an infinite set of geometric points is Zariski dense. This proves the equivalences.

There is also an exact growth threshold in finite residue fields:
$$
 |\mathcal P|=\infty
  \quad\Longleftrightarrow\quad
 \sup_{d\ge1}\frac{\#(G\cap\widetilde A(\mathbf F_{|k_0|^d}))}{d^2}
                        =\infty.                                      \tag{10}
$$
The cardinality in the numerator is $\prod_{p\in\mathcal P}p^{2v_p(m^d-1)}$. If $\mathcal P$ is finite this is at most $d^2\prod_{p\in\mathcal P}p^{2a_p}$ by (8). In the other direction choose any $s$ successful odd primes and let $d$ be the least common multiple of their $p-1$. For each chosen $p$, the valuation of $m^d-1$ is $a_p+v_p(d)$. Thus the square root of the ratio is at least $\prod p/d$, which exceeds $2^{s-1}$ because these $s$ integers $p-1$ are all even and $d\le 2^{1-s}\prod(p-1)$. This proves (10).

The objects in (1) and (2) use fixed exterior data and actual algebraic divisions of the original signed point sequence. The Zariski density in (2), or equivalently the unbounded growth in (10), remains to be proved for this sequence.
