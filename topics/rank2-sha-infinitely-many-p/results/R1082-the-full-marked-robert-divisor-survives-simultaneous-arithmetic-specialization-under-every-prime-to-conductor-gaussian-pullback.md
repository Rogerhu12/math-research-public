# The full marked Robert divisor survives simultaneous arithmetic specialization under every prime-to-conductor Gaussian pullback

**已证明。** 原 $E_{137}$ 的完整奇 Robert 除子，在所有素于原导子的高斯乘法 $[\alpha]^*$ 同时专门化到算术特征 $\alpha$ 后仍然非零。证明给一个显式泛函，整个原始射线与平滑因子都可直接求值。故在有限除子层，任何有限个 $[\alpha]^*-\alpha$ 的像之和都不包含原除子。原 Mellin 在算术点的一阶及常数项却已知精确消失。两种专门化在这个原对象上确有差异。研究惰素数的逐层差异可精确计算。

Let $E:y^2=x^3-137^2x$, $I=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, and $\mathfrak f=(1+i)^3(137)$. Work in the vector space $\mathcal D$ over $I$ of finite divisors on $E(\overline{\mathbf Q})$. Write $S_\alpha=[\alpha]^*$ for pullback and extend it linearly. We construct a functional $\mathcal L$ on $\mathcal D$ such that
$$
 \mathcal L(S_\alpha D)=\alpha\mathcal L(D)\qquad ((\alpha,\mathfrak f)=1).
 \tag{1}
$$
The choice of the CM embedding is the one giving $[i]^*dz=i\,dz$. Our positive conductor generator point $P_*$ is the negative of the fixed division point used to translate the Robert functions. This puts a positive numerator mark at $P_*$.

For $u\in(\mathcal O/\mathfrak f)^\times$, let $u_2$ be the unique element of $\mu_4$ congruent to $u$ modulo $(1+i)^3$. The four units have distinct images and exhaust that group of order four. Put
$$
 \chi(u)=u_2\left(\frac{Nu}{137}\right).
$$
This character has $\chi(\delta)=\delta$ for $\delta\in\mu_4$. For a prime ideal $\mathfrak l\nmid\mathfrak f$, pick any generator $\pi$, and set $Q_\mathfrak l=N\mathfrak l$ and $v_\mathfrak l=\pi/\chi(\pi)$. Its value is independent of the generator. Define
$$
 b_{\mathfrak l,0}=1,\quad b_{\mathfrak l,1}
 =\frac{v_\mathfrak l-1}{Q_\mathfrak l-1},\qquad
 b_{\mathfrak l,j}=b_{\mathfrak l,1}
            \left(\frac{v_\mathfrak l}{Q_\mathfrak l}\right)^{j-1}
       \quad (j\ge1).
 \tag{2}
$$
For a torsion point $T$, decompose its finite cyclic $\mathcal O$-span into its primary components and denote by $T_{\mathfrak f}$ the sum of the components at primes dividing $\mathfrak f$. If its annihilator is exactly $\mathfrak f$, write $T_{\mathfrak f}=u P_*$ with $u\in(\mathcal O/\mathfrak f)^\times$. At the other primes let $j_\mathfrak l$ be the exponent of the annihilator of $T_\mathfrak l$. Set
$$
 \mathcal L([T])=\chi(u)^{-1}\prod_{\mathfrak l\nmid\mathfrak f}b_{\mathfrak l,j_\mathfrak l}.
 \tag{3}
$$
The product is finite after dropping the factors at depth zero. Give weight zero to all other points, including nontorsion points.

For the pullback by $[\pi]$, all conductor components of the preimages have coordinate $\pi^{-1}u$. Their weight from that component is therefore multiplied by $\chi(\pi)$. Outside $\mathfrak l$ and the conductor, all depths are unchanged. A nonzero $\mathfrak l$-component of depth $j$ has exactly $Q_\mathfrak l$ preimages, all of depth $j+1$. If it is zero, there is one zero preimage and $Q_\mathfrak l-1$ of depth one. These two sums of new weights are respectively $v_\mathfrak l b_{\mathfrak l,j}$ and $v_\mathfrak l$ by (2). The total factor is $\chi(\pi)v_\mathfrak l=\pi$. The excluded supports are stable under taking these preimages, since isogenies preserve nontorsion and $\pi$ is prime to $\mathfrak f$. Units $\delta$ produce just the factor $\chi(\delta)=\delta$. Factoring $\alpha$ in the Gaussian PID proves (1) for every $D$.

Let $D_0$ be the full odd unsmoothed ray divisor, with positive marks $[uP_*]$ and negative marks $[-uP_*]$ over the original ray labels, counted with their original multiplicities. The [actual two-adic and 137 marking](R1082-a-positive-proportion-of-the-supersingular-residues-of-the-complete-137-robert-divisor.md) gives $u_2=(Nu/137)$ for every positive mark. Thus $\chi(u)=1$, $\chi(-u)=-1$. There are no other primary components on these marks, so $\mathcal L(D_0)=2h>0$, where $h$ is the number of positive labels counted with multiplicity. The [complete Robert smoothing divisor](R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md) gives
$$
 \operatorname{div}(g)=12(n_0^2-S_{n_0})D_0.
$$
Indeed the shifted $n_0$-torsion points above each mark are its full fiber under $[n_0]$, since $n_0\equiv1\bmod\mathfrak f$. In particular
$$
 \mathcal L(\operatorname{div}(g))=24h(n_0^2-n_0)\ne0.
 \tag{4}
$$
It follows that the original divisor has nonzero image in $\mathcal D/\sum_{(\alpha,\mathfrak f)=1}(S_\alpha-\alpha)\mathcal D$. This rules out a finite decomposition even allowing arbitrary algebraic points, Gaussian coefficients, different Gaussian multipliers in different summands and auxiliary divisors that need not be principal. On the other hand the [original primitive arithmetic Mellin](R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md) has a zero of order at least two at every sufficiently large inert prime. Its vanishing thus does not imply even first-order finite-divisor divisibility on the original tame-conductor object.

At such an inert $p$, $\chi(p)=-1$, $v_{(p)}=-p$, and (2) on the $p$-tower is
$$
 b_{(p),j}=\frac{(-1)^j p^{1-j}}{p-1}\quad(j\ge1).
$$
Thus the values on points formed by adding to $P_*$ an arbitrary point of exact $p^j$-order have valuation $1-j$. In particular this functional on finite divisors is unbounded for the $p$-adic sup norm of its point values. In the complex embedding each local weight of positive depth is bounded in modulus by $Q_\mathfrak l^{-(j-1)/2}/(\sqrt{Q_\mathfrak l}-1)$, because $|v_\mathfrak l|=\sqrt{Q_\mathfrak l}$. Every $Q_\mathfrak l\ge5$, so all the complex point values (3) have modulus at most one. Formula (4) gives no value for the completed primitive second logarithmic moment and does not settle its nonvanishing.
