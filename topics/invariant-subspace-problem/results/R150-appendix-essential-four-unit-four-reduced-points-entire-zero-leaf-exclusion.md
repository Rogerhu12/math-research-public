# R150: complete exclusion of an isolated zero singleton with a unique Gram neighbor

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved the entire original zero-leaf branch empty over $\mathbb C$.** In the essential-four, rank-four, isolated-zero, four-reduced-unit-point model, the zero singleton cannot have exactly one nonzero Gram pairing. The proof keeps the original physical tensors and uses their complete mean equations and explicitly identified independent ordinary node-moment derivatives. A two-dimensional compression gives a common three-root model. The actual node equations then force two integer univariate polynomials whose full-degree reductions modulo $5$ have a displayed Euclidean certificate for $1$.

This is a pure proof. No mathematical source, symbolic elimination program, or previous frozen target is executed. It does not exclude the cases where the zero singleton has two or more active neighbors.

## 1. Original branch and already closed boundaries

Assume that the zero singleton $w$ has the unique active neighbor $A_\star$. Let $B_1,B_2,B_3$ be the other three active physical vectors, with their actual weights $b_i$.

The previous original results give
$$
a_{A_\star}=\frac12,\qquad
b_1+b_2+b_3=\frac12,\qquad
b_i\ne0,\quad b_i\ne\frac12,
\tag{1}
$$
$$
g=K(A_\star,w)\ne0,\qquad
K(w,B_i)=0,\qquad
G_{ij}=K(B_i,B_j)\ne0\quad(i\ne j),\qquad G_{ii}=0.
\tag{2}
$$
The complete physical curves, point scalings, distinctness, essential-space and rank hypotheses remain unchanged.

The precise previous sources are:

- [zero leaf forces the three-point triangle](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-forces-active-triangle.md);
- [only the neighbor can have half weight](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-unique-half-weight.md);
- [complete original mean and neighbor recovery](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-unit-heads-and-complete-linear-neighbor-recovery.md);
- [the rank-two square and its singular line](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-rank-two-square-and-singular-line-exclusion.md);
- [the peripheral square mean is nonzero](R150-appendix-essential-four-unit-four-reduced-points-zero-leaf-peripheral-square-mean-nonzero.md).

Use the three-point notation
$$
\tau(X)=\sum_i b_iX_i,\quad
\sigma=2\tau,\quad s_i=2b_i,\quad
D=G\operatorname{diag}(b_i),\quad h=D1,\quad F=\frac12\tau(h).
\tag{3}
$$
Thus $\sigma(1)=1$, $s_i\ne0,1$, and $D$ is invertible. Throughout this paper $F$ is the peripheral scalar. The last cited theorem gives
$$
F\ne0.
\tag{4}
$$

Put
$$
r_i=K(A_\star,B_i),\qquad a_\star=\tau(r).
$$
No $r_i$ is assumed nonzero. The full square mean is
$$
F_{\rm all}=\frac{a_\star}{2}+F.
\tag{5}
$$

## 2. The actual mean equations and the compressed nilpotent

The exact original mean equations are
$$
E_{A_\star}=-2\tau(hr)+4Fa_\star=0,
\tag{6}
$$
$$
E_i=E_i^B-(Dr)_i+2h_i\tau(r)+2(F-h_i)r_i=0,
\tag{7}
$$
$$
E_i^B=e_i-2(Dh)_i-2h_i^2+4Fh_i,\qquad
e_i=\sum_j b_jG_{ij}^2.
\tag{8}
$$
They represent the full original six-vector mean equation, using the five independent physical columns and the exact value
$E_w=g^2/2-2(g/2)^2=0$.

