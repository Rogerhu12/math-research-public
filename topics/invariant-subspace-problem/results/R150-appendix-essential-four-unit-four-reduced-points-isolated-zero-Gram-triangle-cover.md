# R150: a triangle is necessary in the original five-point Gram graph of the rank-four unit 1+1+1+1 branch

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved necessary open cover of the stated original branch.** A complete original critical point in the essential-four outer-mean branch, with rank-four second moment and one isolated zero point of the normalizing element, cannot have a triangle-free five-point Gram graph when the four unit points are reduced. Half-weights, zero third ordinary moments, missing Gram edges, rank-four Gram degeneracy and a physical point at infinity are all retained.

The proof is purely algebraic. It uses no executed elimination, new finite-field computation or continuation of a frozen calculation. It does not exclude the entire unit $1+1+1+1$ branch.

## 1. Exact branch and the original five-point tensors

Use the original six-dimensional space and the unchanged nondegenerate symmetric form $K$ from [the complete cubic Schur reduction](R150-appendix-six-mode-cubic-bell-third-moment-schur-reduction.md). Its physical curve is the binary quintic rational normal curve
$$
v_{\rm hom}(s,t)=(s^5,s^4t,s^3t^2,s^2t^3,st^4,t^5)^{\mathsf T},
\qquad
v_{\rm hom}^{\mathsf T}Kv_{\rm hom}=0.
\tag{1}
$$
In the original affine chart,
$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{2}
$$

Assume the hypotheses of [the essential-four outer-mean length-five reduction](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md):
$$
\operatorname{rank}\operatorname{Cat}_{3\times4}(y)=3,\qquad
\dim\operatorname{ess}(T_3)=4,\qquad
y\notin\operatorname{ess}(T_3).
\tag{3}
$$
We consider only the case in which the same original length-five algebra is reduced, the same normalizing element $L$ is zero at one point and nonzero at the other four, and $\operatorname{rank}H=4$.

Normalize the four active representatives by the same outer covector, and absorb the nonzero third-moment coefficient at the zero point into its representative. Write these five physical vectors as
$$
u_1,u_2,u_3,u_4,w.
$$
They lie at five distinct points of (1), are linearly independent, and give exactly
$$
\begin{split}
y&=\sum_{i=1}^4 a_i u_i,\\
H&=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\\
V&=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad
a_i\ne0,\quad \sum_{i=1}^4a_i=1.
\end{split}
\tag{4}
$$
The outer covector has value one on each $u_i$ and value zero on $w$. The normalization of $w$ uses a nonzero complex cube root; it changes no vanishing or nonvanishing Gram edge.

Let
$$
\tau(X)=\sum_{i=1}^4 a_iX_i,\qquad
P(X)=\frac12\tau\bigl((X-\tau(X)1)^3\bigr).
\tag{5}
$$
For an original ambient covector $r$, put $X_i=r(u_i)$ and $R=r(w)$. The full third ordinary moment is
$$
T_3(r)=P(X)+R^3.
\tag{6}
$$
The coefficient of $R^3$ is one throughout this paper. In particular, the fifth point has not been omitted.

Define the active Gram matrix, zero-point column and full Gram matrix by
$$
G_{ij}=u_i^{\mathsf T}Ku_j,\qquad
U_i=u_i^{\mathsf T}Kw,\qquad
\widehat G=
\begin{pmatrix}G&U\\U^{\mathsf T}&0\end{pmatrix}.
\tag{7}
$$
All diagonal entries vanish by (1). If $E=\operatorname{span}(u_1,u_2,u_3,u_4,w)$, then
$$
\dim E=5,\qquad
\dim(E\cap E^{\perp_K})\le1,\qquad
\operatorname{rank}\widehat G\ge4.
\tag{8}
$$
We allow both ranks four and five.

The previous exclusions of rank-three $H$, proper nonunit local defects, and other unit-complement partitions are recorded in [the current original branch register, Section 1.1](../open.md) and are not repeated here. Their scope leaves this reduced four-unit complement open; no unit $2+1+1$ normalization is used.

