# R150: the degree-two zero vertex has two exact weight components and an original Gram restriction

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved an exact necessary two-component decomposition, including its nonreduced half-weight component, and new original second-gradient consequences.** In the essential-four, rank-four, four-reduced-unit-point branch, suppose the isolated zero singleton has exactly two active Gram neighbors. Their two actual pairings are equal at every complex solution. Their weights sum either to zero or to one half. The two original scalar equations giving this statement have an exact localized primary decomposition: the half-weight component retains the square of the pairing difference. On that component the original square-gradient value forces the neighboring active Gram edge to have square zero, hence to vanish at every physical point.

No mathematical source is executed. Neither of the two remaining degree-two components is declared empty.

## 1. Original degree-two scope

Keep the original physical vectors, rank and essential-space hypotheses of the [five-point triangle cover](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md).

Let the isolated zero singleton be $w$, with exactly two active Gram neighbors $A,B$. Denote the other active points by $C,D$. Their nonzero weights are
$$
a,b,c,d\ne0,\qquad a+b+c+d=1.
\tag{1}
$$
Write
$$
U=K(w,A)\ne0,\qquad V=K(w,B)\ne0,\qquad
K(w,C)=K(w,D)=0.
\tag{2}
$$
All five physical points are distinct, including any point at infinity. No edge between two active points is presumed nonzero.

Put
$$
S=a+b,\qquad m=aU+bV,\qquad L=U+V,\qquad \Delta=U-V.
\tag{3}
$$
The scalar $m$ is the original coefficient of the zero-polar square in the complete second-gradient polynomial. It is not presumed to be a unit.

Let $\Lambda$ be the independent ordinary node-moment functional, with
$$
\Lambda(X_i)=a_i,\quad
\Lambda(X_i^2)=a_i(a_i-\tfrac12),\quad
\Lambda(X_i^3)=a_i(a_i-\tfrac12)(a_i-1)
$$
at the active nodes and moments $(0,0,1)$ at $w$.

## 2. The two actual original scalar equations

The complete original zero mean is
$$
E_w=aU^2+bV^2-2m^2.
$$
Thus
$$
B_2:=\Lambda((UX_A+VX_B)^2)
=m^2-\frac12(aU^2+bV^2)
=-\frac12E_w=0.
\tag{4}
$$

Before specializing the ordinary moments, the original graph polynomial is
$\Lambda[(\sum_{i<j}\widehat G_{ij}X_iX_j)^3]$.
Its independent derivative with respect to the third ordinary moment at $w$ is exactly
$$
B_3:=\Lambda((UX_A+VX_B)^3)=0.
\tag{5}
$$
Both (4) and (5) are necessary original equations. Equation (5) is not a derivative of a weight-restricted family or of a new Gram parameter.

The already established two-atom identities give
$$
B_2=m^2-\frac L2m+\frac{UVS}{2},
\tag{6}
$$
$$
B_3=(m-L)B_2+\frac{UV(2S-1)}2m.
\tag{7}
$$
Their ordinary unit-target combination is
$$
\begin{split}
U^2V^2S(2S-1)
={}&2\bigl[UV(2S-1)+(2m-L)(m-L)\bigr]B_2\\
&-2(2m-L)B_3.
\end{split}
\tag{8}
$$
This is the binary identity already used in [the zero-leaf head theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-unit-heads-and-complete-linear-neighbor-recovery.md). The new point here is its exact application to the actual degree-two zero row.

## 3. Exact localized decomposition; the square cannot be removed

Work first in the ordinary coefficient ring localized at $abUV$, with any remaining original parameters adjoined. Let
$$
I=(B_2,B_3).
$$
By (8), $S(2S-1)\in I$. Since $S$ and $2S-1$ generate the unit ideal, Chinese remaindering gives
$$
I=(I+(S))\cap(I+(2S-1)).
\tag{9}
$$

On $S=0$, equation (7) gives
$$
2B_3-2(m-L)B_2=-UVm.
$$
Consequently $m=0$ in $I+(S)$. The ordinary identity
$$
m=a\Delta+SV
$$
then gives $\Delta=0$. Conversely $S=\Delta=0$ makes both original scalars zero. Therefore
$$
I+(S)=(S,\Delta).
\tag{10}
$$

For the other component, the exact second-moment identity is
$$
B_2=\frac{2S-1}{2}(aU^2+bV^2)-ab\Delta^2.
\tag{11}
$$
Together with (7), this proves
$$
I+(2S-1)=(2S-1,\Delta^2).
\tag{12}
$$
Thus the full identity of localized ideals is
$$
\boxed{
(B_2,B_3)=(S,\Delta)\cap(2S-1,\Delta^2).
}
\tag{13}
$$
This retains the complete square thickness of the half-weight component. In particular, (13) does not replace that component by $\Delta=0$ in the ordinary coordinate algebra.

The decomposition applies to the complete original ideal as well. Indeed, it is a decomposition of the quotient by the two necessary original equations (4)--(5); any further original equations split into their images in these same two factors. It does not assert that the two scalar equations alone are sufficient for the original critical-point problem.

At every complex physical point, the two alternatives are therefore
$$
S=0,\quad U=V,\quad m=0,
\tag{14}
$$
or
$$
S=\frac12,\quad U=V,\quad m=\frac U2\ne0.
\tag{15}
$$

## 4. The actual square coefficient is a unit on the full half-weight thickness

On the quotient (12), use
$$
m=SU-b\Delta.
$$
There is an explicit ordinary inverse certificate:
$$
\begin{split}
m\left(\frac2U+\frac{4b\Delta}{U^2}\right)-1
={}&(2S-1)\left(1+\frac{2b\Delta}{U}\right)
-\frac{4b^2\Delta^2}{U^2}.
\end{split}
\tag{16}
$$
Hence $m$ is a unit on the entire half-weight component, including its nilpotents.

