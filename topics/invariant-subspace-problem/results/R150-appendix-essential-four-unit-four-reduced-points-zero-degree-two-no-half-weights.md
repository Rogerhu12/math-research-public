# R150: no active weight is one half at a degree-two zero vertex

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved a new entire original weight boundary exclusion.** In the remaining zero-sum component of an original degree-two zero vertex, neither neighboring weight can be $1/2$ or $-1/2$. The complete original means and the two original third-node derivatives at the nonneighbors give two univariate necessary polynomials with an explicitly displayed nonzero constant combination.

Together with the previously proved unequal complementary weights, this shows that all four active second ordinary moments are units on the degree-two component. The component itself remains open. No mathematical source is executed.

## 1. Original units and the new boundary

Keep the essential-four, rank-four, four-reduced-unit-point model. The zero point $w$ has exactly two neighbors $A,B$ and two nonneighbors $C,D$.

The preceding original results give
$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,\qquad acd\ne0,
\tag{1}
$$
$$
K(w,A)=K(w,B)=g\ne0,\quad K(w,C)=K(w,D)=0,
$$
$$
K(A,B)\ne0,\qquad K(C,D)\ne0,\qquad c-d\ne0.
\tag{2}
$$
The sources are the [exact degree-two decomposition](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md), [half-weight component exclusion](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md), [neighbor-edge theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md), [nonneighbor-edge theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md), and [original triple-contact theorem](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md).

The boundary considered here is
$$
a^2=\frac14.
\tag{3}
$$
Exchanging the actual neighbors $A,B$ covers its two roots, so it suffices to take
$$
a=\frac12,\qquad a_B=-\frac12.
\tag{4}
$$
No restriction on the other two weights beyond (1)--(2) is made.

Let $s=K(A,B)$. Divide all actual pairings by this old unit and put
$$
p=\frac{K(A,C)}s,\quad q=\frac{K(A,D)}s,\quad
r=\frac{K(B,C)}s,\quad t=\frac{K(B,D)}s,\quad
Z=\frac{K(C,D)}s\ne0.
\tag{5}
$$
Write $\mathsf E_i=E_i/s^2$ and $\mathsf C_i=\mathcal C_i/s^3$ for the original mean and third-node residuals. These are ordinary unit rescalings, without choosing square roots or changing the original physical model.

## 2. Exact row coordinates from the original square-gradient equation

The original second-gradient value at $w$ gives
$$
c(p-r)+d(q-t)=\frac32.
\tag{6}
$$
Define
$$
\Delta_C=p-r,\qquad \Delta_D=q-t,\qquad
T=\frac{\Delta_C-\Delta_D}{2},
$$
$$
x=\frac{p+r}{2},\quad y=\frac{q+t}{2},\quad
X=x-y,\quad M=cx+dy,
$$
$$
\pi=cd,\qquad \delta=d-c,\qquad n=\delta^2,\qquad
L=X-T-\delta Z.
\tag{7}
$$
Here $\pi,\delta,Z$ are old units by (1)--(2). The variable $T$ is not inverted. The exact weight relation is
$$
4\pi+n=1.
\tag{8}
$$
Equation (6) gives
$$
\Delta_C=\frac32+2dT,\qquad
\Delta_D=\frac32-2cT.
\tag{9}
$$
The four actual edges are recovered by
$$
p=x+\frac{\Delta_C}{2},\quad r=x-\frac{\Delta_C}{2},\quad
q=y+\frac{\Delta_D}{2},\quad t=y-\frac{\Delta_D}{2}.
\tag{10}
$$
The normalized original row sums and square mean are
$$
\bar d_A=M+\frac14,\quad \bar d_B=M-\frac14,\quad
\bar d_C=\frac34+d(T+Z),\quad
\bar d_D=\frac34+c(Z-T),\quad
\bar F=\frac12+\pi Z.
\tag{11}
$$

## 3. The four full original means

