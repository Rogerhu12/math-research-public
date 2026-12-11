# R1902 — Depth-independent short reflection tuples for both native Robert columns at a finite set of study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-depth-independent-short-reflection-tuples-for-both-native-robert-columns-at-a-finite-set-of-study-primes.md)。以下保留全部证明正文。

# Depth-independent short reflection tuples for both native Robert columns at a finite set of study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $A=K(\sqrt[3]{10})$, and fix complex conjugation $c$. Let $P$ be a nonempty finite set of sufficiently large good study primes of either CM type. Write $R_{p,a}=\mathbf Z/p^a$ and $O_{p,a}=\mathcal O_K/p^a$. Use the two actual normalized $c$-invariant Robert columns $z_{+,p},z_{-,p}$ from [the reflection calculation](../notes/2026-12-11-reflection-primes-a-rational-descent-of-the-two-robert-cups-and-a-single-ideal-in-a-division-point-field.md) and [its ordinary extension](../notes/2026-12-11-the-two-ordinary-euler-factors-and-the-single-reflection-norm-ideal-on-the-conjugate-division-axis.md). All normalizations are by units at the primes under consideration.

For each positive integer $t$ there is a fixed finite set of positive integers $D=D(P,t)$, all prime to $P$, with the following property. For **every** choice of depths $a_p\ge1$ there are infinitely many integers $n$ with $v_p(n)=a_p$ for $p\in P$ and at least $t$ distinct primes
$$
                   q_i=d_i n-1,\qquad d_i\in D, \qquad q_i\equiv-1\bmod 360 .
$$
At each $q_i$ and for every $p\in P$, the two square-Frobenius evaluations on the native columns are both units in the marked real line $R_{p,a_p}$. The prime set of the columns is fixed before the slopes are chosen. The slopes are independent of every depth.

Moreover, put $s=|P|$, $r_0=3+3s$. When $t>2s r_0$, the same primes support *two* genuine additive ray characters of $A$ of exact order $M=\prod_{p\in P}p^{a_p}$. They split at every place of $A$ over $2,3,5,11$ **and over every member of $P$**. The transferred cups of the corresponding native columns have identical local values at all the $q_i$. There is a single one of these rational primes at which this common value has order $M$. The difference descends, after the standard $\sqrt{-3}$ normalization, to a locally zero rational class with coefficient $E[M]$. The common primitive local value belongs to the two individual classes before subtraction.

## Simultaneous first-order marking in the actual fields

For $p\in P$ set $B_p=A(E[p])$ and let $F_p/B_p$ be the elementary $p$-extension defined by evaluation on both residual Robert columns. These fields are normal over $\mathbf Q$. Indeed the two eigenspaces over $A$ are preserved as a pair by the old cubic group and conjugation, with the CM coefficient action included. The two-column primitivity and independence in the reflection calculation identify the joint translation readings with $E[p]^2$ over $B_p$. In the split case this assertion applies on both CM axes, as in the ordinary extension cited above. A CM scalar $2$ exists in the residual Cartan over $A$ in each case.

Put $B=\prod_{p\in P} B_p$ and $F=\prod_{p\in P}F_p$, where products of fields denote composita. The extension $B/A$ is abelian. The field $F_p\cap B$ is equal to $B_p$. To see this, the quotient of $\operatorname{Gal}(F_p/B_p)$ belonging to this intersection has trivial Cartan conjugation because $B/A$ is abelian. Scalar $2$ acts by multiplication by $2$ on the whole translation group, so such a quotient is zero. Thus $\operatorname{Gal}(F_pB/B)$ retains **all** its original translations. Over $B$ the different translation extensions have prime-power degrees for distinct primes. They are jointly linearly disjoint, since the compositum of any previously adjoined such extensions has degree dividing the product of their degrees. Consequently
$$
           N=\operatorname{Gal}(F/B)=\prod_{p\in P} E[p]^2.
$$
This argument permits a member of $P$ to divide the order of the Cartan at another member. No coprimality of the division degrees was used.

Write $G=\operatorname{Gal}(F/\mathbf Q)$. Every factor of $N$ lies in $[G,G]$. Lift any Cartan element acting by the scalar $2$ at the chosen prime to $\operatorname{Gal}(F/A)$. Its commutator with a translation supported at that prime is the original translation. Thus the maximal abelian subfield $F_{\rm ab}$ of $F/\mathbf Q$ is contained in $B$. In particular its conductor has exponent at most one at each $p\in P$. Indeed $A$ is unramified there, the residual CM Cartan at that prime has order prime to $p$, and all the other good prime-to-$p$ division representations are unramified there. The local compositum is tame. For an abelian extension of $\mathbf Q$ this bounds the conductor exponent at an odd prime by one.

