# R2433 — The exact independent denominator laws of one integer quaternionic moment over varying auxiliary primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-independent-denominator-laws-of-one-integer-quaternionic-moment-over-varying-auxiliary-primes.md)。以下保留全部证明正文。

# The exact independent denominator laws of one integer quaternionic moment over varying auxiliary primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $B_2(q)$ be the full rational integer quadratic moment of the unaveraged toric sum at the good split auxiliary prime $q$. At each sufficiently large original prime $r$ let
$$
       t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|\in
                    2\mathbf Z_{\ge0}\cup\{+\infty\}.
$$
For a finite list of original primes take arbitrary depths $a_r\ge1$. Condition on $q$ satisfying $q\equiv1\bmod r^{a_r}$ and $r\nmid\#E(\mathbf F_q)$ for each of them, in addition to splitting in $K$. These conditions have positive density. We can instead specify $v_r(q-1)=a_r$ exactly.

**Theorem.** Under either conditioning, in natural prime density the joint distribution of the actual integer valuations is
$$
    \big(\min(a_r,v_r(B_2(q)))\big)_r
        \ \stackrel{\rm law}{=}\ \big(\min(a_r,t_r+2Z_r)\big)_r ,
       \qquad \Pr(Z_r\ge j)=r^{-j}\quad(j\ge0),                     \tag{1}
$$
with independent $Z_r$. Conditional on compatible further Frobenius data in a fixed finite abelian-over-$K$ extension Galois over $\mathbf Q$ the same assertion holds. The labels of the cyclic groups need not be chosen consistently at different $q$.

