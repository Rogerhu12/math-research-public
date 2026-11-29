# R150: the two neighbors of a degree-two zero vertex cannot be orthogonal on the zero-sum component

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved a new entire original boundary exclusion.** In the essential-four, rank-four, four-reduced-unit-point model, suppose the isolated zero singleton has exactly two active Gram neighbors and their weights sum to zero. The edge between those two neighbors cannot vanish. The proof uses the complete original mean residuals, the original second-gradient value at the actual zero point, and four independent original third-node derivatives. They reduce to an explicit nonzero constant $125$.

Together with the preceding exclusion of the half-weight component, every remaining degree-two zero vertex therefore has a genuine triangle consisting of itself and its two neighbors. The rest of that zero-sum component remains open. This is a pure proof; no mathematical program or frozen target is executed.

## 1. Exact original component and the boundary under consideration

Use the original model of the [five-point triangle cover](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md) and the [exact degree-two decomposition](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md).

Let $w$ be the isolated zero singleton and let $A,B$ be its two active Gram neighbors. The other active points are $C,D$. On the exact zero-sum component,
$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad
c+d=1,\qquad acd\ne0,
\tag{1}
$$
$$
K(w,A)=K(w,B)=g\ne0,\qquad
K(w,C)=K(w,D)=0.
\tag{2}
$$
The original zero-square coefficient is exactly
$$
m=\sum_i a_iK(w,u_i)=0.
\tag{3}
$$
The equality of the two pairings in (2) is exact on this component: the preceding two-atom ideal is $(a+b,U-V)$ there. It is not obtained by discarding the square thickness of the different half-weight component.

The new boundary to be excluded is
$$
s_0:=K(A,B)=0.
\tag{4}
$$
Write the remaining actual edges as
$$
p=K(A,C),\quad q=K(A,D),\quad
r=K(B,C),\quad t=K(B,D),\quad z=K(C,D).
\tag{5}
$$
The triangle cover retains all missing-edge cases. Under (2), (4), its only possible triangles are $ACD$ and $BCD$. Consequently
$$
z\ne0.
\tag{6}
$$
This passage can be made on the two actual triangle charts. No other edge in (5) is assumed nonzero.

All five physical points remain distinct, with their original scalings and rank conditions. A point at infinity is allowed throughout.

## 2. The original square-gradient equation and exact row coordinates

For the four-active Gram matrix, put
$$
\tau(X)=aX_A-aX_B+cX_C+dX_D,\qquad
D_{\rm act}=G\operatorname{diag}(a,-a,c,d),
$$
$$
d_i=(D_{\rm act}1)_i,\qquad
F=\frac12\tau(d).
\tag{7}
$$
The complete original second-gradient polynomial evaluated at the actual $w$ gives, on the zero-sum component,
$$
N_B(g,g,0,0)=\frac{ag^2}{2}(d_A-d_B-a s_0)=0.
\tag{8}
$$
This is the value at $w$ of the eleven original coefficient equations, with its actual physical coordinates as multipliers. By (4),
$$
c(p-r)+d(q-t)=0.
\tag{9}
$$

Define
$$
\Delta_C=p-r,\qquad \Delta_D=q-t,\qquad
\Delta=\Delta_C-\Delta_D,
$$
$$
x=\frac{p+r}{2},\qquad y=\frac{q+t}{2},\qquad
X=x-y,\qquad \Sigma=2(cx+dy),
$$
$$
\delta=d-c,\qquad T=a\Delta.
\tag{10}
$$
The letters $X,T,\Sigma$ here denote these displayed edge coordinates only. Equation (9), together with $c+d=1$, gives
$$
\Delta_C=d\Delta,\qquad \Delta_D=-c\Delta.
\tag{11}
$$
Hence the actual four edges recover as
$$
p=x+\frac{d\Delta}{2},\quad
r=x-\frac{d\Delta}{2},\quad
q=y-\frac{c\Delta}{2},\quad
t=y+\frac{c\Delta}{2}.
\tag{12}
$$
Their original row sums are
$$
d_A=d_B=\frac{\Sigma}{2},\qquad
d_C=d(z+T),\qquad d_D=c(z-T),\qquad F=cdz.
\tag{13}
$$
No rank condition or physical-curve equation has been replaced by an arbitrary Gram parametrization: these are identities among the original pairings on (4), (9).

