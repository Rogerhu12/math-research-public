# R2734 — A fixed Tate place detects whole principal series and primitive integral moments of elliptic units

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-tate-place-detects-whole-principal-series-and-primitive-integral-moments-of-elliptic-units.md)。以下保留全部证明正文。

# A fixed Tate place detects whole principal series and primitive integral moments of elliptic units

Use the fixed rank-three non-CM curve $E$ of R2730, the first Eroshkin specialization $t=-11$ in Dujella, Peral and Tadić. Choose a rational point $T$ of exact order three and let $g$ be the rational function with divisor $3[T]-3[-T]$ normalized by $g(O)=1$. Write $V=E[p]$, $G=\mathrm{GL}(V)$, and $U\subset K_p^\times/K_p^{\times p}$ for the space of actual classes of $g(v)$, $v\in V$, in the full division field $K_p$. For all large $p$ the Galois group is $G$. Write $U_k$ for scalar weight $k$, and $M_k$ for this weight in the permutation module $\mathbb F_p[V-\{0\}]$.

We prove the following three assertions.

1. For every sufficiently large prime $p\equiv2\bmod3$, $U_1=M_1$ has dimension $p+1$, with no localization hypothesis on the usual Selmer group. This includes every sufficiently large supersingular prime of this curve and a set of primes of natural density $1/2$.
2. At every sufficiently large prime $p$, all $U_{p-d}$ are full principal series simultaneously for the even integers $2\le d\le c\log p/\log\log p$, for an absolute sufficiently small $c>0$.
3. For each such $d$, putting $r=d-1$ gives a primitive integral class in $H^1(\mathbb Q,\operatorname{Sym}^r T_pE(1))$ by an explicit distribution relation. Their joint restriction over the full $p$-power torsion field has image the entire direct sum of the indicated integral lattices. Over that field the radical extensions are unramified outside $p$.

## The valuation on the fixed Tate curve

At $q=11$ the original equation in the cited specialization is $y^2=x^3+a x^2+b x$, with $a\equiv16\bmod11$ and $v_{11}(b)=3$. The latter follows directly from $b(t)=27648(t-2)^3t^3(t+1)^3(t^2+2)^2$ at $t=-11$. Thus the node is split and $v_{11}(\Delta)=6$ while $c_4$ is a unit. The Tate parameter $Q$ has valuation $n=6$. The identity component has residue group $\mathbb F_{11}^\times$ of order ten, and its formal subgroup has no three-torsion. Hence $T$ belongs to a component of order three. Replace $T$ by $-T$ if needed and choose its lift $t$ with $v_{11}(t)=n/3$. Then $t^3=Q$.

The Tate product $\theta(z)=(1-z)\prod_{i\ge1}(1-Q^iz)(1-Q^i/z)$ satisfies $\theta(Qz)=-z^{-1}\theta(z)$. By its divisor and functional equation, $g$ is the normalization at $z=1$ of
$$
 z^{-2}\left(\frac{\theta(z/t)}{\theta(zt)}\right)^3 .
$$
For $u=v_{11}(z)/n\in[0,1)$ away from $1/3,2/3$, evaluation of the convergent product gives
$$
 n^{-1}v_{11}(g(z))=
 \begin{cases}
 u&0\le u<1/3,\\
 1-2u&1/3<u<2/3,\\
 u-1&2/3<u<1.
 \end{cases}
$$
For example the numerator theta factor has normalized valuation $u-1/3$ below the first breakpoint and zero above it. The denominator factor has valuation zero below the second breakpoint and $2/3-u$ above it, by the functional equation. The normalization contributes $1$ to the displayed expression. These evaluations apply to all $p$-torsion for $p>3$, including the identity component.

The Tate representation defines a surjective linear functional $\lambda:V\to\mathbb F_p$ by $u=b/p$ with $0\le b<p$ representing $\lambda(v)$. In the full local division field at 11 the ramification index is $p$ for $p\nmid 6\cdot11$: $\mu_p$ is unramified and adjoining $Q^{1/p}$ has degree and ramification index $p$. Thus the integer-normalized valuation of $g(v)$ modulo $p$ is precisely
$$
 n b\bigl(1-3\,\mathbf1_{\{p/3<b<2p/3\}}\bigr).
$$
In particular this is a calculation in $K_p^\times/K_p^{\times p}$ itself.

## What the scalar projections detect

For any $v$ with $\lambda(v)=1$, the scalar $k$ idempotent gives the valuation
$$
 A_k=\frac{n}{p-1}\sum_{j=1}^{p-1}j^{1-k}
       \bigl(1-3\,\mathbf1_{\{p/3<j<2p/3\}}\bigr)\quad\text{in }\mathbb F_p.
