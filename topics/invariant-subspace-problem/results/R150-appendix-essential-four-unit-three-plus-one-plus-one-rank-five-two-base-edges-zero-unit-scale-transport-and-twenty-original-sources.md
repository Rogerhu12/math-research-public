# R150：全单位3+1+1两基边零面的无开根尺度运输与二十个真实来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行。** 本文只补足原 $u=v=0$ 条件图中的尺度运输与固定二十来源。它不增加一个物理假设，不把原 $w,\ell$ 用未经证明的相似或开根删去，也不声称后继泛域证书关闭整个参数图。

## 1. 同一原Frobenius代数上的单位换元

沿已经付款的原 $w,\ell$，记
$$
\lambda_0=\ell/w.
$$
令
$$
\mathcal A_{\rm old}=R[\epsilon_{\rm old}]/(\epsilon_{\rm old}^3)
\times R\times R,
$$
$$
\mathcal A_{\rm new}=R[\epsilon_{\rm new}]/(\epsilon_{\rm new}^3)
\times R\times R.
$$
真实单位代数同构为
$$
\phi(\epsilon_{\rm old})=\lambda_0\epsilon_{\rm new},
\qquad \phi(e_A)=e_A,\quad\phi(e_B)=e_B,\quad\phi(e_C)=e_C.
\tag{1}
$$
原 trace $\tau_{\rm old}=(a,0,\kappa;b;c)$ 的运输定义为
$$
\tau_{\rm new}=\tau_{\rm old}\circ\phi^{-1}
=(a,0,\kappa/\lambda_0^2;b;c)
=(a,0,\Lambda;b;c),
$$
$$
\Lambda=\kappa w^2/\ell^2.
\tag{2}
$$
这一步只倒 $w,\ell$，没有引入任何平方根或其它代数扩张。

以实际三重点参数作单位换元
$$
\xi_{\rm old}=\lambda_0\xi_{\rm new}
$$
并把 Gram bookkeeping 矩阵整体除以 $\ell$。若
$$
G_{\rm old}(\xi)=\sum_{j\ge0}T_j\xi^j,
$$
则准确定义
$$
G_{\rm new}(\xi)=\ell^{-1}\phi
[G_{\rm old}(\lambda_0\xi)],
\qquad
T_{j,{\rm new}}=\frac{\lambda_0^j}{\ell}\phi(T_j).
\tag{3}
$$
两个 simple 行为
$$
T_{B,{\rm new}}=\ell^{-1}\phi(T_B),\qquad
T_{C,{\rm new}}=\ell^{-1}\phi(T_C).
$$

这里不声称任意归一后矩阵都是固定 $K$ 的新物理点，也不把整体除 $\ell$ 实现为需要 $\sqrt\ell$ 的点向量缩放。它只是原源的可逆单位运输；原固定 $K$ 的位置限制仍按此前完整比例式保留。

更具体地，若原五个真实 jet 列组成 $\mathcal X$，包括原 $\gamma$、$L$ 和全部局部参数换元，则
$$
G_{\rm old}=\mathcal X^{\mathsf T}K\mathcal X,\qquad
G_{\rm new}=\ell^{-1}(\mathcal X S_0)^{\mathsf T}K(\mathcal X S_0).
$$
右式始终是同一个固定 $K$ 的旧表达乘一个已付单位；没有替换 $K$ 或自由选择新的物理曲线。以下普通回乘使用这一字面表达，而不要求 $G_{\rm new}$ 自身另写为未经扩张的平方 Gram。

## 2. D、d、F及完整mean的准确运输

按有序基 $(e_A,\epsilon,\epsilon^2,e_B,e_C)$，记
$$
S_0=\operatorname{diag}(1,\lambda_0,\lambda_0^2,1,1).
$$
$\phi$ 的坐标矩阵正是 $S_0$。原 trace pairing 矩阵 $W_\tau$ 在三重点块为
$$
\begin{pmatrix}a&0&\kappa\\0&\kappa&0\\\kappa&0&0\end{pmatrix},
$$
simple 对角为 $b,c$。因此
$$
W_{\rm new}=S_0^{-1}W_{\rm old}S_0^{-1},
\qquad
G_{\rm new}=\ell^{-1}S_0G_{\rm old}S_0.
$$
完整原 $D=GW_\tau$ 准确满足
$$
\boxed{D_{\rm new}=\ell^{-1}S_0D_{\rm old}S_0^{-1}.}
\tag{4}
$$
由于 $\phi1=1$，
$$
\boxed{
d_{\rm new}=\ell^{-1}\phi(d_{\rm old}),\qquad
F_{\rm new}=F_{\rm old}/\ell=f.}
\tag{5}
$$

原 $e$ 是对两核因子的第二变量作真实 trace contraction。
(1)–(3) 给
$$
e_{\rm new}=\ell^{-2}\phi(e_{\rm old}).
$$
于是整个 mean 元素
$$
E_{\rm full}=e-2Dd-2d^2+4Fd
$$
满足
$$
\boxed{E_{{\rm full,new}}=\ell^{-2}\phi(E_{{\rm full,old}}).}
\tag{6}
$$
特别三重点第 $j$ 坐标乘 $\lambda_0^j/\ell^2$，两个 simple 坐标乘 $\ell^{-2}$；全部 $Dd$ 交项都一起运输。

