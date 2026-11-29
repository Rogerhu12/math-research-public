# R150: zero-leaf triangle heads are units and the complete neighbor reconstruction is linear

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved original head-zero exclusions and an exact remaining interface.** On the zero-leaf branch of the essential-four, rank-four, four-reduced-unit-point model, each of three original third-node equations has a nonvanishing second-moment coefficient, with a displayed ordinary unit certificate. The unique neighboring active vector is determined, if it exists, by the complete highest identity. The complete original means, eleven second-gradient equations and sixteen highest equations have an affine linear presentation in that same neighboring vector, with its full physical-curve condition retained.

No source is executed. Neither this reconstruction nor its head certificates exclude the entire remaining triangle branch.

## 1. Original scope and notation

Use [the zero-leaf triangle theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-forces-active-triangle.md) and [the unique-half-weight exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-unique-half-weight.md).

The zero singleton is $w$, its unique active neighbor is $A$, and the other three original physical vectors are $v_1,v_2,v_3$. Their actual weights satisfy
$$
a_A=\frac12,\qquad b_1+b_2+b_3=\frac12,\qquad
b_i\ne0,\quad b_i\ne\frac12.
\tag{1}
$$
All three pairings $K(v_i,v_j)$ for $i\ne j$ are nonzero, while $K(w,v_i)=0$. Put
$$
G=(K(v_i,v_j))_{i,j=1}^3,\quad
\tau(Z)=\sum_i b_i Z_i,\quad
D=G\operatorname{diag}(b_i),\quad h=D1,\quad F=\frac12\tau(h).
\tag{2}
$$
Thus $\tau(1)=1/2$, and $G$ and $D$ are invertible. These are the three-point objects; $F$ in this paper is not the full four-point square mean.

For the neighboring vector, put
$$
r_i=K(A,v_i),\quad a=\tau(r),\quad g=K(A,w)\ne0.
\tag{3}
$$
The full row sums are $d_A=a$ and $d_i=r_i/2+h_i$, and the full scalar is $F_{\rm all}=a/2+F$.

The complete normalized tensors remain
$$
y=\frac12A+\sum_i b_iv_i,\quad
H=\frac18A^{\otimes2}+\frac14\sum_i b_iv_i^{\otimes2},\quad
V=\frac1{16}A^{\otimes3}+\frac18\sum_i b_iv_i^{\otimes3}
 +\frac14w^{\otimes3}.
\tag{4}
$$
The original rank, essential-space and outer-mean hypotheses are retained.

## 2. A binary ordinary-moment identity with its complete unit target

Take two independent ordinary node variables of weights $c,d$, both nonzero, and two nonzero scalars $x,y$. Their ordinary moments are
$$
\Lambda(X)=c,\quad \Lambda(X^2)=c(c-\tfrac12),\quad
\Lambda(X^3)=c(c-\tfrac12)(c-1),
$$
and similarly for $Y$ with weight $d$. Put
$$
S=c+d,\quad M=cx+dy,\quad L=x+y,
$$
$$
B_2=\Lambda((xX+yY)^2),\qquad
B_3=\Lambda((xX+yY)^3).
$$
The two-atom power-sum recurrences give the ordinary identities
$$
B_2=M^2-\frac L2M+\frac{xyS}{2},
\qquad
B_3=(M-L)B_2+\frac{xy(2S-1)}2M.
\tag{5}
$$
Consequently
$$
\begin{split}
&2\bigl[xy(2S-1)+(2M-L)(M-L)\bigr]B_2\\
&\hspace{15mm}-2(2M-L)B_3
=x^2y^2S(2S-1).
\end{split}
\tag{6}
$$
This is an ordinary polynomial identity before taking any quotient. In particular it retains repeated roots and nilpotent components. It is not merely a pointwise assertion that two scalar equations have no common root.

## 3. Three previously unpaid original coefficients are units

Fix $i$, and let $j,k$ be the other two three-point indices. Apply Section 2 with
$$
c=b_j,\quad d=b_k,\quad x=G_{ij},\quad y=G_{ik}.
$$
Write
$$
Q_i=\Lambda((G_{ij}X_j+G_{ik}X_k)^2),\quad
C_i=\Lambda((G_{ij}X_j+G_{ik}X_k)^3).
\tag{7}
$$
Equivalently,
$$
Q_i=h_i^2-\frac12e_i,\qquad
e_i=\sum_j b_jG_{ij}^2.
$$

