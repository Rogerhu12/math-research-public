# R150: the zero-leaf triangle cannot have three equal peripheral weights

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved original symmetric-weight boundary exclusion.** In the essential-four, outer-mean, rank-four model with four reduced unit points and a distinct zero singleton, suppose that the zero point is a leaf. Then its other three active weights cannot all equal $1/6$.

The argument uses the complete original means and the original third-node equations on the actual three-point Gram. Both components of its edge quadratic and their intersection are included. No mathematical source is executed. A pair of peripheral weights may still be equal; the theorem excludes only their simultaneous equality.

## 1. Original hypotheses and notation

Use the original five-point normalized tensors and equations in [the triangle-cover theorem](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md), together with [the zero-leaf triangle exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-forces-active-triangle.md).

Let $w$ be the zero leaf, $A$ its unique neighbor, and $v_1,v_2,v_3$ the other three physical vectors. Their supports are distinct. The actual weight of $A$ is $1/2$ and $g=K(A,w)\ne0$. Suppose, for contradiction, that the other three weights are
$$
b_1=b_2=b_3=\frac16.
\tag{1}
$$
Their three Gram edges are nonzero.

It is convenient to label each edge by its opposite vertex:
$$
f_1=K(v_2,v_3),\quad
f_2=K(v_3,v_1),\quad
f_3=K(v_1,v_2).
\tag{2}
$$
Thus $f_1f_2f_3\ne0$. Write
$$
S=f_1+f_2+f_3,\qquad r_i=K(A,v_i),\qquad
R_0=\sum_i r_i,\quad R_1=\sum_i f_ir_i.
\tag{3}
$$
No $r_i$ or $S$ is assumed nonzero.

At a peripheral node the first three ordinary moments are exactly
$$
A_i=\frac16,\qquad B_i=-\frac1{18},\qquad C_i=\frac5{108}.
\tag{4}
$$
All derivatives used below are independent original ordinary-node derivatives before imposing (1), as justified by the original moment-to-cumulant conversion in the cited triangle-cover model. We do not differentiate along the equal-weight subfamily.

## 2. The original omitted square gives both edge planes

The full mean equations give $Q_2^{\rm all}=0$. At the half-weight node $A$, the ordinary identity
$$
E_A=4(Q_2^{\rm all}-Q_2^B)
$$
therefore also gives $Q_2^B=0$, where the latter is the unchanged square value on $v_1,v_2,v_3$.

Using (4), its full expression is
$$
Q_2^B=\frac1{324}
\left(f_1^2+f_2^2+f_3^2-f_1f_2-f_2f_3-f_3f_1\right).
\tag{5}
$$
Choose a primitive cube root $\omega$ in $\mathbb C$. The numerator factors as
$$
(f_1+\omega f_2+\omega^2 f_3)
(f_1+\omega^2 f_2+\omega f_3).
\tag{6}
$$
Interchanging $v_2,v_3$ interchanges these two planes. Thus each of them has the exact parametrization
$$
f_i=s+t\omega^{i-1},\qquad S=3s.
\tag{7}
$$
The intersection of the two planes is $t=0$. It is retained initially.

The complete consequences needed below are
$$
\sum_i f_i^2=\frac{S^2}{3},\qquad
\sum_i f_i^3=\frac{S^3}{9}+3t^3.
\tag{8}
$$
These are polynomial identities from (7); no choice of a numerical root or evaluation is made.

## 3. All complete means are used before any division by the edge sum

Use the three-point notation
$$
D=G\operatorname{diag}(1/6,1/6,1/6),\quad
h=D1,\quad F=\frac12\tau(h),\qquad
\tau(Z)=\frac16\sum_i Z_i.
$$
From (2), (5), and (8),
$$
h_i=\frac{S-f_i}{6},\qquad F=\frac S{36},
$$
$$
e_i=\sum_j\frac16G_{ij}^2=\frac{S^2}{18}-\frac{f_i^2}{6},
\qquad
(Dh)_i=\frac{S^2/3+Sf_i-2f_i^2}{36}.
\tag{9}
$$
The three-point residual mean is therefore
$$
E_i^B=e_i-2(Dh)_i-2h_i^2+4Fh_i
=\frac{f_i(S-3f_i)}{27}.
\tag{10}
$$

The complete original peripheral mean, including the same neighboring vector $A$, is
$$
E_i
=E_i^B+
\frac{-2(S-f_i)R_0+3R_1-2Sr_i}{18}.
\tag{11}
$$
This is the direct specialization of
$$
E_i=E_i^B-(Dr)_i+2h_i\tau(r)+2(F-h_i)r_i,
$$
which follows by inserting $a_A=1/2$ into the unchanged four-point mean. Its quadratic terms in $r$ cancel; no original contribution is omitted.

