# R1082：137的两个奇Gaussian四次扭曲均有有理秩至多一

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

四字符固定有限族中，2¹和2³两支不能提供rank≥2对象。以下真实二同源下降完整排除137平方类，不依赖Sha有限或数值秩。

Put $D=137$ and, for $e=1,3$, take
$$
 X_e:y^2=x^3-2^eD^2x .
$$
These are the two odd exponents among the four quartic twists obtained by multiplying the coefficient of $x$ of $E_{137}$ by $2^e$, $e=0,1,2,3$. Neither $X_1$ nor $X_3$ can supply a rational rank-two member of that four-character package.

Write $C_B:y^2=x^3+Bx$, $B=-2^eD^2$, let $\phi:C_B\longrightarrow C_{-4B}$ be the degree-two isogeny of kernel $\{O,(0,0)\}$, and let $\widehat\phi$ be its dual. The elementary descent homomorphism $\alpha_B:C_B(\mathbf Q)\longrightarrow\mathbf Q^\times/\mathbf Q^{\times2}$ is the square class of $x$ off $O,(0,0)$, with values $1,B$ at those two points. Its kernel is $\widehat\phi C_{-4B}(\mathbf Q)$; on $C_{-4B}$ the corresponding kernel is $\phi C_B(\mathbf Q)$. These statements follow from the usual quotient with first coordinate $y^2/x^2$ and the dual's scaling by the square $1/4$: to lift a point with square first coordinate one solves the quadratic in the first coordinate of its preimage, whose discriminant is a square by the target equation. The exceptional points give the same criterion by the rational two-torsion formula.

Here $-B=2^eD^2$ is nonsquare, so $C_B(\mathbf Q)[2]=\{O,(0,0)\}$. In particular $\phi C_B(\mathbf Q)\cap\ker\widehat\phi=\phi(C_B(\mathbf Q)[2])=\{O\}$. Since $\widehat\phi\phi=[2]$, the product of the two finite indices is
$$
 |\alpha_B(C_B(\mathbf Q))|\ |\alpha_{-4B}(C_{-4B}(\mathbf Q))|
 =2[C_B(\mathbf Q):2C_B(\mathbf Q)]
 =4\cdot2^{\operatorname{rank}X_e(\mathbf Q)}.                 \tag{1}
$$

The squarefree integer representative $d$ of any descent class divides the coefficient $B$ up to sign. Indeed an odd valuation of $x$ at a prime away from $B$ is incompatible with $y^2=x(x^2+B)$, on either side of valuation zero. If $x=d(U/V)^2$ with coprime integers $U,V$, the equation gives
$$
 W^2=dU^4+(B/d)V^4
$$
for an integer $W$; the exceptional descent values $1,B$ have the same prime support. The identical test applies with $B$ replaced by $-4B$.

Suppose $D\mid d$ and write $d=d_0D$, with $d_0\in\{\pm1,\pm2\}$. For the negative coefficient curve, reduction of $W^2=D(d_0U^4-2^eV^4/d_0)$ implies $D\mid W$ and
$$
 (U/V)^4=2^e/d_0^2\quad\text{in }\mathbf F_{137}^\times .
$$
Neither $U$ nor $V$ can vanish modulo $D$, since either would force the other to vanish. For the positive coefficient dual curve, the same argument requires $-2^{e+2}/d_0^2$ to be a fourth power in that field. Now $-1$ is a fourth power since $8\mid136$, whereas
$$
 2^7\equiv-9,\qquad 2^{17}\equiv8\cdot81\equiv-37,\qquad
 2^{34}\equiv1369\equiv-1\pmod{137}.
$$
A fourth power has $34$th power one. The exponents of $2$ in both required classes stay odd after division by $d_0^2$, so neither class is a fourth power. This excludes every descent class containing $D$ on both curves.

The negative coefficient curve has at most the four remaining classes $1,-1,2,-2$. On the positive coefficient curve $x(x^2-4B)\ge0$ forces $x\ge0$, and its exceptional two-torsion descent value $-4B$ is positive too. Thus this curve has at most the two classes $1,2$. Formula (1) gives $2^{\operatorname{rank}X_e(\mathbf Q)}\le2$ for both $e$. The argument gives an upper bound without assuming finiteness of any Tate–Shafarevich group.