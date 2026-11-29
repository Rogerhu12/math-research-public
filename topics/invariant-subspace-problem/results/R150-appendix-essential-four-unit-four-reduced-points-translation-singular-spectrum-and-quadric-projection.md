# R150: the complete translation-singular spectrum and projected quadric cases in the reduced-unit rank-four branch

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved necessary structure on the entire translation-singular locus.** In the original essential-four outer-mean branch with four reduced unit points and one isolated reduced zero point, suppose the linear coefficient of the original second-gradient quadric in the common active translation direction vanishes identically. Then the original scalars $F$ and $m$ are nonzero, the active Gram matrix is invertible, and the complete second-gradient quadric has rank exactly four. Its central operator has the explicit characteristic polynomial below. Projection from the common vertex yields all three possible base-divisor lengths $0,1,2$; none is discarded. Their images and residual divisors on the original smooth quadric are classified in Section 6.

No mathematical program has been executed. This theorem does not exclude the remaining translation-singular locus.

## 1. Original branch and the precise additional condition

Use the original hypotheses
$$
\operatorname{rank}\operatorname{Cat}_{3\times4}(y)=3,\qquad
\dim\operatorname{ess}(T_3)=4,\qquad
y\notin\operatorname{ess}(T_3),
\tag{1}
$$
and the reduced length-five support with four unit points and one zero point of the same normalizing element. The exact original tensors are
$$
\begin{split}
y&=\sum_{i=1}^4a_i u_i,\qquad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\\
V&=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad\sum_i a_i=1.
\end{split}
\tag{2}
$$
All five vectors are independent representatives of distinct original physical curve points. The form $K$ is unchanged. The complete original model and gradient source are in [the five-point triangle-cover theorem, Sections 1--3](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md).

Set
$$
\begin{gathered}
\tau(X)=\sum_i a_iX_i,\quad G_{ij}=u_i^{\mathsf T}Ku_j,\quad
U_i=u_i^{\mathsf T}Kw,\quad A=\operatorname{diag}(a_i),\\
D=GA,\quad d=D1,\quad F=\tfrac12\tau(d),\quad m=\tau(U),\quad
e_i=\sum_j a_jG_{ij}^2.
\end{gathered}
\tag{3}
$$
The full quadric and cubic are
$$
N(X,R)=N_B(X)+mR^2,\qquad T_3(X,R)=P(X)+R^3,
\tag{4}
$$
where
$$
\begin{split}
N_B(X)&=\frac12\tau((d-F)X^2)-\tau(X)\tau(dX)
 +F\tau(X)^2+\frac14\tau(XDX),\\
P(X)&=\frac12\tau((X-\tau(X)1)^3).
\end{split}
\tag{5}
$$
Write $X=Z+s1$, with $Z$ in the three-dimensional space
$$
C=\ker\tau.
$$
The pairing $\tau(XY)$ is nondegenerate and splits orthogonally as $\mathbb C1\oplus C$. The exact translation formula is
$$
N(X,R)=sL(Z)+N_B(Z)+mR^2,\qquad
L(Z)=\frac12\tau((d-2F)Z).
\tag{6}
$$
Throughout this paper the additional condition is
$$
L=0\ \text{as an entire linear form on }C,
\qquad\text{equivalently}\qquad d=2F1.
\tag{7}
$$
It is not merely the automatic equation $N(1,0)=0$, nor the vanishing of $L$ at one physical parameter.

The previous [entire $HKy=0$ exclusion](R150-appendix-essential-four-unit-four-reduced-points-original-HKy-zero-exclusion.md) gives, on (7),
$$
F\ne0,\qquad HKy=\frac F2y.
\tag{8}
$$
The proof below retains the full case $m=0$ until it is excluded from original equations.

## 2. The complete original equations give three spectral traces

The complete active means are
$$
e_i-2(Dd)_i-2d_i^2+4Fd_i=0.
\tag{9}
$$
Under (7), they give
$$
e_i=8F^2\qquad(1\le i\le4).
\tag{10}
$$
The operator $D$ is self-adjoint for $\tau(XY)$, and
$$
D1=2F1,\qquad \tau(DX)=2F\tau(X).
\tag{11}
$$
Thus $C$ is invariant; write $D_0=D|_C$.

The physical Gram diagonal is zero, so $\operatorname{tr}D=0$. Also
$$
\operatorname{tr}(D^2)=\sum_i a_i e_i=8F^2.
\tag{12}
$$
Consequently
$$
\operatorname{tr}D_0=-2F,\qquad
\operatorname{tr}(D_0^2)=4F^2.
\tag{13}
$$

