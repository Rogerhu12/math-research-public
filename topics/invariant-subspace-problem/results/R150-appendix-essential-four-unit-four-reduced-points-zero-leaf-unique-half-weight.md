# R150: the neighbor of a zero leaf is the unique half-weight active point

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved original weight-boundary exclusion.** In the essential-four outer-mean rank-four branch with four reduced unit points and a distinct zero singleton, assume the zero point is a leaf of the actual Gram graph. Its unique neighbor has weight $1/2$. None of the other three active points can have weight $1/2$.

The proof uses the complete original mean equations and four independent original node-moment derivatives, followed by one further original third-moment derivative. It includes all possible zero edges from the half-weight neighbor to the other points. It does not exclude the remaining zero-leaf branch. No mathematical source is executed.

## 1. Original scope and graph

Use the unchanged tensors
$$
y=\sum_{i=1}^4a_i u_i,\quad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\quad
V=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad \sum_i a_i=1,
\tag{1}
$$
and the original nondegenerate $K$. All five physical support points are distinct.

By [the zero-leaf triangle theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-forces-active-triangle.md), if $w$ has only the active neighbor $A$, then
$$
a_A=\frac12,\qquad g=K(w,u_A)\ne0,
\tag{2}
$$
and the other three active points form a complete triangle. The three pairings from $w$ to them are zero.

Suppose, for contradiction, that one of those points, labeled $C$, also has weight $1/2$. Write the other two weights as $b,-b$. Thus the active order $(A,C,B,D)$ has weights
$$
\left(\frac12,\frac12,b,-b\right),\qquad b\ne0.
\tag{3}
$$
Set
$$
\begin{array}{lll}
z=K(u_B,u_D),&x=K(u_C,u_B),&y=K(u_C,u_D),\\
r=K(u_A,u_B),&t=K(u_A,u_D),&h=K(u_A,u_C).
\end{array}
\tag{4}
$$
The triangle theorem gives
$$
x y z\ne0.
\tag{5}
$$
No nonvanishing of $r,t,h$ is assumed or used.

We retain the original independent ordinary node moments
$$
(A_i,B_i,C_i)=\bigl(a_i,\beta(a_i),\gamma(a_i)\bigr),\qquad
\beta(a)=a(a-\tfrac12),\quad
\gamma(a)=a(a-\tfrac12)(a-1),
\tag{6}
$$
and $(A_w,B_w,C_w)=(0,0,1)$. Their necessary partial derivatives are taken before specialization. Their legitimacy as original mean/Hankel directions is proved in [the original triangle-cover model](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md), Section 3; the ordinary-moment conversion has constant nonzero triangular diagonal $(1,-2,4)$.

## 2. Two original half-weight means give two exact quadratic values

For any set of active nodes, with its restricted weight functional $\tau$, define
$$
D=G\operatorname{diag}(a_i),\quad d=D1,\quad
F=\frac12\tau(d),
$$
$$
Q_2=F^2-\frac12\tau(d^2)+\frac18\operatorname{tr}(D^2).
\tag{7}
$$
This is the original complete square value on those restricted tensors, not a newly selected moment.

For the full active four-point system, the complete original mean equations are
$$
E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i=0,\qquad
e_i=\sum_j a_jG_{ij}^2.
\tag{8}
$$
Their weighted sum is $8Q_2$, so the actual full value $Q_2^{\rm all}$ is zero.

There is an ordinary identity at every active half-weight node $j$:
$$
E_j=4\left(Q_2^{\rm all}-Q_2^{\rm omit\,j}\right).
\tag{9}
$$
Here the omitted system retains all other active nodes and their unchanged weights, whose total is $1/2$. For verification, write its row-sum vector as $d_0$, its square trace as $F_0=\tau_0(d_0)/2$, the edges from $j$ as $\rho$, and $s=\tau_0(\rho)$. Direct expansion gives
$$
Q_2^{\rm all}-Q_2^{\rm omit\,j}
=F_0s-\frac12\tau_0(d_0\rho),
\qquad
E_j=4F_0s-2\tau_0(d_0\rho).
$$
Thus (9) does not require a new partial derivative or an extra normalization.