## 2. Complete original gradient dictionary

This section records the unchanged equations before selecting the necessary derivatives used later.

Let
$$
D_K=G\operatorname{diag}(a_1,a_2,a_3,a_4),\quad
d=D_K1,\quad F=\frac12\tau(d),\quad
e_i=\sum_j a_jG_{ij}^2,\quad m=\tau(U).
\tag{9}
$$
All products and powers inside $\tau$ are coordinatewise.

### 2.1 All six mean components

Set
$$
E_i=e_i-2(D_Kd)_i-2d_i^2+4Fd_i,\qquad
E_w=\tau(U^2)-2m^2.
\tag{10}
$$
The dimension-independent complete mean identity in [the original low-gradient calculation, Section 2](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md), with $p=Ky$, gives the ordinary ambient vector identity
$$
\frac13K^{-1}\nabla_y\mathcal Q_3
=\frac14\sum_{i=1}^4a_i(4Q_2-E_i)u_i-\frac12E_w w,
\tag{11}
$$
where
$$
Q_2=F^2-2p^{\mathsf T}Hp+2\operatorname{tr}((KH)^2)
=F^2-\frac12\tau(d^2)+\frac18\operatorname{tr}(D_K^2).
\tag{12}
$$
Indeed,
$$
\tau(E)=\operatorname{tr}(D_K^2)-4\tau(d^2)+8F^2=8Q_2.
\tag{13}
$$
The five vectors in (11) are independent. Thus the complete six-component mean gradient vanishes if and only if
$$
Q_2=0,\qquad E_1=E_2=E_3=E_4=E_w=0.
\tag{14}
$$
For the forward implication, (11) first gives $E_i=4Q_2$; tracing and using (13) gives $Q_2=0$. Conversely the displayed equations give the original vector equation. In fact $E_i=0$ already implies $Q_2=0$ by (13).

### 2.2 All eleven second-moment and sixteen highest equations

For a physical parameter $z\in\mathbb P^1$, use a homogeneous representative and put
$$
q_i(z)=u_i^{\mathsf T}Kv_{\rm hom}(z),\qquad
R(z)=w^{\mathsf T}Kv_{\rm hom}(z).
\tag{15}
$$
The full highest equation remains the binary degree-fifteen identity
$$
P(q(z))+R(z)^3\equiv0.
\tag{16}
$$
The original second-gradient tensor is
$$
N=T_{3,Ky}-F(yy^{\mathsf T}-2H)+4HKH.
\tag{17}
$$
Its polynomial on the five support coordinates is exactly
$$
N(X,R)=N_B(X)+mR^2,
\tag{18}
$$
where
$$
N_B(X)=
\frac12\tau((d-F)X^2)
-\tau(X)\tau(dX)
+F\tau(X)^2
+\frac14\tau(XD_KX).
\tag{19}
$$
Consequently all eleven original $H$ derivatives are retained as the degree-ten identity
$$
N_B(q(z))+mR(z)^2\equiv0.
\tag{20}
$$
Equations (17)--(20) are the dimension-independent identities of [the low-gradient calculation, Section 3](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md), specialized only through (4).

For clarity, their individual active and zero-point values are
$$
\begin{array}{ll}
P(G_{i,\bullet})=-U_i^3,&N_B(G_{i,\bullet})=-mU_i^2\quad(1\le i\le4),\\
P(U)=0,&N_B(U)=0.
\end{array}
\tag{21}
$$
Together with the zero mean, these imply
$$
\tau(U)=m,\qquad \tau(U^2)=2m^2,\qquad \tau(U^3)=4m^3.
\tag{22}
$$
Equivalently, for every polynomial $h$ of degree at most three,
$$
\tau(h(U))=\frac{h(0)+h(2m)}2.
\tag{23}
$$
This includes $m=0$. No division by $m$ is made. The pointwise equations (21) do not replace the full physical identities (16) and (20).

## 3. Why all fifteen node derivatives are original necessary equations

The derivative argument below is taken in the full original parameter space, not along the constrained normal form (4).

