# R150: a degree-two zero vertex has an exact triple-contact difference polar

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved a new original physical restriction and an entire weight boundary exclusion.** On the remaining zero-sum component of a degree-two zero vertex, the two nonneighboring active weights are unequal. The physical difference polar of the two neighbors has a zero of exactly order three at the zero vertex, while the difference polar of the two nonneighbors has a simple zero there. Both conclusions follow from an explicit expansion of the complete original highest polynomial.

No mathematical source is executed. The remaining zero-sum component is not declared empty.

## 1. Previously established original scope

Keep the essential-four, rank-four, four-reduced-unit-point model, with the original physical vectors and nondegenerate six-mode form $K$.

Let $w$ be the isolated zero singleton, with exactly two Gram neighbors $A,B$. The [exact degree-two decomposition](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md), [half-weight exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md), and [neighbor-edge exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md) give
$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad
c+d=1,\qquad acd\ne0,
\tag{1}
$$
$$
K(w,A)=K(w,B)=g\ne0,\qquad
K(w,C)=K(w,D)=0,
\tag{2}
$$
$$
s=K(A,B)\ne0,\qquad m=0.
\tag{3}
$$
Thus $w,A,B$ form a genuine Gram triangle. The edges involving $C,D$ are unrestricted except for previously imposed original equations.

Let $v_{\rm hom}$ be the original homogeneous rational normal quintic. Define the actual binary quintic polars
$$
q_A=K(A,v_{\rm hom}),\quad q_B=K(B,v_{\rm hom}),\quad
q_C=K(C,v_{\rm hom}),\quad q_D=K(D,v_{\rm hom}),\quad
R=K(w,v_{\rm hom}).
\tag{4}
$$
All expressions below are homogeneous sections on the same parameter line. The letter $w$ also denotes the parameter of the original zero point.

The complete original highest equations are the sixteen coefficients of
$$
P(q_A,q_B,q_C,q_D)+R^3=0,
\qquad
P(X)=\frac12\tau((X-\tau X)^3),
\tag{5}
$$
where
$$
\tau(X)=aX_A-aX_B+cX_C+dX_D.
$$
Equation (5) is kept as a full binary form. No sample of its values is substituted for it.

## 2. A complete normal form of the original central cubic

Introduce the following linear combinations of the actual polars:
$$
D=q_A-q_B,\qquad V=q_C-q_D,\qquad
U=\frac{q_A+q_B}{2},\qquad W=cq_C+dq_D,
$$
$$
Y=U-W-aD,\qquad \delta=d-c.
\tag{6}
$$
Here $D$ is a difference polar; it is not a determinant or the mean operator from other papers. The full active mean of the four polars is
$$
\tau(q)=aD+W.
\tag{7}
$$

There is an ordinary polynomial identity, valid for arbitrary four coordinates with the weights (1):
$$
\boxed{
P(q)
=\frac{3a}{2}DY^2
+\frac{a(1-4a^2)}8D^3
-\frac{3acd}{2}DV^2
+\frac{cd\delta}{2}V^3.
}
\tag{8}
$$
This includes the entire cubic, not only its terms of largest order at a point.

For a direct derivation, put $Z=D/2$, so $q_A=U+Z$ and $q_B=U-Z$. The two-node complementary moments are
$$
cq_C^2+dq_D^2=W^2+cdV^2,
$$
$$
cq_C^3+dq_D^3=W^3+3cdWV^2+cd\delta V^3.
\tag{9}
$$
The opposite-weight pair contributes
$$
a(q_A^2-q_B^2)=4aUZ,\qquad
a(q_A^3-q_B^3)=6aU^2Z+2aZ^3.
\tag{10}
$$
Insert (9)--(10) and $\tau(q)=2aZ+W$ into
$$
P(q)=\frac12\tau(q^3)-\frac32\tau(q)\tau(q^2)+\tau(q)^3.
$$
The resulting expression is
$$
3aZ[U-(2aZ+W)]^2
+a(1-4a^2)Z^3-3acdZV^2+\frac{cd\delta}{2}V^3,
$$
which is (8).

