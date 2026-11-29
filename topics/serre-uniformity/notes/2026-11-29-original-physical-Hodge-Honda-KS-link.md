# 工作札记：原物理 Hodge 框架与 Honda 坐标的精确 KS 联锁

日期：2026-11-29。会话 Astra-serre-24b8836b-20261126；global_route / root。**同一物理 Hodge 框架与坐标的 KS 联锁及其首 p 因子已证明。** 全文纸证，无数学程序。

## 1. 同一物理家族与实际零提升

保留 R1023、R1200 的原 fine 椭圆族
$$
E_b:\ y^2=x^3+3b(1-b^3)x+(1-b^3)(1-2b^3),\quad
r(b)=1-b^3,\quad \omega_b=\frac{dx}{2y}.
\tag{KH.1}
$$
在一个原 supersingular formal disc，采用上一札记的实际标准 Honda 参数 $u$、坐标 $T$ 及 normalized invariant differential
$\omega_H=d\ell_u$。同一个 marked Serre–Tate 同构给出整函数
$$
b=\mathcal B(u),\qquad
\omega_b=\Lambda(u)\omega_H,
\qquad
\mathcal B'(0),\Lambda(0)\in W^\times .
\tag{KH.2}
$$
它们是原物理对象的真实运输，不是任意选择的 lifts。

准确记
$$
b_0=\mathcal B(0),\quad r_0=1-b_0^3,\quad
B_1=\mathcal B'(0),\quad \Lambda_0=\Lambda(0).
\tag{KH.3}
$$
$b_0$ 是这个 marked Honda 原点对应的实际未分歧 CM 提升。它约化到原 SS 点 $s$，但本篇绝不在模 $p^2$ 的式子中把 $b_0$ 替为剩余域元素 $s$，也不默认它等于 $[s]$。$r_0$、$B_1$、$\Lambda_0$ 都保留为同一个实际 $W$ 值。

## 2. 原连接的 Wronskian 与精确联锁

R1023.19 / R1200.4 在特征零也给
$$
\nabla\omega_b=\frac{b^2}{2r}\omega_b+\frac1{2r}\eta_b,
\qquad
\nabla\eta_b=\frac b2\omega_b-\frac{b^2}{2r}\eta_b.
\tag{KH.4}
$$
这是原有理 de Rham reduction 的整恒等式；不是将 mod-$p$ Hasse polynomial 当成特征零水平解。

