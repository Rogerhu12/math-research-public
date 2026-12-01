# A bounded-degree polynomial of length-p-to-the-(a-1) Selmer classes from the genuine high Hall branches

**已证明。** 在原任意深混合圆的同一个新素数 $t$ 上，全部满导子高分支的首项有一个共同的长度 $p^{a-1}$ Selmer 读者。去掉低层后的完整群环矩给出一个全局向量多项式。多项式的次数至多 $1+\lceil\rho/p^{a-1}\rceil$，其中 $\rho$ 是真实高层点的最小一致化阶；次数可由原固定父点给界。这里的长度不通过不同 $t$ 间的极限获得。

Use the points of [the deep mixed Hall circles](R1082-arbitrarily-deep-faithful-mixed-hall-points-with-all-shallow-marks-retained.md). Put $m=p^a$, $l=p^{a-1}$, $e=p-1$, $u=t_0^l$, $H_c=\langle u s^{-c}\rangle$ and $C_c=U^{H_c}$ for $c\in k^\times$, $k=\mathbf F_p$. Here $s$ is the old shallow circle generator and $t_0$ the new deep one. On $C_c$ the old $s$ acts as $u^{1/c}$, with $1/c$ interpreted modulo $p$. Use the deep parameter $\pi=t_0^{1/2}-t_0^{-1/2}$ and $\mathcal O=\mathbf Z_p[\zeta_m]$. Write $A_c$ for its top faithful norm kernel, $B_c=N_{H_c}W$, and $\rho$ for the minimum $\pi$-order over nonzero $B_c$. The previous result gives $\rho\le l(w+1)$ for the fixed parent excess $w<e/2$. Let $T_c=B_c/\pi^\rho$, using zero on absent high directions.

## Identical length-$l$ coefficients and their local groups

Use the split permutation lattice $I=(t_0^l-1)\mathbf Z_p[C_m]$ for the faithful top kernel, with the same indexing $1,t_0,\ldots,t_0^{m-1}$ on every quotient $C_c$. The actual split label of $A_c[\pi^l]$ inside the split $p$-torsion is $(p/\pi^l)I/pI$, an $\mathcal O/\pi^l$ coefficient, tensored with $V=E[p]$. The action of every old shallow generator is the identity at this length: each such generator acts through a $p$th root and $\zeta_p-1$ has $\pi$-order $l$. The whole global coefficient is consequently the same for all $c$, namely the length-$l$ label with only the deep $t$ character. At the original shallow marks the true local condition is the entire transverse subspace for every direction, by the explicit local computation in the deep-circle result. At the deep mark, only $t_0$ acts, with the same order and the same physical basis in all directions. The local extension and faithful top norm kernel there are the same up to the displayed indexing.

At the study prime the common unramified splitting field and the integral normal basis prove reflection of the finite condition. Explicitly, the split point module is $p\mathcal O_{F'}\otimes I$. Its $\pi^l$-multiple is still an induced $D=\operatorname{Gal}(F'/F)$-module under the diagonal action, so $H^1(D,\pi^l M)=0$. Taking invariants and applying the actual Kummer inclusion $(p/\pi^l)I/pI$ identifies the finite group with the invariants of the fixed split finite space, with precisely the common descent action. This is the integral study-prime argument with $\pi^l$ in place of $z^2$. At unramified good primes away from $p$ the finite condition is the unramified one. The original fixed bad primes have vanishing residual local cohomology for sufficiently large $p$ (or the same split label where the local characters vanish); finite labels have this property by their residual filtration. The classes
$$
 b_c=\kappa_{\pi^l}^{A_c}(T_c)
$$
thus belong to one and the same group with shallow transverse marks. This is not the pure-$t$ variety's unmodified usual Selmer group.

Over $U$ take evaluation of a split array at the coordinate $1$. This sends $b_c$ to the ordinary $p$-Kummer class of $(p/\pi^l)T_c$ as an elliptic point in $E(U)$. The functional is the same on the length-$l$ coefficient for every $c$. Its $t_0$-translates span the full $k$-linear dual: the diagonal array in the one-dimensional socle has nonzero coordinate at $1$, so this functional generates the dual of the cyclic length-$l$ module. For any one common global class, if this coordinate after restriction is zero, then all its translates are zero by equivariance and therefore its entire restriction is zero. Since $V(U)=0$, inflation–restriction gives vanishing of the original global class. The same applies to an arbitrary $\mathcal O/\pi^l$ linear combination of the $b_c$.

## Integral full moments

Let $d=c^{-1}\in k^\times$ and $D=l(e-1)-\rho$. For each integer
$$
 0\le h\le e-2-\lceil\rho/l\rceil
$$
put
$$
 F_h=(u-1)\pi^{D-l-lh}(s-1)^h .
$$
The exponent is nonnegative. The leading factor kills the complete lower projector $N_uW$. Thus the true integral decomposition gives $pF_hW=\sum_c F_hB_c$, without any lower remainder. On a high branch $c$ the term on the right equals $(p/\pi^l)T_c$ multiplied by
$$
 A_h\left(\frac{u^d-1}{u-1}\right)^h,
 \qquad
 A_h=\frac{(u-1)^{h+1}\pi^{D-l-lh+\rho+l}}{p}.
$$
Here all evaluations take place in $\mathcal O$ with the common deep generator. The valuation of $A_h$ is zero since $v_\pi(u-1)=l$ and $v_\pi(p)=le$. Moreover $(u^d-1)/(u-1)\equiv d\pmod{\pi^l}$: this identity uses the true primitive $p$th root $u$ and the geometric sum, including its entire first $l$ layers. Its action on the class of $(p/\pi^l)T_c$ modulo $p$ is consequently multiplication by $d$. The common unit $A_h$ is invertible on the entire length-$l$ label. Kummer of the integral equality and the coordinate-detection argument now give the full identities
$$
 \sum_{d\in k^\times}d^h b_{1/d}=0
 \quad\text{in the common length-}l\text{ Selmer group}.
$$
Multiplicative orthogonality yields
$$
 b_{1/d}=\sum_{i=1}^{1+\lceil\rho/l\rceil} d^i v_i .
$$
All coefficients are global classes for the same actual marked local conditions. Projection to length one is nonzero for at least one direction of minimal order, since its defining point is primitive in the actual faithful norm-kernel lattice. Thus this polynomial gives actual long lifts for a positive number of directions at each fixed $t$. The leading points can share the same residual line, and a change in $a$ changes the selected conductor prime. Neither a second independent residue class nor infinite lifting over one fixed field follows from the length alone.
