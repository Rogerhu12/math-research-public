# Simultaneous independent Hecke translates from supersingular vertices

Let $\mathcal S$ be the set of geometric supersingular vertices in characteristic $p>37$ and $\mathcal S_0$ its subset of $\mathbf F_p$-rational vertices. For $x\in\mathcal S$, choose a representative $E_x$, over $\mathbf F_p$ when possible. Put $w_x=|\operatorname{Aut}(E_x)|/2$. For a prime $\ell\ne p$ write
$$
               T_\ell[x]=\sum_{L\subset E_x[\ell]}[j(E_x/L)] .
$$
A private endpoint of $(x,\ell)$ in a family is a vertex $z$ occurring in this sum with coefficient $w_x$, absent from the sums for every other pair in the family, and outside a specified forbidden set. In particular we require the lines giving that endpoint to form one free orbit of the automorphisms modulo signs.

**Theorem 1 (proved, bounded sets).** Fix $k$. For any subset $U\subset\mathcal S$ with $|U|\le k$, take
$$
                    R=c_k\sqrt p/\log p
$$
with $c_k>0$ sufficiently small. For all sufficiently large $p$ depending only on $k$, there are $\gg_k\sqrt p/\log^2p$ primes $\ell\in[R,2R]$ such that **each** $x\in U$ has a private endpoint for $(x,\ell)$ outside $U$, even allowing all the pairs in $U\times\{\ell'\text{ prime}:R\le\ell'\le2R\}$ as competitors.

## 1. Two lattice facts

For supersingular curves $E,E'$ the group $\Lambda=\operatorname{Hom}(E,E')$ has rank four with positive quadratic form $Q=\deg$, and its Gram matrix for the integral bilinear form $Q(u+v)-Q(u)-Q(v)$ has determinant $p^2$ and rank at most two modulo $p$. These classical facts follow from the supersingular endomorphism and ideal description (J. Voight, *Quaternion Algebras*, 2021, Ch. 42). Locally one may identify the Hom lattice with an endomorphism order through an isogeny of degree prime to the local prime. For example use connectivity of a supersingular isogeny graph of a different degree. The maximal order has reduced discriminant $p$, and at $p$ its norm reduces to the norm of the residue field $\mathbf F_{p^2}$. These statements are geometric and include the vertices $0,1728$.

It follows that the product of the first three successive lengths $\lambda_1,\lambda_2,\lambda_3$ in the Euclidean norm $Q^{1/2}$ is $\gg\sqrt p$, by divisibility of every three-vector Gram determinant by $p$ and positivity. Also $\prod_{i=1}^4\lambda_i\gg p$. Outside a fixed shortest two-plane the number of vectors of length $\le C R$ is
$$
                         \ll_C R^3/\sqrt p+R^4/p.                   \tag{1}
$$
Indeed if the third length exceeds the radius the count is zero, and otherwise the usual successive-minima lattice point bound $\ll\prod_i(1+CR/\lambda_i)$ gives (1).

An arbitrary integral positive binary form represents a positive integer $n$ in at most $6\tau(n)$ ways, uniformly in the form. Strip its content, dividing $n$ accordingly. For the primitive form $AX^2+BXY+CY^2$ take the ideal $I=(A,(B+\sqrt{B^2-4AC})/2)$ in the corresponding order. It satisfies $I\bar I=(A)$ by primitivity. Extending to the maximal order therefore preserves its norm $A$. A represented value $n$ gives an element $z\in I$ of norm $An$ and the integral ideal $(z)(I\mathcal O_K)^{-1}$ of norm $n$ in that maximal order. There are at most $\tau(n)$ such ideals and at most six elements per ideal. This argument also works when $n$ meets the conductor.

## 2. Proof for a fixed number of vertices

