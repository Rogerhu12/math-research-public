# R2226 — The irreducible projective jet locus, its affine cone and algebraic independence at polynomial weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-irreducible-projective-jet-locus-its-affine-cone-and-algebraic-independence-at-polynomial-weights.md)。以下保留全部证明正文。

# The irreducible projective jet locus, its affine cone and algebraic independence at polynomial weights

Let $S_1,\ldots,S_e$ be sixfold-invariant algebraic sections in the common positive degree-$90$ Néron theta line on $E_1:y^2=x^3+1$. Write
$$
    h_n(S)=S^{(n)}(0),\qquad h_n=(h_n(S_1),\ldots,h_n(S_e)).
$$
Assume some $S_i$ is nonzero. Work over $\overline{\mathbf Q}$ and restrict the indices to positive multiples of six. The projective Zariski closure $X$ of the defined points $[h_n]$ is irreducible. In every arithmetic progression containing positive multiples of six these projective points have the same closure $X$. The affine graph in each such progression satisfies
$$
        \overline{\{(n,h_n)\}}^{\,\mathrm{Zar}}
                =\mathbf A^1\times\operatorname{Cone}(X).            \tag{1}
$$
Here and below a progression is intersected with $6\mathbf Z_{>0}$, and any finite initial segment can be discarded. For two linearly independent sections $X=\mathbf P^1$, so their two actual derivative sequences satisfy no nonzero polynomial relation over $\overline{\mathbf Q}(n)$. There is also a polynomial index version: for the individual target $C=s_{225}$, the sequences
$$
              h_n(C),\,h_{n^2}(C),\,\ldots,\,h_{n^d}(C)
$$
are algebraically independent over $\overline{\mathbf Q}(n)$ for every $d\ge1$ and on every such progression. These assertions concern the arithmetic sequences of full derivatives as their integer indices vary.

## The ordinary recurrence and its available orders

Use the [ordinary restricted-power calculation (1)](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) on the fixed algebraic local model. Outside finitely many primes, the derivatives of all the chosen sections are integral. At every good split prime $\ell\equiv1\bmod6$, and in any residue field containing the coefficients, the Hasse scalar $a_\ell\in\mathbf F_\ell^\times$ gives
$$
                 h_{n+\ell-1}\equiv a_\ell h_n\bmod\ell
                            \qquad(n\ge1).                            \tag{2}
$$
The single scalar is common to every section on this line. The calculation takes place in the differential ring of the curve, the reduced zeta and sigma frame. In particular it applies to algebraic coefficient conjugates of the sections and to any prescribed finite list in the common line.

We need ordinary primes with large multiplicative order of $a_\ell$, without any primitive-root assumption. Let $t_\ell=\ell+1-\#E_1(\mathbf F_\ell)$, so $|t_\ell|\le2\sqrt\ell$. The finite-field point count gives $a_\ell\equiv t_\ell\bmod\ell$: sum $(x^3+1)^{(\ell-1)/2}$ over $\mathbf F_\ell$ to retain with sign minus its coefficient at $x^{\ell-1}$, the Hasse coefficient in the chosen invariant differential. The rational points $(-1,0)$ and $(0,1)$ give independent torsion of orders two and three, respectively; the horizontal tangent at $(0,1)$ meets the cubic there with multiplicity three. Thus $t_\ell\equiv2\bmod6$ for the good split primes, excluding $t_\ell=0,\pm1$.

For $x<\ell\le2x$ the number of such primes with $\operatorname{ord}(a_\ell)\le d$ is $O(d^2\sqrt x)$, $d\ge1$. For each possible integer trace $t$, these primes divide the nonzero integer $\prod_{j=1}^d(t^j-1)$. Its logarithmic absolute value is $O(d^2\log(2x))$ and each prime in this interval costs at least $\log x$. There are $O(\sqrt x)$ traces. In particular in every fixed reduced arithmetic progression of split primes the orders are unbounded, by the prime number theorem in progressions. We will only need this for fixed degree bounds.

