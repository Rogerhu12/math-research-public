# Resonant inert shallow poles in the genuine first-exit window

**Status.** Proved for the genuine finite first-exit systems, including the nonquadratic coefficient-prime types of the integral lowering theorem. The level and pole factors below vary with the curve.

Use the [integral Steinberg component and mixed-level theorem](R2119-steinberg-branches-and-the-squarefree-shallow-pole-product-window.md). Fix $p,h$, $P=p^h$, $K=K_p$, the normalized $E_0$, $N=N_{\rm pg}$ and the genuine shallow pole set $T$. Choose any set $D$ of shallow poles split in $K$ and any set $R$ of shallow poles inert in $K$ satisfying $p^{h+1}\mid q+1$. Put
$$
 L=N\prod_{q\in D}q\prod_{q\in T\setminus D}q^2,\qquad
 I=L\prod_{v\mid L}(1+1/v),\qquad
 B_*=\left\lfloor\frac{I}{6\cdot2^{e_0+|D|}\prod_{q\in R}(q+1)}\right\rfloor ,
$$
where $e_0$ counts the positive even conductor exponents of $N$. Then there is an original prime $r\le B_*$ inert in $K$, prime to $pL$, at which either $E_0$ is good with $v_p(a_r(E_0))=h$, or $r$ is a deeper true pole with $v_p(r+1)=h$. In particular for the product $\mathcal N_K$ of all attained powers with this field one has $2\mathcal N_K-1\le B_*$, and $\mathcal N_K^2\le4 B_*$ if the second alternative is excluded by the original small-pole test through $B_*$. Each resonant $q\in R$ contributes $q$ to the quotient of indices in this bound, since $I(q^2)/(q+1)=q$. There is no assertion that every tangent ray deformation lies on an inert signed Steinberg component.

## Integral lifts with exact local signs

Let $\mathcal O$ be a common coefficient DVR, $\pi$ its uniformizer, and $b=v_\pi(p^{h+1})$. For each of $E_0$ and $E_0^\chi$ take a characteristic-zero integral Fourier lift $g_i$ of its actual finite system at level
$$
                     L_0=L/\prod_{q\in R}q .
$$
The existence and integrality use the preceding theorem with signed Steinberg condition at $D\cup R$ and depletion at $T\setminus(D\cup R)$. At any $q\in D\cup R$ all constituents of $g_i$ are $q$-new with the same $U_q=\beta_{i,q}$ and $W_q=-\beta_{i,q}$ on their whole characteristic-zero span. Thus $U_qg_i=\beta_{i,q}g_i$ exactly and $\beta_{i,q}^2=1$; the two signs agree on $D$, and differ on $R$. The lifts share the original even-conductor Atkin–Lehner signs. With $V_qg(z)=g(qz)$ write
$$
              D_i=\prod_{q\in R}(1-\beta_{i,q}V_q)g_i,\qquad F=D_0-D_1 .
$$
At $\infty$ the coefficients divisible by a prime of $R$ are zero, and the other coefficients are unchanged. At the finite precision the two systems differ at a good inert prime outside $pL$ by the first-exit pairing and Chebotarev of [the original theorem §3](R2119-first-exit-and-all-levels-at-the-lowered-sturm-window.md). Hence $d=\min_n v_\pi([q^n]F)<b$; call $s$ the first unit index after division by $\pi^d$. Any disagreement at $n$ at the finite precision implies a disagreement at a prime at most $n$, by the Hecke recursions, including the common signs on $D$. The $p$ coefficient agrees by the good or the conductor-two case of the preceding theorem. Every other disagreeing prime is good inert with trace valuation exactly $h$ or a deeper inert pole with $v_p(r+1)=h$. It suffices to prove $s\le B_*$.

## Intermediate cusps

Fix $U\subseteq R$. Write $m=\prod_{q\in U}q$ and $C=L/m$. First use the depleted lifts
$$
                  g_i'=\prod_{q\in R\setminus U}(1-\beta_{i,q}V_q)g_i
