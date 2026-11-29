# R150: the peripheral square mean is nonzero on the entire zero-leaf triangle

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved an entire new original boundary exclusion.** In the essential-four, rank-four, isolated-zero, four-reduced-unit-point branch, suppose the zero singleton has exactly one active neighbor. Then the square mean of the other three active points is nonzero. The proof uses the complete original mean equations, the already proved triangle and weight conditions, and an exact two-dimensional compression. It includes the nonsemisimple case and does not require a selected edge-plane factor.

No mathematical source is executed. This excludes the peripheral square-mean-zero locus; it does not exclude the remaining zero-leaf triangle.

## 1. Original scope, notation, and the claimed unit

Use the unchanged original branch and the conclusions of:

- [zero leaf forces the peripheral triangle](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-forces-active-triangle.md);
- [the unique neighboring point is the only half-weight point](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-unique-half-weight.md);
- [the complete original means and neighbor reconstruction](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-unit-heads-and-complete-linear-neighbor-recovery.md).

Let $w$ be the original zero singleton, let $A$ be its unique active neighbor, and let $B_1,B_2,B_3$ be the other original physical vectors. All five original points remain distinct. Their weights and pairings satisfy
$$
a_A=\frac12,\qquad
b_1+b_2+b_3=\frac12,\qquad
b_i\ne0,\quad b_i\ne\frac12,
\tag{1}
$$
$$
K(w,B_i)=0,\qquad
g=K(w,A)\ne0,\qquad
G_{ij}=K(B_i,B_j)\ne0\quad(i\ne j),\qquad G_{ii}=0.
\tag{2}
$$
Thus
$$
\det G=2G_{12}G_{23}G_{31}\ne0.
\tag{3}
$$
These are actual original Gram entries; no new abstract Gram model replaces the physical-curve, rank, or essential-space conditions.

Put
$$
\tau(X)=\sum_{i=1}^3b_iX_i,\qquad
D=G\operatorname{diag}(b_1,b_2,b_3),\qquad
h=D1,\qquad F_B=\frac12\tau(h).
\tag{4}
$$
In particular,
$$
F_B=\frac12K\!\left(\sum_i b_iB_i,\sum_i b_iB_i\right).
$$
This is the three-point scalar, not the square mean of all four active points.

The result proved below is
$$
\boxed{F_B\ne0}
\tag{5}
$$
at every original solution of this zero-leaf branch. On each existing affine rank chart of the complete localized original coordinate algebra over $\mathbb C$, adjoining $F_B=0$ gives the unit ideal. Thus $F_B$ is available as a unit on that original quotient.

## 2. Complete original mean equations before imposing $F_B=0$

Write
$$
r_i=K(A,B_i),\qquad a=\tau(r),\qquad
e_i=\sum_j b_jG_{ij}^2.
\tag{6}
$$
The full four-point row sums and square mean are
$$
d_A=a,\qquad d_i=\frac12r_i+h_i,\qquad
F_{\mathrm{all}}=\frac a2+F_B.
$$
The exact original active residual means are
$$
E_A=-2\tau(hr)+4F_Ba,
\tag{7}
$$
$$
E_i=E_i^B-(Dr)_i+2h_i\,\tau(r)+2(F_B-h_i)r_i,
\tag{8}
$$
where
$$
E_i^B=e_i-2(Dh)_i-2h_i^2+4F_Bh_i.
\tag{9}
$$
Coordinatewise products are used in these formulas.

Their necessity comes from the unchanged complete original mean-vector identity
$$
\frac13K^{-1}\nabla_yQ_3
=\frac14\sum_{\mathrm{active}}a_i(4Q_2^{\mathrm{all}}-E_i)u_i
-\frac12E_ww.
\tag{10}
$$
The five physical columns are independent, all four active weights are nonzero, and
$\sum_{\mathrm{active}}a_iE_i=8Q_2^{\mathrm{all}}$.
Moreover the zero-leaf mean is exactly
$$
E_w=\frac12g^2-2(g/2)^2=0.
$$
Consequently the full original six-component mean equation is equivalent on this branch to
$$
E_A=E_1=E_2=E_3=0.
\tag{11}
$$

Define the peripheral square value
$$
Q_2^B=F_B^2-\frac12\tau(h^2)+\frac18\operatorname{tr}(D^2).
\tag{12}
$$
The self-adjointness of $D$ for the form $\tau(XY)$ gives the exact contractions
$$
\tau(E^B)=8Q_2^B,\qquad
\tau\!\left(-Dr+2h\,\tau(r)+2(F_B-h)r\right)=\frac32E_A.
\tag{13}
$$
Thus all original mean equations imply
$$
Q_2^B=0.
\tag{14}
$$
No derivative of a constrained weight family is used. In particular, (14) is not an assumption that the omitted three-point model is independently critical.

