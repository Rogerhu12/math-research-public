# R1082：原负七Heegner完整H_m轨的单p² Miller乘积

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**同一个原点的完整有限域Tate/Miller读出已证明；乘积无穷p非单位值未证明。** 全H_m陪集、所有实际斜线、真p² Kummer carry及闭点移动除子全保，未用球面或周期分母。

Use the classical split-conductor theorem of commit 98a500d7 for $E=389\mathrm{a}1$, $K=\mathbf Q(\sqrt{-7})$, and the modular parametrization $\phi:X_0(389)\longrightarrow E$. Fix its orientation $\mathfrak n\mid389$. Its CM point $x_0$ of conductor one maps exactly to $O$. Keep the large ordinary, nonanomalous research primes and the usual Selmer hypotheses of that theorem. All finite-field calculations below are identities in characteristic $r\ne p$.

## 1. The two finite fields and the actual toric divisor

Let $q$ be one of its regular split primes with $v_p(q-1)=1$, $m=(q-1)/p$, and $H_m\subset\mathbf F_q^\times$ the subgroup of order $m$. Fix the two split eigenspaces at $q$ on the CM elliptic curve $A$ underlying $x_0$, and their ordered bases. For each nonaxis slope $u$ let $x_u$ denote the actual point of $X_0(389)$ formed by quotienting $A$ by that line and transporting its given cyclic $389$ subgroup. Ring reciprocity identifies all $q-1$ slopes with the full descending orbit. Choosing the origin of this orbit specifies its $H_m$ coset. Write
$$
 P_q=\sum_{u\in H_m}\phi(x_u)\in E(L),\qquad
 L=K[q],\qquad \operatorname{Gal}(L/K)=\langle\sigma\rangle,\quad |\sigma|=p .
$$
The full induction from the ring field is included in this sum. Its further norm is $(a_q-2)\phi(x_0)=O$.

Choose a good rational prime $r\nmid 7\cdot389\cdot pq$ split in $K$ and a degree-one place $\mathfrak r$ such that the arithmetic Frobenius on $L$ is $\sigma$. Write $F$ for its arithmetic Frobenius on $T=T_pE$, $J=F-1$. Impose, in a suitable symplectic basis, the congruence
$$
 F\equiv\begin{pmatrix}1&1\\p&1\end{pmatrix}\pmod {p^2}.
\tag{1}
$$
Then $v_p(r-1)=v_p(\det J)=1$ and $\bar J$ has nonzero rank one and square zero. Put $k_0=\mathbf F_r$ and $k=\mathbf F_{r^p}$. Since $v_p(r^p-1)=2$, we have $\mu_{p^2}\subset k$ and $\mu_{p^2}\not\subset k_0$. After fixing the reduction embeddings, $F^p$ permutes the full set $(x_u)_{u\in H_m}$, with multiplicities. In particular the sum of their reduced images is a $k$-point. This holds even when the points in the sum are only defined over an extension of $k$.

For completeness, (1) and $\operatorname{Fr}_{\mathfrak r}=\sigma$ can be imposed together. For all sufficiently large $p$ the image on $T/p^2$ over $K$ is full, by the large-image input for this non-CM $E$ and the independence of $K$ (the quadratic determinant subfield has conductor $p$). The field $K(E[p^2])$ is unramified at $q$. In the ring field of conductor $q$ the inertia of either prime over $q$ surjects onto $\mathbf F_q^\times$ under the ratio of the two unit coordinates, since $h_K=1$ and the global units are $\{\pm1\}$. Thus even the full ring field has trivial intersection over $K$ with $K(E[p^2])$. One may specify a lift of $\sigma$ on this full field, including its unique order-$p$ lift if desired. Chebotarev over $\mathbf Q$, with an element over the identity on $K$ and a choice of the prime above $r$, gives these congruences. They already include the cyclotomic condition $\det F\equiv1-p$.

If it is also desired to detect the fixed rank-one point $P_-\in E(K)^-$ in the denominator comparison, its field of $p$-divisions is likewise unramified at $q$ by proper good reduction and étaleness of $[p]$ there. The residual Kummer homomorphism on the kernel of the $p^2$ representation surjects onto $E[p]$: its image is stable, $P_-$ is indivisible in $E(K)$ for all large $p$, and a zero restriction would descend to $H^1(\operatorname{Gal}(K(E[p^2])/K),E[p])=0$ by the central $-I$. One can therefore vary the desired local value in $E[p]/\bar J E[p]$ while retaining (1) and the ring Frobenius. This denominator choice is unnecessary for the product itself.

## 2. The $p^2$ carry and the choice of the Tate point

Choose a primitive integral lift $a$ of a generator of $\operatorname{im}\bar J=\ker\bar J$, and a compatible $b$ with $\bar J\bar b=\bar a$; the displayed basis in (1) is one choice. Write $Ja=pw$. The congruence (1) gives $\det(a,w)\in\mathbf Z_p^\times$ in the corresponding symplectic determinant convention. Put
$$
 V=\frac{1+F+\cdots+F^{p-1}}p
   =1+\frac{\binom p2}{p}J+\cdots+\frac{J^{p-1}}p .
$$
Indeed $J^2\in p\operatorname{End}(T)$ and $p\ge5$, so the last coefficient times $J^{p-1}$ is divisible by $p$. Thus $V$ is integral, $\bar V=1-\bar J/2$ and $V$ is invertible. The identity $F^p-1=pVJ$ proves that
$$
 v=a/p^2\in E[p^2](k)