For a collision, identify the two targets and write
$$
 E_x\xrightarrow{\phi} E_z\xleftarrow{\phi'} E_y,
       \qquad \alpha=\widehat{\phi'}\phi\in\operatorname{Hom}(E_x,E_y),
       \qquad Q(\alpha)=\ell\ell'.
$$
Here $x,y\in U$ and the isogenies have prime degrees $\ell,\ell'$ in the interval. If $\ell\mid\alpha$ in the Hom lattice, the degrees imply $\ell=\ell'$ and $\alpha=[\ell]\nu$ for an isomorphism $\nu:E_x\to E_y$. Thus $x=y$ and $\phi=\phi'\nu$, precisely the permitted coincidence. Otherwise the first kernel is determined by $\alpha$ and $\ell$, being the kernel of its rank-one restriction to $E_x[\ell]$. Each $\alpha$ contributes at most two choices of the ordered primes.

Write $Q_R$ for the number of primes in the interval. For a fixed pair $x,y$, (1) bounds the number of bad first lines from outside the shortest plane. Inside that plane the binary bound gives $O(Q_R^2)$ since $\tau(\ell\ell')\le4$. The same reasoning with a map $E_x\to E_y$ of degree $\ell$ excludes all endpoints in $U$. We also discard lines with nontrivial stabilizer modulo signs, $O(1)$ per prime and vertex since each noncentral automorphism has distinct eigenvalues modulo $\ell>3$. Thus the total number of discarded lines is
$$
                    \ll_k Q_R^2+R^3/\sqrt p+R^4/p .
$$
There are $\asymp RQ_R$ lines per source. Choosing $c_k$ sufficiently small makes the displayed bound at most $RQ_R/4$, by the prime number theorem. Hence at least half the primes have $\gg R$ remaining lines at every source. Each retained line gives a private endpoint, with at most three lines per endpoint. This proves Theorem 1. The same proof for a single fixed prime $q$ sufficiently large in terms of $k$, with $p$ sufficiently large in terms of $q$, gives a private endpoint at every source: the high-plane count vanishes and the binary counts are bounded solely in terms of $k$.

## 3. Simultaneous independence on the rational Jacobian

**Theorem 2 (proved).** Fix $k$ and take $P_i\in X_{\rm ns}^+(p)(\mathbf Q)$, $1\le i\le k$, with pairwise distinct reduced invariants $x_i$ at $p$. For all sufficiently large $p$ in terms of $k$, there is a common set $\mathcal P$ of $\gg_k\sqrt p/\log^2p$ primes of size $\asymp_k\sqrt p/\log p$ such that
$$
              [P_i-P_1]\ (2\le i\le k),\qquad
              [(T_\ell-\ell-1)P_i]\ (1\le i\le k,\ \ell\in\mathcal P)
$$
are independent modulo torsion on the rational Jacobian.

Choose two distinct sufficiently large fixed primes $q,q'$ in terms of $k$, applying the last assertion of §2 to the set of all $x_i$ together with the exceptional supersingular invariants. For either test prime $q$ write $D_i=(T_q-q-1)[x_i]$. The vector $D_i$ has an entry $w_{x_i}$ at a nonspecial vertex $y_i$ where all $D_j$ with $j\ne i$ vanish. Enlarge the source set $U$ to include the initial set and all neighbors of all $x_i$ at both fixed primes. Its size is bounded solely in terms of $k$. Apply Theorem 1 to $U$ to choose $\mathcal P$. There exists a nonspecial vertex outside $U$ and every $T_\ell[U]$ with $\ell\in\mathcal P$, since the union has size $O_k(R^2)=o(p)$ and $|\mathcal S|\asymp p$ by the mass formula.

Suppose
$$
        \sum_i b_i P_i+\sum_{i,\ell}a_{i\ell}(T_\ell-\ell-1)P_i,
                        \qquad \sum_i b_i=0
$$
represents torsion. Apply $q^h(T_q-q-1)$ for $h$ large enough to obtain a principal divisor as in [the independent trace theorem](R2119-independent-rational-hecke-traces-at-every-large-level.md). The corresponding formal vector is
$$
                q^h\bigg(\sum_i b_iD_i+
                             \sum_{i,\ell}a_{i\ell}(T_\ell-\ell-1)D_i\bigg).
$$
By (1) of that theorem its nonspecial entries all vanish modulo $p-1$, by comparison to the unused vertex. At the private endpoint for $(y_i,\ell)$ the entry is $q^h a_{i\ell}w_{x_i}$ since $w_{y_i}=1$. Using both fixed primes gives $p-1\mid w_{x_i}a_{i\ell}$. Multiply the test vector by six, so all the terms with $a_{i\ell}$ disappear modulo $p-1$. Reading the entry at $y_i$ for each of the two tests now gives $p-1\mid6w_{x_i}b_i$. Thus every coefficient is divisible by $(p-1)/\gcd(p-1,36)>1$. A nonzero relation modulo torsion could have been taken primitive. This proves the theorem.
