# The factorization of a cubic $c_6$ at three and a fixed supersingular specialization

Let $E/\mathbf Q$ be non-CM, with reduced $J=j(E)=m/n$, $n>0$. Suppose that $c_6(E)\in\mathbf Q^{\times3}$. This property is independent of the rational differential and of quadratic twisting. If a prime $p>37$ is exceptional, denote its actual quadratic nonsplit-Cartan field by $K$.

1. The prime $3$ cannot be inert in $K$. If $m$ is a signed integral cube, $3$ must split in $K$. In particular, this gives surjectivity for every $p>37$ on the cubic-$c_6$ locus with inert $3$, and also for cube numerator and ramified $3$. These assertions include every denominator. For the fixed Gaussian congruence of R19 this excludes a cube $W$ in all three rows, including the row with right-hand side $8Z^p$.
2. Among rational primes, the set of $p$ exceptional for **some** non-CM $E/\mathbf Q$ on the cubic-$c_6$ locus has natural upper density zero. Both $K$ and the reduced numerator and denominator may vary with $p$. A finite set of non-CM elliptic curves over fields of degree at most two, described below, suffices for this assertion. This density statement leaves individual supersingular primes in that finite set of curves to be considered.
3. In the surviving cube-numerator case there is a separate residual weight-two eigensystem of exact level $24$. The auxiliary curve is given explicitly below. This statement concerns its own residual representation.

## The two coprime factors

The ratio $(J-1728)/J=c_6^2/c_4^3$ is a rational cube precisely when $c_6$ is a rational cube. Write the ratio as $(b/a)^3$, for nonzero coprime signed integers $a,b$, with $a^3\ne b^3$. Put
$$
 X=a-b,\qquad Q=a^2+ab+b^2,\qquad W=a+b,\qquad
 J=\frac{1728a^3}{XQ},\qquad 4Q-X^2=3W^2.
$$
Here $Q$ is positive and odd, $(a,XQ)=1$, and $(X,Q)=(X,3)$. If $3\mid X$ then $a,b$ are $3$-units and $v_3(Q)=1$, as seen by substituting $a=b+X$. By the actual Tate denominator theorem R2, $n=B^p$ with $(B,6p)=1$, and every prime $q\mid B$ satisfies $q\equiv\pm1\bmod p$. In particular
$$
 i=v_2(|XQ|)\in[0,6],\qquad j=v_3(|XQ|)\in\{0,2,3\},\qquad
 |XQ|=2^i3^j n.
$$
If $m$ is a cube then $i\in\{0,3,6\}$ and $j\in\{0,3\}$, by taking the two small valuations of $m=\operatorname{sgn}(X)\,1728a^3/(2^i3^j)$.

## Exclusion at $j=0$ and the actual Cartan field

For $j=0$, write $X=2^i u^p,\ Q=v^p$ with signed $u$, positive $v$, $(uv,6)=1$, and $|u|v=B$. If $n>1$, the following primitive equations all have $|uv|>1$:
$$
\begin{array}{c|c}
 i=0 & (-u^2)^p+4 v^p=3W^2\\
 i=1 & v^p+(-u^2)^p=3(W/2)^2\\
 i\ge2 & v^p+2^{2i-2}(-u^2)^p=3(W/2)^2 .
\end{array}
$$
For even $X$, $a,b$ are odd and $W$ is even. Common odd primes of $W$ with $X$ divide $2a$ and $2b$; those of $W$ with $Q$ divide $a^2$ and $b^2$. The variables in the two power slots are odd $3$-units. $W=0$ would give $a=-b=\pm1$, $n=1$. These checks give precisely the coprimality and nontriviality on which Bennett–Skinner Theorems 1.1 ($C=3$) and 1.2 ($(C,\alpha_0)=(3,2)$) apply. Hence no such nonintegral solution exists. For $n=1$ in this row, $Q=1$ forces $a=-b=\pm1$ among nonzero inputs, as follows from $4Q=(2a+b)^2+3b^2$. It gives $J=864$. Its complete exclusion for $p>37$ is the fixed trace certificate at $23$ in R2100: all four possible Cartan fields supported on $2,3$ are inert there, whereas the good model of this $J$ has $|a_{23}|=4$. In the cube-numerator case the entire integral boundary can also be checked without this certificate: both $J$ and $J-1728$ would be signed integral cubes and their difference is $12^3$, contrary to Fermat's theorem of exponent three.

