# R150: an exact four-mean presentation and the three redundant zero-node derivatives on the degree-two zero-sum chart

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved exact ordinary-source identities.** On the original degree-two zero-sum chart, all three independent ordinary moment derivatives at the zero node are already consequences of the complete original means and the second-gradient value at that node. After paying the actual neighbor edge, the four active means have an exact four-equation presentation in unchanged Gram coordinates. Every transformation has explicit unit coefficients; no new polynomial head is inverted.

This is a structural presentation, not an exclusion of the remaining degree-two component or a claim of finite fibers. It includes the whole zero loci of the displayed new coefficients. No mathematical program is executed.

## 1. Original chart and independent ordinary moments

Keep the original essential-four, rank-four, four-reduced-unit-point model. On the exact zero-sum component of a degree-two zero vertex, the weights and zero row are
$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,\qquad acd\ne0,
$$
$$
K(w,A)=K(w,B)=g\ne0,\qquad K(w,C)=K(w,D)=0.
\tag{1}
$$
These are the exact relations of [the degree-two component theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md), not just its reduced point set.

At an active node of weight $b$, the ordinary moments are
$$
\Lambda(X)=b,\quad \Lambda(X^2)=b(b-\tfrac12),\quad
\Lambda(X^3)=b(b-\tfrac12)(b-1).
\tag{2}
$$
At $w$ they are $(0,0,1)$. All ordinary node derivatives below are taken in independent moments before imposing (2), exactly as in the original node model.

For this section leave the active edges unnormalized:
$$
s=K(A,B),\quad p=K(A,C),\quad q=K(A,D),\quad
r=K(B,C),\quad t=K(B,D),\quad z=K(C,D).
$$
Put
$$
Y=X_A+X_B,\qquad
\mathcal E=sX_AX_B+(pX_A+rX_B)X_C
+(qX_A+tX_B)X_D+zX_CX_D.
\tag{3}
$$
The complete graph quadratic is $\mathcal E+gX_wY$.

## 2. An ordinary pair-moment identity

The moment sequence (2) satisfies
$$
\Lambda(X_i^{n+1})=(a_i-\tfrac n2)\Lambda(X_i^n),
\qquad 0\le n\le2.
$$
Consequently, for every polynomial of the relevant degrees,
$$
\Lambda(X_if)
=a_i\Lambda(f)-\frac12\Lambda(X_i\partial_i f).
\tag{4}
$$
Apply this to the opposite-weight pair. Because $a_A+a_B=0$,
$$
\boxed{
\Lambda(Yf)=-\frac12\Lambda\bigl[
(X_A\partial_A+X_B\partial_B)f
\bigr].
}
\tag{5}
$$
The identity is only used where the resulting moment in each variable has degree at most three, as required by the original cubic graph polynomial.

In particular,
$$
\Lambda(Y^3)=0.
\tag{6}
$$
If $f$ is homogeneous of degree $j$ in $X_A,X_B$, then
$$
\Lambda(Y^2f)=\frac{j(j+1)}4\Lambda(f).
$$
Splitting $\mathcal E$ into its pair-degrees $2,1,0$ in (3) gives
$$
\boxed{
\Lambda(Y^2\mathcal E)
=\frac a2\bigl[c(p-r)+d(q-t)-3as\bigr].
}
\tag{7}
$$

## 3. The three actual zero-node derivatives

Let $\mathcal A_w,\mathcal B_w,\mathcal C_w$ denote the independent first-, second-, and third-ordinary-moment derivatives at $w$ of the complete node potential. Expanding $(\mathcal E+gX_wY)^3$ before specializing the zero moments gives
$$
\mathcal A_w=3g\Lambda(Y\mathcal E^2),\qquad
\mathcal B_w=3g^2\Lambda(Y^2\mathcal E),\qquad
\mathcal C_w=g^3\Lambda(Y^3).
\tag{8}
$$
The original square-gradient value at the same physical $w$ is
$$
N_B(g,g,0,0)
=\frac{ag^2}{2}\bigl[c(p-r)+d(q-t)-3as\bigr].
\tag{9}
$$
Equations (6)--(9) therefore give two exact ordinary identities:
$$
\boxed{\mathcal C_w=0,\qquad \mathcal B_w=3N_B(g,g,0,0).}
\tag{10}
$$

