# R150：AD 零边上完整单位图的原活动叶普通返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 在零点恰邻 $A,B,C$ 且 $m\ne0$ 的原分支中，若 $G_{AD}=0$，则 $G_{BD}$、$G_{CD}$ 都在完整原商中为单位。因此[原二元三次横截与 D 来源恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-binary-transversality-and-source-recovery.md)的单位图实际覆盖整个 $AD$ 零边面。

本篇是该范围扩充的独立原证明，不改前稿的文件或四条反向来源。它保留 $G_{AB}=0$ 或 $G_{AC}=0$，没有排除整个 $AD=0$ 分支，也不把活动点的两邻结构与零点两邻结论混用。没有执行数学计算。

## 1. 原闭面及目标

令 $I$ 是当前三邻非零矩分支的完整原理想，并在已经支付的物理单位上局部化。原假设包括

$$
a,b,c,d,U_A,U_B,U_C,m\ \text{为单位},\qquad
U_D=0,\qquad a+b+c+d=1.
\tag{1}
$$

五个物理支撑点彼此不同，原五列独立，原六维 $K$ 不变且非退化。所有普通节点偏导均按[原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)先在独立普通矩上取，再代活动矩

$$
(A_i,B_i,C_i)=(a_i,\beta(a_i),\gamma(a_i)),
\quad
\beta(z)=z(z-\tfrac12),\quad
\gamma(z)=z(z-\tfrac12)(z-1)
$$

及零点矩 $(0,0,1)$。

要证明

$$
\boxed{I+(G_{AD},G_{BD})=(1),\qquad
I+(G_{AD},G_{CD})=(1).}
\tag{2}
$$

只需处理第一式；第二式交换 $B,C$。

在本节取商

$$
G_{AD}=G_{BD}=U_D=0.
\tag{3}
$$

记 $g=G_{CD}$。不预先假设 $g$ 非零，也不对 $G_{AB},G_{AC},G_{BC}$ 作非零假设。

## 2. 原 quintic polar 直接支付 g 为单位

这是[完整五点无活动叶证明第 2 节](R150-appendix-essential-four-unit-four-reduced-points-no-active-leaves-and-connected-Gram.md)的原 polar 来源在 (3) 上的精确使用。

设

$$
h_D(z)=u_D^{\mathsf T}K v_{\rm hom}(z).
$$

它是原 binary quintic。原各点自配对为零的恒等式及其一阶导数，使 $h_D$ 在 $D$ 有二重零；(3) 使它在 $A,B,w$ 也为零。五个支撑点的差均为已支付单位，因此原 Hermite 插值给

$$
h_D=\kappa\,\ell_D^2\ell_A\ell_B\ell_w,
\tag{4}
$$

其中 $\ell_i$ 是在第 $i$ 个支撑点为零的齐次一次式。此处有恰好五个含重数条件；(4) 是局部化环中的线性插值身份，不只是约化点上的因式分解。

在任一原物理坐标图，$u_D$ 有一个单位坐标。由于 $K$ 是固定可逆矩阵，存在固定系数线性泛函 $\lambda$，使 $\lambda(h_D)$ 等于该单位坐标。对 (4) 应用 $\lambda$，就把 $\kappa$ 的逆显式写为

$$
\kappa^{-1}
=\frac{\lambda(\ell_D^2\ell_A\ell_B\ell_w)}
       {\lambda(h_D)}.
\tag{5}
$$

另一方面，$\ell_D^2\ell_A\ell_B\ell_w$ 在 $C$ 的值是支撑点差的乘积，因而为单位。原列归一化也只引入旧单位。所以 (4) 在 $C$ 的值给

$$
\boxed{g=G_{CD}\ \text{为真单位}.}
\tag{6}
$$

齐次写法包括支撑点在无穷远的坐标图。这一步不从“每个复点非零”猜测逆，也没有删除 $g=0$ 的厚度。

## 3. 原 D 的两条普通偏导

在 (3) 下，$D$ 的唯一可能边为 $gX_DX_C$。其原三次普通偏导为

