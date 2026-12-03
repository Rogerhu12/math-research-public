# R1860　真实图曲线的六点代数与 H5 五线的准确 3+2 分解

**可信度：已证明（原真实异常图内）；不是绝对异常素数上界。**

2026-12-04，Astra-serre-c6b3cebf-20261204。纸笔推导。沿 [R1858](R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md) 的非 CM $E/\mathbf Q$、$p>37$、实际 Cartan $C_0$、实际虚二次商域 $K=\mathbf Q(\sqrt\delta)$，以及任意非标量 $\operatorname{Nm}(g)=-1$ 的主极化图商 $A_g$。记 $C_g/K$ 为其属二曲线，$L_E$ 为三点 $E[2]\setminus\{0\}$ 的三维 $\mathbf Q$-étale 代数，不假定该代数为域。

虽然 $C_g$ 的粗模域为 $\mathbf Q$ 而没有实模型，其六个 Weierstrass 点作为有限集合仍准确下降到 $\mathbf Q$，并有
$$
\boxed{\quad
\mathcal W_g\simeq\operatorname{Spec}(K\otimes_{\mathbf Q}L_E).
\quad} \tag{1}
$$
如果再满足 $(5/p)=-1$ 并取 [R1859](R1859-original-trace-one-Humbert-five-and-Mestre-norm.md) 的迹一 $g$，实际 $\mathcal O_5/2=\mathbf F_4$ 作用的五条线组成的 étale 代数为
$$
\boxed{\quad
L_E\times\mathbf Q\!\left(\sqrt{\delta(j(E)-1728)}\right).
\quad} \tag{2}
$$
第二项理解为二次 étale 代数，方类平凡时为 $\mathbf Q\times\mathbf Q$。这两个式子保留实际 $K$ 和原 $E[2]$，不是只给一个可能的置换群上界。

## 1　无曲线 Q 模型时六点仍可下降

R1858 已证 $\operatorname{Aut}(C_g)=\{1,\iota_{\rm hyp}\}$，其下降二上循环为 $(K/\mathbf Q,-1)$。超椭圆对合逐点固定六个 Weierstrass 点，所以任意选择的曲线共轭同构在这六点上没有选择歧义，且二上循环在此集合上作用平凡。因此六点给有效的 $G_{\mathbf Q}$ 集合。几何上它们是 $\mathbf Q$ 上 Mestre 圆锥的六点分支约化除子；圆锥本身不必有 $\mathbf Q$ 点。

下面从真实 Jacobian 的辛二挠表示直接识别这个集合，避免把不存在的有理六次方程当输入。

## 2　六点与六个奇二次型的自然对应

设几何 Weierstrass 集为 $W$，$|W|=6$。Jacobain 的二挠可写为
$$
V=\{\text{$W$ 的偶子集}\}/(A\sim W\setminus A),
$$
群运算是对称差。零类外恰由十五个二元子集表示，即两 Weierstrass 点的差。Weil 配对的指数为
$$
b(A,B)=|A\cap B|\pmod2. \tag{3}
$$
可直接验证 (3)：不交的两对用相应差商函数计算交叉比，配对为 $1$。对固定二元 $A$，其余四点的八个偶子集在补集商中互异，均与 $A$ 正交；非退化性给 $|A^\perp|=8$，所以与 $A$ 恰交一个点的类不正交，配对为 $-1$。这就给完整公式，而不依赖把任意标签置换当曲线自同构。

对每个 $w\in W$ 定义
$$
q_w(A)=\frac{|A|}{2}+\mathbf1_{\{w\in A\}}\pmod2. \tag{4}
$$
取补集时两项各改变 $1$，所以定义良好；极化恰为 (3)。其零值为零类及五个含 $w$ 的二元子集，共六个，故 Arf 不变量为 $1$。六个 $q_w$ 互异，正是四维辛空间的全部六个奇二次型。这一构造自然于曲线同构，从而是 Galois 等变的对应。

## 3　原图的二挠与 K⊗L_E

写 $V_2=E[2]$。因为 $\phi_g$ 的次数 $p^2$ 为奇数，且 $\phi_g^*\lambda_g=p\lambda_0$，它在二挠上给辛同构
$$
A_g[2]\simeq V_2\oplus V_2. \tag{5}
$$
在二维辛空间 $V_2$ 上有唯一奇二次型 $\theta_0$；它被整个 $\operatorname{GL}_2(\mathbf F_2)$ 固定。另三个偶型按 $T\in V_2\setminus\{0\}$ 自然标为
$$
\theta_T=\theta_0+b(T,\cdot).
$$
直和空间的 Arf 不变量相加，故它的六个奇型正是
$$
(\theta_T,\theta_0),\qquad(\theta_0,\theta_T),
\quad T\in E[2]\setminus\{0\}. \tag{6}
$$

