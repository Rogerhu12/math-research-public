# R2851 — Forward angles on genuine native rows separated by the reverse power residue of the same prime direction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-forward-angles-on-genuine-native-rows-separated-by-the-reverse-power-residue-of-the-same-prime-direction.md)。以下保留全部证明正文。

# Forward angles on genuine native rows separated by the reverse power residue of the same prime direction

Let $K=\mathbf Q(\sqrt{-3})$, let $q=\pi\bar\pi$ be strong with $\pi\equiv1\bmod720$, and put $\gamma_q=\pi/\bar\pi$. Fix an odd prime $t>5$ dividing $q-1$. Let $A$ be any odd quotient of $(\mathcal O_K/\pi^b)^\times/\operatorname{red}(\mu_6)$, and take any exact layer $k\ge1$ of the original products $G_n$ for $E_{225}$. For each split exterior $l\ne q$ orient one prime by a generator $\beta$ and put $\gamma_l=\beta/\bar\beta$ and $a_l=[\gamma_l]\in A$. Partition these $l$ into three sets:
$$
 \begin{array}{ll}
 S_0:& l\equiv1\bmod t,\quad \gamma_q\bmod\beta\text{ is a }t\text{th power},\\
 S_1:& l\equiv1\bmod t,\quad \gamma_q\bmod\beta\text{ is not a }t\text{th power},\\
 S_*:& l\not\equiv1\bmod t .
 \end{array}
$$
The reverse power test is orientation-independent. Write $D_i(x)=\sum_{l\in S_i}v_\beta(x)[a_l]$ in the free odd lattice $L_A=\mathbf Z[A]/([1],[a]+[a^{-1}])$.

**Theorem.** For every $M_0$ the genuine rows $(D_0,D_1,D_*)(G_{q^km})$, $(m,q)=1$, $m>M_0$, have rational span $L_A^3\otimes\mathbf Q$. Every nonzero real linear functional on the three lattices has divergent positive and negative $1/m$-weighted mass on the exact layer. The nonnegative integer combinations of the tail rows therefore form their entire generated group.

There is also a finite-characteristic conclusion about individual factors in these same products. Fix an old generator type $y$ whose first-power column is active, and an allowed unit norm class modulo $q^h$ for any $h\ge\max(k+1,b)$. For each prescribed $a\in A$ and each of the three sets above, a positive density of exterior primes of this old type and norm class have $a_l=a$, belong to that set, and occur as the last direction (ordered by first possible index) of an actual $G_n$, $v_q(n)=k$. Their valuation in this product is the same nonzero integer $d_y=4E_{c_y,y}(u_y)$ from the [exact-layer elimination](../notes/2026-12-12-eliminating-exterior-prime-directions-by-genuine-multiples-up-to-a-set-smaller-than-every-logarithmic-density-bound.md), where $E_{c_y,y}(u_y)\ne0$. In particular for the order-$t$ quotient and $t\nmid d_y$, the marked last factor takes every forward residue in each reverse class. If the complete native logarithm vanishes, removing that one factor gives the actual opposite residue on the product of the earlier physical directions.

## The two reciprocity characters

Put $L=K(\mu_t)$ and let $R/K$ be the ray class field of modulus $720q^h$, increasing $h$ later when needed. Then $R\cap L=K$, since $L/K$ is totally ramified at the primes above $t$ and $R$ is unramified there. The angular class $a_l$, old type and norm are read on the $K$-abelian extension $R$. In contrast, the reverse symbol for the primes splitting in $L$ is read on $T=L(\gamma_q^{1/t})$. The order of $T/L$ is $t$, since the valuation of $\gamma_q$ at each prime of $L$ above $\pi$ is one. The Galois action of $\Delta=\operatorname{Gal}(L/K)$ on $\operatorname{Gal}(T/L)$ is cyclotomic, since $\gamma_q\in K$. On $\operatorname{Gal}(RL/L)$ this action is trivial, since $RL/K$ is abelian. Thus $RL\cap T=L$. The composite $RT$ is Galois over $\mathbf Q$, since conjugation on $K$ sends $\gamma_q$ to its inverse.

For each old generator class and specified norm $d\bmod q^h$ there is a ray class with any desired angle. Specify the two split components as $(x,d/x)$, whose angle is the class of $x^2/d$, use surjectivity of squaring on $A$, and prescribe the old type independently. Given this ray class, one may prescribe splitting in $L$ and either zero or nonzero Kummer Frobenius in $T/L$. One may instead prescribe any nonidentity restriction to $L/K$, in which case the reverse test is omitted. These are positive-density conditions by Chebotarev over $K$ and the degree-one prime theorem. In the two split cases, with a choice of a prime of $L$ over the exterior prime of $K$, even the particular reverse exponent can be prescribed. Changing the $\mu_t$ marking scales that exponent by a unit. Passing to zero versus nonzero removes this choice. The forward symbol comes from the actual residue of $\beta/\bar\beta$ at $\pi$, while the reverse symbol tests $\pi/\bar\pi$ at that same $\beta$.

For the last-direction assertion take the intersection of each positive-density condition with the removable directions of the cited elimination. The first possible index in this old type is $c_yl$, linear in $l$. The number of nonremovable indices up to $X$ is $O_{q,k}(X/\log^2 X)$, so the density is preserved. There is at least one first-power active type: any nonzero summand of an exterior valuation has an old power $y^j$ with a nonzero first-power column at that type. The exact-layer construction supplies the claimed valuation and strict bound for the other indices. The statement about removal follows by taking the actual local class of the quotient $G_n/\gamma_l^{d_y}$.

## Mellin separation by nonabelian Frobenius classes

