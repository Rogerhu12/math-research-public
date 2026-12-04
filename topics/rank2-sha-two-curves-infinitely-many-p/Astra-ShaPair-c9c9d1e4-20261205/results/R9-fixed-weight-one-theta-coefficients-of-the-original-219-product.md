# R9 — Fixed binary theta coefficients for the original complete 219 product

**状态：已证明，中间结果。** The arithmetic identity below holds for the original [R3](R3-the-four-colours-and-original-219-brandt-product.md) product. The product is taken modulo signs, which preserves its image modulo every odd power-residue subgroup. The proof works in both dyadic classes $Q=1,5\bmod8$ of the R3 family. The scope of the separate Siegel results R4–R8 is as stated there.

Let $Q$ be an R3 Gaussian auxiliary prime with $Q\equiv1\bmod4$, split in $k_3$ and inert in $k_{219}$. Thus $(-73/Q)=-1$, since $-219=(-3)73$ and $(-1/Q)=1$. In comparisons to the usual primary groups retain every original R31 study-prime and ray hypothesis. Set $u=Q\bmod8$ and $r\in\mathbf Z/584\mathbf Z$. Define $b_{u,r}(n)$ by the **fixed** rank-two theta functions
$$
 \sum_{n\ge0} b_{u,r}(n)e^{2\pi in\tau}
 =\sum_{\substack{A,M\in\mathbf Z\\3M\equiv-8r\ (73)}}
 \left(4\,{\bf1}_{A\equiv\pm3u,\ M\equiv\pm u,\ r\equiv\pm u\ (8)}-1\right)
       e^{2\pi i(M^2+73A^2)\tau}.
 \tag{1}
$$
These are integral linear combinations of weight-one theta components of the positive definite even lattice with underlying group $584\mathbf Z^2$ and quadratic form $M^2+73A^2$. Indeed fixing both coordinates modulo $584$ gives a coset theta component of this lattice in its dual, and the conditions and weight in (1) are constant on every such coset. The vector theta transformation by Poisson summation gives each combination modular on a common finite congruence subgroup, independent of $p,Q$.

In $\mathbf F_Q^\times/\{\pm1\}$ there is the identity
$$
 \boxed{\displaystyle
 \mathcal B_Q=
 \prod_{\substack{1\le L<73\sqrt3\,Q\\ Q\nmid L}}
       L^{\,b_{u,L\bmod584}(3\cdot73^2Q^2-L^2)} .}
 \tag{2}
$$
Signs are the only ambiguity. In particular the right side has the *actual* original index modulo any odd divisor of $Q-1$ for which the index map kills $-1$ (in particular every odd prime power dividing $Q-1$). Neither a Borcherds lift nor a CM period or leading scalar occurs. The family of binary theta functions is independent of $Q$ even though the coefficient indices and the multiplicative bases in (2) vary.

## Clearing the moving quaternion isogeny

