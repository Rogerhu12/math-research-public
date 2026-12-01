# The full bounded Hall packet has trivial odd stabilizer and forces height growth for the integral Laplacian points

**已证明。** 固定 $D=\mathbf Q(\sqrt{-959})$ 和原射线的有限素集 $S$。在每个充分大的原辅助素数 $q$ 处，原点 $Y_q$ 的任意非平凡奇圈位移与原点之差都是非挠点。若研究曲线 $E_{137}$ 只有有限多个素数的通常主部有限，则原二阶整点在所有圈生成元上的平均典范高度至少是 $m=(q+1)/4$ 的最大素数幂因子的三次方乘一个固定正常数。

Let $X=(X_0(32),\infty)$, $\mathcal O=\mathcal O_D$, $\mathcal O_q=\mathbf Z+q\mathcal O$, $A=\mathrm{Pic}(\mathcal O_q)$ and $C=\ker(A\to\mathrm{Pic}(\mathcal O))$. We take the original prime progression and all the original marked parents of the [integral order criterion](R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md). In particular $|C|=q+1=4m$, $m$ is odd, $S$ contains the divisors of $2h_D$, and $(m,\prod_{s\in S}s)=1$. Denote the $S$-primary subgroup of $A$ by $B$, the odd complement of order $m$ by $V$, and the subgroup of order four in $C$ by $C_4$. Thus $A=B\times V$, $|B|=4h_D$, $B\cap C=C_4$. For each parent $a\in\mathrm{Pic}(\mathcal O)$ take any of the allowed lifts $b_a\in B$. With $x_q$ the CM point of the standard order lattice with its horizontal cyclic $32$ flag, write
$$
 X_q=x_q-\infty,\qquad Y_q=2(1-c)\sum_a\gamma(a)b_aX_q,\qquad
 B_q=\sum_{b\in B}\gamma(b)bX_q .
$$
Here $\gamma=\chi_{137}|_{G_D}$ factors through the Hilbert group. The constant in every bound below is independent of $q$ and of the separate lifts.

## Four actual degeneracies

Let $\mathfrak r_7,\mathfrak r_{137}$ be the two ramified prime ideals, also denoting their contractions at conductor $q$. Their classes in $A$ generate a subgroup $J$ of order four. Each has square principal. Neither is principal in the maximal order, since $7,137$ are nonsquares less than $959/4$ and the norm of a nonrational algebraic integer is at least $959/4$. Their product is represented in the maximal order by $(\sqrt{-959})$ and its class in $A$ is the nonidentity element of order two in the relative circle. Indeed $\sqrt{-959}$ is a nonzero nonscalar modulo the inert odd $q$ and its square is scalar. There is no nontrivial maximal-order unit apart from $-1$. Moreover $\gamma(\mathfrak r_7)=(137/7)=1$, and the other ramified prime has the same parent class, giving $\gamma|_J=1$.

Attach to the original horizontal $32$ flag at each child the kernels of the two ramified ideals. This defines a point $z_q$ on the fixed geometrically connected modular curve $X_0(32\cdot7\cdot137)$. Its domain CM elliptic curve still has multiplier order $\mathcal O_q$. For $e\mid959$ let $d_e$ take the quotient by the unique order-$e$ part of the added cyclic kernel, discard the rest of that added marking, and retain the transported cyclic $32$ flag. Define a map $\Psi$ to $X$ by summing the four pointed $d_e$. In the usual coordinate at infinity the pullback of the invariant differential is proportional to
$$
    \sum_{e\mid959}e f(ez)\,dz
$$
for the normalized weight-two form $f$ of $X$. Its first Fourier coefficient is one. In particular $\Psi$ is nonconstant. For every $b\in A$,
$$
       \Psi(bz_q)=\sum_{j\in J} bj X_q .
$$
Indeed at the CM point the four quotients use precisely the ideals $1,\mathfrak r_7,\mathfrak r_{137},\mathfrak r_7\mathfrak r_{137}$, all prime to the conductor and to the $32$ flag. This verifies the equality for the single branches in the given ideal orbit. Thus if $b_1,\ldots,b_k$ run through representatives of $B/J$, with $k=h_D$, then $B_q=\sum_i\gamma(b_i)\Psi(b_i z_q)$.

