# A simultaneous sign test for every cubic inertia prime of the original two-division field

**Status: proved.** Session Astra-serre-272e3495-20261206; 2026-12-10 UTC. These are necessary tests on the same original curve and attained layer. They do not bound the varying fields or the least principal prime absolutely.

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and $P=p^h,\ p>37,\ p=2\bmod3$ an attained nonsplit-normalizer layer. Suppose its actual quadratic quotient is $K=\mathbf Q(\sqrt{J-1728})$ and $v_2(J)=v_3(J)=0$. Fix the original Cartan embedding, its norm-one ratio $\nu=\lambda_h/\bar\lambda_h$ and arithmetic Artin convention as in [the one-prime retraction](R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md). Write $\tau:G_K\to\mu_3$ for one of the two orientations of the action of $G_K$ on $E[2]$, and set

$$
 \Sigma=\{q\ge5:v_q(J)>0,\;3\nmid v_q(J)\},\qquad
 U=\ker\bigl(N:(\mathcal O_K/P)^\times\longrightarrow(\mathbf Z/P)^\times\bigr),
 \qquad m=(p+1)p^{h-1}.

$$
Here $U$ means the norm-one subgroup of $(\mathcal O_K/P)^\times$; it is cyclic of order $m$. There is no restriction on the number of primes in $\Sigma$, on the ordinary class number or on the set of true poles.

## 1. An exact signed sum for virtual units

Choose a finite set $X$ of places of $K$ disjoint from $p,\Sigma$, where $\nu$ is unramified and $\tau$ is trivial on the whole decomposition group. Write $r_w=\nu(\mathrm{Frob}_w)$. The following choices use the original curve:

- Include the two places above two. The possible $r_w$ are the ratios of the roots of $T^2+T+2$, and conjugate places must have inverse values.
- If $J=2\bmod3$, one can also include the two places above three, with ratios from $T^2+2T+3$. In this case the good two-division Frobenius is the identity.
- One may include every true pole of $J$. Here $r_w=1$: the local Tate line over $K_w$ is stable and a nonsplit Cartan multiplication preserving a primitive rational line is scalar modulo $P$. Indeed a primitive vector corresponds to a unit in the unramified quadratic algebra, so multiplication sending it to a rational multiple is scalar. The Tate action on $E[2]$ has order at most two on the entire decomposition group and becomes trivial on $G_K$.

Use the finite group

$$
 V_X=\{[\alpha]\in K^\times/K^{\times m}:
                   v_w(\alpha)=0\bmod m\ \text{for every }w\notin X\}.

$$
Finiteness follows from the virtual-unit sequence, or by sending an ideal outside $X$ with $m$-th power $(\alpha)$ to its class in the $X$-ideal class group; the kernel lies in the finitely generated $X$-units modulo $m$-th powers. By multiplying a representative by an $m$-th power using weak approximation, take it to be a unit at every place over $\Sigma$ and $p$. Define

$$
 t_q(\alpha)=\prod_{w\mid q}\tau_w(\alpha)\in\mu_3,\qquad
 b(\alpha)=\frac{\alpha}{\bar\alpha}\pmod P\;
                \prod_{w\in X} r_w^{-v_w(\alpha)}\ \in U .            \tag{1}

$$
The first definition uses local arithmetic reciprocity on units. The product at a split $q$ uses its two conjugate places and the same fixed global orientation. All the maps are independent of allowed representative: $m$ kills $U,\mu_3$, and a ratio between two representatives which are units at $p$ is an $m$-th power of a $p$-unit. Thus these are homomorphisms on $V_X$. Their required identities are

$$
 \boxed{\quad \prod_{q\in\Sigma}t_q=1,\qquad
          b=\prod_{q\in\Sigma}t_q^{\,s_q}
       \quad\text{for one common vector }(s_q)\in\{1,-1\}^{\Sigma}.\quad} \tag{2}

$$
In particular $b$ takes values in $\mu_3$ at the entire attained layer. The $s_q$ in this formula are the true local inertia comparisons, not separately selected phases for individual ideal classes.

Indeed $\tau$ has no inertia away from $\Sigma$ and is trivial on every specified decomposition group in $X$. At other primes outside $\Sigma$ the valuations of $\alpha$ are multiples of $m$, which kills every unramified value. Global reciprocity for this original two-division cubic gives the first equality. At $q\in\Sigma,\ q\ne p$, the inertia of $\nu$ is $\tau^{s_q}$ for a unique sign $s_q$, with the same sign on the two places if split. At $p$, its local character on units is $(\alpha/\bar\alpha)^{-1}$ times $\tau_p(\alpha)^{s_p}$ if $p\in\Sigma$, and just $(\alpha/\bar\alpha)^{-1}$ otherwise. These assertions include the full-depth Lubin–Tate correction with the same two-division cubic at the coefficient prime, by §§1–2 of the one-prime retraction proof. The local statements in those sections hold for each $q$ regardless of the number of active primes. At all remaining primes $\nu$ is unramified; $U$ has exponent $m$, so its contributions outside $X$ are one. Global reciprocity gives precisely the second equality in (2).