Suppose $j=3$. Then $v_3(J)=0$. The model
$$
 y^2+xy=x^3-\frac{36x+1}{J-1728}
$$
has $j$-invariant $J$ and good reduction over $\mathbf Q_3$, since its discriminant is $J^2/(J-1728)^3$. Its reduction is ordinary (the only supersingular invariant in characteristic three is zero). Every curve of this $J$ is a quadratic twist of this model, so has the same projective representation. A Frobenius of the good model has nonzero integral trace of absolute value at most $3$, which stays nonzero modulo $p$. Inertia is projectively trivial and all elements of the non-Cartan coset have trace zero. Thus $3$ splits in $K$.

Suppose $j=2$. Now $v_3(J)=v_3(J-1728)=1$. For a local integral model $v_3(\Delta)=3v_3(c_4)-1$ is prime to three. Over an extension giving good reduction of ramification index $e$ one has $12\mid e\,v_3(\Delta)$; in particular the faithful finite inertia action on a good special fiber has order divisible by three. Indeed one may take the extension cut out by inertia on a prime-to-three Tate module over the maximal unramified extension, by the Néron–Ogg–Shafarevich criterion. Its quotient by the central automorphisms $\{\pm1\}$ still has order divisible by three. This projective action is detected on $E[p]$ since the geometric automorphism group in characteristic three has order at most $12$ and only $\pm1$ can act as projective scalars. For the latter assertion a finite geometric automorphism has determinant one, and a scalar modulo $p$ is then $\pm1$; reduction is faithful on this finite prime-to-$p$ group. On $E[2]$ the sign field is the square class of $J-1728$ (use $J-1728=c_6^2/\Delta$ and the discriminant of the 2-division cubic). This field is ramified at $3$ and hence gives an odd inertia permutation. The projective automorphism group for the supersingular curve in characteristic three is $S_3$, acting faithfully on the three nonzero $2$-torsion points; the kernel on the degree-two quotient is $\{\pm1\}$. Thus projective inertia here contains both a three-cycle and a transposition; it is noncyclic. If $K$ were unramified at $3$, the same group would lie in the cyclic projective Cartan on $E[p]$. Consequently $3$ ramifies in $K$. This proves assertion 1, without assuming a residue class for $p$. R19 gives $c_6=12^3W$ or $24^3 W$ and $K=\mathbf Q(i)$ for its remaining prime exponents. Its separate coefficient eight presents no primitivity issue in the factorization above.

## The residual conductor when the reduced numerator is a cube

In this case only $j=3$ remains. Write
$$
 X=2^i9u^p,\qquad Q=3v^p,\qquad (u,v)=1,\quad (uv,6)=1,\quad |u|v=B>1.
$$
If $i>0$ then
$$
 v^p+27\cdot2^{2i-2}(-u^2)^p=(W/2)^2 .
$$
The variables and coefficients are pairwise coprime in the strong sense of Bennett–Skinner §2: $W/2$ is an odd $3$-unit ($i\ge3$), and its other prime divisors are excluded from $uv$ by the preceding gcd checks. If $i=6$, the even coefficient has valuation $10$ and their case (v), Lemmas 2.1, 3.2–3.3, gives weight two level $6$. This space is zero. For $i=3$, case (iv) gives the exact level $24$. Choose the sign of $W/2$ as prescribed in §2 and take their displayed curve $E_2$.

If $i=0$, the primitive relation is
$$
 27(-u^2)^p+4v^p=W^2 .