$$
at level $C$. Each $q\in U$ divides $C$ exactly once, and $W_qg_i'=-\beta_{i,q}g_i'$ since degeneracies at the other primes leave its local newvector unchanged. Choose $\gamma=\left(\begin{smallmatrix}a&t\\ C&d_0\end{smallmatrix}\right)\in{\rm SL}_2(\mathbf Z)$, so $\gamma\in\Gamma_0(C)$. For $j\mid m$ choose $e_j\equiv d_0(C/j)^{-1}\pmod j$, taking $e_1=0$. Set $\alpha_j=\operatorname{diag}(j,1)$ and $T_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$. Then
$$
 \alpha_j\gamma T_{-e_j/j}
 =\begin{pmatrix}ja&jt-ae_j\\C&d_0-Ce_j/j\end{pmatrix}
$$
is an integral determinant-$j$ representative for the exact divisor $j$ at level $C$: its bottom right entry is divisible by $j$, and $\gcd(j,C/j)=1$. Moreover $e_j/j\equiv\sum_{q\mid j}e_q/q\bmod1$, as seen by multiplying through by $j$ and reducing at each $q\mid j$. With the weight-two determinant-normalized slash one has $V_jg=j^{-1}g|\alpha_j$. Expanding the depletions consequently gives
$$
           D_i|\gamma=\prod_{q\in U}(1+q^{-1}T_{e_q/q})\,g_i',               \tag{1}
$$
where each $T_x$ on the right denotes translation of the argument. The signs cancel term by term, independently of $i$.

For $q\in U$ the multiplier on index $n$ is $1+q^{-1}\zeta_q^{n e_q}$. If $q\mid n$ this vanishes modulo $\pi^b$ since $p^{h+1}\mid q+1$. If $q\nmid n$ it is a unit: $e_q$ is a unit modulo $q$, the reduction of $\zeta_q^{n e_q}$ retains order $q$ as $p\ne q$, and $q\equiv-1\bmod p$. Extend the coefficient DVR when necessary, normalizing the valuation and $b$ together. For $n$ coprime to $m$, the coefficients of $g_0'-g_1'$ equal those of $F$ before applying the unit multipliers. For $n$ divisible by some $q\mid m$, $[q^n]F=0$ and the transformed coefficient vanishes modulo $\pi^b$. As $d<b$, (1) proves that $F|\gamma$ has the same minimum valuation $d$ and first unit index $s$ after division by that minimum. Here equality of minima is deduced from explicit coefficients; it is not asserted for arbitrary cusps.

## The other extremal cusps and their widths

Independently choose $V\subseteq R\setminus U$. At each $q\in V$ use the exact-divisor operator $W_{q^2}$ at the final level. On a level-$M q$ $q$-new eigenvector $g$ of sign $W_q=-\beta$, $(q,M)=1$, one has at level $Mq^2$
$$
              g|W_{q^2}=-\beta q V_qg,\qquad
              (V_qg)|W_{q^2}=-\beta q^{-1}g.
$$
Indeed, if $W_{q^2}=\left(\begin{smallmatrix}q^2 a&t\\Mq^2 c&q^2 d_1\end{smallmatrix}\right)$, both $W_{q^2}\alpha_q^{-1}$ and $q^{-1}\alpha_q W_{q^2}$ are integral determinant-$q$ Atkin–Lehner matrices at level $Mq$. It follows that
$$
 ((1-\beta V_q)g)|W_{q^2}
       = q^{-1}(1-\beta V_q)g-\beta(q-q^{-1})V_qg.                        \tag{2}
$$
The error coefficient is divisible by $\pi^b$. Applying (2) at several distinct $q$ commutes with operators on the other prime factors: explicitly the identity holds equally on each translate by $V_j$ at the other primes, since its local $q$-new sign persists. The same holds for the common even-conductor signs and the common $W_q$ at $D$.