$$
At $k=1$ the numerator divided by $n$ is zero for $p\equiv1\bmod3$, and $-2$ for $p\equiv2\bmod3$, by counting the middle interval. At $k=p-d$ with $2\le d<p-2$ even, the complete power sum of $j^d$ is zero. The remaining sum is
$$
 \sum_{p/3<j<2p/3}j^d=
 \begin{cases}
 2 B_{d+1}(1/3)/(d+1),&p\equiv1\bmod3,\\
 -2 B_{d+1}(1/3)/(d+1),&p\equiv2\bmod3
 \end{cases}\pmod p.
$$
Indeed apply the Bernoulli polynomial difference formula at the integer endpoints. When $p=3m+1$ these are $m+1,2m+1$ for the lower endpoint and one past the upper endpoint, respectively, and when $p=3m+2$ they are $m+1,2m+2$. The odd Bernoulli polynomial changes sign under $x\mapsto1-x$.

The displayed rational number is nonzero in characteristic zero. For $h=d+1\ge3$ odd the Fourier sine expansion at $1/3$ is a nonzero constant times $\sum_{j\ge1}\chi_{-3}(j)/j^h$, which is positive by pairing $3a+1$ with $3a+2$. Moreover $|B_h(1/3)|\le4h!/(2\pi)^h$, and its denominator divides $3^h(h+1)!$ by the Bernoulli polynomial formula and von Staudt–Clausen. Hence the absolute numerator is bounded by $\exp(2h\log h+O(h))$. Taking, for instance, $c=1/8$, none of these numerators or denominators nor $11^{d-1}-1$ is divisible by $p$ in the asserted range, for all sufficiently large $p$. We obtain a nonzero local valuation for each of the indicated weights.

## Why the whole principal series occurs

Recall from R2730 that for $1\le k\le p-2$
$$
 0\longrightarrow\operatorname{Sym}^{p-1-k}(V^*)
 \longrightarrow M_k\longrightarrow \operatorname{Sym}^k V\longrightarrow0
$$
is nonsplit with both ends irreducible. The left arrow is polynomial evaluation $h\mapsto\sum_v h(v)[v]$. Any nonzero proper quotient is therefore $\operatorname{Sym}^k V$. Suppose $U_k$ were this proper quotient at one of the detected odd weights. Its Kummer extension would give over $K_p$ an equivariant surjection with target $W=(\operatorname{Sym}^k V)^*(1)$. It descends to $H^1(\mathbb Q,W)$ since the central element $-I$ acts by $-1$ on $W$, annihilating all finite-group cohomology in inflation-restriction.

At 11, inertia acts on $V$ through the full unipotent subgroup determined by the Tate sequence. For $1\le k<p$, the inertia-fixed line in $\operatorname{Sym}^k V$ is the $k$th power of the cyclotomic line, and arithmetic Frobenius acts by $11^k$. In $W$ the fixed line is the twist of the $k$th power of the dual to the étale quotient, with Frobenius eigenvalue $11$. Consequently local duality and the local Euler characteristic give $H^1(\mathbb Q_{11},W)=0$ whenever $11^k\ne1$ and $11\ne1$ in $\mathbb F_p$. For $k=1$ this applies for all large $p$, and for $k=p-d$ it suffices that $11^{d-1}\ne1\bmod p$. Local triviality of the descended class makes all the corresponding Kummer radicals $p$th powers in the completion of $K_p$. The nonzero valuation contradicts this. Both principal-series assertions follow. The supersingular inclusion uses $a_p=0$ for $p\ge5$ supersingular and $3\mid\#E(\mathbb F_p)=p+1$; infinitude there is Elkies's theorem.

## Integral moments on the entire division tower

Fix one of the asserted even $d$ and put $r=d-1$. Let $V_m=E[p^m]$, $K_m=\mathbb Q(V_m)$, and $D_m=\operatorname{Sym}^r(V_m^*)$, taking duals over $\mathbb Z/p^m$. For $h\in D_m$ define
$$
 b_m(h)=\prod_{v\in V_m}g(v)^{h(v)}
       \quad\text{in }K_m^\times/K_m^{\times p^m}.
$$
This homomorphism is well-defined by arbitrary integer lifts of the exponents and is Galois-equivariant. The Kummer pairing therefore gives an equivariant homomorphism from $G_{K_m}$ to $D_m^*(1)=\operatorname{Sym}^r V_m(1)$, using $r!$ invertible. Its unique descent defines $x_m$ in global degree-one cohomology with these coefficients. Here the global image at every level contains $-I$ for every sufficiently large $p$ by the adelic open image theorem. The same element acts by $-1$ on the odd symmetric-power coefficient module.

Put $\epsilon_p=1$ for $p\equiv1\bmod3$ and $-1$ for $p\equiv2\bmod3$. The exact rational-function norm identity is
$$
 \prod_{[p]v=w}g(v)=g(w)^{\epsilon_p}.