## 3. Four complete original mean residuals

The original mean residual at an active point is
$$
E_i=e_i-2(D_{\rm act}d)_i-2d_i^2+4Fd_i,\qquad
e_i=\sum_j a_jG_{ij}^2.
\tag{14}
$$
The original six-component mean, with the five independent physical columns, implies all four equations $E_i=0$. This is the complete mean implication used in the triangle-cover paper, not a derivative with respect to any new edge coordinate.

Put
$$
L=X-T-\delta z.
\tag{15}
$$
Substitution of (12)--(13) into (14) gives the following exact formulas:
$$
E_A=-\frac{\Sigma^2}{4}
+cd\left[
\left(X+\frac{\Delta}{2}\right)^2
-2(T+\delta z)\left(X+\frac{\Delta}{2}\right)
\right],
\tag{16}
$$
$$
E_B=-\frac{\Sigma^2}{4}
+cd\left[
\left(X-\frac{\Delta}{2}\right)^2
-2(T+\delta z)\left(X-\frac{\Delta}{2}\right)
\right],
\tag{17}
$$
$$
\boxed{\frac{E_C}{d}=2dTL-\delta^2z^2-2\delta zT,}
\qquad
\boxed{\frac{E_D}{c}=2cTL-\delta^2z^2-2\delta zT.}
\tag{18}
$$
In particular,
$$
E_A-E_B=2cd\,\Delta L,
\tag{19}
$$
$$
E_A+E_B
=-\frac{\Sigma^2}{2}
+cd\left[2X^2+\frac{\Delta^2}{2}-4(T+\delta z)X\right].
\tag{20}
$$

For explicit checks of the full original terms in these formulas, let $M=\Sigma/2$. Then
$$
e_A=M^2+cd(p-q)^2,\qquad
(D_{\rm act}d)_A=cd[z(p+q)+T(p-q)],
$$
$$
p+q-2M=\delta(p-q),
\tag{21}
$$
which gives (16). For the $C$ row,
$$
e_C=d(2Tx+z^2),\qquad
(D_{\rm act}d)_C=dTM+cdz(z-T).
\tag{22}
$$
Thus
$$
\frac{E_C}{d}
=2dTX-\delta^2z^2-2\delta(1+d)zT-2dT^2,
$$
which is exactly the first formula in (18). Exchanging $C,D$ gives the other one. These expansions include every term of (14).

## 4. True original node derivatives pay the previously unknown differences

Let $\Lambda$ be the independent ordinary node-moment functional. At an active node with weight $v$ its first three moments are
$$
v,\qquad \beta(v)=v(v-\tfrac12),\qquad
\gamma(v)=v(v-\tfrac12)(v-1).
$$
At $w$ those moments are $(0,0,1)$.

For any active node $i$, denote by $\mathcal C_i$ the independent derivative of
$$
\Lambda\left[\left(\sum_{i<j}\widehat G_{ij}X_iX_j\right)^3\right]
$$
with respect to its third ordinary moment, before specializing the weights. It is exactly
$$
\mathcal C_i=\Lambda\left[\left(\sum_{j\ne i}\widehat G_{ij}X_j\right)^3\right].
\tag{23}
$$
These derivatives are necessary original equations.

Because $c+d=1$,
$$
\mathcal C_{c,d}(u,v)=\frac{cd(d-c)}2(u-v)^3.
\tag{24}
$$
The two derivatives at $A,B$ therefore give
$$
\mathcal C_A=\frac{cd\delta}{2}(p-q)^3+g^3=0,\qquad
\mathcal C_B=\frac{cd\delta}{2}(r-t)^3+g^3=0.
\tag{25}
$$
Since $c,d,g$ are already units, (25) proves that
$$
\delta,\quad p-q,\quad r-t
\quad\text{are units in the original quotient.}
\tag{26}
$$
For example,
$$
\delta\left[-\frac{cd(p-q)^3}{2g^3}\right]=1
$$
there. Thus the equal-weight locus $c=d$ is covered and excluded by an actual original equation.

