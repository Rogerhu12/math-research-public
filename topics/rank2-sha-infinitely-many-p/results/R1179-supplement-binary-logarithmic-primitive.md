# R1179 companion proof — A logarithmic primitive for the original binary section on the critical covering

Use the actual degree-$34$ original section $S$ and comparison $H_3$ on $E_{17}$ in [R307](../results/R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md). Write $[z^m]F$ for the ordinary Taylor coefficient, before multiplication by $m!$. There is an absolute constant $C$ such that
$$
 v_2([z^m]S)\ \ge\ v_2(m)+s_2(m)/2-C
 \qquad(m>0).                                                  \tag{1}
$$
In particular at $m=6\cdot4^a$ the original ratio satisfies
$$
 v_2\!\left(h_m(S)/h_m(H_3)\right)\ge 2a-C' .
$$
The binary first-digit calculation gives $v_2([z^{6\cdot4^a}]H_3)=1$, since the only selected bits are an odd position followed by the next even position. Thus that same reference admits no bounded-coefficient primitive for $H_3-H_3(0)$ with the differential $dz/z$.

Work over a sufficiently large finite extension of $\mathbf Q_2$. A strictly overconvergent function below is a power series analytic on some closed disk of radius greater than one. The binary construction of [R1159](../results/R1159-exact-binary-and-ternary-physical-minors-and-common-content.md), or the common-algebraic-branch note, writes the actual source in the following form:
$$
 z=x+\ell x^4,\qquad
 S(z)=d(x)Y,\qquad Y^2=1+C_0 x^3,\qquad v_2(C_0)=2,\qquad v_2(\ell)=0.
                                                               \tag{2}
$$
Here $x$ is a local variable, distinct from the Weierstrass coordinate $x_E$, $d$ is strictly overconvergent, and the local branches have $x(0)=0,Y(0)=1$. For clarity the construction uses $r=\sqrt{17}\in\mathbf Z_2^\times$, $u=-x_E/(y_E+r)$ and the overconvergent map $z(u)$ with $z'(u)=(1+8ru^3)^{-1/2}$ and reduction $u+u^4$. The derivative is one in the residue field. Hensel's iteration solves $z(u(x))=x+\ell x^4$ with $u$ strictly overconvergent and congruent to $x$ on the closed disk, provided the lift $\ell$ has the required reduction. The contraction continues on a slightly greater disk by the strict error at radius one and the unit derivative. The ordinary polynomial factor of $S$ is the physical $u^{34}P_S(x_E)$; this is regular in $u$. In $u$ the sigma factor is $\exp(-34r u^3)$ times a strictly overconvergent unit, by R1159 (4) and its quantitative bounds. Replacing $u^3$ by $x^3$ in this critical exponential changes it by a strictly overconvergent unit, since $u-x$ is strictly small. With $d_0=-34r$ and $C_0=2d_0$, the series $d_0x^3-\tfrac12\log(1+C_0x^3)$ has all remaining coefficients of valuation greater than one on a slightly larger disk. Its exponential and its inverse are strictly overconvergent. This proves (2), including the description of $d$ as the strictly overconvergent unit factors times the entire physical Weierstrass polynomial factor.

The three nonzero physical points of order two satisfy $y_E=0,\ x_E^3=-17$, and hence $u^3=1/r$. All have $z(u)=0$. Indeed choose $a^3=2r$ and make the good reduction change $x_E=a^2X,\ y_E=a^3Y_g+r$, so $Y_g^2+Y_g=X^3$. The good formal parameter $-X/(Y_g+1)=au$ is in the open good formal disk whenever $|u|\le1$. Its formal logarithm divided by $a$ is precisely $z(u)$ by the invariant differential and linear terms, and it kills these torsion points. Conversely the four zeros including $u=0$ are all the zeros of $z(u)$ on the closed disk. Its reduction is $u+u^4$ with four distinct roots, each of which has a unique Hensel lift. The near-identity map $u(x)$ sends the four zeros of $x+\ell x^4$ to these four points. The polynomial factor of the original $S$ vanishes at $u=0$ by its order six and at the other three by the exact factor $x_E^3+17$ of $P_4$. Thus it vanishes at all the indicated $x$, and this remains true on both $Y$-sheets of (2). The reference has nonzero value at the three nonzero axes: its R307 polynomial gives $P_3(-17)=-6561\cdot17^5$.

