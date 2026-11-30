# A polynomial relation from the true weight-$p+1$ CM lift at the reverse edges

**会话核验：2026-11-30。** 接续 [原 St 的实际 CM 提升和切向](R1082-two-edge-reader-and-actual-steinberg-tangent.md)。H1 使用同一全局整 CM 线，不以任意残余多项式提升替代；全原 resultant 及所有 tame/Pic 权仍在原读者中。

Keep the nonsplit norm readout (A4). This calculation takes place inside each actual marked starting frame, before its full tame and class-group pairing. The low polynomial functional below is explicitly defined in characteristic $p$.

Let $n=p-1$, fix a starting vertex $z$, and use the common integral lift $\widehat H$ of (A5) coming from $\theta(\psi_1^p)$ with the stated compact determinant twist. Restore that twist on each change of frame. Its spherical Hecke double coset before the twist has eigenvalue zero since $p$ is inert in $\mathbf Q(i)$. Equivalently the polynomial correspondence with its compact character extended trivially on the uniformizer has eigenvalue zero on this line. Multiplication of the classical operator by its nonzero scalar normalization does not affect this equality. Choose the next bases on the tree by $(X-[a]Y,pY)$ at each finite first line $a\in\mathbf F_p$ and by $(Y,pX)$ at infinity. A lift $( [a]+pk,1)$ or $(1,pk)$ has next residual affine coordinate $k$. Include the actual edge transports when denoting the polynomial in such a next basis by $\widehat H_a$.

At infinity the determinant unit of this choice is $-1$; its factor in $\det^{-n/2}(\det\bmod p\mid p)$ is $1$ exactly. Thus, dehomogenizing at $Y=1$, the characteristic-zero spherical identity gives
$$
       0=\sum_{a\in\mathbf F_p}\widehat H_a(X-[a],p)
                    +\widehat H_\infty(1,pX).                      \tag{H1}
$$
In each frame $\widehat H_a(1,0)$ reduces to $-h(z)$, the value at the reverse line by (A5). Put $A_a=(\widehat H_a(1,0)+h(z))/p$ for the finite lines and infinity. The coefficients $[X^{n-1}Y]\widehat H_a$ reduce to the true first moments $\mu_a$ of (A5). Since the finite Teichmüller representatives satisfy $\sum_a[a]^j=0$ for $1\le j<n$, one has the exact polynomial identity $1+\sum_a(X-[a])^n=p(X^n+1)$. Expand (H1) modulo $p^2$ and divide the whole expression by $p$. In $k[X]$ this yields
$$
 -h(z)(X^n+1)+\sum_a\bar A_a(X-a)^n+\bar A_\infty
          +\sum_a\mu_a(X-a)^{n-1}+\mu_\infty X=0.                 \tag{H2}
$$
For example $\sum_a\bar A_a=h(z)$ follows from the highest coefficient. Arbitrarily lifting an opposite-degeneracy residual polynomial without the true characteristic-zero eigensystem need not give (H2).

Write $s,\bar s$ and $s_0,\bar s_0$ for the two pairs of distinct conjugate roots of the determinant quadratics for $x$ and the fixed nonsplit reference at the starting vertex, at first in the residue field $k_2$. Define $L(X^n)=0$ and, for $0\le i<n$, put
$$
 L(X^i)=
 \frac{s^{i+1}-\bar s^{i+1}}{(i+1)(s-\bar s)}
 -
 \frac{s_0^{i+1}-\bar s_0^{i+1}}{(i+1)(s_0-\bar s_0)} .
$$
Thus $L(1)=0$. All its displayed denominators are units. For finite $a$ the identity $\bar s=s^p$ gives
$$
 L((X-a)^{p-2})=
  \left(\frac1{s-a}+\frac1{\bar s-a}\right)
   -\left(\frac1{s_0-a}+\frac1{\bar s_0-a}\right)
 =-\partial\log R(a).
$$
At infinity the retained chart is $(1,u)$, hence $L(X)=-\partial\log R(\infty)/2$. Applying this functional to the actual polynomial (H2) gives the complete gradient in (A4):
$$
 \sum_{a\in\mathbf P^1(\mathbf F_p)}\mu_a\,\partial\log R(a)
      =\sum_{a\in\mathbf F_p}\bar A_a L((X-a)^n)
                     +\frac12\mu_\infty\,\partial\log R(\infty).
                                                                    \tag{H3}
$$
The scalar term $h(z)q_p(D(x)/D(x_0))$ of (A4) must still be added. Neither the two terms involving the reverse edges in (H3) nor that scalar may individually be discarded.

There is a chart-independent way to remove the lone $\mu_\infty$ if desired. At the beginning choose once and for all actual $\mathbf Z_p$ lifts $P_a$ of all the initial lines. For each $b$ take a fresh integral frame with $P_b$ as its infinity, but use *these same lifted points* as origins of every second fiber. Their finite affine coordinates $t_a\in\mathbf Z_p$ are generally not Teichmüller representatives. In that chart set
$$
       V_b(X)=\frac{1+\sum_{a\ne b}(X-t_a)^n}{p}\in\mathbf Z_p[X].
$$
Integrality follows from reduction, since the finite $t_a$ cover the residue field. The derivation of (H2) now has $-h(z)\bar V_b$ in place of $-h(z)(X^n+1)$. The tangent coordinate changes at a fixed initial line are linear modulo $p$ since the full origin lift was kept. Consequently $\mu_a\,\partial\log R(a)$ is the same number in every such frame: the scaling of $k$ and the scaling of the directional derivative cancel. Each $\widehat H_{a,b}$ and $A_{a,b}$ is the actual transported lift and its value in that chart, not a freely reset high coefficient. Let $L_b$ be the preceding root functional in this chart. The sum of the $p+1$ identities gives
$$
 \left(p+1-\tfrac12\right)
      \sum_a\mu_a\,\partial\log R(a)=
 \sum_b L_b\left(
       \sum_{a\ne b}\bar A_{a,b}(X-\bar t_a)^n
                   -h(z)\bar V_b(X)\right) \quad\text{in }k.       \tag{H4}
$$
The factor on the left is a unit. When the $P_a$ are chosen as the original Teichmüller lifts and infinity, the scalar resultant of (A4) keeps its original formula, while $V_b$ is generally nontrivial in the other charts. Rescaling the entire primitive lift by $1+p u$ changes all the $\bar A_{a,b}$ by the same $-u h(z)$, which contributes zero since $\sum_{a\ne b}(X-\bar t_a)^n=-1$ and $L_b(1)=0$. These identities use the original CM weight-$p+1$ lift and its first reverse-edge digits. A nonzero first digit at one edge gives no lower or upper valuation bound for their full prescribed contraction.