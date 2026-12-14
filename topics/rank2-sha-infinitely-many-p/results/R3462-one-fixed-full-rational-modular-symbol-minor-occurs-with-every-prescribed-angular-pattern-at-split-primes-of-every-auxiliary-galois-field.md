# R3462 — One fixed full rational modular-symbol minor occurs with every prescribed angular pattern at split primes of every auxiliary Galois field

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-full-rational-modular-symbol-minor-occurs-with-every-prescribed-angular-pattern-at-split-primes-of-every-auxiliary-galois-field.md)。以下保留全部证明正文。

# One fixed full rational modular-symbol minor occurs with every prescribed angular pattern at split primes of every auxiliary Galois field

Let $F$ be the fixed integrally normalized even modular symbol of $E:y^2=x^3+225$, of conductor $N=24300$. Write $F(a/n)$ for the value at the cusp $a/n$, periodic under $a\mapsto a+n$. For a prime $q\nmid N$ and $x\in\mathbf F_q^\times$, put $f_q(x)=F((x\bmod q)/q)$. These are the actual entries of the original Dirichlet modular symbol, after the norm-shell trace and the Dirichlet Gauss convolution in the [full CM table](../notes/2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md). The [common raw norm-shell minor](../notes/2026-12-14-a-common-small-height-full-minor-on-each-true-norm-shell-for-the-original-cm-function-and-a-single-native-reading-of-rank-zero-determinants.md) is evaluated before those operations.

**Theorem.** For every $m\ge1$ there is a fixed integral $m$ by $m$ matrix $A_m$ of actual modular symbols with
$$
                0\le \log|\det A_m|\ll_E m\log(2m),
                       \qquad \det A_m\ne0.                           \tag{1}
$$
Let $M$ be any integer all of whose prime factors exceed seven, $L/\mathbf Q$ any finite Galois extension, and $\alpha_i,\beta_j\in\mathbf Z/M$ any lists. There is a positive-density set of rational primes $q\equiv1\bmod NM$ splitting completely in $L$ at which one can find multiplicative row and column markings $a_i,b_j\in\mathbf F_q^\times$ and a generator of the order-$M$ quotient such that
$$
             (f_q(a_i b_j))_{ij}=A_m,\qquad
        \operatorname{ind}(a_i)=\alpha_i,\quad
        \operatorname{ind}(b_j)=\beta_j\pmod M.                      \tag{2}
$$
The marks are reductions of fixed rational numbers in the construction for the prescribed data. One may plant any finite number of copies with different angle patterns at the same primes. More generally the Frobenius at $L$ may be any prescribed conjugacy class restricting trivially to $L\cap\mathbf Q(\mu_{NM})$. The characteristic-zero matrix in (1) is independent of all these choices. In particular the same actual minor may be planted in the neutral ray, to arbitrary depths at any finite collection of study primes. Every $p\nmid\det A_m$ keeps its full rank.

## A full minor at a small fixed conductor

