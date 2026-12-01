# A lower bound for the full Hall factor on the split cubic-reference ray

**已证明。** 对 $E_{219}$ 与判别式 $-23$ 的拆素构造，在深度 $m=p^a$，完整的素于 $p$ 的环类核因子 $h=(q-1)/m$ 至少为 $m/4+1/2-3/(4m)$。在第一层实际还有 $h\ge 2p+2$。这给依赖短 Hall 迹的高度估计划定了范围。

Let $p> 3$ be a study prime of the split construction, so $p\equiv1\bmod12$. The auxiliary prime $q$ splits in $K=\mathbf Q(\sqrt{-23})$ and in $\mathbf Q(i)$. For $m=p^a$, $a\ge1$, Frobenius on the two Gaussian axes of $E_1:y^2=x^3-x$, modulo $pm$, has the prescribed roots $\zeta(1+m),\zeta^{-1}(1+m)$ with $\zeta$ a primitive cube root. The split ring kernel has order $q-1$ and $p^a\parallel q-1$. Its prime-to-$p$ factor has exact order $h=(q-1)/m$. This is the entire kernel factor on each true marked parent. [The original ray and its two horizontal branches](R1082-a-split-auxiliary-prime-with-different-euler-factors-for-the-target-and-its-cubic-reference.md)

Let $t=a_q(E_1)$. Since the four rational two-torsion points reduce injectively at $q$, $4\mid q+1-t$. As $q\equiv1\bmod4$, this gives $t\equiv2\bmod4$. Taking the sum and product of the prescribed roots gives
$$
                 t\equiv-1-m\pmod{pm},\qquad q\equiv1+2m\pmod{pm}.
$$
The second congruence uses $pm\mid m^2$. Already $t\equiv-1\bmod m$ and the evenness of $t$ give $|t|\ge m-1$: the odd integer $t+1$ is a nonzero multiple of the odd integer $m$. With the actual stronger prescription write $t=-1-m+pm k$. Its least possible absolute value is $m+1$, since $p>3$, $m\ge p$. Hasse's bound now gives
$$
        q\ge\frac{(m+1)^2}{4},\qquad
        h\ge\frac{m}{4}+\frac12-\frac{3}{4m}.
$$
There is an additional integral constraint: $h\equiv 2\bmod p$ and $4\mid h$, because $4\mid q-1$ and $m$ is odd. As $p\equiv1\bmod4$, each positive such $h$ is $2+2p+4pj$ with an integer $j\ge0$. In particular when $a=1$ the actual prime satisfies $q\ge 1+2p+2p^2$.

Thus along this specified ray $q=o(m^2)$ is impossible, even when $p$ varies. In a height argument for the Hall trace of a single marked point, the triangle inequality for the Néron–Tate norm costs up to $h$ in norm and $h^2$ in height. Even a starting bound $O(\log q)$ therefore does not give an $o(m^2)$ upper bound by this triangle estimate alone. The computation leaves open bounds that use cancellations in the actual signed point or the original full orbit.
