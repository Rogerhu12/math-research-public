# R2345 — The least genus of an everywhere locally soluble curve in a product of two usual torsors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-least-genus-of-an-everywhere-locally-soluble-curve-in-a-product-of-two-usual-torsors.md)。以下保留全部证明正文。

# The least genus of an everywhere locally soluble curve in a product of two usual torsors

Let $E/\mathbf Q$ be any elliptic curve, including the CM and non-CM rank-two candidates. Take two usual classes $\xi,\eta\in\Sha(E/\mathbf Q)$ of odd order. Write
$$
                 Y=T_\xi\times T_\eta,\qquad H=\langle\xi,\eta\rangle .
$$
Consider smooth projective geometrically integral curves **embedded** over $\mathbf Q$ in $Y$. The least possible genus is
$$
       g_{\min}(Y)=
          \begin{cases}
             1& H\text{ cyclic},\\
             1+|H|& H\text{ noncyclic}.
          \end{cases}                                                     \tag{1}
$$
The answer is unchanged if both projections must be nonconstant and the curve must have points over **every** completion. In the noncyclic case the upper bound holds for a positive proportion of integral sections of a specific line bundle, in growing coefficient boxes. Neither a singular image of lower geometric genus nor an arbitrary pair of maps from a smooth curve is required to obey the lower bound in (1).

In particular, for $n=p^e$ and positive even usual divisible corank there always exist locally soluble pairs of exponent dividing $n$ admitting no smooth geometrically integral curve of genus $\le n^2$. Every pair admits such an everywhere locally soluble curve of genus at most $n^2+1$. We give the exact proportion of extremal pairs below.

## The intersection lattice

As in the [two-torsor calculation](../notes/2026-12-12-an-exact-index-formula-on-two-locally-soluble-genus-one-curves-and-counting-the-maximal-defects.md), every rational divisor has a symmetric integral matrix
$$
                       M=\begin{pmatrix}i&u\\u&j\end{pmatrix}
$$
whose two rows belong to
$$
          \Lambda=\ker(\mathbf Z^2\to H),\qquad (a,b)\mapsto a\xi+b\eta .
$$
This description uses $\operatorname{End}_{\mathbf Q}E=\mathbf Z$ even in the CM case. Conversely such matrices descend to actual line bundles, since $Y$ has points everywhere locally. Over an algebraic closure the self-intersection is $2\det M$ by the two coordinate classes and the normalized diagonal class of square $-2$. The canonical bundle is trivial. A smooth integral curve of genus greater than one thus satisfies
$$
        g-1=\det M\in |H|\mathbf Z_{>0},                                  \tag{2}
$$
since the row lattice is contained in a lattice of index $|H|$.

There are no curves of genus zero, by either projection. A genus-one subcurve, after choosing a geometric origin, would be a translate of an elliptic subgroup by rigidity. Its subgroup is defined over $\mathbf Q$ since it is the translation stabilizer. A nonzero projection makes the subgroup isogenous over $\mathbf Q$ to $E$. Composing a dual isogeny with both projections gives a nonzero integer column, which can be divided by its content without changing the subgroup image. Thus the subgroup is the kernel of a primitive integer row on $E^2$. The corresponding pushout of $Y$ has a rational point, the image of the given translated subgroup as a point on the quotient. This puts a primitive row in $\Lambda$, forcing $H$ cyclic.

## Coordinates and the cyclic case

Smith reduction of $\Lambda$ gives integral unimodular coordinates for which the two classes $\alpha,\beta$ generate a direct sum of orders $a\mid b$ with $ab=|H|$. These coordinate changes act by actual isomorphisms between the corresponding torsors under the square, as seen by applying the matrix to the translation cocycle. In the cyclic case the product becomes $E\times T_\beta$. For each multiple $m$ of $b$ there exists a map $T_\beta\to E$ with linear part $[m]$ because $m\beta=0$. Its graph is an everywhere locally soluble embedded genus-one curve. Upon returning to the original coordinates the two projection degrees are nonzero for all but at most two values of $m$. This proves the first case of (1).

## A linear system in the noncyclic case

Now $3\le a\mid b$ by oddness. On the two torsors in Smith coordinates take actual line bundles of the exact degrees $a,b$, respectively. They exist by local solubility and the global Brauer injection. Write $\mathcal L$ for their external tensor product. It is very ample of dimension of sections $N=ab$, and its divisors have arithmetic genus $N+1$. Every smooth geometrically integral member is ample and has nonconstant projections also after undoing the change of coordinates. We prove that positive density of sections suffices for smoothness, geometric integrality and local solubility simultaneously.

First the non-geometrically-integral divisors in $|\mathcal L|$ have codimension at least two. Work geometrically on the abelian surface, writing $L$ for the numerical class of $\mathcal L$. All effective classes are nef, by translating to test intersections. In decompositions $L=D+D'$ into nonzero effective classes only finitely many numerical classes occur. Indeed the intersection with $L$ is bounded, and the orthogonal space to $L$ is negative definite, so $D^2\ge0$ bounds the orthogonal component. A positive-square effective divisor is ample by the index theorem and the absence of negative curves. A geometrically irreducible reduced component of square zero is a smooth elliptic translate by adjunction and the absence of rational curves. An effective divisor of square zero is therefore a sum of parallel elliptic translates, since two distinct elliptic directions meet positively.

