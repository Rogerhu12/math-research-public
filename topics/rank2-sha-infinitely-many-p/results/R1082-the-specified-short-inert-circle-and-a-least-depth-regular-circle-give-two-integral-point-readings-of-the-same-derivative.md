# The specified short inert circle and a least-depth regular circle give two integral point readings of the same derivative

**已证明。** 原短惯性素数可以保持不动。对同一研究素数上的每一枚已供应的短惯性素数 $t$，可取一个达到最小忠实深度的真实正则圆 $J$，使其父点在 $t$ 的正号局部值非零。归一化的第一惯性导数 $v_t$ 在原 $E$ 的通常 Selmer 群中非零，且严格消于 $t$。其在 $A_J$ 中的像在固定短惯性圆上由点表示，其在固定短惯性圆的范数核中的像则在 $J$ 上由一个显式的整二项和点表示。此处两个方向共用同一组 $137$ 标、两条 $32$ 旗及全部 Hall 项。

Put $K=\mathbf Q(\sqrt{-7})$, $E=E_{137}$, $V=E[p]$, and use the sufficiently large common study primes. Fix any supplied short inert prime $t$ for this $p$ from the simultaneous short-circle construction, and write $t+1=hp$ with $p\nmid h$. Let $C/K$ be its degree-$p$ ring-class subfield and $g$ its Artin generator. Put $A_C=\ker(N:\operatorname{Res}_{C/K}E\to E)$ and $z_C=g^{1/2}-g^{-1/2}$. Denote the corresponding objects for a regular degree-$p$ ring character field $J$ by $A_J$, $s$, $z_J$. Use the integral identification $A_D[z_D]\simeq V$ from the diagonal $p$-torsion in the norm kernel for either $D$. For $v\in H^1(K,V)$ write $\delta_D(v)$ for its image in $H^1(K,A_D)$ under that inclusion.

The short-prime theorem gives simultaneous unit finite values of the fixed positive point $P_+$ and the negative point $Z$ at this very $t$. Thus evaluation on the positive residual Selmer space $S^+$ at $t$ is a nonzero functional to the positive Frobenius line. The actual primitive leading classes at least-depth regular circles span $S^+$ in one finite family. Choose a member $J$ with leading class $u$ detected by that functional. This choice does not change $t$. Its optimal faithful depth is $w$, the full point has depth $r=w+1$, and $p-1>r+3$. The proof of the one-slot inert derivative theorem requires of the given $t$ only exact divisibility $p\parallel t+1$, the usual inert marked congruence, and the two detected lines. Here $a=1$ already has the required precision. The inert principal ideal $(t)$ splits completely in $J$. Thus the theorem produces the nonzero class
$$
   v_t=\bigl(k_{J,t}/z_J^{r-1}\bigr)\bmod z_J\in S^+,\quad
   v_t(t)=0,\quad B_J(v_t,\kappa_pZ)\ne0.
   \tag{1}
$$
[The specified short inert prime with both point tests](R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md) [The common prime supply](R1082-common-study-primes-for-the-complete-inert-and-split-short-hall-points.md) [The full span at least depth](R1082-the-full-second-variation-of-the-marked-split-circle-point-and-the-exact-two-slot-faithful-group.md) [The inert derivative at the same regular center](R1082-an-inert-derivative-of-the-original-marked-point-has-exactly-one-less-slot-at-the-least-depth-regular-circle.md)

## Keeping both group algebras integral

Let $m$ be the full regular conductor of $J$ and choose the original marked point at conductor $mt$, with the fixed twisting morphism, cusp multiplier, signed two flags and full $137$-genus sum. First trace along the kernels of the two Artin maps to $\operatorname{Gal}(JC/K)$, with no division by their orders. Denote the resulting point in $E(JC)\otimes\mathbf Z_p$ by $Y$. In the original fixed-level realization over $K$ each variable-prime circle is independent: the ideal class group of $K$ is trivial, its units are $\{\pm1\}$, and the quotient of local units by rational units at relatively prime conductors is the direct product. Equivalently one can apply the fixed $137$-genus projector and its twisting map first and use the pointed map on the fixed level. The conductor-$t$ norm is $a_t=0$, so
$$
               N_{JC/J}Y=0,\qquad Y\in A_C(J)\otimes\mathbf Z_p.
 \tag{2}
