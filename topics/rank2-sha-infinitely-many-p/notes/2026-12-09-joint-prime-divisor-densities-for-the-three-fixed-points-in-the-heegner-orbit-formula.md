# Joint prime-divisor densities for the three fixed points in the Heegner orbit formula

Use the curves, field $F$, three points $P,Q,S$, eligible study primes, and integers $J_q,L_q,h_p$ of [the alternating Mordell–Weil formula](2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md). In the CM case put $K=\mathbf Q(\sqrt{-3})$. Count auxiliary rational primes $q$ in the set $\mathcal I$ inert in both $K,F$ for the CM curve; for the non-CM curve $389\mathrm a1$ use all $q$ inert in $F$. Remove the finitely many bad and ramified primes. All densities below are natural prime densities *relative to this set*. We allow exclusion of a fixed finite set of study primes as in the preceding theorem. In the CM case retain the ordinary study primes split in $K,F$.

For every $j\ge1$ the exact densities of $p^j\mid J_q$ are
$$
 D_p(j)=
 \begin{cases}
 \displaystyle\frac{p^{-j}}{1-p^{-3}}& \text{for }y^2=x^3+225,\\[6pt]
 \displaystyle\frac{(1+p^{-1})p^{-2j}}{(1-p^{-3})(1-p^{-4})}
       & \text{for }389\mathrm a1.
 \end{cases}                                                          \tag{1}
$$
For any finite set of distinct eligible primes and any prescribed exponents $j_p\ge1$ the joint density is the product $\prod_p D_p(j_p)$. For $L_q$ the same formula holds with $j_p+h_p$ in place of $j_p$, with $D_p(\infty)=0$.

In particular, for the CM curve, for every fixed integer $B$ and after excluding any fixed finite set of primes, the subset of $q\in\mathcal I$ for which $J_q$ has at least $B$ distinct eligible prime divisors has relative density one. The same assertion with $L_q$ follows if $\sum_p D_p(1+h_p)$ diverges; this divergence for the original classes has not been proved.

## The torsion and Kummer distributions

Fix finitely many study primes and coefficient exponents. For the CM curve the torsion image over $K$ is open in the adelic Cartan, for $389\mathrm a1$ it is open in $\mathrm{GL}_2(\widehat{\mathbf Z})$. Thus outside a fixed set of primes these finite factors are full and independent. A ramified prime of $F$ away from the fixed conductor and all the selected primes ensures disjointness of $F$ and the joint torsion field. In the CM case, after restricting to $q\in\mathcal I$, the remaining torsion coordinates are uniform in the simultaneous coset of complex conjugation. At a split study prime the local matrix is of the form $\operatorname{diag}(a,b)c$, where $c$ interchanges the two rank-one factors; choose conjugate bases so that its two off-diagonal entries are one.

Write $e=v_p(d_q)$. For the CM curve $a_q(E)=0$ on $\mathcal I$, $d_q=q+1$. The congruence $e\ge k$ is $ab=1\bmod p^k$ and has relative density $1/\varphi(p^k)$ for $k\ge1$. For the non-CM curve the corresponding matrix has trace $0$ and determinant $-1\bmod p^k$. As $p$ is odd, the two roots of its characteristic polynomial are distinct modulo $p$. The pertinent matrices form the single conjugacy class of $\operatorname{diag}(1,-1)$ over $\mathbf Z/p^k$ with centralizer of size $\varphi(p^k)^2$. Its relative density is $1/\varphi(p^k)^2$. These tests at the different study primes are independent.

Given the torsion action at level $k+1$ with $e=k\ge1$, evaluate the Kummer classes of the three fixed points at the prime of $F$ above $q$, with coefficients $T_k=E[p^k]$. The two positive coordinates are independent and uniform in a free line over $\mathbf Z/p^k$, and the third is independently uniform in the negative line. To check this, first pass to the compositum of $F$ and the selected torsion fields of one higher exponent. Restriction on each coefficient module is injective by the simultaneous central scalar $-I$. The mod-$p$ Kummer evaluations of $P,Q$ generate $E[p]^2$ there by irreducibility and $\operatorname{End}_{G_F}E[p]=\mathbf F_p$, since a missing factor would give a relation between the rational points modulo $p$. The sign on $S$ separates the third copy using the automorphism trivial on the torsion and nontrivial on $F$. Its restriction still has full order. Nakayama's lemma gives the full three copies at depth $k$, and primary decomposition gives their full product for the selected primes.

The Frobenius at the prime of $F$ is the square of a rational Frobenius lift $f$. On $T_k$ the prescribed matrix $A$ satisfies $A^2=1$ with two free eigenlines. Varying a lift by a translation changes a Kummer evaluation of sign $\epsilon$ by the image of $1+\epsilon A$ on that translation coordinate, up to an invertible change of variable. This is the whole indicated eigenline and all fibers have equal size. The initial value also lies in that line: conjugating $f^2$ by $f$ fixes it, and the coboundary ambiguity vanishes because $A^2=1$. These are computations in finite Galois extensions, so counting lifts gives the asserted natural densities by Chebotarev, including joint independence. The orders of the evaluations equal those of the ordinary reductions modulo $p^k$ via the unramified Kummer map.

Thus with $e=k$ the deficits $k-v_p U_q$ and $k-v_p V_q$ have the respective laws of $\min(A_0,k)$ and $\min(B_0,k)$ for two independent geometric variables with
$$
 \Pr(A_0\ge i)=p^{-i},\qquad \Pr(B_0\ge i)=p^{-2i}\quad(i\ge0).
$$
To have $v_p J_q\ge j$ is exactly to have $k\ge j+A_0+B_0$. This description is legitimate even at the truncated endpoints because $j\ge1$. Summing the exact torsion-depth masses gives
$$
 D_p(j)=\mathbf E\!\left[\varphi(p^{j+A_0+B_0})^{-d}\right],
 \quad d=1\text{ in the CM case},\quad d=2\text{ otherwise}.
$$
For $0<x<1$, $\mathbf E[x^{A_0+B_0}]=(1-p^{-1})(1-p^{-2})/((1-x/p)(1-x/p^2))$. Substitution of $x=p^{-d}$ gives (1). For finite selections of study primes first truncate all the $k$; the upper density of what is discarded is bounded by the sum of $1/\varphi(p^k)^d$ at the cutoffs. Letting the cutoffs tend to infinity proves the product formula. The corresponding statement for the actual derivatives follows from the integral equality $v_p L_q=\max(0,v_pJ_q-h_p)$.

Finally the CM ordinary study range contains the completely split primes of a fixed finite Galois extension outside a finite set; its reciprocal-prime sum diverges by Chebotarev and partial summation. For each finite selection the count of first-power divisors of $J_q$ has the distribution of a sum of independent Bernoulli variables, with expectation the sum of $D_p(1)$ and variance at most that expectation. For arbitrarily large expectations Chebyshev's inequality makes the upper density of fewer than $B$ such divisors arbitrarily small. The argument with $D_p(1+h_p)$ is identical under the displayed divergence condition. The unconditional density-one statement concerns the three actual reduction coordinates before the fixed Heegner factors are applied.