$$
Here $W$ is an odd $3$-unit. Use case (iii), with even coefficient $4$ and its variable $v$. The possible levels are $12$ (if $v\equiv-1\bmod4$) and $24$ (if $v\equiv1\bmod4$). The first weight-two cusp space vanishes. In the latter case $v_2(ab)=1$: $Q=3v^p\equiv3\bmod4$, and exactly one of $a,b$ is even. Thus only $i=3$ and $i=0$ with $v_2(ab)=1$ survive, both with the true auxiliary system of level $24$. The level and weight include the characteristic-$p$ condition of Bennett–Skinner Lemma 3.3. No identification of that system with the original $E[p]$ is used.

## The rational primes supporting the entire cubic-$c_6$ locus

This part permits arbitrary $m$ and all $K$. The first section leaves only $j=2,3$. Set $D=2^i3^{j-1}$ and write $X=D u^p,\ Q=3v^p$ as above. All prime divisors of $uv$ are true poles of the original $J$; in particular $u,v\equiv\pm1\bmod p$. Raising to the $p$-th power preserves the sign and gives congruences modulo $p^2$. Replacing $(a,b)$ by $(-a,-b)$ when necessary gives
$$
 X\equiv D\bmod p^2,\qquad Q\equiv3\nu\bmod p^2,\qquad
 W^2\equiv 4\nu-D^2/3\bmod p^2,\qquad \nu\in\{\pm1\}.
$$
Take the following fixed algebraic numbers, with both choices of $w$:
$$
 w^2=4\nu-D^2/3,\qquad J_{D,\nu,w}=\frac{72(D+w)^3}{\nu D},\qquad
 0\le i\le6,\quad j=2,3.
$$
For all primes outside the finite set of divisors of the numerators of the nonzero radicands and $6D$, a solution of the congruence defines a degree-one place of $\mathbf Q(w)$ and a root in $\mathbf Z_p$ congruent to $W\bmod p^2$ by Hensel's lemma. The formula for $J$ then gives $J\equiv J_{D,\nu,w}\bmod p^2$ there. At an exceptional prime, the reduction of the original invariant at $p$ is supersingular by the original local nonsplit-Cartan theorem (R15). Therefore the reduction of the fixed invariant at this place is supersingular.

All the displayed invariants are non-CM. For $D=3,\nu=1$ they are $192,1536$, outside the list of rational singular moduli (alternatively $J=192$ and $1536$ have ordinary good reductions at suitable inert primes for each possible rational CM field). Otherwise $w$ is purely imaginary and nonzero. The imaginary part of $(D+w)^3$ is nonzero since $3D^2+w^2=8D^2/3+4\nu\ne0$. A singular modulus of degree two is real: its ring class group has order two, so inversion fixes each ideal class and complex conjugation fixes each value. This also excludes rational CM in the nonreal cases.

For each invariant take an elliptic curve over $\mathbf Q(w)$ with that invariant. Ignore its finitely many bad primes. By Serre's open-image theorem, for all sufficiently large auxiliary primes $\ell$ its mod-$\ell$ image is $\mathrm{GL}_2(\mathbf F_\ell)$. Of the matrices in this group an $O(1/\ell)$ proportion have trace zero, since the numerator is at most $\ell^3$ and the denominator is $(\ell^2-1)(\ell^2-\ell)$. Every supersingular degree-one prime of norm $p>3$ has integral trace zero. Chebotarev and then $\ell\to\infty$ give upper natural density zero among prime ideals; the number of rational primes so obtained is at most the number of such degree-one ideals. The union over the fixed finite list proves assertion 2. In fact, for its sole role in this density bound, an integral $J$ can equally be handled by the elementary finiteness $|a^3-b^3|\mid1728$ and $(a-b)Q=a^3-b^3$, followed by Serre's theorem on the non-CM members.

Bennett–Skinner, *Ternary Diophantine equations via Galois representations and modular forms*, Canadian J. Math. 56 (2004), Theorems 1.1–1.2 and Lemmas 2.1, 3.2–3.3, [published paper](https://doi.org/10.4153/CJM-2004-002-2). Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Inv. Math. 15 (1972), [original paper](https://doi.org/10.1007/BF01405086).