$$
All Kummers below are taken on completed points at the specified finite precision. Choose the regular character so that $\eta_J(s)=1$. For $0\le j<p-1$ set
$$
          B_j(Y)=\sum_{i=0}^{p-1}\binom{-i}{j}s^iY\in A_C(J)\otimes\mathbf Z_p .
 \tag{3}
$$
Using reciprocal Artin conventions inverts $s$ throughout.

For a norm-zero point $Q\in A_C(J)\otimes\mathbf Z_p$, put $D_g=\sum_{i=0}^{p-1}i g^i$. The identity $(g-1)D_g=p-N_g$ gives $p/z_C=g^{1/2}D_g$ on the integral norm-zero lattice. Also $g^{1/2}D_g Q$ and $D_gQ$ have the same reduction modulo $p$ in $E(JC)$. After splitting $C$, evaluating a $z_C$-division of $Q$ on the identity component of the restriction of scalars thus gives
$$
   \operatorname{res}_{JC/J}\kappa^{A_C}_{z_C}(Q)=
                 \kappa^{E}_p(D_g Q) \quad\hbox{in }H^1(JC,V).
 \tag{4}
$$
Indeed if $z_C R=Q$, then $pR=(p/z_C)Q$; evaluating its cocycle on the indicated component uses exactly the diagonal identification on $A_C[z_C]$. This proves the comparison before any extraction of a regular digit.

For clarity, the complete original inert derivative uses the generator $\sigma$ of the group of order $hp$. There is an equality modulo $p$ in its **integral** group algebra
$$
   \sum_{j=0}^{hp-1}j\sigma^j
      \equiv\bigg(\sum_{i=0}^{p-1}i\sigma^i\bigg)
                      \bigg(\sum_{b=0}^{h-1}\sigma^{pb}\bigg).
 \tag{5}
$$
The second factor is precisely the full inert Hall trace. Each summand of the first factor acts as $g^i$ on its image. In particular (5) applies to the single original marked point before taking any quotient. The regular trace in the true integral Serre tensor is the sum with coefficients $(1+\pi)^{-i}$, $\pi=\zeta_p-1$. Over $J$ its coefficient module modulo $p$ is the direct sum with coordinates $1,\pi,\dots,\pi^{p-2}$. By (4), (5), and the full regular kernel trace, the $\pi^j$ coordinate of $\operatorname{res}_J k_{J,t}$ is
$$
                       \kappa_{z_C}^{A_C}\bigl(B_j(Y)\bigr).
 \tag{6}
$$
One can verify this first over the full ring class field by the defining Kummer of $D_\sigma P_{mt}$. The restriction on $H^1(J,V)$ to that field is injective since it contains no elliptic $p$-torsion. Indeed it is abelian over $K$, and the elliptic representation over $K$ is absolutely irreducible and nonabelian. The same argument by filtration applies to the full twisted coefficients. Hence (6) holds over $J$. Since $z_J/\pi\equiv1\bmod\pi$ in this orientation, (1) and (6) give the following exact point conditions:
$$
 \begin{aligned}
      B_j(Y)&\in z_C A_C(J)_p &&(0\le j<r-1),\\
      \operatorname{res}_J v_t
          &=\kappa_{z_C}^{A_C}\bigl(B_{r-1}(Y)\bigr)\ne0.
 \end{aligned}                                                       \tag{7}