Equation (19) gives $\Delta L=0$, hence $TL=0$. Now (18), (26), and (6) give
$$
T=-\frac{\delta z}{2}.
\tag{27}
$$
This makes $T$ and $\Delta=T/a$ units. Returning to (19) gives $L=0$, and therefore
$$
X=\frac{\delta z}{2}.
\tag{28}
$$
Finally (20) becomes
$$
\Sigma^2=cd(\Delta^2-4X^2).
\tag{29}
$$
No component with $\Delta=0$ or $T=0$ was removed before its original exclusion in (27).

## 5. Exact recovery and the first two weight equations

Set
$$
\kappa=\frac{\Sigma}{\delta z}.
\tag{30}
$$
The denominator is paid by (6), (26); $\kappa$ itself is not inverted.

Using $x=\Sigma/2+dX$, $y=\Sigma/2-cX$, equations (12), (27), and (28) give
$$
\begin{aligned}
p&=\frac{\Sigma}{2}
+\frac{d\delta z(2a-1)}{4a},&
q&=\frac{\Sigma}{2}
-\frac{c\delta z(2a-1)}{4a},\\
r&=\frac{\Sigma}{2}
+\frac{d\delta z(2a+1)}{4a},&
t&=\frac{\Sigma}{2}
-\frac{c\delta z(2a+1)}{4a}.
\end{aligned}
\tag{31}
$$
Consequently,
$$
p-q=\delta z\,\frac{2a-1}{4a},\qquad
r-t=\delta z\,\frac{2a+1}{4a}.
\tag{32}
$$
Subtract the two original equations in (25). The difference of cubes has the exact numerator
$$
(2a-1)^3-(2a+1)^3=-2(12a^2+1).
$$
Every factor removed from that difference is already a unit. Hence
$$
12a^2+1=0.
\tag{33}
$$
In particular, no choice of a cube root of unity or a single remaining root has been made.

Dividing (29) by the paid $\delta^2z^2$ and using (27)--(28) gives
$$
\kappa^2=cd\left(\frac1{4a^2}-1\right).
$$
After (33),
$$
\boxed{\kappa^2=-4cd=\delta^2-1.}
\tag{34}
$$

## 6. The other two original third-node derivatives

The derivative at $C$ has the actual neighboring linear form
$pX_A+rX_B+zX_D$. Define its first two binary moments on the pair of weights $(a,-a)$ by
$$
M_C=a(p-r),\qquad
B_{2,C}=\Lambda((pX_A+rX_B)^2).
$$
The complete original third moment is
$$
\mathcal C_C
=\mathcal C_{a,-a}(p,r)
+3dz\,B_{2,C}
+3\beta(d)z^2M_C+\gamma(d)z^3.
\tag{35}
$$
All four terms are retained. There is no fifth-node term because $K(w,C)=0$.

For two weights with sum zero, the ordinary binary identities are
$$
B_{2,C}=M_C^2-\frac{p+r}{2}M_C,
$$
$$
\mathcal C_{a,-a}(p,r)
=(M_C-p-r)B_{2,C}-\frac{pr}{2}M_C.
\tag{36}
$$
Equations (31), (33) give
$$
M_C=-\frac{d\delta z}{2},\qquad
p+r=\delta z(\kappa+d),
$$
$$
pr=\frac{\delta^2z^2}{4}
(\kappa^2+2d\kappa+4d^2),\qquad
B_{2,C}=\frac{d\delta^2z^2}{4}(\kappa+2d).
\tag{37}
$$
Substitution into the second identity in (36) yields
$$
\mathcal C_{a,-a}(p,r)
=-\frac{d\delta^3z^3}{16}
(3\kappa^2+12d\kappa+8d^2).
\tag{38}
$$
Also
$$
\beta(d)=\frac{d\delta}{2},\qquad
\gamma(d)=-\frac{cd\delta}{2}.
$$
Thus the full original derivative (35) is
$$
\mathcal C_C=\frac{d\delta z^3}{16}
\left[
-\delta^2(3\kappa^2+12d\kappa+8d^2)
+12d\delta(\kappa+2d-1)-8c
\right].
\tag{39}
$$

