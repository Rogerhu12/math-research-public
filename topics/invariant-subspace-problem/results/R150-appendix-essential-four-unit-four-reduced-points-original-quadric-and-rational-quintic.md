# R150: the original nonzero quadric and rational quintic in the rank-four reduced-unit branch

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved structural restriction.** In the essential-four outer-mean branch with four reduced unit points and one distinct isolated zero point, the original second-gradient quadric is nonzero. At a complete critical point it has rank at least three. The five original physical polars define a basepoint-free, nondegenerate rational quintic in $\mathbb P^4$, contained in the original quadric and the original irreducible cubic. These two equations form a complete intersection of degree six. None of these conclusions excludes the entire branch.

This is a pure proof from the original tensors. It involves no mathematical program execution and no resumption of a previous elimination.

## 1. The original branch and notation

Assume
$$
\operatorname{rank}\operatorname{Cat}_{3\times4}(y)=3,\qquad
\dim\operatorname{ess}(T_3)=4,\qquad
y\notin\operatorname{ess}(T_3).
\tag{1}
$$
In the unique original length-five support of [the outer-mean reduction](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md), suppose all five points are reduced and the same normalizing element is zero at exactly one of them. Thus $\operatorname{rank}H=4$.

Normalize the four unit representatives by the same outer covector and normalize the nonzero cubic coefficient of the zero point. The resulting physical vectors $u_1,u_2,u_3,u_4,w$ and weights satisfy
$$
\begin{split}
y&=\sum_{i=1}^4a_i u_i,\qquad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\\
V&=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad\sum_{i=1}^4a_i=1.
\end{split}
\tag{2}
$$
The five vectors are independent and come from five distinct points of the original binary quintic rational normal curve. The original six-dimensional symmetric form $K$ is nondegenerate and satisfies
$$
v_{\rm hom}(s,t)^{\mathsf T}K v_{\rm hom}(s,t)=0.
\tag{3}
$$
It is the unchanged $K$ in [the complete six-mode cubic Schur calculation](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md).

Use the notation
$$
\begin{gathered}
\tau(X)=\sum_i a_iX_i,\qquad
G_{ij}=u_i^{\mathsf T}Ku_j,\qquad
U_i=u_i^{\mathsf T}Kw,\\
D_K=G\operatorname{diag}(a_i),\qquad d=D_K1,\qquad
F=\tfrac12\tau(d),\qquad m=\tau(U).
\end{gathered}
\tag{4}
$$
The pairing $\tau(XY)$ is nondegenerate and $D_K$ is self-adjoint for this pairing. Also
$$
G_{ii}=0,\qquad \operatorname{tr}D_K=0.
\tag{5}
$$

For a covector on the span of the five vectors, write its coordinates as $(X_1,X_2,X_3,X_4,R)$. Put
$$
P(X)=\frac12\tau\bigl((X-\tau(X)1)^3\bigr).
$$
The full third moment and second-gradient quadric are
$$
T_3(X,R)=P(X)+R^3,\qquad
N(X,R)=N_B(X)+mR^2,
\tag{6}
$$
with
$$
N_B(X)=
\frac12\tau((d-F)X^2)
-\tau(X)\tau(dX)
+F\tau(X)^2
+\frac14\tau(XD_KX).
\tag{7}
$$
Formula (7) is obtained from the original tensor
$$
N=T_{3,Ky}-F(yy^{\mathsf T}-2H)+4HKH;
\tag{8}
$$
it is the dimension-independent low-gradient identity, specialized through (2). The complete specialization, including all mean and zero-point equations, is recorded in [the five-point triangle-cover proof, Section 2](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md). The triangle-cover conclusion itself is not needed below.

The following arguments retain all half-weights and allow $F=0$ and $m=0$.

## 2. The active original quadric cannot vanish