Keep the five physical vectors fixed, write $u_0=w$, and temporarily vary fifteen independent scalars
$$
Y=\sum_{i=0}^4 y_i u_i,\qquad
H'=\sum_{i=0}^4 h_i u_i^{\otimes2},\qquad
V'=\sum_{i=0}^4 v_i u_i^{\otimes3}.
\tag{24}
$$
These are legitimate original variations: $Y$ is an ambient mean, and each $u_i^{\otimes2}$ and $u_i^{\otimes3}$ is an original physical Hankel direction. The fixed nonzero scalings of the physical vectors do not affect this fact. In this variation we do not impose $\sum y_i=1$, $h_i=y_i/4$, or $v_i=y_i/8$.

Introduce independent node ordinary moments
$$
A_i=y_i,\qquad B_i=y_i^2-2h_i,\qquad
C_i=y_i^3-6y_i h_i+4v_i.
\tag{25}
$$
Each three-variable change of coordinates has triangular Jacobian with diagonal $(1,-2,4)$ and hence is invertible. At the point (4),
$$
\begin{array}{lll}
A_i=a_i,& B_i=\beta(a_i),& C_i=\gamma(a_i)\quad(i=1,\ldots,4),\\
A_0=0,&B_0=0,&C_0=1,
\end{array}
\tag{26}
$$
where
$$
\beta(a)=a(a-\tfrac12),\qquad
\gamma(a)=a(a-\tfrac12)(a-1).
\tag{27}
$$

Let $\Lambda$ be the product functional with node moments $1,A_i,B_i,C_i$ in degrees zero through three, and put
$$
\mathsf F(X)=\sum_{0\le i<j\le4}\widehat G_{ij}X_iX_j.
$$
The original complete potential restricted to (24) is exactly
$$
Q_{\rm node}=\Lambda\bigl(\mathsf F(X)^3\bigr).
\tag{28}
$$
To verify the source, the original operators are
$$
L_2=-\sum_i h_i\partial_{X_i}^2,\qquad
L_3=\frac23\sum_i v_i\partial_{X_i}^3,
$$
evaluated at $X_i=y_i$. Their moments in degrees one, two and three are precisely (25). The absence of diagonal Gram edges means $\mathsf F^3$ has degree at most three in each node, so no omitted higher moment is needed. This is also the node formula in [the original reduced-five-point rank-three proof, Section 4](R150-appendix-essential-four-reduced-five-point-rank-three-branch-is-empty.md); only its source identity is used here, not its rank-three conclusion.

If all original mean, $H$ and $V$ gradients vanish, the chain rule applied to (24) makes all fifteen derivatives with respect to $y_i,h_i,v_i$ vanish. The invertible change (25) therefore gives
$$
\partial_{A_i}Q_{\rm node}
=\partial_{B_i}Q_{\rm node}
=\partial_{C_i}Q_{\rm node}=0
\qquad(0\le i\le4).
\tag{29}
$$
One first differentiates (28) in its independent moments, and only then substitutes (26). Differentiating a formula after imposing the weight relations in (26) would not justify (29), and is not done.

## 4. Two elementary cubic facts and the physical zero-point column

For nonzero weights $a,b$, define the two-node third moment
$$
\mathcal C_{a,b}(x,y)
=\gamma(a)x^3+3\beta(a)b\,x^2y
 +3a\beta(b)\,xy^2+\gamma(b)y^3.
\tag{30}
$$

### 4.1 A cubic which is a cube

If $\mathcal C_{a,b}$ is the cube of a linear form, including the zero polynomial, then
$$
a+b=1.
\tag{31}
$$
Indeed, write its four binomially normalized coefficients as
$$
A=\gamma(a),\quad B=\beta(a)b,\quad
C=a\beta(b),\quad D=\gamma(b).
$$
A cube satisfies $B^2=AC$ and $C^2=BD$, whereas direct multiplication gives
$$
\begin{split}
B^2-AC&=\frac{a^2b(a-\tfrac12)}2(a+b-1),\\
C^2-BD&=\frac{ab^2(b-\tfrac12)}2(a+b-1).
\end{split}
\tag{32}
$$
If $a+b\ne1$, both differences force $a=b=1/2$, a contradiction. When $a+b=1$, direct substitution gives the sharper identity
$$
\mathcal C_{a,b}(x,y)=\gamma(a)(x-y)^3.
\tag{33}
$$
In particular the cubic may be zero when both weights equal $1/2$; that case has not been removed.

