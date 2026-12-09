# The regulator of the original two-division cubic field and the entire exceptional level

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $H=h(J)$, $D=\operatorname{den}J$. Suppose the three nonzero points of $E[2]$ are conjugate, and let $F$ be the field of definition of one of them. It has degree three. Write $\Delta_F=|\operatorname{disc}F|$, $h_F$ for its ordinary class number, $R_F$ for its ordinary regulator, $R=1+R_F$, and $r\in\{1,2\}$ for its unit rank. These invariants are independent of which of the three conjugates is chosen. The hypothesis holds whenever an original nonsplit-normalizer prime $p>37$ is present: a rational 2-point would give a rational cyclic 2-isogeny, excluded by the rational-isogeny theorem used in [the original isogeny-star result](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md).

With absolute effective constants one has
$$
 H\ll R\,B\log(2+R B),\qquad B=\log(2\Delta_F D).                \tag{1}
$$
In particular if $J$ is integral and $p^a$ is any actual attained Cartan level, then
$$
 p^a\ll R^{1+1/r}\log(2+R).
                                                                    \tag{2}
$$
This includes an isolated first layer for arbitrary rotation field and all own-prime reduction types. For integral $J$, given any $r$ multiplicatively independent units in the **actual** cubic field of heights at most $L$, we also have $p^a\ll(1+L)^{r+1}\log(2+L)$. Thus, for fixed $\epsilon>0$, units of heights all at most $p^{1/(r+1)-\epsilon}$ exclude the original $p$ once it is sufficiently large. For example, if $F$ is isomorphic to the field of $x^3+u x+1$ for an integer $u\ge1$, then every original $p^a$ of an integral $J$ satisfies
$$
             p^a\ll (\log(2+u))^2\log(2+\log(2+u)).
                                                                    \tag{3}
$$
No bound for the rank of any companion elliptic curve enters these assertions.

The underlying linear dependence on $R_F$ is inspired by Héctor Pastén's September 2026 preprint, *Power-saving bounds for Thue–Mahler and Mordell equations*, Theorem 1.7 and §§2–4. We give the needed archimedean argument directly for the invariant cubic. This keeps its precise field and works with arbitrary denominators. The only transcendence estimate used below is the published Baker–Wüstholz bound for complex linear forms in logarithms. [Pastén, v2](https://arxiv.org/pdf/2608.23559) · [Baker–Wüstholz, *Logarithmic forms and group varieties*, J. Reine Angew. Math. 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19).

## 1. A monic integral polynomial in the actual field

Fix rational Weierstrass invariants $c_4,c_6,\Delta$. Let $b$ be the signed sixth-power-free integer representing the class of $-1728\Delta$, so the curve $Y^2=X^3+b$ contains the rational image $(x,y)=(w^2c_4,w^3c_6)$ of the invariant point, for some $w\in\mathbf Q^\times$. We have $J=-1728x^3/b$. Let $t>0$ be the least common parameter making $X=t^2x,\ Y=t^3y$ integral, so that $x$ has square denominator $t^2$. Indeed negative $x$-valuation on this integral short equation implies $2v(y)=3v(x)$. At every $q\mid t$,
$$
        6v_q(t)=v_q(1728)-v_q(b)-v_q(J).
$$
Hence $6\log t\le\log1728+\log D$, and $k=b t^6\ne0$ is an integer with $Y^2=X^3+k$.

For $q\ge5$ not dividing $D\Delta_F$ the original curve is potentially good and inertia acts trivially on its three 2-lines. To see the latter assertion even when $F$ is not normal, the inertia permutations on the three cosets of its point stabilizer encode the ramification of all places over $q$; unramifiedness of $F$ makes every such orbit a singleton. The finite geometric inertia on the 2-adic module has determinant one and lies in $1+2M_2(\mathbf Z_2)$. Each of its elements squares into the torsion-free $1+4M_2(\mathbf Z_2)$; a determinant-one involution in characteristic zero is scalar. Over the maximal unramified base a good model is therefore obtained with ramification degree at most two. Its discriminant change gives $12\mid e\,v_q\Delta$ with $e\mid2$, hence $6\mid v_q\Delta$. It follows that $q\nmid b$. As $v_q(b)\le5$ at every prime,
$$
            \log(2|b|)+\log(2|k|)\ll \log(2D\Delta_F)=B.         \tag{4}
