# R1198 — 两个原测度在定幺正树上的固定有限值集

**状态：已证明。** 本篇的有限值集、完整同层相关式、中心权及树递推都来自原两测度。有限值及非加权递推未证明指定有符号中心迹非零。

Use the original degree-$34$ sections $S=H_{1,17}$ and $H=H_{3,17}$ with the common physical frame of [R307, (2)–(4)](../results/R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Fix a good split $p>17$. Write $\pi$ for the parameter of [R300](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md) and $\epsilon$ for the sixth root making the chosen core of $H$ equal to $\epsilon/\bar\pi$. Primes on measures indicate the conjugate ordinary place. For $j\ge1$, $t\in(\mathbf Z/p^j)^\times$, put
$$
 M_j(t)=\int_{\mathbf Z_p^2}{\bf1}_{\,x+t y\in p^j\mathbf Z_p}
                      \,d\nu'_H(x)d\nu'_S(y),
 \qquad W_j(t)=\pi^j M_j(t),\qquad W_0=0.                          \tag{1}
$$
**Theorem.** One finite subset of $K=\mathbf Q(\sqrt{-3})$ contains every $W_j(t)$, independently of $p,j,t$. For $C=2^4 3^4\cdot7\cdot17$, all $C W_j(t)$ are Eisenstein integers.

At level two write $b=\bar\pi^2$, and use the actual primitive balls $A_G(c)$ from [R376](../results/R376-original-additive-ball-theta-group-formula-and-integral-torsion-values.md). For the wild generator $g=1+p$, let $\chi(g)=\zeta_p$ give a primitive wild character, and set
$$
 S_k=\sum_c\chi(c)^{-k}A_S(c),\qquad H_k=\sum_c\chi(c)^{-k}A_H(c).
$$
The complete physical correlation and primitive cross spectrum satisfy
$$
\begin{split}
 b\epsilon^{-2}\sum_{c\in(\mathbf Z/p^2)^\times}A_H(c)A_S(tc)
       &=W_2(t)-\bar\pi^{-1}W_1(t\bmod p),\\
 \epsilon^{-1}b S_k H_{-k}&=\epsilon\sum_t\chi(t)^{-k}W_2(t),
                         \qquad 1\le k<p .                          \tag{2}
\end{split}
$$
Write $j_g(t)$ for the discrete logarithm modulo the actual tame subgroup and $[h]_{\rm c}$ for the representative in $[-(p-1)/2,(p-1)/2]$. The original centered rational trace is exactly
$$
 Z_g=\frac{\epsilon}{\sqrt{-3}}
             \sum_{t\in(\mathbf Z/p^2)^\times}[j_g(t)]_{\rm c}\,W_2(t). \tag{3}
$$
The unweighted neighbors satisfy the exact recurrence
$$
 \sum_{u\bmod p}W_{j+1}(t+p^j u)
  =(\pi+\bar\epsilon\bar\pi)W_j(t)-\bar\epsilon W_{j-1}(t),\qquad j\ge1. \tag{4}
$$
Consequently, with $q_p(r)=(r^{p-1}-1)/p$, at the chosen prime,
$$
 \frac{\sqrt{-3}}{\epsilon} Z_g\equiv
 -\bar\epsilon\bar\pi\sum_{r=1}^{p-1}q_p(r)W_1(r)
    +\sum_{r=1}^{p-1}r^{-1}\sum_{u=0}^{p-1}u W_2(r+pu)
             \pmod{\mathfrak p}.                                    \tag{5}
$$
The second sum reads first affine moments of genuine neighbors.

## 1. Rational Heisenberg coordinates for the two sources

Write $\operatorname{Per}=\Omega\Lambda$, $\Lambda=s\mathcal O_K$, $s=(1+\delta/3)/2$, $\delta=i\sqrt3$. Let $V_{G,j}(c)=\int\xi^{cx}d\nu'_G(x)$ for a common primitive $p^j$-th root $\xi$. At primitive $c$ the differentiated division identity of R376, (7), in the trace-dual construction gives $V_{G,j}(c)=e_G^{-j}\bar\pi^j A_{G,j}(c)$, with $e_H=\epsilon,e_S=1$, up to a common primitive-label change. Choose the primitive label corresponding to the ordinary formal point represented by $\Omega w_j$, where $w_j=s(\pi/\bar\pi)^j$. The complex value at primitive $c$ is
$$
 \frac{G(\Omega c w_j)}{\sigma'(\Omega c s)^{34}}
    =e^{-34\sqrt3\pi|cw_j|^2}G(\Omega c w_j).                       \tag{6}
$$
The sign of $\sigma'$ disappears in degree $34$, and $|w_j|=|s|$.

This expression includes the imprimitive labels as well. If $c=p^e c_0$ and $l=j-e>0$, then $cw_j=c_0\pi^{2e}w_l$. A standard lift for its lower primitive point is $c_0 m w_l$, where $m$ is any rational integer congruent to $\pi^{2e}\bmod\bar\pi^l$. The two lifts differ by a period. Their Weyl commutator and half phase are trivial: at $p$ both lifts have coordinates of valuations $\ge l$ and $\ge-l$ on the two split CM lines, which pair with each other. Away from $p$ both belong to the physical period lattice locally. Its alternating form takes values in $34\mathbf Z_\ell$, so also the half-pairing is integral at two. The paired rational number therefore has integral half everywhere, and the degree-$34$ lattice has trivial semicharacter. This proves compatibility with the lower-level formula. At $c=0$ the value is $G(0)$.

For the explicit archimedean Weyl convention, put $a_0=\sqrt3/204$, $Z=X+iY$. Completion of the square in [R290, (30)–(32)](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md) and [R292, (8)–(10)](../results/R292-jzero-actual-minimal-theta-degree-and-cubic-source-module.md) expresses (6), with $cw_j=Z$, as a fixed normalization times
$$
 \sum_{n\in\mathbf Z}a_n^G
  e^{-\pi a_0(n+Y/a_0)^2}e^{\,2\pi i(n+Y/(2a_0))X}.               \tag{7}
$$
Both actual sets of finite coefficients are those of R290, R306, R307, and the normalizations are fixed by R307. The finite Schwartz function on the two $n$ axes is fixed once and for all and equals the characteristic function of $\mathbf Z_p^2$ at $p>17$. For $Z=u+v\delta$ the rational translation and modulation parameters in (7) are $(d,X)=(204v,u)$. This is an isomorphism of the integral lattices at these $p$. Both axes are holomorphic, with original product polarization $\operatorname{diag}(34,34)$.

## 2. The one local lattice

Additive Fourier orthogonality identifies $M_j(t)$ with the mean of the two copies of (7) in the direction $(cw_j,tcw_j)$ for $c\bmod p^j$. The global rational theta sum transports a rational Weyl translation at infinity to its inverse at the finite places: translate its rational summation index and apply the product formula for the additive characters of the rational Weyl half phase. To see directly that the fixed bad places contribute no translation, multiply $w_j$ on both axes by an integer which is $1\bmod p^j$ and divisible to sufficiently high fixed powers at the bad places. The change in (6) is by a collinear physical period, hence leaves its Weyl phase and value unchanged. It makes the finite Weyl translations fix the fixed bad vectors. All other non-study places already have integral translations fixing the spherical vector.

At $p$, the two split CM eigenlines are integrally paired dual lattices since $204$, $\delta$ and $s$ are units. Make the same symplectic integral change of polarization on both axes so that $w_j$ has translation component $p^j u$ and modulation component $p^{-j}v$, with $u,v$ units. The spherical vector spans the same line under the integral Weil change of model; conjugation of the operators cancels its possible scalar with that of the inverse change. In this model the translations preserve the integral lattice, and their Weyl half phases are integral, including on the $t$ axis. Averaging the remaining character $\psi_p(cp^{-j}v(x+t y))$ gives precisely the indicator of
$$
 \Lambda_j(t)=\{(x,y)\in\mathbf Z_p^2:x+t y\in p^j\mathbf Z_p\}.    \tag{8}
$$
The Fourier behavior on the dual lattice is already supplied by this representation. There is just one index-$p^j$ condition in (8).

## 3. Definite unitary compactness and arithmetic finiteness

Let $\mathcal U$ be the rational unitary group of $Z_1\bar Z_1+Z_2\bar Z_2$ on $K^2$. It preserves the alternating form of (7). The local split group is $\mathrm{GL}_2(\mathbf Q_p)$ on one CM Lagrangian with contragredient on the other. The lattice (8) is the image of the standard lattice by one such matrix. The Schrödinger action of the Siegel Levi sends a spherical indicator to a unit phase times a scalar times its linear translate. The ratio of $L^2$ norms for (8) and the standard lattice is $p^{-j/2}$. Thus in the original oscillator $p^{j/2}|M_j(t)|$ is the absolute value of the theta functional on a single unitary translate of the original finite vector, times the fixed product of the source normalization magnitudes.

At infinity $\mathcal U(\mathbf R)=U(2)$ for the complex structure $Z=X+i a_0 d$ of (7). Its oscillator action preserves the line of the product Gaussian $\exp(-\pi a_0(n_1^2+n_2^2))$: the two oscillator annihilators span a stable space, and their common Schwartz kernel is the Gaussian line. The scalar has modulus one. The absolute value of theta summation on unitary translates is left invariant by rational unitary elements, by rational invariance of the Weil theta functional (Poisson summation, linear changes of rational variables and the product formula for quadratic phases). It is right invariant under the real unitary group and a fixed finite compact open subgroup. At the unramified places the integral unitary subgroup in the integral symplectic group fixes the standard spherical line; smoothness of the fixed bad vectors supplies the remaining open subgroups. The choice of a metaplectic lift makes no difference to this absolute value.

The double class set is finite. Indeed, in the genus of $\mathcal O_K^2$ the positive integral trace form has fixed determinant, giving finitely many integral isometry classes by reduction of positive forms. For each such form, its integral multiplication by $\omega$ has finitely many possibilities because the group of its isometries is finite. An isometry preserving the trace form and intertwining $\omega$ preserves the Hermitian form. Passing from the lattice stabilizer to the intersection with our compact open adds finite index. Consequently there is a fixed constant $A$ such that
$$
                         |M_j(t)|\le A p^{-j/2}.                    \tag{9}
$$

Separate the $c$-average into its zero term and lower primitive orbits of levels $1\le l\le j$. On each such orbit the product is $\epsilon^{-l}\bar\pi^{2l}A_{H,l}(c)A_{S,l}(tc)$, with one simultaneous primitive reindexing. Its orbit sum is in $K$, since the ray Galois group acts by multiplication on both labels. The zero term has mass $H(0)S(0)=0$. At the conjugate study prime integrality follows from (1). At the chosen prime each displayed primitive term is integral, and $\pi^j$ cancels the only possible denominator $p^j$ of the average. At non-study primes the primitive products of the two balls have valuations $\ge-4,-4,-1,-1$ at $2,3,7,17$ respectively and are integral elsewhere by the good-model estimate for the centered trace (the same argument works at each depth since the two division functions have the same norm). Every other factor at such primes is a unit. Thus $C W_j(t)\in\mathcal O_K$. Since $|\pi|=\sqrt p$, (9) puts these fixed-denominator Eisenstein numbers in one fixed bounded disk. This proves the finite range.

## 4. The centered trace and the affine first moment

Summation at primitive level two has Ramanujan kernel $p^2{\bf1}_{p^2\mid x+t y}-p{\bf1}_{p\mid x+t y}$. Applying this to the two original Fourier values proves the first equality of (2). Summing against $\chi(t)^{-k}$ removes the lower-level term and proves the second. In the exact centered trace formula the elementary Fourier kernel satisfies
$$
 \sum_{k=1}^{p-1}\frac{\zeta^{k(1/2-h)}}{\zeta^k-1}=[h]_{\rm c}.
$$
This follows by consecutive differences and the value zero at $h=0$. Substitution gives (3).

For (4), for unit $y$ exactly one lift contributes on the original tube; for nonunit $y$ a contribution also requires nonunit $x$, and there are either zero or $p$ contributing lifts. The conjugate nonunit cores have product scalar $\bar\epsilon/\pi^2$ and the same valuation-one rescaling by [R308](../results/R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md): any sixth-root difference in their rescalings fixes the corresponding full measure by its true sixth symmetry. It follows that
$$
 \sum_{u\bmod p}M_{j+1}(t+p^j u)
        =M_j(t)-(\bar\epsilon/\pi^2)M_{j-1}(t)
                      +p(\bar\epsilon/\pi^2)M_j(t).
$$
The unconstrained level-zero tube has product mass zero. Multiply by $\pi^{j+1}$ to obtain (4). For $g=1+p$ we have $j_g(r+pu)\equiv-q_p(r)+u/r\bmod p$. Now (3), (4) and $\pi\equiv0\bmod\mathfrak p$ give (5). Neither finite range nor the unweighted recurrence evaluates the signed sum in (3) or proves that the digit in (5) is nonzero.