Use the complete original formula
$$
\mathsf E_i
=\bar e_i-2(\overline G\operatorname{diag}(\tfrac12,-\tfrac12,c,d)\bar d)_i
-2\bar d_i^2+4\bar F\bar d_i.
\tag{12}
$$
The actual four mean residuals expand as
$$
\begin{split}
\mathsf E_A={}&-M^2+2M-\frac{15}{16}\\
&+\pi[(X+T)^2-2(T+\delta Z)(X+T)-2Z],
\end{split}
\tag{13}
$$
$$
\begin{split}
\mathsf E_B={}&-M^2-M+\frac{21}{16}\\
&+\pi[(X-T)^2-2(T+\delta Z)(X-T)+2Z],
\end{split}
\tag{14}
$$
$$
\mathsf E_C
=-\frac M2+\frac38+dL-\frac d2(2+\delta)Z
+2d^2TL-d\delta^2Z^2-2d\delta ZT,
\tag{15}
$$
$$
\mathsf E_D
=-\frac M2+\frac38-cL-\frac c2(2-\delta)Z
+2c^2TL-c\delta^2Z^2-2c\delta ZT.
\tag{16}
$$
These are the unchanged original mean equations, not moments of a restricted parameter variation.

For example, the full original terms for the first row are
$$
\bar e_A=-\frac12+(M+\tfrac34)^2+\pi(X+T)^2,
$$
$$
(\overline G\operatorname{diag}(\tfrac12,-\tfrac12,c,d)\bar d)_A
=\frac M4+\frac{11}{16}+\pi[Z(p+q)+T(p-q)].
\tag{17}
$$
For the $C$ row they are
$$
\bar e_C=(\tfrac32+2dT)x+dZ^2,
$$
$$
(\overline G\operatorname{diag}(\tfrac12,-\tfrac12,c,d)\bar d)_C
=(\tfrac34+dT)M+\frac x4+\frac34dZ+\pi Z(Z-T).
\tag{18}
$$
Together with (11), these give (13), (15); the other two follow by the actual label exchanges.

The difference and half-sum of (13)--(14) give
$$
\pi TL=\frac14\left(\frac94+4\pi Z-3M\right),
\tag{19}
$$
$$
Q:=-M^2+\frac M2+\frac3{16}
+\pi[L^2-2\delta ZT-\delta^2Z^2]=0.
\tag{20}
$$
Adding and subtracting (15)/$d$ and (16)/$c$, and using (19), give
$$
M=\frac34+\pi Z+\frac{2\pi L}{\delta},
\tag{21}
$$
$$
\frac34-M=\pi\delta Z(\delta Z+2T).
\tag{22}
$$
All denominators here are already paid by (1)--(2).

## 4. A single new parameter, with every inverse justified

Insert (21) into (19):
$$
L\left(T+\frac{3}{2\delta}\right)=\frac Z4.
\tag{23}
$$
Set
$$
\chi=2\delta T+3.
\tag{24}
$$
Then
$$
2L\chi=\delta Z.
\tag{25}
$$
The right side is a unit; consequently both $L$ and $\chi$ are units. This is their original source.

Combining (21), (22), and (25) gives
$$
nZ=2-\chi-\frac1\chi
=-\frac{(\chi-1)^2}{\chi}.
\tag{26}
$$
Therefore $\chi-1$ is also a unit. The exact recovery formulas are
$$
Z=-\frac{(\chi-1)^2}{n\chi},\qquad
L=-\frac{(\chi-1)^2}{2\delta\chi^2},\qquad
T=\frac{\chi-3}{2\delta},
\tag{27}
$$
$$
M=\frac34-\frac{\pi}{n}
\frac{(\chi-1)^2(\chi+1)}{\chi^2}.
\tag{28}
$$
The possibility $T=0$, or equivalently $\chi=3$, has not been removed.