Fix a primitive cube root and use additive notation for $\mathrm{Hom}(V_X,\mu_3)$. The sum of the columns $t_q$ is zero, so its signed sums are exactly its subset sums: if $I$ denotes the indices with sign $-1$, then $\sum s_qt_q=-2\sum_{q\in I}t_q=\sum_{q\in I}t_q$. This is a stronger condition than membership in their linear span. For example, when there are three columns with rank two, their subset sums are precisely

$$
                     0,\quad \pm t_1,\quad\pm t_2,\quad\pm t_3 .

$$
The remaining two vectors in their nine-element span fail the necessary test. This describes the exact constraint supplied by (2), without asserting that arbitrary abstract matrices occur for elliptic curves.

Whenever the columns have rank $|\Sigma|-1$, their only linear relation is their displayed total sum. Thus $b=1$ forces every true $s_q$ to have the same value. In this case $\nu\tau^{-s_q}$ is unramified everywhere off $p$, and its $p$-unit character is precisely the Hilbert–90 ratio. Likewise $\lambda_h^2\tau^{-s_q}$ has the square principal-ideal formula (1) of the one-prime retraction. The full ordinary ring-class retraction and the bound $P<4\cdot 2^{r_2/2}$ from that proof follow for these inputs with arbitrary $\Sigma$. Conversely equality of the actual signs gives $b=1$ on every $V_X$. For a nonzero admissible $b$ there is precisely one subset giving it in this rank case: differences of distinct indicator vectors can only be the constant vectors $1,-1$, and this only identifies the empty subset with the full subset. Thus such $b$ fixes each sign and hence both directed conductors in (5) of the prior note.

If the ratios $r_w$ are read only as unordered pairs of Frobenius roots, each choice must be made once for the whole test, with conjugate places paired. The original representation supplies one consistent set of choices for every row. If *all* candidate choices fail (2), there is no original layer. To conclude equality of the true signs from candidate data alone, every surviving choice must satisfy the rank condition and $b=1$. A surviving choice alone is no existence criterion for a torsion representation. For $X$ empty and $3\parallel p+1$, a smaller ordinary-class version uses $m=3$, $(\alpha)=\mathfrak a^3$, and projects the ratio to the unique $C_3$-factor of $U$ by its projection that is the identity on $\mu_3$. This version is a test on $\operatorname{Cl}(K)[3]$, since $\mathcal O_K^\times=\{\pm1\}$. The marked version (1) remains defined if that class-group factor is trivial and if $J$ is integral.

## 2. A principal prime with a nontrivial original two-division Frobenius

Here the hypotheses can be relaxed to **every** original $p>37$ with $K=\mathbf Q(\sqrt{J-1728})$ and $v_2J=0$; three need not be a unit and $p$ need not be two modulo three. Let $\ell\ge5$ be a rational prime splitting as $\mathfrak l\bar{\mathfrak l}$ with $\mathfrak l=(\alpha)$ principal, unramified in the two-division field, and with a nonidentity three-cycle on $E[2]$ at $\ell$. It is automatically different from $p$, which is inert in $K$. Put $t=\operatorname{Tr}_{K/\mathbf Q}\alpha$. There is a good quadratic twist at $\ell$: a true pole has two-division decomposition of order at most two, and at a potentially good $\ell\ge5$ all order-three inertia and all order-four inertia are visible on $E[2]$. The remaining inertia is scalar. Let $a$ be the trace of either good quadratic twist, defined up to sign. A three-cycle has trace one in $\mathbf F_2$, so $a$ is odd. Then

$$
  P\ \text{divides one of}\quad
       a-t,\ a+t,\ a^2+at+t^2-3\ell,\ a^2-at+t^2-3\ell ,
        \qquad P<9\ell.                                                \tag{3}

$$
All four integers in (3) are nonzero. In particular, the least such principal split prime bounds the original level linearly, independently of how many positive cubic inertia primes or true poles there are.

For the relaxed hypotheses $\lambda_h^6$ is unramified away from $p$ and has principal-ideal character $\alpha^6$ at $p$. At two this follows from the ordinary good twist. At every odd place other than $p$, including three, restrict the finite potentially good geometric inertia to the cyclic Cartan subgroup on $G_K$. Individual automorphisms have orders dividing four or six, also in characteristic three. Any order-four element gives a transposition on the prime-to-three $T_2$ as in the one-prime proof, so it cannot belong to $G_K$. This leaves orders dividing six. True pole inertia is scalar. At $p$, $K$ is unramified and has the original two-division sign, so the parity of $v_p(J-1728)$ forces $\delta_p$ even. R2118 and [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) give a Teichmüller correction of order dividing six. Hence the sixth-power ideal formula holds at full depth for these relaxed hypotheses.