$$
Indeed the divisor of the left side is $[p]_*(3[T]-3[-T])$, exactly the divisor on the right. At $w=O$ all nonzero factors cancel in pairs and $g(O)=1$. Under $V_{m+1}/p^mV_{m+1}\simeq V_m$ the map on points is $v\mapsto pv$. Thus evaluating a lifted polynomial $h'$ at $v$ modulo $p^m$ gives $h(pv)$. Grouping products by $pv$ proves
$$
 b_{m+1}(h')\bmod p^m=b_m(h)^{\epsilon_p}
 \quad\text{after extension to }K_{m+1}.
$$
Restriction to $G_{K_{m+1}}$ is injective on global cohomology in degree one for the coefficient module at level $m$, again by $-I$. Hence $\epsilon_p^m x_m$ form a compatible family and give an integral class $x_{p,r}\in H^1(\mathbb Q,\operatorname{Sym}^r T_pE(1))$. Equivalently one may use the standard inverse-limit description of continuous cohomology, with zero invariants.

At $m=1$ the map on radicals is exactly the left arrow into $U_{p-d}=M_{p-d}$. It is injective, so the residual class is nonzero. It stays nonzero on $G_{K_\infty}$, $K_\infty=\bigcup K_m$, by inflation-restriction for the division group, where $-I$ still annihilates cohomology. Its image there is stable under the full residual linear group and hence is the whole irreducible $\operatorname{Sym}^r V(1)$. For all indicated $r$ taken together, the residual image is the entire direct sum: the scalar characters $a^{r+2}$ are distinct, and the scalar idempotents separate the already surjective projections. Over $K_\infty$ the integral classes are homomorphisms, and their joint image is a closed $\mathbb Z_p$-submodule. Its reduction is onto, so Nakayama gives the entire integral direct sum. In particular every individual class is primitive.

For completeness these homomorphisms are unramified outside $p$ **over $K_\infty$**. At a potentially good place pass to a fixed extension of good reduction, where every $g(v)$ is a unit by R2730. At a potentially multiplicative place pass to a fixed split Tate extension. In each finite level, over a prime of residue characteristic different from $p$, the valuation of $g(v)$ depends only on the component $b$ in $V_m/C_m$, for $C_m=\mu_{p^m}$. If $T$ has nonzero component, the components of $\pm T$ of order three are disjoint from those of $p$-power torsion, and the theta product proves the assertion just as above. If $T$ has component zero, its Tate lift is a cube root of unity. At component zero the reductions of a nontrivial $p$-power root of unity and of $\pm T$ are distinct, also in residue characteristic three, so the valuations are zero; $g(O)=1$. Away from component zero the two theta factors have identical valuations and the normalization has valuation zero. In every fiber of $V_m\to V_m/C_m$, the polynomial $h$ is a polynomial of degree at most $r<p-1$ in the connected coordinate. The sum of $j^i$ over $\mathbb Z/p^m$ is zero modulo $p^m$ for $0\le i<p-1$. For $i=0$ this is counting, and otherwise multiplication by a unit with $a^i-1$ invertible proves it. Thus all valuations of $b_m(h)$ are divisible by $p^m$. Changing to the fixed extension used above does not affect this divisibility for sufficiently large $p$, since its degree is fixed. Kummer extensions of these virtual units over $K_m$ are unramified away from $p$ because $K_m$ contains $\mu_{p^m}$. The assertion follows upon base change to $K_\infty$.

The use of moments of norm-compatible elliptic units belongs to the established elliptic Soulé and Eisenstein constructions. The specific input here is the elementary valuation of the flex function on this fixed curve, the resulting full mod-$p$ principal series in explicit weights, and the simultaneous integral image obtained from that valuation. For $r=1$ the resulting coefficient is $T_pE(1)$. Removing this cyclotomic twist while preserving primitivity and controlling the strict part of the usual local conditions remains an additional problem.

## Sources

- A. Dujella, J. C. Peral and P. Tadić, *Elliptic curves with torsion group $\mathbb Z/6\mathbb Z$*, §§5.1–5.2. <https://arxiv.org/abs/1503.03667>
- G. Kings, *Eisenstein classes, elliptic Soulé elements and the $\ell$-adic elliptic polylogarithm*. <https://arxiv.org/abs/1304.7161>
- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*. <https://doi.org/10.1007/BF01405086>
- N. D. Elkies, *The existence of infinitely many supersingular primes for every elliptic curve over $\mathbb Q$*. <https://doi.org/10.1007/BF01388985>
- NIST Digital Library of Mathematical Functions, §24.8, Bernoulli polynomial Fourier expansions. <https://dlmf.nist.gov/24.8>
