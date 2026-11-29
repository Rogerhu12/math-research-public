# R150: the entire original HKy-zero locus is excluded in the four-reduced-unit rank-four branch

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved exclusion of the stated additional original condition.** In the essential-four outer-mean branch with four reduced unit points and one isolated reduced zero point, no complete original critical point satisfies $HKy=0$. Consequently, when the original second-gradient quadric is singular in the common active translation direction, its original quadratic value $F=\tfrac12y^{\mathsf T}Ky$ is nonzero. The remaining translation-singular locus with $F\ne0$ is not excluded by this paper.

This is a pure proof from the complete original mean and highest equations. No mathematical computation has been executed.

## 1. Exact original scope and the equations used

Assume the original outer-mean hypotheses
$$
\operatorname{rank}\operatorname{Cat}_{3\times4}(y)=3,\qquad
\dim\operatorname{ess}(T_3)=4,\qquad y\notin\operatorname{ess}(T_3),
\tag{1}
$$
and the reduced length-five support with one zero point of the same normalizing element and four unit points. Use the exact normalization in [the original five-point Gram theorem, Sections 1--3](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md):
$$
\begin{split}
y&=\sum_{i=1}^4a_i u_i,\qquad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\\
V&=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad\sum_i a_i=1.
\end{split}
\tag{2}
$$
The five vectors are independent original physical curve representatives. The unchanged six-dimensional $K$ is nondegenerate and each physical vector is isotropic.

Put
$$
\begin{gathered}
G_{ij}=u_i^{\mathsf T}Ku_j,\quad U_i=u_i^{\mathsf T}Kw,\quad
\tau(X)=\sum_i a_iX_i,\quad A=\operatorname{diag}(a_i),\\
D_K=GA,\qquad d=G(a_1,a_2,a_3,a_4)^{\mathsf T},\qquad
F=\frac12\tau(d),\qquad m=\tau(U).
\end{gathered}
\tag{3}
$$
The complete original mean equations give
$$
e_i-2(D_Kd)_i-2d_i^2+4Fd_i=0,\qquad
e_i=\sum_j a_jG_{ij}^2,
\tag{4}
$$
and the zero-point component is
$$
\tau(U^2)=2m^2.
\tag{5}
$$
The full highest identity is $P(q(z))+R(z)^3\equiv0$, with
$$
P(X)=\frac12\tau((X-\tau(X)1)^3).
\tag{6}
$$
Its necessary values at the four active points and the zero point are
$$
P(G_{i,\bullet})=-U_i^3,\qquad P(U)=0.
\tag{7}
$$
The normalization of the fifth point gives its cubic coefficient exactly one. Equations (5)--(7) therefore imply
$$
\tau(U^3)=4m^3.
\tag{8}
$$
These identities all come from the same original tensors. Evaluations (7) are used only as necessary consequences; they do not replace the complete highest identity or the eleven original second-moment equations.

## 2. Consequences of the original condition HKy = 0

From (2)--(3),
$$
HKy=\frac14\sum_i a_i d_i u_i.
\tag{9}
$$
The four active vectors are independent and all $a_i$ are nonzero. Hence
$$
HKy=0\quad\Longleftrightarrow\quad d=0.
\tag{10}
$$
In particular $F=0$. The actual means (4) then give
$$
e_1=e_2=e_3=e_4=0.
\tag{11}
$$

Set
$$
B=AGA,\qquad B_{ij}=a_i a_jG_{ij}.
\tag{12}
$$
This notation denotes a weighted Gram matrix, not a new freely chosen bilinear form. It is symmetric, has zero diagonal and satisfies $B1=Ad=0$. Solving these four row-sum equations gives
$$
B=
\begin{pmatrix}
0&x&y&z\\
x&0&z&y\\
y&z&0&x\\
z&y&x&0
\end{pmatrix},
\qquad x+y+z=0.
\tag{13}
$$
If $x=y=z=0$, then $G=0$. This would make the span of the four independent active physical vectors totally isotropic for a nondegenerate symmetric form in dimension six, which is impossible. Thus at least one of $x,y,z$ is nonzero.

Write $\alpha_i=1/a_i$. Multiplying the four equations (11) by $a_i^2$ gives exactly
$$
\begin{split}
S_1&=\alpha_2x^2+\alpha_3y^2+\alpha_4z^2=0,\\
S_2&=\alpha_1x^2+\alpha_3z^2+\alpha_4y^2=0,\\
S_3&=\alpha_1y^2+\alpha_2z^2+\alpha_4x^2=0,\\
S_4&=\alpha_1z^2+\alpha_2y^2+\alpha_3x^2=0.
\end{split}
\tag{14}
$$
No half-weight or zero edge has been canceled.

## 3. The entire zero-edge case

If any one of $x,y,z$ vanishes, permuting the four active indices lets us take $x=0$. Since they are not all zero, $z=-y\ne0$.

Equations $S_1=S_3=0$ give
$$
\alpha_3+\alpha_4=0,\qquad
\alpha_1+\alpha_2=0.
\tag{15}
$$
All weights are nonzero, so these are respectively
$$
a_3+a_4=0,\qquad a_1+a_2=0.
$$
Their sum contradicts $\sum_i a_i=1$. Thus every remaining possibility has
$$
xyz\ne0.
\tag{16}
$$

## 4. The actual means force all four weights to be one quarter

