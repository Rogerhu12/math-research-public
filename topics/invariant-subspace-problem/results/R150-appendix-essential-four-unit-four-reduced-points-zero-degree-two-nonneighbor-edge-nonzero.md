# R150: the two nonneighbors of a degree-two zero vertex cannot be orthogonal

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved a new complete original boundary exclusion.** On the remaining zero-sum component of an original degree-two zero vertex, the edge joining the two active nonneighbors is nonzero. The four complete original means reduce the putative zero-edge boundary to three exhaustive cases. One produces active leaves; the other two contradict the two original third-node derivatives at the nonneighbors.

The argument retains every possible zero cross edge, every value of the weights, and the original scheme scope. It does not use the separate physical triple-contact theorem and does not exclude the entire remaining degree-two component. No mathematical program is executed.

## 1. Original scope and exact normalization

Keep the essential-four, rank-four, four-reduced-unit-point model. By the [degree-two decomposition](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md), [half-weight exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md), and [neighbor-edge theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md), the remaining case has
$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad
c+d=1,\qquad acd\ne0,
\tag{1}
$$
$$
K(w,A)=K(w,B)=g\ne0,\qquad
K(w,C)=K(w,D)=0,\qquad
s=K(A,B)\ne0.
\tag{2}
$$
The original zero-square coefficient is exactly zero.

The new boundary is
$$
K(C,D)=0.
\tag{3}
$$
Divide all pairings by the already paid $s$ and write
$$
p=\frac{K(A,C)}s,\quad q=\frac{K(A,D)}s,\quad
r=\frac{K(B,C)}s,\quad t=\frac{K(B,D)}s.
\tag{4}
$$
Thus the normalized active Gram matrix is
$$
\overline G=
\begin{pmatrix}
0&1&p&q\\
1&0&r&t\\
p&r&0&0\\
q&t&0&0
\end{pmatrix}.
\tag{5}
$$
This is division of ordinary homogeneous identities by an existing unit. It does not choose square roots of $s$ or replace the original physical vectors by arbitrary new vectors.

An original mean residual is quadratic in pairings, and an original third-node derivative is cubic. We therefore use
$$
\mathsf E_i=\frac{E_i}{s^2},\qquad
\mathsf C_i=\frac{\mathcal C_i}{s^3}.
\tag{6}
$$
Their vanishing is exactly that of the original equations.

## 2. The original second-gradient restriction

The complete second-gradient polynomial evaluated at the actual zero point gives
$$
d_A-d_B=a s.
$$
In the normalized entries (4), this is
$$
c(p-r)+d(q-t)=3a.
\tag{7}
$$
It is the same original eleven-coefficient consequence recorded in the degree-two paper.

Define
$$
\Delta_C=p-r,\qquad \Delta_D=q-t,\qquad
\Delta=\Delta_C-\Delta_D,
$$
$$
x=\frac{p+r}{2},\qquad y=\frac{q+t}{2},\qquad
X=x-y,\qquad M=cx+dy,
$$
$$
\alpha=a^2,\qquad \pi=cd,\qquad
\delta=d-c,\qquad T=a\Delta,\qquad L=X-T.
\tag{8}
$$
Here $\alpha,\pi$ are units, while $\delta,T,L$ are initially unrestricted. The weight identities include
$$
\delta^2+4\pi=1.
\tag{9}
$$
Equation (7) gives
$$
\Delta_C=3a+d\Delta,\qquad
\Delta_D=3a-c\Delta.
\tag{10}
$$
Hence
$$
\begin{aligned}
p&=x+\frac{3a+d\Delta}{2},&
r&=x-\frac{3a+d\Delta}{2},\\
q&=y+\frac{3a-c\Delta}{2},&
t&=y-\frac{3a-c\Delta}{2}.
\end{aligned}
\tag{11}
$$
The original normalized row sums and square mean are consequently
$$
\bar d_A=M+\frac a2,\qquad
\bar d_B=M-\frac a2,\qquad
\bar d_C=3\alpha+dT,\qquad
\bar d_D=3\alpha-cT,\qquad
\bar F=2\alpha.
\tag{12}
$$