Let $Q$ be the product of $q^2$ for $q\in V$ and any subset of these $e_0+|D|$ common exact divisors. Products of their Atkin–Lehner actions equal the action of $W_Q$ for trivial character. After applying $\gamma$ from (1), the transformed expansion $(F|W_Q)|\gamma$ agrees modulo $\pi^b$ with a fixed unit times $F|\gamma$. To check the congruence *at this cusp*, each error in (2) is $\pi^b$ times a sum of integral translates outside $U$ with the same local newvector at every $q\in U$, still carrying the depletions at $U$. Its slash by $\gamma$ is integral by (1), as $q\ne p$ for every $q\in U$. This explicitly controls the error even when $p\mid N$. In particular $(F|W_Q)|\gamma$ has minimum $d<b$ and normalized first unit index $s$.

For fixed $U$ the matrix $\gamma$ represents $\prod_{q\in U}(q-1)$ distinct cusps at infinity-width one by varying $a$ in $(\mathbf Z/m)^\times$ and taking $\gcd(a,C)=1$. Such lifts of $a$ exist by the Chinese remainder theorem. The usual cusp classification at denominator $C\mid L$ identifies its parameter with $a\bmod\gcd(C,L/C)=m$. One may check the required distinctness directly: if an element of $\Gamma_0(L)$ takes $(a,C)^t$ to $\pm(a',C)^t$, the lower row gives its bottom right entry congruent to $\pm1\bmod m$ since $m\mid L/C$. Determinant one makes its top left congruent to $\pm1\bmod m$, giving $a'\equiv a\bmod m$. The width at $C$ is $L/\gcd(L,C^2)=1$.

After $W_Q$ these cusps have width $Q$. Indeed both entries of the first column of $W_Q\gamma$ are divisible by $Q$ as $Q\mid C$, and their gcd equals $Q$ since its determinant is $Q$. Thus $W_Q\gamma=\gamma'\left(\begin{smallmatrix}Q&t'\\0&1\end{smallmatrix}\right)$ with $\gamma'\in{\rm SL}_2(\mathbf Z)$. The bottom entry of its primitive first column is $C'=(L/Q)c'a+d'C$ for $W_Q=\left(\begin{smallmatrix}Qa'&b'\\Lc'&Qd'\end{smallmatrix}\right)$. At a prime dividing $Q$ this is a unit by the determinant equation and $\gcd(a,C)=1$; at $q\in U$ it has valuation exactly one, since $q^2\mid L/Q$, $q\parallel C$, and $q\nmid d'$. At the other primes dividing $L$ it is divisible by their full level powers. Hence $\gcd(C',L)=L/(Qm)$ and $L/\gcd(L,(C')^2)=Q$. The distinct $U,V$ and common-divisor selections give different denominator gcds; with $U,Q$ fixed the $W_Q$ normalizer permutes distinct cusps injectively.

The $Q$ integral translates of $\gamma'$ above each such cusp contribute normalized reduced order $s/Q$ apiece to the full coset norm. This follows from the upper triangular factorization and the already proved normalized order $s$ of $(F|W_Q)|\gamma$; the scalar and root of unity introduced in the Fourier parameter are absorbed by the separate DVR normalization at each translate. This remains valid if $p\mid Q$. Counting the selected cusps gives
$$
 2^{e_0+|D|}\sum_{U\subseteq R}\prod_{q\in U}(q-1)\,2^{|R\setminus U|}
             =2^{e_0+|D|}\prod_{q\in R}(q+1).
$$
All other cosets have nonnegative normalized order. The level-one norm has weight $2I$ and nonzero reduction, so its reduced order is at most $I/6$, by [the original full-norm argument](R2119-even-conductor-atkin-lehner-refinement-of-the-first-exit-window.md). This gives the asserted $s\le B_*$ and the genuine first-exit alternatives.
