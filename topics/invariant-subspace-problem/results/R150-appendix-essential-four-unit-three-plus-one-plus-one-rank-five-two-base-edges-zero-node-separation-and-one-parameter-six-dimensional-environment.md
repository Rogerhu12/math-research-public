# R150：全单位3+1+1两基边零面的节点分离、对称头排除与一参数六维普通环境

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学执行、零试算。** 本文继续原 rank H5、全单位 $3A+B+C$ 支撑的条件图 $u=v=0$。在前稿整个节点线性退化面排除之后，原两个 $N$ 节点给新的完整对称压缩。

本篇证明本条件图中
$$
1-2B,\quad1-2C,\quad B-C,\quad\eta-1,\quad2-3\eta
$$
均为单位，其中
$$
\eta=\frac{\Lambda t}{(1-2B)(1-2C)}.
$$
随后将同一实际 $B,C,t$ 恢复到一个以 $\eta$ 为唯一基参数的**首一三次再首一二次**环境。初始代数确有六项自由基；原实际单位只在其后保持为支持局部化，不反演它们的范数，不删任何参数纤维。

这不是 $u=v=0$ 已空的结论。剩余原 $E_1,N_2,\tau E,P_{A,3},P_{A,4},N_{A,3}$、两个真 $K$ 以及全部高物理系数，仍是该全环境中的实际来源。

## 1. 原来源与已付范围

记
$$
\mathscr R_0=\mathscr R/(I+(u,v)).
$$
所有记号沿用原实际 $3+1+1$ 模型：
$$
f=F/\ell,\quad B=B_0/\ell,\quad C=C_0/\ell,\quad
t=r/w,\quad\Lambda=\kappa w^2/\ell^2,\quad y=\nu/w.
$$
引用：