Represent the given weight progression by $n\equiv b\bmod M$, with $6\mid M,b$. This is achieved by combining the progression with $6\mid n$. For any fixed finite auxiliary integer $B$ divisible by $6$, there are infinitely many split primes $\ell$ with $(\ell-1,B)=6$. Impose $\ell\equiv7\bmod36$ and $\ell\equiv2\bmod t$ for every prime $t>3$ dividing $B$. On this fixed reduced progression we can also require arbitrarily large $\operatorname{ord}(a_\ell)$ and avoid any fixed exclusions.

## Simultaneously avoiding proper closed subsets

Suppose $Z_1,\ldots,Z_k$ are proper closed subsets of $X$. Choose an index $n_j$ with $[h_{n_j}]\notin Z_j$, and a homogeneous polynomial $F_j$ over $\overline{\mathbf Q}$ vanishing on $Z_j$ and nonzero at $h_{n_j}$. If $Z_j$ is empty choose a coordinate nonzero at that point. All coefficients and values in this finite test lie in one number field. We can choose split primes $\ell_j$ successively with
$$
        (\ell_j-1,M)=6,\qquad
        (\ell_j-1,\ell_i-1)=6\quad(i<j),
$$
also avoiding the denominators and all prime divisors of the indicated nonzero values. Indeed use the preceding choice with $B=M\prod_{i<j}(\ell_i-1)$. The Chinese remainder theorem now gives arbitrarily large $N$ with $N\equiv b\bmod M$ and $N\equiv n_j\bmod(\ell_j-1)$ for every $j$. Compatibility holds since all the $n_j$ and $b$ are divisible by six. By (2) $F_j(h_N)$ reduces to a nonzero scalar times $F_j(h_{n_j})$ at $\ell_j$. Thus $[h_N]$ avoids the whole union. A nonzero section cannot have all positive derivatives zero, since it would then be a constant representing a positive-degree theta section on the complex torus. The starting projective locus is therefore nonempty. The avoidance property proves both irreducibility and density on the specified progression.

If two sections are independent, the locus cannot lie at a single point of $\mathbf P^1$. Otherwise one nontrivial fixed linear combination would have all positive derivatives zero, including the other residue classes by sixfold invariance. The resulting constant must be zero by its positive-degree theta multiplier. This contradicts independence. Thus $X=\mathbf P^1$ in this case.

## Separating the weight and the common scalar

Suppose $F(A,H_1,\ldots,H_e)$ vanishes on the affine graph in the specified progression beyond some threshold. Fix any positive six-divisible $n_0$ with $h_{n_0}\ne0$, and any fixed integer $m$. For infinitely many ordinary $\ell$ in the above progression write $N=n_0+k(\ell-1)$ with $k\ge0$. Impose $N\equiv b\bmod M$ and $N\equiv m\bmod\ell$. The first condition fixes one class of $k$ modulo $M/6$, the second fixes one class modulo $\ell$, and we may take $\ell\nmid M$. Consequently $a_\ell^k$ runs through a coset of size at least $\operatorname{ord}(a_\ell)/(M/6)$, since $\ell$ is prime to the order. All these classes have arbitrarily large positive representatives. By (2) every such scalar is a root of
$$
                    F(m,T h_{n_0})\bmod\ell .
$$
Choose the order larger than $(M/6)\deg_H F$. The polynomial is identically zero after reduction. Its algebraic coefficients are fixed at this $m,n_0$, so reduction at infinitely many distinct primes proves their characteristic-zero vanishing. Varying $m$ gives $F(A,T h_{n_0})=0$ identically. The union of the lines through these points has closure the affine cone over $X$, also containing zero. This proves (1), including the case of zero derivative tuples.

## Polynomially separated indices

Let $P_1,\ldots,P_d\in\mathbf Z[X]$ be eventually positive on the positive multiples of six and carry them to multiples of six. Suppose $P_1',\ldots,P_d'$ are linearly independent over $\mathbf Q$. For every such progression,
$$
       \overline{\{(n,h_{P_1(n)}(C),\ldots,h_{P_d(n)}(C))\}}
                              =\mathbf A^{d+1}.                       \tag{3}
$$
The input particular to $C$ is that all its positive six-divisible derivatives are nonzero, proved with the [fixed $19$ witness](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md).

