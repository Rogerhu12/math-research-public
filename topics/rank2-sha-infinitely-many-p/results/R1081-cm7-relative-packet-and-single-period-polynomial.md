# R1081：相对全包与唯一有符号周期多项式

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**只登记本条已核清结论；主目标未完成。** 完整辅助包与旧底包具有相同AJ和同一Weil primitive，不能作新非零；真实商由Lπ(divU)给出，并保全部T/S/a标签化成单个monic λ-period多项式值。此完整有符号值非幂仍缺。

[实际有限射线源](R1081-cm7-finite-ray-determinant-and-two-first-derivatives.md)、[真垂直一位和局部p²判据](R1081-cm7-vertical-digit-and-second-horizontal-finite-field.md)。

Use the notation of (U1)–(W4) for $B=X_0(49)^{(5)}$, $E=B^{(2)}$, $\epsilon=\epsilon_B$, $\theta=\chi_8\circ N$. All values of functions are in multiplicative tensors unless ordinary multiplicative notation is used. The function $U$ has divisor $D_U=\sum_{T,S}\epsilon(T)\theta(S)[T+S]$ on the physical curve $B$. The sum runs over the entire primitive odd conductor and both odd $8$ coordinates. Let $p=\pi\beta>5$ be an allowed research prime and fix an original split auxiliary $\lambda$ of rational prime norm $q$ with $p\parallel q-1$. Write $m=(q-1)/p$, $H'=\ker\ell\subset\mathbf F_q^\times$, and fix $gH'$ as auxiliary generator. Representatives $r_a$ of $\omega(a)^{-1}\bmod p^2$ may be chosen in opposite integral pairs. Their total is exactly zero and $\sum_a ar_a=p-1\bmod p$. All finite-field conclusions below are at precision at most $p^2$.

Choose a rational prime $l$ with $l=-1\bmod 8N\mathfrak f_B$, $v_p(l+1)=1$ and $-l\bmod q$ equal to the order-$p$ element in $gH'$. The congruences concern coprime moduli and Dirichlet supplies such good primes. Since $l=-1\bmod 7$ it is inert in $K$, and good CM reduction has trace zero, so $F^2=[-l]$ for the $l$-Frobenius. The base $k=\mathbf F_{l^2}$ contains all the required physical tame and two first $p$-axes, and $k'=\mathbf F_{l^{2p}}$ contains $B[\lambda]$ and $B[\bar\lambda]$. The first auxiliary step is $k'/k$. The $p$-primary parts of the two multiplicative groups have orders $p$ and $p^2$. Although $k$ need not split the $\pi^2$-frame, under the bad usual hypothesis the intrinsically defined bottom root $t=Y_0/p$ is already divisible by $p^2$ over the first frame. Thus the argument of (W3) applies after reducing $t$, without using the optional $\pi^2$ formula for its computation. It gives $v_{(p)}=1$.

Take $A\in B[\pi]$ and $C\in B[\lambda]$ primitive. All divisors in the next formulas are defined over $k'$. Put
$$
D_\pi=\sum_{a\ne0}r_a[\beta a A],\qquad W_\pi=\sum_{h\in H'}t_{\beta h C}D_\pi,\qquad \iota=F^p.
$$
Here translation of a divisor moves its points forward. On $k'$ the map $\iota$ acts by $l^p$, which is $-1\bmod p^2$. Put $D_\beta=\iota D_\pi$, $W_\beta=\iota W_\pi$. The two packets have disjoint support, since $q$ is split and their nonzero $q$-components belong to different axes. The bottom divisors are disjoint as well. Their actual Abel–Jacobi classes are
$$
\operatorname{AJ}(W_\pi)=m(p-1)\beta A=\operatorname{AJ}(mD_\pi),\qquad
\operatorname{AJ}(W_\beta)=\iota\,\operatorname{AJ}(W_\pi)=\operatorname{AJ}(mD_\beta).
$$
They form a basis of $B[p]$. Indeed $F$ interchanges the axes and $m$ and the $\pi$-component of $\beta$ are units. Let $f_\pi$ have divisor $pW_\pi$ and value one at $O$, and $f_\beta=\iota f_\pi$. With the quotient convention for the Weil pairing, the single value $z=f_\pi(W_\beta)$ satisfies
$$
z/\iota z=e_p(\operatorname{AJ}W_\pi,\operatorname{AJ}W_\beta)=:\zeta,\qquad z_{(p)}=\zeta^{1/2}.
$$
The equality uses $\iota^2=1$ on $k'$. Applying exactly the same construction to $mD_\pi,mD_\beta$ gives precisely the same single-value $p$-primary part, since the actual Abel–Jacobi classes are equal. Thus the quotient of the two single values has trivial $p$-part, including when the whole $\lambda$-packet has nonzero $p$-part. This prevents the primitive Weil factor of the pair from detecting the part of $v$ which is new at $\lambda$.

The new part has an exact formula that does not divide a group of units by $p$. Let $L_\pi$ be the normalized function of divisor $W_\pi-mD_\pi$. It exists over $k'$ by the degree and Abel–Jacobi equalities. The packets are disjoint from the support of $U$. Put $Y_0=U(D_\pi)$ and $v=U(W_\pi)$ in multiplicative notation. Ordinary Weil reciprocity gives
$$
v/Y_0^m=L_\pi(D_U).
$$
In the bad case $(Y_0)_{(p)}=1$, so the actual residue in (W4) is exactly the right side.

There is also a formula by a single monic polynomial over $k'$. Define
$$
D_0(X)=\prod_{h\in H'/\{\pm1\}}\bigl(X-x(\beta h C)\bigr).
$$
The function $\prod_{a}D_0(x(P-\beta aA))^{r_a}$ has divisor $W_\pi-mD_\pi$, since the pole of each factor has order $m$. Normalizing at $O$ only changes a scalar and $D_U$ has degree zero. Therefore
$$
L_\pi(D_U)=
\prod_{(T,S,a)/\{\pm1\}}
D_0\bigl(x(T+S-\beta aA)\bigr)^{\,2\epsilon(T)\theta(S)r_a}.
$$
The quotient is simultaneous negation of the three labels. There are no fixed orbits, and the product of the signs of $\epsilon$ and $r$ under negation is positive. None of the factors vanishes or has a pole: its argument retains the nonzero primitive tame components and $\beta h C$ has exact $\lambda$-order. Replacing $C$ by $g^i C$ gives the conjugate period polynomials; their product is the complete monic $\lambda$-division polynomial. A proof of nontriviality of the displayed, signed *single-period* value is still needed. Taking the product of all the conjugates instead applies the old Euler norm and loses the desired relative residue.
