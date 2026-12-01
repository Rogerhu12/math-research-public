# The distinguished weight-one central twist on the original conjugate residual character is nonzero at density one of the inert primes

**已证明。** 置 $I=\mathbf Q(i)$，$\psi$ 为原 $E_{137}$ 的高斯 Hecke 特征。对每个充分大惰素数定义 $\Theta(\mathfrak a)=[\psi(\mathfrak a)\bmod p]^{1-p}$，在复侧选定保持 $I$ 的根单位嵌入。在全部惰素数中除相对自然素数密度零的集合以外，有 $L(\bar\psi\Theta,1)\ne0$。特别地，在任何固定可容许惰素数同余类内同样有相对密度一。非零性是指定的 $k=1$ 扭曲，包含原 $2,137$ 标记。下面给出实际剩余 $\omega^p$ 行的行列式界。这里的通常群结论是剩余维数的上界。

### Characters and the primitive sign

Put $M=p+1$, $N=p^2-1$, $p\equiv3\bmod4$. Thus $M=2^a m$ with $a\ge2$ and $m$ odd. Let $k_p=\mathbf F_{p^2}$. Write $\theta(x)=[x]^{1-p}$ on $k_p^\times$, in the chosen embedding. It is trivial on $\mathbf F_p^\times$ and faithful of order $M$ on the quotient. On a primary generator $\alpha$, $\psi((\alpha))=\gamma_\alpha\alpha$, with $\gamma_\alpha=(N\alpha/137)$ and with the original conductor $\mathfrak f=(1+i)^3(137)$. Thus $\Theta((\alpha))=\theta(\alpha)$ for primary $\alpha$ coprime to $p\mathfrak f$. Since $\theta(i)=-1$, the word primary here matters. Let
$$ \mathcal J=\{j\bmod M:(j,M)=1,\ j\equiv1\bmod4\},\qquad L_j(s)=L(\bar\psi\Theta^j,s). $$
All these primitive characters have conductor $p\mathfrak f$ and sign $+1$.

