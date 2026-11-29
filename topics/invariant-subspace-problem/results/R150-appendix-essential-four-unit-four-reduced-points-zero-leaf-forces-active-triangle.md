# R150: a zero leaf forces the other three active points to form a triangle

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved original boundary exclusion.** In the essential-four outer-mean rank-four branch with four reduced unit points and one distinct zero singleton, suppose the zero vertex has degree one in the actual five-point Gram graph. Its unique active neighbor has weight $1/2$. The other three active vertices must form a complete triangle. In particular the full five-point Gram has rank five. The entire two-edge path alternative is excluded, with all weights, physical scalings, multiplicities and points at infinity included.

This does not exclude the remaining zero-leaf triangle branch. No mathematical source or elimination program is executed.

## 1. Unchanged original model and necessary derivatives

Use the five-point model in [the original triangle-cover theorem](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md):
$$
y=\sum_{i=1}^4a_i u_i,\qquad
H=\frac14\sum_{i=1}^4a_i u_i^{\otimes2},\qquad
V=\frac18\sum_{i=1}^4a_i u_i^{\otimes3}+\frac14w^{\otimes3},
\qquad a_i\ne0,\quad\sum_i a_i=1.
\tag{1}
$$
Each of the five vectors is a nonzero multiple of the original homogeneous physical curve vector at its support point; those points are distinct. The hypotheses remain the original mean catalecticant rank three, $\dim\operatorname{ess}(T_3)=4$, and mean outside that essential space.

Write
$$
G_{ij}=u_i^{\mathsf T}Ku_j,\quad U_i=u_i^{\mathsf T}Kw,\quad
\widehat G=\begin{pmatrix}G&U\\U^{\mathsf T}&0\end{pmatrix}.
\tag{2}
$$
All diagonal entries are zero, and $\operatorname{rank}\widehat G\ge4$. An edge means a nonzero entry of this matrix.

The original zero mean and the complete highest identity are
$$
E_w=\sum_i a_iU_i^2-2\left(\sum_i a_iU_i\right)^2=0,
\tag{3}
$$
$$
P(q(z))+R(z)^3\equiv0,\qquad
P(X)=\frac12\sum_i a_i\left(X_i-\sum_j a_jX_j\right)^3,
\tag{4}
$$
where $q_i(z)=u_i^{\mathsf T}Kv_{\rm hom}(z)$ and $R(z)=w^{\mathsf T}Kv_{\rm hom}(z)$.

We use the already proved [absence of active leaves and connectedness](R150-appendix-essential-four-unit-four-reduced-points-no-active-leaves-and-connected-Gram.md), and the triangle-cover theorem. Both apply to the full actual Gram, not to a freely selected graph.

For clarity, the additional node derivatives used below are also original necessary equations. Before specializing moments, put
$$
Q_{\rm node}=\Lambda\!\left[
\left(\sum_{i<j}\widehat G_{ij}X_iX_j\right)^3
\right].
\tag{5}
$$
At an active vertex of weight $a$, the first three ordinary moments are
$$
(A,B,C)=\left(a,\beta(a),\gamma(a)\right),\qquad
\beta(a)=a(a-\tfrac12),\quad
\gamma(a)=a(a-\tfrac12)(a-1),
\tag{6}
$$
and at the zero singleton they are $(0,0,1)$. The moments at different nodes are multiplied by $\Lambda$.

As proved in the cited original model, all fifteen derivatives with respect to these independent ordinary node moments vanish at a complete original critical point: their changes come from actual independent mean and Hankel directions, with constant nonzero triangular conversion diagonal $(1,-2,4)$. We take these derivatives before substituting (6). No derivative of a restricted weight parametrization is used.

## 2. The zero leaf fixes a half-weight and the complete polar divisor

Label the unique neighbor of $w$ by $A$, and the other active points by $B,C,D$. Put
$$
g=w^{\mathsf T}Ku_A\ne0.
$$
Equation (3) is
$$
a_A(1-2a_A)g^2=0.
$$
Hence
$$
a_A=\frac12,\qquad a_B+a_C+a_D=\frac12.
\tag{7}
$$

The polar $R$ is a nonzero binary quintic. Original isotropy gives a zero of order at least two at its own point $w$; the zero-leaf condition gives zeros at $B,C,D$. Since these four points are distinct, degree five gives the exact homogeneous divisor
$$
\operatorname{div}R=2[w]+[B]+[C]+[D].
\tag{8}
$$
Thus the three other zeros are simple, the self-zero is exactly double, and there are no further zeros. In particular $R(A)\ne0$.