Let $\pi,\bar\pi$ be the roots of $X^2-aX+\ell$. The same original eigenvalue gives $\pi^6=\alpha^6\bmod P$, with either choice of root as needed. Repeated residual roots cause no loss of depth here: use the integral matrix lemma in [R2118, proof of (3)](R2118-full-depth-inertia-and-principal-ideals.md) to choose a characteristic-zero root congruent to the actual Cartan coordinate modulo $P$. Equivalently one can take the original Cartan coordinate itself in the following trace identities, since it and its conjugate have product $\ell$ and sum $a\bmod P$. Thus that coordinate is $\pm\zeta^j\alpha\bmod P$, where $\zeta$ is a primitive cube root in the unramified quadratic coefficient ring.

For $j=0$ the trace gives $P\mid a\pm t$. A split prime generator is nonreal, and $t^2-4\ell$ is its field discriminant times a square. Two splits in $K$ by R20, so $t$ is even: if $t$ were odd then $t^2-4\ell=5\bmod8$ would have odd square multiplier and an inert fundamental discriminant at two. Therefore $a\pm t\ne0$. For $p=1\bmod3$ the rational cube roots are fixed by the coefficient involution; preservation of the norm $\ell$ itself rules out $j\ne0$. For $p=2\bmod3$ the involution exchanges $\zeta,\zeta^{-1}$. The two expressions $\zeta\alpha+\zeta^{-1}\bar\alpha,\ \zeta^{-1}\alpha+\zeta\bar\alpha$ have sum $-t$ and product $t^2-3\ell$. Taking the trace of the congruence gives the last two possibilities in (3). Their common quadratic discriminant is $-3(t^2-4\ell)$, a nonsquare since $K\ne\mathbf Q(\sqrt{-3})$ by splitting of two. Hence neither vanishes. The strict estimates $|a|,|t|<2\sqrt\ell$ give $|a\pm t|<4\sqrt\ell$ and $-3\ell\le a^2\pm at+t^2-3\ell<9\ell$, proving (3).

This principal prime is guaranteed to exist whenever $\mathbf Q(E[2])/K$ ramifies somewhere; in particular it exists whenever $\Sigma\ne\varnothing$ under the unit hypotheses in §1. In that case the cyclic extension of degree three is disjoint over $K$ from the Hilbert class field. Chebotarev gives degree-one $K$-primes with trivial Hilbert-class Frobenius and nontrivial two-division Frobenius, avoiding the finite ramified set. These give exactly the prescribed principal primes. When the two-division cubic is everywhere unramified, it lies in the Hilbert class field and no such principal prime exists.

For clarity, the formal $p=1\bmod3$ estimates below have no surviving original input with this principal-prime witness. For such an actual layer the original two-division cubic over $K$ is everywhere unramified. At an odd place $q\ne p$, an element of order three in geometric inertia acts with determinant one and lies in $G_K$, because a three-cycle has positive sign. But its original $p$-adic image would lie in the determinant-one nonsplit Cartan, whose order $(p+1)p^{h-1}$ is prime to three. Hence there is no such element. At two the ordinary good twist makes the entire two-division decomposition group trivial after restricting to $K$. At $p$, the same sign-field condition makes $\delta_p$ even. Potential supersingularity and $p=1\bmod3$ exclude a good reduction with $j=0$, so the possible even defects are $\delta_p=0,6$; the resulting scalar quadratic inertia is trivial on $E[2]$. True poles likewise have no two-division cubic inertia. Thus the cubic lies in the ordinary Hilbert class field, and every principal unramified prime has trivial cubic Frobenius. Consequently the nonvacuous principal-prime bound (3) treats $p=2\bmod3$. The conditional $p=1\bmod3$ algebraic inequalities are not counted as additional coverage.

Finally $\ell,t,a$ can be kept fixed across every exceptional prime of the curve with this same sign field. If $D_3(x,\ell)=x^3-3\ell x$, the product of all their attained powers divides

$$
       \big|D_3(a,\ell)^2-D_3(t,\ell)^2\big|\ \le 4\ell^3 ;

$$
here one takes one attained power per distinct prime. The identity follows by multiplying the four factors of (3), and the size bound is the Hasse bound after cubing both conjugate pairs. For $p=1\bmod3$ alone their product divides $|a^2-t^2|\le4\ell$. This uses the original two-division Frobenius to force a mismatch even when the split prime is principal. The earlier bound R2118 (3) uses two primes in a common nonprincipal class and depends on the quadratic discriminant. The result here gives a pointwise test at any eligible $\ell$; it supplies no absolute upper bound for the least eligible prime as the original fields vary.
