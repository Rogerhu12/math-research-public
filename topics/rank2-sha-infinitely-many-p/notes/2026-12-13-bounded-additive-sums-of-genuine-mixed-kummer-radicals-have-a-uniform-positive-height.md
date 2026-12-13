# Bounded additive sums of genuine mixed Kummer radicals have a uniform positive height

Let $\mathscr L$ be the compositum over $K^{\rm ab}$ of the one-sided strict reference extensions for the original graph points at all selected study primes and depths. Fix $r\ge1$. There exists $\epsilon_r>0$ such that, for arbitrary $a_j\in K^{\rm ab}$ and $z_j\in\mathscr L^\times$ with a positive integer power in $K^{\rm ab}$,
$$
     x=\sum_{j=1}^r a_jz_j\ \in\mathscr L^\times,\qquad
     x\notin\mu_\infty
                \quad\Longrightarrow\quad h(x)\ge\epsilon_r .          \tag{1}
$$
Coefficients, radical orders, primes and depths may vary simultaneously. This applies in particular to sums of genuine Miller radicals, including mixed products of such radicals among the individual summands. The proof gives a uniform statement about sparse finite cyclic conjugate sequences, followed by an arithmetic descent specific to the original extensions.

## A height threshold for sparse cyclic conjugates

Suppose $F$ contains every root of unity, $L/F$ is procyclic Galois inside $\overline{\mathbf Q}$, and $\tau$ is a topological generator. For $x\in L^\times$ decompose $x=x_1+\cdots+x_d$ in its finite cyclic orbit space, with $\tau x_j=\omega_j x_j$, each $x_j\ne0$, and distinct roots of unity $\omega_j$. Finite-order linear algebra over $F$ gives this decomposition. There is an absolute $\delta_d>0$ such that
$$
   h(x)<\delta_d\quad\Longrightarrow\quad
   \omega_1^t=\cdots=\omega_d^t
                  \text{ for some }1\le t\le 8^{d-1}.                  \tag{2}
$$
In particular the projective orbit of the eigenvalues has bounded order whenever $h(x)$ is sufficiently small. The constants in (2) are independent even of the fields.

Write $D=8^{d-1}$, $L_0=\max\{d(d-1)+1,dD\}$. Put $u_i=\tau^i(x)/x$ for $0\le i\le L_0$, so $u_0=1$ and $h(u_i)\le2h(x)$. The coordinates $(\omega_1,\ldots,\omega_d,u_1,\ldots,u_{L_0})$ satisfy the linear recurrence with characteristic polynomial $\prod_{j=1}^d(T-\omega_j)$ at every available shift. These polynomial equations define a fixed closed subvariety $V_d$ of a torus, with $u_0$ set to $1$. Write $E_d$ for the closed locus of coincident roots. Put
$$
 W_d=\bigcup_{t=1}^{D}
      \{u_{ti}=u_t^i\text{ for every }1\le i\le d\}.
$$

We show that every torsion point of $V_d$ belongs to $E_d\cup W_d$. Off $E_d$ the recurrence and Vandermonde inversion extend its sequence to all $i\in\mathbf Z$ as $u_i=\sum_j c_j\omega_j^i$. At a torsion point the initial $u_i$ have complex modulus $1$. The exponential polynomial $|u_i|^2-1$ uses at most $1+d(d-1)$ distinct roots, the ratios $\omega_j/\omega_k$ including $1$. Its consecutive initial zeros force it to vanish for every $i$. Write the $\omega_j$ as powers with exponents $a_j$ of a primitive $M$-th root. Partition the unit $(d-1)$-cube into $8^{d-1}$ boxes of side $1/8$. Among the $D+1$ vectors with coordinates $\{i(a_j-a_1)/M\}$, $j>1$, two share a box. Their index difference gives $1\le t\le D$ such that all $t(a_j-a_1)$ have representatives of absolute value at most $M/8$.