The construction is equivariant for $\mu_3$, with $x\mapsto\omega x$ and $Y$ unchanged. Since $S$ has only sixth weights, write $d(x)=d_1(x^3)$ with $d_1$ strictly overconvergent. Set
$$
 v=(Y-1)/2,\qquad T=x^3=4(v^2+v)/C_0,\qquad W=z^3=T(1+\ell T)^3.
$$
Both $T,W$ are integral polynomials in $v$ and $W'(0)$ is a unit. In particular the inverse $v(W)$ of the branch at zero is an integral formal power series. The numerator $A(v)=d_1(T(v))(1+2v)$ is strictly overconvergent, since $T$ has norm one on the closed disk and the radius can be enlarged slightly. Every zero of $W$ is in the closed disk. At each zero the preceding vanishing gives $A(v)=0$. Thus the rational logarithmic derivative $W'/W$, which has at most simple poles even at multiple zeros of $W$, is multiplied by a function vanishing there. The product $A(v) W'(v)/W(v)$ is strictly overconvergent. This last statement follows also by dividing a convergent power series on a slightly larger disk by its finitely many linear factors there. Termwise integration produces a strictly overconvergent primitive $B(v)$ with
$$
 dB=A(v)\,dW/W .
$$
Division by positive integers costs at most the logarithm of the degree, which leaves some radius greater than one. Under the involution $\iota(v)=-1-v$, $T$ and $W$ are unchanged while $A$ changes sign. Replacing $B$ by $(B-B\circ\iota)/2$ preserves its derivative and makes it anti-invariant.

The anti-invariant $B$ has the form $(1+2v)b(T)$ with $b$ strictly overconvergent. Here is an explicit convergence argument. In view of $v^2+v=C_0T/4$, express $v^k=a_k(T)+v b_k(T)$ by repeated division by that monic quadratic. Both polynomials have integral coefficients and degree at most $k$. Therefore substitution in the strictly overconvergent series $B=\sum B_k v^k$ gives $B=b_0(T)+v b_1(T)$ with both entries strictly overconvergent, since $v_2(B_k)\ge ck-O(1)$ for some $c>0$. The anti-invariance condition gives $b_1=2b_0$, proving the assertion.

Finally $B(v(z))=Y b(x^3)$ belongs up to a constant scalar to the binary digit algebra of R1159, whose weights are $s_2(m)/2$. Indeed the overconvergent $b(x^3)$ belongs after scalar multiplication by the linear coefficient-valuation growth and the logarithmic digit sum. The coefficient of $x^{3j}$ in the binomial $Y$ has valuation $s_2(j)\ge s_2(3j)/2$. The substitution $z=x+\ell x^4$ and its inverse preserve that algebra. To see this directly, for a power $z^n$ the term with index $k$ has degree $n-k+4k$; its digit sum is at most $s_2(n-k)+s_2(k)$. Kummer's formula gives $v_2\binom nk=s_2(n-k)+s_2(k)-s_2(n)$, enough to preserve the half-digit bound. The triangular transformation has diagonal one in the normalized monomials in each finite degree, proving the inverse assertion. Thus $v_2([z^m]B(v(z)))\ge s_2(m)/2-C_0'$ for one fixed constant. As $dW/W=3dz/z$, one has $m[z^m]B(v(z))=3[z^m]S$ for every positive $m$. This proves (1).

Equation (1) adds the full $v_2(m)$ to the known digit lower bound for the individual original coefficient. A bound for $v_2(h_m(S)/h_m(H_3))$ on an entire congruence class still requires comparison with the extra divisibility of the reference away from the specified two-bit indices.