Write $\mathcal J$ for the 48 unoriented integral pure quaternions of norm $219$, and $\beta$ for the $Q+1$ norm-$Q$ generators of R3(4). Quaternion conjugation is denoted by a bar. The map
$$
 (\beta,\{\pm J\})\ \longmapsto\ \{\pm J'\},\qquad
          J'=\bar\beta J\beta ,
 \tag{3}
$$
is a bijection onto the integral pure quaternions of norm $219Q^2$ primitive at $Q$, modulo signs. At odd $Q$ the Hurwitz order is the split matrix order and the bar is adjugation in this order. The matrix of $\beta\bmod Q$ has rank one. Since the polynomial $X^2+219$ of $J$ is irreducible mod $Q$, the image of $\beta$ is not $J$-stable. It follows that $\bar\beta J\beta$ modulo $Q$ is nonzero; its trace and determinant are zero and its kernel is the right kernel of $\beta$. The right kernels of the different normalized $\beta$ are all distinct and exhaust the projective lines. In fact the images of all normalized generators give the $Q+1$ distinct right ideals (R3 §3), and conjugating $\beta$ preserves the normalization and interchanges the image with the required kernel for its conjugate.

Conversely, primitive $J'$ of this norm has nonzero nilpotent reduction, so its image equals its unique kernel. Choose $\beta$ with this right kernel. Choose Smith bases in the domain and codomain for $\beta=\operatorname{diag}(1,Q)$ at $Q$; use the domain basis for both sides of $J'$. Its reduction has image and kernel equal to the second coordinate line, so
$$
 J'=\begin{pmatrix}Qa&Qb\\c&-Qa\end{pmatrix},
       \qquad c\in\mathbf Z_Q^\times.
$$
Its determinant is divisible by $Q^2$, hence $Q\mid b$. Now $J=\beta J'\beta^{-1}/Q$ is integral at $Q$ by this matrix. At every other prime $\beta,\beta^{-1},Q^{-1}$ are integral units where required, so $J$ is in the global Hurwitz order. It is pure of norm $219$ and recovers (3). Every integral pure Hurwitz quaternion is $A'i+B'j+C'k$ with ordinary integer coordinates (a half-integral Hurwitz quaternion cannot have real part zero).

At the dyadic place the argument $Q^{-1}J'=\beta^{-1}J\beta$ has square $-219$. The action of the normalized $\beta$ on the four-point old dyadic fibre is translation by $h(\beta)$: products of representatives $1+2t$ add their $t$ modulo the central units and $1+4O_2$, by R3(1),(5). Hence $c(Q^{-1}J')=c(J)+h(\beta)$, since either conjugation convention gives the same order-two translation. For an integral dyadic triple of square $-219$, R3(1) at $t=0$ gives colour zero precisely when its three coordinates are independently $\pm3\bmod8$. Here is a direct check. All three coordinates are odd since their squared sum is $3\bmod8$. Double the congruence $(-1+3J)/2\equiv v\bmod4O_2$. If $v$ is an integral Hurwitz unit, the real part of $-1+3J-2v$ is odd and cannot lie in $8O_2$. Otherwise $2v$ has four independent signs. Real part $-1-(2v)_0$ equals $0$ or $-2$; an element of $8O_2$ has coordinates either all $0$ or all $4\bmod8$, so the real sign must be $-1$, and each $3J$ coordinate must be $\pm1\bmod8$. The converse follows by choosing those signs. The exponent attached by R3 to the primitive point in (3) is therefore
$$
    4{\bf1}_{A',B',C'\equiv\pm3Q\ (8)}-1.                  \tag{4}
$$

## Removing the left kernel and fixing the signs

For a row $X$, $F_J(X)=\det(X;XJ)$ and there is a linear form $\ell_J$ on symmetric two-by-two matrices given by
$$
 \ell_J(S)=-(B+Ci)S_{11}-2AiS_{12}-(B-Ci)S_{22},\qquad
 \ell_J(X^tX)=F_J(X).
$$
Over characteristic zero $F_{J'}(X)=F_J(X\bar\beta)$: in the determinant multiply both rows on the right by $\beta$, using $\bar\beta\beta=Q$ and $\det\beta=Q$. In $\mathbf F_Q$ write $\bar\beta=w x_\beta$, for a nonzero column $w$ and the chosen left kernel row $x_\beta$ of $\beta$. The determinant identity gives $F_{J'}(X)=F_J(x_\beta)(Xw)^2$. Since rank-one symmetric matrices span the symmetric matrices in odd characteristic,
$$
              \ell_{J'}(S)=F_J(x_\beta)\,w^tSw\pmod Q.
$$
Use the fixed $\gamma=8+3i$, $S=\operatorname{diag}(\bar\gamma/\gamma,1)$. The two entries are defined at the chosen Gaussian prime; their ratio is $73/\gamma^2$, and $(-73/Q)=-1$, so $w^tSw\ne0$ for every branch. Direct substitution gives $\gamma\ell_{J'}(S)=-2(8B'+3C')$. For each fixed $\beta$, the sum over $J$ of the 48 exponents is zero by R3(3). Thus the common nonzero branch factor cancels exactly. Changing $J'$ to $-J'$ modifies at most a sign in the total. We may choose the representative with $L=8B'+3C'>0$, since $L\not\equiv0\bmod Q$ for all these primitive points.

## The binary representation numbers

Set $M=3B'-8C'$. The inverse map is
$$
 B'=(8L+3M)/73,\qquad C'=(3L-8M)/73 .
$$
These are integers precisely when $3M\equiv-8L\bmod73$, because $3^2+8^2=73$. The ternary sphere condition becomes
$$
                  M^2+73A'^2=3\cdot73^2Q^2-L^2 .
$$
If $Q\mid L$, the anisotropy of $M^2+73A'^2\bmod Q$ forces $Q\mid M,A'$, hence all three quaternion coordinates are multiples of $Q$. Conversely a $Q$-imprimitive point has $Q\mid L$. This proves the primitivity filter in (2) in both directions. The norm equation implies $|L|<73\sqrt3\,Q$ since equality is irrational. Reducing the integral inverse modulo eight gives $B'\equiv3M$ and $C'\equiv3L$, so the positive exponent in (4) is exactly the indicator in (1). Each binary solution counted by (1), with positive $L$ in (2), gives exactly one chosen representative in (3). Substituting its full signed multiplicity proves (2).

Summing its unsigned multiplicities gives $48(Q+1)$ and the sum of all its signed exponents is zero. For each $L$ the absolute exponent is at most $6\,d(3\cdot73^2Q^2-L^2)$. Indeed $\mathbf Q(\sqrt{-73})$ has maximal order $\mathbf Z[\sqrt{-73}]$ and units $\{\pm1\}$. A binary solution gives an integral element of that norm, so there are at most twice the number of ideals of that norm. The latter is bounded by the divisor function using each split, inert and ramified Euler factor. The weight in (1) has absolute value at most three.

The remaining horizontal problem is the signed multiplicative correlation in (2) on the original R31 auxiliaries.