The third trace uses the original second-gradient equations, not a new independently imposed spectral condition. At the $i$th active point, the complete identity gives
$$
N_B(G_{i,\bullet})+mU_i^2=0.
\tag{14}
$$
For $X=G_{i,\bullet}$, equations (7) and (10) give
$$
\tau(X)=2F,\qquad \tau(X^2)=8F^2,\qquad
\tau(dX)=4F^2.
$$
The first three terms of $N_B(X)$ in (5) therefore cancel. Hence
$$
N_B(G_{i,\bullet})=\frac14\tau(G_{i,\bullet}D G_{i,\bullet}).
\tag{15}
$$
Taking the original weighted sum of (14), and using the zero-point mean $\tau(U^2)=2m^2$, gives
$$
0=\frac14\operatorname{tr}(D^3)+2m^3.
\tag{16}
$$
The trace equality in this step is the direct three-index identity
$$
\sum_i a_i\tau(G_{i,\bullet}D G_{i,\bullet})
=\sum_{i,j,k}a_i a_j a_kG_{ij}G_{jk}G_{ki}
=\operatorname{tr}(D^3).
$$
Thus
$$
\operatorname{tr}(D^3)=-8m^3,\qquad
\operatorname{tr}(D_0^3)=-8F^3-8m^3.
\tag{17}
$$
All three traces come from the original means and original $N$ values. The full physical identities, rather than only these values, are still required.

## 3. Characteristic polynomial, nonzero zero-point mean and exact ranks

Newton's identities applied in dimension three to (13) and (17) give
$$
\boxed{\chi_{D_0}(t)=t^3+2Ft^2+\frac83m^3.}
\tag{18}
$$
In particular,
$$
\det D_0=-\frac83m^3,\qquad
\det(D_0+2FI_C)=-\frac83m^3.
\tag{19}
$$

Under (7), the original quadric is
$$
N(X,R)=\frac14\tau\bigl(Z(D_0+2FI_C)Z\bigr)+mR^2,
\qquad X=Z+s1.
\tag{20}
$$
The previous [original quadric theorem](R150-appendix-essential-four-unit-four-reduced-points-original-quadric-and-rational-quintic.md) proved that $N$ is nonzero and has rank at least three at a complete critical point.

If $m=0$, (19) makes the central three-dimensional form in (20) singular, so it has rank at most two. The $s$ direction and the $R$ term contribute zero. This would give $\operatorname{rank}N\le2$, a contradiction. Therefore
$$
\boxed{m\ne0.}
\tag{21}
$$
Now both determinants in (19) are nonzero. Since $F\ne0$, the full operator $D$ and the active Gram matrix are invertible, with exact determinant
$$
\boxed{
\det D=-\frac{16}3Fm^3,\qquad
\det G=-\frac{16Fm^3}{3a_1a_2a_3a_4}.
}
\tag{22}
$$
The central quadratic form in (20) has rank three and the $R$ coefficient is nonzero. Hence
$$
\boxed{\operatorname{rank}N=4.}
\tag{23}
$$
Its radical in the five support coordinates is exactly the common active translation direction $(1,1,1,1,0)$.

Cayley--Hamilton also gives explicit inverse formulas on this proved locus:
$$
\begin{split}
D_0^{-1}&=-\frac3{8m^3}(D_0^2+2FD_0),\\
(D_0+2FI_C)^{-1}&=-\frac3{8m^3}D_0^2.
\end{split}
\tag{24}
$$
These identities do not require distinct eigenvalues. In particular the characteristic discriminant
$$
-\frac{64}3m^3(4F^3+9m^3)
\tag{25}
$$
may vanish; the entire locus $4F^3+9m^3=0$ is retained. No diagonalization or semisimplicity assumption has entered the proof.

## 4. The common vertex and the original smooth quadric downstairs

Let
$$
p=[1:1:1:1:0]\in\mathbb P^4
$$
be the active translation point. The full cubic is independent of $s$:
$$
T_3=P(Z)+R^3.
\tag{26}
$$
By (20), the full quadric is also independent of $s$ under (7). Projection from $p$ has target
$$
\mathbb P(C\oplus\mathbb C R)\simeq\mathbb P^3.
$$
The original quadric downstairs is
$$
Q_0(Z,R)=\frac14\tau\bigl(Z(D_0+2FI_C)Z\bigr)+mR^2.
\tag{27}
$$
It has rank four by (19) and (21), so its projective zero set is smooth.

The original cubic downstairs is
$$
S_0(Z,R)=P(Z)+R^3.
\tag{28}
$$
It is irreducible by the essential-dimension argument in the preceding quadric theorem: $\operatorname{ess}P$ has dimension three, so $P$ cannot be a cube, and a reducible cubic in $R$ would make it a rational-function cube and therefore a polynomial cube.

In particular $Q_0$ does not divide $S_0$. The intersection
$$
Q_0=S_0=0\quad\text{in }\mathbb P^3
\tag{29}
$$
is an effective complete-intersection curve of degree six. It is not assumed irreducible or reduced.

An auxiliary projective coordinate choice identifies the already defined smooth quadric $Q_0=0$ with $\mathbb P^1\times\mathbb P^1$. Its hyperplane class is $(1,1)$, and the divisor cut by the original cubic is of class $(3,3)$. This coordinate identification classifies the original geometric constraint; it does not replace the original form $K$ or the original moment equations.

## 5. All physical base divisors are retained