$$
under the usual identification $T\otimes\mathbf Q_p/\mathbf Z_p=E[p^\infty]$. The reduction $y$ of $P_q$ has $p$-primary part $y_p$ killed by $1+\cdots+F^{p-1}=pV$, hence $y_p\in E[p]$. If the first original Kolyvagin derivative $b_1$ vanishes, the integral norm-zero lattice criterion gives $P_q=(\sigma-1)Z$ with $N Z=0$ in $E(L)\otimes\mathbf Z_p$. The $p$-primary part of $\bar Z$ is again in $E[p]$, so $y_p=\lambda a/p$ for a unique $\lambda\in\mathbf F_p$.

At this stage it matters that the Kummer division has degree $p^2$. A lift of $y_p$ under $[p^2]$ is $\lambda a/p^3$, for any integral lift of $\lambda$. Its arithmetic Kummer value at $F^p$ is
$$
 (F^p-1)\frac{\lambda a}{p^3}
   =\frac{\lambda Vw}{p}.
\tag{2}
$$
Choose compatible roots $\zeta_{p^i}$ for the symplectic coordinates. Pairing (2) with $v$ gives
$$
 \zeta_{p^2}^{\,p\lambda\det(a,Vw)}
     =\zeta_p^{\,\lambda\det(a,w)}.
\tag{3}
$$
Here $\bar J\bar w$ is a multiple of $\bar a$, so the $-\bar J/2$ term does not change the determinant in (3). A prime-to-$p$ component of $y$ has zero Kummer image. Reversing the Weil pairing convention simultaneously inverts the right side of (3). In particular the test for the identity is independent of this choice.

## 3. The complete geometric product

Put $n=p^2$ and choose the Miller function $f_v$ of divisor $n([v]-[O])$ on $E/k$. Normalize it to have leading coefficient one at $O$ in a chosen $k$-parameter. Choose $S\in E(k)$ such that the factors below are finite and nonzero. Equivalently, use disjoint moving divisors as specified below, which avoids any assumption about the number of forbidden translates. With $Y_u=\phi(\bar x_u)$ set
$$
 \mathscr U=\prod_{u\in H_m}\frac{f_v(Y_u+S)}{f_v(S)} .
\tag{4}
$$
This is the value of the relative product of one actual function $(f_v\circ\tau_S\circ\phi)/f_v(S)$ on the full marked orbit. It is in $k^\times$ by its $F^p$-invariance. The divisor $D=\sum_{u\in H_m}([Y_u+S]-[S])$ is $k$-rational, of degree zero, with class $y$ in $\operatorname{Pic}^0(E)$. Thus (4) retains each slope even if its own field exceeds $k$.

For an unconditional moving convention choose a $k$-rational divisor $B$ of degree one with support avoiding the finite forbidden closed points and their indicated translates by the $Y_u$. Such a divisor, not necessarily effective, exists by Riemann--Roch or weak approximation on the curve: move the $k$-rational divisor $[O]$ away from the finite $k$-stable set. Replace each factor in (4) by $f_v(\tau_{Y_u,*}B)/f_v(B)$. The sum of these translated differences is still $k$-rational and represents $y$, since translating a divisor of degree one changes its class by the translating point. For any two disjoint $k$-rational choices the resulting products agree in $k^\times/k^{\times n}$ by Weil reciprocity; the equivalence function can be taken over $k$. This also handles repeated marked images and a possible image equal to $O$.

In the convention $e_n(v,T')=g_v(W+T')/g_v(W)$, where $g_v^n=f_v\circ[n]$, the exact finite-field identity is
$$
 \mathscr U^{(r^p-1)/p^2}
   =e_{p^2}\bigl(v,\kappa_{p^2}(y)(F^p)\bigr).
\tag{5}
$$
Indeed $[n]^*([v]-[O])$ is principal since its class is $nv=0$. Its $k$-function $g_v$ is uniquely normalized by the leading term $n^{-1}$ at $O$, giving the displayed $n$th-power equality. For a rational representative $[y+S]-[S]$, take $n$-division lifts of $y,S$ and use the ratio of two values of $g_v$. Its $n$th power is the Miller quotient, and Frobenius divided by the same value equals the stated Weil pairing by cancellation of the Kummer shift of $S$. A disjoint rational representative is obtained by taking a moving divisor in the same class, using Weil reciprocity. Alternatively extend by a prime-to-$n$ degree until a suitable rational $S$ exists; finite-field norm or exponent comparison descends (5), since that degree is a unit modulo $n$. The arithmetic Frobenius quotient on the $n$th root is the left side of (5). This proves (5) with the stated convention and explains the sole possible inverse under the opposite convention.

Consequently a nonidentity in (5) is sufficient to conclude finiteness of the usual full $\Sha(E/\mathbf Q)[p^\infty]$ by the classical criterion, without assuming vanishing of $b_1$ to run the test. When $b_1=0$, (3) proves that (5) detects exactly $y_p\ne0$. No division by $m$, by a residue degree of a marked point, by the order $p$ of the anticyclotomic quotient, or by a spherical Gram determinant occurs. Establishing this nonidentity on infinitely many research primes still requires control of the relative product (4). The norm over all $q-1$ slopes only sees the zero base trace.