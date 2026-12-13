# R2843 — Full rational rank of the native prime-angle counts on every odd local quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-full-rational-rank-of-the-native-prime-angle-counts-on-every-odd-local-quotient.md)。以下保留全部证明正文。

# Full rational rank of the native prime-angle counts on every odd local quotient

Let $K=\mathbf Q(\sqrt{-3})$, let $q=\pi\bar\pi$ be a sufficiently large strong prime with $\pi\equiv1\bmod720$, and take the original norm-one products $Q_n$ for $y^2=x^3+225$ and their two multiplicative differences $G_n$. Put $\Gamma_{q,k}=\langle G_n:q^k\mid n\rangle$, for any fixed $k\ge1$. We use the [global products and their complete local image](../notes/2026-12-12-two-consecutive-original-shells-generate-the-entire-native-local-image-and-a-nearly-linear-index-for-global-relations.md).

Take any odd-order quotient $A$ of $(\mathcal O_K/\pi^b)^\times/\operatorname{red}(\mu_6)$, with $b\ge1$. For each split prime $l\ne q$ choose one generator $\beta$ above it. Put $a_l=[\beta/\bar\beta]\in A$. For a norm-one $q$-unit $x$ define its integer vector
$$
  D_A(x)=\sum_{l\ne q\ {\rm split}}v_\beta(x)[a_l]
   \quad\text{in}\quad
  L_A=\mathbf Z[A]/\langle [1],\,[a]+[a^{-1}]:a\in A\rangle .
$$
The vector is independent of generator and orientation. The group $L_A$ is free of rank $(|A|-1)/2$.

**Theorem.** The counts of the genuine native multiples satisfy
$$
                \mathbf Q D_A(\Gamma_{q,k})=\mathbf Q L_A.                  \tag{1}
$$
In particular, for every nonzero odd function $\phi:A\to\mathbf C$ there is an $n$ divisible by $q^k$ such that $\sum_l v_\beta(G_n)\phi(a_l)\ne0$. The functions may be supported on all prime directions. The assertion applies simultaneously, in the linear-algebra sense of (1), to the odd indicators of the individual angle classes.

The homomorphism $L_A\to A$ sending $[a]$ to $a$ carries $D_A(x)$ to the actual local class of $x$. Indeed $x/\prod_l(\beta/\bar\beta)^{v_\beta(x)}\in\mu_6$. The finite index in (1) is consequently divisible by $[A:\operatorname{red}_A\Gamma_{q,k}]$, whose local denominator is known exactly from the linked image theorem. For example, if $t>3$ divides $q-1$ and the local order-$t$ logarithm kills the native group, any nonzero centered integer lift of that logarithm on the prime directions takes a nonzero integer multiple of $t$ on some genuine native product. The theorem supplies no upper bound for the index.

## Single-valued combinations of prime series

Let $C$ be a ray class group of $K$ for a conjugation-stable rational modulus. Write $\sigma$ for conjugation. Up to finitely many omitted primes, set
$$
 P_c(u)=\sum_{\substack{\mathfrak l\text{ of degree }1\\[\mathfrak l]=c}}
                       (N\mathfrak l)^{-u}.
$$
Suppose entire functions $J_c(u)$ occur in an expression
$$
                     \sum_c J_c(u)P_c(u)+H(u)                               \tag{2}
$$
initially for $\Re u>1$. Suppose the expression is entire and that $H$ is holomorphic for $\Re u>1/2$ with local single-valued holomorphic continuation across the line at each point with nonzero imaginary part. Then
$$
                           J_c+J_{\sigma c}=0\quad(c\in C).                  \tag{3}
$$

To prove this, take the finite character Fourier transform. For any character $\eta$ of $C$, the degree-one prime sum with weight $\eta$ equals $\log L(u,\eta)$ plus a single-valued holomorphic remainder for $\Re u>1/2$. This remainder continues locally across $\Re u=1/2$ at nonreal points. Terms of order three and higher in the Euler logarithm converge absolutely there. The quadratic prime term can be replaced by a multiple of $\log L(2u,\eta^2)$ up to an absolutely convergent remainder. The omitted inert degree-two prime sum is a finite character combination of rational prime sums at $2u$: the class of the ideal $(l)$ is specified by $l$ modulo the rational modulus, and inertness is a quadratic congruence. The corresponding Dirichlet Euler logarithms are also regular at nonreal points of $\Re(2u)=1$. Removing finite Euler factors causes no problem for $\Re u>0$. This uses the prime number theorem for Hecke characters on the line one.