- [完整三参数实际模型与两真K](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**；
- [整个F零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-entire-F-zero-ordinary-exclusion.md)，blob **144d55cdfb5b639a89f4cceb51ead1a4a097cac9**；
- [第三N、六节点与两真K低次相容](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-third-N-node-and-fixed-K-low-degree-compatibility.md)，blob **50820c33e71d709f9a8e1197a4732566a97d94b3**；
- [整个节点线性退化面排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-entire-node-linear-degeneracy-exclusion-and-three-parameter-recovery.md)，blob **93611be4b7c2a3b930cf295ef3bc682d52a3e3ec**。

此处已经付出的实际单位包括
$$
b,c,B,C,\Lambda,t,t-1,f,y,\Theta,\qquad
\Theta=(1-3C)(1-2C)-t(1-3B)(1-2B).
\tag{1}
$$
其余旧原尺度和 $z,V$ 单位仍保留，但本篇不搬入任何 $3+2$ 或 rank H4 单位。

置
$$
a_B=1-3B,\quad a_C=1-3C,\qquad
\alpha=1-2B,\quad\beta=1-2C,
$$
$$
L_0=1-2B-2C+2BC,\quad
g=\Lambda t,\quad D_0=2f+L_0-g.
$$
$D_0$ 是已经列出完整六节点乘子的原来源。原 $E_1$ 归一为
$$
E=2fy-bB-ctC.
\tag{2}
$$

本篇继续用 $\mathcal P_B,\mathcal P_C,\mathcal N_B,\mathcal N_C,
\mathcal E_B,\mathcal E_C$ 表示除相应 $\ell$ 次数的真实六节点；它们的完整式与前稿一致，特别不省略
$-2\Lambda y,-2\Lambda yt$。

## 2. Cramer原组合支付两个half头

沿前稿原组合
$$
R_E=\mathcal E_C-t\mathcal E_B-2(C-tB)D_0,
$$
$$
\mathcal C=a_Ba_C R_E
-2\alpha a_B\mathcal P_C
+2t\beta a_C\mathcal P_B,
$$
字面有
$$
\boxed{
\mathcal C=-g\Theta
+2\alpha\beta[t a_CB\alpha-a_BC\beta].}
\tag{3}
$$
由 (1) 的 $g,\Theta$ 单位，(3) 在整个实际原商支付
$$
\boxed{\alpha,\beta\in\mathscr R_0^\times.}
\tag{4}
$$
这是完整原乘积为单位后的普通付款，不是从以前的两头 cover 自动挑出一个头。

现在才定义
$$
\boxed{\eta=g/(\alpha\beta)\in\mathscr R_0^\times.}
\tag{5}
$$
并置
$$
P=BC,\quad S=B+C,\quad
q=2-3\eta,\quad \ell_0=\eta-6P,
$$
$$
R_B=\ell_0+qB=\eta a_B+2Ba_C,\qquad
R_C=\ell_0+qC=\eta a_C+2Ca_B.
$$
这里 $\ell_0$ 不是原 Gram 尺度 $\ell$，$q$ 也不是原三重点的 Gram 系数。

式 (3) 准确变为
$$
\boxed{\mathcal L:=\mathcal C/(\alpha\beta)
=t\alpha R_B-\beta R_C.}
\tag{6}
$$

## 3. 两个真实N的完整低次原误差

使用前稿已经显示的完整节点组合
$$
J_B=2\mathcal N_B-B\mathcal E_B-2\mathcal P_B+cD_0,
$$
$$
J_C=2\mathcal N_C-C\mathcal E_C-2\mathcal P_C+bD_0,
$$
有字面式
$$
J_B=2B\Lambda-cC\alpha+f(c-\Lambda-2B^2),
$$
$$
J_C=2C\Lambda t^2-bB\beta+f(b-\Lambda t^2-2C^2).
\tag{7}
$$

定义
$$
\begin{aligned}
\mathcal B={}&2t a_BJ_B
-4t\mathcal P_B(f-C\alpha)\\
&-D_0[g(6B-1)-2tB^2\alpha].
\end{aligned}
$$
直接用完整 $\mathcal P_B$ 而非先置零，得到
$$
\boxed{
\mathcal B=(6B-1)g^2+
[\beta(1-4B)-2tB^2\alpha]g
+2tB^2\alpha^2\beta.}
\tag{8}
$$
真实 simple 点交换
$$
(b,c,B,C,t,\Lambda,y)
\mapsto(c,b,C,B,t^{-1},\Lambda t^2,y/t)
$$
给第二个原组合 $\mathcal B_C$：
$$
\begin{aligned}
\mathcal B_C={}&\frac{2a_C}{t}J_C
-\frac{4\mathcal P_C}{t}(f-B\beta)\\
&-D_0[g(6C-1)-2C^2\beta/t],
\end{aligned}
$$
$$
\boxed{
\mathcal B_C=(6C-1)g^2+
[\alpha(1-4C)-2C^2\beta/t]g
+2C^2\beta^2\alpha/t.}
\tag{9}
$$
(8)–(9) 保全部 $D_0$、原 $P$ 误差，且未反演 $a_B,a_C$。

令
$$
F_B=\alpha(6B-1)\eta+1-4B,\qquad
F_C=\beta(6C-1)\eta+1-4C,
$$
$$
\mathcal S_B=\mathcal B/(\alpha\beta),\qquad
\mathcal S_C=\mathcal B_C/(\alpha\beta).
$$
由 (4)–(5)，精确有
$$
\boxed{
\mathcal S_B=\beta\eta F_B-2tB^2\alpha(\eta-1),}
$$
$$
\boxed{
\mathcal S_C=\alpha\eta F_C-\frac{2C^2\beta}{t}(\eta-1).}
\tag{10}
$$
它们只是原 $N$ 的明确普通倍数组合；即使 $a_B$ 或 $a_C$ 为零，原 $N$ 来源仍全部保留。

在 $\eta=1$ 面，(10) 分别给
$4B\beta a_B$ 与 $4C\alpha a_C$。由 (1)、(4)，普通付出
$a_B=a_C=0$，与前稿 $(a_B,a_C)=\mathscr R_0$ 矛盾。因此
$$
\boxed{\eta-1\in\mathscr R_0^\times.}
\tag{11}
$$

## 4. 整个B=C面的普通排除

只在本节增加 $B=C=s$。由 (1)，
$$
\Theta=(1-t)(1-3s)(1-2s)
$$
支付 $1-3s,1-2s$；$s$ 亦为旧单位。

(3) 精确给
$$
\mathcal C=(t-1)(1-3s)(1-2s)
[g+2s(1-2s)^2],
$$
所以整个本面有
$$
g=-2s(1-2s)^2,\qquad
f=-4s^3+3s^2+s-\frac12.
\tag{12}
$$
$f$ 的完整差仍来自 $D_0$。

由两 $P$ 节点，在保它们误差后，
$$
c=-\frac{2s^2}{1-3s}
\left[\frac{3(1-2s)^2}{t}+s\right],
\quad
b=-\frac{2s^2}{1-3s}
[3(1-2s)^2t+s].
$$
将这些原恢复式代回 (7)，得到
$$
\boxed{
J_C-tJ_B
=2s(t-1)(1-2s)
[f(1-4s)-s(4s^2-7s+2)]}
\tag{13}
$$
模所列原恢复误差。式 (12) 的完整代入恒等式为
$$
2[f(1-4s)-s(4s^2-7s+2)]
=(2s-1)^3(4s+1).
$$
前述因子都已付，故 $s=-1/4$ 是整个商中的线性关系，不是选择一个根。

依次回到原五行，得
$$
g=9/8,\quad f=-1/2,\quad
b=(1-27t)/56,\quad c=(t-27)/(56t).
$$
原 $\mathcal E_B$ 给
$$
y=5(1+t)/28,
$$
继而原 (2) 返回
$$
\boxed{E=-33y/20.}
\tag{14}
$$
$y$ 为旧单位，故本面普通排空：
$$
\boxed{B-C\in\mathscr R_0^\times.}
\tag{15}
$$
(12)–(14) 每次替换都保先前原来源的有限差商；没有将 $t+1$ 在未付款前倒掉。

## 5. 两N与Cramer形成同一个三次

仍不反演 $R_B,R_C$，定义两个完整原组合
$$
Z_B=\frac{R_B\mathcal S_B+
2B^2(\eta-1)\mathcal L}{\beta},
$$
$$
Z_C=\frac{R_C\mathcal S_C-
(2C^2/t)(\eta-1)\mathcal L}{\alpha}.
$$
由 (6)、(10) 字面得
$$
\boxed{
Z_B=\eta R_BF_B-2B^2(\eta-1)R_C,}
$$
$$
\boxed{
Z_C=\eta R_CF_C-2C^2(\eta-1)R_B.}
\tag{16}
$$
它们恰是同一个三次 $Z(X)$ 在 $B,C$ 的值：
$$
Z_B=Z(B),\qquad Z_C=Z(C),\qquad
Z(X)=a_3X^3+a_2X^2+a_1X+a_0,
$$
$$
\begin{aligned}
a_3={}&-12\eta^2q,\\
a_2={}&-(12\eta^2+2\eta-2)\ell_0
+4\eta q(2\eta-1),\\
a_1={}&4\eta\ell_0(2\eta-1)
-(\eta-1)q(\eta+2P),\\
a_0={}&-\eta(\eta-1)\ell_0.
\end{aligned}
\tag{17}
$$
所有 $a_i$ 都在 $\mathbb Q[\eta,P]$；$a_3$ 只依赖 $\eta$。此时 $q=2-3\eta$ 尚未付款。

## 6. 整η=2/3面：先保ℓ0零纤维

本节增加 $\eta=2/3$。于是
$$
q=0,\qquad \ell_0=2/3-6P.
$$
先增加 $\ell_0=0$，即整个 $P=1/9$ 面。

此时 (10) 给真正来源
$$
T_B=3tB^2\alpha-\beta U_B,\qquad
T_C=3C^2\beta/t-\alpha U_C,
$$
$$
U_B=24B^2-4B-1,\qquad U_C=24C^2-4C-1,
$$
且 $T_B=9\mathcal S_B/2,T_C=9\mathcal S_C/2$。准确有
$$
\boxed{
U_BU_C-9P^2
=-\frac{T_BU_C+3tB^2T_C}{\beta}.}
\tag{18}
$$
其左边用 $S=B+C$ 展开为
$$
567P^2-96PS-24S^2+64P+4S+1.
$$
在 $P=1/9$，令 $R=3S$，这变成
$$
-\frac49(R-2)(6R+17).
$$
由 $P=1/9$、(15)，
$$
R-2=\frac{(3B-1)^2}{3B}
$$
为实际单位。因此
$$
R=-17/6,\quad S=-17/18,\quad
\boxed{18B^2+17B+2=0.}
\tag{19}
$$
这是完整的二次商；没有取某个根。

由原 $T_B$ 得
$t=\beta U_B/(3B^2\alpha)$，再从原五行恢复。保留 (19) 整个二次商，得到下表：
$$
\begin{array}{c|c}
C&-17/18-B\\
t&-(35+342B)/54\\
\Lambda&(320+380B)/27\\
f&-4/9\\
b&(263+2070B)/486\\
c&-(94+115B)/27\\
y&(1-18B)/27\\
bB+ctC&37(1-18B)/243
\end{array}
\tag{20}
$$
例如 $P=1/9$ 与 (15) 支付 $1-3B$、$1-3C$，所以本节两权从原 $P$ 节点恢复合法。$t,\Lambda,\alpha,\beta,B$ 的逆全部是此前实际单位；表内进一步化简只按 (19) 作有限多项式余式，不添加范数单位。

由 (2)、(20)，整个二次商中
$$
\boxed{E=-5y,}
\tag{21}
$$
返回旧单位。故
$$
1\in(I,u,v,\eta-2/3,\ell_0).
$$
于是 $\ell_0$ 在整个 $\eta=2/3$ 面中可以普通付款；没有先删除其零纤维。

## 7. η=2/3余面与整个头的付款

现在仍在 $\eta=2/3$，但 $\ell_0$ 已由 §6 在整个该面付为单位。式 (17) 直接给
$$
Z(B)=\frac{2\ell_0}{9}(-21B^2+4B+1),\qquad
Z(C)=\frac{2\ell_0}{9}(-21C^2+4C+1).
$$
由 (15)，两式差给
$$
S=4/21,\qquad P=-1/21.
$$
所以准确有
$$
(7B+1)(3B-1)=0,\qquad C=4/21-B.
\tag{22}
$$
两个线性因子相差非零有理常数；这是原 ordinary CRT 的两个完整分量，不是只列两个点。

在 $B=1/3,C=-1/7$ 分量，(6) 给 $t=\beta/\alpha$，继原五行依次给
$$
t=27/7,\quad\Lambda=2/27,\quad f=-5/42,
$$
$$
b=-16/49,\quad c=4/9,\quad y=25/14.
$$
此处不除 $a_B=0$：先以原 $\mathcal P_C$ 得 $b$，再以原
$\mathcal E_C,\mathcal E_B$ 分别得 $y,c$。原 (2) 最后为
$$
\boxed{E=-1/14.}
\tag{23}
$$
另一个分量是实际 simple 点交换；$E$ 仅乘旧 $t^{-1}$，仍给普通单位。

为显示全厚度合并，可用
$$
e_1=\frac{21}{10}(B+1/7),\qquad
e_2=-\frac{21}{10}(B-1/3).
$$
$e_1+e_2=1$，而 $e_1e_2$ 是 (22) 的原普通倍数。因此两个分量的普通证书有限合并，保所有其他变量的幂零厚度。

结合 §6 得
$$
\boxed{1\in(I,u,v,\eta-2/3),\qquad
q=2-3\eta\in\mathscr R_0^\times.}
\tag{24}
$$
没有将 §6 或 §7 的分支数值迁到一般图。

现在 (6) 与
$$
R_B-R_C=q(B-C)
$$
还给
$$
\boxed{R_B,R_C\in\mathscr R_0^\times.}
\tag{25}
$$
例如在 $R_B=0$ 面，(6) 以旧 $\beta$ 付 $R_C=0$，却与 (15)、(24) 的单位差矛盾。故一般同图内完整恢复为
$$
\boxed{
t_*=\frac{\beta R_C}{\alpha R_B},\qquad
t-t_*=\frac{\mathcal L}{\alpha R_B}.}
\tag{26}
$$

## 8. 一参数首一三次：不倒未知P头

回整个 $\mathscr R_0$。由 (5)、(24)，
$$
a_3=-12\eta^2(2-3\eta)
$$
为单位，且 $P=BC$ 是旧单位。因为 $B,C$ 精确满足
$X^2-SX+P=0$，(17) 给
$$
Z(B)=BR_1+R_0,\qquad Z(C)=CR_1+R_0,
$$
$$
R_1=a_3(S^2-P)+a_2S+a_1,\qquad
R_0=a_0-P(a_3S+a_2).
\tag{27}
$$
由 (15)，$R_1=(Z_B-Z_C)/(B-C)$、$R_0=Z_B-BR_1$ 都是原普通来源。

定义
$$
S_*=\frac{a_0-a_2P}{a_3P},
\qquad
\boxed{S-S_*=-R_0/(a_3P).}
\tag{28}
$$
无未知头被反演。再置
$$
\mathcal F_\eta(P)=a_0^2-a_0a_2P+a_3a_1P^2-a_3^2P^3.
$$
其完整原差为
$$
\boxed{
\mathcal F_\eta(P)
=a_3P^2R_1+(a_3SP+a_0)R_0.}
\tag{29}
$$

由 (17)，$a_0,a_1,a_2$ 对 $P$ 至多一次，所以
$\mathcal F_\eta(P)$ 的次数至多三。将其写为
$$
\mathcal F_\eta(P)=A_0+A_1P+A_2P^2+A_3P^3,
$$
准确的常数项是
$$
\boxed{A_0=\eta^4(\eta-1)^2\in\mathscr R_0^\times.}
\tag{30}
$$
最高 $P$ 系数 $A_3$ 不需要付款。

因此取实际倒数
$$
U=P^{-1}
$$
便得到首一三次
$$
\boxed{
G_\eta(U)=U^3+\frac{A_1}{A_0}U^2
+\frac{A_2}{A_0}U+\frac{A_3}{A_0},\qquad
G_\eta(U)=\frac{U^3}{A_0}\mathcal F_\eta(P).}
\tag{31}
$$
分母只含已付的 $\eta,\eta-1$；不反演 $A_3$ 或 $G_\eta(0)$。所以即使某个基参数使最高 $P$ 头消失，(31) 仍是整个首一三次输入，其零纤维必须保留。

## 9. 再一首一二次：完整六项环境

写
$$
a_0=a_{00}+a_{01}P,\qquad
a_2=a_{20}+a_{21}P,
$$
其中
$$
\begin{aligned}
a_{00}&=-\eta^2(\eta-1),&
a_{01}&=6\eta(\eta-1),\\
a_{20}&=-2\eta(18\eta^2-13\eta+3),&
a_{21}&=6(12\eta^2+2\eta-2).
\end{aligned}
$$
定义
$$
T_\eta(U)=
\frac{a_{00}U^2+(a_{01}-a_{20})U-a_{21}}{a_3}.
\tag{32}
$$
由 (28)，其完整实际差为
$$
T_\eta(U)-US=U^2R_0/a_3.
$$

取实际坐标 $Z=B^{-1}$。由于 $U=(BC)^{-1}$，
$$
Z^2-USZ+U=0
$$
是字面关系。因此第二条首一输入及其原误差为
$$
\boxed{
Q_\eta(U,Z)=Z^2-T_\eta(U)Z+U
=-U^2ZR_0/a_3.}
\tag{33}
$$
没有用 $U^{-1}$ 把一个未知二次首项变成首一，也没有反演 $U$ 在整个三次代数中的范数。

在基环
$$
R_\eta=\mathbb Q[\eta,\eta^{-1},(\eta-1)^{-1},(2-3\eta)^{-1}]
$$
上，完整初始代数
$$
\boxed{
\mathscr A_\eta=
R_\eta[U,Z]/(G_\eta(U),Q_\eta(U,Z))}
\tag{34}
$$
因两个逐次首一关系，确有自由基
$$
1,\ U,\ U^2,\ Z,\ UZ,\ U^2Z.
$$
该陈述保全部六维厚度，不需要判别式、平方根或挑根。

实际模型将 $U,Z$ 送到 $(BC)^{-1},B^{-1}$。若进一步恢复原坐标，
$$
B=Z^{-1},\qquad C=Z/U,
$$
只在保持原实际 $U,Z$ 单位的支持局部化中读取；其它原头也同样处理。**不声称**这个后继局部化在任意基环上仍然自由六维，也不把实际单位迁成整个初始代数的范数单位。若固定 $\eta$ 为一个域值，初始代数长度六，后继实际支持只保其相应分量；所有零纤维仍需真实普通返回。

## 10. 回全部原坐标与仍需保留的来源

由 (26)，$t$ 从 $\eta,B,C$ 同源恢复；$g=\eta\alpha\beta$，
$\Lambda=g/t$，而 $f=(g-L_0+D_0)/2$。两权及 $q_y=\Lambda y$
继续通过前稿五行真实矩阵
$$
U_{\rm node}-U_{{\rm node},*}
=\mathsf M^{-1}
(2\mathcal P_B,2\mathcal P_C,D_0,\mathcal E_B,\mathcal E_C)^T
$$
恢复，其分母只用同图已付 $t,\Theta$；再以旧 $\Lambda$ 得 $y$。
这里未反演 $a_B,a_C$，所以它们的零面仍完整包含。

原 $w,\ell$ 两个尺度、trace 与实际 $K$ 的两个曲率分量都保持。全部剩余原来源——包括原 $\mathcal N_B,\mathcal N_C$ 自身，而非只保 (8)–(9) 的倍数——都须代入 (34) 后保其真实分母和原误差。

所有未取 $p,u,v$ 商的差，先乘真实旧分母，再用有限差商
$$
X^j-X_*^j=(X-X_*)\sum_{i=0}^{j-1}X^{j-1-i}X_*^i
$$
逐次回原来源；此前 $p\in I+(u,v)$ 真实返回始终保留。
(13)、(20) 的条件表只在已列线性/二次原商中使用，误差同样由有限多项式余式回填；(18)、(22)–(23) 的两分量用完整 ordinary CRT 合并。

本篇没有执行或准备已冻目标的替代尾，也没有宣称 (34) 的剩余真实来源已经返回单位。新增的是一参数、全六项的实际普通输入；整个 $u=v=0$、一般 $3+1+1$ 与普通 ISP 仍未完成。
