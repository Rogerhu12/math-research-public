# R1915 — Isolated actual terminal vertices for many complete ramified logarithm sums

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-isolated-actual-terminal-vertices-for-many-complete-ramified-logarithm-sums.md)。以下保留全部证明正文。

# Isolated actual terminal vertices for many complete ramified logarithm sums

We take the rational sources of discriminant $-w$ with the one marking root of [the simultaneous class number calculation, Section 4](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md). Here we allow $w$ to be much larger than the auxiliary primes. The number of sources is the entire class number $h(-w)$ throughout.

Let $w\equiv-1\bmod120$ be prime and put $K=\mathbf Q(\sqrt{-w})$, $\mathcal O=\mathcal O_K$, $N=24300$. Let $\mathcal Q$ be a finite set of primes away from $2Nw$ with
$$
                q\equiv3\bmod4,\qquad
                \left(\frac{-w}{q}\right)=-1
                              \qquad(q\in\mathcal Q).
$$
The second condition is imposed separately. A choice of $q\bmod4$ alone does not impose it. For a source $x$ and a line $U$ on $x[q]$ let $y(x,q,U)$ be the actual marked quotient vertex over $\overline{\mathbf F}_w$. We forget its map, its origin, and the line.

**Isolation theorem.** Start the CM class action at the marked $j=1728$ source $x_0$ specified below. Let $x_J$ be obtained by the ideal $J$, where either $J=\mathcal O$ or $J$ is a prime over a split rational prime $t\equiv3\bmod4$ away from $2Nw$. Write $t=1$ in the first case. If
$$
                         qrt<\sqrt w
                        \qquad(q,r\in\mathcal Q),                   \tag{1}
$$
then for every $q\in\mathcal Q$ and every line $U$ on $x_J[q]$ the equality
$$
                    y(x_J,q,U)=y(x,r,V),\qquad r\in\mathcal Q
$$
forces $r=q$, $x=x_J$ and $V=U$ on the same marked source. Here $x$ ranges over **all** the rational sources in the question, with no small ideal requirement. The conclusion also identifies the exact two contributions after grouping by terminal Frobenius orbits.

In particular, in the simultaneous range below, a growing collection of complete one-logarithm sums is linearly independent as functions of the actual terminal vertex even after allowing all changes of logarithm origins. No extra transport data or endpoint bases are retained.

## 1. The base point and the marked order

Use the rational model
$$
                     X_0:\ v^2=u^3-u
$$
over $\mathbf F_w$, with Frobenius $\pi$. It has trace zero by pairing $u$ and $-u$ in the character sum since $w\equiv3\bmod4$. Hence it is supersingular and $\pi^2=-w$. All its two-torsion is rational, so $(\pi-1)/2$ is integral. This gives the embedding $\mathcal O\hookrightarrow\operatorname{End}(X_0)$ with $\sqrt{-w}\mapsto\pi$. The automorphism $\iota$ given by $(u,v)\mapsto(-u,\sqrt{-1}\,v)$ has square $-1$ and satisfies $\iota a=\bar a\iota$ for $a\in K$. In fact
$$
                   \operatorname{End}(X_0)
                             =\mathcal O+\mathcal O\iota .
$$
The order on the right has polar determinant $w^2$ for the degree form $\mathrm N A+\mathrm N B$ on $A+B\iota$, being the orthogonal sum of two copies of the integer norm lattice of discriminant $-w$. This is already the determinant of the maximal supersingular order.

At each prime of $N$ the quadratic order is split, including at two because $-w\equiv1\bmod8$. Choose the summand of the Tate lattice on which $\pi$ acts by the square root congruent to $1$ modulo $4,3,5$ at $2,3,5$ respectively. Each has rank one over the local rational integers, by the two distinct eigenvalues over the fraction field and the integral idempotents of the split maximal order. This defines a cyclic marking of order $N$ with $\nu(\pi)=1\bmod60$ preserved by the maximal order, as required. Denote this source by $x_0$. If $\mathfrak n$ is the annihilator ideal of the marking in $\mathcal O$, then $\mathrm N\mathfrak n=N$ and the automorphism $\iota$ exchanges the split summands. Consequently
$$
       \operatorname{End}_N(x_0)
           =\{A+\bar C\iota:\ A\in\mathcal O,\ C\in\mathfrak n\}.
                                                                    \tag{2}
$$
In particular an endomorphism of degree prime to $N$ in (2) cannot be on the $C$ axis.

By the oriented ideal action, all the sources are $x_I$ obtained from $x_0$ by one ideal $I$ per class. We use integral representatives away from $2Nw$ and the auxiliary primes, with isogenies $\eta_I:x_0\to x_I$ of degree $\mathrm N I$ and kernel $X_0[I]$. The maps and their duals preserve the markings and intertwine the oriented Frobenius endomorphisms. Use $\eta_{\mathcal O}=1$.

## 2. A short norm forces a single axis

An equality of the two terminal vertices gives a marked map
$$
                    v:x_I\longrightarrow x_J,\qquad \deg v=rq
$$
by following the $r$ quotient, a marked isomorphism, and the dual of the $q$ quotient. Apply (2) to the composite
$$
                   \widehat\eta_J v\eta_I=A+\bar C\iota .
$$
We have
$$
         A\in I,\qquad C\in\mathfrak n I,\qquad
                  \mathrm N A+\mathrm N C=rqt\,\mathrm N I.          \tag{3}
$$
Indeed the composite kills $X_0[I]$. Locally at any prime dividing $I$ the maps killing this kernel are the right ideal generated by a local generator of $I$. This follows either from factoring out its kernel on the Tate module or from the full matrix description of the supersingular endomorphisms at that prime. Right multiplication by $a\in\mathcal O$ sends the coordinate pair $(A,C)$ to $(Aa,Ca)$. Since $I$ is prime to $N$, this proves (3).

