# R150：全单位3+1+1两基边零面的整个节点线性退化面排除与三参数普通恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 在原 rank H5、全单位支撑 $3A+B+C$ 的条件图 $u=v=0$ 中，本篇证明
$$
\boxed{\Theta=(1-3C)(1-2C)-t(1-3B)(1-2B)
\quad\text{是原商中的单位。}}
\tag{1}
$$
这里 $B=B_0/\ell,C=C_0/\ell,t=r/w$ 是实际原坐标。这个付款只在已经准确处理的 $u=v=0$ 图内成立。

证明不把 $\Theta=0$ 化为若干 reduced 点。它先由普通来源在整个退化面恢复 $BC=1/9$，保留一个完整首一二次关系，最后由原 $E_1$ 返回非零有理常数 $1750/243$。随后五个原节点行的真实线性矩阵给 $(B,C,t)$ 三参数恢复。两项实际 $K$、第三 $N$、其余全部低源及高物理系数仍必须保留，整个条件图尚未排空。

## 1. 原来源与准确记号

记完整原理想为 $I$，并置
$$
\mathscr R_0=\mathscr R/(I+(u,v)).
$$
使用此前同图原关系 $p=0$ 及已经付款的
$$
\kappa,b,c,w,\ell,\Lambda,y,t,t-1,z,V,f
\in\mathscr R_0^\times.
\tag{2}
$$
记号全部沿用
$$
y=\nu/w,\quad t=r/w,\quad
V=\mathcal V_1/w^2,\quad z=\kappa q/w,
$$
$$
f=F/\ell,\quad B=B_0/\ell,\quad C=C_0/\ell,\quad
\Lambda=\kappa w^2/\ell^2.
$$

完整原来源：

