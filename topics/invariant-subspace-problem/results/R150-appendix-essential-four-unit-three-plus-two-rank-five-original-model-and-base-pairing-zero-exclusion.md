# R150：rank H=5 全单位3+2的原模型与基点配对零面完整普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**纯证明；零数学执行、零导入、零试算。** 本篇处理原外均值essential-four、rank H=5、准确长度五支撑3A+2B、A≠B、同一L在两块皆为单位的新分支。完成整个基点配对零面的普通排除
$$
\boxed{1\in(I_{3+2},u),\qquad u=K(X_A,X_B).}
\tag{1}
$$
所以u在同一个原3+2商中为单位。本篇没有排空整个3+2，没有给a、b、p或其它Gram头全局付款，也没有移入rank H4三重点加双零块或全单位4+1的特有单位。

## 1. 同一原代数、真实trace和完整Gram

依赖：

- [原外均值长度五代数与rank缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)；
- [单五重原mean的维数无关恢复](R150-appendix-essential-four-local-five-unit-rank-five-actual-mean-and-diagonal-curvature-units.md)，只用原有限代数的完整mean/P/N身份；
- [固定K及原曲线jet核](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob **303ee02c675847995792a0c174d2312b88bd181c**；
- [完整低梯度来源](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md)。

原代数、同一单位L及实际代表是
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R[\delta]/(\delta^2),\qquad
X=u_{\rm curve}/L,\qquad
\tau(f)=\nu(L^3f),\qquad\tau1=1.
$$
两块Frobenius非退化，故各自top权为单位。三重点可作首项为一的参数换元
\(\epsilon=\epsilon_{\rm old}+c\epsilon_{\rm old}^2\)，取
\(c=-\tau(\epsilon_{\rm old})/\kappa\)，使
$$
\boxed{
\tau(f_A,f_B)=a(f_A)_0+\kappa(f_A)_2+
b(f_B)_0+\eta(f_B)_1,\quad a+b=1,\quad
\kappa,\eta\in\mathscr R^\times.}
\tag{2}
$$
这里没有令双点top权为零，也没有假定a或b为单位。

按真实divided jets \(A_0,A_1,A_2,B_0,B_1\) 排列，原
\(K(X(z),X(z))=0\) 给
$$
\mathsf G=
\begin{pmatrix}
0&0&p&u&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
u&w&h&0&0\\
v&r&j&0&k
\end{pmatrix}.
\tag{3}
$$
这整张矩阵由固定物理K、同一L和同一局部参数得到。它不是自由Gram；本篇各步骤保留实际位置A、B及其原单位差。

五个真实行元素是
$$
\begin{aligned}
T_0&=(p\epsilon^2,\ u+v\delta),\\
T_1&=(-2p\epsilon+q\epsilon^2,\ w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2,\ h+j\delta),\\
T_B&=(u+w\epsilon+h\epsilon^2,\ 0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2,\ k\delta).
\end{aligned}
\tag{4}
$$

## 2. 原mean、P和N的完整有限乘法

对 \(Z=(Z_0+Z_1\epsilon+Z_2\epsilon^2,\ Y_0+Y_1\delta)\)，定义真实
$$
\mathsf DZ=
aZ_0T_0+\kappa(Z_0T_2+Z_1T_1+Z_2T_0)
+bY_0T_B+\eta(Y_0T_{B,1}+Y_1T_B).
$$
于是
$$
d=\mathsf D1=(m,d_1,d_2;d_B,d_{B,1}),
$$
$$
\begin{aligned}
m&=\kappa p+bu+\eta v,&
d_1&=\kappa q+bw+\eta r,\\
d_2&=ap+\kappa s+bh+\eta j,&
d_B&=au+\kappa h,\\
d_{B,1}&=av+\kappa j+\eta k,&
F&=\tfrac12\tau d.
\end{aligned}
\tag{5}
$$
完整二次元素和mean为
$$
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2
+bT_B^2+2\eta T_BT_{B,1},
\qquad
\boxed{E=e-2\mathsf Dd-2d^2+4Fd.}
\tag{6}
$$
原六mean通过五个实际独立jet列及非退化Frobenius配对的原左逆，付整个E=0；该维数无关来源不要求a或b非零。

完整原最高和二阶形式仍是
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-F)Z^2]
-(\tau Z)\tau(dZ)+F(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{7}
$$
例如令 \(x_Z=Y_0-Z_0\)、\(y_Z=Z_1\)、\(z_Z=Z_2\)、\(t_Z=Y_1\)、
\(M=\kappa z_Z+bx_Z+\eta t_Z\)，共同平移不改变P，故完整展开是
$$
P(Z)=M^3-\frac{3\kappa}{2}M y_Z^2
-\frac{3b}{2}M x_Z^2-3\eta Mx_Zt_Z
+\frac b2x_Z^3+\frac{3\eta}{2}x_Z^2t_Z.
\tag{8}
$$
实际 \(P_{A,0}=P(T_0)\)、\(N_{B,0}=N(T_B)\) 为真节点值；
\(N_{A,1}\) 是同一真实局部曲线 \(T_0+\xi T_1+\cdots\) 的一阶系数。后者准确等于(7)的二阶polar \(B_N(T_0,T_1)\)，不能改成 \(N(T_1)\)。

## 3. 固定原核的两个普通几何辅助理想

原曲线 \(V(z)=(1,z,\ldots,z^5)^{\mathsf T}\) 的核为
$$
k(\xi,\zeta)=-(\xi-\zeta)^2q(\xi,\zeta),
$$
$$
\begin{aligned}
q(\xi,\zeta)={}&\xi^3\zeta+\xi\zeta^3-3\xi^2\zeta^2+\xi^3+\zeta^3
-3\xi^2\zeta-3\xi\zeta^2\\
&-5\xi^2-5\zeta^2+22\xi\zeta.
\end{aligned}
\tag{9}
$$
\(\det K=-25600\)。不同支撑的差及 \(L_A,L_B\) 为原单位。局部参数换元和除L只给可逆三角jet运输，因此以下理想精确对应：

- \((u,v)\) 对应 \((q,\partial_\zeta q)\)；
- \((u,w,h)\) 对应 \((q,\partial_\xi q,\partial_\xi^2q)\)；
- p是已付参数尺度乘 \(L_A^{-2}\xi^2(\xi-2)(\xi+6)\)。

这些对应是有限线性组合，主对角为原单位；不只是在几何点的等价。

本节证明在整个真实不同支撑图
$$
\boxed{(p,u,v)=(1),\qquad(u,w,h)=(1).}
\tag{10}
$$
它们只用固定物理核，没有添加新的mean或P/N条件。

### 3.1 \((p,u,v)\) 的全曲率零点及原重数

先在A、B均有限的图工作。p=0给
\(\xi^2(\xi-2)(\xi+6)=0\)，保留 \(\xi=0\) 的平方厚度。

在三个精确线性面上：

- \(\xi=0\)：\(q=\zeta^2(\zeta-5)\)。因为 \(\zeta\) 是不同支撑单位，
  \(q=0,\partial_\zeta q=0\) 普通给
  \(\zeta-5=0,3\zeta-10=0\)，而
  \(3(\zeta-5)-(3\zeta-10)=-5\)。
- \(\xi=2\)：\(q=(\zeta-2)H_2\)，
  \(H_2=3\zeta^2-17\zeta+6\)。原 \(\zeta-2\) 单位付
  \(H_2,H_2'\)，且
  \(12H_2-(H_2')^2=-217\)。
- \(\xi=-6\)：\(q=-(\zeta+6)H_{-6}\)，
  \(H_{-6}=5\zeta^2+65\zeta+66\)。原 \(\zeta+6\) 单位付
  \(H_{-6},H_{-6}'\)，且
  \(20H_{-6}-(H_{-6}')^2=-2905\)。

所有右端为非零有理常数。由 \(\xi=0\) 的
\(1=A+\xi B\) 普通身份，用
\(1=A(1+\xi B)+\xi^2B^2\)
回到平方厚度；再把三个因子上的身份相乘，用完整
\(\xi^2(\xi-2)(\xi+6)\) 消去其乘积。这给有限图的完整第一式(10)，不是只取p的根。

无穷远用正规列 \(\widetilde V(\alpha)=(\alpha^5,\alpha^4,\ldots,1)\)。
若A在无穷远，原
$$
e_5^{\mathsf T}KV(\zeta)=-(1+\zeta),\qquad
e_5^{\mathsf T}KV'(\zeta)=-1
$$
直接付 \((u,v)=(1)\)。若B在无穷远，原
$$
V(\xi)^{\mathsf T}Ke_5=-(1+\xi),\qquad
V(\xi)^{\mathsf T}Ke_4=5(1+\xi+\xi^2)
$$
在u0商中给非零常数5，仍付 \((u,v)=(1)\)。
除L和参数低三角项只加u倍数。

这些是每个无穷远闭面的普通身份。与有限开图清分母所得的有限坐标幂，用相同有限几何和拼回相应标准射影图；两个点不能同时在同一无穷远闭面，因为A≠B已付。故第一式(10)保所有位置及其厚度。

### 3.2 \((u,w,h)\) 的完整三重极式排除

有限图记 \(\zeta=t\)、\(c=t+1\)，把(9)看作第一变量Z的三次：
$$
Q(Z)=cZ^3-MZ^2+NZ+D,
$$
$$
M=3t^2+3t+5,\quad N=t^3-3t^2+22t,\quad D=t^3-5t^2.
$$
记 \(T=Q''(\xi)/2=3c\xi-M\)。两个未经取商的普通身份是
$$
\boxed{M^2-3cN=T^2-3cQ'(\xi),}
$$
$$
\boxed{M^3+27c^2D
=27c^2\{Q(\xi)-\xi Q'(\xi)\}
+T^2(9c\xi-T).}
\tag{11}
$$
所以共同三重零理想包含
$$
C_4(c)=6c^4-54c^2+48c+25,
$$
$$
E_6(c)=27c^6-54c^5+54c^3+198c^2-225c+125.
$$
再作精确普通组合
$$
\boxed{
R_3=2E_6-(9c^2-18c+81)C_4
=-1296c^3+5409c^2-3888c-1775.}
\tag{12}
$$
不需反演c或其它新头。

为支付一个准确非零有理常数，取七阶Sylvester矩阵：
列依次是
\(C_4,cC_4,c^2C_4,R_3,cR_3,c^2R_3,c^3R_3\)，
行按次数0至6。其行列式非零，以下完全纸面的mod11短除证明这一点。令
$$
\bar P=6c^4+c^2+4c+3,\qquad
\bar Q=6\bar R_3=c^3+4c^2+3c+9.
$$
逐项普通恒等式为
$$
\bar P-(6c+9)\bar Q=2(c^2+5),
$$
$$
\bar Q-(c+4)(c^2+5)=9c,
$$
$$
(c^2+5)-5c(9c)=5
\qquad\text{在 }\mathbb F_{11}[c]\text{ 中}.
\tag{13}
$$
两首项也非零，故矩阵模11可逆，其整数行列式为非零有理单位。以其伴随矩阵第一列、再除该非零有理常数，构造次数分别至多2和3的两个有理多项式，得到
\(U C_4+V R_3=1\) 的完整普通身份。结合(11)–(12)，这就在原三重极式理想内返回1；没有执行行列式或多项式程序。

若A在无穷远，\((u,w)\) 已由
\(-(1+t)\) 与 \(5(1+t+t^2)\) 给常数5。
若B在无穷远，\((u,w)\) 已由
\(-(1+\xi)\) 与其导数−1给1。
与有限图的普通身份按3.1同样清有限坐标幂并拼合，得到第二式(10)的完整射影范围。

## 4. u0面先保原三次幂零，并准确付款p

现在令 \(J=I_{3+2}+(u)\)。在u0精确商中
$$
T_0=(p\epsilon^2,v\delta),\qquad T_0^2=0,\qquad
m=\tau T_0=\kappa p+\eta v.
$$
原(7)直接给
$$
\boxed{P_{A,0}=m^3\pmod{(u)},\qquad m^3\in J.}
\tag{14}
$$
本步不能把m删为零。先研究准确商 \(J+(m)\)，最终再提升(14)。

在这个商中
$$
\eta v=-\kappa p.
\tag{15}
$$
由第一式(10)，存在真实物理普通身份
\(1=A_p p+A_u u+A_v v\)。代(15)给
$$
\boxed{1=p(A_p-\kappa A_v/\eta)\pmod{(u,m)}.}
\tag{16}
$$
因此p只在这一准确条件商中为普通单位。本篇没有给一般3+2的p付款。

## 5. 完整原mean付款h，再由两个N源付w平方

在u=m=0商中，(5)给 \(d_B=\kappa h\)。
由完整(6)直接看第一块常数：
$$
e_{A,0}=0,\qquad
(\mathsf Dd)_{A,0}=\eta d_Bv=-\kappa^2ph,\qquad
d_{A,0}=0.
$$
所以真正原mean为
$$
\boxed{E_{A,0}=2\kappa^2ph\pmod{(u,m)}.}
\tag{17}
$$
由(16)和κ单位，h在该商中属于原理想。

随后在u=m=h=0精确商中，
$$
T_B=(w\epsilon,0),\qquad
d=(0,d_1,d_2;0,d_{B,1}),
$$
$$
\mathsf DT_0=\kappa p(T_0-T_B),\qquad
\mathsf DT_B=\kappa wT_1,
$$
$$
\tau(T_0T_1)=-\kappa pw,\qquad
\tau(T_BT_1)=-2\kappa pw.
\tag{18}
$$
完整(7)的polar准确是
$$
\begin{aligned}
B_N(Z,W)={}&\tau[(d-F)ZW]
-\tau Z\,\tau(dW)-\tau W\,\tau(dZ)\\
&+2F\tau Z\,\tau W+\frac12\tau(Z\mathsf DW).
\end{aligned}
$$
用(18)得到两个真实原来源
$$
\boxed{N_{A,1}=\kappa pw(F+\kappa p/2),}
$$
$$
\boxed{N_{B,0}=N(T_B)
=-\frac{\kappa w^2}{2}(F+\kappa p).}
\tag{19}
$$
例如第一式中
\(\tau[(d-F)T_0T_1]=F\kappa pw\)，
\(\tau(T_0\mathsf DT_1)=\kappa^2p^2w\)；
第二式中
\(\tau[(d-F)T_B^2]=-\kappa Fw^2\)，
\(\tau(T_B\mathsf DT_B)=-2\kappa^2pw^2\)。
这保留原矩阵项 \(\tau(Z\mathsf DZ)/4\)，未把它省掉或以自由二次型替换。

精确普通组合为
$$
\boxed{
w^2=-\frac{2w}{\kappa^2p^2}N_{A,1}
-\frac4{\kappa^2p}N_{B,0}
\pmod{(u,m,h)}.}
\tag{20}
$$
其分母只用本面已普通付清的κ和p。F不需逆，w不需逆，a或b均未用作分母。

## 6. 两次有限幂差完成整个u0面

在 \(J+(m)\) 中已由(17)返h。由第二式(10)，
$$
1=A_u u+A_w w+A_hh
$$
给 \(1=A+wB\)，其中 \(A\in J+(m)\)。
而(20)及h回填给 \(w^2\in J+(m)\)。固定二次身份
$$
1=A(1+wB)+w^2B^2
\tag{21}
$$
遂付
$$
1\in J+(m).
$$
这里p的条件逆按(16)回填；若先在p局部环书写(19)–(20)，只需乘其已有普通逆代表即可，不能遗留新的p非零开图。

于是有 \(1=A'+mB'\)，\(A'\in J\)。
再用(14)的真实三次厚度和固定有限式
$$
\boxed{1=A'(1+mB'+m^2B'^2)+m^3B'^3}
\tag{22}
$$
得到 \(1\in J=I_{3+2}+(u)\)，即(1)。

所有模 \((u)\)、\((u,m)\)、\((u,m,h)\) 的等式均来自(4)–(7)的有限多项式乘法。恢复未取商误差时，对每个变量使用有限差商；对单位逆使用
\(a^{-1}-b^{-1}=(b-a)/(ab)\)。
几何辅助理想(10)也已经给普通常数、实际三角运输及有限厚度拼合。因此(21)–(22)返回原标签，而非只对复点成立。

## 7. 新完成边界与下一原输入

由(1)，同一个原全单位3+2图中可写
$$
1=I_u+uV_u,\qquad I_u\in I_{3+2},
$$
故
$$
\boxed{u\in(\mathscr R/I_{3+2})^\times.}
\tag{23}
$$
原零面上条件支付的p、m=0、h=0、w平方以及相应位置关系不能搬到一般u非零图。后继必须从(2)–(8)的同一完整P/N/mean和物理Gram继续，保a、b及其余头的零纤维；不得套全单位4+1的x、p、q单位。

本篇仅排整个u0闭面，未宣布3+2排空。全部步骤为普通有限恒等式、固定原核的七阶伴随矩阵论证及有限幂差；没有运行数学程序或重放既成来源。
