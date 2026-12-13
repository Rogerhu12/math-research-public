# Centered integer coordinates for the original jet class and the obstruction from the three two-torsion poles

Use the native finite jet quotients $C_H=J_H/M_H$ of the [exact order theorem](2026-12-13-a-sharp-square-root-set-of-actual-endomorphisms-and-the-exact-exponential-growth-of-the-global-original-jet-class.md) for $A:y^2=x^3+225$. The set $S$ of discarded rational primes is finite, contains the fixed exclusions, and can be enlarged arbitrarily. Normalize the original primitive function to $g=G/\sqrt{-3}$, which has rational coefficients in $t=-x/y$. Define odd positive integers
$$
 b_n=\prod_{\substack{p\notin S,\ p\ {\rm split}\\p-1\mid n}}
             p^{4(1+v_p(n))},\qquad n\ge1.
$$
There is a unique integer series $R_S(t)=\sum_{n\ge1}r_n t^n$ such that
$$
      |r_n|\le(b_n-1)/2,\qquad
      [R_S\bmod t^{H+1}]=[g_H]\quad\hbox{in }C_H\quad(H\ge1).        \tag{1}
$$
The comparison is in the ordinary Néron coordinate itself. In particular these are consistent integer representatives of the **same original class** at every depth. Multiplication by $\sqrt{-3}$ restores the original normalization and preserves the order, since it is an $S$-unit.

The digits satisfy $\log(1+|r_n|)\ll_\epsilon n^\epsilon$ for every $\epsilon>0$. Their sizes are tight in natural density: for every $\epsilon>0$ there is a fixed $B$ with $\overline{\mathrm{dens}}\{n:|r_n|>B\}<\epsilon$. If all primes up to $y$ are in $S$ then
$$
 \overline{\mathrm{dens}}\{n:r_n\ne0\}
      \ll(\log y)^{-\delta}(\log\log y)^{-1/2},
 \qquad \delta=1-\frac{1+\log\log2}{\log2}>0.                        \tag{2}
$$
Furthermore $R_S$ is either zero or has complex convergence radius exactly one and infinitely many nonzero digits. In the latter case its coefficients are either eventually periodic or the entire unit circle is a natural boundary. The zero alternative is equivalent to the absence outside $S$ of ordinary marks with $d_p(G)<4$.

## Exact digits in the integral lattice

Put $J_H^{\mathbf Q}=t\mathbf Z[1/S][t]/(t^{H+1})$ and $M_H^{\mathbf Q}=M_H\cap J_H^{\mathbf Q}$. At a split rational prime $p\notin S$, both completed ordinary images in the native coordinate are $(\sigma_u-1)^4J_{H,p}$, for the same positive integer $u$ primitive modulo $p^2$. The endomorphism $[u]$ acts by a rational integral expansion and the curve has rational coefficients. Thus these two conditions on rational jets coincide. There is no condition at an inert prime. Intersection with a rational lattice and localization commute here, either by flatness applied to the kernel of the quotient map, or by the elementary local membership criterion for finitely generated modules.

Truncation $M_n^{\mathbf Q}\to M_{n-1}^{\mathbf Q}$ is onto, as can be checked at each prime with the image just described. Its intersection with the top term $t^n\mathbf Z[1/S]$ equals $b_n t^n\mathbf Z[1/S]$. Indeed locally $(\sigma_u-1)^4$ is triangular with nonzero diagonal in the fraction field. An output vanishing through degree $n-1$ has an input vanishing through that degree. Its leading coefficient at $n$ is therefore precisely a multiple of $(u^n-1)^4$, and every such multiple occurs. Its valuation is $4(1+v_p(n))$ when $p-1\mid n$ and zero otherwise.

Inductively lift the known difference between $g$ and its truncated representative from $M_{n-1}^{\mathbf Q}$ to $M_n^{\mathbf Q}$. Subtracting this lift and the preceding digits leaves one coefficient in $\mathbf Z[1/S]/b_n\mathbf Z[1/S]=\mathbf Z/b_n$. All possible lifts give the same coefficient in this ring. Take its unique integer in the interval of (1). This proves existence and uniqueness, and shows $r_n=0$ whenever $b_n=1$. In particular only multiples of six can occur. The same coordinate construction applies to every compatible rational jet class.