## 3. All four original mean residuals

Use the complete formula
$$
\mathsf E_i
=\bar e_i-2(\overline G\operatorname{diag}(a,-a,c,d)\bar d)_i
-2\bar d_i^2+4\bar F\bar d_i.
\tag{13}
$$
The original six-component mean implies $\mathsf E_A=\mathsf E_B=\mathsf E_C=\mathsf E_D=0$, with the same five independent original columns as before.

Direct substitution of (10)--(12) gives
$$
\begin{split}
\mathsf E_A={}&-M^2+(3a+2\alpha)M
+\frac{3\alpha}{4}-a-5a\alpha\\
&+\pi\left[
\left(X+\frac{\Delta}{2}\right)^2
-2T\left(X+\frac{\Delta}{2}\right)
\right],
\end{split}
\tag{14}
$$
$$
\begin{split}
\mathsf E_B={}&-M^2+(-3a+2\alpha)M
+\frac{3\alpha}{4}+a+5a\alpha\\
&+\pi\left[
\left(X-\frac{\Delta}{2}\right)^2
-2T\left(X-\frac{\Delta}{2}\right)
\right],
\end{split}
\tag{15}
$$
and
$$
\boxed{
\mathsf E_C=-2\alpha M+6\alpha^2+4\alpha dL+2d^2TL,
}
\tag{16}
$$
$$
\boxed{
\mathsf E_D=-2\alpha M+6\alpha^2-4\alpha cL+2c^2TL.
}
\tag{17}
$$

For an explicit source check, the first row uses
$$
\bar e_A=-a+(M+\tfrac32a)^2+\pi(X+\tfrac12\Delta)^2,
$$
$$
(\overline G\operatorname{diag}(a,-a,c,d)\bar d)_A
=(-a+3\alpha)M+\frac\alpha2+\frac92a\alpha
+\pi T(X+\tfrac12\Delta).
\tag{18}
$$
For the $C$ row,
$$
\bar e_C=2x(3\alpha+dT),
$$
$$
(\overline G\operatorname{diag}(a,-a,c,d)\bar d)_C
=(3\alpha+dT)M+\alpha x.
\tag{19}
$$
Together with (12), these are precisely (14), (16). The other two formulas follow by exchanging the actual labels. In particular, no original mean term has been discarded.

The difference of (14)--(15) yields
$$
\boxed{\pi TL=\alpha(5\alpha+1-3M).}
\tag{20}
$$
Their half-sum is the exact necessary scalar
$$
\boxed{
Q=-M^2+2\alpha M+\frac{3\alpha}{4}
+\pi\left[L^2-T^2+\frac{T^2}{4\alpha}\right]=0.
}
\tag{21}
$$

## 4. A complete mean reduction without dividing a new head

First add (16)/$d$ and (17)/$c$, then use (20). The result is
$$
\alpha(8\alpha+1-4M)=0.
$$
Thus
$$
M=2\alpha+\frac14.
\tag{22}
$$
Subtracting those same two normalized equations and again using (20) gives
$$
4\pi L=\delta(2M-2\alpha-1).
$$
Define
$$
h=4\alpha-1.
$$
Equations (22) and the last identity give
$$
L=\frac{\delta h}{8\pi}.
\tag{23}
$$
Substitution into (20) gives the exact remaining relation
$$
\boxed{h(\delta T+2\alpha)=0.}
\tag{24}
$$
Finally (21)--(23) give
$$
\boxed{
Q=h\left[\frac1{16}+\frac{\delta^2h}{64\pi}
-\frac{\pi T^2}{4\alpha}\right]=0.
}
\tag{25}
$$
Only the original nonzero weights and numerical constants have been divided out up to this point. In particular, the entire $h=0$ and $\delta=0$ loci are still present.

