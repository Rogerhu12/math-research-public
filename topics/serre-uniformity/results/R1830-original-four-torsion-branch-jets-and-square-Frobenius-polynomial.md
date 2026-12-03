# R1830　原四挠分歧点的全窗与平方 Frobenius 第二位的唯一余式

**状态：已证明原同指标支的完整第二位公式；指定角的统一非零仍待。**

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1803、R1817、[R1821](R1821-original-deep-angle-rational-residue-and-exact-Frobenius-precision.md)、[R1825](R1825-original-nonlinear-marked-Cartier-elimination-and-four-branch-residues.md)、[R1826](R1826-original-divided-Cartier-periods-and-real-branch-polynomial-test.md) 中的同指标四固定输入。$p>37,\ p\equiv11\bmod12,\ q=p^2$，$F=1-3Y^2+3Y^4$，$\Phi=[-p]^*Y$ 是原真实乘法、$\widetilde S=(Y^q-\Phi)/p$，$\deg S=\deg(\widetilde S\bmod p)=2q-1$。这里从四个分歧点上的实际乘法提升同时恢复 $S$ 的全部多项式系数。

## 1　四个指定点固定，常数和第二次算术差商

在 $F(r)=0$ 的特征零根取各自唯一良约化提升，注意 $p>3$、这四根两两剩余不同。R1803 §4 的二张对合为 $B\mapsto T_2-B$，原分歧点 $B$ 满足 $2B=T_2$，$T_2$ 非零二挠，故 $B$ 准确阶四。$-p\equiv1\bmod4$ 使 $[-p]B=B$，特别在真实整局部环 $\Phi(r)=r$。剩余平方 Frobenius 是 $[-p]$，所以 $\bar r\in\mathbf F_q$。取 $\omega^2+\omega+1=0$，$\{r^2\}=\{1/(1-\omega),1/(1-\omega^2)\}$，从而 $r^4=-\omega^{\pm1}/3$。因 $24\mid q-1$，在数域中精确有
\[
 r^{q-1}=3^{-(q-1)/4},\qquad
 T=\frac{3^{-(q-1)/4}-1}{p}\in\mathbf Z_p,\qquad
 \widetilde S(r)=rT,\quad
 \bar T=-\tfrac14 q_p(3),\quad q_p(3)=\frac{3^{p-1}-1}{p}.
\]
最后用 $(q-1)/4=(p-1)(p+1)/4$ 及 $4\mid p+1$。

为记录真实下一位，设 $r_\sigma=\sigma r$ 为非分歧数域的算术 Frobenius 提升所给的根。$v=r^p/r_\sigma\in1+p$ 且 $v^4=3^{1-p}$，故 $\overline{(v-1)/p}=\bar T$。$\widetilde S$ 在这些点的正规化良模型上整，$S'=F^{(q-1)/2}$。泰勒展开给 $\widetilde S(r^p)\equiv\widetilde S(r_\sigma)=r_\sigma T\bmod p^2$，因为被扰动的余数是分歧点、导数模 $p$ 为零。于是前篇的 $\Psi=\overline{(\widetilde S(Y)^p-\widetilde S(Y^p))/p}$ 在四点均满足
\[
                 \Psi(\bar r)=\bar r^p\big(\overline{(T^p-T)/p}
                                                     +\bar T^2\big). \tag{1}
\]
包括 $\bar T=0$ 情况。这个值取自同一 $\Phi\bmod p^3$。

## 2　四份局部模数总阶大于全局次数