## Independence for the complete bounded packet

We use Pila and Tsimerman, *Independence of CM points in elliptic curves*, [Corollary 1.2 and its definition of independence](https://arxiv.org/pdf/1907.02737#page=2). Applied to the graph of $\Psi$ on the open modular curve it gives a constant $D_0$ for at most $2k$ coordinates. If all their CM discriminants have absolute value exceeding $D_0$ and no distinct pair of underlying elliptic curves admits a cyclic isogeny of degree at most $D_0$, their images in $X$ are linearly independent. In particular no nonzero integer combination is torsion. We take the maximum of the finitely many constants for lists of up to $2k$ coordinates.

Here is the uniform ideal check for the isogeny condition. For $q>D_0$, a cyclic isogeny of degree at most $D_0$ between two of the underlying curves with order $\mathcal O_q$ comes from a proper invertible integral $\mathcal O_q$-ideal of that norm, by taking the sublattice up to homothety. Indeed all endomorphisms are multiplication by elements of $D$ on the chosen complex lattices, and the isogeny between homothetic ideal lattices is also complex differentiation followed by inclusion. Equivalently the homomorphism is multiplication by an element of $D$ on two fractional ideals in $D$; its index ideal has that norm. Extending to $\mathcal O$ preserves the norm and contraction recovers the ideal, since its norm is prime to $q$. There is a fixed finite list $\mathcal L$ of possible maximal-order ideals, including the unit ideal. We can include their conjugates for the opposite orientation.

For any fixed integer $e_0>0$, all sufficiently large such $q$ have the following property. If the contraction of $\mathfrak a\in\mathcal L$ has order dividing $e_0$ in $A$, its class lies in $J$. To see this, $\mathfrak a^{e_0}$ must first be principal in $\mathcal O$. Fix an integral generator $\alpha$ whenever this occurs. Principal contraction at $q$ forces $\alpha\bmod q$ to be a nonzero scalar in $\mathbf F_q\subset\mathcal O/q$, since any other generator differs by $\pm1$. Unless $\alpha$ is rational this holds for only finitely many $q$, namely divisors of its nonrational coordinate in an integral basis. If $\alpha$ is rational, factorization of $\mathfrak a^{e_0}=(\alpha)$ forces equal exponents at conjugate split primes. The inert prime ideals are scalar ideals, and the squares of the ramified ideals are scalar. Thus $\mathfrak a$ is a rational principal ideal times a product of the two ramified ideals, proving the assertion. The list is finite, so the exception depends only on $e_0$ and $D_0$.

Take first $e_0=|B|$. The internal pairs among the $b_i z_q$ have ideal differences in $B\setminus J$, so none admits a bounded-degree isogeny when $q$ is sufficiently large. Their discriminants are $-959q^2$. The same applies internally to the translated list $g b_i z_q$ for any $g\in V$. A cross pair can be related by one of the bounded-degree isogenies only when $g b_j b_i^{-1}$ is the class of a contraction from $\mathcal L$. For each ordered pair and each ideal there is at most one $g\in V$; the intersection $B\cap V=1$ also makes this clear after projection to $V$. Thus at most $C_0=k^2|\mathcal L|$ elements of $V$ can be exceptional. Outside them Pila--Tsimerman gives independence of the combined list. Consequently $(g-1)B_q$ is nontorsion there. The stabilizer of $B_q$ modulo torsion in $V$ is a subgroup of order at most $C_0$.

Apply the uniform ideal check a second time, with $e_0=|B|\cdot C_0!$. If $g$ is in this stabilizer, every cross difference $g b_j b_i^{-1}$ has order dividing $e_0$. A bounded-degree cross isogeny would now force its class into $J\subset B$, hence $g=1$. Every nonidentity $g$ in the stabilizer would therefore give a completely independent combined list, contradicting its definition. This proves the triviality of that stabilizer for every sufficiently large $q$ on the progression.

## The physical conjugation cut

The complete $C_4$-norm of the original $Y_q$ equals $2(1-c)B_q$, independently of the $b_a$. On $X$ the Fricke involution acts as $[-1]$ up to the fixed cusp translation. Conjugation reverses the horizontal $32$-orientation. The Fricke image returns to the original orientation with translation by the marked ideal above $32$ or its inverse. For the standard order lattice this follows by writing the pair as $\mathcal O_q\subset\mathfrak n^{-1}$ and conjugating both lattices; scalar homothety restores the pair in the Fricke transform. The $B$ part of that translating class acts on $B_q$ by $+1$, since $\gamma(\mathfrak n)=(137/2)^5=1$. More generally a class translate of the whole reference changes the comparing class by a square and preserves the same character sign. Modulo torsion we have $c B_q=-\nu B_q$ for some $\nu\in V$. In particular
$$
    N_{C_4}Y_q=2(1+\nu)B_q\pmod{X(H_q)_{\rm tors}} .
$$
The order of $\nu$ is odd, so $1+\nu$ is invertible in $\mathbf Q[V]$. It follows that $(g-1)Y_q$ is nontorsion for **every** nonidentity element $g\in V$. This proves unconditional nonvanishing of the specified point, including its complete sign cut and every allowed choice of original bounded parent lifts.

## The canonical heights of the actual second divisions

Now assume the finite-success-prime hypothesis in the [integral second-difference theorem](R1082-e137-one-integral-laplacian-for-the-whole-minus-959-auxiliary-ray.md). For each generator $s$ of the same $C$, the integral construction gives a point $T_{q,s}\in X(H_q)$ satisfying
$$
        N_C T_{q,s}=0,\qquad(s+s^{-1}-2)T_{q,s}=16Y_q .
$$
Here $Y_q$ and its parent lifts stay fixed as $s$ varies. Work in the complexified real Mordell--Weil space with the Hermitian form obtained from the canonical height and the unitary action of $C$. Denote the squared norm of the character component of $Y_q$ by $w_\chi$. The norm relation kills the trivial component, and for every generator
$$
       \widehat h(T_{q,s})=256\sum_{\chi\ne1} w_\chi\,|1-\chi(s)|^{-4}.
$$
Fix a prime power $d=\ell^j\parallel m$ and an element $g$ of order $\ell$ in that Sylow subgroup. The characters nontrivial on $g$ have order divisible by $d$. Their total mass is at least $c/4$, for Baker--Silverman's [Theorem 0.1](https://arxiv.org/pdf/math/0312393#page=1) gives $\widehat h((g-1)Y_q)\ge c>0$ on the fixed $X/D^{\rm ab}$; the Hermitian character identity bounds the same height by four times that spectral mass. The constant is uniform in $q,\ell,j$.

For a character of order $a$, a uniformly chosen generator $s$ produces each primitive $a$-th root equally often, since $(\mathbf Z/|C|)^\times\to(\mathbf Z/a)^\times$ is onto. Its mean inverse fourth power is at least $a^4/((2\pi)^4\varphi(a))\ge a^3/(2\pi)^4$, by taking the primitive root $\exp(2\pi i/a)$. With $d_{\max}=\max_{\ell^j\parallel m}\ell^j$, this proves
$$
 \frac1{\varphi(q+1)}\sum_{s\text{ generator of }C}\widehat h(T_{q,s})
       \gg_{X,D,S} d_{\max}^3\gg (\log q)^3 .
$$
The last bound follows from $m\mid\mathrm{lcm}(1,\ldots,d_{\max})$ and the elementary Chebyshev estimate for the logarithm of the latter. There is also an infinite polynomial-growth subsequence: for growing primes $\ell$ outside the progression modulus, impose $q\equiv-1\bmod\ell$ as well. For any admissible absolute Linnik exponent $L$, the least prime in this combined reduced residue class satisfies $q\ll_S\ell^L$, so the same mean is $\gg_S q^{3/L}$. The primes $q$ tend to infinity since $q+1\ge\ell$. See [Xylouris, *On Linnik's constant*, introduction](https://arxiv.org/abs/0906.2749). The canonical heights here are global. The reduction order at the moving place above $q$ still requires a separate arithmetic input.