## 3. The two-dimensional compression and its complete trace identities

Normalize the peripheral functional by
$$
\sigma=2\tau,\qquad s_i=2b_i,\qquad
\sigma(1)=1.
\tag{15}
$$
The symmetric bilinear form
$$
\langle X,Y\rangle=\sigma(XY)
$$
on $\mathbb C^3$ is nondegenerate because every $s_i$ is nonzero. Its restriction to
$$
C=\ker\sigma
$$
is also nondegenerate: $\mathbb C^3=\mathbb C1\perp C$ and $\langle1,1\rangle=1$.

Let
$$
\pi X=X-\sigma(X)1,\qquad
\mathsf A=\pi D|_C.
\tag{16}
$$
The operator $D$ is self-adjoint for $\langle\, ,\,\rangle$, since
$s_iD_{ij}=2b_iG_{ij}b_j$ is symmetric. Hence $\mathsf A$ is self-adjoint on the two-dimensional nondegenerate space $C$.

Put $s=\sigma(h)=4F_B$. Relative to $\mathbb C1\perp C$, the scalar upper-left block of $D$ is $s$ and its lower-left block is $h-s1$. Therefore
$$
\operatorname{tr}\mathsf A=\operatorname{tr}D-s=-4F_B,
\tag{17}
$$
because $D_{ii}=0$. Squaring this block decomposition gives
$$
\operatorname{tr}(\mathsf A^2)
=\operatorname{tr}(D^2)-2\sigma(h^2)+\sigma(h)^2
=8Q_2^B+8F_B^2.
\tag{18}
$$
For example, the two off-diagonal block products have total trace
$2[\sigma(h^2)-s^2]$, which accounts for the signs in (18).

The two-by-two characteristic polynomial consequently gives the ordinary operator identity
$$
(\mathsf A+2F_B I_C)^2=4Q_2^B I_C.
\tag{19}
$$
This identity holds before imposing either $Q_2^B=0$ or $F_B=0$. It does not assume diagonalizability.

Now suppose, toward a contradiction, that $F_B=0$ at an original solution. By (14) and (19),
$$
\mathsf A^2=0,\qquad h\in C.
\tag{20}
$$

## 4. A nonzero self-adjoint nilpotent and its actual Gram entries

First $\mathsf A$ cannot be zero. If it were zero, the complete block decomposition at $F_B=0$ would be
$$
D=1\otimes\sigma(h\,\cdot)+h\otimes\sigma.
\tag{21}
$$
Its diagonal entries are $2s_i h_i$. Since $D_{ii}=0$ and $s_i\ne0$, this forces $h=0$ and then $D=0$, contradicting (2)--(3).

Thus $\mathsf A$ is a nonzero nilpotent operator on $C$. It has rank one, and its image equals its kernel. Choose a nonzero vector $z=(z_1,z_2,z_3)$ spanning that image. Self-adjointness and nondegeneracy give a nonzero scalar $\alpha$ such that
$$
\mathsf A X=\alpha z\,\sigma(zX),\qquad X\in C.
\tag{22}
$$
Indeed, if $\mathsf A=z\otimes\ell$, self-adjointness forces the nonzero functional $\ell$ to be a scalar multiple of $X\mapsto\langle z,X\rangle$.

Equations (20)--(22) give
$$
\sigma(z)=0,\qquad \sigma(z^2)=0,\qquad \alpha\ne0.
\tag{23}
$$
No eigenbasis is chosen. The nonsemisimple rank-one possibility is precisely the case being treated.

Every coordinate $z_i$ is nonzero. To see this, suppose $z_1=0$. Then
$s_2z_2+s_3z_3=0$ and
$s_2z_2^2+s_3z_3^2=0$ imply
$$
\frac{s_2(1-s_1)}{s_3}z_2^2=0.
$$
Here $s_2,s_3,1-s_1$ are nonzero by (1), so $z_2=z_3=0$, a contradiction. The same argument applies to each index.

The coordinates are also pairwise distinct. If $z_1=z_2=x$, the two equations in (23) imply
$(1-s_3)x^2/s_3=0$, and again $z=0$. This distinctness is recorded for completeness; only nonvanishing is needed in the final division below.

Set
$$
C_j=\sigma(z^j).
\tag{24}
$$
The coordinatewise identity obtained from $\prod_i(t-z_i)$, followed by $\sigma$, gives
$$
C_3=z_1z_2z_3\ne0,
\tag{25}
$$
because $\sigma(1)=1$ and $C_1=C_2=0$.