In particular,
$$
Q_2^B=F^2-\frac12\tau(h^2)+\frac18\operatorname{tr}(D^2)=0.
\tag{9}
$$
For the nondegenerate form $\langle X,Y\rangle=\sigma(XY)$, set
$$
C=\ker\sigma,\qquad
\pi=I-1\otimes\sigma,\qquad
\mathsf A=\pi D|_C.
$$
The complete trace identities are
$$
\operatorname{tr}\mathsf A=-4F,\qquad
\operatorname{tr}(\mathsf A^2)=8Q_2^B+8F^2,
$$
and hence
$$
\mathsf N:=\mathsf A+2FI_C,\qquad \mathsf N^2=0.
\tag{10}
$$

The case $\mathsf N=0$ is exactly the already excluded singular edge line. Indeed, the block formula for $D$ and its zero diagonal then give
$$
G_{ij}=F\left(\frac1{b_i}+\frac1{b_j}\right)\qquad(i\ne j).
$$
The cited singular-line proof uses all original means to force $r_i=0$, and then the actual third-moment derivative at $A_\star$ is $g^3\ne0$. Thus
$$
\mathsf N\ne0.
\tag{11}
$$

The operator $\mathsf N$ is self-adjoint and is a rank-one nilpotent on the nondegenerate two-dimensional space $C$. Since $F\ne0$, choose a vector $z=(z_1,z_2,z_3)$, rescaling its nonzero rank-one factor over $\mathbb C$, so that
$$
\mathsf N X=2Fz\,\sigma(zX),\qquad
\sigma(z)=\sigma(z^2)=0.
\tag{12}
$$
This includes both isotropic directions of $C$; neither edge plane is selected or omitted.

As in the peripheral-$F$ theorem, the conditions $s_i\ne0,1$ imply
$$
z_i\ne0,\qquad z_i\ne z_j\quad(i\ne j).
\tag{13}
$$
These are auxiliary coordinates of a rank-one operator, not affine coordinates of the physical curve. Thus (13) removes no physical point at infinity.

## 3. One common cubic and the actual Gram entries