Combine the equal frequencies in the sequence $u_{ti}$ and remove the common character with exponent $ta_1$. All its exponents now lie in an interval of length at most $M/4$. If there were two or more distinct frequencies with nonzero coefficient, the largest positive difference would have a unique ordered representation by the extreme pair, also modulo $M$. Its coefficient in $|u_{ti}|^2$ would be nonzero. This contradicts $|u_{ti}|=1$ for all $i$. There is exactly one surviving term, with coefficient $u_0=1$. Thus $u_{ti}=u_t^i$ and the torsion-point assertion follows.

Each torsion coset contained in $V_d$ has dense torsion points, so lies in $E_d\cup W_d$. The toric Bogomolov theorem, in [Bilu, Theorem 5.1](https://people.math.harvard.edu/~demarco/Math295/Bilu_equidistribution.pdf), gives a positive infimum for the sum of coordinate heights on the complement in $V_d$ of all its torsion cosets, when the complement is nonempty. The actual tuple has coordinate-height sum at most $2L_0h(x)$, and lies off $E_d$. Consequently it belongs to $W_d$ whenever $h(x)$ is sufficiently small.

For the resulting $t$, group the actual terms $x_j/x$ according to $\omega_j^t$. Each group sum is nonzero because the $x_j$ with distinct eigenvalues are linearly independent over $F$. The difference between the grouped exponential sum at indices $ti$ and $u_t^i$ has at most $d+1$ distinct frequencies and vanishes at $i=0,\ldots,d$. Vandermonde inversion gives a single frequency $\omega_j^t=u_t$ for every $j$. This proves (2).

## Arithmetic descent over the genuine mixed towers

Here $F=K^{\rm ab}$ and $G=\operatorname{Gal}(\mathscr L/F)=\prod_p\mathbf Z_p$ is procyclic. Its translation coordinate at $p$ has conjugation character $\bar\psi_{A,p}$, and there is a single $\sigma\in G_K$ with $\psi_{A,p}(\sigma)=2$ on every selected connected coordinate, as proved in the [one-sided radical height bound](2026-12-13-a-conductor-uniform-bogomolov-gap-after-all-abelian-corrections-of-the-original-graph-point-and-all-multiplicative-corrections-of-the-one-sided-radical.md). Each radical in (1) spans an eigenspace line over $F$, hence $x$ has at most $r$ nonzero eigencomponents. Apply (2). It remains to treat elements whose eigenvalues coincide on $tG$ for $t\le 8^{r-1}$.

Put $H_t=\mathscr L^{tG}$. Since $G/tG$ is finite, all these $H_t$ lie in $E K^{\rm ab}$ for a single number field $E$ containing $K$ (choose finitely many generators at each of the finitely many $t$). In particular $H_t\subset E^{\rm ab}$. For $g\in tG$, $c(g)=g(x)/x$ is a finite-order character with values in $F$. On its $p$-component, $\sigma$ acts on the roots of unity by $\psi_{A,p}(\sigma)\bar\psi_{A,p}(\sigma)$ and on the group of translations by $\bar\psi_{A,p}(\sigma)$. The subgroup $tG$ is characteristic. Consequently
$$
   g(\sigma x)/\sigma x=\sigma(c(\sigma^{-1}g\sigma))=c(g)^2,
             \qquad (\sigma x)/x^2\in H_t^\times .
$$
The latter element is nontorsion if $x$ is nontorsion, by iterating $\sigma$ around the finite orbit of $x$ modulo roots of unity. By [Amoroso and Zannier](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0/) it has height at least a positive constant depending only on $E$. Its height is at most $3h(x)$. Combining this estimate with (2) for $1\le d\le r$ proves (1).

In particular, when every study prime in an individual orbit exceeds $8^{r-1}$, (2) already forces a single nonzero component or the absolute height bound $\delta_d$. For the original rational line, (1) supplies a lower bound for every fixed-width additive correction. Concluding nonvanishing at infinitely many study primes would require arithmetic control of the Fourier width and a conflicting upper height bound for the actual points or their functions.
