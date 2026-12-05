# R1150 — Exact ordinary content of every complete theta Toda polynomial

Research date 2026-12-06.

On $E:y^2=x^3+17$ use the Abel parameter $z$ with $dx/dz=2y$ and $\sigma'(0)=1$. Let $S_\ast$ be one of the three sections in [R307, (3)](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Set $d=34$ and include the scalar $7$ from the integral recurrence in the notation $U=7S_\ast=\sigma^d f(x)$. The corresponding integral Toda polynomial is
$$
 A_N(x)=\sigma(z)^{-dN}\det\!\left(U^{(i+j)}(z)\right)_{0\le i,j<N}
 \in\mathbf Z[x],\qquad A_0=1.
$$
The original section has first term $7z^6$ in this normalization, and the two references have constant $7$. For every ordinary prime $q>17$ and every $N\ge1$,
$$
 \boxed{\displaystyle v_q(\operatorname{cont} A_N)
             =2\sum_{i=0}^{N-1}v_q(i!).} \tag{1}
$$
Here $\operatorname{cont}$ denotes the positive gcd of all polynomial coefficients. A specialized coefficient, including the physical leading coefficient at the origin, can have additional valuation.

## 1. The ordinary coordinate and the CM pullback

Work over the completion of the maximal unramified extension at $q$, with residue field $k=\overline{\mathbf F}_q$. The ordinary coordinates of [R308](R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md) identify $\widehat E$ with $\widehat{\mathbf G}_m$. Write $w=1+t$ in the latter. The period is a unit, so differentiation in $z$ is a fixed unit times $\delta=w\,d/dt$. The three sections have integral expansions in $t$. The reference $H_3=\sigma^{34}P_3(x)$ has constant $1$, and $P_3(x(t))$ has pole of order $34$ with a unit leading coefficient. Therefore $\sigma^{34}$ is $t^{34}$ times an integral unit. The specified $34$-th root is integral as well, since $34$ is a $q$-unit and its constant slope is a unit. In particular the reductions of the powers of $\sigma$ used below are nonzero Laurent series.

Fix $a\ge1$ and put $n=q^a$. Choose a CM element $\alpha$ generating the $a$-th power of the étale prime above $q$, so that $\operatorname{N}(\alpha)=n$ and $\alpha$ is a $q$-adic unit. The reduction $V$ of $[\alpha]$ is an étale isogeny of degree $n$. Over $k$ its kernel $H$ is cyclic of order $n$. On the multiplicative formal group $[\alpha]$ sends $w$ to $w^\alpha$, using the ordinary embedding $\alpha\in\mathbf Z_q^\times$.

The function
$$
 R(z)=\frac{U(\alpha z)}{\sigma(z)^{dn}} \tag{2}
$$
is rational on $E$ over the CM field. Indeed, the sigma transformation gives a doubly periodic quotient $\sigma(\alpha z)^d/\sigma(z)^{dn}$. Its signs disappear because $d$ is even. For this equianharmonic lattice $\eta(\lambda)$ is a fixed constant times $\bar\lambda$: the real-linear quasi-period homomorphism has this form by equivariance under a sixth root of unity. The complex exponential multipliers therefore cancel using $\alpha\bar\alpha=n$. The resulting elliptic function is defined over the CM field by its Laurent expansion. Multiplication by $f(x(\alpha z))$ gives (2).

This rational identity specializes with a unit scalar. More explicitly, let $\mathcal E$ be the good integral model and $\mathcal L=\mathcal O(d[O])$. The isomorphism $[\alpha]^*\mathcal L\simeq\mathcal O(dn[O])$ on the generic fiber extends up to a scalar: a rational isomorphism of these bundles, regular and invertible on the generic fiber, can have vertical divisor only a multiple of the single reduced special fiber of the regular model. The source section $s$, described by the rational function $f$ in $\mathcal L$, is integral and has a unit first coefficient in a local frame at $O$. The isogeny $[\alpha]$ is étale there. Thus the pullback of $s$ in an integral frame has the same vanishing order and a unit first coefficient in both fibers. In (2) the coefficient of $z^{\operatorname{ord}_O(U)-dn}$ is also a unit, by the chosen rigidification and unit slope of $\alpha$. Comparing the two local frames forces the scalar adjustment to have valuation zero. In particular the nonzero reduced rational function, again denoted by $R$, satisfies
$$
 \operatorname{div}(R)=V^*(\operatorname{div}(s_0))-dn[O], \tag{3}
