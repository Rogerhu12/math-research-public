# The entire prime-to-six content of the rational Mordell mark is controlled by the denominator of $j$

Let $E/\mathbf Q$ have rational invariants $c_4,c_6,\Delta$, with $\Delta\ne0$. Write $J=j(E)$ and $H=\operatorname{den}(J)>0$ in lowest terms. On $C:y^2=x^3-1728\Delta$ take the specified point $R=(c_4,c_6)$. Assume it is nontorsion, which holds for the original non-CM curves with a nonsplit-normalizer prime $p>37$ by [the original marked-point theorem](../results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md). Let $m'$ be the prime-to-six part of the divisibility of its image in $C(\mathbf Q)/C(\mathbf Q)_{\rm tors}$. There is an effectively computable absolute constant $A$ such that
$$
                          (m')^2\le A(1+\log H).                  \tag{1}
$$
This holds for both signs of $\Delta$, with every square and cube class allowed. In particular for integral $J$ the prime-to-six rational divisibility of $R$ is absolutely effectively bounded. The sharp count of at most one prime above $37$, occurring to exponent one, is the separate conclusion for integral $J$ proved in the [rough divisibility note](./2026-12-08-the-rough-divisibility-of-the-actual-mordell-point-at-an-integral-j-invariant.md).

## 1. Finite height on a single elliptic curve

Put $n=m'$. The rational torsion of $C$ has order dividing six, so there is a rational $S$ such that $[n]S=R$ as points. For small $n$ enlarge $A$; take $n\ge11$. Choose a rational scaling to replace $C$ by $B_D:y^2=x^3+D$ with nonzero sixth-power-free integer $D$. Under this identification $J=-1728x(R)^3/D$. Take $\alpha^6=D$ and $K=\mathbf Q(\alpha)$, whose degree is at most six. The map $(x,y)\mapsto(x/\alpha^2,y/\alpha^3)$ takes $S,R$ to $P,Z$ on $B_1:y^2=x^3+1$ over $K$, with $Z=[n]P$. We have the exact identity
$$
                         (12x(Z))^3=-J.                           \tag{2}
$$
Normalize each finite valuation $v$ of $K$ by $v(r)=1$ for the underlying rational prime $r$; use weight $[K_v:\mathbf Q_r]/[K:\mathbf Q]$ in sums. Write $h_f(x)$ for the finite part of the absolute logarithmic height. By (2),
$$
                 h_f(x(Z))\le L,\qquad L=\log 12+\tfrac13\log H.
                                                                    \tag{3}
$$
In fact $h_f(x(P))\le h_f(x(Z))$. For the integral equation of $B_1$, a point with negative $x$ valuation lies in its formal group. Multiplication by $n$ is an integral power series in the formal parameter, with zero constant term, so it can only increase positive parameter valuation.

There is an absolute effective constant $C_1$ such that
$$
                  h(x(P))\le C_1(1+L+\log n).                    \tag{4}
$$
Here is the archimedean input needed to prove this inequality. Use the odd division polynomial $\psi_n$, with leading term $n x^{(n^2-1)/2}$. For each $v$ use a potential good equation with original coordinate $x=u^2X+r_0$, where $v(r_0)\ge0$. At primes $r>3$ the original equation of $B_1$ already has good reduction. At $2$ the change $x=2^{2/3}X,\ y=2Y+1$ gives $Y^2+Y=X^3$, so $v(u)=1/3$. At $3$ take $\zeta^4=3$, $x=\zeta^2X-1,\ y=\zeta^3Y$. It gives $Y^2=X^3-(3/\zeta^2)X^2+X$, with $v(u)=1/4$. Valuations extend with the same normalization.

On the good equation use $d(Q)=\max(0,-v(X(Q))/2)$. The elementary identity for an odd division polynomial on a good model is
$$
               v(\psi_n(Q))=d([n]Q)-n^2d(Q).
$$
Indeed multiplication on the good elliptic scheme induces on the projective $X$-line a morphism of degree $n^2$ on both generic and special fibers. The homogeneous pair for that morphism has unit resultant. The usual homogeneous numerator and denominator of $x([n]Q)$ give this pair up to a unit, since the numerator is monic and the coefficients are integral; its denominator on the affine line is $\psi_n^2$. Evaluating in primitive homogeneous coordinates gives the identity, including residue characteristics dividing $n$. The division polynomial scales by $u^{n^2-1}$, as follows by its leading coefficient and torsion roots in characteristic zero. Since $r_0$ is integral, the good-model formal depth of the image of $Z$ is at most $v(u)+\max(0,-v(x(Z))/2)$. Thus on the original $B_1$ one has
$$
               v(\psi_n(P))\le n^2 v(u)+\max(0,-v(x(Z))/2).      \tag{5}
$$

For all embeddings $K\to\mathbf C$ the conjugates of $P$ differ by a sixth-root automorphism of $B_1$. The absolute values $|x(P)|$ and $|\psi_n(P)|$ are therefore independent of the embedding; the latter follows either from the homogeneity of the polynomial or from rotating the set of its torsion roots. The product formula applied to its nonzero value and (5) shows
$$
 \log|\psi_n(P)|\le n^2\bigl(\tfrac13\log2+\tfrac14\log3\bigr)+L/2.
$$
The factorization $\psi_n(P)=n\prod_{T/\{\pm1\}}(x(P)-x(T))$, over nonzero $n$-torsion, provides a factor with absolute value at most $\exp(C_2+L/(n^2-1))$ for an absolute computable $C_2$. On $B_1$ every such $T$ satisfies $|x(T)|<n^2/7$ by Ghadermarzi's Lemma 4.2. Consequently $\log^+|x(P)|\le C_3+2\log n+L/(n^2-1)$, where $\log^+$ here and below can be replaced by $\max(1,\log)$ when its argument is positive. Together with (3) and the equality of archimedean absolute values, this proves (4). [A. Ghadermarzi, *Multiples of integral points on Mordell curves*, Acta Arith. **211** (2023), 121–159, Lemma 4.2](https://arxiv.org/pdf/2204.10950).

## 2. An elliptic logarithm over a field of bounded degree

We use the fixed curve $B_1$ throughout this step. There are effective absolute constants $C_4,c_0>0$ such that
$$
        |h(x(U))-2\widehat h(U)|\le C_4,\qquad
        \widehat h(P)\ge c_0.                                     \tag{6}
$$
The first bound holds for all algebraic points of $B_1$ different from the identity. For example the duplication map of the fixed curve, on the projective line, has degree four and fixed rational coefficients and nonzero resultant. The standard two-sided resultant height inequality for this map, telescoped over its iterates, gives $C_4$ effectively. For the second bound, all points of degree at most six with $\widehat h\le1$ have bounded $x$ height by the first bound. Their $x$ coordinates can be enumerated from the height bound on their primitive minimal polynomials; adjoining their two possible $y$ values still gives a finite list. For an explicit termination argument classify the finite list as follows. Iterate duplication on each point until it either repeats (torsion) or its $x$ height exceeds $C_4+1$ (positive canonical height). For torsion points the first alternative eventually occurs, while for a nontorsion point the second must occur by the convergence defining $\widehat h$. One can discard torsion that happens also to meet a looser initial height cutoff. The bound $h(x([2^k]P))>C_4+1$ gives $2\widehat h(P)>4^{-k}$. Together with $1$ outside the list this yields an effective positive $c_0$.

We can assume $L\le n^2$, since otherwise (1) follows immediately with an absolute adjustment. By (4)–(6), $\widehat h(P)\le C_5 n^2$. Fix an embedding into the complex numbers, and a basis $\omega_1,\omega_2$ of the period lattice of $B_1$. Choose principal elliptic logarithms $z_P,z_Z$ in the fundamental parallelogram centered at zero. There exist rational integers $l_1,l_2$ with $|l_i|\le C_6 n$ such that
$$
                      z_Z=nz_P+l_1\omega_1+l_2\omega_2\ne0.        \tag{7}
$$
Indeed reduce $nz_P$ into the same parallelogram. The form is nonzero because $P$ has infinite order.

Apply the two-period archimedean elliptic logarithm estimate of Bosser–Surroca, Theorem 4.2 (their direct specialization of S. David, Theorem 2.1). Use the two algebraic points $P$ and the rational nonidentity torsion point $(-1,0)$, with coefficients $n$ and zero. Then the theorem's parameter $r$ is $1$, its field degree is at most six, its coefficient bound is $O(n)$, and its height product is $\max(1,\widehat h(P))$. Its other height-dependent factor is at most $C_7(\log(2n))^6$ since $\widehat h(P)\le C_5n^2$. Using their estimate for both periods in (7) gives, after adjusting a fixed effective constant,
$$
       -\log|z_Z|\le C_8(\log(2n))^8\max(1,\widehat h(P)).
$$
The implied constant comes from a fixed elliptic curve over $\mathbf Q$, the fixed number of inputs, and their extension degree bound; the discriminant, units, regulator and Mordell–Weil rank of $K$ do not enter this two-period linear form. The Weierstrass function on the compact fundamental parallelogram is bounded in absolute value by a fixed constant times $|z|^{-2}$ away from the lattice point zero, with its usual matching pole at zero. We therefore have
$$
     \log\max(1,|x(Z)|)\le C_9(\log(2n))^8\max(1,\widehat h(P)).
                                                                    \tag{8}
$$
[The original explicit lower bound, S. David, *Minorations de formes linéaires de logarithmes elliptiques*, Mém. Soc. Math. France **62** (1995), Th. 2.1](https://www.numdam.org/item/10.24033/msmf.376.pdf). [V. Bosser and A. Surroca, *Upper bound for the height of $S$-integral points on elliptic curves*, Th. 4.2 and the local comparison following (7)–(9)](https://arxiv.org/pdf/1208.2693).

Finally, all archimedean conjugates of $x(Z)$ have the same absolute value by (2). From (3), (6), and (8) we obtain
$$
 2n^2\widehat h(P)\le C_4+L+
                C_9(\log(2n))^8\max(1,\widehat h(P)).             \tag{9}
$$
Since $\widehat h(P)\ge c_0$, there is an effectively computable absolute $n_0$ beyond which the last summand is at most $n^2\widehat h(P)$. Then $c_0 n^2\le L+C_4$. Below $n_0$ enlarge the absolute constant. Substituting (3) proves (1).

For an actual $p>37$ with $p^a\mid m'$, (1) requires $p^{2a}\le A(1+\log H)$. In particular the original marked point has full $p^h$ Kummer translation group over the division field and quadratic abelian extensions at every layer, whenever $p^2>A(1+\log H)$, by the [joint Kummer theorem](./2026-12-08-joint-kummer-images-and-distinct-realized-obstructions-of-the-original-mordell-marks.md). For integral $J$ this removes the possible rational divisibility at a sufficiently large isolated $p$. An original exceptional prime with a primitive mark is still compatible with this consequence.