# R1326 — 原六个 Heegner 分支在惰素七十一的精确校准

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-original-six-physical-heegner-branches-at-the-single-inert-prime-seventy-one.md)。以下保留全部证明正文。

# The original six physical branches at the single inert prime 71

We compute the coefficient of degree $72$ in the centered logarithm of the actual six-term differential of the descending three-test, in the common Picard–Fuchs coordinate $\tau=B(t)/A(t)$ with $\tau'(0)=1$. Take the unaveraged six coefficients of the [six-branch identity](R1323-one-descending-three-isogeny-and-the-complete-six-physical-two-neighbors.md) and the common ordered division frame specified below. Then
$$
 h_{\rm six,72}=2343=71\cdot33\pmod {71^2},\qquad
 \lambda_{71}=62\pmod {71},\qquad
 -h_{\rm six,72}/(71\lambda_{71})=51\pmod {71}.                 \tag{1}
$$
All three values refer to that precise normalization. The projector at two divides the displayed differential by $6$. Changing the common chosen radical branch multiplies it by a sixth root of unity. Neither affects its valuation at $71$. A different fixed normalization of the global modular map has its own comparison scalar. The [complete first-shell comparison](R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md) uses a sufficiently large study prime and its specified integral maps. We do not infer that an unspecified global comparison scalar is a $71$-unit. Formula (1) tests the original six terms together at one prime. Finiteness of the entire usual group on $E_{24}$ for infinitely many primes remains open.

## The marked local curve

Use
$$
 R=(\mathbf Z/5041)[\omega]/(\omega^2+\omega+1)[t]/(t^{73}),\qquad
 E_t:\ y^2=x^3+tx+1.
$$
The residue field at $(71,t)$ is $\mathbf F_{71^2}$. All pairs $(a,b)$ of **coefficients** below denote $a+b\omega$. Choose the two **residue points** of $E_0$ by
$$
 \overline P=(3\omega,40+9\omega),\qquad
 \overline Q=(\omega\,x(\overline P),y(\overline P)).
$$
The automorphism $(x,y)\mapsto(\omega x,y)$ acts on the invariant differential by $\omega$. It identifies the positive CM generator used in the original ordered frame. As $71\equiv 2\bmod3$, $x\mapsto x^3$ is bijective on $\mathbf F_{71}$. Counting points gives $a_{71}=0$, so the square of Frobenius is $[-71]$ and the full $72$-division is rational over $\mathbf F_{71^2}$. The finite group law gives $[36]\overline P\ne O$ and $[24]\overline P$ has nonzero abscissa. The first test gives a generator as a module at the inert prime $2$ by reducing the free rank-one $\mathcal O_K/8$ module modulo $2$. The second tests a generator at $3$: $[24]\overline P$ is a nonzero three-division point outside the kernel of $1-\omega$, whose finite nonzero points have $x=0$. Thus $(\overline Q,\overline P)$ is an ordered $\mathbf Z/72$-basis. All CM-module generators with this embedding differ by a unit of $\mathcal O_K/72$. Such a change is a translation by the same old torus element for all six terms. After the complete physical toric projector it contributes the corresponding root-of-unity factor.

Étaleness of $E_t[72]$ gives unique lifts $Q,P$ of these residue points to $E_t[72](../notes/R)$. The abscissas are found by lifting their simple roots of $\psi_{72}(x)/(2y)$. The scripts evaluate the ordinary division-polynomial recurrence with every even-index polynomial divided by $2y$. At $t=0$, the difference of the polynomial at $x+71$ and at $x$, divided by $71$ modulo $71$, is its derivative. This gives the lift modulo $5041$. After a lift through $t^k$, the forward difference at $x+t^k$, divided by $t^k$, gives the derivative through the next $\min(k,73-k)$ terms. A Newton update therefore doubles precision to $\min(2k,73)$. Hensel lifting the square root of $x^3+tx+1$ from its indicated residue ordinate fixes each sign. In particular the second point is lifted independently in the varying family. Only on the central special fiber was $\overline Q$ defined by the cubic automorphism.

## The six cyclic quotients and their common roots

For each ordered entry in the table use $A=aQ+bP$, $D=dP$ as point labels, and $H=\langle6A,6D\rangle\subset E_t[72]$. Each $H$ has order $12$. The coefficients in the second column are those of the original Hecke and torus computation. The geometry of the quotient includes the derivative of the map, so no separate factor $a/d$ multiplies that column in this algebraic calculation.