## 5. The whole $h=0$ locus produces active leaves

Suppose $h=0$. Then
$$
a^2=\frac14,\qquad M=\frac34,\qquad L=0,\qquad X=T.
\tag{26}
$$
Exchange the two actual neighbors $A,B$ if necessary, so $a=1/2$ and the weight at $B$ is $-1/2$. This covers both roots of the exact equation $a^2=1/4$.

Using $x=M+dX$, $y=M-cX$ in (11), one obtains
$$
p=\frac32+2dT,\qquad q=\frac32-2cT,\qquad r=t=0.
\tag{27}
$$
The active vertices $C,D$ have zero pairing with each other by (3), zero pairing with $w$ by (2), and zero pairing with $B$ by (27). Each therefore has degree at most one in the full original five-point Gram graph.

The [original active-leaf theorem](R150-appendix-essential-four-unit-four-reduced-points-no-active-leaves-and-connected-Gram.md) excludes every active vertex of degree at most one: an isolated physical vertex is impossible by the quintic polar degree count, and an active leaf is impossible by the complete original equations. This includes $p=0$ or $q=0$.

Hence the whole $h=0$ locus is empty. For the remaining closed-point argument, $h\ne0$; equivalently it can be paid in the complete quotient on the present boundary by the weak Nullstellensatz.

## 6. The remaining original means leave two exhaustive cases

Now (24) gives
$$
\delta T=-2\alpha.
\tag{28}
$$
Since $\alpha$ is a unit, both $\delta$ and $T$ are units on this remaining locus. This is the source of every $\delta$ division below; no earlier equal-weight assumption was made.

Use (28) in (25) and the exact weight identity (9). The result is
$$
\boxed{(2\delta^2-1)(4\alpha-\delta^2)=0.}
\tag{29}
$$
For clarity, after (22)--(23) the ordinary identity before dividing $h$ is
$$
\begin{split}
h(2\delta^2-1)(4\alpha-\delta^2)
={}&64\pi\delta^2Q\\
&+\frac{16\pi^2h}{\alpha}
(\delta T-2\alpha)(\delta T+2\alpha).
\end{split}
\tag{30}
$$
Thus (29) has not been inferred by cancelling an unknown leading coefficient. Both factors and their possible intersection remain to be considered.

## 7. The two actual original third-node equations

Since $K(C,D)=K(w,C)=K(w,D)=0$, the independent original third ordinary moment derivatives at $C,D$ are exactly
$$
\mathsf C_C=\mathcal C_{a,-a}(p,r),\qquad
\mathsf C_D=\mathcal C_{a,-a}(q,t).
\tag{31}
$$
They are taken before specializing the moments and are necessary original equations. No extra fifth-node term remains because the corresponding actual edges are zero.

For any pair $(u,v)$ with these weights, write
$$
\Delta_0=u-v,\qquad x_0=\frac{u+v}{2},\qquad m_0=a\Delta_0.
$$
The full ordinary binary identities are
$$
B_2=m_0^2-x_0m_0,
$$
$$
\mathcal C_{a,-a}(u,v)
=(m_0-2x_0)B_2-\frac{uv}{2}m_0.
\tag{32}
$$
Equivalently,
$$
\boxed{
\mathcal C_{a,-a}(u,v)
=a\Delta_0\left[
(\alpha+\tfrac18)\Delta_0^2
-3a x_0\Delta_0+\frac32x_0^2
\right].
}
\tag{33}
$$
This exact formula retains the whole locus $\Delta_0=0$.

### 7.1 The factor $2\delta^2-1=0$