There is also the exact first-derivative identity
$$
\boxed{
\Lambda(Y\mathcal E^2)=-\frac a4(E_A-E_B),
\qquad
\mathcal A_w=-\frac{3ag}{4}(E_A-E_B).
}
\tag{11}
$$
It holds before imposing the second-gradient relation in (9).

Here is an explicit expansion check retaining that unreduced relation. Define
$$
\Delta_C=p-r,\quad \Delta_D=q-t,\quad
h=c\Delta_C+d\Delta_D,\quad \Delta=\Delta_C-\Delta_D,
$$
$$
x=(p+r)/2,\quad y=(q+t)/2,\quad
M=cx+dy,\quad X=x-y,\quad \pi=cd,\quad \delta=d-c,
$$
$$
L_0=X-a\Delta-\delta z.
$$
Direct use of (2) or (5) gives
$$
\begin{split}
\Lambda(Y\mathcal E^2)={}&
-2a^2(a^2-\tfrac14)s^2+3a^3sh-3a^2sM+2a^2\pi sz\\
&+\frac a2Mh-\frac{a^2}{2}h^2-\frac{a\pi}{2}\Delta L_0.
\end{split}
\tag{12}
$$
The difference of the two complete original means is
$$
\begin{split}
E_A-E_B={}&
2a(4a^2-1)s^2+12asM-2Mh+2ah^2\\
&-12a^2sh-8a\pi sz+2\pi\Delta L_0,
\end{split}
\tag{13}
$$
which proves (11) term by term. No substitution $h=3as$ has been used in (12)--(13).

Thus keeping the full original means and the complete second-gradient polynomial retains all three original node conditions at $w$. Their removal from a future list is justified by the explicit ordinary multipliers (10)--(11), not by a dimension count.

## 4. A normalized four-coordinate presentation of the actual active edges

The [neighbor-edge theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md) pays $s\ne0$. Divide all pairings by $s$ and use $p,q,r,t,Z$ for the normalized cross edges and $K(C,D)/s$.

The original value (9) is now
$$
c(p-r)+d(q-t)=3a.
\tag{14}
$$
Put
$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\qquad
\Delta=(p-r)-(q-t),
$$
$$
T=a\Delta,\quad
x=(p+r)/2,\quad y=(q+t)/2,\quad
M=cx+dy,\quad X=x-y,\quad L=X-T-\delta Z.
\tag{15}
$$
Only $a,c,d,s$ are required to be units for this presentation. In particular, $Z,\delta,T,L$ may be zero at this stage.

The exact inverse coordinate transformation, subject to (14), is
$$
X=L+T+\delta Z,\qquad x=M+dX,\quad y=M-cX,
$$
$$
\begin{aligned}
p&=x+\frac{3a+dT/a}{2},&
r&=x-\frac{3a+dT/a}{2},\\
q&=y+\frac{3a-cT/a}{2},&
t&=y-\frac{3a-cT/a}{2}.
\end{aligned}
\tag{16}
$$
Thus these are affine coordinates on the same constrained Gram entries, with explicit original denominators. They do not remove any physical-curve or rank equation.

The normalized row sums and square mean are
$$
\bar d_A=M+\frac a2,\quad \bar d_B=M-\frac a2,\quad
\bar d_C=3\alpha+d(T+Z),\quad
\bar d_D=3\alpha+c(Z-T),\quad
\bar F=2\alpha+\pi Z.
\tag{17}
$$

## 5. Four explicit equations with both ideal containments