Let $B_\eta(u)$ denote the Fourier coefficients multiplying the primitive Hecke Euler logarithms. Around each nonreal zero $\rho$ of the completed primitive functions with $\Re\rho\ge1/2$, monodromy of (2) gives the identity of entire functions
$$
                   \sum_\eta \operatorname{ord}_\rho\Lambda(u,\eta)
                                   \,B_\eta(v)=0\quad\text{for all }v.
$$
Here the integer order is taken at $u=\rho$. One continues locally along paths avoiding the isolated zeros, then around a sufficiently small circle. For each individual unitary finite-order character the functional equation and complex conjugation reflect its zeros by $\rho\mapsto1-\bar\rho$ with multiplicities. Hence these relations hold at all nonreal zeros. No hypothesis about common zeros or the critical line is needed.

Fix $v$ and freeze the coefficients $B_\eta(v)$. By the Hadamard products of the completed primitive Hecke functions, their corresponding linear combination of logarithmic derivatives is a constant plus a rational function. The nonreal zero terms cancel, and only finitely many real zeros and poles occur. Here all characters have the same archimedean gamma factor, and their completed functions have order at most one after the poles are cleared. Subtract the conductor constants and the common gamma logarithmic derivative multiplied by $\sum B_\eta(v)$. As real $u\to+\infty$, the Euler logarithmic derivatives decay exponentially, whereas the gamma logarithmic derivative grows as $\log u$. Thus $\sum B_\eta(v)=0$ and the combination of Euler logarithmic derivatives, being rational up to a constant and exponentially small, is identically zero. The coefficient at every unramified split rational prime $l$ now yields $J_c(v)+J_{\sigma c}(v)=0$, by Fourier inversion. Every class has degree-one primes by the ray class prime theorem. This proves (3). The analytic properties used here are the classical finite-order Hecke functional equation and Hadamard factorization, as in J. Tate, *Fourier analysis in number fields and Hecke's zeta-functions*, in *Algebraic Number Theory* (Cassels–Fröhlich).

## A cusp transform with one variable held at the old level

Let $\phi$ be odd, put $z_l=\phi(a_l)$, and set $\chi(x)=\sum_lz_lv_\beta(x)$. Suppose $\chi(\Gamma_{q,k})=0$. For
$$
   F(z)=\sum_{n\ge1}\chi(Q_n)e^{2\pi inz},\quad
   O=U_q^{\max(k,2)-2}(U_q-1)^2,
$$
one has $OF=0$: at $q^rm$, $q\nmid m$, invert the prime-to-$q$ cofactor convolution in $G_n=\prod_{d\mid n}Q_{n/d}^{2(\mu*\mu)(d)}$. The resulting second difference at $r\ge\max(k,2)$ gives the assertion at every coefficient. All coefficients and scalars in this step are in characteristic zero.