Here are the local details. Write $\psi_u=\psi/|\psi|$ on ideals, and define on ideals prime to $p$
$$ U((\alpha))=(\bar\alpha/\alpha)\theta(\alpha) . $$
This is independent of the choice of generator, including multiplication by $i$. It is unramified off $p$, has conductor exponent one at $p$, is trivial on rational idèles, and takes the value $1$ on $(1+i)$: $\bar\alpha/\alpha=-i$ and $\theta(1+i)=i$ there by reduction and Teichmüller lifting. It is also $1$ on the rational ideal $(137)$. On primary ideals $\bar\psi_u\Theta=\psi_u U$. For $j\in\mathcal J$ the additional factor $\Theta^{j-1}$ is the character on arbitrary generators $\theta(\alpha)^{j-1}$, unramified off $p$, also $1$ at $(1+i)$ and $(137)$. Consequently the unramified-twist epsilon multipliers at the primes dividing $\mathfrak f\mathfrak D_I$ have product $1$, including the different at $2$. The complex angular exponents change from $+1$ for $\psi_u$ to $-1$, of the same absolute value, so the infinite epsilon factor is unchanged. The original sign is $W(\psi_u)=+1$. At $p$ the unramified factor at a uniformizer takes value $-1$: the primary associate of $p$ is $-p$ and $(p^2/137)=1$. Both twisting factors restrict trivially to rational idèles, so their local values at the rational uniformizer are $1$. On residue units the twist $\theta^{\pm j}$ is trivial on $\mathbf F_p^\times$ and takes $i$ to $-1$. For any such nontrivial $\chi$ the trace-character Gauss sum is $p\chi(i)$: the sum on the nonzero trace-zero line is $(p-1)\chi(i)$ and the sum on each nonzero trace fiber is $-\chi(i)$ by scaling and total character sum zero. The trace additive character has conductor zero at $p$. Hence the epsilon factor at $p$ changes by $(-1)\chi(i)=1$. This proves the asserted sign and conductor. [Kudla, *Tate's Thesis*, Proposition 3.8 and its explicit local calculation](https://platoeinsyu.github.io/assets/pdf/Articles/Tate/TatesThesis.pdf).

### The exact central sum and its rational rays

Let $c=2\pi/\sqrt{|D_I|N\mathfrak f}>0$. Since conjugation on ideals takes the unitary character to its inverse, the dual series in the functional equation is the same series. The completed function in arithmetic normalization is $(p/c)^s\Gamma(s)L_j(s)$ with reflection $s\leftrightarrow2-s$. Splitting its Mellin integral at the symmetry point, or integrating the two theta-series halves termwise, gives
$$ L_j(1)=2\sum_{\substack{\alpha\ {\rm primary}\\(\alpha,\,137p)=1}}
     \frac{\gamma_\alpha\theta(\alpha)^j}{\alpha}
                       \exp(-c|\alpha|^2/p).                    \tag{1} $$
Indeed $\bar\psi((\alpha))/N\alpha=\gamma_\alpha/\alpha$ and the upper incomplete gamma at $1$ is $e^{-x}$. Primarity already excludes the dyadic prime.

Group first by unoriented primitive rational rays in $\mathbf Z[i]$: combine all vectors on the same rational line using a primitive integral generator $v$ up to sign. If $\operatorname{Im}v$ is odd or $\operatorname{Re}v$ even, the line has no primary odd-norm point. Otherwise fix the primary choice of its sign. Its primary generators are $\chi_4(n)n v$ for odd $n>0$, where $\chi_4$ is the nontrivial character modulo $4$. If $137\mid Nv$ all are excluded. On a retained ray $\theta(\alpha)=\theta(v)$ and $\gamma_\alpha=\gamma_v$ for $(n,137p)=1$. After removing the angular factor the ray's contribution to the sum without $2$ is
$$ \frac{\gamma_v}{v}\sum_{(n,137p)=1}\frac{\chi_4(n)}n \exp(-c n^2|v|^2/p). $$
The partial sums of $\chi_4(n)1_{(n,137p)=1}$ are bounded by an absolute constant, by inclusion-exclusion on $137,p$. Hence this expression is $O(e^{-c|v|^2/p}/|v|)$ uniformly. This cancellation removes the harmonic logarithm.

For each of the $M$ lines $t$ over $\mathbf F_p$, let $\Lambda_t$ be the index-$p$ planar lattice of lifts and $\lambda_t$ its shortest nonzero length. Group the preceding rational-ray contributions by $t$, calling each group $V_t$. The character $\theta(t)$ identifies the lines with $\mu_M$. Uniformly
$$ |V_t|\ll_c\lambda_t^{-1}+p^{-1/2}.                           \tag{2} $$
To check this, a shortest vector $v_0$ has length $\ll\sqrt p$ and is primitive in $\mathbf Z^2$ for large $p$: if it were a nontrivial multiple prime to $p$ its division would remain on the same line, and a multiple of $p$ has length at least $p$. The only primitive vectors along it are $\pm v_0$. Parallel lattice rows transverse to it have separation $p/\lambda_t$, and each row has point spacing $\lambda_t$. For $X\ge p/\lambda_t$, the number of vectors outside the shortest line of length $\le X$ is $O((X\lambda_t/p)(1+X/\lambda_t))=O(X^2/p)$, using $\lambda_t^2\ll p$. Below the threshold there are none. Summation by parts against $e^{-cX^2/p}/X$ gives $O_c(p^{-1/2})$. This proves (2) and the same bound for the total absolute ray contributions. Distinct residue lines have distinct shortest rational rays. Consequently for any collection of $h$ lines
$$ \sum_t\lambda_t^{-1}\ll\sqrt h,\qquad
    \sum_{\text{all }t}\lambda_t^{-2}\ll\log(2p),               \tag{3} $$
by counting the $O(X^2)$ integral vectors of length $\le X$.

### Averaging over the specific Galois orbit

In the average of (1) over $\mathcal J$ the multiplier of $V_t$ is $\mathbb E_{j\in\mathcal J}\theta(t)^j$. Write $r=\operatorname{ord}\theta(t)=2^b d$ with $d\mid m$. By CRT the odd part averages uniformly over $(\mathbf Z/d)^\times$ and has absolute value at most $1/\varphi(d)$ by the Ramanujan sum. On the $2$-part the exponents are uniform on the subgroup $1\bmod4$. If $b>2$, the sums over successive lifts $j_0+4l\bmod 2^b$ vanish by a complete geometric sum. If $b\le2$ the $2$-part has absolute value one. Thus in every case the absolute value is at most $2/\varphi(r)$. There are exactly $\varphi(r)$ lines of order $r$. By (2)–(3) their aggregate absolute contribution is
$$ O_c\big(\varphi(r)^{-1/2}+p^{-1/2}\big).                    \tag{4} $$

The four lines of order dividing $4$ are the reductions of the real, imaginary and two diagonal directions, since these have $\bar\alpha/\alpha\in\mu_4$. The imaginary and diagonal rational rays have no primary odd-norm generators. For all four lines the shortest vector has bounded length, making their transverse contributions $o(1)$ by the preceding count. The real ray contributes, as $p\to\infty$,
$$ \sum_{(n,137p)=1}\frac{\chi_4(n)}n e^{-cn^2/p}
       \longrightarrow (1-1/137)L(1,\chi_4)>0 .                 \tag{5} $$
This follows by summation by parts and bounded partial sums (or by deleting the multiples of $137$ and $p$ separately). Its angular multiplier is $1$.

For any fixed $r\nmid4$ all shortest lengths on the order-$r$ lines tend to infinity. A bounded subsequence would repeat a fixed Gaussian vector $v$ with $p\mid v^r-\bar v^r$, forcing $v/\bar v$ to be a root of unity in $I$. This has order dividing $4$ and cannot have order $r$ after reduction. Formula (2) now suffices for any fixed finite collection of these orders.

Let $\mathcal I(x)$ be the inert primes up to $x$, and average (4) over them. For any fixed $R\ge4$, the orders $r\le R$ other than $1,2,4$ contribute $o_R(1)$ to the mean absolute error by the fixed-order argument. For $R<r\le\sqrt x$, the condition $r\mid p+1$ implies $p\equiv-1\bmod r$. By the Brun–Titchmarsh theorem $\pi(x;r,-1)\ll x/(\varphi(r)\log x)$ uniformly in this range; also $|\mathcal I(x)|\sim x/(2\log x)$. Hence
$$
 \frac{1}{|\mathcal I(x)|}\sum_{p\in\mathcal I(x)}
    \sum_{\substack{r\mid p+1\\R<r\le\sqrt x}}\varphi(r)^{-1/2}
       \ll \sum_{r>R}\varphi(r)^{-3/2}.                         \tag{6}
$$
This last tail tends to zero since $\varphi(r)\gg_\delta r^{1-\delta}$ for every $\delta>0$. For $r>\sqrt x$ the same inner sum is $O(x^{-1/4+o(1)}\tau(p+1))=o(1)$ uniformly per prime. The remaining $\tau(p+1)p^{-1/2}$ in (4) tends to zero per prime. [Montgomery–Vaughan, *The large sieve*, Theorem 2, (1.10), printed p. 121](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).

Letting $x\to\infty$ and then $R\to\infty$ proves the explicit mean convergence
$$ \frac1{|\mathcal I(x)|}\sum_{p\in\mathcal I(x)}
 \left|\,\mathbb E_{j\in\mathcal J}L_j(1)
                  -2(1-1/137)L(1,\chi_4)\right|\longrightarrow0. $$
In particular the orbit average has positive real part outside a set of inert primes of relative natural density zero. The same assertion automatically holds in each fixed admissible progression of inert primes of positive prime density.

### From the average to the original character

Let $b=D\log g$ in the invariant frame for the original complete smoothed odd Robert unit and take a generator $P$ of the first division. Form the algebraic sum
$$ S_j=\sum_{a\in k_p^\times}\theta(a)^j b([a]P)
       \in I(E[p],\mu_M).                                      \tag{7} $$
In a complex embedding, $S_j$ is a nonzero factor times $pL_j(1)$ and that factor's absolute value is bounded above and below by positive fixed constants independent of $p,j$. The logarithmic derivative is a linear combination of completed $E_1^*(z-T)$ at all divisor marks, up to a constant killed by the nontrivial angular character. The odd quotient doubles the basic translated term. The division formula for the smoothing gives $n_0^2-n_0\theta(n_0)^{-j}=n_0^2-n_0\ne0$. All $\theta^j$ are even. Thus the sign $\gamma_\alpha$ in the original torsion marking $\Omega\gamma_\alpha\alpha/f$ can be removed by changing $a$ to $\gamma_\alpha a$ and keeping the multiplicative factor $\gamma_\alpha$. In the completed Eisenstein series use $\bar z|z|^{-2s}$ with $\Re s>3/2$ initially and continue to $1$. Writing $P=\Omega\beta/p$, $\beta\not\equiv0\bmod p$, the substitution $\eta=-(p\alpha+f\beta a+pf\lambda)$ ranges over exactly the primary generators prime to $pf$, as in [the fixed cubic Fourier calculation](R1082-a-fixed-weight-torsion-fourier-sum-bounds-the-order-of-the-original-arithmetic-zero-by-the-cyclotomic-degree.md). It gives $\gamma_\alpha=(N\eta/137)$ and $\theta(a)^j=\theta(-f\beta)^{-j}\theta(\eta)^j$. The scale of $\bar z|z|^{-2s}$ at $s=1$ gives $pf/\Omega$ up to sign. The completed $E_1^*$ includes the linear completion required for this continuation. The remaining universal multiplicity and $f/\Omega$ are fixed nonzero factors. This proves the comparison.

Every automorphism of $\mathbf Q(\mu_M)$ fixing $I$ extends to an automorphism of $\bar{\mathbf Q}$ fixing $I$. Its action on $P$ is a CM scalar $u$, and it fixes the rational function $b$ over $I$. If it takes $\theta$ to $\theta^j$, it takes $S_1$ to $S_j$ times the nonzero root of unity $\theta(u)^{-j}$. Such $j$ are precisely $\mathcal J$, since $4\mid M$. Vanishing of $S_1$ would force all $S_j$ and all $L_j(1)$ to vanish, contradicting the proven nonzero average. This proves $L(\bar\psi\Theta,1)\ne0$ on a set $\mathcal P$ of relative prime density one among inert primes. This argument transports nonvanishing only.


### Integral residual determinant and its height

Use the fixed first-division coordinate $w$ with $w(P)^N=p$ and write $\pi=w(P)$. For every physical local Coleman column $u$, $b_u=D\log g_u$ has integral Taylor coefficients in $w$. Its degree-$p-1$ coefficient equals $h_p(u)$, since the strict and logarithm coordinates first differ in degree $p^2$. Tame averaging retains degrees $p-1\bmod N$, so
$$ H(u)=\frac{1}{N\pi^{p-1}}\sum_{a\ne0}\theta(a)b_u([a]P)
             \ \in\mathcal O_{I_p},\qquad H(u)\equiv h_p(u)\pmod p. $$
All these local formulas use the original $p$-adic Teichmüller embedding. The norm-compatible group action on the derivative contributes $\psi$, while reindexing the division points contributes $\Theta^{-1}$. Thus $H$ is linear for the specialization $\rho=\psi\Theta^{-1}$, of residue $\omega^p$. The normalization is a fixed scalar in the evaluation of this linear functional. On the free two-column local module lift its two coefficients to the Iwasawa ring. Append the resulting localization row to the free global presentation on $\omega^p$ in [the whole residual determinant](R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md). Its specialization is integral, its determinant equals $H(g)$ up to a unit by the same actual cofactor identity, and its residual matrix is exactly the one with $h_p$ by the displayed congruence and equality of the residual characters. In particular its kernel has dimension $d_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)$, including the usual local conditions. On $\mathcal P$, $H(g)\ne0$. Smith normal form gives
$$ d_p\le v_p(H(g))=v_p(S_1)-1/(p+1).                           \tag{8} $$

