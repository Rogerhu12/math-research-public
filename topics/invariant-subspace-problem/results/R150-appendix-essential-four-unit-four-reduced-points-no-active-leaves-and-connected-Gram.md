# R150: active leaves are impossible and the original five-point Gram graph is connected

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved original graph restrictions.** In the essential-four outer-mean rank-four branch with four reduced unit points and one distinct isolated zero point of the normalizing element, every active vertex has degree at least two in the full original Gram graph. The zero vertex has degree at least one, and the full graph is connected. All missing edges and half-weights are included. These conditions do not exclude the entire branch.

No mathematical computation is executed.

## 1. Original scope and sources

Use the exact five-point model of [the original triangle-cover theorem, Sections 1--3](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md):
$$
\begin{split}
y&=\sum_{i=1}^4a_i u_i,\qquad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\\
V&=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad\sum_i a_i=1.
\end{split}
\tag{1}
$$
The original hypotheses are $\operatorname{rank}\operatorname{Cat}_{3\times4}(y)=3$, $\dim\operatorname{ess}(T_3)=4$ and $y\notin\operatorname{ess}(T_3)$. The same original normalizing element is a unit at the four reduced points $u_i$ and zero at the distinct point $w$.

Write
$$
G_{ij}=u_i^{\mathsf T}Ku_j,\quad U_i=u_i^{\mathsf T}Kw,\quad
\widehat G=\begin{pmatrix}G&U\\U^{\mathsf T}&0\end{pmatrix}.
$$
All diagonal entries vanish. The five physical vectors are independent, and the unchanged $K$ is nondegenerate in dimension six. Therefore
$$
\operatorname{rank}\widehat G\ge4.
\tag{2}
$$
An edge in the graph means precisely a nonzero off-diagonal entry of this actual matrix.

The necessary original equations used below are:
$$
E_i=e_i-2(D_Kd)_i-2d_i^2+4Fd_i=0,
\tag{3}
$$
where
$$
D_K=G\operatorname{diag}(a_i),\quad d=D_K1,\quad
F=\frac12\sum_i a_i d_i,\quad e_i=\sum_j a_jG_{ij}^2,
$$
and the active highest values
$$
P(G_{i,\bullet})+U_i^3=0,\qquad
P(X)=\frac12\sum_i a_i(X_i-\sum_j a_jX_j)^3.
\tag{4}
$$
The coefficient one of the fifth cubic moment is retained in (4).

We also use two of the actual node derivatives justified in Section 3 of the cited model. For independent ordinary moments $A_i,B_i,C_i$, the original node potential is
$$
Q_{\rm node}
=\Lambda\left[\left(\sum_{i<j}\widehat G_{ij}X_iX_j\right)^3\right].
\tag{5}
$$
At the active points,
$$
(A_i,B_i,C_i)=(a_i,\beta(a_i),\gamma(a_i)),\qquad
\beta(a)=a(a-\tfrac12),\quad
\gamma(a)=a(a-\tfrac12)(a-1),
\tag{6}
$$
whereas at the zero point these moments are $(0,0,1)$.

The derivatives in (5) are taken before substituting (6). They are legitimate original necessary equations because the independent node cumulants vary through original mean and Hankel directions, and their conversion to $(A_i,B_i,C_i)$ has constant nonzero triangular diagonal $(1,-2,4)$. No derivative along a constrained weight submanifold is substituted.

The triangle-cover conclusion itself is not needed in this proof.

## 2. No physical vertex is isolated

Let $u$ be any one of the five physical vectors. Its nonzero binary quintic polar
$$
h_u(z)=u^{\mathsf T}Kv_{\rm hom}(z)
$$
has a zero of order at least two at its own support point. This follows by differentiating the original isotropy identity $v^{\mathsf T}Kv=0$ in a local lift.

If that vertex were isolated, the same polar would vanish at the other four distinct support points. Its zero divisor would have degree at least six, impossible for a nonzero binary quintic. Nondegeneracy of $K$ and spanning of the physical curve guarantee that the polar is nonzero.

Thus every vertex has degree at least one. This homogeneous argument includes infinity and does not assume a nonsingular five-point Gram matrix.

## 3. An active leaf cannot be adjacent only to the zero point