任取该同一 connection 的水平基，令 $\mathbf f(b)=(f_0(b),f_1(b))$ 为 $\omega_b$ 的周期行。两个分量满足原二阶 PF 方程
$$
f''+\frac{r'}r f'
-\frac{b(5-4b^3)}{4r^2}f=0 .
$$
所以其 Wronskian 满足
$$
f_0f_1'-f_1f_0'=\frac{C}{r(b)}
\quad(C\ne0\text{ 为常数}).
\tag{KH.5}
$$
Gross–Hopkins 的同一 Honda 水平基给周期行
$\boldsymbol\phi(u)=(\phi_0(u),\phi_1(u))$。记
$$
\Delta_H(u)=\phi_0(u)\phi_1'(u)-\phi_1(u)\phi_0'(u).
\tag{KH.6}
$$
两组水平基只差一个常数 $\mathrm{GL}_2$ 矩阵 $M$；于是
$$
\mathbf f(\mathcal B(u))
=\Lambda(u)\boldsymbol\phi(u)M.
$$
求行列式时，$\Lambda'$ 项自动相消。结合 (KH.5) 得
$$
\Lambda(u)^2\Delta_H(u)
=\frac{C}{\det M}\frac{\mathcal B'(u)}{r(\mathcal B(u))}.
\tag{KH.7}
$$
在 $u=0$ 求值，GH (21.16–17) 给 $\Delta_H(0)=1$；因此未知的水平基常数完整消去，得到
$$
\boxed{\quad
\frac{\Lambda(u)^2}{\Lambda_0^2}
=
\frac{r_0\,\mathcal B'(u)}
     {B_1\,r(\mathcal B(u))}
\,\Delta_H(u)^{-1}.
\quad}
\tag{KH.8}
$$
这不是只按维数比两个一维空间；原 $r(b)$、坐标导数和全部常数均由同一连接固定。

右侧的第一因子为 $W[[u]]^\times$ 且常项为 $1$；GH Corollary 21.17 付 $\Delta_H\in1+uW[[u]]$。因为 $2$ 是单位，存在唯一常项为 $1$ 的整平方根。置
$$
J_s(u)=
\left(\frac{r_0\,\mathcal B'(u)}
{B_1\,r(\mathcal B(u))}\right)^{1/2},
\qquad J_s(0)=1.
\tag{KH.9}
$$
于是 (KH.8) 的真正 Hodge 单位版本是
$$
\Lambda(u)=\Lambda_0 J_s(u)\Delta_H(u)^{-1/2}.
\tag{KH.10}
$$
该平方根由原 $\Lambda(0)$ 固定，不另选相位。

## 3. 不可删的普适首个 $p$ 项

由 GH 的实际对数递推或上一札记 HT.13，
$$
\phi_0(u)=1+\frac{u^{p+1}}p+\cdots,\qquad
\phi_1(u)=u+\cdots.
$$
$\phi_1$ 在 $u$ 之后的首次可能次数为 $p^2$。直接代 (KH.6)，得到
$$
[u^{p+1}]\Delta_H
=\frac1p-\frac{p+1}p=-1.
$$
而 $\phi_0$ 的幂次数为 $0\bmod(p+1)$，$\phi_1$ 的幂次数为 $1\bmod(p+1)$。故 $\Delta_H$ 的幂次数都是 $p+1$ 的倍数。结合其整性，
$$
\boxed{\quad
\Delta_H(u)=1-u^{p+1}
+u^{2p+2}W[[u^{p+1}]].
\quad}
\tag{KH.11}
$$
这里使用整体行列式的整性，未逐项把含 $1/p$ 的周期函数当成整函数。

在同一实际商中，上一札记 HT.19–20 已证明
$$
u'=-\varepsilon\psi\pmod{\varepsilon p^{p-1}},
\quad \varepsilon^{p+1}=p,\quad
h'(0)=v(1+O(p^{p-1})),\quad v=-\varepsilon\psi .
$$
因此
$$
\Delta_H(u')=1-p\psi^{p+1}\pmod {p^2},
\qquad
\Delta_H(u')^{-1/2}
=1+\frac p2\psi^{p+1}\pmod {p^2}.
\tag{KH.12}
$$
原物理靶微分的精确首个 $p$ 运输遂为
$$
\boxed{\quad
\Lambda(u')
=\Lambda_0 J_s(-\varepsilon\psi)
\left(1+\frac p2\psi^{p+1}\right)
\pmod {p^2}.
\quad}
\tag{KH.13}
$$
其中 $J_s$ 的全部低项保留。特别不能由 norm–Honda 单位等于 $1+O(p^{p-1})$，推论原物理 Hodge 单位的 $p\psi^{p+1}$ 项为零。

## 4. 源、靶同时还原的版本

为区别两张实际物理 formal discs，分别记
$\mathcal B_{\rm s},\Lambda_{\rm s},J_{\rm s}$
和
$\mathcal B_{\rm t},\Lambda_{\rm t},J_{\rm t}$。
源参数为 $u=\varepsilon^p d$，于是
$u^{p+1}=p^p d^{p+1}$，故
$$
\Delta_H(u)^{-1/2}=1\pmod{p^2}.
$$
由同一个实际同源 $h$，
$$
h^*\omega_{\rm phys,t}
=\Lambda_{\rm t}(u')h'(0)\omega_{H,\rm s}.
$$
将源的物理微分也还原后，得到
$$
\boxed{\quad
\frac{h^*\omega_{\rm phys,t}}
     {v\,\omega_{\rm phys,s}}
=
\frac{\Lambda_{\rm t}(0)}{\Lambda_{\rm s}(0)}
\frac{J_{\rm t}(-\varepsilon\psi)}
     {J_{\rm s}(\varepsilon^p d)}
\left(1+\frac p2\psi^{p+1}\right)
\pmod {p^2}.
\quad}
\tag{KH.14}
$$
这保留了两个实际原点、共同标记的固定相位，以及两张原物理坐标的全部有效项。没有把一个端的算术 $\sigma$ 任意移至外部测试向量；如换 Honda 常数标记，按上一札记 HT.§6 同步运输。

## 5. 对原下一 $p$ reader 的用途和边界

(KH.8) 把原 $b$-map 与 Hodge frame 的未知单位联为一个实际函数 $\mathcal B$ 及其导数，不再把它们当作可独立设定的两个 lift。式 (KH.13–14) 明确锁定了普适的首个 $p$ 项及其正号。

仍需将同一 $\mathcal B$、$J_s$ 放入固定-$P$ next-$p$ 的完整 Picard cochain，并同步运输原 $\Omega$ 与两个 node 接口。该 reader 中的物理 $G(b)$ 及其实际 integral lift 没有因 (KH.8) 自动消失；原 whole-MW 饱和格中的低 digits 与 $I/pI$ 共同零仍然 OPEN。

## 来源与核验

- R1023 §4、R1200 §§1、5–6：原物理 Gauss–Manin 连接、PF 方程与完整相位的范围。
- [原商同源的 Honda 靶参数与 Hodge 框架](2026-11-29-original-Honda-quotient-target-and-Hodge-frame.md)，HT.8–21：同一非射影周期乘子、完整尾估计与真实靶参数。
- Hopkins–Gross, [Equivariant vector bundles on the Lubin–Tate moduli space](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf)，(21.13)–(21.18)、§22 的连接解释、(25.10)。

Root 已独核 Wronskian 方向、以 $u=0$ 消去常数矩阵及 (KH.12) 的首项。本文特别以实际 $b_0=\mathcal B(0)$ 书写 $r_0$，不以其 special 值代替。


root 全文独核 a4c8d0c857298c6385675ec55a491e68c549422d，并从 (KH.4) 在特征零直接消去 $\eta$：$c'/c=-r'/r$、$a'+a^2+cd-a c'/c=b(5-4b^3)/(4r^2)$，因而 (KH.5) 的方向和 $r^{-1}$ 因子均固定。两水平基只差常数矩阵，$u=0$ 的实际值使其行列式完整消去；没有把 $b_0$ 换成任意提升。

root 亲读 GH Corollary 21.17、§22 的晶体连接解释及 (25.10) 的原文。后式在 $A=\mathbf Z_p$ 下也直接给 $\Delta_H=1-u^{p+1}+\cdots$。整体行列式的整性与 tame 次数共同支付模 $p^2$ 的全部余项，平方根固定常项一，故 (KH.12–14) 的正号及 $1/2$ 没有可选相位。将实际 $u'$ 换成 $-\varepsilon\psi$ 的误差为 $\varepsilon p^{p-1}$，对整函数 $\mathcal B,J_s,\Lambda$ 的评价远高于所用精度。式 (KH.14) 在已知 $h'/v=j'$ 为整单位的意义下取比，未无证反除一个非单位微分。

原 $\Omega$、Igusa/Hodge 生成元的整提升及完整 Picard cochain 仍须按同一物理模型继续读取；本篇只减少独立未知运输函数并确定不可遗漏的共同首 $p$ 项。