$$
This argument also covers the primes at which a nonminimal quadratic twist was originally presented.

Take
$$
               g(Z)=Z^3-3XZ+2Y,\qquad |\operatorname{disc}g|=108|k|.
$$
On the completed-square short model of $E$ the three 2-abscissas $x_i$ are the roots of $x^3-(c_4/48)x-c_6/864$. Hence the roots $\theta_i=-12tw x_i$ of $g$ generate exactly the three conjugates of $F$. A preliminary rational translation of the abscissa in passing to the short model leaves its field of definition unchanged. In particular $g$ is irreducible. This is why the ordinary regulator in (1) belongs to the original 2-division field.

## 2. A logarithm of a ratio of conjugate derivatives

Set $M_0=\max(3,|X|,|Y|)$ and $\gamma=g'(\theta_1)\in\mathcal O_F$ after labeling. Its norm has absolute value $108|k|>1$. Put $\ell=\log(108|k|)$. For an algebraic number $\beta\in F^\times$, let $\lambda(\beta)\in\mathbf R^{r+1}$ denote its vector of archimedean log absolute values, doubling the coordinate for a conjugate complex pair. Consider the multiplicative group $\mathcal G=\mathcal O_F^\times\langle\gamma\rangle$. Its archimedean log image is a full lattice of covolume $R_F\ell$ in this coordinate system: choose a system of fundamental units and $\gamma$, then replace one row of their log matrix by the sum of its rows. The unit columns have sum zero and the last column has sum $\ell$. The kernel consists of roots of unity, since the norm gives the exponent of $\gamma$.

For all $\beta\in\mathcal G$, $\|\lambda(\beta)\|\asymp h(\beta)$ with absolute constants and any fixed Euclidean norm. All finite valuations of $\beta$ have the same weak sign since $\gamma$ is integral and the remaining factor is a unit. Consequently three times $h(\beta)$ is the larger of the sums of the positive and the absolute negative archimedean log coordinates. Each nonzero lattice vector has norm bounded below effectively, by the positive lower bound for the Weil height of non-roots of unity of degree at most three. This last bound follows, for example, by listing bounded-height primitive minimal polynomials and using Kronecker's theorem.

By Minkowski's second theorem take independent lattice vectors $v_1,\ldots,v_{r+1}$, attained at the successive Euclidean minima, with $\prod_i\|v_i\|\ll R_F\ell$. Choose lifts $\beta_i\in\mathcal G$. The index $d$ of their span in the full lattice is bounded absolutely, by Hadamard divided by its covolume. Write $d\lambda(\gamma)=\sum_i b_i v_i$. Cramer's rule gives
$$
 |b_i|\ll {\|\lambda(\gamma)\|\over\|v_i\|}\ll \log(2 M_0),\qquad
 \prod_i\max(1,h(\beta_i))\ll R\ell.                            \tag{5}
$$
Indeed roots of the monic $g$ have absolute value at most $1+3|X|+2|Y|$. Their derivatives are bounded by a fixed power of $2M_0$, and the nonzero integral norm of their product likewise bounds the reciprocal of each. The root of unity relating $\gamma^d$ to $\prod\beta_i^{b_i}$ has bounded order.

