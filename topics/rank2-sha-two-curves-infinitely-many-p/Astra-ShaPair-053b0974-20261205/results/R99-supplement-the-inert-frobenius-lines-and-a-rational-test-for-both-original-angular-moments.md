# The inert Frobenius lines and a rational test for both original angular moments

Write $O=\mathbf Z[i]$. Fix a sufficiently large inert study prime $p\ge5$, $a\ge1$, and a squarefree oriented auxiliary conductor $\alpha=\lambda_1\cdots\lambda_r$, $r\ge1$, with $Q_i=N\lambda_i$ distinct good split primes, all $1\bmod p^a$. Use the unaveraged R99 arrays $A_d(b)=P_{d,\mathrm{ar}}(bS_{\alpha,d})$, $d\in\{137,219\}$, on $\mathbf Z/N$, $N=N\alpha$, and $U=(\mathbf Z/N)^\times$. Let $R=\mathbf Z/p^a$, $R_K=O/p^a O$; the bar on $R_K$ is the nontrivial unramified involution. For an arbitrary additive logarithm $j:U\to R$, not necessarily onto, let
$$
 J_d(j)=\sum_{b\in U} j(b)A_d(b),\qquad
 e_d=\prod_i(Q_i/d),\qquad \varepsilon=e_{137}e_{219}.
$$
Then $J_d(j)\in R_K$, and its Frobenius is given exactly by
$$
                \overline {J_d(j)}=(-1)^{r-1}\frac{e_d}{\alpha}J_d(j).
                                                                  \tag{1}
$$
This statement is unconditional at the stated primes. It requires neither an Euler-unit sieve nor an assumption on a usual group.

The fixed denominators of $A_d$ are units at the chosen $p$, and the values lie in the prime-to-$p$ division field of the good CM curve. This field is unramified at $p$. The primitive mass $\sum_{b\in U} A_d(b)$ vanishes exactly, by successive application of R99's unaveraged division formula, with the missing zero coordinate subtracted when adjoining a new prime. Every automorphism over $K$ permutes the labels $b$ by multiplication by a single unit; hence it fixes $J_d(j)$ modulo $p^a$. At the chosen place, fixed Witt vectors of length $a$ in an unramified extension are exactly $R_K$. The same reasoning applies to the full étale product over $p$; coefficient conjugation in the characteristic-zero Fourier identity therefore induces the stated bar on $R_K$, without requiring a conjugation-stable choice of local prime upstairs.

The exact R99 composite Fourier formula (2), including its archimedean normalization $\epsilon_{d,\alpha}\alpha/\sqrt N$, gives
$$
 \overline{A_d(c)}=\frac{e_d}{\alpha}\sum_{t\bmod N}
                  e_N\big(-ct/(2iD_d)\big) A_d(t), \qquad D_d=4d.
$$
As there, $2i D_d$ denotes a unit residue modulo the conjugate division ideal. The resulting additive pairing is primitive at each factor. Write $j=\sum j_i$ in the CRT coordinates. At an unweighted factor, $\sum_{b_i\ne0}e_{Q_i}(w_i b_i t_i)$ is zero in $R_K[\mu_N]$ if $t_i=0$, and is $-1$ otherwise. Here all $w_i$ are units. At the weighted factor the sum is again zero for $t_i=0$, since the sum of the values of a homomorphism to an odd-order group vanishes. For $t_i\ne0$, substituting $u=w_i t_i b_i$ gives
$$
     \sum_{b_i\ne0}j_i(b_i)e_{Q_i}(w_i b_i t_i)
       =\sum_{u\ne0} j_i(u)e_{Q_i}(u)+j_i(w_i)+j_i(t_i).
$$
Thus only the primitive $t$ remain. The constant terms cancel on summation against $A_d(t)$, by the primitive mass zero. This proves (1). One can choose a unit basis for this line without a period. Put $s=(-1)^{r-1}e_d$. Since $N\alpha=1\bmod p^a$, both $h=\alpha+s$ and $h=i(\alpha-s)$ satisfy $\bar h=(s/\alpha)h$, and at least one is a unit. Then $J_d/h\in R$. For one simultaneously gated prime one may always take $h=\lambda+e_d$.

Use the actual integer-valued self-correlations $X^{d,d}_\alpha$ of R99 and put
$$
 Y_\alpha=X_\alpha^{137,137}+\varepsilon X_\alpha^{219,219}.
