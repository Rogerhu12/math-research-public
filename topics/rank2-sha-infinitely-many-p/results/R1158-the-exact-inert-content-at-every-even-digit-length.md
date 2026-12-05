# R1158 — Exact inert content of the theta Toda polynomials at every even digit length

Fix one of the three actual sections of [R307](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) on $E:y^2=x^3+17$. Absorb the factor $7$ into $U=\sigma^{34}f(x)$, so $A_N=\sigma^{-34N}\det(U^{(i+j)})_{0\le i,j<N}$ is the integral polynomial of [R1149](R1149-short-integral-moments-and-exact-toda-for-the-original-entire-theta.md). Fix a good inert prime $q>17$, and write $s(i)$ for the sum of the base-$q$ digits of $i$ and $b_N=v_q(\operatorname{cont}A_N)$, with $b_0=0$. Then
$
 b_N\ \ge\ \frac{N(N-1)}{q^2-1}-\frac{\sum_{i<N}s(i)}{q-1}.
 \tag{1}
$
For every $a\ge1$, at $N=q^{2a}$ there is equality and
$
 \boxed{b_N=N\left(\frac{N-1}{q^2-1}-a\right),\qquad
  q^{-b_N}A_N(x)\equiv \xi_{q,N} f(x)^N\pmod q.} \tag{2}
$
Here $\xi_{q,N}\in\mathbf F_q^\times$ is common to the three sources. The case $a=1$ has $b_N=0$ and recovers the first complete size of [R1151](R1151-the-inert-smith-layers-and-actual-central-minors-of-theta-toda.md). The proofs use no assumption on the primary group.

## Evaluation at all good finite fibers

Choose a geometric point of the special fiber outside $O$ and the zero divisor of the integral section. Its order $n$ is prime to $q$: each such point is defined over a finite field, and a supersingular elliptic curve has no nonidentity geometric $q$-torsion. Lift it through the finite étale $n$-torsion to an algebraic torsion point $P$. Then $f(P)$ is a unit and $x(P)$ is integral. In the complex uniformization choose a lift $z_P$, so $nz_P$ is a period. Put $D=34n^2$ and
$
 V(z)=e^{-34\eta(nz_P)z}U(z_P+nz)/U(z_P).
$
The quotient $V/\sigma^D$ is elliptic. Its residual multiplier at a period $\ell$ is $\exp(34(\eta(\ell)nz_P-\eta(nz_P)\ell))=1$ by Legendre's relation; the even powers remove the signs. Thus $V$ represents $[n]^*t_P^*U$ in $\mathcal O(D[O])$, normalized by $V(0)=1$. Its rational representative is algebraic from its algebraic divisor and Laurent leading coefficient one. Over a finite extension containing the torsion data, the identification of the two line bundles extends up to vertical scaling on the good integral model, since a vertical divisor is a multiple of the irreducible special fiber. The pulled-back integral section has nonzero special value at $O$. Hence the normalization with Laurent leading coefficient one fixes that scaling to a unit. In the Weierstrass basis,
$
 V=\sigma^D\sum_{\substack{2b+3e\le D\\ e=0,1}}c_{be}x^b y^e,
 \qquad v_q(c_{be})\ge0.
$
The integrality also follows by successively removing the distinct pole orders in this unit-leading basis. Binomial triangular translation of derivatives under the exponential gauge gives
$
 n^{N(N-1)} A_N(x(P))= f(P)^N\det\big(V^{(i+j)}(0)\big)_{i,j<N}. \tag{3}
$

## The two critical mixed terms

Write $h=q+1$ and $c=[z^h]\log(\sigma/z)$ on $E$. By [R301](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md), (5), and the $q$-unit change from $b=1$, one has $v_q(qc)=0$. On the radius $q^{-1/(2q)}$, $z^2x$ and $z^3y$ have Gauss norm at most one, by R301(10) and $(z^3 y)^2=(z^2x)^3+17z^6$. R301(14) bounds $\exp(D(\log(\sigma/z)-cz^h))$ by one there. The integral Weierstrass expansion consequently gives $V=e^{Dc z^h}G$ with $G(0)=1$ and $G$ bounded by one on that disc.

Remove $e^{Dc z^h}$ and $e^{Dc w^h}$ from the bivariate kernel $V(z+w)$. Both have constant one, so these operations preserve the initial square Taylor coefficient determinants by triangular row and column transformations. The remaining kernel is
$
 \exp\big(\kappa(z^q w+zw^q)\big)H(z,w),\quad
 \kappa=hDc,\quad v_q(\kappa)=-1 ,
$
where $H(0,0)=1$ and
$
 v_q([z^i w^j]H)\ge-\left\lfloor (i+j)/(2q)\right\rfloor .
 \tag{4}
$
Indeed, the other mixed binomial coefficients in $(z+w)^h$ are divisible by $q$. The corresponding exponential is bounded on the same bidisc, since the valuations of its exponent terms there are at least $h/(2q)>1/(q-1)$. The factor $G(z+w)$ is bounded there as well. All coefficients in the torsion construction are unramified at $q$: $P$ comes from the unramified prime-to-$q$ torsion, and the rational representative with prescribed divisor and leading coefficient is defined over that field. This justifies the integral floor in (4).

## The complete digit pairing

Choose $v_q(\rho)=r=q/(q^2-1)$, $\pi^{q-1}=q$, and $\delta^2=\pi$. Scale $z,w$ by $\rho$, then divide coefficient $(i,j)$ by $\delta^{s(i)+s(j)}$. The digit inequality $s(i+i')\le s(i)+s(i')$ shows that products of integral normalized arrays remain integral, with terms involving a positive-valuation entry still of positive valuation. Every nonconstant term of $H$ is strictly positive in this normalization. Indeed, if $m=i+j$,
$
 rm-\frac{s(i)+s(j)}{2(q-1)}
 =\frac{m}{2(q+1)}+\frac{v_q(i!)+v_q(j!)}2.