Consequently the complete original equation (5) becomes
$$
D\,H+\frac{cd\delta}{2}V^3+R^3=0,
\tag{11}
$$
where
$$
H=\frac{3a}{2}Y^2
+\frac{a(1-4a^2)}8D^2-\frac{3acd}{2}V^2.
\tag{12}
$$
No coefficient of (11) comes from a variation of a constrained edge or weight.

## 3. The original local orders at the zero point

Choose a local parameter $\zeta$ at $w$ and a nonzero local representative of the same original curve with value exactly the original vector $w$ at $\zeta=0$. This only fixes a local trivialization of the binary quintics.

From (2), (6),
$$
D(0)=V(0)=R(0)=0,\qquad Y(0)=g.
\tag{13}
$$
Hence
$$
H(0)=\frac{3a}{2}g^2\ne0.
\tag{14}
$$
In particular, $H$ is a unit in the local power-series ring. This local unit is derived from an already nonzero original pairing; it is not a new globally inverted polynomial head.

The original kernel has the diagonal factor
$$
K(v(s),v(t))=-(s-t)^2q(s,t)
$$
in finite charts. Therefore the self-polar $R$ has order at least two at $w$:
$$
\operatorname{ord}_wR\ge2.
\tag{15}
$$
The same statement holds at infinity by the original reciprocal representative. It also follows by differentiating the identity $K(v(\zeta),v(\zeta))=0$ once. Higher self-contact at an exceptional point is fully allowed.

The polar $D$ is nonzero. Indeed,
$$
K(A-B,A)=-s\ne0.
\tag{16}
$$
Thus its homogeneous zero divisor has total degree five, and
$$
\operatorname{ord}_wD\le5.
\tag{17}
$$
Likewise $V$ is a nonzero polar because the two distinct original physical vectors $C,D$ are linearly independent and $K$ is nondegenerate.

### 3.1 The first two vanishing jets are ordinary original-ideal consequences

The order argument also has an exact coefficient version before taking reduced points. Write
$
D=d_1\zeta+d_2\zeta^2+d_3\zeta^3+\cdots,\qquad
H=h_0+h_1\zeta+\cdots,\qquad h_0=3ag^2/2.
$
Let $J_r$ be the coefficient of $\zeta^r$ in the complete original residual
$DH+(cd\delta/2)V^3+R^3$. Each $J_r$ is a linear combination of the sixteen original highest coefficients, using the actual local curve representative. Because $V(0)=0$ and $R$ has its universal double self-zero,
$
J_1=h_0d_1,\qquad J_2=h_0d_2+h_1d_1.
$
The already paid $h_0$ gives the ordinary returns
$
d_1=h_0^{-1}J_1,\qquad
d_2=h_0^{-1}J_2-h_1h_0^{-2}J_1.
\tag{17a}
$
Consequently the divisibility of $D$ by the third power of the actual zero-point linear form holds in the original localized quotient, including its nilpotents. It is not obtained by replacing that quotient by its radical. The later exclusions of $\delta=0$ and $v_1=0$ pay their units on the existing affine charts; no expanded global multiplier computation is asserted.

## 4. The equal-complementary-weight boundary is impossible

Suppose first that $\delta=0$, that is, $c=d=1/2$. Equation (11) becomes
$$
DH=-R^3.
$$
By (14)--(15),
$$
\operatorname{ord}_wD=3\operatorname{ord}_wR\ge6.
$$
This contradicts (17). Therefore the entire original boundary is excluded:
$$
\boxed{c\ne d.}
\tag{18}
$$

This argument includes all possible zeros among the active cross edges and all special self-contact orders of $R$. It does not assume that $K(C,D)$ is nonzero.

On any fixed affine rank chart of the original localized parameter algebra, absence of closed complex points after adjoining $\delta=0$ makes that augmented ideal the unit ideal. Hence $\delta$ is a unit in the corresponding complete original quotient. This conclusion retains any scheme thickness; it does not assert an executed global multiplier computation.

## 5. The two exact contact orders

By (13), $\operatorname{ord}_wV\ge1$. If this order were at least two, both $V^3$ and $R^3$ in (11) would have order at least six. Since $H$ is a unit, $D$ would also have order at least six, again contradicting (17). It follows that
$$
\boxed{\operatorname{ord}_w(q_C-q_D)=1.}
\tag{19}
$$