Choose $\gamma=u c$ with $u\in N$. Its square evaluates on each $c$-invariant column by $v+cv$, with $v$ an arbitrary translation on that column. This is onto the real line for both kinds of study prime since $2$ is invertible. Choose both real coordinates equal to one for each $p\in P$, using the product description of $N$. Let $\mathcal C$ be the conjugacy class of $\gamma$. Each of its members restricts to complex conjugation on $F_{\rm ab}$. Thus every prime with class $\mathcal C$ has a mark giving the two indicated residual units simultaneously at every study prime.

For inert $q$ of good reduction for $E$, the square of rational Frobenius on the entire Tate module acts as $[-q]$. This follows from $a_q(E)=0$ and the characteristic polynomial of Frobenius. If $p^a\mid q+1$, the two values on this square at depth $a$ are therefore unambiguous as cocycle evaluations, and reduce to the prescribed residual units. At the chosen $c$-fixed place of $A$ they lie on the same real line. Explicitly, the marked semilinear Frobenius on $E[p^a]$ is an involution, conjugate to $c$ by a change of Cartan frame. If its residual frame is fixed, the remaining ratio has norm one in the group of principal units of $O_{p,a}$, on which $H^1(\langle c\rangle,-)=0$ because its order is odd. The change can preserve the original residual frame. This works also for the two exchanged ordinary factors.

## A distribution exponent independent of the cyclotomic depth

Take $f=\operatorname{lcm}(360,\operatorname{cond} F_{\rm ab})$, and let $f_0$ be its prime-to-$P$ part, $U=\prod_{p\in P}p$. Use slopes $d_i=2^i f_0$, $1\le i\le k$, where $k$ is to be fixed. For any depths let $M=\prod p^{a_p}$ and put
$$
      n=M(1+Ux),\qquad L_i(x)=A_i x+b_i,\qquad
      A_i=d_iMU,\quad b_i=d_iM-1.
$$
Every $L_i$ is $-1\bmod f$, since the $p$-part of $f$ is at most $p$. Its intercept $b_i$ is a unit modulo $A_i$. The system is admissible. At any prime dividing $MU$ the forms are all $-1$ modulo that prime. At every other prime one may take $1+Ux=0$ modulo the prime. The desired values of $n$ have $v_p(n)=a_p$ exactly.