Use $c=(1-\delta)/2$, $d=(1+\delta)/2$ and the previously obtained (34). The normalized expression becomes
$$
F_+
=6\delta(1-\delta^2)\kappa
-5\delta^4+2\delta^3+7\delta^2+4\delta-4.
\tag{40}
$$
More precisely, before imposing (34), the bracket in (39) equals
$$
F_+-3\delta^2(\kappa^2-\delta^2+1).
\tag{41}
$$
Hence $F_+$ belongs to the same localized original ideal after the already recorded relations; it is not a new unrelated necessary polynomial.

Exchanging $C,D$ sends $(c,d,\delta,\kappa)$ to $(d,c,-\delta,-\kappa)$ and preserves $\Sigma,z$. The exact symmetric derivative is therefore
$$
\mathcal C_D=-\frac{c\delta z^3}{16}
\left[F_--3\delta^2(\kappa^2-\delta^2+1)\right],
\tag{42}
$$
where
$$
F_-
=6\delta(1-\delta^2)\kappa
-5\delta^4-2\delta^3+7\delta^2-4\delta-4.
\tag{43}
$$
The two prefactors in (39), (42) are units. Equations $\mathcal C_C=\mathcal C_D=0$ therefore give $F_+=F_-=0$, retaining both actual peripheral nodes.

## 7. An ordinary nonzero constant

The displayed polynomials have the exact difference
$$
F_+-F_-=4\delta(\delta^2+2).
\tag{44}
$$
Define
$$
A_0=\delta^2+2,\qquad
B_0=\kappa^2+3,\qquad
C_0=9\delta\kappa-19.
$$
Equation (44), the paid $\delta$, and (34) give $A_0=B_0=0$. The further exact identity
$$
F_+
=2C_0+A_0(-6\delta\kappa-5\delta^2+2\delta+17)
\tag{45}
$$
gives $C_0=0$.

Finally the ordinary polynomial identity
$$
\boxed{
125=(9\delta\kappa+19)C_0
-81\kappa^2A_0+162B_0
}
\tag{46}
$$
is a contradiction over the characteristic-zero coefficient field. This last step does not invert $\kappa$, $2a-1$, $2a+1$, or a new polynomial head.

Every preceding normalization used an original weight, $g$, the triangle edge $z$, a nonzero numerical constant, or an element explicitly proved to be a unit by the original equations. Equations (16)--(46) form a sequence of ordinary ideal consequences on those original charts. In particular the argument excludes a nonreduced component as well as its closed points. No expanded global multiplier tuple is claimed to have been produced by a computation.

## 8. Exact consequence for the remaining original graph

The new result is
$$
\boxed{
a+b=0,\quad U=V\ne0,\quad \deg_{\rm Gram}(w)=2
\quad\Longrightarrow\quad K(A,B)\ne0.
}
\tag{47}
$$
The proof includes every value of $c,d$ consistent with their nonzero original weights, including the locus $c=d$ through (25). It includes all zero patterns of the cross edges in (5), and all placements of a physical point at infinity.

Combining (47) with [the half-weight component exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md), every remaining degree-two zero vertex has exactly the following necessary data:
$$
a+b=0,\qquad U=V\ne0,\qquad m=0,\qquad
K(A,B)\ne0.
\tag{48}
$$
Thus $w,A,B$ form an actual Gram triangle. The full original means, fifteen independent node-moment derivatives, eleven second-gradient coefficients, sixteen highest coefficients, physical-curve equations, and rank requirements all remain imposed on that remaining component.

The present proof does not exclude the component in (48), nor the cases where the zero vertex has three or four neighbors.
