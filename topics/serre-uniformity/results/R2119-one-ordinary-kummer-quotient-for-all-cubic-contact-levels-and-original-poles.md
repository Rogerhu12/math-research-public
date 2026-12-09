# R2119：变化二分域上同时容纳全部原三次接触层与极点的普通 Kummer 商

**状态：已证明的真实类群约束及明确的条件排除。** 会话 Astra-serre-272e3495-20261206。$N$ 只选同一原曲线已经达到的、且自己的 $p$ 满足 $v_pJ>0,\ 3\nmid v_pJ$ 的异常整层；它不是未经检验的全部异常素数积。$F,L$ 可随原点任意变化，不假类数与 $p$ 互素。以下构造一个指定底域 $B=L(\mu_N,2^{1/N})$ 上的普通未歧商，并证明它在全部真实极点及全部选定系数素数处完全分裂。没有假定 $h(B)$ 有统一上界。纯 $F=\mathbf Q(\sqrt[3]p)$ 及固定去 $p$ 导子的旧有界范围不重计。

## An ordinary class quotient from the original Legendre parameters over its moving two-division field

Let $E/\mathbf Q$ be non-CM with $J=j(E)$. Let $N=\prod_{p\in\mathcal P}p^{a_p}$ be a nonempty product of distinct attained nonsplit-normalizer prime powers, $p>37$. In this result we select the primes with

$$
                  v_pJ>0,\qquad 3\nmid v_pJ.                         \tag{1}

$$
Let $F=\mathbf Q(x_1)$ be the cubic field of one of the nonzero two-torsion abscissas and $L=\mathbf Q(E[2])$. Condition (1) forces cubic inertia on the two-division module, so $F$ has degree three. Equivalently, equation (3) below gives $v_p(w_i-1)=v_pJ/3\notin\mathbf Z$, excluding a rational two-torsion abscissa. There is no prescribed quadratic sign, discriminant, class number or conductor. By the [actual cubic contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md), (1) implies $p=2\bmod3$ and $\lfloor v_pJ/3\rfloor\ge a_p$. The nondivisibility by 3 in (1) is essential to this cited estimate. The assertions also apply when the displayed contact lower bound and $p=2\bmod3$ are independently known with $v_pJ/3>a_p+1/(p-1)$.

As in the [marked-pole theorem](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md), put

$$
  w_i=-\frac{(x_j-x_k)^2}{(x_i-x_j)(x_i-x_k)},\qquad
  w=w_1,\qquad
  t_p=\max\{0\le t\le a_p:w\in F^{\times p^t}\},
  \qquad M=\prod_{p\in\mathcal P}p^{a_p-t_p}.

$$
The three $w_i$ have product one. With $\lambda=(x_2-x_1)/(x_3-x_1)$, their pair ratios, after permutation, are signed cubes of $\lambda$ and $1-\lambda$. Define

$$
 B=L(\mu_N,2^{1/N}),\qquad X=B(w_1^{1/N},w_2^{1/N},w_3^{1/N}).

$$
Then $X/B$ is everywhere unramified and

$$
                         \operatorname{Gal}(X/B)\simeq
                          (\mathbf Z/M\mathbf Z)^2.                    \tag{2}

$$
Every prime of $B$ above $2,3$, each selected coefficient prime, and every actual denominator prime of $J$ splits completely. In particular (2) is a quotient of the ordinary ideal class group of $B$ modulo all these prime classes simultaneously. Each nontrivial residual Kummer radical has the standard permutation representation with its constant line removed, and the translation group has the dual action twisted by the cyclotomic character. A single rational radical suffices independent of $E$, all denominator primes, and the number or sizes of the selected layers.

Here are three ways to use the order in (2).

* If $v_2J<8$, then $M=N$, with no class-group or regulator assumption. Thus a computation giving $N^2\nmid h(B)$ excludes these simultaneous levels already at the level of the ordinary class number.
* Write $D=\operatorname{den}J>0$. The order of the diagonal tuple $2$ in $\prod_{q\mid D}\mathbf Q_q^\times/\mathbf Q_q^{\times N}$ divides $M$. Thus a true pole where $2$ is not a $p$-th power pays the full $p^{a_p}$ in each factor of (2). Different witnesses may be used for different selected primes.
* There is an alternative over the small cubic field. Suppose that $2$ has a single place in $F$ or $v_2J>8$, so the three marks are ordinary units at 2. For one selected $p$, put $a=a_p$. Let $p^c$ be the order in $\mathrm{Cl}(F)$ of the ideal obtained by dividing the finite valuations of $w$ by $p^a$. Define the nonnegative integer $e\le a$ by

$$
 p^e=\exp\ker\!\left(\mathcal O_F^\times/\mathcal O_F^{\times p^a}
      \longrightarrow \prod_{v\mid p}F_v^\times/F_v^{\times p^a}\right).