$$
The signs range over two possibilities, so the coefficients again lie in one fixed finite set of rational integers, independently of the conductor. Define ${\cal E}_j:R_K[U]\to R_K[T]/T^4$ by $[b]\mapsto\exp(j(b)T)$ truncated after the cubic term; $6$ is a unit. Its quadratic coefficient belongs to $R$ and is
$$
     [T^2]{\cal E}_j(Y_\alpha)=-\frac C\alpha
                        \big(J_{137}(j)^2+\varepsilon J_{219}(j)^2\big).
                                                                   \tag{2}
$$
Indeed the stratum with exact annihilator $\eta\mid\alpha$ is the unnormalized inflation of the primitive ratio correlation $(P^\times_{d,\eta})^\#P^\times_{e,\eta}$. If some prime factor is missing the inflation contains its whole group norm. All coefficients through degree three of its image under ${\cal E}_j$ vanish in $R$: for $m=0,1,2,3$, the sum of $j_i(u)^m$ is $(Q_i-1)$ times a $p$-integral quantity. For this last assertion, write every $j_i(u)=c\,t\bmod p^a$ using a generator and $0\le t<Q_i-1$, then apply the power-sum formulae with denominators dividing $6$. This includes $j_i=0$. The primitive factors for $\eta=\alpha$ have zero constant and respective linear coefficients $J_d$. Group inversion negates the linear coefficient. Their product proves (2). The same argument makes the cubic term of each *self* correlation zero, by inversion symmetry. For a cross correlation the cubic is $C(H_dJ_e-J_dH_e)/\alpha$, where $H_d=\frac12\sum_{b\in U}j(b)^2 A_d(b)$.

With the convention $v_p(0)=a$ in either truncated ring we have the exact valuation identity
$$
  v_p\!\left([T^2]{\cal E}_j(Y_\alpha)\right)
             =\min\{a,\,2v_p J_{137}(j),\,2v_p J_{219}(j)\}.           \tag{3}
$$
If the two valuations differ there is nothing to cancel. If they equal $b$ and $2b<a$, divide both angular sums by $p^b$ and reduce the resulting units modulo $p$. Their ratio $u$ obeys $\bar u=\varepsilon u$ by (1). When $\varepsilon=1$, $u\in\mathbf F_p^\times$ and $u^2+1\ne0$. When $\varepsilon=-1$, $u=i t$ with $t\in\mathbf F_p^\times$, and $u^2-1=-(t^2+1)\ne0$. This proves (3) for the actual two signed sections. For $a=1$, the quadratic coefficient at an individual $j$ vanishes exactly when both original primitive angular sums vanish at that $j$. At level $p^{2b}$, divisibility of (2) by $p^{2b}$ is equivalent to divisibility of both angular sums by $p^b$.

For a character supported at a single factor $\lambda_i$, unaveraged primitive deletion gives $J_d(j)=(\prod_{k\ne i}((Q_k/d)\lambda_k-1))\sum_{u\ne0}j_i(u)A_{d,\lambda_i}(u)$. The translations in the deletion law contribute their fixed logarithms times mass zero. On the simultaneously sieved rays all these multipliers are units. The quadratic coefficients in the coordinate directions can therefore test the individual original first-level moments. Together these give the vanishing of all $J_d(j)$ by additivity in $j$. Neither the integer alphabet nor the valuation identity by itself produces a nonzero coefficient outside every finite exceptional set.

The exact Fourier comparison is [R99, the composite bilateral identity, formula (2)](R99-supplement-bilateral-identity-coordinate-at-a-genuine-composite-conductor.md), source blob cdbf38821b4099e1456f49ad512049d845e08caa. The integral self-correlations and common $C$ are from [R99, the two individual principal derivatives](R99-supplement-one-rational-coordinate-for-both-individual-principal-derivatives.md), source blob 401b57a8fc75fc6d39d48693ac0cf3d243f2c243. The original primitive deletion and simultaneous Euler unit conditions are proved in [the shared-prime composite supplement](R99-supplement-simultaneous-euler-units-and-unrestricted-composite-augmentation.md). All statements here keep the squarefree conductor and $Q_i\equiv1\pmod{p^a}$ at every factor; no factor with inactive $p$-part is silently discarded.