Let $N_B(X,Y)$ denote the symmetric polarization of (7). Its value with one argument equal to $1$ is
$$
N_B(1,X)=\frac14\tau((d-2F)X).
\tag{9}
$$
For completeness, the four summands of (7) contribute respectively
$$
\frac12\tau((d-F)X),\quad
-\frac12\tau(dX)-F\tau(X),\quad
F\tau(X),\quad
\frac14\tau(dX),
$$
which add to (9). No mean or highest equation has been imposed in this calculation.

Suppose $N_B$ were identically zero. Nondegeneracy of $\tau(XY)$ and (9) imply
$$
d=2F1.
\tag{10}
$$
Substituting (10) into (7) gives
$$
0=N_B(X)=
\frac F2\tau(X^2)-F\tau(X)^2+\frac14\tau(XD_KX).
\tag{11}
$$
By polarization and self-adjointness of $D_K$, this is the exact operator identity
$$
D_K=4F\,1\otimes\tau-2F I_4.
\tag{12}
$$
The rank-one operator $1\otimes\tau$ has trace $\tau(1)=1$. Taking traces in (12) and using (5) yields
$$
0=4F-8F=-4F.
\tag{13}
$$
Therefore $F=0$, then $D_K=0$ and $G=0$.

The four physical vectors $u_1,\ldots,u_4$ are independent, so $G=0$ would make their four-dimensional span totally isotropic for the original nondegenerate form in dimension six. A totally isotropic subspace $S$ satisfies $S\subset S^{\perp_K}$ and hence $2\dim S\le6$. Dimension four is impossible.

We have proved
$$
\boxed{N_B\ne0,\qquad N\ne0.}
\tag{14}
$$
This nonvanishing follows already from the original normalized tensors and physical independence. It does not require division by a coefficient of $N_B$, an active weight difference, $F$ or $m$.

## 3. Five independent physical polars with no common zero

For the homogeneous physical parameter $z\in\mathbb P^1$, define
$$
q_i(z)=u_i^{\mathsf T}Kv_{\rm hom}(z),\qquad
R(z)=w^{\mathsf T}Kv_{\rm hom}(z).
\tag{15}
$$
These are five binary quintics.

They are linearly independent. Indeed, a linear relation would say that $K$ pairs one fixed linear combination of $u_1,\ldots,u_4,w$ to zero with every point of the physical curve. That curve spans the six-space, so nondegeneracy of $K$ and independence of the five vectors make all coefficients zero.

They also have no common projective zero. Suppose a physical point $v_*=v_{\rm hom}(z_*)$ were orthogonal to all five vectors. Its polar
$$
h_*(z)=v_*^{\mathsf T}Kv_{\rm hom}(z)
\tag{16}
$$
would vanish at all five support points. It is a nonzero binary quintic, by the same nondegeneracy and spanning argument.

At its own physical point $z_*$, it has zero order at least two. For any nonvanishing local lift of the curve, (3) gives
$$
v(z_*)^{\mathsf T}Kv(z_*)=0,\qquad
v(z_*)^{\mathsf T}Kv'(z_*)=0.
\tag{17}
$$
If $z_*$ is one of the five support points, this gives at least six zeros counted with multiplicity. If it is distinct from all five, it gives at least seven. Both contradict degree five. Thus the five polars have no common zero.

All zero counts take place on $\mathbb P^1$ and include infinity. The argument does not assume a nonsingular five-point Gram matrix.

Consequently
$$
\varphi:\mathbb P^1\longrightarrow\mathbb P^4,\qquad
z\longmapsto[q_1(z):q_2(z):q_3(z):q_4(z):R(z)]
\tag{18}
$$
is a morphism with
$$
\varphi^*\mathcal O_{\mathbb P^4}(1)=\mathcal O_{\mathbb P^1}(5).
\tag{19}
$$
Its image is irreducible and spans $\mathbb P^4$.

The map is nonconstant and hence finite onto its image. Let its generic degree be $r$ and the degree of its image be $d$. Pulling back a general hyperplane gives $rd=5$. If $r=5$, the image would have degree one and would be a line, contrary to its span. Hence
$$
r=1,\qquad d=5.
\tag{20}
$$
The original physical projection is therefore a nondegenerate rational quintic in $\mathbb P^4$, and (18) is its normalization. This does not assert that the image is smooth.

