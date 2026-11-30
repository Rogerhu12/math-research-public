# R1081：完整反射混合矩、强制单位补偿与两Fay三角的真Fourier对偶

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**完整恒等式与坏条件下的混合单位值已证明；主目标未完成。** 原坏条件迫native二阶矩零，却使下文完整平移混合矩等于明确单位。另一个Fay三角是同一数据的完整Fourier对偶，其碰极项必须保留；尚未从独立输入证明该混合矩为零。

Retain the original physical $B$, $E$, their two even functions $f_B,f_E$, $F=F_E=8F_B$, the fixed $A_*$, and the genuine $C_t(q)$ from (S1)–(S8) in [the original complete Sczech norm cycle](R1081-complete-norm-cycle-sczech-parabolic.md). Take $q\equiv-1\bmod2240$ inert and $q\equiv1\bmod h$, $h=p^b$. Let $k=\mathbf F_{q^2}$, $\bar t=t^q$, $N(t)=t\bar t$, and $\ell:\mathbf F_q^\times\twoheadrightarrow\mathbf Z/h$. All logarithms below are finite discrete logarithms. Let $\Omega$ be the positive real period specifying the physical lattice, not a choice of Gauss phase.

### Simultaneous finite Fourier transform at the two levels

Use $\langle z,\lambda\rangle=\exp((z\bar\lambda-\bar z\lambda)/\mathcal A)$ with $\mathcal A=\operatorname{area}(\mathbf C/\Lambda)/\pi$. The perfect pairing at level $q$ is $e_q(P,Y)=\langle P,qY\rangle$, and at level $F$ it is $e_F(T,U)=\langle T,FU\rangle$. The latter is symmetric since $\bar F=-F$, and the two have coprime levels. The transform with the positive character of $R(P,T)=E_1(P-T)$ in both variables is exactly
$$
 \widehat R(Y,U)=-qF\,E_1(F^{-1}Y-q^{-1}U)
               =-qF\,E_1(F^{-1}Y+U).                 \tag{M1}
$$
The inverses inside the arguments act on the respective finite torsion groups. In fact $z=P-T$ identifies $B[q]\times B[F]$ with $B[qF]$. The product character is $\langle z,l\rangle$ where $l\equiv qY\bmod q\Lambda$ and $l\equiv-FU\bmod F\Lambda$. Thus $l/(qF)=F^{-1}Y-q^{-1}U$ on $B[qF]$. The nonzero torus Fourier coefficient of $E_1$ at $\lambda\in\Lambda$ is $-1/\lambda$. Summing the finite character picks the lattice coset $-l+\overline{qF}\Lambda$, giving $qF E_1(l/\overline{qF})$. Here $E_1(0)=0$ by odd regularization. The calculation may first be heat-regularized and the parameter rescaled in the coset sum, so it does not rearrange a conditionally convergent series.

For an arbitrary joint marked function $w$ on $B[F]^2$ put
$$
 H_w(t)=\sum_{P\in B[q]}\sum_{T,S\in B[F]}w(T,S)E_1(tP-T)E_1(P-S).
$$
With $\widehat w(U,V)=\sum_{T,S}w(T,S)e_F(T,U)e_F(S,V)$ put
$$
 (\mathcal F_{\rm sp}w)(T,S)=F^{-2}\widehat w(S,-T).
$$
Finite Fourier inversion, with every original mark and every point $P$, gives
$$
 H_w(t)=-H_{\mathcal F_{\rm sp} w}(\bar t)\qquad(t\ne0).              \tag{M2}
$$
Indeed the transform of the graph $(tP,P)$ is $q^2$ times the indicator $\bar tY+Z=0$. The two transforms (M1), the normalizing orders and the graph factor give $F^2/(NF)^2=F^{-2}$. The signs in the inverse transform are absorbed by negating the two tame variables in (M1). Change $Y$ by the invertible scalar $F$, use the oddness of the second $E_1$, and interchange the two factors. This gives the minus sign and the order $(S,-T)$ in (M2). Since $e_F$ is symmetric, this symplectic transform commutes with the actual cyclic reindexing $(T,S)\mapsto(S,-T-S)$ in $\mathrm{SL}_2(\mathbf Z)$. Thus (M2) applies separately to *all three* edges of (F2).

For the physical marks, the full tame transform of the first slot is a nonzero constant times $\epsilon_E$ by the primitive quadratic Gauss transform. The small second slot, inflated by zero from $B[F_B]$ to $B[F]$, transforms to a nonzero constant times $S\mapsto\epsilon_B(8S)$ on *all* $8$-preimages. The respective dual-coordinate conjugations preserve both finite characters. After interchanging slots this gives $C_t=\kappa C_{1/(8\bar t)}$ with a scalar independent of $t$; the $8$ comes from the true distribution $\sum_b\epsilon_B(8b)E_1(P-b)=8f_B(8P)$. One can fix $\kappa$ without any independent choice of either Gauss sign. In the Fay expansion of $f_E(P)f_B(P)$ the two pole sets are disjoint, since their $2$-parts are different. Its constant term, with the simple parts expressed using $E_1$, is
$$
 -\sum_{T,S}\epsilon_E(T)\epsilon_B(S)E(S-T)= A_*/8