Order the three roots so that $|\theta_2-\theta_3|$ is the smallest distance. The two other distances are comparable within a factor two, by the triangle inequality, and are $\gg |X|^{1/2}$. For the latter, the diameter of the three roots is at least their largest absolute value since their sum is zero, and $|3X|=|\sum_{i<j}\theta_i\theta_j|\le3\max|\theta_i|^2$. Write $\sigma_i:F\hookrightarrow \mathbf C$ for $\theta_1\mapsto\theta_i$. Then
$$
 \eta={\sigma_2\gamma\over\sigma_3\gamma}
      =-{\theta_2-\theta_1\over\theta_3-\theta_1},\qquad
 0<|1+\eta|
       ={|\theta_3-\theta_2|\over|\theta_3-\theta_1|}
       \ll {|k|^{1/2}\over |X|^{3/2}}.                          \tag{6}
$$
This uses the product of the three distances, $\sqrt{108|k|}$. Cases $|X|\le2$ or $|1+\eta|\ge1/4$ already give $\log M_0\ll\log(2|k|)$ using $Y^2=X^3+k$. If $\eta$ is torsion, it lies in the splitting field of $g$, of degree at most six. The finitely many possible roots of unity other than $-1$ give the same conclusion with a uniform constant.

In the remaining case take an even bounded multiple $d'$ of $d$ killing the root-of-unity factor in (5). Then $\eta^{d'}\ne1$ is a product of the at most three ratios $\sigma_2\beta_i/\sigma_3\beta_i$ with integer exponents $O(\log(2M_0))$. Their heights are at most $2h(\beta_i)$; all belong to the same number field of degree at most six. For precision, the published Baker–Wüstholz theorem used here says that for a nonzero complex linear form $\Lambda=\sum_{i=1}^{n}b_i\log\alpha_i$ in a number field of degree $d$, with $B_0=\max(3,|b_1|,\ldots,|b_n|)$ and $h'(\alpha_i)=\max(h(\alpha_i),|\log\alpha_i|/d,1/d)$,
$$
 \log|\Lambda|>-18(n+1)!\,n^{n+1}(32d)^{n+2}\log(2nd)
       \left(\prod_i h'(\alpha_i)\right)\log B_0.
$$
We use $d\le6$ and at most four logarithms, including $\log(-1)$; the extra height is bounded absolutely. This exact formulation is also given by Wüstholz in his own [*One Century of Logarithmic Forms*, §5, pp. 5–6, in *A Panorama in Number Theory* (2002)](https://nzdr.ru/data/media/biblio/kolxoz/M/MT/Wustholz%20G.%20%28ed.%29%20A%20panorama%20of%20number%20theory%2C%20or%2C%20The%20view%20from%20Baker%27s%20garden%20%28CUP%2C%202002%29%28ISBN%200521807999%29%28O%29%28374s%29_MT_.pdf). It implies
$$
 -\log|1-\eta^{d'}|\ll R\ell\log(2+\log M_0).
$$
Explicitly, if the left-hand expression is large and positive, take principal complex logarithms of the displayed ratios and subtract an integral multiple of $2\log(-1)$ to obtain the logarithm near zero of their product. The extra integer is $O(1+\sum|b_i|)$. This linear form is nonzero. Each logarithmic-height parameter in the theorem is bounded above by a constant times $\max(1,h(\beta_i))$, and the degree, number of logarithms and torsion exponent are bounded. Terms with argument one may be discarded. The usual comparison $|e^z-1|\asymp|z|$ near zero gives the displayed form of the bound. When $|1+\eta|<1/4$, factorization at $-1$ gives $|1-\eta^{d'}|\ll |1+\eta|$ with an absolute constant. Combining with (6) yields
$$
 \log M_0\ll R\ell\log(2+\log M_0).
$$
Here $Y^2=X^3+k$ bounds $\log M_0$ by $O(\log(2+|X|)+\ell)$ also if $X$ is negative. The elementary inversion of $z\le A\log(2+z)$ gives $\log M_0\ll R\ell\log(2+R\ell)$. Finally $J=-1728X^3/k$, and (4) proves (1). This proof takes no bound for generators of an unknown integral order and uses ordinary units of the maximal order of $F$.

## 3. The original levels and units of the cubic field

For any finite collection $T$ of original attained levels $p^{a_p}$, put $N=\prod_{p\in T}p^{a_p}$ and let $d_T$ be the actual degree of the compositum of their quadratic Cartan fields. The [original integral period lattice theorem, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) gives $N\ll d_T(1+H+\log d_T)$ for arbitrary $J$. Thus (1) bounds their product by
$$
        N\ll d_T\left(\log(2d_T)+R B\log(2+RB)\right).           \tag{7}
$$
In particular for a single prime $d_T=2$ throughout, irrespective of its rotation field.

For integral $J$, $B=\log(2\Delta_F)$. Every non-torsion unit $\alpha\in F$ generates the degree-three field, and
$$
 \log\Delta_F\le \log|\operatorname{disc}\mathbf Z[\alpha]|
                  \le 12h(\alpha)+\log 64.
$$
The last inequality follows by bounding each factor $|\alpha_i-\alpha_j|$ by $2\max(1,|\alpha_i|)\max(1,|\alpha_j|)$ for the three conjugate pairs. The log lattice of the units in the hyperplane of coordinate sum zero has covolume $\sqrt{r+1}\,R_F$. Minkowski's first theorem gives a non-torsion unit of height $\ll R^{1/r}$. Hence $\log(2\Delta_F)\ll R^{1/r}$ and (7) proves (2). Equivalently original first layers with $p\to\infty$ require $R_F\gg(p/\log p)^{r/(r+1)}$; the same applies with $p^a$ in place of $p$. If $r$ independent proposed units all have height at most $L$, their log lattice has covolume $O((1+L)^r)$ and finite index in the full unit lattice. Thus $R_F\ll(1+L)^r$ and the displayed small-unit consequences follow. In the example (3) the cubic has one real root, no rational root and constant term one. That root is a non-torsion integral unit of height $O(\log(2+u))$. The example supplies a test on the original field; the theorem assumes no existence of an exceptional prime in that family.

There is also a class-number consequence preserving an actual contact. Landau's effective fixed-degree bound $h_F R_F\ll \sqrt{\Delta_F}\log^2(2\Delta_F)$ for cubic fields follows from the analytic class number formula and [Louboutin, *Canadian Journal of Mathematics* **53** (2001), Theorem 1(1), p. 1195](https://doi.org/10.4153/CJM-2001-045-5): the residue in degree $m>1$ is at most $(e\log\Delta_F/(2(m-1)))^{m-1}$. For $m=3$ this is $O(\log^2(2\Delta_F))$, for either signature. It gives for integral $J$
$$
 H\ll {\sqrt{\Delta_F}\log^4(2\Delta_F)\over h_F}.              \tag{8}
$$
The positive lower bound for $R_F$ follows from bounded-degree Northcott for the shortest unit together with Minkowski's second theorem, so $R\ll R_F$. If the same original $p^a$ has a positive nontriple $v_pJ$ or quartic defect $v_p\Delta_{\min}\in\{3,9\}$, its respective [cubic](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md) or [quartic](R2119-sharp-gaussian-contacts-and-the-missing-quadratic-depth-two-obstruction.md) contact estimate gives $H\gg p^a\log p$ with absolute effective constants for sufficiently large $p$. In the cubic case the fractional contact $v_pJ/3-a$ is at least $1/3$, in the Gaussian case the half-integral contact is at least $1/2$. Thus $h_F p^a\log p\ll \sqrt{\Delta_F}\log^4(2\Delta_F)$ in either case. The unconditional level bound (2) also applies when neither contact occurs.

Known discriminant-only tests must still be imposed. In particular [R1837](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) already bounds the level in terms of the ramified support, and [R2090](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) has stronger discriminant exponents for its eligible quadratic fields. The new inputs in (1), (2), (7) and (8) are the regulator, small units, or class number of the actual 2-division cubic field. Nothing proved here bounds that regulator uniformly for all original curves, and the unrestricted isolated prime remains open.