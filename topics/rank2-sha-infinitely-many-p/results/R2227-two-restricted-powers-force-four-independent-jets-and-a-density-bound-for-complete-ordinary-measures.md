# R2227 — Two restricted powers force four independent jets and a density bound for complete ordinary measures

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-restricted-powers-force-four-independent-jets-and-a-density-bound-for-complete-ordinary-measures.md)。以下保留全部证明正文。

# Two restricted powers force four independent jets and a density bound for complete ordinary measures

Write $C$ for the degree-$90$ target in the physical additive coordinate of $E_1$. The [prime-indexed construction](../notes/2026-12-12-density-at-the-actual-study-primes-and-exact-local-double-zeros-in-an-order-one-perturbation.md) produces a nonzero entire error of order at most one while keeping both restricted powers and a full interpolation on the trivial tame progression. We show that no such error can preserve complete ordinary integral measures on more than half of the split primes, in a precise weighted sense. The proof uses the two different restricted powers together, including the inert one even though the measure condition concerns only split primes.

## Hypotheses and conclusion

Let $D(z)=\sum d_n z^n/n!$ be a nonzero entire function with rational $d_n$, invariant under sixth roots of unity, with $D(0)=0$. Suppose $d_n$ are integral outside a fixed finite set $S$ and the ordinary Taylor series has positive local radius at each prime of $S$. It suffices there that $|d_n|_q\le A_q^{n+1}$. At infinitely many split primes and infinitely many inert primes respectively suppose that
$$
 \begin{array}{lll}
 d_{p+n}=a_p d_{n+1}\pmod p, & a_p\ne0\pmod p, & n\ge 0,\\
 d_{p+n}=\gamma_p n d_{n-1}\pmod p, & \gamma_p\ne0\pmod p, & n\ge 0 ,
 \end{array}                                                       \tag{1}
$$
with zero on the right in the second line at $n=0$. In fact each fixed finite range of $n$ need only hold on arbitrarily large such primes in the respective sets. These are exactly the linear reductions for differences of sequences obeying the [two physical recurrences](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md), since $d_p=0$.

Let $\mathcal P$ be any set of good split primes outside $S$ for which there exists a local unit $\Omega_p\in\mathbf C_p^\times$ such that
$$
              D(\Omega_p\log(1+T))\in\mathcal O_{\mathbf C_p}[[T]].       \tag{2}
$$
Here the period convention is that a sequence of full moments of an integral measure is $\Omega_p^n d_n$. In particular two complete integral measures in the same normalization give (2) for their difference. Put
$$
 \eta=\liminf_{x\to\infty}\frac1{\log x}
                         \sum_{p\le x,\ p\in\mathcal P}\frac{\log p}{p-1}.
$$
The split progression has weight $1/2$. Then the following hold.

* If the order $\rho$ of $D$ is less than two, $z,D,D',D'',D'''$ are algebraically independent over $\mathbf C$.
* One has $\rho(1-\eta)\ge3/4$. More generally, for any $r$ algebraically independent members among the derivatives of $D$ one has $\rho(1-\eta)\ge1-1/r$.
* If (2) holds at all but finitely many split primes, $D$ has order at least $3/2$. Even order $3/2$ and minimal type, $\log M_D(R)=o(R^{3/2})$ with $M_D$ the maximum modulus, is excluded.

Thus for the order-at-most-one perturbation the lower weighted density $\eta$ is at most $1/4$. In particular one cannot keep (1) and extend that perturbation to the full collection of integral ordinary measures at almost every split prime. For a set of split primes with relative natural density $\alpha$, partial summation gives $\eta=\alpha/2$.

## Extracting two continuous symmetries

Use the Hurwitz series ring with coefficients integral at $p$. Its multiplication uses binomial coefficients and $\partial=d/dz$ shifts the sequence. In its reduction $\partial^p$ is a derivation by Leibniz's rule. A polynomial identity in finitely many derivatives with rational coefficients can therefore be differentiated $p$ times, and the two lines of (1) give different consequences. Congruences holding for arbitrarily many primes on each finite range of coefficients lift to identities in characteristic zero. All algebraic-dependence tests for our rational formal series may be made over $\mathbf Q$: a finite list of monomials has the same linear rank over $\mathbf Q$ and over $\mathbf C$, by taking finite minors of the coefficient matrix.