Here is the precise physical chart, used below without choosing one residual root. The original kernel is
$$
k(s,t)=v(s)^{\mathsf T}Kv(t)=-(s-t)^2q(s,t),
\tag{9}
$$
$$
q(s,t)=(s+1)t^3-(3s^2+3s+5)t^2
 +(s^3-3s^2+22s)t+s^2(s-5).
\tag{10}
$$
These are the unchanged formulas in [the classification of original isotropic length-three supports](R150-appendix-classification-of-isotropic-length-three-curve-jets.md).

Since $q(s,s)=-s^2(s-2)(s+6)$, a finite self-point $s=0,2,-6$ would have self-multiplicity at least three, contradicting (8). At infinity the original polar is the homogeneous quintic represented affinely by $-(1+t)$; its self-multiplicity is four. Thus
$$
w=s\in\mathbb C\setminus\{0,2,-6\}.
\tag{11}
$$
The three points $B,C,D$ are exactly all three projective roots of (10), with their multiplicities. Equation (8) makes them distinct. The value $s=-1$ is not removed at this stage: its residual cubic has one root at infinity.

The published discriminant of (10) is $s^2E_8(s)$, with
$$
E_8(s)=5s^8+50s^7+153s^6-936s^5-2888s^4
 +15936s^3-3392s^2-25472s+9600.
\tag{12}
$$
See [the original tangent-polar theorem, Section 2](R150-appendix-original-physical-tangent-polars-never-square-divide.md). We use only the consequence of (8) that this homogeneous discriminant is nonzero. We do not rerun its published certificate.

## 3. If the other three points do not form a triangle, they form a path

Each of $B,C,D$ has no edge to $w$. If it had no edge to either of the other two, its only possible neighbor would be $A$, making an active leaf or an isolated vertex. Both are already excluded. Hence the induced graph on $B,C,D$ has at least two edges.

If it is not a triangle, relabel so that
$$
x=K(u_B,u_C)\ne0,\qquad y=K(u_C,u_D)\ne0,\qquad K(u_B,u_D)=0.
\tag{13}
$$
Set
$$
r=K(u_A,u_B),\quad h=K(u_A,u_C),\quad t=K(u_A,u_D).
$$
The absence of active leaves gives $r,t\ne0$. The only possible triangles in the full graph use the edge $h$, so the original triangle-cover theorem also gives
$$
h\ne0.
\tag{14}
$$

Write the weights of $B,C,D$ as $b,c,d$, with $b+c+d=1/2$. For node variables, put
$$
L=xX_B+yX_D,\qquad R_0=rX_B+tX_D.
$$
The graph quadratic is exactly
$$
\mathsf F=X_AX_C h+X_AR_0+X_CL+gX_AX_w.
\tag{15}
$$

We first prove that the middle weight must also be one half. The two original third-moment derivatives at $B,D$ give
$$
0=x^2\bigl[\gamma(c)x+\tfrac32\beta(c)r\bigr],\qquad
0=y^2\bigl[\gamma(c)y+\tfrac32\beta(c)t\bigr].
\tag{16}
$$
Suppose $\beta(c)\ne0$. They imply
$$
r=\eta x,\quad t=\eta y,\qquad \eta=\frac{2(1-c)}3.
\tag{17}
$$
If $c=1$, (17) contradicts $r,t\ne0$. Otherwise $\gamma(c)\ne0$.

After inserting (17), but still allowing the ordinary moments of $B,D$ to vary independently, the part of $Q_{\rm node}$ that can contribute their derivatives is
$$
\left[\gamma(c)+\tfrac32\eta\beta(c)\right]\Lambda_{BD}(L^3)
 +\tfrac32 h\gamma(c)\Lambda_{BD}(L^2)
 =\tfrac32 h\gamma(c)\Lambda_{BD}(L^2).
\tag{18}
$$
The term using the third moment at $w$ is independent of the $B,D$ moments. The original derivative with respect to the second moment at $B$ is therefore
$$
0=\tfrac32 h\gamma(c)x^2,
$$
contradicting (13)--(14). Thus $\beta(c)=0$. Since $c\ne0$, the complete alternative is
$$
c=\frac12,\qquad d=-b,\qquad b\ne0.
\tag{19}
$$
All values $b=\pm1/2$ are still included.

## 4. The two endpoint polars cannot agree at the middle point

In the half-weight configuration (19), the original second-moment derivative at $C$ is
$$
0=\partial_{B_C}Q_{\rm node}
 =\frac32\,\Lambda_{BD}(R_0L^2).
\tag{20}
$$
The derivative notation $B_C$ denotes the independent ordinary second moment at node $C$, not a graph edge.