Let $\mathsf E_i=E_i/s^2$ and define
$$
J=5\alpha+1+4\pi Z-3M,
$$
$$
I=\pi TL-\alpha J,
\tag{18}
$$
$$
B=4\pi L+\delta(2\alpha+1-2M+2\pi Z),
\tag{19}
$$
$$
C=\alpha(8\alpha+1-4M)-\pi\delta Z(\delta Z+2T),
\tag{20}
$$
$$
Q=-M^2+2\alpha M+\frac{3\alpha}{4}
+\pi\left[L^2-(T+\delta Z)^2+\frac{T^2}{4\alpha}\right].
\tag{21}
$$
The symbols $B,C$ in this section are the displayed polynomials, not node labels or node moments.

The complete original mean expansion gives the following ordinary identities:
$$
\boxed{
I=\frac a2(\mathsf E_A-\mathsf E_B),\qquad
Q=\frac12(\mathsf E_A+\mathsf E_B),
}
\tag{22}
$$
$$
\boxed{
C=\frac\pi2\left(\frac{\mathsf E_C}{d}
+\frac{\mathsf E_D}{c}\right)-I,
}
\tag{23}
$$
$$
\boxed{
B=\frac{\pi}{2\alpha}\left(\frac{\mathsf E_C}{d}
-\frac{\mathsf E_D}{c}\right)-\frac{\delta}{\alpha}I.
}
\tag{24}
$$
Their inverse identities are explicit:
$$
\mathsf E_A=Q+\frac Ia,\qquad
\mathsf E_B=Q-\frac Ia,
\tag{25}
$$
$$
\mathsf E_C
=\frac d\pi\,[C+I+\alpha B+\delta I],
$$
$$
\mathsf E_D
=\frac c\pi\,[C+I-\alpha B-\delta I].
\tag{26}
$$
All coefficients inverted in (22)--(26) are original nonzero weights. Hence, on the actual coordinate chart (14)--(16),
$$
\boxed{
(\mathsf E_A,\mathsf E_B,\mathsf E_C,\mathsf E_D)
=(I,B,C,Q)
}
\tag{27}
$$
as ordinary localized ideals, with no reducedness assumption.

For a direct check of the last two original rows,
$$
\begin{split}
\mathsf E_C={}&
-2\alpha M+6\alpha^2+4\alpha dL
-2d\alpha(2+\delta)Z\\
&+2d^2TL-d\delta^2Z^2-2d\delta ZT,
\end{split}
$$
$$
\begin{split}
\mathsf E_D={}&
-2\alpha M+6\alpha^2-4\alpha cL
-2c\alpha(2-\delta)Z\\
&+2c^2TL-c\delta^2Z^2-2c\delta ZT.
\end{split}
\tag{28}
$$
Substitution of (18)--(21) into (26) returns these complete formulas. The exact weight relation $\delta^2+4\pi=1$ is retained throughout.

## 6. Full original scope of the presentation

The original six-component mean has the coefficient identity
$$
\frac13K^{-1}\nabla_y\mathcal Q_3
=\frac14\sum_i a_i(4Q_2-E_i)u_i-\frac12E_w w,
\qquad \sum_i a_iE_i=8Q_2.
\tag{29}
$$
The five original vectors are independent on the stated rank charts, and $E_w=0$ is exact on (1). Therefore the full mean ideal is equivalent there to the four active means: the forward implication gives $E_i=4Q_2$, whose weighted sum makes $Q_2=0$; the reverse implication follows directly from (29). The inverses needed to extract coefficients are the existing rank-chart minors.

Consequently, in a complete original presentation on this degree-two zero-sum chart, one may use the four equations (18)--(21) for the mean, and omit the three zero-node derivatives by (10)--(11), while retaining all twelve active ordinary node derivatives.

The eleven second-gradient coefficients, sixteen highest coefficients, actual physical-curve equations, and original rank requirements remain imposed. Equations (14)--(27) are not a sufficient free-Gram model of those additional conditions. In particular, no unknown head such as $J,L,T$ has been inverted, and no finite-dimensional quotient, freeness, or nonempty component is claimed.