Suppose an active vertex $i$ has degree one, and its unique edge goes to the zero point, with value $g\ne0$. In the graph quadratic of (5), the only occurrence of $X_i$ is $gX_iX_0$. Therefore
$$
\partial_{C_i}Q_{\rm node}=g^3 C_0=g^3\ne0.
\tag{7}
$$
This contradicts complete original criticality. The fact that the fifth node has $C_0=1$ is essential.

## 4. An active leaf cannot be adjacent only to another active point

Now suppose the active leaf has weight $a$ and its unique neighbor is active with weight $b$. Let their edge be $g\ne0$. Denote the remaining two active weights by $c,d$, their mutual edge by $h$, and their edges to the neighbor of weight $b$ by $r,s$. Thus the active Gram is
$$
G=
\begin{pmatrix}
0&g&0&0\\
g&0&r&s\\
0&r&0&h\\
0&s&h&0
\end{pmatrix},
\tag{8}
$$
in the order $(a,b,c,d)$. The leaf has zero pairing with the fifth point. All other pairings with the fifth point remain arbitrary at this stage.

The third node derivative at the leaf is
$$
0=\partial_{C_a}Q_{\rm node}=g^3\gamma(b).
\tag{9}
$$
Since $b\ne0$, the complete alternatives are
$$
b=\frac12\quad\text{or}\quad b=1.
\tag{10}
$$

### 4.1 Neighbor weight one

The second node derivative at the leaf, after using $\gamma(b)=0$, is exactly
$$
\partial_{B_a}Q_{\rm node}=3g^2\beta(b)\,cdh.
\tag{11}
$$
To see the source directly, write the graph quadratic as $gX_aX_b+\mathsf F_{\rm rest}$. Its $X_a^2$ coefficient after cubing is $3g^2X_b^2\mathsf F_{\rm rest}$. Edges from $b$ to another active point contribute a factor $\gamma(b)$; edges containing the zero point contribute its first moment zero. The only surviving term is the edge $cd$, giving (11).

When $b=1$, $\beta(b)=1/2$, so the nonzero $g,c,d$ force
$$
h=0.
\tag{12}
$$

### 4.2 Neighbor weight one half

Here
$$
d_b=ag+cr+ds,\qquad F=b\,d_b+cdh.
\tag{13}
$$
The original active mean at the leaf is
$$
E_a=bg\bigl[(1-2b)g-2d_b+4F\bigr].
\tag{14}
$$
At $b=1/2$, substitution of (13) gives the ordinary identity
$$
E_a=2gcdh.
\tag{15}
$$
Thus (12) holds in this case as well. No second node moment was divided out.

### 4.3 The full original Gram would be a star

Once $h=0$, every active row other than that of the vertex of weight $b$ is supported only in the $b$ coordinate. For such a row, say $v e_b$, the actual central cubic is
$$
P(v e_b)=\frac12\,b(1-b)(1-2b)v^3.
\tag{16}
$$
It vanishes for both alternatives in (10), including $v=0$.

The original highest values (4) therefore force $U_i^3=0$, and hence $U_i=0$, at each of the other three active vertices. Consequently every possible edge of the full five-point Gram is incident to the vertex of weight $b$. The full matrix is a star and has rank at most two. This contradicts (2).

This argument has retained $r=0$, $s=0$, every possible zero pairing, both weights in (10), and all other active weights. Therefore no active leaf exists.

## 5. Connectedness and the exact remaining graph scope

Combining Sections 2--4 gives
$$
\deg(i)\ge2\quad\text{for each of the four active vertices},\qquad
\deg(0)\ge1.
\tag{17}
$$
If the graph were disconnected, the absence of isolated vertices on five vertices would force component sizes two and three. The two-vertex component contains at least one active vertex, which would have degree one. This contradicts (17). Hence the full graph is connected.

Together with [the already proved triangle cover](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md), the remaining graph must be connected, must contain a triangle, and must satisfy (17). A leaf at the zero point has not been excluded here. All remaining edge patterns still require the complete original gradients, and none is asserted to occur.

The theorem is an original geometric exclusion of the entire active-leaf and disconnected loci. It does not close the full unit $1+1+1+1$ branch or any unrelated R150 branch.