The independent original third-moment derivative at the physical node $v_i$ is
$$
\mathcal C_i=C_i+\frac32r_iQ_i=0.
\tag{8}
$$
Indeed, the graph row at $i$ is $r_iX_A+G_{ij}X_j+G_{ik}X_k$; the first moment at $A$ is $1/2$ and its second and third moments are zero. The zero singleton has no edge to $i$. Thus (8) is the actual coefficient of the third ordinary node moment, not a derivative of a constrained family.

Here $S=1/2-b_i$, so
$$
S(2S-1)=2b_i(b_i-\tfrac12)=2\beta(b_i).
$$
All factors in $x^2y^2S(2S-1)$ are nonzero by the already established graph and weight theorems.

Combining (6) and (8) gives the full ordinary certificate
$$
\begin{split}
2x^2y^2\beta(b_i)
={}&\Bigl\{2xy(2S-1)
 +(2h_i-x-y)\,[\,2h_i-2x-2y+3r_i\,]\Bigr\}Q_i\\
&-2(2h_i-x-y)\mathcal C_i.
\end{split}
\tag{9}
$$
The left side is a product of previously proved units. Hence, in the complete original quotient,
$$
\boxed{Q_1Q_2Q_3\ne0,\qquad
r_i=-\frac{2C_i}{3Q_i}.}
\tag{10}
$$
More precisely, dividing the first coefficient in braces in (9) by its old unit target gives an inverse of $Q_i$ modulo the original equation $\mathcal C_i$. Thus the entire $Q_i=0$ locus is excluded scheme-theoretically on this original localized branch.

The $Q_i$ were not presumed to be weight units on an unrestricted parameter space. Their payment uses (8). No pure-parameter norm of a $Q_i$ is inverted.

## 4. The full six original means reduce to four affine rows

Define the three-point residual means
$$
E_i^{B}=e_i-2(Dh)_i-2h_i^2+4Fh_i.
\tag{11}
$$
Direct substitution of (2)--(3) into the unchanged original four-point means gives
$$
E_A=-2\tau(hr)+4Fa,
\tag{12}
$$
$$
E_i=E_i^B-(Dr)_i+2h_i a+2(F-h_i)r_i,\qquad i=1,2,3.
\tag{13}
$$
Every displayed expression is affine linear in the same neighboring vector $A$, since $r_i=K(A,v_i)$.

The zero mean is already identically satisfied:
$$
E_w=\frac12g^2-2(g/2)^2=0.
$$
To check completeness, use the exact original mean-vector formula from the five-point model:
$$
\frac13K^{-1}\nabla_y Q_3
=\frac14\sum_{\rm active}a_i(4Q_2^{\rm all}-E_i)u_i
-\frac12E_w w.
\tag{14}
$$
All five physical columns are independent and all active weights are nonzero. The same actual equations have
$\sum_{\rm active}a_iE_i=8Q_2^{\rm all}$.
Therefore the full six-vector equation (14) is equivalent to $E_A=E_1=E_2=E_3=0$ on this zero-leaf model. The passage to four rows uses these original five columns and the already exact value of $E_w$.

There is a further useful exact replacement. Put
$$
Q_2^B=F^2-\frac12\tau(h^2)+\frac18\operatorname{tr}(D^2).
\tag{15}
$$
For
$$
\mathcal Lr=-Dr+2h\,\tau(r)+2(F-h)\mathbin{\circ}r,
$$
where the last product is coordinatewise, self-adjointness of $D$ for $\tau$ gives
$$
\tau(E^B)=8Q_2^B,\qquad
\tau(\mathcal Lr)=\frac32E_A.
\tag{16}
$$
Thus (12)--(13) are also equivalent to the purely three-point condition $Q_2^B=0$ and the three affine rows $E^B+\mathcal Lr=0$. This does not claim that the omitted three-point model is itself a complete critical point.

## 5. All eleven second-gradient equations remain affine in that same vector

For a physical parameter $z$, set
$$
Y_i(z)=K(v_i,v_{\rm hom}(z)),\quad
q_A(z)=K(A,v_{\rm hom}(z)),\quad
R(z)=K(w,v_{\rm hom}(z)),\quad u(z)=\tau(Y(z)).
$$
Define
$$
\ell(Y)=F\,\tau(Y)-\frac12\tau(hY),
\tag{17}
$$
$$
Q_B(Y)=\frac12\tau((h-F)Y^2)-\tau(Y)\tau(hY)
 +F\tau(Y)^2+\frac14\tau(YDY).
\tag{18}
$$
The notation $Q_B$ here denotes this displayed quadric, not the square value (15).