Apply (9) to $A$ and $C$. Both omitted square values vanish. Put
$$
p=b-\frac12,\qquad q=b+\frac12.
\tag{10}
$$
In the omitted $A$ system, the graph quadratic is
$zX_BX_D+X_C(xX_B+yX_D)$. The first moment at $C$ is $1/2$ and its second moment is zero. Hence its exact square value is
$$
\begin{split}
Q_2^{\rm omit\,A}
&=z^2\beta(b)\beta(-b)
 +z\bigl[x\,\beta(b)(-b)+y\,b\beta(-b)\bigr]\\
&=zb^2\bigl[zpq-px+qy\bigr].
\end{split}
\tag{11}
$$
The other omitted value is the same expression with $(x,y)$ replaced by $(r,t)$. Therefore
$$
px-qy=zpq,\qquad pr-qt=zpq.
\tag{12}
$$

If $p=0$, the first identity forces $y=0$; if $q=0$, it forces $x=0$. Both contradict (5). We have paid, within this exact hypothetical branch,
$$
p q\ne0.
\tag{13}
$$
The possibilities $b=\pm1/2$ were thus excluded by original means, rather than removed before the argument.

Put
$$
u=r-t,\qquad v=x-y.
$$
Equations (12) are equivalently
$$
\begin{array}{ll}
r=q(u-zp),&t=p(u-zq),\\
x=q(v-zp),&y=p(v-zq).
\end{array}
\tag{14}
$$
At this stage $u$ or $v$ is allowed to be zero.

## 3. Four actual node derivatives determine the remaining scalar data

The graph quadratic is
$$
\mathsf F=zX_BX_D+X_A(rX_B+tX_D)
 +X_C(xX_B+yX_D)+hX_AX_C+gX_AX_w.
\tag{15}
$$
The original node potential is $\Lambda(\mathsf F^3)$. Hold the ordinary moments at $A,C,w$ at their actual values while differentiating the independent moments at $B,D$.

Its full part depending on the latter moments is
$$
\begin{split}
\mathcal Q={}&z^3 C_BC_D\\
&+\frac32z^2\bigl[(r+x)C_BB_D+(t+y)B_BC_D\bigr]\\
&+\frac32z\bigl[rx\,C_BA_D+(ry+tx)B_BB_D+ty\,A_BC_D\bigr]\\
&+\frac34hz^2B_BB_D.
\end{split}
\tag{16}
$$
This comes by allowing at most the first power of each of $X_A,X_C$, since their second and third moments vanish. The term involving $C_w$ is independent of the $B,D$ moments and does not affect the four derivatives used here.

The original third-moment derivatives at $B,D$ give
$$
\begin{split}
0={}&z^2(-b-\tfrac12)(-b-1)
 +\frac32z(r+x)(-b-\tfrac12)+\frac32rx,\\
0={}&z^2(b-\tfrac12)(b-1)
 +\frac32z(t+y)(b-\tfrac12)+\frac32ty.
\end{split}
\tag{17}
$$
Only the nonzero factors $zb$ have been canceled to obtain these expressions.

Use (14), and set
$$
S=u+v,\qquad P=uv.
$$
The two equations (17), after division by the already paid $p,q$ and nonzero rational constants, become
$$
\begin{split}
P-zqS+z^2\left(q^2-\frac13+\frac1{3q}\right)&=0,\\
P-zpS+z^2\left(p^2-\frac13-\frac1{3p}\right)&=0.
\end{split}
\tag{18}
$$
Subtracting and then substituting back yields
$$
S=2bz\left(1+\frac1{3pq}\right),\qquad
P=z^2\left(pq+1+\frac1{3pq}\right).
\tag{19}
$$

The original second-moment derivatives at $B,D$ are, by (16),
$$
\begin{split}
-2z(b+1)(t+y)+2(ry+tx)+hz&=0,\\
 2z(b-1)(r+x)+2(ry+tx)+hz&=0.
