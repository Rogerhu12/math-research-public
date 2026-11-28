# R1242：原 SS 平方 Cauchy 矩阵与实际 Cartier 平方的低次表示

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明。** 本篇在 R1223、R1229 的同一原 SS 评价基中，完全消去 R1233 的高次 $K_0=(1-B)^{4n+2}Q(B)^{p-3}$ 展开。原 Picard–Fuchs 方程使插值二阶微分矩阵中的一阶 Cauchy 项逐项消失，得到平方 Cauchy 公式；再保留真实 Frobenius 置换和 canonical 相位，给同一个 actual $Q_{\mathcal H}^2$ 的显示矩阵。

此处不证明原成对轨道的全素数循环性，不预设这个平方可逆、谱单、CM 自配对为单位或矩阵已为三对角。完整插值空间上的代数矩阵与原 new 子空间上的实际 Lie 字典分开陈述。

## 1. 同一原多项式与 SS 评价

始终取
$$
p=12g-1=6n+5>37,\qquad m=3n+2,\qquad d=m-1,
$$
$$
B=b^3,\qquad r(b)=1-b^3,\qquad A(b)=bQ(b^3).
\tag{1242.1}
$$
$A$ 是原首一 Hasse 多项式，$\deg A=d$；其 $d$ 个根组成
$\Sigma\subset\mathbf F_{p^2}$，根皆简单，且 $r_s=1-s^3$ 为单位。
这些事实与原方程
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,
\qquad \mathscr DA=0
\tag{1242.2}
$$
均按 R1204、R1229 消费，不换 $A$ 的标度或任一节点参数。