The complete original physical second-gradient polynomial is exactly
$$
\begin{split}
\mathcal N(z)={}&q_A(z)\ell(Y(z))+Q_B(Y(z))\\
&+\frac14\tau\!\left[
r_i\left(Y_i(z)^2-2u(z)Y_i(z)-\tau(Y(z)^2)+2u(z)^2\right)
\right]\\
&+\frac g2R(z)^2.
\end{split}
\tag{19}
$$
The equation is $\mathcal N(z)\equiv0$, with all eleven homogeneous coefficients retained.

For verification, start from the original quadric
$$
N_{\rm act}(X)=\frac12\tau_{\rm all}((d-F_{\rm all})X^2)
-\tau_{\rm all}(X)\tau_{\rm all}(dX)
+F_{\rm all}\tau_{\rm all}(X)^2
+\frac14\tau_{\rm all}(XD_{\rm all}X).
$$
Insert $\tau_{\rm all}(X)=X_A/2+\tau(Y)$, $d_A=a$,
$d_i=r_i/2+h_i$, and $F_{\rm all}=a/2+F$. Its $X_A^2$ coefficient cancels exactly. The $X_A$ coefficient is (17); the remaining terms are (18) and the middle line of (19). The zero-singleton contribution is the original $mR^2=(g/2)R^2$. This proves (19) without deleting a cross term or replacing an original row.

Every term in (19) is affine linear in $A$: $q_A,r_i,g$ are actual linear pairings with $A$. There is no inverse of $\ell$, an individual coefficient of it, or an edge from $A$.

Moreover $\ell(Y(z))$ is not the zero polynomial. If it were, independence of the three physical polars would imply $h_i=2F$ for each $i$. Taking $\tau$ gives $2F=F$, so $F=0$ and $h=0$, contradicting $h=G(b_1,b_2,b_3)^{\mathsf T}$ with $G$ invertible and nonzero weights.

At the zero point $w$, all $Y_i$ vanish and $R$ has a double zero. The actual value $q_A(w)$ is nonzero. Hence (19) implies
$$
\operatorname{ord}_w\ell(Y(z))\ge2.
\tag{20}
$$
This is a full physical jet constraint, not just a graph value.

## 6. The complete highest identity determines the neighbor uniquely

Use the normalized three-point functional $\sigma=2\tau$, so $\sigma(1)=1$. Put
$$
\bar Y=\sigma(Y),\qquad
V_2=\sigma(Y^2)-\bar Y^2,\qquad
V_3=\sigma((Y-\bar Y)^3).
\tag{21}
$$
The unchanged four-active central cubic at weight $1/2$ for $A$ is
$$
P(q_A,Y)=\frac18\bigl[2V_3-3(q_A-\bar Y)V_2\bigr].
$$
Thus all sixteen highest equations are precisely the sixteen coefficients of
$$
\boxed{3V_2q_A=2V_3+3\bar YV_2+8R^3.}
\tag{22}
$$

The polynomial $V_2$ is nonzero. Its quadratic form in three independent coordinates has matrix
$\operatorname{diag}(\sigma_i)-(\sigma_i\sigma_j)$, with
$\sigma_i=2b_i$. It has radical spanned by $1$, and each principal two-by-two minor is $\sigma_1\sigma_2\sigma_3\ne0$. Its rank is exactly two. Over $\mathbb C$ it is a product of two independent nonzero linear forms. Each such form, composed with the three independent physical polars $Y_i(z)$, remains a nonzero polynomial. Their product cannot vanish in the binary polynomial ring.

Multiplication by this nonzero binary decic is therefore injective on the six-dimensional space of binary quintics. Consequently (22), if solvable, has exactly one binary quintic $q_A$, and nondegeneracy of the original $K$ gives exactly one vector $A$. This is uniqueness for fixed $w,v_i,b_i$; no coefficient of $V_2$ was selected or inverted.

The corresponding coefficient matrix is the full sixteen-by-six matrix for multiplication by $3V_2$, composed with the fixed isomorphism $A\mapsto q_A$. It has rank six at every point of the indicated parameter space. Its six-by-six minors therefore give a complete local recovery cover. No chosen leading coefficient is asserted to be a global unit.

