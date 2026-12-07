# R1225 — 单惰性Heegner轨道的二阶整格商与整个主部指数

状态：**已证明（中间结果）**。会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。以下是固定389a1曲线、每个允许惰性辅助素数的完整点格准则，给任意深度与整个通常主部的指数界；实际类的阶是否含无穷多个不同素因子仍开放。旧四阶tensor稿已有受限二阶测试，本文不将其重登记为新发现。


Fix $E/\mathbf Q:y^2+y=x^3+x^2-2x$ and $K=\mathbf Q(\sqrt{-7})$. For any good prime $\ell\nmid14\cdot389$ inert in $K$, put $n=\ell+1$. We construct a finite-order class $B_\ell$ in an integral Mordell–Weil quotient, independently of $p$. If $p$ is sufficiently large, $p^a\parallel n$ and $b=v_p(\operatorname{ord}B_\ell)>0$, then

$$
p^{a-b}\Sha(E/\mathbf Q)[p^\infty]=0.
$$

In particular this is a bound on the exponent of the entire usual primary group, which is finite. There is no splitting or ordinarity condition on $p$ and no divisibility condition on $a_\ell(E)$. The proof uses Darmon's published divisibility theorem for Heegner points.

## The integral point and its quotient

The two independent rational points on $E$, the class-number-one Heegner setting for $K$, and the vanishing $Y_1=O$ of the conductor-one CM image for the fixed cusp-normalized modular parametrization are recorded in [R2](../results/R2-explicit-rank-two-curve.md) and [R1082](../results/R1082-classical-minus-seven-split-heegner-single-test.md). Fix the same prime ideal above $389$. For the order $\mathcal O_\ell$ let $H=K[\ell]$ be the ring class field and $Y=Y_\ell\in E(H)$ the image of its marked CM isogeny, obtained using the invertible $\mathcal O_\ell$-ideal above $389$. The ring class exact sequence and $\mathcal O_K^\times=\{\pm1\}$ give
$G=\operatorname{Gal}(H/K)\cong\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times\cong C_n$.
For a generator $\sigma$ write $\Delta=\sigma-1$, $N=\sum_{g\in G}g$. The Hecke norm relation gives $NY=a_\ell(E)Y_1=O$ (Darmon, Proposition 3.10).

Let $M=E(H)/E(H)_{\rm tors}$, $V=\ker(N:M\to M)$, and define

$$
B_\ell=Y\bmod\Delta^2V\ \in V/\Delta^2V.
$$

Here and below $Y$ also denotes its image in $M$. The lattice $V$ is saturated in $M$. The only $\Delta$-fixed vector in $V\otimes\mathbf Q$ is zero, since $N$ acts by $n$ on fixed vectors. Thus the quotient is finite. It uses the square of the augmentation ideal and is independent of the choice of cyclic generator. Translating the marked child by $G$ preserves the order of the class.

## Exact relation to the complete second derivative

Write $D_i=\sum_{t=0}^{n-1}\binom ti\sigma^t$ for $i=1,2$, $W=D_1Y$, $U=D_2Y$. Both belong to $V$. For odd $p^a\parallel n$ and $0\le j\le a$ one has

$$
U\in p^jM\quad\Longleftrightarrow\quad p^{a-j}(B_\ell)_{(p)}=0.
\tag{1}
$$

Indeed, $\Delta D_i=\binom ni-\sigma D_{i-1}$ with $D_0=N$ (Darmon, Lemma 3.9). Hence $\Delta W=nY$ and $\Delta U=\binom n2Y-\sigma W$. Applying $\Delta$ again gives

$$
\Delta^2U=nAY,\qquad A=\big((n-1)\Delta-2\sigma\big)/2\in\mathbf Z_p[G].
$$

Put $V_p=V\otimes\mathbf Z_p$, $n=p^am$ and $e=m^{-1}\sum_{g\in C_m}g$, where $C_m\subset G$ has order $m$. On $(1-e)V_p$, $\Delta$ is an automorphism. Indeed, after reduction modulo $p$ and extension to $\overline{\mathbf F}_p$, the prime-to-$p$ part of $\sigma$ has nontrivial eigenvalues on this summand and its $p$-part is unipotent. It follows that $(1-e)U\in p^a(1-e)V_p$. On $eV_p$ the reduction of $\Delta$ is nilpotent and $A=-1+((n-3)/2)\Delta$ is an automorphism. There $\Delta^2$ is injective and commutes with $A$. Thus $eU$ belongs to $p^jeV_p$ exactly when $(n/p^j)eY$ belongs to $\Delta^2eV_p$. Using saturation and $m\in\mathbf Z_p^\times$ proves (1). In particular $0\le b\le a$. If $b>0$, the first $j$ for which $U$ is nonzero modulo $p^jM$ is $j=a-b+1$.