Extend (22) to $\mathbb C^3$ by the same formula. Since $\sigma(z)=0$, its value on $1$ is zero. The full operator is therefore
$$
D=1\otimes\sigma(h\,\cdot)+h\otimes\sigma
+\alpha z\otimes\sigma(z\,\cdot).
\tag{26}
$$
Its diagonal is zero, so
$$
0=2s_i h_i+\alpha s_i z_i^2,\qquad
h_i=-\frac{\alpha}{2}z_i^2.
\tag{27}
$$
Substituting this into (26), and using $D_{ij}=G_{ij}b_j=s_jG_{ij}/2$, proves
$$
\boxed{G_{ij}=-\alpha(z_i-z_j)^2.}
\tag{28}
$$
This is a derived identity for the original three physical Gram entries. The auxiliary coordinates do not replace the original physical vectors.

## 5. The exact peripheral mean residual

Equations (23) and (28) give, including the identically zero $j=i$ summand,
$$
e_i=\frac{\alpha^2}{2}\,
\sigma\bigl((z_i-z)^4\bigr)
=\frac{\alpha^2}{2}\left(z_i^4-4C_3z_i+C_4\right).
\tag{29}
$$
Likewise,
$$
D(z^2)=\alpha C_3z-\frac{\alpha}{2}C_4\,1,
\qquad
Dh=-\frac{\alpha^2}{2}C_3z+\frac{\alpha^2}{4}C_4\,1.
\tag{30}
$$
Since $h^2=\alpha^2z^4/4$ and $F_B=0$, the unchanged expression (9) reduces exactly to
$$
\boxed{E^B=-\alpha^2C_3z.}
\tag{31}
$$
In particular the three-point residual is not set to zero by itself.

For the same original neighbor vector $r$, put
$$
R_1=\sigma(zr),\qquad R_2=\sigma(z^2r).
\tag{32}
$$
The full operator (26)--(27) gives
$$
Dr=-\frac{\alpha}{2}R_2\,1
-\frac{\alpha}{2}z^2\sigma(r)+\alpha zR_1.
$$
Combining this with $2h\,\tau(r)=h\,\sigma(r)$ and $-2hr=\alpha z^2r$, the complete affine correction in (8) is
$$
-Dr+2h\,\tau(r)-2hr
=\alpha\left(z^2r-zR_1+\frac{R_2}{2}1\right).
\tag{33}
$$

## 6. Contradiction from the complete original means

Substitute (31) and (33) into the three original equations (8). Division by the nonzero scalar $\alpha$ gives
$$
z^2r-zR_1+\frac{R_2}{2}1=\alpha C_3z.
\tag{34}
$$
Apply $\sigma$. Its value on the first term is $R_2$, and its value on every term proportional to $z$ is zero. Hence
$$
\frac32R_2=0,\qquad R_2=0.
\tag{35}
$$
Since each $z_i$ is nonzero, each coordinate of (34) now gives
$$
z_i r_i=R_1+\alpha C_3.
\tag{36}
$$
Applying $\sigma$ to (36) yields
$$
R_1=R_1+\alpha C_3,
$$
contradicting $\alpha C_3\ne0$ from (22) and (25). This proves (5).

The divisions in this proof are only by the fixed nonzero constants $2,3$, the already nonzero weights $s_i,1-s_i$, and the explicitly proved nonzero quantities $\alpha,z_i$. In particular, no edge-plane coefficient, auxiliary variance factor, neighbor edge $r_i$, or selected physical jet is inverted.

## 7. Exact scope of the new conclusion

The proof excludes every complex original point on the indicated zero-leaf branch with $F_B=0$. The branch is covered by the existing affine rank charts and finite localizations of its original coordinate algebra. The weak Nullstellensatz therefore makes the ideal obtained by adjoining $F_B$ the unit ideal on each such chart. This is the stated original unit conclusion; it is not a claim that a global explicit Bézout multiplier was computed.

All complete original second-gradient and highest equations remain part of the original model. They are not weakened or substituted in this argument. Their earlier consequences supply the triangle and weight conditions (1)--(2); the new contradiction itself uses the full mean equations (7)--(14).

Thus every surviving zero-leaf triangle has
$$
\frac12K\!\left(\sum_i b_iB_i,\sum_i b_iB_i\right)\ne0.
$$
The remaining edge and weight parameters, the physical neighbor reconstruction, all eleven second-gradient coefficients and all sixteen highest coefficients are still required. This theorem supplies a new unit on that remaining original branch, with no assertion that the entire branch or the R150 problem has been resolved.