If all components are ample, choose one and put all remaining components, with multiplicities, in the other summand. This includes the nonreduced case. Both summands are ample. For a fixed pair of numerical classes the first line bundle varies in dimension at most two and determines the second. Kodaira vanishing and Riemann–Roch give a dimension bound
$$
                2+(D^2/2-1)+((D')^2/2-1)=N-D\cdot D'.
$$
Here $D\cdot D'\ge3$. Otherwise the index theorem and the even positive squares imply both squares and the intersection are two, contradicting $N\ge9$. Thus the bound is at most $N-3$ in a projective space of dimension $N-1$.

If there is an elliptic component $H_0$, its translates vary in dimension one for a fixed numerical class. Indeed other curves numerically equivalent to it have intersection zero with it and hence the same direction. Put $D'=L-H_0$. When $D'$ is ample the dimension is at most
$$
                  1+((D')^2/2-1)=N-L\cdot H_0\le N-3.
$$
The last inequality follows by a nonconstant projection of $H_0$ and the two degrees $a,b$. Otherwise $D'$ consists of $s$ parallel elliptic translates. Its line bundle is the pullback of a degree $s$ line bundle from the elliptic quotient with connected fibers, so has $s$ sections. The dimension bound is $s$. Here $N=s(H_0\cdot H_1)$ for a component $H_1$ of $D'$ and $H_0\cdot H_1=L\cdot H_1\ge3$. Thus $s\le N/3\le N-3$. This proves the codimension assertion including every possible decomposition.

## Local solubility sieve

Choose a rational basis of sections and use integral coefficients in this basis. Away from finitely many primes spread out the smooth projective surface, the bundle, the complete linear system and the universal divisor. The bad cone of geometrically nonintegral members, including the zero vector, is contained in the common zero scheme of two relatively prime integral polynomials in the coefficients. Indeed the cone is closed by openness of geometric integrality in the flat projective family off the vertex, and has codimension at least two as just proved. One can choose a first equation and then a second avoiding all its irreducible factors. The containment holds also in the good residue characteristics after deleting finitely many more primes, by constructibility and spreading out.

For large $\ell$ a geometrically integral reduced member in the special fiber has a smooth $\mathbf F_\ell$-point. Its normalization has genus at most $N+1$ and the number of geometric points over singularities is bounded by $2(N+1)$, since each singularity has at most one plus its delta invariant many branches. The Weil bound on the normalization suffices uniformly. Such a point lifts to $\mathbf Q_\ell$ by smoothness. For any of the remaining finitely many places choose a local point of the surface, possible by hypothesis. Very ampleness gives a hyperplane through the point cutting smoothly there. A neighborhood of its coefficients retains a local point by the implicit function theorem. At finite places the neighborhood may be scaled and shrunk to a congruence class of integral vectors. At the real place one can use an open cone of positive volume fraction.

The failure probability for the large primes is bounded locally by $O_{\mathcal L}(\ell^{-2})$ using the codimension-two equations. For the tail of the sieve use [Poonen and Stoll, Lemma 21, applying Ekedahl's theorem](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/PoonenStoll.pdf). The upper density of integral vectors where the two equations vanish together modulo some prime greater than $M$ tends to zero as $M\to\infty$. For finitely many primes the local restrictions and the real cone have the product density by lattice counting and the Chinese remainder theorem. The limiting product is positive since we have removed the small primes from the codimension-two sieve and used nonempty open conditions there. Finally the failure of smooth geometric integrality in characteristic zero is contained in a proper algebraic subset by Bertini and costs density zero. This proves the asserted positive lower density, finishing (1).

## The threshold for the ordinary group

Write $A_e=\Sha(E/\mathbf Q)[p^e]$ and $u_e=\dim_{\mathbf F_p}(p^{e-1}A_e)$. Among ordered pairs from $A_e^2$ the proportion with $g_{\min}=p^{2e}+1$ equals
$$
                     (1-p^{-u_e})(1-p^{1-u_e}).                           \tag{3}
$$
Indeed equality requires the two elements to generate a free rank-two subgroup over $\mathbf Z/p^e$. This is equivalent to independence of their two images under $p^{e-1}$, since every nonzero kernel in $(\mathbf Z/p^e)^2$ meets its socle. The images are uniform, proving the formula also when $u_e=0,1$.

For the fixed positive-sign rank-two candidates at the primes of known even usual divisible corank, the whole ordinary primary group is finite if and only if at some $e\ge1$ **every** such locally soluble pair admits an embedded curve of genus at most $p^{2e}$. In fact $u_e$ decreases to the usual divisible corank, and (3) is zero exactly for $u_e\le1$. It would already suffice that the proportion in (3) be strictly less than $(1-p^{-2})(1-p^{-1})$ at some thickness. The same sharp threshold holds when local solubility of the curve itself is imposed. No upper bound on that proportion at infinitely many primes is inferred from this construction.