### 4.2 Opposite nonzero weights have no multiple root with both coordinates nonzero

For $a\ne0$,
$$
\begin{split}
\mathcal C_{a,-a}(x,y)
=\frac a2(x-y)\bigl[
 &(2a-1)(a-1)x^2+(1-4a^2)xy\\
 &+(2a+1)(a+1)y^2\bigr].
\end{split}
\tag{34}
$$
The bracket at $x=y$ is $3x^2$. Its discriminant is
$$
3(4a^2-1).
\tag{35}
$$
If $a\ne\pm1/2$, its projective roots are distinct and do not meet $x=y$. If $a=1/2$, the bracket is $3y^2$; if $a=-1/2$, it is $3x^2$. Thus every possible repeated root of (34) lies on a coordinate axis. In particular,
$$
xy\ne0\quad\Longrightarrow\quad
\mathcal C_{a,-a}(x,y)
=\partial_x\mathcal C_{a,-a}(x,y)=0
\ \text{is impossible}.
\tag{36}
$$
Euler's identity supplies the other first derivative in (36).

### 4.3 The column $U$ cannot vanish

The homogeneous binary quintic $R(z)$ from (15) is nonzero, since $K$ is nondegenerate, $w\ne0$, and the physical curve spans the original six-space. At the physical point of $w$, it has zero order at least two. In a local lift this follows from
$$
v^{\mathsf T}Kv=0,\qquad v^{\mathsf T}Kv'=0.
\tag{37}
$$
If $U=0$, $R$ also vanishes at each of the other four distinct support points. It would have at least six zeros counted with multiplicity, impossible for a nonzero binary quintic. Hence
$$
U\ne0.
\tag{38}
$$
This argument is local and homogeneous and includes any support point at infinity. It does not assume that the Gram matrix is nonsingular.

## 5. The bipartite case is impossible

Construct a graph on the five physical vertices by declaring an edge precisely when the corresponding off-diagonal entry of $\widehat G$ is nonzero. Suppose first that this graph is bipartite.

For a bipartition of sizes $p$ and $5-p$, its Gram matrix has the form
$$
\begin{pmatrix}0&C\\C^{\mathsf T}&0\end{pmatrix},
\qquad
\operatorname{rank}\widehat G=2\operatorname{rank}C.
\tag{39}
$$
Sizes $0+5$ and $1+4$ violate (8). Thus the parts have sizes two and three, and $C$ has rank two. Missing edges are allowed throughout.

### 5.1 The zero point lies in the three-vertex part

Let the two-vertex part have active weights $a,b$, and let the other part have active weights $c,d$ and the zero point. Write the two rows of $C$ as linear forms $L_1,L_2$ in the latter three node variables.

The derivatives in $C_1,C_2,B_1,B_2$ from (29) give
$$
\Lambda(L_1^3)=\Lambda(L_1^2L_2)
=\Lambda(L_1L_2^2)=\Lambda(L_2^3)=0.
\tag{40}
$$
For the mixed terms one divides only by the nonzero first moments $a,b$ and the numerical factor three. Since $C$ has rank two, (40) says that
$$
\mathcal C_{c,d}(x,y)+z^3
\tag{41}
$$
vanishes identically on a two-dimensional plane in $\mathbb C^3$.

That plane cannot contain the $z$-axis, since (41) is nonzero there. Its projection to $(x,y)$ is therefore an isomorphism, and the plane is $z=\ell_0(x,y)$. Equation (41) now says that $\mathcal C_{c,d}=-\ell_0^3$. By (31)--(33),
$$
c+d=1,\qquad a+b=0,\qquad
\ell_0(x,y)=\kappa(x-y)
\tag{42}
$$
for some $\kappa$, including $\kappa=0$.