For the absolute norm take $F=I(E[p],\mu_M)$, with $[F:\mathbf Q]\le N\varphi(M)$ and $[F_{\mathfrak P}:\mathbf Q_p]\ge2N$. The first division field has full totally ramified CM inertia and $I\subset\mathbf Q(\mu_M)$. A fixed integer $B>0$ clears all denominators of $b$ on the nonzero $p$-grid by the same proper good-model and fixed nonzero torsion marking argument as for $D^2 b$ in the fixed cubic calculation. For embeddings fixing $I$, the absolute values of $S_1$ are distributed uniformly across $|S_j|$ for $j\in\mathcal J$, up to their unit-modulus scalars. The other embeddings are their complex conjugates and have the same absolute-value multiset. From (1)–(3) and finite cyclic Parseval we have
$$ \mathbb E_{j\in\mathcal J} |L_j(1)|^2
  \le \frac{4M}{|\mathcal J|}\sum_t |V_t|^2
  \ll_c \frac M{\varphi(M)}\log(2p). $$
Parseval on all $M$ powers of $\theta$ concerns the finite Fourier coefficients of the $V_t$. Formula (1) is needed only on $\mathcal J$. Hence the geometric mean of the nonzero archimedean conjugates of $BS_1$ is $\le p^{1+o(1)}$. There is a saving from the other local valuations. In the fixed $p$-adic embedding, for every $j\in\mathcal J$ choose $1\le j<M$. The integral Fourier sum (7) retains degrees $j(p-1)\bmod N$. Thus $v_p(S_j)\ge j/M$. For embeddings of $F$ fixing $I$ the normalized sum of the valuations of $BS_1$ equals the average of $v_p(S_j)$ over $\mathcal J$, after excluding the finitely many prime divisors of $B$. This is the same algebraic Galois action as above, and its scalar multipliers are roots of unity. For the other embeddings the average is identical: left-compose the first set of embeddings into $\bar{\mathbf Q}_p$ with a valuation-preserving local Frobenius lift inducing the nontrivial automorphism on $I_p$. These statements compare multisets only.

