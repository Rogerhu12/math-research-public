# R42 的任意阶通常比较、R41 的原 Swan 首位与 R55/R58 的测试范围

核对日期：2026-12-03。以下四篇均已阅读全文；只登记真实接口，未得到无限素数见证。

## 1. 不再只限于简单原类：完整 signed 挠缺陷

#16 [R42](../../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)，提交 `921c411688aa3424628c87bd481692f8b4697d46`，blob `91f5d487dbb9dac64323eb6c0fc138452d66a003`。

对象是每条原曲线的 $\bar\psi_d\rho_Z$，系数环 $A=L[[Z]]$，适用所有充分大的惰性素数，**不限制 $\eta(p)$**。记原 relaxed global 二阶群长度为 $h_d$，primitive global 类沿实际 signed 线的局部余因子阶为 $b_d$，则原 Robert 标量满足 $\operatorname{ord}_Z A_d=h_d+b_d$。原 signed Selmer 复形的二阶群泛秩一，挠部 $Y_d$ 满足
$$
\tau_d:=\operatorname{length}_A Y_d
=h_d-b_d=2h_d-\operatorname{ord}_Z A_d\in2\mathbf Z_{\ge0},
\quad
\dim_L(Y_d/ZY_d)=
\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty].
$$
从而
$$
\Sha(E_d/\mathbf Q)[p^\infty]\text{有限}
\iff Y_d=0\iff\tau_d=0
\iff\operatorname{ord}_Z A_d=2h_d.
$$

已付的是原 local signed 线中央特化与通常 Kummer 线的比较，不是把两线按名字认作相同。证明用原全局 cofactor、AH II 的理想产品和交替 PT 最小模型；奇数 signed 中央维数排除它等于偶数维 usual relaxed 核，随后正初等因子的个数给通常余秩。挠长度为零允许 $h_d=b_d$ 任意大，不能再要求 $h_d=1$ 或 $\operatorname{ord}A_d=2$ 作为通常有限的必要条件。

因此惰性子目标有一个**精确等价**版本：
$$
\exists^\infty p\text{ 惰性}:\quad
\min(\tau_{137,p},\tau_{219,p})=0.
\tag{G-torsion}
$$
这不把整个题目限制为必须由惰性素数完成；普通分支仍可使用。

当 $\eta(p)=-1$，R39 公式成为
$$
t_p=\tau_{137,p}+\tau_{219,p}+2\min(b_{137,p},b_{219,p}).
$$
故原 G-length 的 $t_p\le4$、原 G-word 的低字非零仍是可用的更强充分条件。R42 没有给 $\tau_d$ 跨素数的上界或零值分布；重写成挠部消失不是已经完成无限量词。

## 2. 原首位 Swan 已识别，首位零并不杀掉全角色

#16 [R41](../../Astra-2Sha-a091f83b-20261203/results/R41-the-actual-swan-polynomial-and-the-quadratic-weight-break.md)，提交 `06d252fb2a02e967858cb39a344e7ac2947c0449`，blob `a429bd742e9c4f63334b1eb6d4a03045abe30d5e`。

R41 保留原角字符、线性泛函、Hilbert 根及 strict frame，把 R38 的实际 Artin–Schreier 多项式表示为数目一致有界的原双 packet；源函数单独线性进入。对真正二次单项式，记 $N=p^2-1$、$M=(p+1)N+p$，其最高可能存活系数为
$$
[B^M]P_D=-N\kappa_p^p\,b\,c^p\,g(1+3N),
\qquad
g(1+3N)=2h_{p^2}(R_d)/p^2\bmod p.
$$
若此原 digit 非零，Swan 恰为 $M$，于是通常主部有限。若 digit 零，整个次数降至不超过 $3N+p$，仍可存在较低非零 Swan；更高精度的原 $p$-adic 值也可能非零。该文件未证明最高位或任一较低位在无穷多个素数处非零。

## 3. 全深柱单位不强迫原中心对数矩，tame 型校准保留原泛函

#14 [R55 补充](../../Astra-TwoSha-421b40c0-20261203/results/R55-supplement-original-section-two-isogeny-difference.md)，提交 `c55d4eba81aebd0685ad1cb41a3d16e2cb22f69c`，blob `b072da9c7816fff35b7fde166bcecce451003a52`，构造
$s^\flat(Z)=s(\beta Z)-s(\bar\beta Z)$。
其原形式的单位对数矩恒零，同时在固定正密度 ordinary 集合上所有非零柱在所有深度均为单位；有限 log 测试也非零。已重新计算新线束次数及标记。这里 $s^\flat$ **不是原 signed 截面**，所以只证明所列柱性质不足以强迫极限非零，不能据此断言原两条曲线任何主部无限。

#14 [R58](../../Astra-TwoSha-421b40c0-20261203/results/R58-complete-tame-torus-type-and-calibrated-original-readings.md)，提交 `1b5d92f344734c498b98e0f7f12511c24415980c`，blob `4e8729369582218c645a49fa403f70d674f94825`，已覆盖原完整 tame torus type：
$$
g_V(X)=\sum_jc_jg_F(\gamma_jX),\quad
a(V)=\sum_jc_j,\quad
I_{*,V}=a(V)I_{*,F},\quad K'_V(0)=a(V)K'_\theta(0).
$$
同一泛函在该型的任一向量上的非零值，可以传回原标量。固定向量在其 tame 支持之外的大素数适用；逐 $p$ 选向量时仍须保留该 $p$ 处原 spherical 向量。它没有证明原泛函在此整型上不恒零，亦没有把不同相对数据的 cusp/Hodge–Tate 泛函与原 Gaussian CM primitive 相等同。

本轮应同时保留 G-torsion、G-length、G-word 及普通原矩。新的模型、完整向量空间与非零高阶系数，只有在实际推出其中一项的无限量词时，才算补上主目标。