| $(a,b,d)$ | coefficient | $j(E_0/H)\bmod 5041$ |
|---|---:|---:|
| $(12,0,1)$ | $1$ | $4868$ |
| $(3,3,4)$ | $-1$ | $1603+568\omega$ |
| $(3,0,4)$ | $-1$ | $1035+4473\omega$ |
| $(6,1,2)$ | $\omega^2$ | $1728$ |
| $(3,1,4)$ | $\omega$ | $2249+3479\omega$ |
| $(3,2,4)$ | $\omega^2$ | $3811+1562\omega$ |

In the differential-preserving Vélu quotient write $a',b'$ for its short Weierstrass coefficients. The exact formulas used are
$$
 a'=t-5\sum_{h\in H-\{O\}}(3x_h^2+t),\qquad
 b'=1-7\sum_{h\in H-\{O\}}(5x_h^3+3tx_h+2).
$$
The marked image abscissa of $S$ is $x(S)+\sum_{h\ne O}(x(S+h)-x(h))$. All marked sums used below avoid the poles. For the ordered two-lines take the image abscissas $e_1,e_2,e_3$ of $3D,3A,3(A+D)$. For the three-lines take the image abscissas $x_1,\ldots,x_4$ of $2D,2A,2(A+D),2(A-D)$. With $\Delta'=-16(4a'^3+27b'^2)$ these give
$$
 D_2=4(e_1-e_2)(e_2-e_3)(e_3-e_1),\quad
 D_3=2a'-3(x_1x_2+x_3x_4),\quad D_2^2=D_3^3=\Delta'.
$$
The same lists of slopes apply to all six tables of torsion. Set $X=-48a'/D_3$ and $Y=-864b'/D_2$. Each branch satisfies $Y^2=X^3-1728$ in $R$ and $j=X^3$. If $Y$ is a unit its differential is $g_i(t)\,dt=-3\,dX/Y$. If $Y$ is a nonunit use $-2\,dY/X^2$, equal on the overlap by differentiating the curve equation. The fourth branch in the table actually needs this second chart. Both implementations verify the discriminant identities and the marked target equation in the whole truncated ring. A representative polynomial known through $t^{72}$ has a uniquely specified derivative through $t^{71}$, which is the precision used here.

## Recovering the Picard–Fuchs coefficient

Write $G(t)=\sum_i c_i g_i(t)$ with the six table coefficients. The horizontal coordinate is $\tau=B/A$, where $A=1+O(t^3)$, $B=t+O(t^4)$ are the original [Picard–Fuchs solutions](R1299-the-uniform-picard-fuchs-jet-lattice-of-the-two-original-heegner-maps.md). On each of the two nonzero progressions their exact rational coefficients satisfy
$$
 f_{i+3}=-\frac{(4i+1)(4i+7)}{108(i+3)(i+2)}\, f_i.
$$
Through degree $71$ of $A$ and $B_1=B/t$ only exponents $0,3,\ldots,69$ occur, and these rational coefficients are $71$-integral. For a centered primitive $\ell'(t)=G(t)$, formal Lagrange inversion yields
$$
 72[\tau^{72}]\ell(t(\tau))=[t^{71}]G(t)\,(A/B_1)^{72}.          \tag{2}
$$
The product on the right in $R$ gives the first number in (1) after division by $72$. One further rational step of the $A$ recurrence gives $71[t^{72}]A\equiv62\bmod71$. Consequently the normalized residue in (1) is $-33/62=51\bmod71$.

## Reproducing the finite calculation

Run either [check_six_heegner_p71.py](../scripts/check_six_heegner_p71.py) with Python and NumPy or [check_six_heegner_p71.js](../scripts/check_six_heegner_p71.js) with Node. Both implement the above operations independently in the same normalization and assert the six recorded centers and the final value $(2343,0)$. In Python, input coefficient representatives are at most $5040$ after each polynomial operation. The unreduced length-$73$ convolution for $(a+b)(a'+b')$ has maximum $73(2\cdot5040)^2<2^{34}$, hence fits signed 64-bit arithmetic. The JavaScript calculation uses exact safe integers below $2^{53}$ by accumulating fewer than $3\cdot73\cdot5040^2$ in absolute value in any convolution entry before reduction. The two runs test arithmetic implementation and phase consistency; neither is a second, independent proof of the global toric comparison.