$$
Here $A_C(J)_p=A_C(J)\otimes\mathbf Z_p$. The fixed two-flag and twisting multipliers in (6) and (7) are the ones used to define the common $Y$ and $k_{J,t}$; a simultaneous reversal of the chosen orientation changes both conventions together. Nonvanishing under restriction follows from $V(J)=0$. In particular $\operatorname{res}_{J/K}\delta_C(v_t)=0$. The class $\delta_C(v_t)$ is usual. At $t$ it is zero. Away from $t$, $C/K$ is unramified and its local splitting identifies the condition with the ordinary elliptic condition in the diagonal coefficient. At good places the usual condition descends by the surjectivity of unramified local norms from the dual abelian variety, by Lang on reduction and the residue trace on formal groups. At bad places the geometric component group has prime-to-$p$ order after the unramified splitting: there the variety is the fixed elliptic curve to a power, and $p$ avoids the fixed component group orders. The same descent argument on the connected Néron group suffices.

## Reading the same point in the other order

Over $C$, the Kummer giving $k_{J,t}$ is the $p$-Kummer of the actual $A_J$-point represented in its integral Serre tensor by
$$
                   \sum_{i=0}^{p-1}s^i(D_gY)\otimes\zeta_p^{-i}.
 \tag{8}
$$
The descent in (8) is integral: the coefficient lattice is the cyclotomic lattice identified with the augmentation ideal by multiplication by $s-1$. Its identity coefficient is $(s-1)D_gY$ and its other coefficients are its Galois transports, as in the integral parent comparison. Thus (8) is an element of $A_J(C)_p$. After restriction to the full marked field its Kummer is the same sum as the original daughter by (5); restriction is again injective on the finite cohomology. Consequently $\operatorname{res}_{C/K} k_{J,t}$ maps to zero in $H^1(C,A_J)$. The divided class in (1) has the same vanishing there: inclusion $A_J[z_J^{p-r}]\hookrightarrow A_J[p]$ gives the identity on the target $A_J$ of the Kummer sequences. Reducing its coefficient modulo $z_J$ multiplies the resulting Weil–Châtelet value by the corresponding integral power of $z_J$, up to a unit. This proves
$$
          \operatorname{res}_{C/K}\delta_J(v_t)=0 .
 \tag{9}
$$
At base $K$, $\delta_J(v_t)$ is itself nonzero since its first obstruction is nonzero while $A_J(K)_p$ contributes only the liftable ordinary point line. Equations (7) and (9) concern the same two fields and the same residual class. They do not identify the local conditions at the ramified place for the full negative point $Z$: its nonzero finite value at $t$ still prevents it from being the ordinary elliptic norm from $C$.

There is also a norm-zero representative in (7) whenever the short inert Hall point is divisible by $z_C$ at base $K$. In particular this holds under the original bad-prime assumption. The [complete usual-group criterion at an inert prime in both CM fields](R1082-an-inert-kolyvagin-prime-in-both-cm-fields-tests-the-entire-usual-sha-group.md) makes the original complete $\kappa_t$ zero. Its restriction to $C$ is, by (4) and (5) with no regular factor, the restriction of $\kappa_{z_C}^{A_C}(Y_t)$ for the same full short Hall point $Y_t$. Since $V(C)=0$, restriction on $H^1(K,V)$ is injective. Thus $\kappa_{z_C}^{A_C}(Y_t)=0$ and $Y_t\in z_C A_C(K)_p$. This explicitly pays the actual norm-kernel divisibility rather than inferring it just from a coordinate value. The genuine norm $N_{J/K}Y$ is a product of the regular Euler operators, each acting on the **same** short inert Hall point. These are $a_\ell-\sigma_{\mathfrak l}-\sigma_{\bar{\mathfrak l}}$ on the horizontal labels and preserve the ideal $(z_C)$. Thus $N_{J/K}Y\in z_C A_C(K)_p$. Since $r-1<p-1$, summing $\binom{-i}{r-1}$ over $0\le i<p$ gives an integer divisible by $p$ (also when $r=1$). Subtract
$$
       \frac{1}{p}\bigg(\sum_{i=0}^{p-1}\binom{-i}{r-1}\bigg)N_{J/K}Y
$$
from $B_{r-1}(Y)$. This subtracts an actual $z_C$-multiple, preserving its $z_C$-Kummer. Its $J/K$ trace cancels precisely the original trace of $B_{r-1}(Y)$. The corrected point therefore has both norms zero in the actual lattice $E(JC)_p$.