Let $M_c,M_d,M_0$ be the three columns of $C$, viewed as linear forms on the two-node part. Equation (42) gives the actual column relation
$$
M_0=\kappa(M_c-M_d).
\tag{43}
$$
The derivatives at the two active nodes of the three-node part give, in the same way,
$$
\Lambda(M_c^3)=\Lambda(M_c^2M_d)
=\Lambda(M_cM_d^2)=\Lambda(M_d^3)=0.
\tag{44}
$$
Here the first moment of the zero node is zero, so it contributes no extra term to the two mixed derivatives.

If $M_c,M_d$ were independent, (44) would make $\mathcal C_{a,b}$ identically zero. By (31), this would force $a+b=1$, contradicting (42). Hence $M_c,M_d$ are dependent. Equation (43) puts all three columns in the same one-dimensional span, contradicting $\operatorname{rank}C=2$.

### 5.2 The zero point lies in the two-vertex part

Let the two vertices be the zero point and an active point of weight $a$; the other part has active weights $b_1,b_2,b_3$. Write the columns of $C$ as $(s_i,r_i)^{\mathsf T}$, with $s_i$ paired with the zero point, and put $\Gamma=\gamma(a)$.

The three third-moment derivatives give
$$
s_i^3+\Gamma r_i^3=0\qquad(i=1,2,3).
\tag{45}
$$
If $\Gamma=0$, all $s_i$ vanish, contradicting (38) (and also the rank-two requirement). Assume $\Gamma\ne0$ and choose $\kappa^3=-\Gamma$. Every nonzero column has $r_i\ne0$ and
$$
s_i=\kappa\zeta_i r_i,\qquad \zeta_i^3=1.
\tag{46}
$$
Zero columns may be ignored in sums. Rank two requires at least two distinct values of $\zeta_i$.

The second-moment derivative at the $i$th vertex is
$$
0=\sum_{j\ne i}b_j(\Gamma r_i^2r_j+s_i^2s_j).
\tag{47}
$$
The missing term $j=i$ is zero by (45), so it can be added. With
$$
R_0=\sum_jb_jr_j,\qquad S_0=\sum_jb_j\zeta_jr_j,
$$
equation (47) becomes
$$
0=\Gamma r_i^2(R_0-\zeta_i^2S_0).
\tag{48}
$$
Two distinct cube roots have distinct squares. Hence $R_0=S_0=0$.

In the active Gram matrix the only possible edges are those from the vertex of weight $a$ to these three vertices. Thus
$$
d_{\rm base}=R_0=0,\qquad d_i=ar_i,\qquad
F=aR_0=0,\qquad (D_Kd)_i=0,\qquad e_i=ar_i^2.
$$
The actual mean (10) at any nonzero column gives
$$
0=E_i=a(1-2a)r_i^2.
\tag{49}
$$
Therefore $a=1/2$, so $\Gamma=0$, contradicting the case under consideration. This excludes the entire bipartite graph locus without dividing by any second or third node moment.

## 6. The five-cycle is impossible

A triangle-free nonbipartite graph on five vertices contains an odd cycle, whose shortest possible length is five. It uses all vertices. Every additional edge is a chord and would form a triangle. Thus the only remaining graph is exactly a five-cycle.

Relabel its zero vertex as $0$ and the active path as $1-2-3-4$. Let the active weights be $a,b,c,d$, so
$$
a,b,c,d\ne0,\qquad a+b+c+d=1.
$$
Write the three active edges as
$$
x=\widehat G_{12},\qquad y=\widehat G_{23},\qquad
z=\widehat G_{34}.
$$
All five cycle edges, and in particular $x,y,z$, are nonzero.

After the node moments at zero are set to $(0,0,1)$, the potential is
$$
\begin{split}
Q_{\rm node}={}&
\Lambda_{\rm act}\bigl((xX_1X_2+yX_2X_3+zX_3X_4)^3\bigr)\\
&+\Lambda_{\rm act}\bigl((\widehat G_{01}X_1+\widehat G_{04}X_4)^3\bigr).
\end{split}
\tag{50}
$$
The second summand does not involve moments at vertices $2,3$. Thus their six derivatives can be read directly from the first summand. This use of (50) is legitimate because only moments of nodes $2,3$ are being differentiated; the general justification remains (24)--(29).