Suppose $\delta^2=1/2$. Equations (22)--(23), (28) give
$$
X=-\delta,\qquad
x=2\alpha-\frac\delta2,\qquad
y=2\alpha+\frac\delta2,
$$
$$
\Delta_C=2a(1-\delta),\qquad
\Delta_D=2a(1+\delta).
\tag{34}
$$
Here $a\Delta_C$ and $a\Delta_D$ are units, since $\delta^2=1/2$ makes both $1-\delta$ and $1+\delta$ nonzero.

Substitution into the full original formula (33) gives
$$
\frac{\mathsf C_C}{a\Delta_C}
=4\delta\alpha^2-(\delta+\tfrac34)\alpha+\frac3{16},
\tag{35}
$$
$$
\frac{\mathsf C_D}{a\Delta_D}
=-4\delta\alpha^2-(-\delta+\tfrac34)\alpha+\frac3{16}.
\tag{36}
$$
Their sum is
$$
-\frac32\alpha+\frac38=-\frac38h.
\tag{37}
$$
The two true node equations therefore force $h=0$, contradicting the already excluded locus of Section 5. This excludes the whole first factor of (29), including its intersection with the second.

### 7.2 The factor $4\alpha-\delta^2=0$

Suppose instead $4\alpha=\delta^2$. The original nonzero weights imply
$$
\delta\ne0,\qquad \delta-1\ne0,\qquad \delta+1\ne0.
\tag{38}
$$
Equations (22)--(23), (28) give
$$
T=L=-\frac\delta2,\qquad X=-\delta,
$$
$$
x=\frac{1-2\delta}{4},\qquad
y=\frac{1+2\delta}{4},
\tag{39}
$$
$$
a\Delta_C=-\delta x,\qquad
a\Delta_D=\delta y,\qquad pr=qt=0.
\tag{40}
$$
No factor $x$ or $y$ is inverted.

Use (40) directly in the ordinary identity (32). The two complete original derivatives become
$$
\boxed{
\mathsf C_C=-\delta(\delta+1)(\delta+2)x^3,
}
\tag{41}
$$
$$
\boxed{
\mathsf C_D=\delta(\delta-1)(\delta-2)y^3.
}
\tag{42}
$$
Because of (38), their common zero would require simultaneously
$$
(\delta+2)(1-2\delta)^3=0,\qquad
(\delta-2)(1+2\delta)^3=0.
\tag{43}
$$
The first polynomial has the complete root set $\{-2,1/2\}$ and the second has the complete root set $\{2,-1/2\}$. These sets are disjoint in characteristic zero. Equivalently, the two displayed fully factored polynomials generate the unit ideal in $\mathbb C[\delta]$.

All powers in (43) are retained. The proof neither selects one root nor discards the cases $x=0$ and $y=0$. Thus the entire second factor of (29) is excluded.

## 8. Original scheme scope and conclusion

Sections 5 and 7 cover every closed point of the original boundary (3). All divisions used original weights, the previously established edge $s$, or elements proved nonzero by the same original equations on the relevant complete component. No unknown original cross edge was inverted.

On each original affine rank chart, the complete boundary has no complex points. The weak Nullstellensatz therefore excludes its entire coordinate scheme, including any nilpotent thickness. This is a symbolic proof from the displayed original identities and the previously proved active-leaf theorem; it is not an assertion that a global expanded Bézout tuple has been computed.

The new conclusion is
$$
\boxed{
\deg_{\rm Gram}(w)=2
\quad\Longrightarrow\quad K(C,D)\ne0
}
\tag{44}
$$
within the original branch after the previously established exact component reductions.

Every remaining degree-two zero vertex now has
$$
a_A=-a_B,\qquad a_C+a_D=1,\qquad
K(w,A)=K(w,B)\ne0,\qquad
K(A,B)\ne0,\qquad K(C,D)\ne0,\qquad m=0.
\tag{45}
$$
All other original mean, node-moment, second-gradient, highest, physical-curve and rank conditions remain imposed. In particular, this theorem does not assert that a remaining cross-edge pattern exists or that the entire degree-two branch is empty.