$$
Then $a-t_p\le c+e$. In particular if $p\nmid h(F)$ and the displayed unit map is injective modulo $p$, both $\lambda$ and $1-\lambda$ are $p^a$-th powers in the original $L$. Every actual pole then has $2\in\mathbf Q_q^{\times p^a}$. An explicit counterexample to the last local assertion at even one pole excludes that original layer under the two small-field conditions.

## 1. Local powers at every place required to split

The identities

$$
  (w_i-1)^3=(J/256) w_i,\qquad
  1/w_i\in
  \left\{-\frac{\lambda}{(1-\lambda)^2},
  \lambda(1-\lambda),-\frac{1-\lambda}{\lambda^2}\right\}
                                                                    \tag{3}

$$
are identities in the original splitting field. At $p\in\mathcal P$ the monic polynomial for $w_i$ reduces to $(X-1)^3$. Hence all $w_i$ are principal units at every place of $L$ over $p$, with $v_p(w_i-1)=v_pJ/3\ge a_p+1/3$ in the normalization $v_p(p)=1$. The logarithm and exponential converge inversely at valuation greater than $1/(p-1)$, also after dividing the logarithm by $p^{a_p}$. Every other factor of $N$ acts invertibly on principal units. The three marks are therefore $N$-th powers already over these completions of $L$.

At every true pole the complete local Tate calculation gives $J\in\mathbf Q_q^{\times N}$, $q\notin 6N$. We use precisely the existing [all-pole power theorem, §1, equation (6)](R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md). After a permutation of the original two-torsion labels, $\lambda$ lies in the maximal ideal of $L_v$, for $v\mid q$. The Legendre formula gives

$$
    J\lambda^2/256=\frac{(1-\lambda+\lambda^2)^3}{(1-\lambda)^2}
                         \in 1+\mathfrak m_v.

$$
The right side and $1-\lambda$ are $N$-th powers by Hensel. As $N$ is odd, in $L_v^\times/L_v^{\times N}$ one has

$$
              [\lambda]=[16],\qquad [1-\lambda]=1,\qquad
             \{[w_i]\}=\{[16]^{-1},[16]^{-1},[16]^2\}.             \tag{4}

$$
This calculation includes a ramified two-division field at the pole. The degree of $L_v/\mathbf Q_q$ divides six, so extension is injective on these local classes by the norm. Four and two are units modulo $N$; consequently each class in the multiset (4) has the same order as 2 in the rational local quotient. After adjoining $2^{1/N}$ all disappear at once.

At a dyadic place of $L$ its absolute ramification degree divides six and its residue degree is $1,2,3$ or 6. Every local unit is an $N$-th power, since none of the primes $p>37$ divides $2^6-1$, and Hensel applies. The valuation of 2 generates the valuation quotient modulo $N$, so $2^{1/N}$ makes all three marks local $N$-th powers. At a triadic place the marks are units, since 3 is not an original pole. Here $3^6-1=2^3\cdot7\cdot13$, so all are local powers even before base change. At any other finite place not over the previously treated primes each $w_i$ is a unit by (3) and the integrality of $J$. Adjoining roots of units of degree invertible in the residue field gives an unramified extension after base change. Finally $B$ is totally imaginary. This proves the local and splitting assertions.

For $v_2J<8$, (3) and the Legendre formula force a labeling with $v_2\lambda=(8-v_2J)/2>0$ and $v_2(1-\lambda)=0$. Indeed unless one of $\lambda,1-\lambda$ or its inverse has positive valuation, both are units and $v_2J\ge8$. Since $v_2J\ge0$ and the ramification degree of $L_v$ is at most six, at least one of the $w_i$ has a nonzero integral valuation of absolute value at most 24. It cannot be a $p$-th power for any selected $p$, and conjugacy gives $t_p=0$. For (4), a class represented by a global $p^{t_p}$-th power has local order dividing $p^{a_p-t_p}$. Applying this to each $p$ proves the second consequence.

## 2. Global independence after absorbing the dyadic radical

Put $C=L(\mu_N)$ and fix one $p\mid N$. For $z\in L^\times$, if $z\notin L^{\times p}$ its $p$-th roots do not lie in $C$. Indeed $X^p-z$ is irreducible. One direct proof is to take the norm of a root over its field: if its degree were $d<p$, $z^d\in L^{\times p}$, a contradiction. The field obtained by adjoining that root alone has degree $p$ and is not normal: a normal such field would contain $\mu_p$, while $1<[L(\mu_p):L]\mid p-1$, since $[L:\mathbf Q]\le6<p-1$. The extension $C/L$ is abelian. This proves injectivity $L^\times/L^{\times p}\hookrightarrow C^\times/C^{\times p}$ without assuming $[C:L]$ prime to $p$. In particular the class of 2 remains nonzero, since its dyadic valuations in $L$ divide six. Over $C$ the extension by $2^{1/N}$ is cyclic of degree $N$: the class of 2 has full order $N$ by the preceding test at every $p\mid N$ and the presence of $\mu_N$. Its unique degree-$p$ subextension is $C(2^{1/p})$. The kernel on residual $p$-Kummer classes after passing from $C$ to $B$ is exactly the span of the class of 2.