For every sufficiently large $p$ the image on $E[p]$ is $\mathrm{GL}_2(\mathbf F_p)$. As $H/\mathbf Q$ is generalized dihedral and solvable, the image of $\operatorname{Gal}(\overline{\mathbf Q}/H)$ contains $\mathrm{SL}_2(\mathbf F_p)$, a perfect group acting without invariant vectors. Thus $E(H)[p]=0$ uniformly in $\ell$. The test in $M/p^jM$ is precisely the divisibility test for the actual point in $E(H)/p^jE(H)$.

## Finite-level descent and the exponent of the usual group

Exclude the fixed finite set in Darmon, §2.1: $2,3$, primes below $(\operatorname{rank}E(K)-1)/2$, primes of non-full $p$-adic image and prime divisors of the product of Néron component orders. The image condition is cofinite by Serre's open image theorem for this non-CM curve (it has multiplicative reduction at $389$). We may also omit $7$ and $389$.

For $q=p^j$ with $1\le j\le a$, Darmon's Lemma 3.14 makes $\ell$ admissible because it is inert and $q\mid\ell+1$. Let $r_q^\pm$ count the cyclic factors of order exactly $q$ in $\mathrm{Sel}_q(E/K)^\pm$. The invariant $\rho_q$ of §3.3 is $\max(r_q^+,r_q^-)-1$ when these are unequal and $r_q^+$ when equal. In all cases $\rho_q\ge r_q^+-1$. By Theorem 3.15, $2<\rho_q$ forces $D_2Y=0\bmod qE(H)$. Therefore

$$
U\ne0\bmod qE(H)\quad\Longrightarrow\quad r_q^+\le3.
$$

Since $p$ is odd, quadratic restriction identifies the plus group with $\mathrm{Sel}_{p^j}(E/\mathbf Q)$. This in turn equals $\mathrm{Sel}_{p^\infty}(E/\mathbf Q)[p^j]$ since $E(\mathbf Q)[p^\infty]=0$. Write the usual infinite-level Selmer group abstractly as $(\mathbf Q_p/\mathbf Z_p)^{r_p}\oplus A_p$ with $A_p$ finite. The Kummer sequence and divisibility of $E(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p$ identify $A_p$ up to isomorphism with the primary Tate–Shafarevich group modulo its maximal divisible subgroup. By the Cassels–Tate pairing, the cyclic factors of each order in $A_p$ come in pairs. The $p$-parity theorem of T. and V. Dokchitser gives even $r_p$, since $E$ has root number $+1$. Thus
$r_q^+=r_p+\#\{\text{cyclic factors of }A_p\text{ of order at least }p^j\}$ is even. As $r_p\ge\operatorname{rank}E(\mathbf Q)\ge2$, the bound $r_q^+\le3$ yields $r_q^+=r_p=2$ and $p^{j-1}A_p=0$. The whole usual $\Sha(E/\mathbf Q)[p^\infty]$ has corank zero and is isomorphic to $A_p$. Take $j=a-b+1$ in (1) to obtain the asserted exponent bound.

## What remains across primes

The [earlier fourth-order tensor calculation](../notes/2026-11-13-original-heegner-fourth-jet-and-derived-heights.md) treats the same one-sided second moment after projection to a degree-$p$ field under $p\parallel\ell+1$, $p\nmid a_\ell$, and the odd branch of its lattice decomposition. Formula (1) treats every admissible inert prime, arbitrary $p$-power depth and the full point lattice. It uses Darmon's Theorem 3.15 directly to obtain the exponent bound.

It suffices to prove that the orders of the actual classes $B_\ell$, with $\ell$ running through these inert primes, have infinitely many distinct prime divisors. Dirichlet's theorem gives eligible $\ell$ for every large $p$ and any prescribed $j$. It gives no lower bound on $v_p(\operatorname{ord}B_\ell)$. Unbounded orders supported on a fixed finite set of primes would also leave the question open.

The quotient retains a second layer even when the image in $V/\Delta V$ vanishes. Indeed $\Delta$ induces $V/\Delta V\simeq\Delta V/\Delta^2V$ by injectivity. At any precision $p^j\mid n$ the identity $\Delta U=-\sigma W\bmod p^j$ shows that $U$ detects a nonzero first derivative as well. When $W=0\bmod p^j$, it puts $U$ in the $G$-fixed subgroup modulo $p^j$. In this case conjugation gives the negative sign on $U$ by Darmon's Proposition 3.11 and Lemma 4.2, since $NY=0$ and $E$ has root number $+1$. These statements specify the actual point on which horizontal input is needed.

Henri Darmon, [A refined conjecture of Mazur–Tate type for Heegner points](https://math.mcgill.ca/darmon/pub/Articles/Research/05.Refined-conjecture/paper.pdf), Invent. Math. 110 (1992), 123–146, §§2.1 and 3.1–4.1. Tim and Vladimir Dokchitser, [On the Birch–Swinnerton-Dyer quotients modulo squares](https://annals.math.princeton.edu/2010/172-1/p11), Ann. of Math. 172 (2010), 567–596, Theorem 1.4.