令 $d_0=(q+1)/2$, $m_0=(p-1)/2$。在良模型上以平移回原点的真实 LT 坐标 $x=X(Z-B)$ 写
\[
       Y(Z)=J_B(x)=r+a_2x^2+a_4x^4+\cdots,\qquad a_2\in
                         \mathcal O^\times .
\]
二张对合送 $B+(Z-B)$ 至 $B-(Z-B)$，且 $[-1]x=-x$，故级数为偶。简单分歧与 $p>3$ 付二阶首系数为单位。由乘法在 $B$ 固定，
\[
       \Phi(J_B(x))=J_B(x^q-px).
\]
减去 $r$，模 $(p^2,x^{q+1})$ 为零。确任一偶幂 $n\ge2$ 的展开，无 $p$ 项时最低次 $nq\ge2q$，恰一个 $p$ 项时最低次 $(n-1)q+1\ge q+1$，其它项被 $p^2$ 除。以 $t=Y-r$ 展开真实 $\Phi(r+t)-r$，代 $t=a_2x^2+O(x^4)$ 在偶级数中给整环同构。因而
\[
               \Phi(r+t)-r\equiv0\pmod{p^2,t^{d_0}} .
\]
这句话表示前 $d_0$ 个系数逐个模 $p^2$，不能先在未除 $p$ 的较弱精度上截断。把常数和 $(r+t)^q$ 的二项系数代回，在剩余点用 $r$ 仍记其剩余，则
\[
 S(r+t)\equiv r\bar T+
        r^q\sum_{m=1}^{m_0}\frac{(-1)^{m-1}}m(t/r)^{pm}
                                               \pmod {t^{d_0}}.       \tag{2}
\]
确对 $1\le k<d_0$，$\binom{p^2}k=(p^2/k)\binom{p^2-1}{k-1}$，后一因子模 $p$ 等于 $(-1)^{k-1}$。故整除 $p$ 后仅 $k=pm$ 的项留下，系数为 $(-1)^{m-1}/m$。特别若 $3^{p-1}\equiv1\bmod p^2$，四点各是 $S$ 的恰 $p$ 重根，其它 $2q-1-4p$ 根均单；否则四点不在零纤维，$2q-1$ 根全单。其它点由 $S'=F^{(q-1)/2}$ 验证。

$Y$ 与 $F$ 互素。在 $\mathbf F_p[Y]/(F^{d_0})$ 中令
\[
 \mathfrak L(V)=\sum_{m=1}^{m_0}(-1)^{m-1}V^m/m,\qquad
 S_0=\operatorname{rem}_{F^{d_0}}\!
       \left(Y^q\mathfrak L(Y^{p(1-q)}-1)\right).                  \tag{3}
\]
负指数只在此商中对 $Y$ 取逆，余式取次数 $<4d_0=2q+2$ 的唯一多项式。对任一根 $r\in\mathbf F_q$，模 $(Y-r)^{d_0}$ 有 $Y^q=r$，$Y^{p(1-q)}-1=((Y-r)/r)^p$。故 (2) 的四份局部数据同时给
\[
                             S=S_0+\bar T Y^q                         \tag{4}
\]
为 $\mathbf F_p[Y]$ 中的严格等式。确两边最高次数均 $<2q+2$，差被无重 $F$ 的 $d_0$ 次幂整除。这也证明 (3) 所得 $\deg S_0\le2q-1$，没有未定的高两个系数或插值常数。

## 3　完整原角的标定与纯组合

对真 $2\le i\le p$ 的 $L$ 部分，替换 $S_0\mapsto S=S_0+\bar T Y^q$ 在
\[
 (i-1)^{-1}\operatorname{Res}_0 Y^{-q}S^{1-i}\eta_b
\]
上只增加 $-\bar T\operatorname{Res}_0 S_0^{-i}\eta_b$。$i<p$ 时是 $-\bar T i f_i(b)$，在 $\Delta_i$ 下消失；$i=p$ 时是 $b\bar T$，在 $\Delta_1$ 下消失。求原换标修正 $E_b$ 用 $J(S)=S^{p-1}S'-Y^{p-1}(S')^p$ 的 $pk+k'-1$ 槽，$1\le k'<p$，定义详见 R1825.(1–2)。$i<p$ 所需的最高次数 $pi+p-2\le q-2$，完全不受所加 $\bar T Y^q$ 影响。$i=p$ 时 $J(S)-J(S_0)=(p-1)\bar T Y^{q+p-2}+O(Y^{q+p-1})$，所以 $E_b$ 仅增 $\bar T Y^{p-1}+O(Y^p)$，其 $T_p$ 的增量 $-b\bar T$ 再在 $\Delta_1$ 内消去，$T_1$ 不动。原共用偶函数 $V^\circ$ 在这些计算时仍须保留。

由此，R1825.(9) 的三行组合 $D_p(b)=b^2(b^2-1)J_p(b^2)$ 可在单次规定的商 $\mathbf F_p[Y]/(F^{d_0})$ 求 $S_0$ 后，完全用剩余域算术重建，不需求乘法提升或任何除 $p$ 后的待定系数。$S_0$ 可带非零 $Y^q$ 项，与 R1825 把该槽置零的 $U$ 仅差该槽及读取窗之外的项，两者给的实际校准值相同。该组合确来自 $O_4-bO_3/2+(3-2b^2)O_2/4$；其在原实支上的全称消失等价于R1826.§3 给出的明确共同因子整除，式 (3) 并未证明这一整除与否。root 逐项核真实四挠固定、二项式整除精度、四局部窗总长度及 Y 在商环取逆；没有从任意局部插值替换原同源。
