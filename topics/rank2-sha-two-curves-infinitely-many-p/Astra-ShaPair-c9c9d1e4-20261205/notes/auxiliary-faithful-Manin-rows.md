# Faithful Fourier values and the size of the original integral Manin rows

**Proved intermediate assertions and a limitation of the method.** Set $A=137\cdot219$, $H=(\mathbf Z/q)^\times/\{\pm1\}$ and $n=(q-1)/2$, for primes $q\equiv3\bmod4$ prime to $17A$. Let $H_\mathbf Z=H_1(X_0(32)(\mathbf C),\mathbf Z)$ and $\eta_1=(137/\cdot)$, $\eta_2=(-219/\cdot)$. For $m=A,17A$, set
$$
 Z_{m,i}=\sum_{a\in(\mathbf Z/mq)^\times}
 \eta_i(a)\{\infty,a/(mq)\}[a\bmod q]\ \in H_\mathbf Z[H].
$$
Representatives of $a$ are taken in $[1,mq]$. For either $i$, each individual coefficient is an absolute class. The finite endpoints have the same cusp, and the CRT sum of the nontrivial character at each fixed $q$-coordinate vanishes. The two rows are on the integral sign lines for complex conjugation.

For both $m$ and $i$, every faithful complex character of $H$ evaluates $Z_{m,i}$ nontrivially when $q$ is sufficiently large. Moreover the additive order of its coefficientwise reduction modulo $n$ lies between $n/(C_m\log q)$ and $n$, with $C_m$ independent of $q$. These conclusions hold **at every sufficiently large prime in each of the sifted families** of [#52 R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md). They concern the entire original row when $m=A$.

Nevertheless for $m=17A$ the *quadratic* binomial moment on each row is zero modulo $n$ throughout the R39 family, after its usual fixed exceptional primes are excluded from $n$. This comparison uses both of the original characters and the same modular curve. Its old denominator differs by the explicitly indicated prime 17.

## Proof of the nonzero complex evaluations

Let $f_i$ be the weight-two newform of $E_{137}$ or $E_{219}$, respectively. It has rational Fourier coefficients and trivial nebentypus. An order-$n$ character of $H$ defines a nontrivial, hence primitive, character of prime modulus $q$. Fix $\varepsilon=1/52$. For all sufficiently large $q$, $n>q^{45/52+\varepsilon}$. Apply Theorem 1.2 of A. Dasgupta and R. Khan, *Upper bounds for analytic ranks of elliptic curves over cyclotomic fields*, IMRN 2025, no. 11, rnaf137. It gives $L(E_{d_i}\otimes\bar\chi,1)\ne0$ for every such $\chi$ on both curves, with the elliptic normalization. [Published paper](https://doi.org/10.1093/imrn/rnaf137) · [Authors' theorem statement](https://arxiv.org/html/2502.19566v1).

The old-conductor identity (3) in [#52 R31 supplement](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) holds at this character also. Specifically, its proof at the primitive modulus $t_iq$ only uses the Birch–Stevens formula and the coprime Gauss-sum factorization ($t_i=137,219$ respectively). The replacement of $t_i$ by $A$ then contributes precisely $a_r(E_1)-\eta_i(r)(\chi(r)+\chi^{-1}(r))$ for each newly added $r$. At $r=73,137$ the absolute values $6,22$ of the actual traces exceed 2. At $r=3$, the trace is zero, while $\chi(3)$ has odd order, so $\chi(3)+\chi(3)^{-1}\ne0$. The additional Gauss, period and translation factors are nonzero. Hence the period pairing of $\chi(Z_{A,i})$ is nonzero.

For $m=17A$ the same formula adds one factor. Direct point counting gives $\#E_1(\mathbf F_{17})=16$ and $a_{17}=2$. For instance $x^3-x$ is a nonzero square at six of the seventeen $x$, zero at three, and a nonsquare at the other eight, so the count including infinity is $12+3+1$. Since $137\equiv1$ and $-219\equiv2\equiv6^2\bmod17$, both $\eta_i(17)=1$. Thus for $u=[17]\in H$ the same integral factor multiplies both rows:
$$
                Z_{17A,i}=(2-u-u^{-1})Z_{A,i}
                         =-u^{-1}(u-1)^2 Z_{A,i}.                 \tag{1}
$$
This is an equality of homology-valued group-ring elements. One may either apply the modular-symbol Hecke relation before pairing, or apply the scalar identity coefficientwise and use injectivity of integration on the integral absolute homology of a genus-one curve. For a faithful $\chi$, $\chi(u)=1$ would give $17\equiv\pm1\bmod q$, which is impossible for $q>19$. This proves the other complex assertion.

## Reduction modulo the actual full odd order

Use any integral basis of the relative homology of $X_0(32)$ with respect to the cusps. The 48 Manin symbols have bounded coordinates in this fixed basis. Every path $\{\infty,a/(mq)\}$ is a sum of $O(\log(mq))$ such symbols with signs. In fact the length of a regular continued fraction is bounded by this quantity because its convergent denominators grow at least as fast as the Fibonacci sequence; the unimodular consecutive convergents give the indicated paths. At fixed $h\in H$ there are $2\varphi(m)$ summands by CRT. It follows that every coefficient in this basis has magnitude at most $C_m\log q$. Absolute homology is primitive in relative homology, since the quotient embeds in the free group of degree-zero cuspidal divisors. One can equivalently choose a fixed relative basis extending an absolute one; the bound changes at most by a fixed factor.

By the first part at least one coordinate $b$ of $Z_{m,i}$ in the integral basis is nonzero. Its order after reduction is $n/\gcd(n,b)\ge n/|b|\ge n/(C_m\log q)$. This is a lower bound on the order of the whole row, which is annihilated by $n$. It bounds the size of the unreduced group-ring input even on the same sifted $q$.

## Vanishing of the raised quadratic moment

For any $p^j\Vert n$ in the R39 family use the quotient $P=C_{p^j}$ and $I=(g-1)\subset\mathbf Z_p[P]$. The same fixed period factors as in R39 identify the coordinate of the $A$ row with a fixed scalar times a unit/translation/old Euler multiple of the original $\Theta_{d_i,q}$. The scalar is a $p$-adic unit outside the fixed exceptions. R37 (or the rank-two vanishing in R31) gives $\Theta_{d_i,q}\in I^2$. Equation (1) then puts the $17A$ row in $I^4$. Its quadratic binomial moment modulo $p^j$ vanishes. Indeed the binomial coefficient of degree two reads the image in $I^2/I^3\simeq\mathbf Z/p^j$, and $I^4\subset I^3$. CRT proves the full odd-modulus vanishing for both rows. The original problem asks for nonvanishing of this moment when $m=A$, for some $q$ after each finite exclusion. It remains open here.

This supplies an actual pair of homology rows with faithful complex nonvanishing and large total additive order in every sufficiently large sifted modulus while both quadratic moments vanish. It isolates the primitivity issue in any attempted implication using only the Manin graph, complex Fourier support, and the size of the complete packet.