\end{split}
\tag{20}
$$
In obtaining these forms the canceled ordinary second moments are
$\beta(b)=bp$ and $\beta(-b)=bq$, which are nonzero by (13).

Their difference and (14) give
$$
(2b^2-1)S-4bzpq=0.
\tag{21}
$$
Since $b,z\ne0$, insertion of (19) reduces (21) to
$$
(2b^2-1)\left(1+\frac1{3pq}\right)-2pq
=\frac{pq-1}{6pq}=0.
$$
Consequently
$$
pq=1,\qquad b^2=\frac54,\qquad
S=\frac{8bz}{3},\qquad P=\frac{7z^2}{3}.
\tag{22}
$$
In particular $u,v\ne0$ now follow from the actual product $P$; neither was divided out earlier.

The same equations determine the remaining edge combination. From (14),
$$
ry+tx=pq\,[2P-2bzS+2z^2pq]=0.
\tag{23}
$$
Substitute (22)--(23) into either equation (20). Using $b^2=5/4$ gives
$$
h=-\frac{2z}{3}.
\tag{24}
$$
For example the first equation gives
$$
h=\frac{2z}{3}(b+1)p(2b-3)
=\frac z6(3+2b)(2b-3)=-\frac{2z}{3}.
$$
This deduction has retained $h=0$ up to the point where the original equations exclude it.

## 4. The original third-moment equation at the other half-weight point is incompatible

Return to the independent third moment at $C$ before fixing it. The coefficient of $X_C^3$ in (15) is $(hX_A+xX_B+yX_D)^3$. Its original derivative is therefore
$$
0=\partial_{C_C}Q_{\rm node}
 =\Lambda_{BD}(L^3)+\frac{3h}{2}\Lambda_{BD}(L^2),
\qquad L=xX_B+yX_D.
\tag{25}
$$

For weights $b,-b$, put
$$
v=x-y,\qquad \ell=bv-\frac{x+y}{2}.
$$
Expansion of the exact moments (6) gives
$$
\Lambda_{BD}(L^2)=bv\ell,\qquad
\Lambda_{BD}(L^3)
=bv\left[\left(\frac18-\frac{b^2}{2}\right)v^2+\frac32\ell^2\right].
\tag{26}
$$
Equations (14) give $\ell=zpq$, hence $\ell=z$ after (22). Using (22) and (24), (25) now reads
$$
0=\frac{bv}{2}(z^2-v^2).
\tag{27}
$$
The factors $b,v$ are nonzero, so
$$
v^2=z^2.
\tag{28}
$$

But $u,v$ also have the sum and product in (22). Thus $v$ satisfies
$$
v^2-\frac{8bz}{3}v+\frac{7z^2}{3}=0.
\tag{29}
$$
Equations (28)--(29) give $4bv=5z$. Squaring and using $z\ne0$ yields
$$
b^2=\frac{25}{16},
$$
in contradiction with $b^2=5/4$ in (22). No root of (29) was chosen and no sign branch was discarded.

## 5. Exact surviving range

The assumption of any second half-weight active point led to a contradiction. Therefore, on the entire zero-leaf branch,
$$
\boxed{a_A=\frac12,\qquad a_B,a_C,a_D\ne\frac12.}
\tag{30}
$$
All active weights remain nonzero and the latter three sum to $1/2$. In particular their ordinary second moments are nonzero:
$$
\beta(a_B)\beta(a_C)\beta(a_D)\ne0.
$$

The proof has used the original graph with its fifth point, the actual full means, and genuine independent node-moment derivatives. It did not differentiate a constrained weight family. It retained $r=0$, $t=0$, $h=0$, $u=0$, $v=0$ and the weights $b=\pm1/2$ until the displayed original equations ruled them out. It neither changes the physical positions nor assumes that a necessary low-moment subsystem is sufficient.

The remaining zero-leaf triangle still requires all original equations. No claim of complete exclusion of that triangle branch, of the full unit $1+1+1+1$ branch, or of the original invariant-subspace problem follows from this weight-boundary theorem.