We have $\log b_n\le4(\tau(n)\log(n+1)+\log n)$, since a prime in the product arises from a divisor of $n$ shifted by one. The divisor bound proves the stipulated uniform growth. For (2), a nonzero digit requires a divisor $p-1$ with $p>y$; apply the upper bound of Theorem A(i) in [Ford, *Integers divisible by a large shifted prime*](https://www.ford126.web.illinois.edu/wwwpapers/divshift.pdf). To obtain tightness for fixed $S$, first remove an arbitrarily small upper-density set by bounding all these primes by a fixed $y$. Next remove the multiples of $p^a$ for the finitely many remaining primes, at cost at most $\sum_{p\le y}p^{-a}$. On the remaining indices $b_n$ is bounded in terms of $a,y$. This proves the assertion without an assumption on the distribution of the original class.

## Why a nonzero polynomial cannot represent the original class

Suppose $R_S=P$ is a nonzero polynomial. Then $P$ is a polynomial in $t^6$ with zero constant. At every sufficiently large split marked $p$, the centered fourth inverse of $P-g$ by a primitive unit is integral. Indeed its jets can all be divided integrally, and their unique fraction-field preimages are compatible. In the unramified ordinary coordinate, the integral series is a measure. Pair its fourth difference with the characteristic function of the units: this test is invariant under multiplication by the primitive unit, so the pairing is zero. The unit mass of $g$ itself is zero since $d_p(G)\ge2$. The unit mass of $P$ must therefore vanish. Averaging over the first connected kernel, and using $P(0)=0$, gives the exact algebraic equality
$$
                   \sum_{U\in A[\pi]}P(t(U))=0.                      \tag{3}
$$
Here $\pi$ is the connected CM generator. The evaluation is defined since the only poles of $t$ are the three nonidentity points of order two. Formula (3) holds at infinitely many prime ideals and may be read after any complex embedding.

Write $j=\deg_t P\ge6$, so $6\mid j$. In additive complex coordinates the leading polar coefficients of $P(t)$ at these three points are equal and nonzero. The parameter has a simple pole at each of the points, and $\mu_6$ acts transitively on them. The transformation $t([u]Z)=u t(Z)$ shows equality of the order-$j$ coefficients since $u^j=1$. Normalize the lattice as $\Lambda=\Omega\mathcal O_K$. For $k\ge3$ use $E_k(z)=\sum_{\lambda\in\Lambda}(z+\lambda)^{-k}$. It has leading polar coefficient one. For $k=1,2$ the same principal parts can be represented by the completed Weierstrass zeta function and its holomorphic derivative with opposite sign, with any constant discrepancy absorbed in a constant. In detail, $E_1^*(z)=\zeta_\Lambda(z)-c\bar z$ on this equianharmonic lattice, and $E_2=-\partial_zE_1^*$ is elliptic. The partial fraction sum of the simple-pole terms is elliptic meromorphic since their residues sum to zero. Subtract all principal parts to leave a constant.

For $k\ge3$, direct reindexing gives
$$
       \sum_{U\in A[\pi]}E_k(U-T)=\pi^kE_k(-\pi T).
$$
For $k=1$ the same identity with factor $\pi$ holds for the completed zeta function. Indeed the difference of the two sides as functions of the variable translated by $U$ has no singularities, and its antiholomorphic derivatives cancel by $\pi\bar\pi=N\pi$. It is periodic and odd, hence zero. Differentiating gives the identity at $k=2$. The three marked points $T$ are permuted by $[\pi]$ since $p$ is odd, so the coefficient values on the right lie in fixed finite sets. The constant term contributes $O(p)$. Thus the left side of (3) is
$$
           C\,\pi^j+O(|\pi|^{j-1}+p),
 \qquad
 C=c_j\sum_{0\ne T\in A[2]}E_j(-T)
   =c_j(2^j-1)\sum_{\lambda\in\Lambda\setminus\{0\}}\lambda^{-j},
$$
where $c_j\ne0$ is the common leading pole coefficient. The last lattice sum is nonzero: up to the nonzero factor $6\Omega^{-j}$ it equals the absolutely convergent Hecke Euler product for the ideal character $(a)\mapsto (a/|a|)^{-j}$ at $s=j/2>1$. The units act trivially, and the field has class number one. As $|\pi|=\sqrt p$ this contradicts (3). Only the zero polynomial is possible.

By (1), vanishing is equivalent to every class $[g_H]$ vanishing; the support description of the exact order theorem gives the asserted equivalence. If $R_S\ne0$ it has infinitely many nonzero integer coefficients, and their subexponential bound gives radius exactly one. By the [Pólya–Carlson theorem and Fatou's rational denominator lemma](https://people.math.ethz.ch/~airibar/Polya_Carlson.pdf), it has a natural boundary or is rational with denominator dividing a power of $1-t^m$ for some $m$. In the rational case its coefficients on each residue class modulo $m$ are eventually polynomial. A nonconstant polynomial on one residue class costs positive density for arbitrarily large absolute values. Tightness prohibits this, proving eventual periodicity. These alternatives compress the archimedean coordinates of the whole class; to force the desired infinitude one would still need to exclude the identically zero representative after every finite enlargement of $S$.