We need the following extension of [ray-class prime separation](../notes/2026-12-12-full-rational-rank-of-the-native-prime-angle-counts-on-every-odd-local-quotient.md). For a finite Galois extension of $\mathbf Q$ with group $J$, let $P_C(u)$ sum $l^{-u}$ over the unramified rational primes in a conjugacy class $C$, ignoring any further finite list. Let $J_C(u)$ be entire functions. If
$$
                        \sum_C J_C(u)P_C(u)+H(u)
$$
continues to an entire function, with $H$ holomorphic for $\Re u>1/2$ and locally single-valued holomorphic through all nonreal boundary points, then all $J_C$ vanish.

Indeed expand the class function $C\mapsto J_C(u)$ in the irreducible characters of $J$ with entire coefficients $b_\rho(u)$. The corresponding prime series equals $\log L(u,\rho)$ plus a single-valued holomorphic term for $\Re u>1/2$. The quadratic Euler term which occurs at the boundary is a character combination of prime series at $2u$, since $g\mapsto\operatorname{Tr}\rho(g^2)$ is a class function. These continue locally across nonreal points of $\Re(2u)=1$. The terms of order at least three converge normally there. The facts used about the Artin functions follow from Brauer induction and the primitive Hecke functional equations: each completed function is a quotient of products of finite-order Hecke completions, is meromorphic, has Hadamard factors of order at most one, and has neither zeros nor poles on $\Re u=1$ away from $1$. Finite Euler factors do not affect the open right half-plane. This argument allows poles of Artin functions inside the critical strip.

At a nonreal zero or pole $\rho_0$ with $\Re\rho_0\ge1/2$, continuation around a small circle forces $\sum_\rho b_\rho(v)\operatorname{ord}_{\rho_0}\Lambda(u,\rho)=0$ for all $v$, by the identity theorem applied to the jump. The unitary functional equation reflects each individual completed divisor by $\rho_0\mapsto1-\bar\rho_0$, so the relation holds at every nonreal point. Freeze $v$. The corresponding combination of completed logarithmic derivatives is rational up to a constant, by Hadamard and the finiteness of the remaining real divisor. Subtract the conductor terms and archimedean gamma logarithmic derivatives to obtain the combination $D(u)$ of ordinary Euler logarithmic derivatives. The difference $D(u+2)-D(u)$ is rational: each real gamma factor is $\Gamma_{\mathbf R}(u)$ or $\Gamma_{\mathbf R}(u+1)$, whose logarithmic derivative has rational difference under translation by two. The Euler series decays exponentially on the positive real axis, so this difference vanishes. Periodicity and the same decay give $D=0$. Its coefficient at each unramified rational prime is $-\log(l)J_C(v)$; Chebotarev proves the assertion.

## Returning the two directions to the same original rows

For three real odd functions $\phi_i$ suppose the exterior functional with coefficients $z_l=\phi_i(a_l)$ for $l\in S_i$ kills the exact native layer, with at least one $\phi_i$ nonzero. Put $F=\sum_n\sum_l z_lv_\beta(Q_n)X^n$. The genuine two differences give $P_qW_{q,k}F=0$ in the notation of [the exact-shell theorem](../notes/2026-12-12-every-exact-native-shell-has-divergent-positive-and-negative-prime-angle-readings-at-the-harmonic-weight.md). Its cusp expansion after inversion at zero is
$$
  0=\sum_{n\ge1}e^{-\alpha nY}B_n(Y),\qquad
  B_n(Y)=\sum_{l,j\ge1}z_ll^{-j}H_{n,y_l^j,d_l^j}(Y/l^j),
$$
for the same finite cusp kernels, with $d_l=l\bmod q^h$ and sufficiently large $h$. Here the sum uses one orientation at each split $l$. Conjugating the orientation negates the kernel and the odd value together. Once all earlier $B_i$ vanish, $B_n$ is exponentially decreasing at infinity and rapidly decreasing at zero. Its Mellin transform is entire. At $1-u$ the first-prime-power terms have coefficients
$$
                       \phi_i(a_l)\mathcal MH_{n,y_l,d_l}(1-u).
$$
These are class functions on $\operatorname{Gal}(RT/\mathbf Q)$: they are zero for inert primes in $K$, the reverse zero flag is invariant under changing the prime of $L$, and changing the prime of $K$ negates both factors. For the higher powers the weight stays $\phi_i(a_l)$ and the kernel uses $y_l^j,d_l^j$. Their transform is holomorphic for $\Re u>1/2$ and continues locally through the nonreal boundary, by the same $j=2$ and normally convergent $j\ge3$ argument. A finite exceptional prime, including $l=t$ if split, contributes a normally convergent sum for $\Re u>0$; it need not have an unramified Frobenius.

The class separation just proved forces each first-power coefficient to be zero. Choose a nonzero $\phi_i$ and one angle on which it is nonzero. Every pair $(y,d)$ is attained in this very set $S_i$ with that angle, by the two-character disjointness. Mellin uniqueness gives $H_{n,y,d}=0$ for all pairs. This removes the higher powers and exceptional primes also. Induction on $n$ now gives all the kernels zero. As in the exact-shell theorem this would kill every exterior valuation on every actual $G_{q^km}$, contradicting the last-direction construction. Thus the three-component rows have full rational span. The harmonic signed-measure argument on prime-valuation cylinders applies unchanged to these bounded real weights, proving both divergences and the positive-combination assertion.

For instance suppose $A$ has order $t$ and the actual native local class is always trivial. Intersect the lattice of genuine three-component rows with each separate component. Each of the three intersections has finite index in its copy of $L_A$ and maps trivially to $A$, so each index is a multiple of $t$. Their direct sum has index divisible by $t^3$ in $L_A^3$. The combined native lattice can itself have only a single imposed index-$t$ condition, through the sum of the three local readings. Full real span and independence of the elementary reciprocal characters do not remove that condition.
