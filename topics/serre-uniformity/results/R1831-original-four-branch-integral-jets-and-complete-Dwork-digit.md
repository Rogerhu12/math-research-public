# R1831　原四分歧点的两位整展开与完整 Dwork 分子的唯一恢复

**状态：已证明原同指标支的完整整位公式；所有指定排零量词保持。**

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 [R1830](R1830-original-four-torsion-branch-jets-and-square-Frobenius-polynomial.md)，保持全部原 O2 同指标前提。沿用 $F(Y)=1-3Y^2+3Y^4,\ H=F^{-1/2},\ p>37,\ p\equiv11\bmod12,\ q=p^2$，$\Phi=[-p]^*Y,\ \widetilde S=(Y^q-\Phi)/p$ 及四个准确阶四分歧点 $B$ 的原提升 $r=Y(B)$。其剩余皆在 $\mathbf F_q$、互异。

## 1　积分与精度

在分歧点以 $t=Y-r$，以下平方是与选用平方根无关的**固定特征零** Puiseux 积分的平方。记
$$
 W_r(t)=t\left(\sum_{n\ge0}\frac{a_n(r)}{2n+1}t^n\right)^2,\qquad
 a_n(r)=[t^n]\left(\frac{F(r+t)}{F'(r)t}\right)^{-1/2}.
$$
在同一个良模型局部环内有
$$
 \boxed{\quad \widetilde S(r+t)\equiv
     \frac{(r+t)^q-r}{p}-p\,W_r(t)
                                \pmod {p^2,t^q}.\quad}               \tag{1}
$$
常数 $(r^q-r)/p$ 如前篇，$1\le k<q$ 的二项式系数均被 $p$ 除；$pW_r$ 在此窗的所有系数均 $p$ 整。

证明。取 $x=X(Z-B)$ 的真实整 LT 参数及 $s=z_B=\int_B^Z H(Y)\,dY=\mathscr L(x)$。在 $x$ 系数中 $\mathscr L=x+l_qx^q+O(x^{2q-1})$，$l_q=-(p+(-p)^q)^{-1}$。$2,\ldots,q-1$ 以及 $q+1,\ldots,2q-2$ 没有其它项，由在 $\mathscr L(x^q-px)=-p\mathscr L(x)$ 中逐次比较可见（$l_q(x^q-px)^q$ 在第 $q$ 项后首次可能在 $2q-1$）。设原分歧展开为 $J_B(x)=r+a_2x^2+a_4x^4+\cdots$，$a_2$ 单位。在模 $(p^3,x^{2q})$ 下逐项展开原乘法
$$
 \Phi(J_B(x))-r=J_B(x^q-px)-r\equiv a_2(p^2x^2-2p x^{q+1}).
$$
四次及以上偶项，一旦来自少于三个 $p$ 因子，次数至少 $2q$。而 $s^2=x^2+2l_qx^{q+1}\bmod x^{2q}$，故右式与 $p^2 a_2s^2$ 差 $-2p a_2(1+p l_q)x^{q+1}$，其全部可见系数在 $p^3$。由同一式 $ps^2$ 至 $x^{2q-1}$ 整。$t$ 在 $x^2$ 中首系数 $a_2$ 为单位，整环变元把 $x^{2q}$ 窗准确送到 $t^q$。又
$$
 s=\frac{2\sqrt{t}}{\sqrt{F'(r)}}\sum_{n\ge0}\frac{a_n(r)}{2n+1}t^n,
   \qquad a_2=F'(r)/4 ,
$$
最后一式比较 $t$ 和 $s^2$ 的首项。此处 $a_2$ 指 $J_B$ 的二阶系数，与前面标作 $a_n(r)$ 的二项式系数有别。故 $a_2s^2=W_r(t)$。以上先在完整足够的模 $p^3$ 精度算 $\Phi-r$，最后整除 $p$ 得 (1)，没有把 $s^2$ 中可能的 $p$ 分母先作剩余。

## 2　唯一的整多项式代表以及全部原标记

R1821 的真乘法是 $\mathbf P^1_{\mathbf Z_p}$ 上好约化的次数 $q$ 态射，因此在 $Y$ 仿射片可写 $\Phi=(Y^q+pB_0)/(1+pB_1)$，$\deg B_j\le q$。$\widetilde S$ 模 $p^2$ 有多项式代表
$$
        (Y^qB_1-B_0)(1-pB_1),\qquad\deg\le3q.
$$
将 (1) 的四个不同特征零实际根 $r$ 的窗置于 $(\mathcal O/p^2)[Y]$，四个 $(Y-r)^q$ 两两相对素。四份窗唯一给一个次数 $<4q$ 的余式 $U_2$；上式的多项式代表满足全部窗，故 $U_2$ 就是该代表，特别次数 $\le3q$。余式唯一性先在非分歧整数环成立，随后系数由 Galois 不变性降至 $\mathbf Z_p/p^2$。可以固定一组普通整数系数提升 $\widehat U_2$ 来计算
$$
   \Psi=\overline{(\widehat U_2(Y)^p-\widehat U_2(Y^p))/p}.
$$
更换代表模 $p^2$ 不改此式。$A=\Psi/S^p+O(Y^q)$ 给全部原 $T_i,\ 1\le i\le p$，包括第一角所需最后系数 $q-1$。因此原 $L_{q+i-1}+T_i$ 与原 $T_1$ 的校准总值及共同偶参考 $V^\circ$ 的所需部分，均从四个固定代数积分平方的规定截断给出。对特定原整数 $c$ 仍须另保原 $t_b$，普通行与首角的真实共用形式不变。此处不把可增长的积分截断或 $U_2$ 的多项式系数改称有界多个数域参数，也未据此断定原实支指定值的非零。root 在真实 x 坐标先核模(p³,x^(2q))的所有偶幂和 LT 对数唯一可见交叉项，再经整变元与最后除p核四份t^q窗口；CRT 在未分歧整环中先作，最后才下降系数。
