# Common support with every small discriminant via the pure endomorphism at a rational vertex

Let $X=X_{\rm ns}^+(p)$ and let $P\in X(\mathbf Q)$ specialize to the multiplicity-one leaf at **any** rational supersingular invariant $x$. Let $K$ be an imaginary quadratic field of fundamental discriminant $-D$ inert at $p$ and let $Z_K$ denote its rational trace of all maximal-order CM points with canonical marking. Use the support notation and lists $\mathcal D_s,c_d$ of [the component pairing theorem](R2119-component-pairings-force-common-support-at-every-inertia-label.md). Let $r_d(P,K)$ be the number of common systems in $\mathcal F(P)\cap\mathcal F(Z_K)$ **per unordered inertia label** of order $d$, counting geometric coefficient embeddings. Galois conjugacy makes this independent of the label of the given order.

**Theorem (proved).** Set
$$
                    Y=p^{1/8}D^{-1/4}.
$$
Fix $\delta>0$. Uniformly for $Y\ge p^\delta$, and for every real $p^\delta\le X_0\le Y$, there is a positive integer $R\ge X_0 p^{-o_\delta(1)}$ for which
$$
          \sum_{s\mid p-1\ {\rm prime}}\sum_{d\in\mathcal D_s}
             c_d\left(1-\frac{r_d(P,K)}R\right)_+\log s
                 \le \log X_0+o_\delta(\log p).                         \tag{1}
$$
In particular for any fixed $\epsilon>0$ the orders for which $r_d(P,K)\ge Yp^{-\epsilon}$ have total weight at least
$$
                         \log(p-1)-\log Y-o_\delta(\log p),           \tag{2}
$$
where the weight of $d\in\mathcal D_s$ is $c_d\log s$. For each odd prime $s\mid p-1$ with $s\ge p^\delta$ and every $d\in\mathcal D_s$, one has $r_d(P,K)\ge\min(s,Y)p^{-\epsilon}$ for all sufficiently large $p$ in terms of $\delta,\epsilon$.

The counted systems have $L'(f,1)L(f\otimes\chi_K,1)\ne0$. In particular every actual rational source has a common family of at least
$$
                p^{\,1/8-1/(16\sqrt e)-o(1)}
$$
systems with an inert CM trace at each sufficiently large prime, by choosing a least quadratic nonresidue as in §4. Here $1/8-1/(16\sqrt e)>1/(8\sqrt e)$. The theorem controls all the CM classes at once and has no factor of the class number in the denominator.

## 1. One short pure endomorphism

Use a model $E_x/\mathbf F_p$ and put $\pi=\mathrm{Frob}_p$, $R_x=\operatorname{End}_{\overline{\mathbf F}_p}(E_x)$, $q=\operatorname{nrd}$ and $B(u,v)=q(u+v)-q(u)-q(v)$. There is a nonzero pure element $u\in R_x$ with
$$
                        A=q(u)\ll\sqrt p .
$$
Indeed conjugation by $\pi$ acts as coefficient Frobenius on $R_x$ and is an involution since $\pi^2=-p$. Its plus lattice is an order between $\mathbf Z[\pi]$ and the maximal order of $\mathbf Q(\sqrt{-p})$, of Gram determinant $p$ or $4p$. The orthogonal minus lattice has rank two and consists of pure elements. The sum of the two lattices contains $2R_x$. Since $R_x$ has Gram determinant $p^2$ as in [the integral Hom lattice estimate](R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set.md), the minus lattice has covolume $O(\sqrt p)$ and Minkowski gives the assertion.

For each integer $m$ prime to $p$ with $1\le m\le p$, the number of pure elements $z\in R_x$ with $q(z)=Dm^2$ is
$$
                  \ll p^{o(1)}
                     \left(1+\frac{\sqrt D\,m}{p^{3/4}}\right)
                           \qquad (D\le p).                         \tag{3}