The element
$$
                      \frac{A\bar C}{\mathrm N I}\in\mathcal O
$$
has norm at most $(rqt)^2/4<w/4$. Every nonreal element of $\mathcal O=\mathbf Z[(1+\sqrt{-w})/2]$ has norm at least $w/4$. Hence the two coordinates $A,C$ are proportional over $\mathbf Q$. Write
$$
                     A=m\delta,\quad C=n\delta,\quad
                 m,n\in\mathbf Z,\quad \gcd(m,n)=1 .
$$
This includes the single-axis cases. Bézout gives $\delta\in I$, so $\mathrm N\delta/\mathrm N I$ is a positive integer. It follows that
$$
                               m^2+n^2\mid rqt .
$$
All prime divisors on the right are $3\bmod4$. Such a prime cannot divide the sum of two relatively prime squares. Therefore $m^2+n^2=1$. The degree in (3) is prime to $N$, so (2) excludes the $C$ axis and $C=0$.

It follows in the rational Hom spaces, and then integrally, that $v$ intertwines $\mathcal O$. At a prime inert in $K$, the Tate lattices are free of rank one over the unramified quadratic integers. An intertwining map has even degree valuation there. Thus $r=q$, and the degree $q^2$ map $v$ kills all the $q$-torsion. It factors as $[q]$ followed by a marked isomorphism $x_I\to x_J$ respecting the orientations. Hence the class is the same. Cancel the dual quotient from the equality of composites to see that the two lines correspond by this isomorphism. The only oriented automorphisms are $\mathcal O^\times=\{\pm1\}$, so the line is uniquely determined. This proves the theorem.

For distinct ideals $J,J'$ in the stated list, the sources are distinct whenever $tt'<w/4$, with $t'=\mathrm N J'$. Indeed equivalence of their classes would make $J\bar J'$ principal of norm $tt'$. Its generator would be rational by the same small norm argument. Comparing the factorizations forces $J=J'$.

## 3. Independence after adding all sources

Fix a prime $p>11$ and require $p\mid q+1$ for all $q\in\mathcal Q$, and $p\mid w+1$. Write $\mathcal Y$ for the set of marked supersingular vertices. At each $q$ use any nonzero logarithm
$$
                   \ell_q:(\mathcal O/q)^\times/\mathbf F_q^\times
                                             \longrightarrow\mathbf F_p
$$
and its translations to the lines of each source. In $\mathbf F_p^{\mathcal Y}$ put
$$
           b_q=\sum_{x,U}\ell_q(U)[y(x,q,U)],\qquad
           c_{q,x}=\sum_U[y(x,q,U)] .
$$
Again $x$ ranges over the whole specified discriminant and marking. The $c_{q,x}$ account for all possible origin changes. If (1) holds even just at $t=1$, the images of the $b_q$ are independent modulo the **joint span** of all $c_{r,x}$. In fact restricting any relation to the $q+1$ terminals from $x_0$ leaves just the corresponding logarithm times its scalar plus a constant. The logarithm is surjective. The same argument works separately at every permitted $x_J$.

The source Frobenius is the projective class of $\sqrt{-w}$ on its lines, of order two with no fixed line by inertness. It has logarithm zero. Its action on quotients is terminal Frobenius. By isolation, every one of the terminal vertices just used has a distinct conjugate, and the only preimages of their common orbit are the two lines in this pair at this source and prime. Passing to the terminal orbit set thus doubles both the logarithm and the constant on that pair. Independence holds in this positive projection as well.

## 4. A simultaneous range

Let $p>11$ be fixed, take $0<\alpha<1/4$ and $\beta=1/2-2\alpha$. For all but a proportion tending to zero of the primes $w\in[W,2W]$ satisfying
$$
              w\equiv-1\bmod120p,\qquad w\equiv1\bmod7,
$$
one can take simultaneously
$$
          |\mathcal Q|\gg_{p,\alpha} W^\alpha/\log W,\qquad
          \#\{x_J\text{ as above}\}\gg_\alpha W^\beta/\log W .
$$
Here $q$ is between $W^\alpha/4$ and $W^\alpha/2$ with the same two progressions as $w$, and $t$ is between $W^\beta/4$ and $W^\beta/2$, $t\equiv3\bmod4$. These sizes ensure (1) and $tt'<w/4$ for large $W$.

To check the simultaneous inert and split conditions, let $\mathcal P$ be either list of candidate primes before those conditions, with corresponding size parameter $X=W^\alpha$ or $W^\beta$. By the prime number theorem in fixed progressions its size $H$ is comparable to $X/\log X$ with the progression fixed. For **all integers** in the interval one has
$$
       \sum_{W\le m\le2W}
          \left|\sum_{s\in\mathcal P}\left(\frac{-m}{s}\right)\right|^2
                              \ll WH+H^2 X^2 .
$$
The diagonal gives the first term. For distinct primes the product character sums to zero over each full period of length at most $X^2$, giving the second term. The number of exceptional integers with absolute inner sum at least $H/2$ is therefore $O(W/H+X^2)=o(W/\log W)$ since both exponents are strictly between zero and $1/2$. Remove both exceptional sets. For each remaining prime $w$ at least one quarter of each list has the desired sign, and the prime number theorem in the fixed progression for $w$ finishes the proof.

The conclusion concerns the true terminal vectors with the complete sum over the rational CM sources. The original test is their pairing with the particular positive projection of the marked elliptic parametrization. Independence of the vectors gives no automatic nonvanishing of this one pairing. In the simultaneous range the multiplier $(w+1)/p$ can grow, so a bounded-fiber assertion for that multiplier has not been used.
