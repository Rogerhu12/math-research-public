# Protecting the leading graph from every lower Hecke degree at three

**Theorem (proved).** Use the setup of [the three-index separation theorem](R2119-three-fixed-hecke-indices-separate-the-whole-ideal-class-sum.md). Fix $a\ge0$. One can choose three odd indices $n$ prime to $6\operatorname{disc}K$ so the conclusion of that theorem holds with leading norm $3^{2a}n$, in the presence of any bounded number of extra lists of terms at norms
$$
                           3^k n,\qquad 0\le k<2a .
$$
The extra lists use the same class representatives but may translate either angular label by arbitrary constants in the label group, separately for each pair of classes and each graph. Bounded coefficients or unit phases in those terms need no compatibility with the leading list. The same doubling by a radial multiplier four and subtraction is allowed. As before one drops normalizers in applying the radial block bound.

In particular one may apply monic degree-$a$ polynomials in $T_3$ to both initial class columns before pairing with $T_n$, with lower coefficients given by bounded sums of translations in the **full** cyclic labels. Here translation includes the corresponding character scalar on the prime-to-three Fourier coordinates. This requires spherical level at three for the quaternionic model.

## 1. The local requirement

Only $a>0$ needs proof. Choose $\beta$ for each of the three selected graphs as in §1 of the cited theorem except that at three we prescribe an integral matrix of determinant valuation $2a$ satisfying the following open conditions.

* If three splits, all four matrix entries in the integral diagonalizing basis are units; take rows $(1,1)$ and $(1,1+3^{2a})$.
* If three is inert, require a primitive matrix; take $\operatorname{diag}(1,3^{2a})$ in an integral basis.
* If three is ramified, require the matrix to send the ramified line to a nonzero vector outside that line modulo three. In a basis with that line first take rows $(0,-3^{2a})$ and $(1,0)$.

Congruences modulo $3^{2a+1}$ suffice. At the other places keep the earlier choices, including avoidance of all preceding bad split places. The split condition at three, if present, already avoids that bad set. Thus $n=\mathrm{Nrd}(\beta)/3^{2a}$ is a positive integer prime to $6\operatorname{disc}K$. For the leading list the proof of the cited theorem still works: the argument at any odd ramified prime used just $\pi\beta\pi\ne0$ modulo that prime, which holds also in the third row.

## 2. Excluding lower lists

An identity of shifted projectivities against a graph $g=b_j y b_i^{-1}$ of lower norm still lifts over $\mathbf Q$ for all sufficiently large inert $p$, by the fixed intersection of two rational planes in §2 of the cited theorem. It gives $g t=r\beta$ and the fractional ideals
$$
                 X=(r)\mathfrak a_j^{-1},\qquad
                 Y=(t)^{-1}\mathfrak a_i,\qquad
                     \mathrm N(XY)=3^{k-2a}.
$$
As there, $X\beta Y$ is locally integral in the sense of multiplying by the local generators. This is impossible at three without even using the labels.

In the split case the four sums of valuations are nonnegative because all entries are units, so their total $2(k-2a)$ cannot be negative. In the inert case the local generators are powers of three times units and the matrix is primitive. In the ramified case remove rational powers and units, writing the remaining matrix as
$$
                         3^s\pi^e\beta\pi^f,\qquad e,f=0,1 ,
$$
where $\pi$ is a quadratic uniformizer and $2s+e+f=k-2a<0$. All four inner matrices before the scalar power are primitive: the two-sided one is nonzero modulo three by the prescribed line condition, and so the other three are nonzero as well. Since $s<0$ this again contradicts integrality.

Thus none of the lower graphs can coincide identically with the selected graph after shifts. For any translated labels the number of shift choices is still $O_K(\log^4p)$ per pair by the kernel bound of the cited theorem. Each nonidentity costs at most two directions. The leading rank argument survives.

## 3. Hecke interpretation

At a spherical three, $T_3 T_{3^k}=T_{3^{k+1}}+3T_{3^{k-1}}$ for $k\ge1$ by the lattice chain count. At coprime indices the operators multiply. They are adjoint on the two dual models by the inverse norm correspondence. Consequently the two monic polynomials and $T_n$ give coefficient one on $T_{3^{2a}n}$ and just lower lists as specified, since translations act on the column labels and commute with the Hecke operators acting on vectors. This proves the assertion.