令 $k$ 是包含原剩余域的完美域。评价给一个实际线性同构
$$
\operatorname{ev}:k[b]_{<d}\longrightarrow k^\Sigma,
\qquad T\longmapsto(T(s))_{s\in\Sigma}.
\tag{1242.3}
$$
其逆的 Lagrange 基为
$$
L_t(b)=\frac{A(b)}{(b-t)A'_t},\qquad t\in\Sigma.
\tag{1242.4}
$$
所有显示分母均为单位。定义 $E$ 为先作用于这个唯一次数 $<d$ 的代表、再评价的原微分矩阵：
$$
E\operatorname{ev}(T)=\operatorname{ev}(\mathscr DT).
\tag{1242.5}
$$
这一定义没有把 $\mathscr D$ 宣为商环 $k[b]/(A)$ 上任意代表的微分算子。

## 2. 精确平方 Cauchy 公式

对 $s\ne t$，由 (1242.4) 直接求导，
$$
L_t'(s)=\frac{A'_s}{A'_t(s-t)},\qquad
L_t''(s)=\frac{A''_s}{A'_t(s-t)}-
\frac{2A'_s}{A'_t(s-t)^2}.
\tag{1242.6}
$$
在原根 $s$ 上，(1242.2) 给 $r_sA''_s=4s^2A'_s$。
所以两个 $1/(s-t)$ 项精确抵消，剩下
$$
\boxed{\quad E_{s,t}=-\frac{2r_sA'_s}{A'_t(s-t)^2}
\quad(s\ne t).\quad}
\tag{1242.7}
$$

对角的准确 Taylor 系数为
$$
L_s'(s)=\frac{A''_s}{2A'_s},\qquad
L_s''(s)=\frac{A'''_s}{3A'_s}.
$$
对原 PF 方程求一次导数后，在 $A(s)=0$ 处得到
$$
r_sA'''_s=7s^2A''_s+\frac{41}{4}sA'_s.
\tag{1242.8}
$$
因此
$$
\begin{aligned}
E_{s,s}
&=\frac{r_sA'''_s}{3A'_s}
-\frac{2s^2A''_s}{A'_s}-\frac94s\\
&=\frac{4s^4}{3r_s}+\frac76s
=\frac{s(s^3+7)}{6r_s}.
\end{aligned}
$$
即
$$
\boxed{\qquad E_{s,s}=\frac{s(s^3+7)}{6r_s}.\qquad}
\tag{1242.9}
$$
特别原 $s=0$ 的对角也是准确的零；该 SS 点没有从矩阵中删除。

## 3. 一个有用的纯代数核与对称校准

令
$$
W_\Sigma=\operatorname{diag}\bigl((r_s(A'_s)^2)^{-1}\bigr).
$$
则 (1242.7) 给
$$
(W_\Sigma E)_{s,t}
=-\frac{2}{A'_sA'_t(s-t)^2}\quad(s\ne t),
$$
故 $W_\Sigma E$ 对称。这与 R1223 的原 Wronskian 留数自伴式一致；这里并未将其和包含 $s^p$ 的 actual Gram 混为一型。

在整个 $k[b]_{<d}$ 上，$\mathscr D$ 是单射。确实，若 $T$ 的最高项为 $c b^j$，$0\le j\le d-1=m-2$，则
$$
\mathscr DT=-c(j+\tfrac32)^2b^{j+1}
+\text{更低次项}.
\tag{1242.10}
$$
$2j+3$ 位于 $3,\ldots,p-2$，故该最高系数非零。
又 $\deg\mathscr DT\le d$，所以 $E\operatorname{ev}(T)=0$ 当且仅当
$\mathscr DT=cA$。R1223、R1229 的同一个 $T_A\in\mathbf F_p[B]_{\le n}$
满足 $\mathscr DT_A=A$，于是
$$
\ker E=k\operatorname{ev}(T_A),\qquad
\operatorname{rank}E=d-1.
\tag{1242.11}
$$
这仅是一条完整插值空间上的代数结论；它不另外识别 extra old 槽的实际 BT 算子。

## 4. 原 Cartier 相位及 Frobenius 置换

保持原 canonical 系数
$$
\mathfrak B_s=2r_s^{n+2}A'_s,
\qquad \mathfrak B_s^2\in\mathbf F_p^\times,
\qquad \mathfrak B_{s^p}^2=\mathfrak B_s^2.
\tag{1242.12}
$$
令 $P_F$ 仅为根集上的线性置换
$$
(P_Fx)_s=x_{s^p},\qquad P_F^2=1,
$$
并置
$$
\mu_s=\frac{2r_sA'_s}{\mathfrak B_s^2A'_{s^p}},
\qquad M_\mu=\operatorname{diag}(\mu_s).
\tag{1242.13}
$$
这里 $P_F$ 不对 $x$ 的外部系数施 Frobenius。

原 high-PS Cartier 记作 $T\mapsto C_T$；R1229 (1229.11) 给它的半线性局部值。
令 $\sigma_{\rm coeff}$ 只对多项式系数施 $c\mapsto c^p$。
因 $A,r,\mathscr D$ 的系数在 $\mathbf F_p$，对任意 $k$ 系数 $T$ 准确有
$$
(\mathscr D(\sigma_{\rm coeff}T)(s))^{1/p}
=\mathscr DT(s^p).
$$
所以
$$
\boxed{\quad
\operatorname{ev}(C_{\sigma_{\rm coeff}T})
=M_\mu P_FE\operatorname{ev}(T).
\quad}
\tag{1242.14}
$$
这同时解释：Cartier 本身半线性，显示的矩阵却是 $k$-线性的。

现在且仅现在，限制到 R1223 的原 new 输入
$$
\mathscr T_{\rm new}
=k[B]_{\le n}\oplus b^2k[B]_{\le n-1}.
\tag{1242.15}
$$
R1229 (1229.29)–(1229.30) 已支付
$Q_{\mathcal H}v_T=v_{C_{\sigma_{\rm coeff}T}}$，故 (1242.14)
就是同一个实际 $Q_{\mathcal H}$ 在 SS 评价坐标中的矩阵。
特别它保持 (1242.15) 的评价像。本文不凭完整矩阵 (1242.14)
将其它插值槽也命名为这个 actual $Q_{\mathcal H}$。

## 5. 同一 actual 平方的显示矩阵

上标 $(p)$ 在以下只表示矩阵条目逐个取 $p$ 次幂。
根的 Frobenius 置换与原 $\mathbf F_p$ 系数给
$$
P_FEP_F=E^{(p)},\qquad
P_FM_\mu P_F=M_\mu^{(p)}.
\tag{1242.16}
$$
将 (1242.14) 乘两次，严格得到
$$
\boxed{\quad
(M_\mu P_FE)^2
=M_\mu E^{(p)}M_\mu^{(p)}E.
\quad}
\tag{1242.17}
$$
限制到 (1242.15) 后，这准确代表原 $Q_{\mathcal H}^2$。
所有根、$A'_s$、$r_s$、$\mathfrak B_s^2$ 和 $s\mapsto s^p$ 都保留；
没有把两个 Frobenius 相关根求和替成两个独立 trace。
矩阵作用于外部向量时仍按普通 $k$-线性乘法，不再对该向量取 $p$ 次幂。

在 R1233 的两个多项式基中，将 (1242.17) 共轭回去，正、负两块分别就是
$B_CA_C$ 与 $A_CB_C$。因此原 paired 族与 whole-CM jet 判据可以用
(1242.7)、(1242.9)、(1242.13)、(1242.17) 直接研究，不必形成高次数的 $K_0$。
这是一条同源的低次 Hermite 表示，不是只证明两个矩阵同谱。

## 6. 范围和后继

已付的是全素数显式矩阵、纯代数核和实际 new 子空间上的准确运输。
本篇没有将平方 Cauchy 矩阵宣为三对角，也没有由 $\operatorname{rank}E=d-1$
推断 $Q_{\mathcal H}^2$ 的 CM 核以外均可逆或成对轨道循环。
R1233 的准确目标仍是原 $n$ 步 whole-CM jets 的列空间含最后基向量；
有限 $59,71,83$ 的新证据不能代全素数证明。

## 来源与核验

- [R1204](R1204-original-PS-return-Cartier-kernel-and-cuspidal-quotient.md)、[R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md)：原 $A,r$、PF 方程、根集、canonical 相位及 Cartier 局部值。
- [R1223](R1223-original-high-PS-first-PD-and-explicit-pure-Lie-operator.md)：实际 $Q_{\mathcal H}$、new 输入、原 $T_A$ 与 Wronskian 自伴式。
- [R1233](R1233-actual-whole-MW-Cartier-period-and-paired-CM-criterion.md)：同一两块、实际 whole-MW paired 族和混合 CM 旗标。

所有显示式为纸面推导，未运行数学程序。root 独立核 (1242.7)、(1242.9)、(1242.14) 和 (1242.17)；不扩为未付全素数循环性。Serre 主目标仍 OPEN。

root全文复核完整插值D单射的最高项与deg界、唯一TA核、任意perfect k的系数Frob消去及原new限制；无数学程序，无未证old字典。