$$
where $s_0$ is the reduced section and its divisor is its effective zero divisor as a section.

## 2. All multiplicative characters occur

The connected kernel $G$ of $q^a$-Frobenius on $E_k$ is isomorphic to $\mu_n$. The Cartier divisor $n[P]$ is invariant under translation by $G$ because it is the pullback of $[F^a(P)]$ under relative Frobenius $F^a$. Put
$$
 r_h(P)=R(P+h)/R(P)\qquad(h\in H).
$$
Equation (3) gives $\operatorname{div}(r_h)=dn([O]-[-h])$. For the universal $G$-point $\epsilon$, the ratio $r_h(P+\epsilon)/r_h(P)$ is therefore a global invertible function on $E_k\times G$. This uses invariance of both Cartier divisors on the product, including its nilpotents. The only such functions come from $G$, since $E_k$ is proper and geometrically connected and global functions commute with scalar extension over $k$. The cocycle identity now makes this function a character $\chi_h\in X^*(G)=\mathbf Z/n$. The equality
$$
 r_{h+h'}(P)=r_h(P+h')r_{h'}(P)
$$
shows that $h\mapsto\chi_h$ is a homomorphism. If $\chi_h=0$, then $r_h$ belongs to $k(E)^G=k(E)^n$, the function field of the Frobenius quotient, as $k$ is perfect. The divisor of an $n$-th root is $d([O]-[-h])$, which is principal. The identification $\operatorname{Pic}^0(E)\simeq E$ implies $dh=0$. Since $(d,q)=1$, this forces $h=0$. Hence all $n$ characters occur as some $\chi_h$.

A $\mu_n$-comodule is graded by $\mathbf Z/n$ also in characteristic $q$: its coaction expands uniquely in the basis $1,u,\ldots,u^{n-1}$ of $k[u]/(u^n-1)$. Translation by $h$ commutes with $G$ and preserves the character support of a rational function. Multiplication by $r_h$ shifts that support by $\chi_h$. As $R(P+h)=r_h(P)R(P)$, the nonempty character support of $R$ is invariant under every translation in $\mathbf Z/n$. All its $n$ character components are nonzero.

The embedding of $k(E)$ into the Laurent field at $O$ is injective and equivariant for infinitesimal translation by $G$. In the multiplicative parameter the group acts by $w\mapsto wu$. Its weight-$j$ component has the unique form $w^j g_j(t^n)$, where $g_j$ is a Laurent series over $k$. Thus all $n$ such components of $R$ are nonzero locally. Reintroducing $\sigma^{dn}$ multiplies by a nonzero $n$-th power, and changing the coordinate by $w\mapsto w^\alpha$ permutes the characters since $\alpha$ is invertible modulo $n$. Equation (2) consequently proves that the reduction $\bar U$ of the **original** series has nonzero components
$$
 \bar U=\sum_{j=0}^{n-1}u_j,\qquad
 u_j=w^j g_j(t^n)\ne0\quad(0\le j<n). \tag{4}
$$

## 3. Principal Gram minors of multiplicative Hasse operators

We first recall the differential-field criterion used below. For a derivation $D$ of a field $K$ of arbitrary characteristic with constant field $C=\ker D$, the ordinary Wronskian of $v_0,\ldots,v_{r-1}$ is nonzero if and only if these functions are linearly independent over $C$. Dependence implies vanishing by differentiation. Conversely take $v_0\ne0$ and put $b_j=v_j/v_0$. The product rule gives an invertible triangular row transformation from $\big(D^i(v_0b_j)\big)$ to $\big(D^i b_j\big)$, with determinant factor $v_0^r$. Since $b_0=1$, vanishing gives a vanishing Wronskian on $Db_1,\ldots,Db_{r-1}$. Induction supplies constants $c_j$, not all zero, with $\sum_{j=1}^{r-1}c_j Db_j=0$. It follows that $\sum_{j=1}^{r-1}c_j b_j$ belongs to $C$, a nontrivial dependence among $1,b_1,\ldots,b_{r-1}$. The case of a zero input is immediate.

For any $u=\sum_{j<n}u_j$ satisfying (4), define
$$
 M_{ij}=\sum_{b=0}^{n-1}\binom bi\binom bj\,u_b.
$$
We claim that the leading $N$-square has nonzero determinant for every $0\le N\le n$, with the empty determinant equal to one. Use induction on $a$, starting with $n=1$. Write $N=qL+R_0$ with $0\le R_0<q$. If $b=\ell+qj$ with $0\le\ell<q$, Lucas's formula gives
$$
 \binom{b}{v+qc}=\binom{\ell}{v}\binom{j}{c}\quad\text{in }k
 \qquad(0\le v<q).
$$
At each $c<L$ the $q$ functions $\binom{\ell}{v}$ form a basis of all functions of the low digit $\ell$. Change to the indicator basis in rows and columns. The resulting first $qL$ vectors have $q$ separate Gram blocks, one for each $\ell$. For $0\le m\le n/q$ let $B_{\ell,m}$ be the square Gram matrix of the high factors $\binom{j}{c}$ for $0\le c<m$ using the weights $u_{\ell+qj}$. After division of all its entries by $w^\ell$, this is the same problem in the variable $t^q$ because
$$
 w^{-\ell}u_{\ell+qj}=(1+t^q)^j\,g_{\ell+qj}(t^n).
$$
All $n/q$ high components are nonzero, so each $\det B_{\ell,m}$ is nonzero by induction. This proves the claim if $R_0=0$.

For $R_0>0$ the remaining vectors have fixed high index $c=L$ and low factors $\binom{\ell}{v}$ for $v<R_0$. Eliminating the first $qL$ vectors leaves the Schur matrix
$$
 \left(\sum_{\ell=0}^{q-1}\binom{\ell}{v}\binom{\ell}{v'}\,z_\ell
 \right)_{0\le v,v'<R_0},
 \qquad z_\ell=\frac{\det B_{\ell,L+1}}{\det B_{\ell,L}}\ne0. \tag{5}
$$
Indeed at each $\ell$ the extra single high vector has residual self-pairing equal to the displayed determinant ratio. Since $\det B_{\ell,m}$ is $w^{\ell m}$ times a function of $t^q$, one has $\delta z_\ell=\ell z_\ell$. Put $g=\sum_\ell z_\ell$. The $R_0$ functions $g,\delta g,\ldots,\delta^{R_0-1}g$ are independent over $\ker\delta$: any dependence gives a polynomial of degree $<R_0$ over this field annihilating all $q$ distinct eigenvalues $\ell$ since the eigenfunctions $z_\ell$ are nonzero and in distinct eigenspaces. The differential-field criterion therefore gives $\det(\delta^{i+j}g)_{i,j<R_0}\ne0$. Changing both monomial bases in $\ell$ to the binomial bases is invertible because $R_0<q$. The latter Gram determinant is exactly (5), proving the claim for every $N$.

## 4. Recovery of the exact content

In characteristic zero replace powers $\delta^i$ by their monic falling factorials $(\delta)_{\underline i}$ in both rows and columns. The transformations are integral unit triangular. Dividing row and column $i$ by $i!$ produces
$$
 B_i=\frac{(\delta)_{\underline i}}{i!}=w^i\partial_t^{[i]}.
$$
These integral Hasse operators reduce modulo $q$. For $i<n$, $B_i$ acts on a weight $u_b=w^b g_b(t^n)$ by the scalar $\binom bi$ after reduction: expand the action $w\mapsto w(1+X)$ modulo $X^n$, on which $t^n$ is fixed. Consequently the reduction of $B_iB_j U$ is $M_{ij}$. Choose $n=q^a\ge N$. Sections 2 and 3 prove that the normalized determinant has nonzero reduction. Thus the valuation of the original determinant in the Gauss norm of the ordinary germ is exactly the right side of (1). The ordinary period changing $\delta$ to $d/dz$ is a unit.

Finally $\sigma^{dN}$ is a Laurent monomial times an integral unit. For a primitive polynomial over the ordinary valuation ring the evaluation at $x(t)$ has nonzero reduction, because the highest surviving power of $x(t)$ has a unique pole order. This identifies the germ valuation with $v_q(\operatorname{cont}A_N)$ and proves (1).

All ordinary coefficient-content factors of this complete determinant are accounted for. A further bound for the primitive polynomial's archimedean size, or for the actual evaluation at $O$ after division, requires additional input.
