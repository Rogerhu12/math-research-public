# A common denominator for weight shifts covering prescribed cylinders at finitely many study primes

Let $\mathcal P$ be a nonempty finite set of good rational study primes $p>5$ for the marked CM field $K=\mathbf Q(\sqrt{-3})$. At an inert $p$ use the norm-one group in the unramified quadratic extension; at a split $p$ use the chosen component of the split norm-one torus, identified with $\mathbf Q_p^\times$. Put $r_p=p+1$ and $p-1$, respectively. Fix a generator $g_p$ of the principal unit subgroup in either torus. In particular $v_p(\log g_p)=1$. For every $p$ prescribe a finite terminal depth $J_p\ge1$.

There is one list of algebraic numbers $\alpha_1,\ldots,\alpha_D$ and one positive power $b$ of 2 with the following properties, simultaneously in all embeddings at every designated $p$.

* Each $\alpha_i$ belongs to the indicated local unit torus, and the residues of
  $$
             u_{p,i}=\frac{\log(\alpha_i^{r_p})}{r_p\log g_p}
                         \quad\bmod p^{J_p}
                                                                    \tag{1}
  $$
  contain every residue.
* Every complex conjugate of every $\alpha_i$ has absolute value one. Both $b\alpha_i$ and $b/\alpha_i$ are algebraic integers. Thus the same denominator works for the whole list and for any further increase of the prescribed depths.
* One can take
  $$
  \log b\ \le\ \log 2+
          \sum_{p\in\mathcal P}
                    \frac{p\log p}{s_p(p-1)},\qquad
  s_p=
  \begin{cases}
  (p-1)/2,&p\text{ inert},\\
  (p-3)/2,&p\text{ split}.
  \end{cases}                                                       \tag{2}
  $$

The degree and number of conjugates are allowed to depend on the depths. It is the common denominator in (2) that is independent of them.

## Simultaneous occurrence of the local labels

Take $b$ to be the smallest power of 2 whose logarithm is strictly larger than the sum in (2). At $p$ let $U_p\subset\mathbf Z_p$ consist of the residue classes for which $t^2-4b^2$ is a nonsquare for inert $p$ and a nonzero square for split $p$. There are exactly $s_p$ such classes: the two roots of the discriminant contribute zero and $\sum_t(\frac{t^2-4b^2}{p})=-1$, by counting the $p-1$ solutions of $(t-y)(t+y)=4b^2\bmod p$.

With $|p|_p=p^{-1}$ the logarithmic capacity of this compact set is
$$
                 \log\gamma_p(U_p)
                      =-\frac{p\log p}{s_p(p-1)} .                  \tag{3}
$$
Indeed for a probability $\nu$ on $U_p$ its logarithmic energy divided by $\log p$ is the sum, over $j\ge1$, of the squared masses of the residue classes modulo $p^j$. There are $s_p p^{j-1}$ available classes at that depth. Cauchy–Schwarz gives the minimum $1/(s_p p^{j-1})$ in each summand, simultaneously attained by uniform residue masses. Their sum gives (3). Deleting any specified subball of any one of those residue classes strictly decreases the capacity. Already at the depth of that subball the lower bound for the squared masses increases strictly, and at every other depth it does not decrease.

Choose once at each $p$ a tame root of unity $\theta_p\ne\pm1$ in the indicated unit torus. For each target residue $a\bmod p^{J_p}$ specify the subball of $U_p$ about
$$
       t_{p,a}= b\big(\theta_pg_p^a+(\theta_pg_p^a)^{-1}\big)
$$
of radius $p^{-(J_p+1)}$. The center is in $\mathbf Z_p$, and its discriminant has the stipulated residue type: at an inert prime $\theta_p-\theta_p^{-1}$ is a nonzero trace-zero residue in $\mathbf F_{p^2}$; at a split prime it is nonzero in $\mathbf F_p$. The derivative in $z$ of $z^2-(t_{p,a}/b)z+1$ is a unit at $z=\theta_pg_p^a$. For any trace in this subball one of the two roots is therefore congruent to $\theta_p g_p^a\bmod p^{J_p+1}$. Its label (1) is $a\bmod p^{J_p}$. Repeated subballs, if any, impose only one occurrence condition.

It remains to produce a *single* Galois orbit of integral traces meeting all the prescribed subballs. Start with the local sets $U_p$, the closed unit disk at other finite places, and a real interval $I=[-2c,2c]$ at infinity with $c<b$. Its archimedean capacity is $c$. The product $b\prod\gamma_p(U_p)$ is strictly greater than one. In view of the strict decreases just proved and the finiteness of the list, choose $c<b$ so close above $(\prod\gamma_p(U_p))^{-1}$ that the full product with $c$ exceeds one and the product after *any one* prescribed deletion is strictly below one.

Rumely's Fekete–Szegő theorem with splitting gives infinitely many algebraic integers with all conjugates in these sets. The real interval is of type (1B) of his Theorem 2.2 and each $U_p$ is of type (2B) with local field precisely $\mathbf Q_p$. In particular every trace conjugate lies in $\mathbf Q_p$ at each specified prime. For each deletion, his Theorem 2.6 gives only finitely many complete orbits in the smaller sets. The local sets after deletion are still compact finite unions of cosets, hence capacitable. Discarding the union of these finitely many exceptional orbits gives an orbit meeting every prescribed subball, in addition to satisfying all the splitting requirements. [Robert Rumely, *The Fekete–Szegő theorem with splitting conditions, Part II*, Acta Arithmetica 103 (2002), Theorems 2.2 and 2.6](https://www.impan.pl/shop/publication/transaction/download/product/83805#page=4).