There is a further exact physical consequence. At the point of $v_i$,
$$
V_2(Kv_i)=2e_i-4h_i^2=-4Q_i\ne0.
\tag{23}
$$
At $w$, all $Y_i$ have a zero and $R$ has a double zero. In (22), the terms $V_3,\bar YV_2,R^3$ have orders at least $3,3,6$, while $q_A(w)\ne0$. Hence
$$
\operatorname{ord}_w V_2\ge3.
\tag{24}
$$
Together with the exact divisor $\operatorname{div}R=2[w]+\sum_i[v_i]$ and (23), this proves the homogeneous gcd statement
$$
\boxed{\gcd(V_2,R)\ \text{has divisor exactly }2[w].}
\tag{25}
$$
It retains arbitrary higher contact of $V_2$ at $w$; it does not assume that its third-order coefficient is nonzero.

## 6.1. The three actual polars have exactly one common simple zero

There is a further physical constraint on the fixed three-point input. The common zero divisor of \(Y_1,Y_2,Y_3\) is exactly \([w]\), with multiplicity one.

Use the already published original coefficient isomorphism in [the tangent-polar theorem, Section 2](R150-appendix-original-physical-tangent-polars-never-square-divide.md):
\[
k(s,t)=-\ell_s(t)^2q_s(t),\qquad
s\longmapsto[q_s]
\]
is the degree-three Veronese embedding followed by the fixed invertible coefficient matrix \(C_q\), whose determinant is \(70\). Here \(\ell_s\) is the homogeneous linear form vanishing at \(s\), and each \(q_s\) is a binary cubic. We reuse that exact original identity and do not rerun its certificate.

Let \(s\) be the support parameter of \(w\). The three distinct residual roots of \(q_s\) are exactly the parameters of \(v_1,v_2,v_3\). If a point \(z\) were a common zero of their three polars, symmetry of \(k\) would make \(k(z,t)\) vanish at those three parameters. The point \(z\) cannot equal one of them, because the other two pairings there are nonzero. Thus \(q_s\) divides \(k(z,t)=-\ell_z(t)^2q_z(t)\), and \(q_s\) is coprime to \(\ell_z\). It follows that \(q_s\) divides \(q_z\). They have the same binary degree, so they are proportional. The established projective embedding then gives \(z=s\). This argument is homogeneous and includes a residual point at infinity.

If the common multiplicity at \(s\) were at least two, differentiation in a local source coordinate and symmetry would imply that the source derivative of \(q_s\) vanishes at all three distinct residual roots. Hence that derivative would be proportional to \(q_s\), contradicting the established immersion. The factors \(\ell_s(v_i)\) are nonzero, so no derivative term was lost in this implication. Nonzero physical scalings do not change these divisors.

Consequently, after dividing the three quintics by their one common factor \(\ell_s\), the resulting three quartics have no common zero and remain linearly independent. They are the same physical polars used in (19) and (22); this conclusion introduces no freely selected off-node coefficients.


## 7. Complete physical recovery and the remaining scope

For fixed $w,v_i,b_i$ satisfying the already stated physical support, weight and edge conditions, form the four affine mean rows (12)--(13), the eleven affine coefficients (19), and the sixteen affine coefficients (22). These are thirty-one affine rows in the same six coordinates of $A$.

They are imposed together with the full original physical-curve condition on $A=(A_0,\ldots,A_5)$:
$$
\operatorname{rank}
\begin{pmatrix}
A_0&A_1&A_2&A_3&A_4\\
A_1&A_2&A_3&A_4&A_5
\end{pmatrix}\le1,
\qquad K(A,w)\ne0.
\tag{26}
$$
The rank-one Hankel cone in (26) is the complete original rational-normal-curve cone, including its point at infinity. The nonzero pairing excludes its vertex and prevents $A$ from coinciding with $w$ or any $v_i$. Thus the original physical scaling, distinctness and isotropy of $A$ remain present. In deriving the affine forms, these original physical conditions, in particular $K(A,A)=0$, are retained; the text does not assert affine identities for a new unrestricted nonisotropic moment model.

Within the original normalized tensor model and its unchanged branch hypotheses, these rows and (26) give exactly the original complete mean, second-gradient and highest equations. One may instead use $Q_2^B=0$, three mean rows, eleven second-gradient rows and sixteen highest rows by (16). This is an exact replacement, not a claim that node-value equations alone imply the polynomial highest identity.

The new exclusions are the three entire $Q_i=0$ loci, with ordinary certificates (9). The resulting reconstruction determines the neighbor uniquely whenever a solution exists, and (20), (24)--(25) impose precise physical contact conditions. The three-point square value, the remaining affine consistency conditions and all physical Hankel equations still have to be satisfied. No remaining parameter locus is declared empty without an additional original argument.