$
When $0<m<2q$, (4) suffices directly. For $m\ge2q$ put $b=\lfloor m/q\rfloor\ge2$. Then $v_q(i!)+v_q(j!)\ge b-1>m/(q(q+1))$, yielding strict positivity after subtracting $\lfloor m/(2q)\rfloor$. Thus $H$ leaves the reduced normalized kernel unchanged.

In the pure kernel, a coefficient with $i=qu+v,\ j=u+qv$, where $u,v\ge0$, is $(\kappa\rho^h)^{u+v}/(u!v!)$ before digit division. The pair is unique if it exists, and unrepresented terms vanish. Its normalized valuation equals
$
 \frac{2s(u)+2s(v)-s(i)-s(j)}{2(q-1)}\ge0.
$
Equality holds precisely when both additions have no carry. At $N=q^k$, identify each input and output index with the monomial of its $k$ digits in variables $X_e,Y_e$, $0\le e<k$, in the algebras truncated by $X_e^q=Y_e^q=0$. Let $\lambda=\kappa\rho^h/\pi$. Wilson's factorial recursion gives $t!/q^{v_q(t!)}\equiv(-1)^{v_q(t!)}\prod_e t_e!$ for the digits $t_e$ of $t$, by successively removing the multiples of $q$. Writing
$
 \xi_e=\bar\lambda^{q^e}(-1)^{(q^e-1)/(q-1)},\qquad
 {\cal E}(Z)=\sum_{j<q}Z^j/j!,
$
the reduced coefficient array is exactly that of
$
 \prod_{e=0}^{k-2}{\cal E}(\xi_e X_{e+1}Y_e)\,{\cal E}(\xi_e X_eY_{e+1}).
 \tag{5}
$
The truncations enforce both no-carry tests, and $u,v$ have no top digit whenever $i,j<N$. Grouping the factors containing a given $X_i$ changes (5) to $\prod_i {\cal E}(X_i(BY)_i)$, where $B$ is symmetric tridiagonal with zero diagonal and off-diagonal entries $\xi_e$. This uses the binomial formula in degrees less than $q$, with all higher powers of $X_i$ zero. For $k=2a$,
$
 \det B=(-1)^a(\xi_0\xi_2\cdots\xi_{k-2})^2\ne0.
$
The substitution $Y\mapsto BY$ therefore gives an automorphism of the truncated polynomial algebra by Frobenius. Before this substitution, $\prod_i{\cal E}(X_iY_i)$ has an invertible diagonal coefficient matrix. This proves invertibility of the full normalized matrix at $N=q^{2a}$ and integrality of every initial square at all sizes.

## Exact content and reduction

The unscaled coefficient $[z^i w^j]V(z+w)$ is $V^{(i+j)}(0)/(i!j!)$. Undoing the scalings and using (3) gives the bound (1) at every chosen fiber, with equality at even digit lengths, because
$
 2\sum_{i<N}v_q(i!)-rN(N-1)+\frac{\sum_{i<N}s(i)}{q-1}
 =\frac{N(N-1)}{q^2-1}-\frac{\sum_{i<N}s(i)}{q-1}.
$
These residue $x(P)$ omit only finitely many points of $\overline{\mathbf F}_q$. A primitive polynomial has nonzero reduction at some such point. Hence the same bound and equalities hold for the whole polynomial content. At $N=q^{2a}$, $\sum_{i<N}s(i)=a(q-1)N$.

To determine the dependence of the reduced determinant on $P$, each surviving permutation term in (5) has $\sum(u+v)=N(N-1)/(q+1)$, from $i+j=(q+1)(u+v)$. Its dependence on the factor $n^2$ of $\kappa$ is therefore $n^{2N(N-1)/(q+1)}$. All other scaling and factorial units in undoing the normalization are independent of $P$ and of the choice of source. The denominator $n^{N(N-1)}$ in (3) leaves a power of exponent $-(q-1)N(N-1)/(q+1)$, a multiple of $q-1$ since $q+1\mid N-1$. This power of $n$ reduces to one. The quotient at each chosen fiber thus has one common nonzero residual value after division by $f(P)^N$; the dense fiber identity proves the polynomial congruence in (2). Its scalar belongs to $\mathbf F_q^\times$ because both polynomials do.

## Simultaneous behavior at finitely many good inert primes

For any fixed finite set of such $q$, a single unbounded sequence of $N$ satisfies
$
 \frac{v_q(\operatorname{cont}A_N)}{N^2}\ \longrightarrow\ \frac1{q^2-1}
 \quad\text{at each }q\text{ in the set}.
$
The integral Toda recurrence makes $b_{j+1}+b_{j-1}\ge2b_j$ because integral differentiation preserves content and contents multiply. Thus its slopes are nondecreasing and nonnegative, since $b_0=b_1=0$ here. The explicit neighboring $q^{2a}$ values bound these slopes near $q^{2a}$ by $O_q(q^{2a})$, using, for example, the next two anchors for a bound on the right. Hence $N/q^{2a}\to1$ gives the stated asymptotic. Simultaneous Dirichlet approximation supplies unbounded integers $t$ for which $t/\log(q^2)$ tends to an integer modulo one for all $q$ in the finite set. Take $N=\lfloor e^t\rfloor$. This homogeneous approximation does not impose any additional restriction at 2. The theorem leaves open the contribution of moving primes to a global content estimate.