Suppose a polynomial $F(A,H)=\sum_e f_e(A)H^e$ vanishes on this graph eventually. Choose a sufficiently large positive $n_0\in6\mathbf Z$ so that the exponents $e\cdot P'(n_0)$ of its distinct monomials are distinct: for each unequal pair their difference is a nonzero polynomial by linear independence. Take $n_0$ large enough also for all the $P_i(n_0)$ to be positive and $P_i'(n_0)\ge0$. Write $v_i=h_{P_i(n_0)}(C)\ne0$. For $N=n_0+k(\ell-1)$ the integer polynomial expansion gives
$$
 \frac{P_i(N)-P_i(n_0)}{\ell-1}
               \equiv k P_i'(n_0)\pmod{\ell-1}.
$$
Taking $N$ sufficiently large ensures the left numerator is nonnegative. Since $a_\ell^{\ell-1}=1$, (2) on each index now gives
$$
       h_{P_i(N)}(C)\equiv(a_\ell^k)^{P_i'(n_0)}v_i\bmod\ell .
$$
Use the same simultaneous conditions on $k$ and choose infinitely many $\ell$ with order larger than $(M/6)\max_e(e\cdot P'(n_0))$. As above, for each integer $m$ the characteristic-zero polynomial
$$
                      \sum_e f_e(m) v^e T^{\,e\cdot P'(n_0)}
$$
vanishes identically. Its exponents are distinct and all $v_i$ are nonzero. Hence all $f_e(m)$ vanish for every $m$, proving (3). The argument equally separates the multihomogeneous parts of a relation when one substitutes a vector of derivatives for each scalar block; it does not require independence between sections in a single block. Taking $P_i(X)=X^i$ gives the stated arithmetic independence over $\overline{\mathbf Q}(n)$.

## Descent of the arithmetic reference

Consider the original rank-zero reference $V=a_{5625}/a_{5625}(0)$, with $V(0)=1$. Its degree-$90$ algebraic section and the common sixteen-element basis are specified in the [invariant factors of the derivative window](../notes/2026-12-10-the-invariant-factors-of-a-window-of-elliptic-theta-derivatives-in-the-original-degree-ninety-line.md). The earlier [joint determinant construction](../notes/2026-12-08-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md) worked over a fixed number field. Here the common-scalar calculation also gives a coefficientwise descent proof for the normalized section.

Indeed the [complete ray trace](../notes/2026-12-12-the-exact-real-cubic-field-and-a-single-rational-ray-trace-for-the-common-scalar.md) puts every $H_R(n)$ in $K=\mathbf Q(\sqrt{-3})$. At the anti-real marking all these values, including zero values, are purely imaginary. The nonzero $H_R(0)$ is purely imaginary as well. For $6\mid n$ we therefore have
$$
           h_n(V)^2=\frac{H_R(n)}{H_R(0)\,B_{R,90}^n}\in\mathbf Q,
                   \qquad B_{R,90}^6=5625^2/90^6 .
$$
For an algebraic coefficient conjugation $\sigma$, let $V^\sigma$ denote the conjugate in the rational section basis. Its Lie derivatives are $\sigma h_n(V)$ because the basis and the Néron series have rational coefficients. The projective jet locus of $(V^\sigma,V)$ is contained in the union of the two points $[1:1]$ and $[-1:1]$. Irreducibility forces one point. Thus all positive derivatives of $V^\sigma-\epsilon V$ vanish for one fixed $\epsilon\in\{1,-1\}$. This is again a constant section of the fixed positive degree; it vanishes. The two center values are one, giving $\epsilon=1$. Consequently $V$ is defined over $\mathbf Q$ and all its full Lie derivatives are rational. In particular its sixteen coefficients in the basis $\sigma_E(z)^{6j}(x(z)\sigma_E(z)^2)^{45-3j}$, $0\le j\le15$, are rational; $\sigma_E$ here denotes Weierstrass sigma. More generally the same irreducibility argument handles any fixed finite alphabet of possible ratios for conjugate jets.

None of these independence statements determines the multiplicity of the central zero of the original $p$-adic unary transform. The primary finiteness question still requires a nonzero native derivative at infinitely many distinct study primes.