$$
by (F3), oddness of the first weight, and the rational $q$-distribution used there. The $q$-trace of its simple part is $-q$ times its value at $O$, and $f_E(O)f_B(O)=0$. Hence $C_1=q(q+1)A_*/8=C_{1/8}\ne0$ by (S7). Therefore
$$ C_t(q)=C_{1/(8\bar t)}(q)\quad\text{for every }t\in k^\times.       \tag{M3}$$

### A unit-valued complete mixed moment under the original bad hypothesis

Pick $d\in\mathbf F_q$ with $d^2=8$, which exists since $q\equiv7\bmod8$. Write $K(r)=C_{r/d}$, $X(r)=\ell(Nr)$, and $Y_a(r)=\ell N(1+ar)$ away from its unique zero. By (M3), $K(1/\bar r)=K(r)$. For any $a\ne0$, set $b=1/\bar a$ and remove from $k^\times$ the set of points $-1/a,-\bar a$. The involution $I(r)=1/\bar r$ exchanges them, takes $X$ to $-X$ and sends $Y_a$ to $Y_b-X+\ell(Na)$. On the remaining set $\mathcal D$ we therefore have
$$
 \sum_{\mathcal D} XK=0,\qquad
 \sum_{\mathcal D} X(Y_a+Y_b)K=\sum_{\mathcal D}X^2K
 \quad\text{in characteristic }h.                                     \tag{M4}
$$
The first identity uses that $2$ is invertible. If $Na=1$, the two omitted points coincide and have $X=0$. For $a=1/d$ they are distinct for $q>7$. Their respective $X$-values are $\ell(8)$ and $-\ell(8)$, and their full $K$-values equal $q(q+1)A_*/8$ by (M3) and (S7).

If the usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, the original integral horizontal determinant and Coleman specialization give all the raw norm moments of degrees zero through two equal to zero modulo $h$. The same holds after convolution against $f_B$, and translation of the logarithm by $\ell(8)$ preserves that vanishing. In particular $\sum_{k^\times}X^2K/(q c_Ec_B)=0\bmod h$. All terms can be read in the original unramified coefficient ring at $\pi$, excluding only the fixed bad primes. Taking $a=1/d$ in (M4), and writing $r=dt$, gives the following value of the *whole* indicated sum under the bad hypothesis:
$$
 \sum_{t\in k-\{0,-1,-1/8\}}
 \frac{C_t(q)}{q c_Ec_B}\,
 \bigl(\ell(Nt)+\ell(8)\bigr)
 \bigl(\ell N(1+t)+\ell N(1+8t)\bigr)
 \equiv -\,\frac{2(q+1)A_*}{8c_Ec_B}\,\ell(8)^2
       \pmod h.                                                        \tag{M5}
$$
For the compatible Chebotarev choices of (S8) this right side is a unit. In particular (M5) forces a nonzero complete mixed moment under precisely the original bad condition. Its weight contains additive translates inside both norms; the native unshifted quadratic moment has another value.

### What the second triangle measures

In the triangle with the second argument scaled by $8$, replace $P$ by $8P'$ and put $v_b=\epsilon_B(8b)/8$ on all inverse images. For nonzero $P'$ and a nondegenerate slope the full boundary sum of $E(-P''+T+b)$ vanishes separately at every $P''$: $v$ is invariant under the complete $B[8]$, whereas the $E$-weight has zero sum on every such orbit. At $P'=0$ the pairs $T+b=0$ give a genuine correction. For $X=-Y\ne0$, $Z=0$, with $E_1(0)=0,E(0)=E_2(0)$, the left side of (F2) minus its right side is exactly $-E_2(X)$. Here the weight of the colliding pair is $-\epsilon_E(T)\epsilon_B(8T)/8$, so the total correction is $+A_*/8$. This recovers the complete first boundary with its sign. It also agrees with (M2), which says the original three edge measurements and their full symplectic Fourier transforms are equal up to their specified signs and conjugate slopes. Counting the second triangle as an independent zero would discard precisely the colliding pairs. An independently forced vanishing of the complete mixed expression on the left of (M5) would rule out the original bad case; neither (F2) nor its simultaneous Fourier transform supplies that additional vanishing.

## What has and has not been forced

The three edges and the collision conventions are [the complete Fay triangle](R1081-complete-fay-triangle-and-mixed-boundary.md). The original bad-Sha implication for native moments uses the already established integral horizontal determinant and Coleman specialization, with \(s_{\rm rat}=\dim\operatorname{Sel}(V_pE)\), as in the [native rank-zero-companion calculation](R1081-rank-zero-companion-native-second-moment.md).

The complete sum in (M5), including every indicated \(t\), is forced to be a unit under that bad hypothesis. This is a useful explicit value for a different, mixed weight; it is not itself a contradiction. The second scaled Fay triangle cannot provide an independent zero because its colliding pairs supply precisely the missing boundary. Any later contradiction must use an additional identity for this actual mixed expression, preserving its original physical functions and full support.