After division only by nonzero edge, first-moment and numerical factors, the three equations at vertex $2$ are
$$
\begin{split}
&\mathcal C_{a,c}(x,y)=0,\\
&x^2\beta(a)c+2xy\,a\beta(c)+y^2\gamma(c)=0,\\
&\beta(d)\,[xa\beta(c)+y\gamma(c)]=0.
\end{split}
\tag{51}
$$
The three equations at vertex $3$ are
$$
\begin{split}
&\mathcal C_{b,d}(y,z)=0,\\
&y^2\gamma(b)+2yz\,\beta(b)d+z^2b\beta(d)=0,\\
&\beta(a)\,[y\gamma(b)+z\beta(b)d]=0.
\end{split}
\tag{52}
$$
For example, the last equation of (51) is the $A_2$ derivative divided by $3z^2$; its factor $\beta(d)$ has been retained, not canceled.

### 6.1 Both endpoint weights are different from one half

Suppose $a,d\ne1/2$. Then $\beta(a),\beta(d)\ne0$. If $\beta(c)=0$, the middle equation of (51) becomes $x^2\beta(a)c=0$, impossible. Therefore $\beta(c)\ne0$.

The last equation of (51) gives
$$
ax+(c-1)y=0.
\tag{53}
$$
Using this in the middle equation gives
$$
(a-\tfrac12)x+(c-\tfrac12)y=0.
\tag{54}
$$
Subtracting (53) from (54) gives $x=y$, and then $a+c=1$. The symmetric argument in (52) first shows $\beta(b)\ne0$ and then gives $y=z$ and $b+d=1$. This contradicts $a+b+c+d=1$.

Consequently at least one endpoint weight equals $1/2$.

### 6.2 An endpoint weight is one half

Reverse the path if necessary and take $a=1/2$. The first two equations of (51) reduce to
$$
\begin{split}
&y^2\beta(c)\,[\tfrac32x+(c-1)y]=0,\\
&y\beta(c)\,[x+(c-1)y]=0.
\end{split}
\tag{55}
$$
Since $xy\ne0$, their difference forces $\beta(c)=0$. The weight $c$ is nonzero, so $c=1/2$. Hence $b+d=0$.

The first two equations of (52) now say
$$
\mathcal C_{b,-b}(y,z)=0,\qquad
\partial_y\mathcal C_{b,-b}(y,z)=0.
\tag{56}
$$
Here $b\ne0$ and $yz\ne0$, contradicting (36). This includes all remaining half-weight configurations. Therefore the five-cycle is impossible.

## 7. The resulting original open cover and its limits

Every triangle-free graph on five vertices is either bipartite or the five-cycle treated above. Both have been excluded using original necessary equations while retaining (8). We have proved:

**Theorem.** Under (3)--(4), if the original complete mean, second-moment and third-moment gradients vanish, then there are distinct vertices $i,j,k\in\{0,1,2,3,4\}$ such that
$$
\widehat G_{ij}\widehat G_{jk}\widehat G_{ki}\ne0.
\tag{57}
$$

Thus the remaining complex critical locus of this rank-four unit $1+1+1+1$ branch is covered by the ten opens
$$
D(\widehat G_{ij}\widehat G_{jk}\widehat G_{ki}),
\qquad 0\le i<j<k\le4.
\tag{58}
$$
Four of these triangles use only active vertices; six contain the isolated zero vertex. Neither kind has been removed or identified with the other.

This is a necessary cover of the original branch, not a proof that one of its ten open pieces contains a critical point, nor an exclusion of the entire branch. The proof does not construct an explicit bounded-degree original ideal certificate, a Bell power identity, or a conclusion about all bounded operators. It does not change the open status of the rank-five, inner-mean, or unit $2+1+1$ branches.

All five physical points, the nonzero fifth cubic moment, the complete original gradient source, every half-weight and the full projective curve have remained in the argument.