Take the three signed combinations of (14):
$$
\begin{split}
S_1+S_2-S_3-S_4
&=(\alpha_1+\alpha_2-\alpha_3-\alpha_4)(x^2-y^2-z^2),\\
S_1+S_3-S_2-S_4
&=(\alpha_1+\alpha_3-\alpha_2-\alpha_4)(y^2-x^2-z^2),\\
S_1+S_4-S_2-S_3
&=(\alpha_1+\alpha_4-\alpha_2-\alpha_3)(z^2-x^2-y^2).
\end{split}
\tag{17}
$$
Because $x+y+z=0$, the second factors are $2yz,2xz,2xy$. They are all nonzero by (16). Therefore
$$
\alpha_1+\alpha_2=\alpha_3+\alpha_4,\quad
\alpha_1+\alpha_3=\alpha_2+\alpha_4,\quad
\alpha_1+\alpha_4=\alpha_2+\alpha_3.
\tag{18}
$$
These equations imply equality of all four $\alpha_i$, hence equality of all four weights. The original normalization fixes them:
$$
a_1=a_2=a_3=a_4=\frac14.
\tag{19}
$$
Equation $S_1=0$ further gives
$$
x^2+y^2+z^2=0.
\tag{20}
$$
In particular,
$$
x^3+y^3+z^3=3xyz\ne0.
\tag{21}
$$
The proof of (19) has included the entire half-weight locus; no prior half-weight exclusion was invoked.

## 5. The fifth original node gives an impossible cube-root sum

By (12) and (19), $G=16B$. Every row of $G$ is therefore a permutation of
$$
(0,16x,16y,16z).
$$
Its $\tau$-mean is zero, since $d=0$. Using (6), (19) and (21) gives the same nonzero value at all four active nodes:
$$
P(G_{i,\bullet})
=\frac12\tau(G_{i,\bullet}^3)
=1536\,xyz.
\tag{22}
$$
Thus the original highest values (7) give
$$
U_i^3=c,\qquad c=-1536\,xyz\ne0
\quad(i=1,2,3,4).
\tag{23}
$$

Choose a complex cube root $\rho^3=c$ and write
$$
U_i=\rho\zeta_i,\qquad \zeta_i^3=1,\qquad
S=\zeta_1+\zeta_2+\zeta_3+\zeta_4.
\tag{24}
$$
This is a finite classification of nonzero values, not a deletion of any original root. With the actual weights (19),
$$
m=\frac{\rho S}{4},\qquad \tau(U^3)=c.
$$
The zero-point mean (5) and highest equation $P(U)=0$ have already given (8). Hence
$$
c=4m^3=\frac{cS^3}{16},
\qquad\text{so}\qquad S^3=16.
\tag{25}
$$

Let $\omega$ be a primitive cube root of unity. Multiplying all $\zeta_i$ by a common cube root does not change $S^3$. The complete multiplicity patterns of four choices from $\{1,\omega,\omega^2\}$ are as follows.

| Multiplicities, up to rotation of the roots | Possible value of $S^3$ |
|---|---|
| $4+0+0$ | $64$ |
| $3+1+0$ | $19+18\omega$ or $19+18\omega^2$ |
| $2+2+0$ | $-8$ |
| $2+1+1$ | $1$ |

This table follows by the expansions $(3+\omega)^3=19+18\omega$ and $2+2\omega=-2\omega^2$, together with $1+\omega+\omega^2=0$. None of its entries is $16$. For the only nonrational pair, the differences have product
$$
(19+18\omega-16)(19+18\omega^2-16)
=(3+18\omega)(3+18\omega^2)=279\ne0.
\tag{26}
$$
This contradicts (25). All four original values $U_i$ and the fifth node's nonzero cubic coefficient have been used.

We conclude
$$
\boxed{HKy\ne0}
\tag{27}
$$
at every complete critical point in the stated branch.

## 6. Exact consequence for the translation-singular quadric locus

Use the complete original quadric
$$
N(X,R)=N_B(X)+mR^2,
$$
where
$$
N_B(X)=
\frac12\tau((d-F)X^2)-\tau(X)\tau(dX)
+F\tau(X)^2+\frac14\tau(XD_KX).
\tag{28}
$$
Its polarization satisfies
$$
N_B(1,X)=\frac14\tau((d-2F)X),\qquad N_B(1)=0.
\tag{29}
$$
These are the identities used in [the original nonzero-quadric and rational-quintic proof](R150-appendix-essential-four-unit-four-reduced-points-original-quadric-and-rational-quintic.md).

Decompose $X=Z+s1$ with $\tau(Z)=0$. Then
$$
N(X,R)=s\,L(Z)+N_B(Z)+mR^2,\qquad
L(Z)=\frac12\tau((d-2F)Z).
\tag{30}
$$
The restriction of $\tau(XY)$ to $\ker\tau$ is nondegenerate, since $\tau(1)=1$. Also $\tau(d-2F)=0$. Therefore
$$
L=0\quad\Longleftrightarrow\quad d=2F1.
\tag{31}
$$
On this entire locus, $F=0$ would give $d=0$ and hence $HKy=0$, which has just been excluded. Thus
$$
\boxed{L=0\quad\Longrightarrow\quad F\ne0,\qquad
HKy=\frac F2\,y\ne0.}
\tag{32}
$$

This does not remove the locus $L=0,F\ne0$. It retains the actual double-cone geometry for subsequent analysis. The complementary locus $L\ne0$ and every triangle open of the preceding theorem remain subject to all original mean, second-moment and highest equations.

All arguments took place in the original complex model, with the full five-point support, no root selection, and no assumption that a finite-dimensional or geometric necessary condition settles the invariant-subspace problem.