The preceding quadric theorem gives the original basepoint-free normalization map
$$
\varphi:\mathbb P^1\longrightarrow\Gamma\subset\mathbb P^4,\qquad
z\longmapsto[q_1(z):q_2(z):q_3(z):q_4(z):R(z)],
\tag{30}
$$
where the five polars are independent binary quintics, $\Gamma$ has degree five, and $\varphi$ is birational.

For projection from $p$, the four relevant quintics are the three independent central coordinates of
$$
Z(z)=q(z)-\tau(q(z))1
$$
and the fourth coordinate $R(z)$. They are linearly independent: a relation among them would be a relation among the original five polars.

These four quintics may have a common binary divisor. Let its full scheme-theoretic degree be $b$. It includes all preimages of $p$ with their actual base multiplicities; no assumption of a unique preimage or a transverse passage is made. After dividing by this common divisor, the four independent sections have degree $5-b$. Since binary forms of that degree have dimension $6-b$, their independence implies
$$
0\le b\le2.
\tag{31}
$$
They define a basepoint-free morphism
$$
\psi:\mathbb P^1\longrightarrow C_\Gamma\subset\mathbb P^3
\tag{32}
$$
whose image is integral and spans $\mathbb P^3$. The image lies on the actual $Q_0$ and $S_0$ by the full original physical identities.

An integral nonplanar curve in $\mathbb P^3$ has degree at least three: choose three noncollinear points of it; their plane, if it does not contain the curve, already meets it in at least three points. Let $r$ be the generic degree of (32) and $\delta=\deg C_\Gamma$. The pullback of a general hyperplane gives
$$
r\delta=5-b.
\tag{33}
$$
For $b=0,1,2$, the right side is respectively $5,4,3$. Together with $\delta\ge3$, this forces
$$
\boxed{r=1,\qquad \deg C_\Gamma=5-b.}
\tag{34}
$$
Thus (32) is the normalization map of an integral rational curve of degree five, four or three. The case $b=0$ is precisely the case in which $p$ is not on the original image. The cases $b=1,2$ have not been excluded.

## 6. Exact bidegrees and residual divisors

Write the class of $C_\Gamma$ on the smooth quadric as $(a,c)$, using a new letter $c$ here only for the second ruling degree. An integral nonplanar curve has
$$
a\ge1,\qquad c\ge1,\qquad a+c=5-b.
\tag{35}
$$
As it is a component of the original $(3,3)$ divisor, its residual divisor after subtracting one copy is effective; hence $a,c\le3$.

Its multiplicity in that divisor is exactly one. Otherwise $2a\le3$ and $2c\le3$, which would force $a=c=1$ and degree two, contradicting (34). Thus the residual classes in the following table are actual effective divisors. They need not be reduced or irreducible.

| Base degree $b$ | Class of $C_\Gamma$, up to swapping rulings | Degree of $C_\Gamma$ | Residual class, with the same ruling order | Residual degree |
|---:|---|---:|---|---:|
| $0$ | $(2,3)$ | $5$ | $(1,0)$ | $1$ |
| $1$ | $(1,3)$ | $4$ | $(2,0)$ | $2$ |
| $1$ | $(2,2)$ | $4$ | $(1,1)$ | $2$ |
| $2$ | $(1,2)$ | $3$ | $(2,1)$ | $3$ |

In particular the basepoint-free projection case $b=0$ leaves exactly one ruling line of the original smooth quadric as the residual component of the original cubic section. This conclusion is conditional on $b=0$; it is not used to delete the two other base degrees.

The arithmetic genus of a curve of class $(a,c)$ on $\mathbb P^1\times\mathbb P^1$ is
$$
p_a=(a-1)(c-1).
\tag{36}
$$
This follows directly from the exact sequence of its divisor and $\chi(\mathcal O(r,s))=(r+1)(s+1)$. Since the normalization is $\mathbb P^1$, the sum of its singularity delta invariants equals this arithmetic genus. Therefore the degree-five case has total delta invariant two; the degree-four classes $(1,3)$ and $(2,2)$ have respectively zero and one; and the degree-three case has zero. These are geometric restrictions, not assertions that such a curve satisfies the remaining original gradient conditions.

## 7. What is established and what remains

On the entire original translation-singular locus (7), complete criticality now forces
$$
F\ne0,\quad m\ne0,\quad
G\ \text{invertible},\quad
\operatorname{rank}N=4,\quad
\chi_{D_0}(t)=t^3+2Ft^2+\frac83m^3.
\tag{37}
$$
The physical curve projects birationally onto one of the precisely listed components of an original smooth quadric's $(3,3)$ section. All possible base multiplicities, the repeated-eigenvalue locus, and every residual divisor are retained.

The complementary coefficient locus $L\ne0$ is not addressed by this classification. Nor is any listed $L=0$ case declared empty. The original six mean, eleven second-moment and sixteen highest equations remain simultaneous conditions throughout; finite-dimensional geometry here does not establish Bell nonvanishing or the Hilbert invariant-subspace theorem.