Write
$$
p(Z)=\prod_i(Z-z_i)=Z^3-aZ^2+bZ-c.
\tag{14}
$$
The normalized moments in (12) imply
$$
c=\sigma(z^3)=z_1z_2z_3\ne0.
\tag{15}
$$
Lagrange interpolation at $Z=0$ gives
$$
s_i=\frac{c}{z_i p'(z_i)},\qquad
\frac1{s_i}=3+\frac a c z_i^2-\frac{2b}{c}z_i.
\tag{16}
$$
All three roots are retained. In particular, this does not choose a root of $p$ and discard its conjugates.

Put
$$
d=a-c,\qquad \Delta=a^2-c^2-4b.
\tag{17}
$$
The full block formula for $D$ is
$$
D=1\otimes\sigma(h\,\cdot)+h\otimes\sigma
-2FI-2F1\otimes\sigma+2Fz\otimes\sigma(z\,\cdot).
\tag{18}
$$
Its zero diagonal gives
$$
H_i:=\frac{h_i}{F}
=1+\frac1{s_i}-z_i^2
=4-\frac{2b}{c}z_i+\frac d c z_i^2.
\tag{19}
$$
For $i\ne j$, with $k$ the remaining index, this yields the actual identities
$$
\frac{G_{ij}}F
=2\left(\frac1{s_i}+\frac1{s_j}-(z_i-z_j)^2\right)
=\frac2c(z_i-z_j)^2(d-2z_k).
\tag{20}
$$
Thus every $d-2z_i$ is nonzero.

Define
$$
\mathcal B=8+\frac{d\Delta}{c},\qquad
\mathcal U=\mathcal B+\Delta,\qquad
\mathcal J=c\mathcal U=8c+a\Delta.
\tag{21}
$$
The product of the three entries in (20), together with (16), gives
$$
\det D=2F^3\mathcal B.
\tag{22}
$$
For detail, $\prod_i(d-2z_i)=8p(d/2)=-c\mathcal B$ and
$\prod_i s_i=-c^2/\prod_{i<j}(z_i-z_j)^2$.
Consequently $\mathcal B$ is already nonzero by (2), (4), and (22).

## 4. Complete mean recovery and its ordinary new-head certificate

Interpolate the three actual neighboring entries by
$$
\frac{r_i}{F}=R(z_i),\qquad
R(Z)=\rho_0+\rho_1Z+\rho_2Z^2.
\tag{23}
$$
The Vandermonde matrix is invertible by (13); this is a common polynomial for the same three original indices.

The identities (18)--(19) give
$$
\frac{E_i^B}{F^2}=4z_i(d-2z_i).
\tag{24}
$$
One direct check retains every term. If $H_2=\sigma(H^2)$, then
$$
\sigma(zH)=d,\qquad
\frac{e_i}{F^2}
=2H_i^2+8H_i-24+2H_2+8dz_i-\frac8{s_i},
$$
$$
\frac{(Dh)_i}{F^2}=H_2-8+2H_i+2dz_i.
$$
Substitution into (8) proves (24).

Set $W_i=H_i-2$. The complete affine correction in (7), divided by $F^2$, is
$$
-2W_iR_i-\sigma(WR)-2z_i\sigma(zR).
$$
Taking $\sigma$ of the full equations first gives $\sigma(WR)=0$. Hence the remaining common-root relation is
$$
(2c-2bZ+dZ^2)R(Z)+c^2\rho_2Z-2cdZ+4cZ^2
\equiv0\pmod{p(Z)}.
\tag{25}
$$
Ordinary monic division, with its three coefficients retained, gives the equivalent equations
$$
M_0:=2\rho_0+d\rho_1+(ad-2b)\rho_2=0,
\tag{26}
$$
$$
M_1:=2\rho_1+a\rho_2-2d=0,
\tag{27}
$$
$$
M_2:=\mathcal J\rho_2+2d\Delta+16c=0.
\tag{28}
$$
More explicitly, if the remainder in (25) is
$\ell_0+\ell_1Z+\ell_2Z^2$, then
$$
\ell_0=cM_0,\qquad
\ell_1+bM_0=cM_1,\qquad
4\ell_2-2dM_0-\Delta M_1=M_2.
\tag{29}
$$
Thus these transformations use only the already nonzero $c$ and fixed constants.

The previously unassumed denominator $\mathcal J$ is paid by the ordinary identity
$$
\boxed{16c^2=aM_2-\mathcal J(a\rho_2+2d).}
\tag{30}
$$
In the original mean quotient, the right side is
$-\mathcal J(a\rho_2+2d)$ and the left side is a proved unit. Therefore $\mathcal J$ and $\mathcal U$ are nonzero, with no missing head-zero case.

Solving (26)--(28) now gives
$$
\rho_2=-\frac{2\mathcal B}{\mathcal U},\qquad
\rho_1=\frac{2a\mathcal B-8c}{\mathcal U},\qquad
\rho_0=\frac{4dc-2b\mathcal B}{\mathcal U}.
\tag{31}
$$

## 5. Independent original node derivatives, taken before specialization

Let $X_A,X_1,X_2,X_3,X_w$ denote independent ordinary node variables and let $\Lambda$ be the product moment functional. Its peripheral moments are
$$
\Lambda(X_i)=b_i,\quad
\Lambda(X_i^2)=b_i(b_i-\tfrac12),\quad
\Lambda(X_i^3)=b_i(b_i-\tfrac12)(b_i-1).
\tag{32}
$$
At the two distinguished nodes,
$$
(\Lambda X_A,\Lambda X_A^2,\Lambda X_A^3)=(1/2,0,0),\qquad
(\Lambda X_w,\Lambda X_w^2,\Lambda X_w^3)=(0,0,1).
\tag{33}
$$

Write
$$
\mathcal E=\sum_{i<j}G_{ij}X_iX_j,\qquad
\mathcal L=\sum_i r_iX_i.
$$
The unchanged original graph polynomial is
$$
Q_{\rm node}=\Lambda\!\left[
\bigl(\mathcal E+X_A\mathcal L+gX_AX_w\bigr)^3
\right].
\tag{34}
$$
As in the previous graph proofs, all fifteen derivatives with respect to the independent first, second, and third ordinary moments are necessary original equations. They are taken before setting (32)--(33). The ordinary-to-original cumulant change is triangular with nonzero diagonal factors; no derivative with respect to $a,b,c,x,y$, an edge-plane coordinate, or a constrained weight family is introduced.

In particular, the three original derivatives at $A_\star$ are exactly
$$
\partial_{A_A}Q_{\rm node}=3\Lambda(\mathcal L\mathcal E^2)=0,
\tag{35}
$$
$$
\partial_{B_A}Q_{\rm node}=3\Lambda(\mathcal L^2\mathcal E)=0,
\tag{36}
$$
$$
\partial_{C_A}Q_{\rm node}=\Lambda(\mathcal L^3)+g^3=0.
\tag{37}
$$
For the zero singleton the first derivative is
$3g\Lambda(\mathcal E^2)/2=3gQ_2^B/2$; the other two are identically zero at (33). All peripheral first- and second-moment derivatives remain original necessary equations. The contradiction below already follows using the full means, (35), and all three peripheral third-moment derivatives. It therefore does not replace the fifteen original equations by a smaller sufficient system.

The required ordinary moment identities are
$$
\Lambda(\mathcal L\mathcal E^2)
=a_\star Q_2^B-\frac14\tau(rE^B),
\tag{38}
$$
$$
\Lambda(\mathcal L^2\mathcal E)
=\frac14\tau(rE^B)-\frac14\tau(rE)
+\frac{a_\star}{4}E_{A_\star}.
\tag{39}
$$
Here $E=(E_1,E_2,E_3)$ is the full mean residual, not $E^B$. The term
$-\tau(rE)/4$ in (39) is retained before taking the original quotient.

For example, the first identity follows termwise from
$$
\Lambda(X_i\mathcal E^2)=b_i\left(Q_2^B-\frac14E_i^B\right).
$$
The second follows by expanding
$$
\Lambda(\mathcal L^2\mathcal E)
=Fa_\star^2-\frac F2\tau(r^2)-a_\star\tau(hr)
+\frac14\tau(rDr)+\frac12\tau(hr^2),
$$
and substituting (6)--(8). These are ordinary polynomial identities in the moments and Gram entries.

## 6. A true two-parameter necessary model and all its units

Using (24), (27), and $\sigma(z^3)=c$, the actual contraction is
$$
\tau(rE^B)=-2F^3c(2d+c\rho_2).
\tag{40}
$$
Equation (35), together with (9) and (38), therefore gives
$$
2d+c\rho_2=0.
$$
Combining this with (28) produces
$$
d\mathcal B=8c.
\tag{41}
$$
Since $\mathcal B$ and $c$ are nonzero, $d$ is nonzero as well. Define
$$
x=\frac cd,\qquad K_0=d^2.
\tag{42}
$$
Both are nonzero. The same identities give
$$
\mathcal B=8x,\qquad
\Delta=8x(x-1).
\tag{43}
$$

For each of the same three roots, put
$$
v_i=\frac{d-2z_i}{d}.
\tag{44}
$$
They are pairwise distinct. All $v_i$ are nonzero by (20), and all $v_i-1$ are nonzero by (13). The common cubic is
$$
K_0v(v-1)(v+2x)+8x\,[x-(x-1)v]=0.
\tag{45}
$$
The actual neighbor recovery (31), or equivalently (26)--(28) and (41), reduces on these roots to
$$
\frac{r_i}{F}=-K_0+\frac{4x}{v_i}.
\tag{46}
$$
For an explicit ordinary source, (26)--(27) and $2d+c\rho_2=0$ give
$$
\rho_2=-\frac{2d}{c},\qquad
\rho_1=\frac{d(a+c)}{c},\qquad
\rho_0=\frac{d(d^2-4b)}{2c}.
$$
With these coefficients, direct multiplication gives
$$
(d-2Z)\,[R(Z)+d^2]-4c
=\frac{4d}{c}p(Z)+\frac12(d\mathcal B-8c).
$$
This proves (46) from the same original equations and the already nonzero $d-2z_i$.
The actual row sums are
$$
\frac{h_i}{F}
=4x-2(x-1)v_i-\frac{2x}{v_i}.
\tag{47}
$$
Every denominator in (42), (44), (46), and (47) has been paid above. In particular, no neighbor edge $r_i$ has been inverted.

For completeness, the full third derivative (37) remains explicit. Put
$s=-K_0+4(x-1)$ and $R_i=r_i/F$. Ordinary divisions of (45) by $v,v^2,v^3$ give
$$
\sigma(R)=s,\qquad
\sigma(R^2)=s^2-4K_0,\qquad
\sigma(R^3)=s^3-8K_0(s+1).
$$
The ordinary third moment
$\Lambda(\mathcal L^3)=a_\star^3-\frac32a_\star\tau(r^2)+\frac12\tau(r^3)$
therefore gives
$$
\Lambda(\mathcal L^3)=\frac{F^3K_0(K_0-4x)}2.
$$
Thus the original equation (37) is
$$
\boxed{g^3=\frac{F^3K_0(4x-K_0)}2
=2F^2K_0F_{\rm all}.}
\tag{48}
$$
It preserves the original nonzero $g$ and, in particular, pays $4x-K_0$ and $F_{\rm all}$. The later polynomial contradiction does not need to divide by either of them.

## 7. The three actual peripheral third derivatives

Set
$$
y=\frac{8x}{K_0}\ne0.
\tag{49}
$$
The common cubic (45) becomes the monic polynomial
$$
q(v)=v^3+(2x-1)v^2-[2x+(x-1)y]v+xy.
\tag{50}
$$
It has the same three distinct roots $v_i$. In particular,
$$
\sigma_i=s_i=\frac{y}{(1-v_i)q'(v_i)}.
\tag{51}
$$
This follows from $\sigma(1)=\sigma(v)=\sigma(v^2)=1$ and ordinary Lagrange interpolation at $v=1$.

Fix $i$ and let $j,k$ be the other indices. Define the actual two-node moments
$$
Q_i=\Lambda((G_{ij}X_j+G_{ik}X_k)^2),\quad
C_i=\Lambda((G_{ij}X_j+G_{ik}X_k)^3).
$$
The unchanged independent third-moment derivative at $B_i$ is
$$
\mathcal C_i=C_i+\frac32r_iQ_i=0.
\tag{52}
$$
The extra term is the contribution of the first moment $1/2$ at $A_\star$; its second and third moments are zero. This is the same original derivative used in the previous head theorem.

The two-atom moment recurrence, with $L_i=G_{ij}+G_{ik}$, gives
$$
C_i=(h_i-L_i)Q_i-\frac{s_i}{2}G_{ij}G_{ik}h_i.
\tag{53}
$$
The exact quantities at the same root $v=v_i$ are
$$
\frac{Q_i}{F^2}=K_0v^2-8x,
\tag{54}
$$
$$
\frac{L_i}{F}
=-(K_0+4x-4)v+24x-\frac{4x(1-2x)}v,
\tag{55}
$$
$$
\frac{s_iG_{ij}G_{ik}}{2F^2}
=\frac{8x\,q'(v)}{v(v-1)}.
\tag{56}
$$
For (54), the pre-specialization identity is
$Q_i/F^2=(d-2z_i)^2-\mathcal B$.
For (55)--(56), use
$$
\frac{G_{ij}}F=\frac{K_0}{2x}(v_i-v_j)^2v_k,
\qquad
v_1v_2v_3=-xy,
$$
together with (50)--(51). These calculations use all three roots; no original index is selected or discarded.

Consequently (52), divided by $F^3$, is precisely
$$
C(v)(K_0v^2-8x)-J(v)H(v)=0,
\tag{57}
$$
where
$$
H(v)=4x-2(x-1)v-\frac{2x}v,
$$
$$
C(v)=(K_0+2x-2)v-\frac{3K_0}{2}-20x
-\frac{8x(x-1)}v,
\qquad
J(v)=\frac{8xq'(v)}{v(v-1)}.
\tag{58}
$$

Multiplying (57) by the already nonzero factor
$4xv^2(v-1)/K_0^2$, and using $y=8x/K_0$, gives the following single polynomial evaluated at each of the three roots:
$$
\begin{split}
T(v)={}&v(v-1)\bigl[(4x+(x-1)y)v^2
-2x(3+5y)v-4x(x-1)y\bigr](v^2-y)\\
&+y^2q'(v)\bigl[(x-1)v^2-2xv+x\bigr].
\end{split}
\tag{59}
$$
Thus
$$
T(v_i)=\frac{4xv_i^2(v_i-1)}{K_0^2}\frac{\mathcal C_i}{F^3}=0
\quad(i=1,2,3).
\tag{60}
$$
The entire necessity in (59)--(60) comes from the original derivatives (52), not from differentiating the auxiliary cubic.

## 8. Full ordinary division by the same cubic

Because the three roots of $q$ are distinct, (60) implies that the complete remainder of $T$ modulo $q$ is zero. Here is an explicit ordinary division certificate.

Define
$$
\begin{aligned}
P_0={}&8x^3(4x+3)
+2x(4x^3+20x^2-5x-5)y\\
&+(4x^3+2x^2-11x+1)y^2,\\
P_1={}&4x^2(4x^2+3x+1)
+2x(2x^3+8x^2-2x-3)y\\
&+(x-1)^2(x+1)y^2,\\
P_2={}&8x^3(4x+3)
+(24x^4+36x^3-10x^2-8x)y\\
&+(4x^4+16x^3-16x^2-6x+1)y^2
+x(x-1)^2y^3.
\end{aligned}
\tag{61}
$$
Put
$$
\begin{aligned}
A_0&=4x+(x-1)y,\\
U_0&=4x+3+(x+4)y,\\
V_0&=4x^2(4x+3)+4x(x^2+4x-1)y+(x^2-1)y^2,\\
W_0&=-8x^3(4x+3)
+(-8x^4-40x^3+10x^2+8x)y\\
&\hspace{7mm}+(-4x^3-2x^2+10x)y^2,\\
B_0&=2x+(x-1)y.
\end{aligned}
$$
Then the ordinary polynomial identity is
$$
\begin{split}
T(v)={}&q(v)\,[A_0v^3-2xU_0v^2+V_0v+W_0]\\
&+[P_2+(2x-1)P_0]v^2
+[-yP_1-B_0P_0]v+xyP_0.
\end{split}
\tag{62}
$$
No new leading coefficient is inverted in (62). Since $x,y$ are nonzero, its three remainder coefficients vanish if and only if
$$
P_0=P_1=P_2=0.
\tag{63}
$$

## 9. Elimination of $y$ without inverting its new linear head

There are two small exact combinations:
$$
P_2-P_0=xy\,D,
\tag{64}
$$
where
$$
D=(x-1)^2y^2+(4x^3+12x^2-18x+5)y
+2(8x^3-2x^2+1),
\tag{65}
$$
and
$$
P_1-(x+1)D=L,
$$
$$
L=(2x^2+7x-5)y+2(4x^2-x-1).
\tag{66}
$$
Hence $P_0=D=L=0$ are necessary.

Write
$$
A_\ell=2x^2+7x-5,\qquad B_\ell=2(4x^2-x-1),\qquad
L=A_\ell y+B_\ell,
$$
and let $d_2,d_1,d_0$ be the three coefficients of $D$ in (65), in descending powers of $y$. Similarly write $P_0=p_2y^2+p_1y+p_0$ using (61).

The two ordinary identities
$$
A_\ell^2D-
\bigl[d_2(A_\ell y-B_\ell)+A_\ell d_1\bigr]L
=4E_6(x),
\tag{67}
$$
$$
A_\ell^2P_0-
\bigl[p_2(A_\ell y-B_\ell)+A_\ell p_1\bigr]L
=4F_7(x)
\tag{68}
$$
give
$$
E_6=24x^6+22x^5+110x^4-132x^3+4x^2+15x+1,
\tag{69}
$$
$$
F_7=48x^7+36x^6+152x^5-117x^4-28x^3-12x^2+16x+1.
\tag{70}
$$
In particular,
$$
E_6(x)=F_7(x)=0.
\tag{71}
$$

The factor $A_\ell$ has never been declared a unit. Equations (67)--(68) are ordinary positive-multiplier identities and retain its entire zero locus. No root of the common cubic or exceptional linear-head fiber has been dropped.

## 10. A complete small arithmetic certificate for impossibility over $\mathbb C$

Form the integer polynomial
$$
\begin{split}
G_5&=3F_7+(1-6x)E_6\\
&=-182x^5+551x^4-240x^3-122x^2+57x+4.
\end{split}
\tag{72}
$$
The leading coefficients $24$ and $-182$ of $E_6$ and $G_5$ are both nonzero modulo $5$, so their full degrees $6$ and $5$ are retained.

In $\mathbb F_5[x]$, normalize their reductions to
$$
e=4\overline{E_6}=x^6+3x^5+2x^3+x^2+4,
$$
$$
g=2\overline{G_5}=x^5+2x^4+x^2+4x+3.
$$
Define
$$
h=x^4+2x^3+2x^2+x+2,\qquad
j=x^3+4x+1,\qquad k=x^2+4x.
$$
The complete Euclidean chain is
$$
e=(x+1)g+3h,
\tag{73}
$$
$$
g=xh+3j,
\tag{74}
$$
$$
h=(x+2)j+3k,
\tag{75}
$$
$$
j=(x+1)k+1.
\tag{76}
$$
All four identities are direct ordinary polynomial identities in $\mathbb F_5[x]$. They prove that the reductions of $E_6,G_5$ are coprime.

Because both degrees are preserved, the integer Sylvester resultant of $E_6,G_5$ is nonzero modulo $5$, hence is a nonzero integer. Therefore $E_6,G_5$ are coprime over $\mathbb Q$ and have no common complex root. Equation (72) gives the same conclusion for the simultaneous equations $E_6=F_7=0$. This contradicts (71).

This arithmetic step proves an exact characteristic-zero univariate incompatibility. It does not infer characteristic-zero physical emptiness from an unrelated modular fiber, and it does not use a computational resultant or a rerun.

## 11. Complete coverage and resulting graph restriction

Every possible original zero-leaf solution falls into one of the following exhausted cases:

1. $F=0$, excluded by the peripheral square-mean theorem.
2. $F\ne0$ and $\mathsf N=0$, excluded by the original singular-line theorem.
3. $F\ne0$ and $\mathsf N\ne0$, covered by (12)--(76), with both isotropic directions retained and an ordinary contradiction.

The auxiliary divisions used only fixed nonzero constants and quantities explicitly proved nonzero from the original model: $F$, the weights and their half-weight complements, the distinct auxiliary coordinates and their differences, $c$, $\mathcal B$, $\mathcal J$, $d$, $x$, $K_0$, and $v_i(v_i-1)$. The final elimination does not divide by $A_\ell$.

The ordinary node derivatives were taken in the complete original moment variables before any specialization. The complete original means were retained throughout. All original second-gradient and highest polynomial equations remain necessary in the underlying branch; they are not replaced by node evaluations as a sufficient test. A contradiction in the displayed necessary original subset already excludes a full solution.

Thus the isolated zero singleton has no unique Gram neighbor. Together with the already proved connectedness and exclusion of active leaves, every vertex of the original five-point Gram graph in this remaining essential-four branch has degree at least two.

The cases with two, three, or four active neighbors of the zero singleton, and all their original physical constraints, remain open unless separately excluded. No conclusion about the entire essential-four branch or the full invariant-subspace problem is asserted here.