To use the remaining original mean (20), define
$$
\eta=\frac{\pi}{n},\qquad
E=\frac{(\chi-1)^2}{\chi^2}.
$$
Both are units. Substitution of (27)--(28) into the full expression (20) gives exactly
$$
Q=\eta E^2\left[\frac14-\eta(\chi+1)^2\right].
\tag{29}
$$
Thus
$$
4\pi(\chi+1)^2=n.
\tag{30}
$$
This also pays $\chi+1$.

Let
$$
\omega=4\pi=1-n,\qquad
D_\chi=\chi^2+2\chi+2.
$$
Equation (30) is equivalently
$$
\boxed{\omega D_\chi=1,\qquad n=1-\omega.}
\tag{31}
$$
In particular $D_\chi$ is a unit. No zero of this new denominator is silently discarded: its inverse is the already nonzero weight product $\omega$.

## 5. Two complete original third-node derivatives

The independent ordinary moments at the two neighboring weights are
$$
\beta(\tfrac12)=0,\quad \gamma(\tfrac12)=0,\qquad
\beta(-\tfrac12)=\frac12,\quad \gamma(-\tfrac12)=-\frac34.
$$
At the two complementary weights,
$$
\beta(d)=\frac{d\delta}{2},\quad
\gamma(d)=-\frac{\pi\delta}{2},\qquad
\gamma(c)=\frac{\pi\delta}{2}.
$$
The first and second moments of the zero node are zero; its edges to $C,D$ are also zero.

The full original third-node derivative at $C$ is
$$
\mathsf C_C
=\mathcal C_{\frac12,-\frac12}(p,r)
+3dZ\,\mathcal B_{\frac12,-\frac12}(p,r)
+3\beta(d)Z^2\frac{p-r}{2}+\gamma(d)Z^3.
\tag{32}
$$
The binary moments here are
$$
\mathcal C_{\frac12,-\frac12}(p,r)=\frac34r^2(p-r),
\qquad
\mathcal B_{\frac12,-\frac12}(p,r)=-\frac12r(p-r).
$$
Thus (32) is the exact expression
$$
\boxed{
\mathsf C_C=\frac34(p-r)[(r-dZ)^2-\pi Z^2]
-\frac{\pi\delta}{2}Z^3.
}
\tag{33}
$$
By the actual $C,D$ exchange,
$$
\boxed{
\mathsf C_D=\frac34(q-t)[(t-cZ)^2-\pi Z^2]
+\frac{\pi\delta}{2}Z^3.
}
\tag{34}
$$
The terms involving the other complementary node have all been included. These are genuine independent original derivatives, taken before the specialization of the weights.

## 6. Ordinary transport of both node equations

Using $X=L+T+\delta Z$, equations (9)--(10), (21), and (25) give
$$
\frac{r-dZ}{Z}=-\pi+\frac{d}{2\chi},\qquad
\frac{t-cZ}{Z}=-\pi+\frac{c}{2\chi},
\tag{35}
$$
$$
p-r=\frac{(\chi-3)+\delta\chi}{2\delta},\qquad
q-t=\frac{-(\chi-3)+\delta\chi}{2\delta}.
\tag{36}
$$
Define
$$
A_0=1-\omega\chi,\qquad
B_0=A_0^2+n-4\omega\chi^2,\qquad v=\chi-3.
\tag{37}
$$
Equations (35) become
$$
\frac{r-dZ}{Z}=\frac{A_0+\delta}{4\chi},\qquad
\frac{t-cZ}{Z}=\frac{A_0-\delta}{4\chi}.
$$
Multiplying the complete original expressions (33)--(34) by their common old-unit factor gives
$$
\mathcal U_C:=\frac{128\delta\chi^2}{Z^2}\mathsf C_C
=3(v+\delta\chi)(B_0+2\delta A_0)-16\omega nZ\chi^2,
\tag{38}
$$
$$
\mathcal U_D:=\frac{128\delta\chi^2}{Z^2}\mathsf C_D
=3(-v+\delta\chi)(B_0-2\delta A_0)+16\omega nZ\chi^2.
\tag{39}
$$
No individual cross edge, $r-dZ$, $t-cZ$, or $\chi-3$ is inverted.