Sum (11), using $\sum_i E_i^B=0$ from (8). Since all $E_i$ vanish, the result is
$$
R_1=\frac23SR_0.
\tag{12}
$$
Substitution back into each mean gives the ordinary identities
$$
Sr_i=\frac{f_i(S-3f_i)}3+f_iR_0.
\tag{13}
$$
Multiply (13) by $f_i$ and sum. Using both identities in (8) and (12), one obtains
$$
\boxed{S^2R_0=-9t^3.}
\tag{14}
$$
No factor of $S$, $t$ or any $r_i$ has been inverted in (9)--(14).

The intersection $t=0$ is already covered by the [complete singular-line exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-rank-two-square-and-singular-line-exclusion.md). For a self-contained specialization, these same original equations give the following short return. Here $f_i=s\ne0$, so $S=3s\ne0$, and (14), (13) give $R_0=r_i=0$. The original third-node equation at any peripheral point then has value $s^3/27\ne0$, as is also explicit in (16) below. Thus the intersection is absent.

We may consequently use $t\ne0$. Equation (14) now pays $S\ne0$, and hence $s\ne0$, before either is used as a denominator. Both original edge-plane components remain covered.

## 4. Three original third-node equations give the same polynomial at three distinct roots

For node $i$, the two edges to the other peripheral vertices are $f_j,f_k$. Their sum and product are
$$
f_j+f_k=S-f_i,\qquad
f_jf_k=\frac{S^2}{3}-Sf_i+f_i^2.
$$
Let
$$
Q_i=\Lambda((f_jX_k+f_kX_j)^2),\qquad
C_i=\Lambda((f_jX_k+f_kX_j)^3),
$$
where the two ordinary moment triples are (4). Direct expansion gives
$$
Q_i=\frac{f_i(2f_i-S)}{18},
\tag{15}
$$
$$
C_i=\frac{(S-f_i)(-S^2+8Sf_i-13f_i^2)}{108}.
\tag{16}
$$
The exact original independent third-node equation is
$$
C_i+\frac32r_iQ_i=0.
\tag{17}
$$
The factor $3/2$ comes from the neighboring node's first moment $1/2$; its higher two moments are zero. In particular, no inverse of $Q_i$ or $2f_i-S$ is used in this proof.

Now put
$$
j=\left(\frac ts\right)^3,\qquad a_i=\frac{f_i}{S}.
\tag{18}
$$
All denominators were paid in Section 3. The three $a_i$ are distinct, because $t\ne0$. They are the complete three roots of the same monic polynomial
$$
p(a)=a^3-a^2+\frac a3-\frac{1+j}{27}.
\tag{19}
$$
Also (14) gives
$$
\frac{R_0}{S}=-\frac j3.
\tag{20}
$$

Insert (13) into (17), multiply by the actual $S$ denominator, and divide by the nonzero common power $S^4$. The result, for each of the three $a_i$, is
$$
T(a_i)=0,
$$
where the complete polynomial is
$$
T(a)=-18a^4+(28-6j)a^3-(24-3j)a^2+9a-1.
\tag{21}
$$
For example before expanding, the expression is
$$
(1-a)(-1+8a-13a^2)
+9a^2(2a-1)\left(-\frac j3+\frac13-a\right).
$$
This verifies the source and signs of all four coefficients in (21).

Ordinary division by the same monic polynomial (19) leaves
$$
\operatorname{rem}_{p}T
=(-8-3j)a^2+
\left(5+\frac{4j}{3}\right)a+
\frac{-17+4j-6j^2}{27}.
\tag{22}
$$
It vanishes at all three distinct roots $a_i$. Its degree is at most two, so all three coefficients must vanish. But the first two coefficients already have the constant combination
$$
4(-8-3j)+9\left(5+\frac{4j}{3}\right)=13\ne0.
\tag{23}
$$
This is a contradiction. The argument uses all three roots and no chosen embedding or approximation.

This coefficient conclusion also has ordinary original sources. The differences $a_i-a_j=t(\omega^{i-1}-\omega^{j-1})/S$ are units after Section 3. Hence the three-by-three Vandermonde evaluation matrix is invertible using only those paid factors. Its inverse returns the three remainder coefficients from the same three equations (17), and (23) returns the constant $13$. No passage to a reduced quotient is needed.

## 5. Exact remaining weight cover

Both edge-plane components and their common line have been covered, and all possible zero $r_i$ and zero edge sum were retained until excluded by original equations. The first three peripheral moments were specialized only after their original independent derivatives were identified. No restricted weight derivative or new moment was substituted.

Therefore the three peripheral weights cannot all equal $1/6$. Together with their sum $1/2$, this means that at least one pair is unequal:
$$
(b_1-b_2,\ b_2-b_3,\ b_3-b_1)\ne(0,0,0).
\tag{24}
$$
Accordingly the three original opens where one displayed difference is nonzero cover the remaining zero-leaf triangle branch. The proof does not assert that all three differences are units, and it does not exclude a locus with exactly two equal peripheral weights.

The complete original means, second-gradient polynomial, highest polynomial and physical supports still apply on that remaining branch. This is a boundary exclusion within the open R150 rank-four unit $1+1+1+1$ problem, not a solution of the entire branch or of the invariant-subspace problem.