Let $t$ be such a trace. Over all its conjugates $t_i$ take *both* roots of $w^2-t_iw+b^2$, and list $\alpha=w/b$ for all of them. Each $w$ and $b^2/w$ is integral. The strict archimedean inequality $|t_i|\le2c<2b$ gives complex absolute value $b$ for every $w$. At a split study prime both roots are units in $\mathbf Q_p$; at an inert prime the two roots lie in its unramified quadratic extension and are conjugate with norm $b^2$. Keeping the entire conjugate list makes (1) valid at all places over $p$, independently of how the labels in that list are permuted. This proves the first assertion.

## Effect on actual horizontal moments and all their local cells

Fix for each $p$ a bounded integral measure $\mu_p$ on $\mathbf Z_p$ in a finite marked coefficient ring, with transform $F_p(X-1)$. In particular use the physical $D_C/D_V$ for $E_{225}$ at inert primes. Let $s$ be a root of unity of prime order $l$ away from the study primes, chosen so that its residue degree at every $p$ over the old residue field (and the unramified quadratic field there, if needed) exceeds $D$. Such $l$ exist: if $f_p$ is the common local unramified residue degree to be accommodated, discard all prime divisors of the finitely many $p^{f_p j}-1$ for $1\le j\le D$, as well as the primes already excluded. Thus the powers $1,\bar s,\dots,\bar s^{D-1}$ are linearly independent over each old residue field. The same powers of $s$ are linearly independent over the old local field in characteristic zero. All the new $\alpha_i$ are in the chosen unramified quadratic field or in $\mathbf Q_p$, so adjoining them does not invalidate this argument.

Define a single global sequence of algebraic integers after scaling by $b^n$:
$$
             W_n=\sum_{i=1}^D s^{i-1}\alpha_i^n,\qquad
             b^n W_n\in\overline{\mathbf Z}\quad(n\ge0).             \tag{4}
$$
At every complex embedding $|W_n|\le D$. At places away from 2 no new denominator is introduced. If an old sequence has the actual horizontal reads $A_n=F_p(g_p^n-1)$ for $r_p\mid n$, then the sequence $W_n A_n$ has at those same indices the local transform
$$
       F_p(X-1)\sum_{i=1}^D s^{i-1}X^{u_{p,i}},\qquad X=g_p^n.     \tag{5}
$$
Indeed $\alpha_i^n=g_p^{n u_{p,i}}$ whenever $r_p\mid n$; this removes its true tame part before applying the principal logarithm. The multiplier has value $\sum_{i=1}^D s^{i-1}$ at one, a unit by the independence of the reductions. It preserves the order of the native zero and the zero or nonzero status of the original first derivative when the mass at one is zero. At inert primes the original $C,V$, signed variable and horizontal reads are those of [the global raised sections](2026-12-10-global-theta-sections-for-every-torsion-translated-weight-of-the-physical-ratio.md) and of [the reduction of the signed ratio](2026-12-10-the-reduction-of-the-physical-signed-ratio-has-infinitely-many-unit-cylinders.md).

For $j\le J_p$, the mass of the disk $a+p^j\mathbf Z_p$ in (5) is exactly
$$
                \sum_{i=1}^D s^{i-1}
                  \mu_p(a-u_{p,i}+p^j\mathbf Z_p).                 \tag{6}
$$
If the original measure has at least one nonzero mass at that depth, **every** one of the masses (6) is nonzero. If at least one is a unit, every one is a unit. In each case coverage supplies at least one nonzero coefficient in the corresponding polynomial and local linear independence prevents cancellation. All embeddings of the new fields over the supported old place have this property. In characteristic zero the original masses need only belong to the old local field. The unit hypothesis holds for every sufficiently deep level of the actual inert ratio by the reduction theorem above, and the terminal depths can be prescribed beyond that threshold. Once a cell acquires nonzero mass at any one of these finite levels, it provides a stopping cell for any test asking only for that mass. The assertion does not say that its descendants all have nonzero mass beyond the terminal depth.

## Denominator accounting for a Hankel test

For an array of nonnegative degrees $n_{ij}=L(B+i+j)$ with any finite row and column lists and $B+i+j\ge0$, the sum $\sum_i n_{i,\pi(i)}$ has a common value $A$ independent of the permutation. For an $m$-row minor with entries $M_{ij}W_{n_{ij}}$, each term at 2 acquires at most the additional denominator $b^A$. At an infinite place its absolute value is bounded by $D^m$ times the original termwise bound; one must still add the terms of the determinant. The factors $b^A,D^m$ occur once for that determinant, with no factor $D$ multiplying $A$ and with no new denominator support at the other finite places. No lower bound for its nonzero value follows from an upper bound on its terms.

In particular the arithmetic cost here is $A\log b$, with $A$ containing $L$ when the original moments use that step. Replacing $W_{Ln}$ by $W_n$ changes the tame specialization in (5). Requiring instead that all the conjugate multipliers already be principal at every designated prime has its own cost: for an $\alpha\ne1$ whose conjugates have absolute value one and satisfy $v_p(\alpha-1)\ge v_p L+1$ at all places over every designated $p$, any rational integer $B_0$ making $B_0\alpha$ integral satisfies
$$
       \log B_0\ \ge\
                 \sum_{p\in\mathcal P}(1+v_p L)\log p-\log 2 .
$$
Indeed $B_0(1-\alpha)$ is a nonzero algebraic integer all of whose archimedean absolute values are at most $2B_0$; apply its absolute norm with all the local degrees. The finite coverage construction gives (2) by retaining the actual tame branches and their larger residue sets. A strict global upper bound for the original numerator ideals still requires the remaining Hankel costs.