$$
Indeed reduction at the division prime modulo the radical has values in $\mathbf F_{p^2}$ and takes pure elements to the one-dimensional trace-zero subspace. Norm on this line is a nonzero scalar times a square. Therefore the residue of $z$, hence that of $b=B(u,z)$, has at most two possibilities. Since $|b|\le 2m\sqrt{AD}$, this gives $O(1+\sqrt D\,m/p^{3/4})$ integers $b$. With $b$ fixed, use
$$
                     w=2Az-bu,\qquad q(w)=4A^2Dm^2-Ab^2 .
$$
This belongs to the rank-two lattice of pure elements orthogonal to $u$, and determines $z$. The case of zero norm gives just one possibility. For positive norm the binary representation bound of the same Hom lattice estimate §1 gives at most six times its divisor count, uniformly in the binary lattice. The norm is polynomially bounded in $p$, proving (3).

## 2. No class-number loss

Let $E_i$ be the maximal-order CM elliptic curves over characteristic zero, one per class, with a common CM type. Write $y_i$ for their good geometric reductions at the fixed place over $p$ and $\delta_i$ for the reduction of the chosen $\sqrt{-D}$ acting on the $i$th curve. Retain the indices even if the geometric invariants coincide. For $m$ prime to $p$ put
$$
       F(m)=(T_m[x],\overline Z_K)_w
             =\tfrac12\sum_i\#\{\phi:E_x\longrightarrow y_i:
                                              \deg\phi=m\}.
$$
Here $\overline Z_K$ is the full reduction column and the equality uses the $2w_{y_i}$ target identifications for each kernel. Map a pair $(i,\phi)$ to
$$
                       z=\widehat\phi\,\delta_i\phi\in R_x .
$$
It is pure of norm $Dm^2$, being $m$ times a conjugate of $\delta_i$. Every fibre of this map has size at most $6\tau(m^2)$, even after summing over **all** targets.

To prove this fix $(i,\phi)$ in the fibre. For any other $(j,\psi)$ in it, the isogeny $f=\psi\widehat\phi:y_i\to y_j$ has degree $m^2$ and intertwines $\delta_i,\delta_j$, since $z$ is the same. It intertwines the whole maximal order by torsion-freeness. Its kernel is a stable subgroup of $y_i[m^2]$, free of rank one as an ambient module over $\mathcal O_K/m^2$ by the complex CM lattice description and prime-to-$p$ specialization. Hence the kernel corresponds to an integral ideal of norm $m^2$, with at most $\tau(m^2)$ possibilities.

A given kernel can give only one target index: two such maps would give a CM-linear isomorphism between the two reductions. This forces the original ideal classes to coincide. Indeed compose the isomorphism back with a reduced CM ideal isogeny between the two characteristic-zero curves, chosen with integral ideal prime to $p$. The composite is an endomorphism in the centralizer of $K$, hence in $\mathcal O_K$ by maximality. It kills the kernel of the ideal isogeny, so belongs to its ideal by faithful prime-to-$p$ specialization. Equality of norms makes that ideal principal, as in the CM class separation argument of [the small CM traces theorem](R2119-simultaneous-separation-of-all-small-cm-traces-at-inert-primes.md) §1. This reasoning needs no size bound because CM linearity is already known. At the fixed target there are at most six identifications differing by CM units. Finally $f$ determines $\psi$ by surjectivity of $\widehat\phi$. This proves the fibre bound.

Take $N$ least with $F(N)>0$ among the degrees prime to $p$. Then $N\ll\sqrt p$ by the determinant $p^2$ of any of the Hom lattices and Minkowski. Equations (3) and the fibre bound prove
$$
                 F(Nk)\ll p^{o(1)}
                           \quad(1\le k\le 64Y^2),                 \tag{4}
$$
for sufficiently large $p$. Indeed $Nk\ll p^{3/4}/\sqrt D<p$, and $\sqrt D\,Nk/p^{3/4}\ll1$. No estimate for $h_K$ is used.

## 3. A determinant at scale $X_0$

We detail the use of the component pairing argument there and the common-rank determinant of [the two-source determinant theorem](R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime.md). Let $\mathcal A$ be all products of three distinct primes in $[X_0^{1/3},2X_0^{1/3}]$ avoiding $N$. There are $\gg_\delta X_0/(\log p)^3$ such products by the prime number theorem, since $N$ has only $O_\delta(1)$ prime divisors in the interval. For $a,b\in\mathcal A$ take the nonnegative integral matrix
$$
                M_{ab}=(T_{Na}[x],T_b\overline Z_K)_w
                         =\sum_{t\mid(a,b)} t F(Nab/t^2).