For clarity, the distribution theorem used here is Murty–Petersen, [*A Bombieri–Vinogradov theorem for all number fields*, Theorem 0.2](https://www.math.fsu.edu/~aluffi/archive/paper443.pdf). For a finite Galois extension of $\mathbf Q$ with a prescribed conjugacy class, take an abelian subgroup meeting the class and write $J$ for its fixed field. The theorem gives distribution for all exponents below $1/\max(2,[J:\mathbf Q]-2)$, with the disjoint cyclotomic moduli in the sum. This form controls the dependence on the degree of the abelian base change.

Indeed let $F_i=F\mathbf Q(\mu_{A_i})$. Its Galois group embeds into $G\times(\mathbf Z/A_i)^\times$. The pair $(\gamma,b_i)$ belongs to this subgroup because both components restrict to complex conjugation on $F\cap\mathbf Q(\mu_{A_i})=F_{\rm ab}$. Its conjugacy class has size $|\mathcal C|$, since restriction to $G$ is surjective and conjugation acts trivially on the second component. In particular the density of this class equals
$$
        \frac{|\mathcal C|}{[F:F_{\rm ab}]\,\varphi(A_i)} .
$$
The inverse image of $\langle\gamma\rangle$ under restriction to $G$ is abelian, being a subgroup of $\langle\gamma\rangle\times(\mathbf Z/A_i)^\times$. It meets the desired class and its index is at most $|G|$. We may use any single
$$
       0<\theta<1/\max(2,|G|-2)
$$
for all $i,k$ and all depths. Error constants and starting values of $x$ may depend on $i,k$ and the depths.

Take the fixed sieve integer $D_0$ to be the product of primes dividing $2 f_0 U\operatorname{disc}F$. For $(r,D_0)=1$ one has $F_i\cap\mathbf Q(\mu_r)=\mathbf Q$, by disjoint ramification at finite primes and the absence of nontrivial everywhere unramified extensions of $\mathbf Q$. Also $(r,A_i)=1$. For $x$ in a specified residue modulo $r$, counting $L_i(x)$ in the class $\mathcal C$ amounts to counting primes in the displayed class of $F_i$ and the corresponding residue modulo $r$. The count is restricted to the interval from $A_i X+b_i$ to $2A_i X+b_i$. The maximum over endpoints in Theorem 0.2 permits this subtraction, decreasing $\theta$ slightly if desired. The two unrestricted distribution requirements on the integer parameter in Maynard's Hypothesis 1 follow from counting integers in progressions. Thus Hypothesis 1 holds with $\mathcal A=\mathbf N$, with $\mathcal P$ the primes of class $\mathcal C$ in $F$, and with the fixed $D_0$.

The prime number theorem in the class of $F_i$ gives, for fixed $k$ and depths,
$$
 \frac{\varphi(A_i)}{A_i}
 \#\{X\le x<2X:L_i(x)\in\mathcal P\}
 \sim \frac{|\mathcal C|}{[F:F_{\rm ab}]}\frac{X}{\log X}.
$$
After multiplication by $\varphi(D_0)/D_0$ the constant is positive and independent of $k,i$ and of the depths. In [Maynard, *Dense clusters of primes in subsets*, Theorem 3.1](https://doi.org/10.1112/S0010437X16007296), take any smaller positive density constant. The theorem then allows $k=k(P,t)$ sufficiently large to ensure that at least $t$ prime values of the indicated class occur for $\gg X/(\log X)^k$ different parameters $x$ in every sufficiently large dyadic interval. The admissibility and positive coefficients hypotheses hold as above. Coefficients and $D_0$ are constant before $X$ tends to infinity. This proves the assertion on the short tuples for all depths with the same slopes. The quotient $n/M$ can have a prime divisor outside any prescribed finite set, since the number of integers in such an interval supported on a fixed finite prime set is only a fixed power of $\log X$.

## Exact common inertia at one marked rational prime

Take $t$ of the resulting positions, always using the unique $c$-fixed place of $A$ over each $q_i$. For all $p\in P$ use the single old set enlarged by **every** study prime in $P$. The anti-invariant $S_A$-unit lattice has rank at most $r_0=3+3|P|$. The three fixed rows are the ordinary anti-unit and the exchanged prime pairs over $3$ and $11$. Each study prime introduces at most three exchanged pairs. The indices in the valuation sequences divide powers of the fixed class number of $A$, which is a unit at the allowed study primes. The ray exact sequence as in [the one-place and several-place calculation](../notes/2026-12-11-the-fixed-unit-obstruction-at-one-short-reflection-prime-and-simultaneous-ray-characters-at-several-such-primes.md) shows that a normalized tame array at these positions comes from a character split on this full $S_A$ precisely when it annihilates the corresponding rows $D_p$. The residue fields are $\mathbf F_{q_i^2}$ and $q_i\equiv-1\bmod p^{a_p}$, so the plus rows vanish. Any such character is unique at its given normalization.

Write $s_{\pm,i,p}$ for the two deep readings, units at every position. At $p$ choose $v_p=(v_i)_i$ in the common kernel of
$$
           D_p\operatorname{diag}(s_{-,i,p}),\qquad
           D_p\operatorname{diag}(s_{+,i,p}).
$$
There are at most $2r_0$ rows over $R_{p,a_p}$. Smith reduction exhibits a free direct summand of the ambient coordinate module of rank at least $t-2r_0$ in this kernel. Its reduction in $\mathbf F_p^t$ can have at most $2r_0$ coordinates identically zero, by dimension. Since $t>2s r_0$, there is a single index $i_0$ outside all these exceptional coordinate sets. Independently for each $p$ choose $v_p$ in its free summand with $(v_p)_{i_0}$ a unit. The two arrays $s_{-,i,p}v_i$ and $s_{+,i,p}v_i$ yield the required pair of ray characters at $p$. The Chinese remainder theorem combines them across $P$ without losing the splitting at any other study prime.

At every auxiliary position the two transferred cups have identical finite–tame evaluation $s_{+,i,p}s_{-,i,p}v_i$, with the common local basis and the two opposite cubic projectors of the reflection calculation. At $i_0$ this is a generator for every $p^{a_p}$. The old and study localizations vanish by the common splitting conditions. Each cup is anti-invariant under $c$; multiplication by $\sqrt{-3}$ gives descent to $\mathbf Q$ without changing the additive order. Since $E[M]$ is the direct sum of these prime-power coefficients, the two local values at $i_0$ both have exact order $M$, and their global difference is locally zero.

The other auxiliary inertia values are needed for the global unit relations. These tuples consequently allow full primitive common evaluation at one named position after the support is chosen. They do not produce characters ramified only there. In particular they impose no bounded-order condition on the residue of the fixed anti-unit at that position. The field $F$, and hence the finite slope set, may vary with the finite study set $P$. The strict group after introducing all auxiliary primes is a subgroup of the original strict group, and no nonzero class in its usual Tate–Shafarevich quotient is proved or bounded here.