For $t=t_p<a_p$, write $w_i=v_i^{p^t}$ with the conjugates $v_i\in L$ of a $p^t$-th root in $F$. This choice has no ambiguity in $L$, since $\mu_p\not\subset L$. The $v_i$ have product one and at least one is not a $p$-th power in $L$: otherwise that class is a power already in its corresponding cubic field by restriction and norm, as $[L:F]\le2$. The permutation representation on three symbols modulo its constant line maps onto the span of the three classes. It is irreducible for $S_3$ in characteristic $p>3$, or for $C_3$ over $\mathbf F_p$ since $p=2\bmod3$; these are the two possibilities for irreducible cubic $F$. Thus the span has dimension two and meets the trivial span of 2 in zero. One may use the natural action of $\operatorname{Gal}(L/\mathbf Q)$ here before passing to $C$; no choices of lifts across the cyclotomic part are needed. The injection just proved preserves this linear independence. Both independent classes therefore remain independent in $B^\times/B^{\times p}$.

Over $B$ the $p^{a_p}$-th roots of the $w_i$ generate the same field as the $p^{a_p-t}$-th roots of the $v_i$, because $\mu_{p^{a_p}}\subset B$. Only two $v_i$ are needed. The translation group embeds in $(\mathbf Z/p^{a_p-t})^2$ using the two radicals. Its image modulo $p$ is full by the independence of the two residual Kummer classes. A submodule with full reduction is the whole group, by Nakayama. For $t=a_p$ the translation group at $p$ is trivial. The translation groups for different coefficient primes have coprime orders, proving (2). Global class field theory now supplies the stated split ordinary quotient. This is a quotient of a particular prescribed base, without any bound for the class number of that base.

## 3. What can be tested in the cubic field

In the ordinary dyadic case of the third consequence one has $(w)=\mathfrak b^{p^a}$ in $F$. If $p^c$ is the order of $[\mathfrak b]$, choose $\beta$ with $(\beta)=\mathfrak b^{p^c}$. Then

$$
                   w=u\,\beta^{p^{a-c}},\qquad u\in\mathcal O_F^\times .

$$
At every place over $p$, $u$ is locally a $p^{a-c}$-th power by (1) and §1. Multiplying its class by $p^c$ puts $u^{p^c}$ in the kernel at exponent $p^a$. Thus $u^{p^{c+e}}\in\mathcal O_F^{\times p^a}$. If $c+e<a$, the torsion of $\mathcal O_F^\times$ has order prime to $p$, so $u\in\mathcal O_F^{\times p^{a-c-e}}$. Consequently $w\in F^{\times p^{a-c-e}}$; the inequality claimed also holds when $c+e\ge a$. If the local unit map is injective modulo $p$ then it is injective modulo every $p^a$: at each completion $F_v$, $\mu_p$ is absent because $[F_v:\mathbf Q_p]\le3$; extract one power and induct. This proves the quantitative small-field alternative. From $w\in F^{\times p^u}$ the pair ratios in (3) give both $\lambda$ and $1-\lambda$ in $L^{\times p^u}$, since $p>3$. Conversely if both powers exist all the $w_i$ are powers in $L$ by (3), and norm down to $F$ proves the same there.

There is also a finite test for the first layer at a rational prime $\ell=2p+1$, when this number is prime. Suppose $\ell$ splits completely in $L$ and is inert in the actual quadratic Cartan field $K_p$. It cannot be a pole: at a pole the exterior Frobenius gives $\ell\equiv-1\bmod p$ by the same Tate calculation, whereas $\ell=1\bmod p$. For nonpole $\ell>3$ both $\lambda$ and $1-\lambda$ are units. If $t_p>0$, their reductions would both be nonzero $p$-th powers in $\mathbf F_{2p+1}$, hence in $\{1,-1\}$. No two such elements sum to one for $\ell>3$. Thus $t_p=0$. In the ordinary dyadic case with $p\nmid h(F)$ and injective unit map modulo $p$, these data exclude the isolated original coefficient prime. More generally if $\ell=dp+1$ is prime, use the finite test $1\notin \mu_d+\mu_d$ in $\mathbf F_\ell$ with the same hypotheses. No existence of a prime in these particular linear forms or with those Frobenius classes is presumed.

The [ordinary pole class for the quadratic field](R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md) already proved the local power of $J$. The [small cubic marked ideal](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md) already gave its class order and a standard module in the class group of $L$ when that order has a $p$-part. The quotient (2) is obtained even when that ideal is principal, uses the genuine $p$-power radicals of the two-division marks, and splits at all original poles even if the local class of 2 has exact maximal order. The own-prime local condition, not a claim that an arbitrary normalized cubic element is locally a power, is needed to get an ordinary quotient. The proof works for moving $F$, with arbitrarily many ramified primes. It gives no unconditional upper bound on the class number or the local unit defect as $F$ varies.