$$
The diagonal entries are at least $aF(N)\ge X_0$. Let $U\ge1$ bound the right hand side of (4) uniformly, with $U=p^{o(1)}$. All diagonal entries are $\ll U X_0$, since $a$ has just three prime factors. Moreover
$$
                    \sum_{a,b}M_{ab}
                        \le U\sum_{t\le8X_0}t(8X_0/t)^2
                        \ll U X_0^2\log p .
$$
By independent random selection with probability $1/(U(\log p)^6)$ one obtains a principal submatrix of size $R_0\ge X_0p^{-o_\delta(1)}$ with off-diagonal row sums below $X_0$. Indeed the expected subset size is $\gg_\delta X_0/(U(\log p)^9)$ and the expected off-diagonal sum divided by $X_0$ is $\ll X_0/(U(\log p)^{11})$. Maximize the difference and remove the offending rows and columns. This submatrix is strictly diagonally dominant and has all row norms $\le X_0p^{o(1)}$.

Replace $T_{Na}$ by $T_N\prod_{q\mid a}(T_q-q-1)$ and $T_b$ by $\prod_{q\mid b}(T_q-q-1)$ on that submatrix. This puts both arguments in $I^3$ and changes the matrix by one of rank $O(X_0^{2/3})$, since the extra operators on each side involve products of at most two primes from the interval. The entries of the error matrix are polynomially bounded in $p$ by the same Hecke product formula and (4). Hence there is a nonzero minor after replacement of size $R\ge R_0-O(X_0^{2/3})$, with determinant $\Delta$ satisfying
$$
                  \log |\Delta|\le R(\log X_0+o_\delta(\log p)).
$$
Indeed expand the minor in rows from the original matrix and the error matrix. Terms with more than $O(X_0^{2/3})$ error rows vanish, and the others satisfy the bound by Hadamard, absorbing the factor $2^R$ for the expansion.

For clarity the determinant principle says that $\sum_{s,d} c_d(R-r_d)_+\log s\le\log|\Delta|$. To see it use §3 of the component pairing theorem, taking any subset of the inertia orders at $s$ and the product of the trace polynomials killing its complement. If the subset has weight $b=\sum c_d$ without the logarithm, the image in the pairing module is multiplied by $s^{v_s(p-1)-b}$. The chosen square minor therefore gives a length of at least $bR-v_s(\Delta)$ by Smith form, whereas the determinant length of the source is $\sum c_dr_d$ over the subset. Take the subset with $r_d<R$, multiply by $\log s$ and sum. This proves (1), and setting $X_0=Y$ gives (2). For an individual $s\ge p^\delta$ put $X_0=\min(s,Y)^{1-\epsilon'}$ with $0<\epsilon'<\min(1/2,\epsilon)$. Apply (1) with $\delta$ replaced by $\delta/2$. Each order at $s$ then has $r_d\ge\epsilon'R/2$ for sufficiently large $p$, as required. The nonvanishing is the maximal-order CM implication in [the CM period theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md), since the systems are in the characteristic-zero trace support.

## 4. A field available at every prime

By [D. A. Burgess, *The distribution of quadratic residues and non-residues* (1957), Theorem 2](https://www.cs.umd.edu/~gasarch/TOPICS/res/burgess.pdf#page=2) there is a prime $q\le p^{1/(4\sqrt e)+o(1)}$ with $(q/p)=-1$, since a least nonresidue is prime. For $p\equiv1\bmod4$ use $K=\mathbf Q(\sqrt{-q})$, whose discriminant has absolute value $\le4q$ and for which $p$ is inert. For $p\equiv3\bmod4$ take $K=\mathbf Q(i)$. This choice depends only on $p$. In the first case $Y\ge p^{1/8-1/(16\sqrt e)-o(1)}$, and the second case gives $Y\asymp p^{1/8}$. Applying (2) proves the claimed exponent. The good orders in (2) can depend on $P$.