For an old generator class $y\bmod720$ write the two-variable cusp tensor
$$
             \Theta_y(z,w)=\sum_{a,b'}w_0(a,yb')e^{2\pi i(Na\,z+Nb'\,w)},
$$
where $w_0$ is the actual old weight. It is unchanged on multiplying $y$ by a unit, and $\Theta_{\bar y}=-\Theta_y$ by simultaneous conjugation. Each tensor is a fixed finite sum of products of two unary weight-one cusp forms, by [the two cuspidal factors](../notes/2026-12-12-native-multiples-have-full-rational-span-on-every-finite-exterior-projection-and-uniformly-control-all-bounded-support-functionals.md). For $l$ of old class $y$, counting powers dividing $b$ in the original product gives
$$
                 F(z)=\sum_l z_l\sum_{j\ge1}\Theta_{y^j}(z,l^j z).
$$
There are no split old primes at $2,3,5$. At $q$ all original products have zero valuation. One can count both prime ideals above every other split prime with factor $1/2$, because the weight and the odd angle both change sign. The expansion is normally convergent inside the upper half-plane by cuspidality at infinity and boundedness of the finite profile.

Take $h=\max(b,\max(k,2))$, enlarge the ray modulus to $720q^h$, and let $c$ denote the class of a prime ideal there. Write $y(c)$ for its old generator class up to units, $d(c)$ for its rational norm modulo $q^h$, and $a(c)$ for its angle in $A$. For $m=l^j$, the summands of $O\Theta_{y^j}(z,mz)$ admit an expression $\sum_\delta f_\delta(z)g_\delta(mz)$ in fixed finite sets of cusp forms depending only on
$$
                      \big(y(c)^j,\,d(c)^j\bmod q^h\big).
$$
Indeed a constituent $U_q^r$ sums the substitutions $(z+i)/q^r$, and the shift in the second slot is $mi\bmod q^r$. All unary forms before these substitutions are period one. The resulting functions are rational translates or dilates of cusp forms at a fixed finite level.

Evaluate at $z=-1/(iY)$ and apply weight-one inversion to both factors. After removal of the common nonzero scalar $(iY)^2$, each term becomes $m^{-1}f_\delta^*(iY)g_\delta^*(iY/m)$ with $f_\delta^*,g_\delta^*$ fixed cusp forms. Expand only $f_\delta^*$ at infinity using a common width. With a fixed $\alpha>0$ this gives
$$
       0=\sum_{n\ge1}e^{-\alpha nY} B_n(Y),\qquad
       B_n(Y)=\frac12\sum_{\mathfrak l,j\ge1}
          \frac{\phi(a(c))}{l^j}\,H_{n,y(c)^j,d(c)^j}(Y/l^j).              \tag{4}
$$
The prime ideals in (4) are split, degree one and away from the modulus. Each $H$ is a finite linear combination of $g_\delta^*(i\,\cdot)$ with the $n$th first-slot coefficients. These functions decrease faster than any power at both ends of the positive real axis, since the second slot is cuspidal at zero as well. Their bounds cost at most a fixed polynomial in $n$, with finitely many types. In particular $B_n(Y)$ decays rapidly as $Y\downarrow0$, and $B_n(Y)=O((1+n)^C)$ for $Y\ge1$. For the latter estimate majorize the dilations by all positive integers $m$: the sum of $m^{-1}\min((Y/m)^2,(m/Y)^2)$ is bounded for $Y\ge1$. The tensor conjugation identity gives $H_{n,\bar y,d}=-H_{n,y,d}$, also after the separate inversions and first-slot expansion.

## Recovering every first-slot coefficient

Assume by induction that $B_i=0$ for all $i<n$, with empty assumption at $n=1$. Equation (4) and its uniform estimates give $B_n(Y)=O_n(e^{-\alpha Y})$ at infinity. Its Mellin transform is entire. In the variable $u$, taking the transform with weight $Y^{1-u}\,dY/Y$ for $\Re u>1$ yields
$$
 2\mathcal MB_n(1-u)=
 \sum_{j\ge1}\sum_{c\in C}\phi(a(c))\,
       \mathcal MH_{n,y(c)^j,d(c)^j}(1-u)\,P_c(ju).                       \tag{5}
$$
All kernel transforms are entire. The $j\ge2$ terms are holomorphic for $\Re u>1/2$ and locally extend through nonreal boundary points: $j=2$ uses the same local continuation of $P_c$ on the nonreal line one, and the $j\ge3$ tail is normally convergent there. Apply (3) to the $j=1$ terms. Oddness of $\phi$ and skewness of $H$ make the two conjugate coefficients equal. Therefore
$$
                \phi(a(c))H_{n,y(c),d(c)}=0 \quad(c\in C)                 \tag{6}
$$
as functions on the positive axis, by Mellin uniqueness.

For each allowed old generator class $y$ and each $d\in(\mathbf Z/q^h)^\times$, every angle of $A$ occurs with $(y,d)$. Indeed at the two split components prescribe $(x,d/x)$; the angle is the class of $x^2/d$, and squaring is onto the odd group $A$. Prescribe the old generator by the Chinese remainder theorem, and use that $K$ has class number one. Thus when $\phi\ne0$, (6) gives $H_{n,y,d}=0$ for all pairs. This also removes every $j\ge2$ term of (4), since the same kernels evaluated at $(y^j,d^j)$ occur there. Hence $B_n=0$. Induction proves that all the kernels, at every $n$, are zero.

For any $l,j$ the separate inverted expansion now gives $O\Theta_{y^j}(z,l^jz)=0$ identically. This individual cusp form before applying $O$ is at a finite level prime to $q$. The two old degeneracies at $q$ show that $O$ is injective on this spherical subspace over $\mathbf C$: the matrix of $U_q$ is $\bigl(\begin{smallmatrix}T_q&1\\-q\langle q\rangle&0\end{smallmatrix}\bigr)$; on the first summand the equation forces $T_q=2$ and $q\langle q\rangle=1$, impossible on a nonzero vector. The two maps are independent by the characteristic-zero newform decomposition. Consequently every individual theta contribution vanishes. That would give $v_\beta(Q_n)=0$ for all $n$ and all split exterior primes, contrary to the [nonzero exterior valuations of original products](../notes/2026-12-12-the-typical-logarithmic-height-and-simultaneously-primitive-exterior-valuations-of-the-original-angular-product.md). This rules out every nonzero $\phi$ and proves (1).

The finite local filling in (6) is essential. A test depending only on the average in an angle fibre can lose every odd profile. The branch jumps of the distinct ray-class prime series retain the individual conjugate pairs. Passing the resulting full-rank integer vectors through their multiplicative class map still permits the index to contain the study prime.