Take $q_0=7^b$, a power coprime to $N$. Take $b$ sufficiently large, divisible by the order of $7$ modulo $N$, and with $\varphi(7^{b-1})\ge m$. The least sufficiently large such $b$ gives $q_0\ll_E m$. Here seven is an auxiliary conductor prime distinct from the primes in $M$. On $(\mathbf Z/q_0)^\times$ form the multiplicative table with entry $F((ab\bmod q_0)/q_0)$. Over $\mathbf C$ its rank equals the number of nonzero multiplicative Fourier coefficients: inverting the column indices makes it a group convolution. By the cyclotomic nonvanishing theorem, all sufficiently deep primitive wild Dirichlet characters at seven have nonzero central twists of $E$. They are even. The modular-symbol twist formula makes the corresponding Fourier coefficients nonzero, the Gauss factor being nonzero at primitive conductor. In particular all $\varphi(7^{b-1})$ primitive wild characters of the order-$7^{b-1}$ quotient contribute. See [D. Rohrlich, On L-functions of elliptic curves and cyclotomic towers, Inventiones 75 (1984), 409–423](https://doi.org/10.1007/BF01388636).

Choose a nonzero $m$-minor with row and column labels $A_i,B_j$ at $q_0$. Each entry is $O_E(\log(2q_0))$ by the continued-fraction path in the finite set of Manin symbols, so Hadamard proves (1). These choices are made once for each $m$. In fact the following placement argument works with the whole $q_0$-table, including all its submatrices, if all its row and column labels are used.

## An individual entry unchanged between conductors

For $v>0$ divisible by $N$, any positive integers $q,q_0$ prime to $v$ and satisfying $q\equiv q_0\bmod v$ give
$$
                 F\left(\frac{-v^{-1}\bmod q}{q}\right)=
                 F\left(\frac{-v^{-1}\bmod q_0}{q_0}\right).         \tag{3}
$$
Indeed choose $u$ with $uq\equiv uq_0\equiv1\bmod v$. The matrix with columns $(u,v)$ and $((uq-1)/v,q)$ belongs to $\Gamma_0(N)$. Hence the difference between the values at the second-column and first-column cusps is $F(0)-F(\infty)$, by invariance of the modular symbol on degree-zero cusp divisors. Its even projection has the same invariance because conjugation by the sign involution preserves $\Gamma_0(N)$. The same calculation with $q_0$ proves (3). Numerator representatives may be changed by translations. This is the neighboring-cusp calculation that gave [two fixed symbol differences](../notes/2026-12-14-the-saturated-affine-lattice-of-genuine-quadratic-modular-symbol-origins-and-one-fixed-full-rank-cm-product-matrix-with-the-original-reduction-at-simultaneous-study-primes.md). Here it is applied to a full multiplicative matrix.

Choose distinct auxiliary rational primes $d_i,e_j$ away from $7 M N$ and from all places ramified in $L$. For each row and column choose positive integers $r_i,s_j$ coprime to $7MN$, all primes ramified in $L$, and the newly chosen primes, satisfying
$$
  -(N d_i r_i^M)^{-1}\equiv A_i\pmod {q_0},\qquad
                  (e_j s_j^M)^{-1}\equiv B_j\pmod {q_0}.             \tag{4}
$$
This is possible because $M$ is prime to $6\cdot7$, so powering by $M$ permutes the units modulo $7^b$, followed by Chinese remaindering at the finitely many other primes. Set
$$
 v_{ij}=N d_i e_j(r_i s_j)^M,\qquad V=\operatorname{lcm}_{i,j}v_{ij}.
$$
In particular $(V,M)=1$ and the part of $V$ supported at primes dividing $N$ is precisely $N$. For $q\equiv q_0\bmod V$ the rational row and column markings
$$
                  a_i=-(N d_i r_i^M)^{-1},\qquad
                  b_j=(e_j s_j^M)^{-1}                               \tag{5}
$$
have $a_i b_j=-v_{ij}^{-1}$. Equations (3) and (4) prove the entire equality of matrices in (2), before any reduction in a study characteristic.

## Independently assigning each angle

In the cyclotomic field $C=\mathbf Q(\mu_{VM})$ prescribe $q\equiv q_0\bmod V$, $q\equiv1\bmod M$. Since $q_0\equiv1\bmod N$, this automorphism restricts to the identity on $\mathbf Q(\mu_{NM})$. Every prime of $V$ outside $N$ was chosen away from ramification in $L$. The conductor of the abelian field $L\cap C$ therefore divides $NM$: it divides $VM$ and none of those extra primes divides it. Consequently any indicated Frobenius in $L$ combines with the prescribed element in $C$. Extend it in any way to
$$
                 B=L C\,\mathbf Q(\mu_M,N^{1/M}),
$$
a Galois field. This fixes an angular value for $N$ in the chosen $M$th-power residue convention. The sign in (5) has zero angle since $M$ is odd.

Let
$$
       T=\mathbf Q(\mu_M,d_i^{1/M}, e_j^{1/M}:1\le i,j\le m).
$$
Its relative Galois group over $\mathbf Q(\mu_M)$ is the full product of $2m$ copies of $\mathbf Z/M$. Indeed the valuations at the distinct chosen primes give independent order-$M$ Kummer classes: these primes are unramified in $\mathbf Q(\mu_M)$. At any prime over $d_i$ or $e_j$, the corresponding root extension is tame and totally ramified of degree $M$, while all the other unit roots give unramified extensions locally, by étaleness of the unit root polynomials there. Thus the respective inertia groups give the whole individual coordinate factors. In $B$ the inertia groups at these primes are central: $L$ and $\mathbf Q(\mu_M,N^{1/M})$ are unramified there, and their remaining restriction is in the abelian group of $C$. Restrictions to these generating fields determine an automorphism. In the common Galois field $T\cap B$, the images of the indicated inertia groups are therefore central. Complex conjugation inverts each such group in $T$ by its action on $\mu_M$. These common images have odd order, hence are trivial. Since the inertia groups generate $\operatorname{Gal}(T/\mathbf Q(\mu_M))$, this proves
$$
                               T\cap B=\mathbf Q(\mu_M).
$$
The chosen automorphism on $B$ fixes the intersection. Its extension to $TB$ can now be given *any* $2m$ relative Kummer coordinates on the new radicals. Choose the $d_i$ coordinates to offset the angle already assigned to $N$ and give $a_i$ angle $\alpha_i$. Choose the $e_j$ coordinates to give $b_j$ angle $\beta_j$. By Chebotarev the resulting conjugacy class gives a positive natural density of rational primes. For each prime choose a place above it with the chosen Frobenius representative. The power-residue readout sends a rational unit $u$ to $u^{(q-1)/M}$ in the residue copy of $\mu_M$. This identifies the cyclic quotient and permits a generator of $\mathbf F_q^\times$ with the matching index convention. Changing the place scales the local coordinates by a common unit, which is absorbed in the generator. These observations prove (2). Finitely many copies work by introducing fresh auxiliary primes for each row and each column of each copy and applying the same argument to the single enlarged compositum; equation (3) is required only within each designated copy.

The fixed integer $\det A_m$ has prime divisors of total logarithmic weight $O_E(m\log(2m))$. One can therefore retain full residual rank simultaneously at every larger collection of study primes avoiding those divisors, with the row and column positions placed in any desired native angular fibers. Each fiber also contains other modular-symbol entries. The original quadratic coefficient takes a weighted sum over *all* of them. Its cancellation is consistent with (2); an identity controlling the contribution of the other entries would be needed to force nonzero original coefficients for infinitely many study primes.