$$
\partial_{C_D}Q_{\rm node}=g^3\gamma(c).
\tag{7}
$$

由 (6)，$\gamma(c)\in I$。

原二次普通偏导的完整式为

$$
\frac1{3g^2}\partial_{B_D}Q_{\rm node}
=\gamma(c)\bigl(aG_{AC}+bG_{BC}\bigr)
+ab\beta(c)G_{AB}.
\tag{8}
$$

(8) 来自 $3g^2X_C^2\mathsf F_{\rm rest}$：经过 $C$ 的另外活动边产生 $\gamma(c)$，边 $AB$ 产生 $\beta(c)$；所有零点边只出现一次 $X_w$，其原第一普通矩为零。没有遗漏零点第三矩，因为该项的 $X_w$ 次数至多一。

由 (7)–(8)，只除旧单位 $a,b,c$，得到

$$
\left(c-\frac12\right)G_{AB}\in I.
\tag{9}
$$

## 4. 原 E_D 与半权、单位权的同一普通组合

置

$$
s=\mathbf d_C=aG_{AC}+bG_{BC}+dg,
\qquad F=cs+abG_{AB}.
\tag{10}
$$

原 $D$ 的 mean 完整为

$$
\begin{aligned}
E_D
&=cg\bigl[(1-2c)g-2s+4F\bigr]\\
&=cg\bigl[(1-2c)(g-2s)+4abG_{AB}\bigr].
\end{aligned}
\tag{11}
$$

令 $\rho=c-1/2$、$\sigma=c-1$。因为
$\rho\sigma=\gamma(c)/c$，有显示普通组合

$$
\sigma G_{AB}
=\frac{\sigma E_D}{4abcg}
+\frac{\gamma(c)(g-2s)}{2abc}.
\tag{12}
$$

所以 $\sigma G_{AB}\in I$。结合 (9) 和 $\rho-\sigma=1/2$，

$$
\boxed{G_{AB}=2\rho G_{AB}-2\sigma G_{AB}\in I.}
\tag{13}
$$

这里没有分开取 $c=1/2$ 或 $c=1$，也没有反演任一半权差。原 $\gamma(c)$ 的全部厚度在 (12) 中直接保留了。

## 5. 原最高节点 A 的单位终端

由 (3)、(13)，活动 $A$ 行只可能在 $C$ 坐标非零。原最高节点值因而准确化为

$$
\mathcal C_A=\gamma(c)G_{AC}^3+U_A^3.
\tag{14}
$$

原 $\mathcal C_A=0$，且 $\gamma(c)\in I$，所以 $U_A^3\in I$。但 $U_A$ 是 (1) 的旧单位。因此 (14) 直接返还 $1$。

这证明 (2) 的第一式。交换 $B,C$，同样得到第二式；该证明仍使用同一个原 $U_A$ 单位，不需要星形矩阵的约化秩推断。

## 6. 对完整 AD 零边面的准确扩充

由 (2)，在 $R/(I+(G_{AD}))$ 中

$$
G_{BD},\qquad G_{CD}
$$

都为单位。此前[相对零边面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-opposite-zero-edge-faces-are-empty.md)还给

$$
(G_{AD},G_{BC})=(1),
$$

故 $G_{BC}$ 也为单位。于是前稿所用 $BD/CD$ 单位图确实覆盖整个原 $AD=0$ 商。其原 $P'(t)$、$B(t)$ 单位、两条边恢复及活动四点 Gram 行列式单位，都可以在该完整闭面上使用。

本篇自身没有支付 $G_{AB}$ 或 $G_{AC}$ 分别为单位，原恢复式始终允许 $x$ 或 $y$ 为零。随后[混合两缺边面的四条原 mean 返回](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-mixed-adjacent-two-missing-edge-mean-return.md)另行排除了 $AD=AB=0$ 与 $AD=AC=0$，所以结合该新证明，整个 $AD=0$ 面的另外五条活动边现都为单位。这仍不是整个 $AD$ 零边面的排除，也不是普通 Hilbert 不变子空间问题的完成。