First, $z$ is transcendental over $L=\mathbf Q(D,D',D'',\ldots)$. Indeed write $F(z,D,\ldots,D^{(b)})=0$ for any polynomial relation. At the split primes $\partial^p z=0$, and $\partial^p D^{(i)}=a_p D^{(i+1)}$ in the reduction. Dividing the resulting relation by $a_p$ and lifting coefficient by coefficient gives
$$
              \sum_{i=0}^b F_{X_i}(z,D,\ldots)D^{(i+1)}=0.
$$
Ordinary differentiation and subtraction give $F_z(z,D,\ldots)=0$. A minimal polynomial for $z$ over $L$, cleared of denominators, cannot have this property by separability.

Next consider a polynomial relation $F$ among the jets $X_i=D^{(i)}$ alone. In the inert reduction we have
$$
       \partial^p D^{(i)}=\gamma_p(zD^{(i)}+i D^{(i-1)}).
$$
Dividing by $\gamma_p$ and lifting gives $(z E F + N F)(D,\ldots)=0$, where
$$
               E=\sum_{i=0}^b X_i\partial_{X_i},\qquad
               N=\sum_{i=1}^b iX_{i-1}\partial_{X_i}.
$$
The transcendence just proved separates the two summands. Thus the ideal of jet relations is preserved by $E$ and $N$ separately. This holds for complex coefficients by the same rational linear-rank test. In particular all homogeneous parts of any relation are relations by polynomial interpolation in $E$ on the finitely many degrees. Since $N$ is locally nilpotent, the ideal is stable under $\exp(tN)$ for every $t$. The two actions on the first four coordinates are scalar multiplication and multiplication of a function germ by $\exp(tu)$ in its centered Taylor variable $u$.

On $X_0\ne0$ use the four birational coordinates
$$
        X_0,\quad X_1/X_0,\quad
        f=(\log D)'',\quad f'=(\log D)''' .
$$
The last two are the usual rational expressions in the jets, independent of a logarithm branch. The two actions rescale the first coordinate and translate the second freely, while fixing the last two. Consequently it suffices to prove $f,f'$ algebraically independent: a relation in these four coordinates, cleared to a polynomial, must vanish on every such rescaling and translation and hence all its coefficient polynomials in $f,f'$ vanish.

The meromorphic function $f$ has a double pole at zero. It cannot be rational, for then $z$ is algebraic over $\mathbf C(f)$, contrary to the split argument. If $f'$ were algebraic over $\mathbf C(f)$, a generic value of $f$ would allow only finitely many derivatives, given by distinct holomorphic branches of the irreducible equation outside a finite exceptional set of values. Some such value is assumed at infinitely many points: the images of the exteriors of integer-radius disks are open dense in the sphere for a nonrational meromorphic function by the open mapping and Casorati–Weierstrass theorems, and one can intersect them by Baire's theorem. Two distinct points then have the same value and derivative on the same branch. Uniqueness for the local holomorphic differential equation $f'=B(f)$ gives a nonzero period. Since $f(\epsilon z)=\epsilon^{-2}f(z)$ for a primitive sixth root $\epsilon$, its rotation is a second, real-linearly independent period. Every translate of the pole at zero by this lattice is a zero of $D$. Jensen's formula applied after removing the finite multiplicity at zero gives $\log M_D(R)\gg R^2$ for all sufficiently large $R$, contradicting $\rho<2$. This proves the first claim. The argument uses no integral measure assumption.

## Arithmetic size of an adapted minor

For $r$ fixed algebraically independent derivatives take all products in them of total degree at most $k$, including $1$. The resulting $m=\binom{k+r}{r}$ functions $F_j$ are linearly independent. In the matrix $([z^n]F_j)$ retain in increasing order the first $m$ rows raising the row rank, of indices $n_1<\cdots<n_m$. Call the nonzero rational determinant $\Delta_k$. Write $A=\sum n_i$, $B=\sum n_i\log\max(1,n_i)$. In particular $A\ge m(m-1)/2$, $B\ge A\log(A/m)$ by convexity, and
$$
                     A\log k\le B/r+O_r(A).
$$
No multiplicity estimate or upper bound on the last index is needed.

At $p\in\mathcal P$ all these products become integral in $T$ under (2). Each derivative acts by $\Omega_p^{-1}(1+T)d/dT$. Changing the coordinate acts on row $n$ by the leading factor $\Omega_p^n$ plus a linear combination of earlier rows. The earlier rows at every selected index are spanned by the earlier selected rows, over any characteristic-zero extension field. Hence the minor on these very indices changes by the unit $\Omega_p^A$, and $|\Delta_k|_p\le1$.

Elsewhere outside $S$, Hurwitz integrality of all products gives the bound $\prod_i |n_i!|_p^{-1}$. At each prime in $S$ a fixed common small disk of convergence of the finitely many derivatives gives a bound $\exp(O_S(A+km))$ for the local determinant by the ultrametric inequality. For each $\theta>0$ and each $n\ge1$,
$$
 \begin{aligned}
 \sum_{p\in\mathcal P}v_p(n!)\log p
   &\ge n\sum_{p\in\mathcal P,\ p\le n}\frac{\log p}{p}
                     -\sum_{p\le n}\log p\\
   &\ge (\eta-\theta)n\log n-O_\theta(n)
 \end{aligned}
$$
by the Chebyshev bound and summability of $\log p/(p(p-1))$. For the cofinite split set one may take $\theta=0$ by Mertens' estimate in fixed progressions. Thus
$$
    \sum_p \log|\Delta_k|_p\le (1-\eta+\theta)B+O_\theta(A+km).      \tag{3}
$$

For any $\lambda>\rho$ the chosen derivatives have maximum modulus at most $\exp(C R^\lambda)$ for $R\ge1$. For a row of index $n\ge k$ use Cauchy's bound at $R=(n/k)^{1/\lambda}$, and use radius one for smaller indices. Expansion of the determinant gives
$$
 \begin{aligned}
     \log|\Delta_k|_\infty
       &\le -\frac1\lambda(B-A\log k)+O_\lambda(A+km+\log(m!))\\
       &\le -\frac{1-1/r}{\lambda}B+O_\lambda(A+km+\log(m!)).
 \end{aligned}                                                     \tag{4}
$$
The error is $o(B)$ for $r\ge2$. Adding (3) and (4), applying the product formula, and letting $\theta$ decrease to zero and $\lambda$ to $\rho$ proves the claimed general inequality, with the case $r=1$ immediate. For $\rho\ge2$ the bound $3/4$ is automatic from $\eta\le1/2$, and otherwise it follows with $r=4$.

For the minimal-type assertion take $r=4$, $\lambda=3/2$, $\theta=0$, $\eta=1/2$. Each chosen derivative now has log maximum at most $C_b+bR^{3/2}$ for any prescribed $b>0$, by Cauchy's estimate on a doubled circle. For fixed $t>1$ take $b=t^{-3/2}$ and use $R=t\max(1,n/k)^{2/3}$. This adds $-A\log t$ to (4), with remaining error $O(A)+O_t(km+\log(m!))$, the first constant independent of $t$. The coefficients of $B$ cancel exactly with (3), and $km+\log(m!)=o(A)$. Taking $t$ sufficiently large and then $k$ sufficiently large contradicts the product formula.

## Scope for the original coefficients

The physical derivatives at each excluded prime have at most exponential local growth, for instance by convergence of the formal elliptic exponential and the rigidified sigma series near the origin. Equivalently in the displayed regular differential model of the curvature calculation, after adjoining finitely many regular coordinates and inverting a fixed denominator list nonzero at the initial point, a fixed scaling of the coordinates and the derivation makes evaluation of iterates integral at any given excluded prime. Thus subtracting the physical sequence from the integer construction meets the finite-place hypothesis. In applying (2) it is essential to know integrality of the full additive Amice series. A germ on the trivial tame progression alone supplies no integral change of coordinates for these products. The genuine theta function has order two, and the argument has not proved that its central derivative is nonzero at infinitely many primes.