Suppose $x=y$. Directly from (6) at weights $b,-b$,
$$
\begin{split}
\Lambda_{BD}\bigl((X_B+X_D)^j\bigr)&=0\quad(j=1,2,3),\\
\Lambda_{BD}\bigl(X_B(X_B+X_D)^2\bigr)&=\frac b2,\\
\Lambda_{BD}\bigl(X_D(X_B+X_D)^2\bigr)&=-\frac b2.
\end{split}
\tag{21}
$$
Hence (20) becomes
$$
0=\frac{3bx^2}{4}(r-t),
$$
so $r=t$.

The original third-moment derivative at $A$ is
$$
\partial_{C_A}Q_{\rm node}
 =\Lambda\bigl[(R_0+hX_C+gX_w)^3\bigr].
\tag{22}
$$
With $r=t$, every contribution involving $R_0=r(X_B+X_D)$ vanishes by (21). The second and third moments at the half-weight point $C$ are zero. The first two moments at $w$ are zero and its third moment is one. Thus (22) equals $g^3$, a contradiction.

Consequently
$$
x-y\ne0.
\tag{23}
$$
This conclusion came from two actual original node derivatives and did not require division by a half-weight second moment.

## 5. The full highest identity imposes a genuine polar divisibility

For the four active coordinates in the order $A,C,B,D$, define
$$
Y=\frac{X_A+X_C}{2},\quad X=\frac{X_A-X_C}{2},\quad
V_0=X_B-X_D,\quad T=\frac{X_B+X_D}{2}-Y.
$$
At weights $(1/2,1/2,b,-b)$, direct expansion of the unchanged central cubic gives
$$
P=\frac{3b}{2}V_0
 \left[(T-bV_0)^2-X^2+
 \left(\frac1{12}-\frac{b^2}{3}\right)V_0^2\right].
\tag{24}
$$
No extra condition on $b$ is used.

Let
$$
V_0(z)=q_B(z)-q_D(z).
$$
The two physical vectors $u_B,u_D$ are independent, so this is a nonzero binary quintic. Equation (4), together with (24), gives the ordinary homogeneous polynomial divisibility
$$
V_0(z)\mid R(z)^3.
\tag{25}
$$
By the missing edge $BD$ and the zero-leaf condition, $V_0$ vanishes at $w,B,D$. Equation (23) says that it does not vanish at $C$. In particular, roots of the quotient in (25) cannot be chosen freely.

## 6. The actual isotropic triple fixes the two possible cubic pencils

The three distinct physical points $w,B,D$ are pairwise orthogonal. The complete original classification cited above therefore applies: they are finite, and they are exactly the roots of one of
$$
p_+(z)=z^3-5z^2+\frac{32}{5}z-\frac85,
\qquad
p_-(z)=z^3+27z^2+\frac{864}{5}z+\frac{864}{5}.
\tag{26}
$$
The original classification includes all jets and infinity; none is silently omitted here.

Both cubics are irreducible over $\mathbb Q$. For $5p_+$, reduction modulo $3$ is
$2z^3+2z^2+2z+1$, whose values at $0,1,2$ are $1,1,2$.
For $5p_-$, reduction modulo $11$ is $5z^3+3z^2+6z+6$, whose values at $0,1,\ldots,10$ are
$$
6,9,4,10,2,10,9,7,1,10,9.
\tag{27}
$$
Neither cubic has a root in its indicated residue field, and its leading coefficient remains nonzero. These displayed small arithmetic identities prove the irreducibility statements; no program was run.

This also gives a useful transversality fact without selecting an embedding. The residual cubic $q(w,z)$ is squarefree by (8). Its discriminant is a rational polynomial in $w$. Since $w,B,D$ are the full roots of one irreducible rational cubic, that discriminant is nonzero at $B,D$ as well: otherwise that cubic would divide it and it would vanish at $w$. Also none of these roots equals $-1$, as direct substitution in (26) shows.

It follows that the polar of $D$ has a simple zero at $B$, and the polar of $B$ has a simple zero at $D$. Their own self-zeros have order at least two. Thus $V_0=q_B-q_D$ has exactly simple zeros at $B,D$, regardless of the nonzero physical scalings.

By (8), (23) and (25), its other three zeros must all be at $w$:
$$
\operatorname{div}V_0=3[w]+[B]+[D].
\tag{28}
$$
This divisor argument is homogeneous. In particular it excludes any unrecorded root at infinity, rather than presupposing its absence.

We now show that (28) is impossible for either original pencil.

Write one cubic in (26) as
$$
p(z)=z^3-Az^2+Bz-C.
$$
In the following coefficient calculation, $A,B,C$ denote the elementary symmetric coefficients of $p$, while $\xi_B,\xi_D$ denote the parameters of the support points labeled $B,D$. The subscripts in $R_B,R_D$ continue to label those support points, so $R_B=R_{\xi_B}$ and $R_D=R_{\xi_D}$.