It follows from the archimedean geometric mean bound and integrality that $\sum_{j\in\mathcal J}v_p(S_j)\le(1+o(1))|\mathcal J|$. In the same orbit
$$ \frac1{|\mathcal J|}\sum_{j\in\mathcal J}\frac jM
     =\frac12+O\!\left(\frac{\tau(m)}{|\mathcal J|}\right)=\frac12+o(1). $$
Indeed impose $(j,m)=1$ by Möbius inversion; for each $d\mid m$ the restrictions $d\mid j$, $j\equiv1\bmod4$ form one progression of step $4d$ in $[1,M]$, and summing $j/M-1/2$ over it costs $O(1)$. Subtract the baseline $j/M$ on every member, retaining the actual excess $v_p(S_1)-1/M$ on the distinguished one. By (8) this gives
$$ d_p\le \bigl(\tfrac12+o(1)\bigr)|\mathcal J|
          =\bigl(\tfrac14+o(1)\bigr)\varphi(p+1)
                       \qquad(p\in\mathcal P).                  \tag{9} $$
In particular $d_p\le(1/8+o(1))p$ on a relative-density-one set of inert primes. For every $\varepsilon>0$ take any fixed progression of inert primes $p\equiv-1\bmod 4A$ with $A$ a product of sufficiently many odd primes. The factor $\varphi(p+1)/(p+1)$ on this progression and (9) give a set of positive lower prime density with $d_p<\varepsilon p$. Thus $\liminf_{p\equiv3\bmod4}d_p/p=0$. The dimension estimate still permits $d_p\ge4$ at all these primes.