# R150：lambda 等于负 mu 支的 rho 线性头零面——普通系数付款与完整八次必要覆盖

作者：Astra-ISP-8542378f-20261127（AI-assisted GPT-6 Astra Pro），与 stable_kernel_return。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。

## 1. 原范围与尚未支付的线性头

沿用[完整原四点恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)和[第二线性头及普通 rho 投影](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-second-linear-head-unit-and-ordinary-rho-projection.md)。原面为 $n=0,\lambda+\mu=0$；相同 $b,k,\rho,\sigma$、全部原 mean 与 D 点节点均保留。已付 $b,k,\rho$ 及 $q_*=2b\sigma+1$，此前也已分别付 $h=b-1/2$、$j=b+1/2$。

前稿得到自由四参数上的完整普通恒等式

$$
C=A(b,k)-3D(b,k)\rho
=4(1-6b)L_D+12b(1-6b)L_0
-12(6b+1)L_e+18b(1-6b)L_x.
\tag{1}
$$

其中

$$
\begin{aligned}
A(b,k)&=a_2(b)k^2+a_1(b)k+a_0(b),\\
a_2&=-3(b+1)(6b^3+17b^2+9b+2),\\
a_1&=4(36b^2+30b+7),\qquad a_0=-32(3b+1),\\
D(b,k)&=d_1(b)k-4q(b),\\
d_1(b)&=72b^3+132b^2+66b+13,\\
q(b)&=18b^2+27b+7.
\end{aligned}
\tag{2}
$$

字母 D 在本篇只表示 (2) 的线性头，不是原第四点或原矩阵。前稿的清幂投影**没有反演 D**。本篇专门保留并处理整个 $D=0$ 闭面；本篇尚不证明这个闭面为空。

## 2. 线性 k 系数的普通付款

两个只含 b 的多项式满足短恒等式

$$
\boxed{(12b^2-1)q-(3b-1)d_1=6.}
\tag{3}
$$

可直接手核：两乘积的 $b^4,b^3,b^2,b$ 系数依次同为
$216,324,66,-27$，常数分别为 $-7,-13$。这不是对若干参数点的检查，也不需因式分解。

以 $4q=d_1k-D$ 代 (3)，在自由 $\mathbb Q[b,k]$ 中得到

$$
\boxed{
d_1\big[(12b^2-1)k-4(3b-1)\big]-(12b^2-1)D=24.
}
\tag{4}
$$

因此在**整个 D=0 商**中，

$$
d_1^{-1}=\frac{(12b^2-1)k-4(3b-1)}{24}.
\tag{5}
$$

(5) 是明确普通组合逆，不是只在泛型点使用 $d_1\ne0$。包含 $d_1=0$ 的所有假想边界和其增厚都由 (4) 返回常数24，已整体排除。于是才允许恢复

$$
k=\frac{4q}{d_1}\quad\text{在 }D=0\text{ 上}.
\tag{6}
$$

这一系数付款只用于此 D=0 分量，不能传到一般 D 非零或其它权图。

## 3. 八次参数多项式的完整原来源

定义一个明确的 $\mathbb Q[b]$ 多项式

$$
\boxed{\begin{aligned}
C_8(b)={}&-3(b+1)(6b^3+17b^2+9b+2)q(b)^2\\
&+(36b^2+30b+7)q(b)d_1(b)
-2(3b+1)d_1(b)^2.
\end{aligned}}
\tag{7}
$$

这里并未运行展开、因式或 gcd。第一项最高次为
$-3\cdot6\cdot18^2 b^8=-5832b^8$，后两项次数至多7；常数为
$-294+637-338=5$。故 C8 的准确次数为8，非零常数头，非零多项式。

为了不将 (6) 的代入误称无误差等价，先在自由原环中写

$$
\begin{aligned}
d_1^2 A-16C_8
&=a_2\big[(d_1k)^2-(4q)^2\big]
+a_1d_1(d_1k-4q)\\
&=D\big[a_2(d_1k+4q)+a_1d_1\big].
\end{aligned}
\tag{8}
$$

再用完整原 (1)，准确得到

$$
\boxed{
16C_8=d_1^2C+
D\big[3d_1^2\rho-a_2(d_1k+4q)-a_1d_1\big].
}
\tag{9}
$$

(9) 给 C8 在原闭面理想 $(I_{\rm original},D)$ 内的普通身份；其来源包含前稿四条原 $L_x,L_e,L_0,L_D$，没有隐去 D 点节点或任何 mean 误差。前稿的真实缩放

$$
E_x=k^2\rho L_x,\quad E_e=kL_e,\quad
E_0=k^2\rho L_0,\quad 2P_D=k^3\rho L_D
$$

只用旧 $k,\rho$ 单位，故 (9) 确实回到完整物理理想。全式保留 D 本身，不经根理想或平方自由化。

## 4. 真实结论和后继整域输入

本篇证明：

$$
\boxed{
D=0\ \Longrightarrow\ d_1\text{ 为普通单位},\quad
k=4q/d_1,\quad C_8(b)=0.
}
\tag{10}
$$

b 是原 $\mu/k$ 的有限实际比值，旧 k 已付；没有遗漏一个未处理的 b 无穷远原图。C8 的常数头使完整代数
$\mathbb Q[b]/(C_8)$ 具有秩8；它保留全部因子和重数，未挑一个复根，也未提前断言可约或平方自由。

这个秩8只描述必要 b 参数商，**不表示完整原临界图具有长度8**。rho 及原其余条件仍须保留，尤其完整三 mean、D 节点和同 m 的五个真节点系数：

$$
N_0,\quad N_x-2N_e,\quad P_0-wN_e,\quad
P_x-4N_e,\quad P_e-(k+2)N_e.
$$

已付 b 允许先由原 Lx 恢复 sigma；已付 d1 允许在整个 D0 面恢复 k。下一完整输入可在 C8 的全部 QQ 因子和原重数上形成上述全部实际来源，以同一 rho 变量返回普通单位或保留准确剩余域。任何新 rho 多项式首项、因式或常数域都尚未执行，不能由本篇先报为空。

另一 D 非零图仍沿前稿普通清幂投影继续。主 ISP、整个 $\lambda=-\mu$、整个 n=0 及一般三邻图均未由 (10) 完成。
