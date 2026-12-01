# Two independent rational points on the congruent-number curve of 219 and its fixed rank-one companion

**已证明。** $E_{219}:y^2=x^3-219^2x$ 有两个独立的有理点。在 $K=\mathbf Q(\sqrt{-23})$，$E_{73}$ 的完整最大整环 Heegner 迹点非挠。前一个结论有直接的二下降证明。后一个结论使用 $E_{73}$ 的非零中心值和 $E_{1679}$ 的非零中心导数。

## The four square classes

Write $E_d:y^2=x(x-d)(x+d)$. On $E_{219}$ take
$$
 P=(-144,-1980),\qquad Q=(8833/16,-762047/64).
$$
For $P$ the ordered factors $x,x-219,x+219$ are $-12^2,-3\cdot11^2,3\cdot5^2$. For $Q$ they are $73(11/4)^2,(73/4)^2,73(13/4)^2$. Their products give exactly the indicated squared ordinates. For the source of the two coordinates see the two rows for 219 in [T. Mishima's point table](https://www.asahi-net.or.jp/~kc2h-msm/ec/eca1/cong0.htm).

The usual complete two-descent map to $(\mathbf Q^\times/\mathbf Q^{\times2})^2$ uses the functions $x,x-219$. At each root of the cubic the vanishing factor is replaced by the product of the other two factors. Thus the four images in question are
$$
 \delta(P)=(-1,-3),\quad \delta(Q)=(73,1),\quad
 \delta((0,0))=(-1,-219),\quad\delta((219,0))=(219,2).
$$
In a relation among them, the parity of $v_3$ on the first coordinate first forces the last coefficient to vanish. The parity of $v_{73}$ on the first coordinate then forces the coefficient of $Q$ to vanish. The first-coordinate sign leaves only the possible product of the entries for $P$ and $(0,0)$. Its second coordinate has odd $73$-adic valuation. This proves independence of all four images. Both displayed torsion points together span $E_{219}[2]$. Their independence modulo doubling rules out rational points of order four, and odd-order torsion vanishes modulo doubling. The images of $P,Q$ are consequently independent modulo $2$ in the free Mordell–Weil quotient. In particular $P,Q$ are independent over $\mathbf Z$ and $\operatorname{rank}E_{219}(\mathbf Q)\ge2$.

## The fixed comparison point over discriminant $-23$

The character of $\mathbf Q(\sqrt{-23})$ takes value $+1$ at $2,3,73$. For $73$ this follows by reciprocity from $73\equiv4\bmod23$. The reduced form classes of discriminant $-23$ are represented by $(1,1,6)$ and $(2,\pm1,3)$. The Heegner hypothesis for $E_{73}$ of conductor $32\cdot73^2$ therefore holds, with class number three and unit group $\{\pm1\}$.

For the odd squarefree integer 73 count the representations by $2x^2+y^2+8z^2$ and $2x^2+y^2+32z^2$. In the binary form $2x^2+y^2$ the representation counts for $73,65,41,1$ are respectively $4,0,4,2$. For $73$ one has $(|x|,|y|)=(6,1)$, for $41$ one has $(4,3)$, and for $1$ one has $(0,1)$. Testing $0\le |x|\le5$ excludes $65$. The ternary counts are accordingly $16$ and $12$. Twice the latter minus the former is $8$. Tunnell's central-value formula gives $L(E_{73},1)\ne0$. [J. Tunnell, *A classical Diophantine problem and modular forms of weight 3/2*, pp. 325, 329](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)

The quadratic twist $E_{73}^{(-23)}$ is $E_{1679}$ with $1679=23\cdot73$ squarefree and $1679\equiv7\bmod8$. We use the published Heegner computation for this residue class. Elkies tested the discriminant-$-n$ point on $X_0(32)$ for every positive squarefree $n\equiv7\bmod8$ below $10^6$ and lists the 339 cases whose approximations were consistent with torsion. The list begins with $4199$, so $1679$ belongs to the cases where the point was detected to be nontorsion. Gross–Zagier for that point gives $L'(E_{1679},1)\ne0$. The caveat attached to very close approximations concerns membership within the table. We use the nonzero test outside it. The author's paper, §2 (printed p. 4), records approximation precision of order $10^{-25}$ and separation by at least $10^{-8}$ from the rational two-torsion points for the nonexceptional inputs. Section 3.1 (printed p. 5) identifies this actual point with the Gross–Zagier input for the $7\bmod8$ class. This uses that proved fixed-curve computation, without a new numerical execution here. [Elkies, full author paper](https://arxiv.org/pdf/math/0208056). [N. Elkies, original computation, explanation immediately before the table and its first row](https://people.math.harvard.edu/~elkies/cong_r3_7a.html)

The factorization $L(E_{73}/K,s)=L(E_{73},s)L(E_{1679},s)$ now has a simple zero at $1$. Fix a split level orientation at the primes of $32\cdot73^2$, and a nonconstant modular parametrization to $E_{73}$ sending $\infty$ to zero. The Gross–Zagier formula for the trivial class character gives positive canonical height to the sum of the three maximally ordered CM images with this orientation. The use of any finite-index modular quotient changes the height by a positive factor. The rational Mordell–Weil projection vanishes modulo torsion since $E_{73}$ has analytic rank zero, so the anti-invariant projection of the trace is nontorsion as well. This supplies a fixed integral comparison point after a fixed torsion multiplier. Its primitivity modulo any sufficiently large prime follows from finite generation. These facts make no assertion about the divisibility of a conductor-$q$ derivative of the quadratic twist $E_{219}$. [B. Gross and D. Zagier, *Heegner points and derivatives of $L$-series*, I, §6, (6.3)–(6.4)](https://doi.org/10.1007/BF01388809)