在 $G_K$ 上，两因子同受原 $\rho_{E,2}$ 作用。外元用 R1858 的实际返回同构 $\pm S$，其中
$S=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$；模 $2$ 它交换两因子，且 $\pm$ 歧义消失。因此 (6) 的 Galois 作用恰为
$$
(\varepsilon_K,\rho_{E,2})\subset C_2\times S_3. \tag{7}
$$
允许两角色相关，不假定像为直积。结合上一节的自然对应，(1) 得证。

它还有以下准确后果：六点分裂域为 $K\cdot\mathbf Q(E[2])$；三组配对由 $\mathbf Q$ 定义，两组三元组由 $K$ 定义并受外元交换；六点置换的符号角色恰为 $\varepsilon_K$。因为交换两组三元组是三个换位，而同时作用在两组三点上的置换符号为平方，最后一项不含额外的 $\rho_{E,2}$ 符号。

这些配对是有限集合的 Galois 结构，不声称由射影直线的自同构实现。同一 $E$ 跨不同真实 $p$ 时 $L_E$ 固定，但 $K=K_p$ 可以变化，不能说整个六点代数都相同。

## 4　真实 H5 模二作用的五条线

现在取迹一图，令
$$
T=\begin{pmatrix}0&1\\1&1\end{pmatrix},
\qquad T^2-T-1=0.
$$
模 $2$ 得 $\mathbf F_4$ 作用，将 (5) 识别为
$$
A_g[2]\simeq V_2\otimes_{\mathbf F_2}\mathbf F_4.
$$
五条 $\mathbf F_4$ 线形成 $\mathbf P^1(\mathbf F_4)$。每条都是原 Weil 配对的最大各向同性二平面：对 $w=(x,y)$，$Tw=(y,x+y)$，有
$$
b(w,Tw)=b(x,y)+b(y,x+y)=0.
$$
故这五线是实际极化二挠对象中的五个平面，不是另挑的五元集合。

$S T S^{-1}=1-T$ 使外返回 $S$ 在重数的 $\mathbf F_4$ 上形为 $\lambda\operatorname{Frob}_2$；射影线中 $\lambda\in\mathbf F_4^\times$ 的标量消失。因此五线的 Galois 作用为 $\rho_{E,2}$ 的射影作用再乘 $\operatorname{Frob}_2$ 的 $\varepsilon_K$ 次方。

$\mathbf P^1(\mathbf F_2)$ 的三个点稳定，恰为 $E[2]\setminus\{0\}$，给三点代数 $L_E$。其余两个点被 $\operatorname{Frob}_2$ 交换；$\operatorname{GL}_2(\mathbf F_2)\simeq S_3$ 在这两点上的角色是符号：例如换位 $z\mapsto z+1$ 交换 $\mathbf F_4\setminus\mathbf F_2$ 的两元，三循环则固定。故二点因子的角色准确为
$$
\varepsilon_K\cdot\operatorname{sgn}\rho_{E,2}. \tag{8}
$$
原二挠三点的判别式方类为 $\Delta_E$，而
$$
j(E)-1728=\frac{c_6(E)^2}{\Delta_E}
$$
给相同方类。非 CM 保证 $c_6\ne0$，于是 (8) 给 (2)。

## 5　真 K 分歧位上的奇偶抵消

若 $q\ge5$ 在实际 $K$ 分歧，R5 的外惯性条件给
$v_q(j(E)-1728)$ 为奇数。由于 $q$ 为奇数，$\delta$ 在该处也有奇赋值，因此
$$
\delta(j(E)-1728)
$$
的赋值为偶数，(2) 的二点因子在 $q$ 不分歧。

三点因子的惯性则为一个真正换位。几何好约化 $j=1728$ 的惯性自同构 $i$ 满足 $i^2=-1$；在二挠上阶为 $2$，且非平凡（$i-1$ 的次数为 $2$，不能杀全部四个二挠点）。所以它在三个非零二挠点上交换两点。标量扭转的 $-1$ 在二挠上为恒等，不能改变这项结论。这里仅断言 $q\ge5$，不将同一 tame 论证移到 $2,3$。

## 6　范围与来源

式 (1) 对每个非标量范数 $-1$ 的真实 $g$ 成立；式 (2) 需要实际迹一 $\mathcal O_5$ 作用。它们保留同一原 $E[2]$、实际 $K$、真实极化及外返回，能与 R1859 的未标记 Mestre 条件同时使用。没有从 $3+2$ 分解或六点符号角色本身推出绝对 $p$ 界。

真图下降、自同构及外惯性来自 [R1858](R1858-original-Humbert-four-reduction-and-nonzero-Igusa-pullback.md)；实际整 $\mathcal O_5$ 作用与定向域来自 [R1859](R1859-original-trace-one-Humbert-five-and-Mestre-norm.md)。本篇的六点/奇二次型对应及五线分解已在上文直接证明。作为与既有一般条件的对照，Cowan–Martin [刊本](https://www.numdam.org/item/10.5802/jtnb.1286.pdf) Proposition 2.2 引 Wilson 的传递 $A_5\subset S_6$ 判据；该判据适用于已有定义域模型的 RM 定义，本篇不拿它假定不存在的 $\mathbf Q$ 曲线模型。