Their sum is the ordinary identity
$$
\mathcal U_C+\mathcal U_D=6\delta S,
\qquad
S=\chi B_0+2vA_0.
\tag{40}
$$
Their difference, combined with (26), gives
$$
2T_\chi
=\frac{\chi}{2}(\mathcal U_C-\mathcal U_D)-3vS,
\tag{41}
$$
where
$$
T_\chi=3A_0(n\chi^2-v^2)+8\omega\chi^2(\chi-1)^2.
\tag{42}
$$
Thus both $S$ and $T_\chi$ belong to the same original ideal after the explicitly recorded mean relations.

Substitute only the paid recovery (31). Direct polynomial expansion gives
$$
D_\chi^2 S=-2f_4(\chi),\qquad
D_\chi^2 T_\chi=2g_6(\chi),
\tag{43}
$$
with
$$
f_4(\chi)=\chi^4+\chi^3+7\chi^2+11\chi+12,
\tag{44}
$$
$$
g_6(\chi)=4\chi^6+9\chi^5+8\chi^4+4\chi^3
-22\chi^2-45\chi-54.
\tag{45}
$$
These are same-parameter consequences of the complete original equations. They were not obtained by taking norms at different roots or by dropping a leading-coefficient locus.

## 7. A complete characteristic-zero constant certificate

Define
$$
h_3=25\chi^3-25\chi^2-85\chi-123,\qquad
h_2=155\chi^2+284\chi+273,\qquad
\ell=169\chi+411.
$$
The following four ordinary polynomial identities are exact:
$$
g_6=(4\chi^2+5\chi-25)f_4-2h_3,
\tag{46}
$$
$$
25f_4-(\chi+2)h_3=2h_2,
\tag{47}
$$
$$
961h_3+(439-155\chi)h_2=4\ell,
\tag{48}
$$
$$
\boxed{
28561h_2-(26195\chi-15709)\ell=14253552.
}
\tag{49}
$$
The final integer is nonzero. Hence the two necessary polynomials (44)--(45) cannot vanish simultaneously over the characteristic-zero coefficient field.

Equations (38)--(43) give their ordinary original provenance, and (46)--(49) are a complete small certificate for their incompatibility. This is a pure symbolic derivation; no Euclidean algorithm, gcd, or other mathematical source was run.

## 8. Entire boundary and exact new unit statement

The case $a=1/2$ is impossible. The exchange of the two actual neighboring points treats $a=-1/2$ with the same proof. Therefore
$$
\boxed{a^2-\frac14\ne0}
\tag{50}
$$
on every remaining degree-two zero-vertex solution.

The proof began on the already established units (2) and paid every subsequent denominator by the same original equations. In particular it included $T=0$, all zero cross edges, and all values of $D_\chi$ before (31). Infinity is included because all initial equations are equations of the unchanged physical pairings.

On every original affine rank chart, absence of complex points on the boundary (3) makes the corresponding complete localized ideal the unit ideal. Thus (50) gives a unit in the full original quotient, including any nilpotents. The displayed constant certificate is for the derived same-parameter equations; an expanded global tuple of all original multipliers is not claimed to have been computed.

Finally, $c+d=1$ and the already proved $c-d\ne0$ exclude $c=1/2$ and $d=1/2$. Together with (50), all four active weights satisfy
$$
a_i\ne0,\qquad a_i-\frac12\ne0.
$$
Consequently all four original second ordinary moments
$$
\boxed{\beta(a_i)=a_i(a_i-\tfrac12)}
\tag{51}
$$
are units on the entire remaining degree-two component. All other original equations and physical rank requirements remain imposed; the component itself is not excluded here.