Now $\delta,c,d$ are nonzero, so the term $(cd\delta/2)V^3$ has order exactly three. The term $R^3$ has order at least six. These orders cannot cancel. Equation (11), with (14), therefore gives
$$
\boxed{\operatorname{ord}_w(q_A-q_B)=3.}
\tag{20}
$$
In particular this is an exact triple zero, not merely an order lower bound.

Write the local expansions as
$$
D=d_3\zeta^3+O(\zeta^4),\qquad
V=v_1\zeta+O(\zeta^2),
$$
where $d_3,v_1\ne0$. The degree-three coefficient of the same full original identity is
$$
\boxed{3ag^2d_3+cd\delta\,v_1^3=0.}
\tag{21}
$$
With ordinary derivatives in this chosen local coordinate, this is equivalently
$$
a g^2 D^{(3)}(0)+2cd\delta\,[V'(0)]^3=0.
\tag{22}
$$
The formula is compatible with a change of local parameter or a different nonvanishing local representative: (19)--(20) make the lower derivatives of $D$ vanish, and all terms in (21) transform by the same scalar.

## 6. A full homogeneous quotient identity

Let $\ell_w$ be a homogeneous linear form vanishing at $w$. The exact divisibilities (15), (19), and (20) give
$$
D=\ell_w^3D_2,\qquad
V=\ell_w V_4,\qquad
R=\ell_w^2R_3,
\tag{23}
$$
where the subscripts denote homogeneous degrees. The forms $D_2,V_4$ are nonzero at $w$; $R_3$ may vanish there.

Dividing the complete original identity (11) by its actual common factor $\ell_w^3$ gives the ordinary degree-twelve identity
$$
\boxed{
\begin{split}
0={}&\ell_w^3R_3^3+\frac{3a}{2}D_2Y^2
+\frac{a(1-4a^2)}8\ell_w^6D_2^3\\
&-\frac{3acd}{2}\ell_w^2D_2V_4^2
+\frac{cd\delta}{2}V_4^3.
\end{split}
}
\tag{24}
$$
All factors and their multiplicities are retained. No root of the quadratic $D_2$ or the quartic $V_4$ is selected. This is a new necessary original physical identity on the remaining degree-two graph.

## 7. Exact same-jet constraints on the two original neighbor locations

For clarity, the contact statement may be expressed without choosing a root of $D_2$. Let the two actual scaled neighboring vectors be
$$
A=\alpha v(s_A),\qquad B=\beta v(s_B),
$$
and use the local target representative at $w$ chosen in Section 3. Write
$$
k_A(\zeta)=K(v(s_A),v_w(\zeta)),\qquad
k_B(\zeta)=K(v(s_B),v_w(\zeta)).
$$
Their value equation is $\alpha k_A(0)=\beta k_B(0)=g$, so both constant terms are nonzero. Equation (20) implies the two ordinary jet minors
$$
k_A(0)k_B'(0)-k_B(0)k_A'(0)=0,
\tag{25}
$$
$$
k_A(0)k_B''(0)-k_B(0)k_A''(0)=0.
\tag{26}
$$
Equivalently,
$$
K(A-B,w)=K(A-B,v_w'(0))
=K(A-B,v_w''(0))=0.
\tag{27}
$$
These are consequences of the complete highest polynomial along the original curve. They are not derivatives with respect to an arbitrary new parameter family. The first nonzero next coefficient is the specified original relation (21).

If a neighbor or the zero point is at infinity, the same formulas use its nonzero reciprocal representative. Thus (25)--(27) describe the full physical chart cover.

## 8. Result and retained branch

Every remaining original degree-two zero vertex satisfies
$$
a_A=-a_B,\quad a_C+a_D=1,\quad a_C\ne a_D,\quad
K(w,A)=K(w,B)\ne0,\quad K(A,B)\ne0,
$$
together with the exact contact orders (19)--(20), the homogeneous identity (24), and all original equations.

This paper excludes the complete $a_C=a_D$ boundary and strengthens the remaining physical location constraints. It does not assert that the jet minors alone are sufficient, that their solution set is empty, or that the other original conditions can be dropped.