On the zero-sum component (10), $m$ is exactly zero. A theorem requiring the zero-square coefficient to be a unit may be used on (12) and cannot be transferred to (10).

## 5. The original second-gradient equation at the physical zero point

For the complete four-active model, retain the original notation
$$
\tau(X)=aX_A+bX_B+cX_C+dX_D,\qquad
D_{\rm act}=G_{\rm act}\operatorname{diag}(a,b,c,d),
$$
$$
d_i=(D_{\rm act}1)_i,\qquad
F_{\rm all}=\frac12\tau(d).
$$
The original active quadric is
$$
\begin{split}
N_B(X)={}&\frac12\tau((d-F_{\rm all})X^2)
-\tau(X)\tau(dX)+F_{\rm all}\tau(X)^2\\
&+\frac14\tau(XD_{\rm act}X).
\end{split}
\tag{17}
$$
All eleven original second-gradient equations state
$$
N_B(q_A(z),q_B(z),q_C(z),q_D(z))+mR_w(z)^2\equiv0.
\tag{18}
$$
At the same original physical point $w$, $R_w(w)=K(w,w)=0$ and the active row is $(U,V,0,0)$. Hence their actual value equation is
$$
N_B(U,V,0,0)=0.
\tag{19}
$$
This is an ordinary linear combination of the eleven original coefficients, with the coordinates of the actual $w$ as multipliers. It is not a new free evaluation point.

### 5.1 The half-weight component forces the neighbor edge to vanish

Let $s=K(A,B)$. In the quotient by $2S-1$, direct expansion of (17) gives
$$
\begin{split}
\frac{N_B(U,V,0,0)}{ab}
={}&(d_A-F_{\rm all})U^2+(d_B-F_{\rm all})V^2\\
&+(-d_A-d_B+2F_{\rm all}+s/2)UV\\
={}&\Delta[(d_A-F_{\rm all})U-(d_B-F_{\rm all})V]
+\frac{sUV}{2}.
\end{split}
\tag{20}
$$
Every denominator in (20) is already a unit. Equations (12), (19), and (20) give the ordinary relation
$$
s=-\frac{2\Delta}{UV}
[(d_A-F_{\rm all})U-(d_B-F_{\rm all})V].
\tag{21}
$$
In particular,
$$
s^2=0
\tag{22}
$$
on the complete original half-weight component. At every complex physical point,
$$
\boxed{K(A,B)=0.}
\tag{23}
$$
The nilpotent relation (21) is retained; the text does not silently substitute $s=\Delta=0$ in the nonreduced quotient.

The already established triangle cover now has a precise consequence. The zero point is adjacent only to $A,B$, and the edge $AB$ is zero at a physical point. Thus a triangle cannot contain $w$, and the only possible active triangles are $ACD$ and $BCD$. Consequently
$$
K(C,D)\ne0,
\tag{24}
$$
and the complete physical point is covered by
$$
K(A,C)K(A,D)K(C,D)\ne0
\quad\text{or}\quad
K(B,C)K(B,D)K(C,D)\ne0.
\tag{25}
$$
These two open pieces are both retained. No other active edge is assumed nonzero.

### 5.2 The zero-sum component has a different original constraint

On (10), $b=-a$, $U=V$, and $m=0$. Formula (17) instead gives
$$
N_B(U,U,0,0)
=\frac{aU^2}{2}\bigl(d_A-d_B-aK(A,B)\bigr).
\tag{26}
$$
The original value equation therefore yields
$$
\boxed{d_A-d_B=aK(A,B).}
\tag{27}
$$
Writing this in unchanged active Gram entries gives
$$
c[K(A,C)-K(B,C)]+d[K(A,D)-K(B,D)]
=3aK(A,B).
\tag{28}
$$
No $K(A,B)$ is divided out, and its zero locus remains present.

## 6. A physical support restriction on the zero-sum component

The [original nonzero-quadric theorem](R150-appendix-essential-four-unit-four-reduced-points-original-quadric-and-rational-quintic.md) gives $N_B\ne0$ and, when $m=0$, $\operatorname{rank}N_B\ge3$.

On (10), the complete polynomial equation (18) is therefore a nonzero quadratic relation involving only the four active physical polars. Let $g_4$ be the homogeneous quartic whose roots are the four actual active support points, retaining a root at infinity. The original active support space is $E_{g_4}$.

The [original quartic-support quadric-pencil theorem](R150-appendix-quartic-support-quadric-pencil-and-codimension-two.md) then applies directly:
$$
\operatorname{rank}\mathcal M(g_4)\le9,
\tag{29}
$$
where $\mathcal M(g_4)$ is its explicit original $12\times10$ matrix. Thus the zero-sum component lies in that actual physical rank-drop locus, not in the unrestricted space of all four-point supports.

This does not assert that (29) classifies the support, that a generic rank-drop point satisfies the original equations, or that the component is empty. In particular, the unit-$m$ location bounds do not apply here.

## 7. Exact remaining scope

The degree-two zero vertex has been reduced to two complete necessary components:

- The zero-sum component has $a+b=0$, $U=V$, $m=0$, the original relation (27)--(28), and the physical support restriction (29).
- The half-weight component has $a+b=1/2$, the retained square $(U-V)^2$, an explicit inverse for $m$, the original nilpotent edge relation (21), and the two actual triangle opens (25).

All other original means, all fifteen independent node-moment derivatives, all eleven second-gradient coefficients, all sixteen highest coefficients, and the original physical-curve and rank requirements remain imposed. The argument supplies an exact branching and new exclusions of subloci; it does not turn the displayed necessary equations into a sufficient model of the entire problem.
