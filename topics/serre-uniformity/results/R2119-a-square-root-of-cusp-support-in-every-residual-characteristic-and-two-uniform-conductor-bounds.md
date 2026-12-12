# Square-root cusp support in every admissible residual characteristic

**Theorem (proved).** Let $p$ be an odd prime. Work over an algebraically closed field $k$ of characteristic prime to $p(p-1)$, or of characteristic zero. Fix a primitive additive character $\psi:\mathbf F_p\to k^\times$, $A,B\in\mathbf F_p^\times$, $e=\pm1$, and set
$$
   g(y)=\psi(Ay+B/y)+e\psi(-Ay-B/y),\qquad
   S=\operatorname{sp}(g)
$$
on $\mathbf F_p^\times$, using multiplicative Fourier support. Then uniformly as $p$ grows,
$$
                    |SS|\gg p,\qquad |S|\gg\sqrt p .               \tag{1}
$$
In particular this replaces the cubic root by a square root in the [fixed residual cusp bound](R2119-a-cubic-root-of-residual-cusp-support-and-the-seven-thirds-window.md). Neither the prime factors of $p-1$ nor the order of the coefficient characteristic modulo $p$ is restricted.

## 1. Three pairs of products

Absorb $A$ into the additive character and put $d=B/A$, $q(y)=y+d/y$. Thus $g(y)=\psi(q(y))+e\psi(-q(y))$ with the new $\psi$. Use the four vertices
$$
 (\alpha_0,\alpha_1,\alpha_2,\alpha_3)=(0,1,2,3/2),\qquad
 (\beta_0,\beta_1,\beta_2,\beta_3)=(0,d,2d,0).
$$
For each consecutive pair $i,j=i+1$,
$$
                  (\alpha_j-\alpha_i)(\beta_j-\beta_i)=d.           \tag{2}
$$
For rows use all $t$ for which the four $t-\alpha_i$ are nonzero squares, and choose one root $r_i(t)$ of each. For columns use all $z$ for which $z^2-d,z^2-2d$ are nonzero squares, and choose $c_i(z)^2=z^2-\beta_i$ with $c_0=c_3=z$. Set $X_i=r_i(t)c_i(z)$ and $C(x)=\psi(x)+\psi(-x)$.

By (2) all arguments below are nonzero, and
$$
 q((r_i+r_j)(c_i\pm c_j))
     =(r_i+r_j)(c_i\pm c_j)+(r_i-r_j)(c_i\mp c_j)=2(X_i\pm X_j).
$$
Therefore the entrywise product
$$
 g((r_i+r_j)(c_i+c_j))\,g((r_i+r_j)(c_i-c_j))
                         = C(4X_i)+e C(4X_j)                      \tag{3}
$$
has matrix rank at most $|SS|$ over $k$. Indeed the two arguments share the same row factor, and expanding in multiplicative characters leaves only the row functions $\chi(r_i+r_j)$ for $\chi\in SS$. Combining the three consecutive edge matrices with coefficients $1,-e,1$ gives a matrix of rank at most $3|SS|$ with entries
$$
                     M(t,z)=C(4r_0(t)z)+e C(4r_3(t)z).
$$
Equality of the endpoint column parameters is essential here. The two endpoint row parameters are distinct even up to sign.

## 2. Isolating a pure additive rectangle

Use a nonzero $h\in\mathbf F_p$ for which the eight polynomials
$$
                   (z+mh)^2-b,\quad 0\le m\le3,\quad b=d,2d
$$
have pairwise disjoint roots over the algebraic closure. Only a bounded number of values are excluded since a coincidence for distinct $m$ prescribes $h$ after a choice of two square roots. The row set $T$ has size $p/16+O(\sqrt p)$ and the set $Z$ of columns that remain allowed on all four shifts has size $p/256+O(\sqrt p)$. Indeed, expand the products of the square indicators and discard the bounded number of zeros. Every nonempty product in the respective quadratic character sums is squarefree of bounded degree, so the classical Weil bound applies. This count takes place in the ordinary integers regardless of $k$.

Stack $M(t,z+mh)$ for the four $m$ on $Z$. The rank is at most $12|SS|$. For each row label $t$, the four rows separate the four frequencies $\lambda=\pm4r_0(t),\pm4r_3(t)$ by the Vandermonde determinant in the four distinct $\psi(\lambda h)$, with nonzero column multipliers $1,1,e,e$. Hence the row space contains the rows of
$$
                   (\psi(4r_0(t)z))_{t\in T,z\in Z}.               \tag{4}
$$

For clarity, any rectangle of the additive Fourier matrix with $u$ distinct rows and $v$ distinct columns has rank at least $uv/p$ over this field. Restrict to the $u$ rows and select a basis of $u$ columns, possible by invertibility of the whole Fourier matrix. Every additive translate of that basis is again a basis by diagonal row scaling. Its average intersection size with the prescribed $v$ columns is $uv/p$. Apply this to (4), whose frequencies are distinct because $r_0(t)^2=t$. This proves
$$
                   12|SS|\ge |T||Z|/p
$$
and hence (1). It also gives two characters in $S$ whose orders have least common multiple at least $p^{1-o(1)}$, since only $p^{1-\eta}\tau(p-1)=o(p)$ characters have order at most $p^{1-\eta}$ for fixed $\eta>0$.

## 3. Two uniform improvements for original curves

For an actual non-CM nonsplit-normalizer prime $p>37$ use the precise [angular second moment rows and stripped conductor $D$](R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md). For either applicable row, uniformly for every $\epsilon>0$ and all sufficiently large $p$,
$$
                         D\le p^{5/2-\epsilon}
                \quad\Longrightarrow\quad j(E)\in\mathbf Z .       \tag{5}
$$
Indeed the individual-block implication at a genuine pole used in §3 of the cubic-root proof forces at least $|S|-2$ failures for that fixed cusp and coefficient characteristic. The angular second moment allows at most $O_\kappa(p^\kappa(1+D/p^2))$ failures. Take $0<\kappa<\min(\epsilon,1/2)$.

In the two cases of the [binary standard representation theorem](R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation.md), the original cubic discriminant $C_0$ satisfies
$$
             C_0\gg_\epsilon p^{1/2-\epsilon},
           \qquad C_0\gg_{\epsilon,\mathrm{eff}} p^{1/4-\epsilon}.
                                                                    \tag{6}
$$
Here the two-division group is $S_3$ with imaginary quadratic subfield $F$, and either $2$ is unramified and inert in $F$ with unramified binary representation, or the binary inertia at $2$ has order two. For a pole, apply the same fixed-cusp argument for the even characters and the [dual large sieve](R2119-a-dual-large-sieve-for-the-binary-rankin-moment-and-a-near-linear-density-one-bound.md). One may assume $C_0\le p^{2/3}$. The failure count is then both $\gg\sqrt p$ and $\ll_\kappa (pC_0)^\kappa C_0/L(1,\chi_F)^2$. Siegel's theorem and the elementary effective class number bound respectively give (6). Integral points already obey the stronger effective near-linear estimate there.

The proof works in each single residual embedding. The two large joint orders from (1) need not be realized by a single character, so this does not extend the maximal-order conclusion for a density-one set of primes to every prime.