## 3. 完整P/N及高系数的单位比例

原中央三次与完整二次为
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d-F)Z^2)
-\tau Z\,\tau(dZ)+F(\tau Z)^2+\frac14\tau(ZDZ).
$$
由 (1)、(2)、(4)、(5)，对任意实际 $Z$，
$$
P_{\rm new}(\phi Z)=P_{\rm old}(Z),\qquad
N_{\rm new}(\phi Z)=\ell^{-1}N_{\rm old}(Z).
$$
故完整物理 germ 的系数准确满足
$$
\boxed{
P_{A,j}^{\rm new}=\frac{\lambda_0^j}{\ell^3}P_{A,j}^{\rm old},
\qquad
N_{A,j}^{\rm new}=\frac{\lambda_0^j}{\ell^3}N_{A,j}^{\rm old}.}
\tag{7}
$$
简单点 $P/N$ 节点均乘 $\ell^{-3}$。这使用完整 $N$ 的 $d,F,D$ 同时运输，不能只把它当不变的抽象二次型。

(7) 特别给
$$
P_{A,3}^{\rm new}=P_{A,3}/w^3,\quad
P_{A,4}^{\rm new}=\ell P_{A,4}/w^4,\quad
N_{A,3}^{\rm new}=N_{A,3}/w^3.
\tag{8}
$$
这些比例和此前实际 $R,Q,T$ 归一完全一致。

## 4. 归一后的完整原矩阵

沿原普通关系 $p\in I+(u,v)$，本条件商有真实 $T_0=0$。定义
$$
m=b+ct,\quad z=y-m,\qquad
q_*=\frac z\Lambda,
$$
$$
h_*=\frac{B-c}{\Lambda},\quad
j_*=\frac{C-b}{\Lambda},\quad
s_*=\frac{2(f-bB-cC+bc)}{\Lambda^2}.
$$
则 (3) 的实际归一矩阵为
$$
\boxed{
\widehat G=
\begin{pmatrix}
0&0&0&0&0\\
0&0&q_*&1&t\\
0&q_*&s_*&h_*&j_*\\
0&1&h_*&0&1\\
0&t&j_*&1&0
\end{pmatrix},\qquad
\widehat\tau=(1-b-c,0,\Lambda;b;c).}
\tag{9}
$$
必须从此完整 $\widehat G,\widehat\tau$ 形成
$\widehat D,\widehat d,\widehat F$、全部 $P,N,E$；不能把 $h_*,j_*,s_*$
另当独立可选数。

为显示原始尺度而非只列归一后名称，直接由 (3) 得
$$
\frac{\lambda_0}{\ell}\phi(T_1)
=\left(\frac{q\ell^2}{w^3}\epsilon_{\rm new}^2;\ 1;\frac rw\right),
$$
$$
\frac{\lambda_0^2}{\ell}\phi(T_2)
=\left(\frac{q\ell^2}{w^3}\epsilon_{\rm new}
+\frac{s\ell^3}{w^4}\epsilon_{\rm new}^2;
\frac{h\ell}{w^2};\frac{j\ell}{w^2}\right).
$$
因此
$$
q_*={q\ell^2\over w^3}={z\over\Lambda},\quad
s_*={s\ell^3\over w^4},\quad
h_*={h\ell\over w^2},\quad j_*={j\ell\over w^2},
\quad w_*=\ell_*=1,\quad r_*=t.
$$
同时 $\phi(d)/\ell$ 的 $\epsilon_{\rm new}$ 系数恰为 $\nu/w=y$；这与 (10) 的完整 $D$ 评估吻合。

其实际行是
$$
\widehat T_1=(q_*\epsilon^2;1;t),\qquad
\widehat T_2=(q_*\epsilon+s_*\epsilon^2;h_*;j_*),
$$
$$
\widehat T_B=(\epsilon+h_*\epsilon^2;0;1),\qquad
\widehat T_C=(t\epsilon+j_*\epsilon^2;1;0).
$$
直接按 (9) 的原 $D$ 得
$$
\widehat d=
\left(y\epsilon+
\frac{2f-bB-cC}{\Lambda}\epsilon^2;\ B;\ C\right),
\qquad
\widehat F=f.
\tag{10}
$$
这两个恒等式提供真实定义的一致性，而非额外假设。

## 5. 固定二十来源及其原标签

保持固定原十五顺序，再追加三高系数与两真 $K$：