## 4. The complete second-gradient quadric has rank at least three

At a complete original critical point, all eleven second-moment equations give the unchanged polynomial identity
$$
N_B(q(z))+mR(z)^2\equiv0.
\tag{21}
$$
It is exactly $v_{\rm hom}(z)^{\mathsf T}KNKv_{\rm hom}(z)=0$, not only its values at the five support points.

By (14), the quadratic form in (21) is nonzero. A nonzero complex quadratic form of rank one or two factors as a product of two linear forms, allowing repeated factors. Composing such a factorization with the five polars would give a product of two binary quintics equal to zero. The binary polynomial ring is a domain, so one of the linear factors would vanish identically on the projected curve, contrary to their linear independence.

Thus
$$
\boxed{3\le\operatorname{rank}N\le5.}
\tag{22}
$$
Because (6) is block diagonal in $X,R$, it also follows that
$$
\begin{cases}
\operatorname{rank}N_B\ge3,&m=0,\\
\operatorname{rank}N_B\ge2,&m\ne0.
\end{cases}
\tag{23}
$$
No claim is made that the full equations permit either value of $m$; (23) simply preserves both cases.

## 5. The original cubic is irreducible in this branch

Translation of the active coordinates by a constant leaves $P$ unchanged:
$$
P(X+c1)=P(X).
\tag{24}
$$
Choose three linear coordinates $Z_1,Z_2,Z_3$ on the quotient of the active four-space by $\mathbb C1$, and a fourth coordinate along that translation direction. Then
$$
T_3=P(Z_1,Z_2,Z_3)+R^3
\tag{25}
$$
is independent of the fourth active coordinate.

The exact hypothesis $\dim\operatorname{ess}T_3=4$ implies that $P$ has essential dimension three. Indeed, $R^3$ contributes its independent essential variable, and a translation-annihilating derivative of (25) splits into a quadratic in $Z$ and a scalar multiple of $R^2$. Thus the essential dimensions add.

If (25) were reducible, regarding it as a cubic in $R$ over the field $\mathbb C(Z_1,Z_2,Z_3)$ would give a root in that field. Hence $-P$ would be a rational-function cube. Unique factorization in $\mathbb C[Z_1,Z_2,Z_3]$ implies that this rational cube root is polynomial up to a nonzero constant. Homogeneity then makes it a linear form. But a cube of a linear form has essential dimension one, contradicting the established essential dimension three of $P$.

Therefore (25), and also the same polynomial with the unused fourth active variable adjoined, is irreducible. No nonsingularity of the cubic surface is assumed.

## 6. The resulting proper original geometric constraint

At a complete critical point, the sixteen highest equations retain
$$
P(q(z))+R(z)^3\equiv0.
\tag{26}
$$
By (22), the original quadric $N$ is irreducible over $\mathbb C$. By Section 5, the original cubic $T_3$ is irreducible and is not divisible by $N$. Consequently the two homogeneous polynomials form a regular sequence in the five-coordinate polynomial ring. Their common zero scheme in $\mathbb P^4$ is a complete intersection surface of type $(2,3)$ and degree six. For example, its homogeneous Hilbert series is
$$
\frac{(1-t^2)(1-t^3)}{(1-t)^5},
\tag{27}
$$
which gives the stated dimension and degree.

The nondegenerate rational quintic (18) is contained in this original surface. The quadratic and cubic equations remain the actual complete $H$ and highest gradient identities; no new freely chosen quadric or cubic has replaced them.

This gives a necessary structural constraint in addition to the ten triangle opens of [the separate five-point Gram theorem](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md). The arguments do not require that the complete intersection be irreducible, reduced or smooth, and do not identify its quintic curve with the whole surface. The original six mean equations and the full physical identities still have to hold simultaneously.

The remaining unit $1+1+1+1$ branch is open. This note gives no Bell-power certificate, no exclusion of the other R150 branches, and no conclusion establishing the Hilbert invariant-subspace theorem.