For the unconditioned good split primes define
$$
   \Delta(q)=
       \prod_{\substack{r\ {\rm sufficiently\ large}\\
                    r\mid q-1,\ r\nmid\#E(\mathbf F_q)}}
                 r^{(v_r(q-1)-v_r(B_2(q)))_+} .
$$
This is the regular part of the denominator of $B_2(q)/(q-1)$. Then for each fixed $r$ in range and $h\ge1$ the relative density of $r^h\mid\Delta(q)$ is
$$
     \frac{\rho_r(1-r^{-1})}{(r-1)(1-r^{-3})}\,
                 r^{1-h-t_r},\qquad
 \rho_r=
 \begin{cases}
    1-1/(r-1)&r\text{ split in }K,\\
    1-1/(r+1)&r\text{ inert in }K .
 \end{cases}                                                     \tag{2}
$$
Use $r^{-\infty}=0$. These events are independent across any fixed finite set of distinct $r$. Consequently finiteness of the original usual primary group at infinitely many distinct primes is equivalent to the following statement about **one integer per auxiliary**: for each $b$ the set of split primes $q$ where $\Delta(q)$ has at least $b$ distinct prime factors has positive lower relative density. This criterion also covers an arbitrarily sparse infinite set of successful primes.

## Finite governing data at an arbitrary thickness

We use [the point-pairing scalar](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md) for two fixed independent rational points $P,Q$. For $n=r^a$ let $x,z$ be their Kummer cocycles in $V=E[n]$ and $b(v,w)=e_n(Jv,w)$ with $J=[\sqrt{-3}]$. Over the division field these cocycles restrict to homomorphisms. Choose a continuous primitive $f$ with
$$
                    d f=b(x\cup z)
$$
in $\mu_n\otimes\varepsilon_K$. It exists since restriction to $K$ is injective at odd $r$, the local Kummer images are isotropic and stable under $J$ over $K$, and the locally trivial Brauer group is zero. The cocycles and finite cochains factor through finite Galois quotients. Take $\Sigma$ containing all their ramification, all the study primes and all bad primes for the curve. Ignore the finitely many $q$ in $\Sigma$.

Let $B_0$ be the compositum of the division fields at the indicated powers, the specified abelian-over-$K$ data and the cyclotomic fields needed for the congruences. Adjoin to $B_0$ the $n$th roots of generators of the prime ideals over $\Sigma$ and their conjugates, for each indicated $n$, to get $B$. Exactly as in [the residual joint distribution](../notes/2026-12-12-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md), the joint evaluations on $G_B$ now surject onto
$$
                             \prod_r (E[r^{a_r}])^2 .             \tag{3}
$$
For precision, over $K(E[r])$ the residual image is full by irreducibility over $\mathbf Q$, the central scalar and independence of the two point classes. Passing to $B_0$ preserves the residual image because the scalar $-1$ lifts over $K$ and acts trivially on the abelian-over-$K$ quotient and by $-1$ on both point evaluations. The corresponding residual Kummer homomorphisms are reductions of the full evaluations on $G_{B_0}$. Hence Nakayama gives the full image at $r^{a_r}$ there. Adjoining the radicals preserves the residual image by the same scalar argument: a lift of the scalar acts on the Kummer group modulo $r$ through the cyclotomic character, which is one. Nakayama applies again. Separate surjectivity implies simultaneous surjectivity by coprimality of the orders.

## Translation of the actual integral pairing

Fix the data over $B$, with Frobenius $\gamma$ on each $V$ such that $1-\gamma$ is invertible, by regularity. Conjugation by a kernel element can normalize both $x(\gamma)$ and $z(\gamma)$ to zero at each thickness by (3). With a choice of place over the split prime and a primitive $n$th root, use the local $n$th-power residue logarithm to label the angular quotient. At old places of $K$ the unramified local character is determined by the Kummer data on prime generators via the ratio to their conjugates. A local coboundary ambiguity on descent changes the local lifting cochain by the corresponding affine translation and does not change the reciprocity summand.

More explicitly the comparison of two primes in the same fixed fiber uses the local terms
$$
           \operatorname{inv}_w\big(u\cup f-e_n(y_w\cup z)\big)
$$
for the first point obstruction cochain $y_w$ and additive angular character $u$. This is the reciprocity expression in the residual joint proof and follows verbatim over $\mathbf Z/n$ from $df=b(x\cup z)$ and $dy=-u\cup Jx$ for the global bottom cochain. If the local difference is $da_w$, the new local lift is obtained by subtracting $a_w Jx$, making the difference of these expressions a coboundary. At the varying prime $q$ both normalized cocycles are literally zero, so one uses the zero lift and only the unramified $f(\gamma)$ paired with the tame character remains. Local reciprocity on a uniformizer and a unit in power-residue coordinates gives evaluation up to a fixed orientation sign. Thus within a fixed normalized fiber the actual $D_{u,a}(P,Q)$ varies by exactly the primitive value, up to a unit fixed by the coordinates.

For $h_1,h_2\in G_B$ the commutator adds
$$
                -b(x(h_1),z(h_2))+b(x(h_2),z(h_1))
$$
to $f(\gamma)$ by the cochain identity. It preserves both evaluations and all the base data. Perfection and (3) realize every element of $\mathbf Z/n$ independently at every $r$. Left multiplication by these commutators is bijective on each normalized fiber; the other evaluation fibers are bijective to it by the preceding conjugations. Hence the truncated valuation of the pairing has exactly the distribution of the valuation of a uniform element of $\mathbf Z/n$, independently for different $r$. The value itself uses marking choices, but its valuation is conjugacy invariant and independent of orientation. Chebotarev counts group elements with the appropriate class weights. Applying the exact square identity for the point pairing gives (1).

## Summing the depth strata

After excluding finitely many primes, CM open image gives joint full unit images over $K$ on arbitrary finite lists of the remaining prime powers. Given $q\equiv1\bmod r$, residual Frobenius is uniform in the norm-one Cartan of size $r-1$ or $r+1$. Only the identity has eigenvalue one. The regular fraction is therefore $\rho_r$, unaffected by further determinant congruences. For split rational primes the same rule follows from degree-one primes of $K$, since the two conjugate markings have identical tests. The probability that $v_r(q-1)=a$ is $r^{-a}$ for each $a\ge1$. For $t_r$ finite sum first over the untruncated geometric variable in (1); detection to depth $h$ requires $a\ge h+t_r+2j$ at $Z_r=j$. The sum is
$$
  \rho_r\sum_{j\ge0}(1-r^{-1})r^{-j}
               \sum_{a\ge h+t_r+2j}r^{-a}
       =\frac{\rho_r(1-r^{-1})}{(r-1)(1-r^{-3})} r^{1-h-t_r}.
$$
The infinite case gives no detections by the point-pairing formula. Finite truncations in all depths have the joint product laws already proved; the discarded tails are bounded in upper density by the corresponding cyclotomic congruence densities, tending to zero. This proves (2) and independence. Products of positive factors give the stated positive lower densities for every finite choice of successful primes. In the opposite direction no prime with infinite primary divides any $\Delta(q)$, by the unsquared ideal theorem. This proves the equivalence without any uniform Chebotarev estimate in a growing set of study primes.