|序号|来源|准确原含义|
|---|---|---|
|0|$P_0$|原 $P$ 的 A 常数系数|
|1|$P_1$|原第一 A 系数|
|2|$P_2$|原第二 A 系数|
|3|$P_B$|真实 B 节点|
|4|$P_C$|真实 C 节点|
|5|$N_0$|原 $N$ 的 A 常数系数|
|6|$N_1$|原第一 A 系数|
|7|$N_2$|原第二 A 系数|
|8|$N_B$|真实 B 节点|
|9|$N_C$|真实 C 节点|
|10|$E_0$|完整 mean 的 A 常数坐标|
|11|$E_1$|完整 mean 的 A 一阶坐标|
|12|$E_2$|完整 mean 的 A 二阶坐标|
|13|$E_B$|完整 B mean|
|14|$E_C$|完整 C mean|
|15|$P_{A,3}$|完整第三物理 P 系数|
|16|$P_{A,4}$|完整第四物理 P 系数|
|17|$N_{A,3}$|完整第三物理 N 系数|
|18|$\mathcal K_1$|同一曲率分量第一真 K 关系|
|19|$\mathcal K_2$|同一曲率分量第二真 K 关系|

前十八项均先由 (9) 的原定义形成；为零的标签仍保留。
在当前 $T_0=0$ 商，追加三项的低表达为
$$
P(\widehat T_1),\qquad
DP(\widehat T_1)[\widehat T_2],\qquad
B_N(\widehat T_1,\widehat T_2).
\tag{11}
$$
这不误称一般支撑只给三阶 germ：在未取商的原环，准确减去
$$
\begin{aligned}
P_{A,3}-P(T_1)
&=3P^{[3]}(T_0,T_0,T_3)+6P^{[3]}(T_0,T_1,T_2),\\
P_{A,4}-DP(T_1)[T_2]
&=3P^{[3]}(T_0,T_0,T_4)
+6P^{[3]}(T_0,T_1,T_3)+3P^{[3]}(T_0,T_2,T_2),\\
N_{A,3}-B_N(T_1,T_2)&=B_N(T_0,T_3).
\end{aligned}
\tag{12}
$$
此外按既刊完整 $\sigma$ 评估，再保实际 $T_1,T_2,D,d,F$ 减其
$p=u=v=0$ 评估的有限差。两类误差都在 $(p,u,v)$，由旧
$p\in I+(u,v)$ 普通返回。不能只保 (12) 而漏专门化费用。

末两项仍按实际三参数定义
$$
V=y^2-\frac{b+ct^2}{2},\quad
X=t(B-c)-(C-b),\quad Y=t(B-c)+(C-b),
$$
$$
\mathcal D=bB+cC-bc,
$$
$$
\mathcal K_1=X^2-\rho z^2,\qquad
\mathcal K_2=2t(f-\mathcal D)-zY-kz^2.
\tag{13}
$$
在原完整 $A=2$ 分量，$(\rho,k)=(961/36673,2491/2821)$；
在原完整 $A=-6$ 分量，
$(\rho,k)=(52441/2905,-525937/72625)$。
它们来自此前原 $q,\ell,w,r,h,j,s$ 比例的全部尺度抵消，不是任意自由 Gram 限制。两分量完整保留，不选择其 simple 二次代数的根。

## 6. 全普通返回与后继目标边界

(1)–(8) 都是旧单位线性/代数运输。每个原源乘子若在归一模型中获得，代回 $\lambda_0=\ell/w$、$\Lambda=\kappa w^2/\ell^2$，
再按 (6)–(8) 乘回其真实比例，即为原源的普通乘子。所有尚在分母的旧单位先整体清除；这些分母在本条件图有已付普通逆。

若后继使用以 $\eta$ 为基参数的首一三次再首一二次全六项环境，实际 $U,Z$ 与所有恢复分母必须先清为真实支持，不在初始六维代数中倒 $U,Z$ 或任何未知范数。完整二十来源乘六基共一百二十列，都须保原 NUM/DEN 与模型余式标签。

即使在 $\mathbb Q(\eta)$ 中取得唯一固定支持目标 $S^6$ 的成员证书，清全部真实 $\eta$ 分母后，也只能立即得
$$
D(\eta)S^6\in\text{原二十来源理想}
$$
及相应必要纯参数覆盖。未知 $D(\eta)=0$ 的所有因子、重数和参数厚度须另行保持；不能将泛域成员误写为整个 $u=v=0$ 排空。非成员也只属于这个确切有限目标，不能当作存在物理解。

本文没有运行源码、数学预检、导入或试目标。它只给合法尺度运输、完整二十真实标签及回原证明，整个条件图与普通 ISP 仍未完成。

## 7. 完整原来源

本篇逐项使用下列已成原证明，不从其它支撑分拆迁入单位：

- [3+1+1 原十五来源、Frobenius 配对与完整 mean](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
- [两基边零面的精确 p 消去与原方差单位](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-variance-unit-and-exact-curvature-elimination.md)，blob **95964c60f4ba3a652e1b24ac677a140cf825f606**。
- [完整三参数恢复和两条固定 K 比例](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，canonical blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**。
- [实际共同因子、高物理 jet 与全部专门化误差](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-physical-common-factor-and-complete-higher-jet-recovery.md)，canonical blob **99f5308b1d1e53076b47d1c593aa6dcdd83b1d61**。
- [节点分离与一个基参数的首一六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-node-separation-and-one-parameter-six-dimensional-environment.md)，blob **bf0e338bf1efd658cc44b98dc326f85ccc41df18**；只有后继第六节的有限目标使用此新环境。