The two coefficient triples are
$$
(A,B,C)=\left(5,\frac{32}{5},\frac85\right),
\qquad
(A,B,C)=\left(-27,\frac{864}{5},-\frac{864}{5}\right).
\tag{29}
$$
For a root $i$ of $p$, the residual cubic $q(i,z)$ has as two roots the other two roots of $p$. Its third root is
$$
c_i=4i-A+\frac5{i+1}.
$$
Consequently the original polar factors as
$$
k(i,z)=-p(z)\,R_i(z),\qquad
R_i(z)=(i+1)(z-i)(z-c_i).
\tag{30}
$$
The cubic relations for $i$ give the full coefficient expression
$$
\begin{split}
R_i(z)={}&(i+1)z^2
-\bigl[5i^2+(5-A)i+5-A\bigr]z\\
&+(3A+4)i^2+(5-A-4B)i+4C.
\end{split}
\tag{31}
$$
If $u_B=\rho_Bv(\xi_B)$ and $u_D=\rho_Dv(\xi_D)$, with nonzero scalars, then
$$
V_0(z)=-p(z)\,[\rho_B R_B(z)-\rho_D R_D(z)].
\tag{32}
$$
Equation (28) would therefore place $(z-w)^2$ in the two-dimensional span of $R_B,R_D$.

## 7. A displayed linear functional excludes the square in both pencils

Put
$$
J=5-A-4B-4C.
$$
It equals $-32$ for $p_+$ and $32$ for $p_-$. Define the following linear functional $\ell_w$ on quadratic polynomials:
$$
\begin{split}
\ell_w(1)=\gamma_w&=\frac{w-A-C/w}{J},\\
\ell_w(z)=\beta_w&=\frac{(3A+4)\gamma_w-1}{5},\\
\ell_w(z^2)=\alpha_w&=\frac Cw+(5-A)\beta_w-4C\gamma_w.
\end{split}
\tag{33}
$$
All displayed denominators are nonzero: $C\ne0$, so the roots $w$ of (26) are nonzero.

Comparing the coefficients of $i^2,i,1$ in (31) gives the complete ordinary identity
$$
\ell_w(R_i)=i^2+(w-A)i+\frac Cw=(i-\xi_B)(i-\xi_D).
\tag{34}
$$
Thus $\ell_w$ annihilates $R_B$ and $R_D$. On the proposed square, ordinary reduction by the appropriate monic cubic (26) gives
$$
\ell_w((z-w)^2)=
\begin{cases}
\dfrac{415w^2-1735w+1476}{400},&p=p_+,\\[6pt]
-\dfrac{1695w^2+43125w+230656}{400},&p=p_-.
\end{cases}
\tag{35}
$$
Each numerator is a nonzero rational quadratic. By the irreducibility of its corresponding cubic in Section 6, it cannot vanish at any of that cubic's roots. Hence the square is not in the kernel of $\ell_w$, contradicting (32).

Equations (31), (33)--(35) are explicit coefficient identities. No root approximation, generic embedding, resultant, or additional mathematical execution is used.

## 8. Exact conclusion and the remaining zero-leaf scope

The two-edge path alternative (13) is impossible. Since the induced graph on $B,C,D$ already had at least two edges, all three edges must now be nonzero.

The principal Gram on these three points has determinant
$$
2\,K(u_B,u_C)\,K(u_B,u_D)\,K(u_C,u_D)\ne0.
$$
Eliminating the $w,A$ block
$$
\begin{pmatrix}0&g\\g&0\end{pmatrix}
$$
from the full Gram leaves exactly this three-point Gram: the only couplings to it are through the $A$ row, and the corresponding diagonal entry of the inverse $w,A$ block is zero. Therefore
$$
\boxed{\operatorname{rank}\widehat G=5}
\tag{36}
$$
on the entire remaining zero-leaf branch.

There is also an exact finite forbidden-position consequence. The zero point cannot be any root of either cubic in (26), because then the other two roots would occur among the three simple residual roots of its polar and would give the excluded missing edge. Equivalently it avoids the six roots of
$$
\begin{split}
25p_+(s)p_-(s)
={}&25s^6+550s^5+1105s^4-13000s^3\\
&+4968s^2+20736s-6912.
\end{split}
\tag{37}
$$
This is an application of the already classified original isotropic triples, not a new classification of the kernel.

What remains is precisely the zero-leaf locus with active neighbor of weight $1/2$, the three other active points the complete simple residual cubic, and all three pairings between those points nonzero. The point $s=-1$ and a residual point at infinity remain allowed outside the excluded path case. All original mean, second-gradient and highest equations remain imposed. The theorem neither claims that this remaining locus is nonempty nor closes the entire unit $1+1+1+1$ branch.