- [原十五源及实际Frobenius坐标](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [完整三参数恢复与两真K](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，canonical blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**；
- [整个F零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-entire-F-zero-ordinary-exclusion.md)，canonical blob **144d55cdfb5b639a89f4cceb51ead1a4a097cac9**；
- [第三N、完整节点及两真K低次相容输入](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-third-N-node-and-fixed-K-low-degree-compatibility.md)，canonical blob **50820c33e71d709f9a8e1197a4732566a97d94b3**。

继续以 $\mathcal P_B,\mathcal P_C,\mathcal N_B,\mathcal N_C$
表示已除 $\ell^3$ 的原节点，以 $\mathcal E_B,\mathcal E_C$ 表示已除 $\ell^2$ 的原 mean。完整式为
$$
\begin{aligned}
\mathcal P_B&=B^3-\tfrac32B(\Lambda+c)+\tfrac c2,\\
\mathcal P_C&=C^3-\tfrac32C(\Lambda t^2+b)+\tfrac b2,\\
\mathcal E_B&=\Lambda(1-2y)+c-2cC-2B^2+4fB,\\
\mathcal E_C&=\Lambda(t^2-2yt)+b-2bB-2C^2+4fC,\\
\mathcal N_B&=cC(\tfrac12-B)-\tfrac{cf}{2}+fB^2
-\Lambda(\tfrac f2+yB-\tfrac{ct}{2}),\\
\mathcal N_C&=bB(\tfrac12-C)-\tfrac{bf}{2}+fC^2
-\Lambda(\tfrac{ft^2}{2}+ytC-\tfrac{bt}{2}).
\end{aligned}
\tag{3}
$$
原 mean 的交项 $-2\Lambda y,-2\Lambda yt$ 均保留。

原来源
$$
E=\frac{E_1}{2w\ell}=2fy-bB-ctC
$$
及前稿的完整普通组合给
$$
L_0=1-2B-2C+2BC,\qquad
D_0=2f+L_0-\Lambda t\in I+(u,v).
\tag{4}
$$
$D_0$ 的实际乘子是
$$
bcD_0=b\mathcal P_B+c\mathcal P_C
+\frac{bB\mathcal E_B+cC\mathcal E_C}{2}
-2(b\mathcal N_B+c\mathcal N_C)+\Lambda N-\Lambda yE,
$$
其中
$$
N=\frac{2N_2}{w^2\ell}
=bB+ct^2C-2y(bB+ctC)+2fV+bct.
$$

前稿还已从原常数项付 $B,C$，并完整证明
$$
(1-3B,1-3C)=\mathscr R_0,\qquad
(1-2B,1-2C)=\mathscr R_0.
\tag{5}
$$
(5) 是两个整头理想，不是四个单头的全球单位。

## 2. 五个原行的真实线性矩阵

先引入实际变量 $q_y=\Lambda y$；$\Lambda$ 已是 (2) 的旧单位。按未知列
$$
U=(\Lambda,b,c,f,q_y)^T
$$
取五个真实来源
$$
F=(2\mathcal P_B,2\mathcal P_C,D_0,
\mathcal E_B,\mathcal E_C)^T.
$$
其完整线性呈示为
$$
F=\mathsf M U+h,
\qquad
h=(2B^3,2C^3,L_0,-2B^2,-2C^2)^T,
$$
$$
\mathsf M=
\begin{pmatrix}
-3B&0&1-3B&0&0\\
-3Ct^2&1-3C&0&0&0\\
-t&0&0&2&0\\
1&0&1-2C&4B&-2\\
t^2&1-2B&0&4C&-2t
\end{pmatrix}.
\tag{6}
$$
这是完整原节点的系数矩阵，没有把 $q_y$ 当作独立物理数据。

令
$$
a_B=1-3B,\quad a_C=1-3C,\qquad
\alpha_B=1-2B,\quad\alpha_C=1-2C.
$$
用第三、第四行消去 $f,q_y$，准确得到
$$
\boxed{\det\mathsf M=-4t\Theta,\qquad
\Theta=a_C\alpha_C-t a_B\alpha_B.}
\tag{7}
$$
本节只计算实际矩阵；在尚未排除 $\Theta=0$ 之前没有反演它。

## 3. 整个Θ零面中的四头付款

以下至 §8 都只增加 $\Theta=0$，记该原商为 $\mathscr R_\Theta$。

先关闭两个混合线性面。若 $B=1/2,C=1/3$，原 $\mathcal P_B,D_0$ 给
$$
c=\frac12-3\Lambda,\qquad 2f=\Lambda t+\frac13.
$$
于是两原 mean 准确化为
$$
\mathcal E_B=\Lambda(t-2y),\qquad
\mathcal E_C=\Lambda t(t-2y+2/3).
$$
所以
$$
\mathcal E_C-t\mathcal E_B=\frac23\Lambda t
$$
返回旧单位。另一个混合面 $B=1/3,C=1/2$ 由真实 simple 点交换得到：该交换为
$$
(b,c,B,C,t,\Lambda,y)\longmapsto
(c,b,C,B,t^{-1},\Lambda t^2,y/t).
\tag{8}
$$
它保持原尺度与全部来源，且只用旧 $t$ 逆。因此这两个混合面都有普通单位证书，不依赖选根。

结合 (5)，在 $\Theta=0$ 中四个头
$$
\boxed{a_B,a_C,\alpha_B,\alpha_C\in\mathscr R_\Theta^\times}
\tag{9}
$$
全部可以普通付款。例如 $a_B=0$ 时，$\Theta=0$ 给
$a_C\alpha_C=0$；(5) 与混合面分别付
$1\in(I,u,v,\Theta,a_B,a_C)$ 和
$1\in(I,u,v,\Theta,a_B,\alpha_C)$。
相乘两条普通身份，再用 $a_C\alpha_C\in(I,u,v,\Theta,a_B)$，即返回
$1\in(I,u,v,\Theta,a_B)$。另外三项相同。

这个有限乘法保持所有幂零厚度，没有由乘积为零选择某一个因子。

## 4. 完整Cramer组合迫BC=1/9

定义真实行组合
$$
R_E=\mathcal E_C-t\mathcal E_B-2(C-tB)D_0,
$$
$$
\mathcal C=a_Ba_C R_E
-2\alpha_Ba_B\mathcal P_C
+2t\alpha_Ca_C\mathcal P_B.
\tag{10}
$$
直接从 (3)–(4) 得
$$
R_E=t(t-1+2C-2tB)\Lambda
+\alpha_Bb-t\alpha_Cc
-2[\alpha_BC(1-C)-t\alpha_CB(1-B)],
$$
$$
\mathcal C=-t\Theta\Lambda
+2\alpha_B\alpha_C
[t a_CB\alpha_B-a_BC\alpha_C].
$$
再用纯多项式身份
$$
B a_C^2-C a_B^2=(B-C)(1-9BC)
$$
得到全普通式
$$
\boxed{
\begin{aligned}
2\alpha_B\alpha_C^2(B-C)(1-9BC)
={}&a_B\mathcal C\\
&+\Theta[a_Bt\Lambda+2\alpha_B\alpha_Ca_CB].
\end{aligned}}
\tag{11}
$$
没有反演任何尚未付款的头。

在 $\Theta=0,B=C$ 面，
$$
\Theta=(1-t)a_B\alpha_B
$$
是 (2)、(9) 的单位，故该面普通排空，$B-C$ 在整个
$\mathscr R_\Theta$ 中亦是单位。由 (9)、(11) 得准确关系
$$
\boxed{1-9BC=0\quad\text{于整个 }\mathscr R_\Theta.}
\tag{12}
$$
这里不是只证明 $(1-9BC)^j=0$，也没有删去共轭或非约化层。

## 5. 整退化面的两参数恢复

令
$$
\xi=3B,\qquad \omega=27\Lambda t.
$$
$\xi,\omega$ 是实际单位。由 (7)、(9)、(12)，完整恢复为
$$
\boxed{
B=\frac{\xi}{3},\quad C=\frac1{3\xi},\quad
t=\frac{3\xi-2}{\xi^2(2\xi-3)},\quad
\Lambda=\frac{\omega\xi^2(2\xi-3)}{27(3\xi-2)}.}
\tag{13}
$$
下列分母全在本退化面实际付款：
$$
\xi,\ \xi-1,\ 2\xi-3,\ 3\xi-2,\ 
\xi+1,\ 2\xi-1,\ \xi-2.
\tag{14}
$$
前四来自 (9)、$B,C$；后三使用
$$
t-1=-\frac{(\xi+1)(2\xi-1)(\xi-2)}
{\xi^2(2\xi-3)}
$$
和旧 $t-1$。乘积为单位时各因子都有普通逆；未把任何未知头加入 (14)。

记
$$
d=6\xi^2-11\xi+6,\qquad a=4\xi^2-7\xi+4.
$$
原 $\mathcal P_B,\mathcal P_C,D_0,\mathcal E_B$ 依次给
$$
\boxed{
\begin{aligned}
c&=\frac{\xi^3}{27(\xi-1)}
\left[2-\frac{\omega(2\xi-3)}{3\xi-2}\right],\\
b&=\frac{\omega(3\xi-2)/(2\xi-3)-2}
{27\xi^2(\xi-1)},\\
f&=\frac{\xi\omega+3d}{54\xi},\\
y&=\frac{a}{6\xi(\xi-1)(2\xi-3)}
+\frac{(2\xi-3)(3\xi-2)^2}
{3(\xi-1)\xi^2\omega}.
\end{aligned}}
\tag{15}
$$
此处 $a,d$ 只是本节两个一元多项式，不能与原 trace 的 $a$ 或原向量 $d=D1$ 混淆。

(10)–(12) 及 (9) 同时保证剩余 $\mathcal E_C$ 行为原来源组合；未删除它。所有替换都有实际原源与
$\Theta,1-9BC$ 的有限差商误差，详见 §9。

若记
$$
e=\xi^2-3\xi+1,\qquad h=3\xi^2-4\xi+3,
$$
则
$$
W=bB+ctC
=\frac{2(-\omega e+h)}
{81\xi(\xi-1)(2\xi-3)}.
$$
因此原 $E=2fy-W$ 给完整必要式
$$
\boxed{
\begin{aligned}
\Phi(\xi,\omega)
={}&(\xi\omega+3d)
[\xi a\omega+2(2\xi-3)^2(3\xi-2)^2]\\
&+4\omega\xi^2(\omega e-h)\\
={}&162\omega\xi^3(\xi-1)(2\xi-3)\,E.
\end{aligned}}
\tag{16}
$$
它保留所有 $\omega$ 纤维，尚不倒其二次头
$\xi^2(8\xi^2-19\xi+8)$。

## 6. 两个原N节点的实际二次

为了保原标签，先定义完整普通组合
$$
J_B=2\mathcal N_B-B\mathcal E_B-2\mathcal P_B+cD_0,
$$
$$
J_C=2\mathcal N_C-C\mathcal E_C-2\mathcal P_C+bD_0.
$$
直接代 (3) 得字面式
$$
\boxed{
\begin{aligned}
J_B&=2B\Lambda-cC(1-2B)
+f(c-\Lambda-2B^2),\\
J_C&=2C\Lambda t^2-bB(1-2C)
+f(b-\Lambda t^2-2C^2).
\end{aligned}}
\tag{17}
$$

沿 (13)–(15)，令
$$
A=3\xi-2,\qquad H=2\xi-3.
$$
两个二次原来源可写成
$$
\boxed{
Q_B=\xi(2\xi-1)\omega^2
+(-30\xi^2+47\xi-18)\omega
+6(3\xi-2)^2(2\xi-3),}
\tag{18}
$$
$$
\boxed{Q_C=\xi^3Q_B(\xi^{-1},\omega).}
\tag{19}
$$
准确原比例为
$$
\boxed{
Q_B=\frac{1458A(1-\xi)}{\xi H}J_B,\qquad
Q_C=\frac{1458\xi^3H(\xi-1)}{A}J_C,}
\tag{20}
$$
在未完成恢复的原环读时，右边再加 (13)–(15) 的有限差商原误差。所有系数分母和两个比例因子都由 (14) 付款。

(19) 不是另选一个根：它正是 (8) 的实际 simple 点交换，此时
$\xi\mapsto\xi^{-1}$、$\omega\mapsto\omega$。两个 $\mathcal N_B,\mathcal N_C$ 标签全部保留。

## 7. 全二次厚度与ω的普通常数恢复

置
$$
J=18\xi^2-41\xi+18,\qquad
L=J\omega+3AH.
$$
两个真二次的差准确为
$$
\boxed{
(2-\xi)Q_B-(2\xi-1)Q_C
=2(\xi^2-1)L.}
\tag{21}
$$
由 (14)，$\xi^2-1$ 是单位，故 $L$ 是原来源。$AH$ 为旧单位，所以
$J\omega=-3AH+L$ 在原商中支付 $J$ 为单位。这里不反演一个未知二次头来删纤维。

定义
$$
\omega_*=-3AH/J,\qquad
q=27\xi^2-61\xi+27,\qquad
q_1=-30\xi^2+47\xi-18.
$$
有
$$
q_1=-A(10\xi-9),\qquad
2J+(10\xi-9)=9(2\xi-1)H.
$$
由此得到完整因式身份
$$
3\xi(2\xi-1)AH-q_1J+2AJ^2
=3AH(2\xi-1)(\xi+3J).
$$
不忽略 $\omega-\omega_*$，准确普通回填为
$$
\boxed{
\begin{aligned}
18A^2H^2(2\xi-1)q
={}&J^2Q_B\\
&-JL\,[\xi(2\xi-1)(\omega+\omega_*)+q_1].
\end{aligned}}
\tag{22}
$$
所以 $q$ 在整个原退化面来源理想中。其两个共轭和全部厚度都仍保留；没有选取一个二次根。

最后两条字面恒等式是
$$
\boxed{J(\omega-5)=L-4q,}
\qquad
\boxed{\xi+\xi^{-1}-61/27=q/(27\xi).}
\tag{23}
$$
它们分别使用
$3AH+5J=4q$ 和 $q=27\xi(\xi+\xi^{-1})-61\xi$。
因此 $\omega=5$ 是整个商中的准确普通关系，不是对某个根的数值求解。

## 8. 原E1返回非零常数

令 $S=\xi+\xi^{-1}$。式 (16) 可直接重组为
$$
\Phi=\xi^3 F(S,\omega),
$$
$$
\begin{aligned}
F(S,\omega)
={}&(\omega+18S-33)
[(4S-7)\omega+2(6S-13)^2]\\
&+4\omega[(S-3)\omega-(3S-4)]\\
={}&(8S-19)\omega^2
+(144S^2-582S+585)\omega\\
&+2(18S-33)(6S-13)^2.
\end{aligned}
\tag{24}
$$
保原二次商、不选根，由 (23) 只需普通常数代入
$$
F(61/27,5)=\frac{1750}{243}\ne0.
\tag{25}
$$
为把其完整差项显示出来，置 $S_*=61/27$，
$$
D_\omega=(8S-19)(\omega+5)+144S^2-582S+585,
$$
$$
D_S=1296(S^2+SS_*+S_*^2)-7272(S+S_*)+13670.
$$
由于
$$
F(S,5)=1296S^3-7272S^2+13670S-8704,
$$
字面有
$$
\boxed{
\frac{1750}{243}
=\frac{\Phi}{\xi^3}
-\frac{L-4q}{J}D_\omega
-\frac{q}{27\xi}D_S.}
\tag{26}
$$
(16)、(21)–(22) 把右边全部返回真实
$E_1,N_B,N_C,P_B,P_C,E_B,E_C$、$D_0$ 及原恢复误差。
每个分母已经付款，因此 (26) 是普通单位证书，不是点集空性判据。

结论为
$$
\boxed{1\in(I,u,v,\Theta).}
\tag{27}
$$
这准确证明 (1)。

## 9. 全误差与原厚度

本证明的专门化只增加线性面 $u=v=0$ 和新头 $\Theta=0$。
此前原 $p\in I+(u,v)$ 已付，所以 $p$ 的真实 $D,d,F$ 及所有 jet 误差均可回原标签。

每次使用 (12)–(15) 时，在原实际有理呈示中先乘完整旧分母，再按变量固定顺序用
$$
Z^j-Z_*^j=(Z-Z_*)\sum_{i=0}^{j-1}Z^{j-1-i}Z_*^i
$$
作有限差商。特别 $C-1/(3\xi)$ 来自 (12)，
$t-(3\xi-2)/[\xi^2(2\xi-3)]$ 来自真实 $\Theta$；
$b,c,f,y$ 的差分别来自两 $P$ 节点、$D_0$、$\mathcal E_B$。
没有把“代入以后为零”替代这些普通误差来源。

(9) 的零面排除用的是完整单位理想有限乘法；(11) 保所有乘积厚度；
(22) 显示原二次的全部 $\omega$ 差；(23)、(26) 显示最后常数代入的全部差。两曲率分量的固定 $K$ 关系从未删除，也没有在它们之间选择一个根。

## 10. 同原条件图的三参数线性恢复

由 (27)，$\Theta$ 在整个 $\mathscr R_0$ 中为单位。于是 (6) 的真实矩阵有 ordinary 逆
$$
\mathsf M^{-1}=\frac{\operatorname{adj}\mathsf M}{-4t\Theta}.
$$
定义
$$
U_*=-\mathsf M^{-1}h.
$$
完整原差为
$$
\boxed{
U-U_*=\mathsf M^{-1}
(2\mathcal P_B,2\mathcal P_C,D_0,
\mathcal E_B,\mathcal E_C)^T.}
\tag{28}
$$
因此 $\Lambda,b,c,f,q_y$ 由同一实际三个参数 $B,C,t$ 有理恢复，
$y=q_y/\Lambda$ 再用旧 $\Lambda$ 逆恢复；(28) 保留了全部真实来源标签。

这一步不声称任意 $(B,C,t)$ 都是可实现的物理点。原权/尺度单位、$E_1,N_2,\tau E,P_{A,3},P_{A,4}$、第三 $N$、两项实际 $K$ 及全部其余高系数仍须代入保留。两个原尺度 $w,\ell$ 没有被不合法地消去，原普通 $p,u,v$ 费用依前稿返回。

新增结论是整个节点线性退化面的排除以及 (28) 的真实三参数恢复。整个两基边零面、一般 $3+1+1$ 与普通 ISP 仍未完成。没有进行数学执行、预因式或更换既冻目标的算法与资源。
