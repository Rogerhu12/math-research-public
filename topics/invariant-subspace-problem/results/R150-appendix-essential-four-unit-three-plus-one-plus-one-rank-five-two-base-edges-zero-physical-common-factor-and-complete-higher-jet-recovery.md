# R150：全单位3+1+1两基边零面的真实公共因子、完整13P/9N与高jet双坐标普通恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 本篇始终在同一原 rank H5、全单位支撑 $3A+B+C$ 的 $u=v=0$ 条件商工作。此前已用真实原方程付出 $p=0$ 与 $\kappa\mathcal V_1qwr\ell\nu$ 单位。

新增三项相容的原来源结果：

- 原物理 quintic 的共同线性因子可普通除去，完整十六最高和十一次高分别等价于一个实际完整 quartic 的十三、九个系数；该 quartic 的五个系数仍构成原代数的一组基；
- 原第三 $N$ 系数给同三参数模型一条尚未使用的具体余式；
- 原 $P_{A,5},N_{A,4}$ 对真实 $T_3$ 的两个三重点坐标有已付单位行列式，并有全原误差恢复；同一双行来源递推保留每个更高实际 jet。

没有将这条实际曲线换成任意自由 quartic，也没有排空整个条件图。

## 1. 同一原条件商与完整物理形式

使用已付的：

- [3+1+1原十五源和实际坐标](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [真实 $\nu$ 单位](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-first-mean-jet-unit.md)，blob **36eab05e2886598a89f0c99e560df21c74dbe40b**；
- [方差单位及原 $p$ 本身消去](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-variance-unit-and-exact-curvature-elimination.md)，blob **95964c60f4ba3a652e1b24ac677a140cf825f606**；
- [三参数与两项固定K关系修订版](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-three-parameter-recovery-and-fixed-Gram-relations.md)，blob **e85c16d55f074c1fcd04f81d8c80d75be76385d2**。

完整来源是 [外均值长度五原代数](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md) §3–6 的同一 $L,\tau,K$，以及原全部物理 $P/N$。不使用 $3+2$ 或 rank H4 的头付款。

令
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau=(a,0,\kappa;b;c),\quad a+b+c=1.
$$
在 $\mathscr R/(I+(u,v))$ 中，前稿普通给
$$
p=0,\quad
\kappa,b,c,\ell,\nu,q,w,r,\mathcal V_1\text{ 都为单位},
\qquad
\mathcal V_1=\nu^2-\frac12(bw^2+cr^2).
\tag{1}
$$
真实前几行是
$$
T_0=0,\quad T_1=(q\epsilon^2;w;r),\quad
T_2=(q\epsilon+s\epsilon^2;h;j),
$$
$$
T_B=(w\epsilon+h\epsilon^2;0;\ell),\quad
T_C=(r\epsilon+j\epsilon^2;\ell;0),
$$
$$
d=D1=(\nu\epsilon+d_2\epsilon^2;B_0;C_0),
\quad
\kappa h=B_0-c\ell,\quad
\kappa j=C_0-b\ell,\quad
\kappa d_2=2F-bB_0-cC_0.
\tag{2}
$$

原形式为
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau((d-F)Z^2)-\tau Z\,\tau(dZ)
+F(\tau Z)^2+\frac14\tau(ZDZ).
\tag{3}
$$
记 $P^{[3]}$ 为 $P$ 的标准对称三线性化，
$B_N(X,Y)=N(X+Y)-N(X)-N(Y)$。以下所有微分与极化均来自 (3)。

## 2. 真实共同因子及完整系数理想等价

本条件图的曲率已保全为 $A=2,-6$ 两个完整分量，故可用同一有限物理坐标 $z$；没有选择两个 simple 点的某一个二次根。

令 $v(z)=(1,z,\ldots,z^5)^{\mathsf T}$，原支撑向量 $X(t)=v(t)/L(t)$ 在五维代数内按实际 jets 取值。定义未除第二变量 $L(z)$ 的真实多项式
$$
Q(z)=X(t)^{\mathsf T}Kv(z)\in\mathscr A[z].
$$
其次数至多五。准确有
$$
Q(A)=L(A)T_0.
$$
因为原 $L(A)$ 为单位且 $p\in I+(u,v)$，$Q(A)$ 的五个坐标都在同一原条件理想中。按首一线性因子作字面除法：
$$
\boxed{
Q(z)=(z-A)\widetilde Q(z)+Q(A),\qquad
\deg\widetilde Q\le4.}
\tag{4}
$$
没有反演 $A$ 或对曲线作新的 projective 选择。

未取 $Q(A)=0$ 商，完整误差就是
$$
\begin{aligned}
P(Q)-(z-A)^3P(\widetilde Q)
={}&3(z-A)^2P^{[3]}(\widetilde Q,\widetilde Q,Q(A))\\
&+3(z-A)P^{[3]}(\widetilde Q,Q(A),Q(A))
+P(Q(A)),
\end{aligned}
$$
$$
N(Q)-(z-A)^2N(\widetilde Q)
=(z-A)B_N(\widetilde Q,Q(A))+N(Q(A)).
\tag{5}
$$
故全部误差系数都由原 $p,u,v$ 回填。

乘 $(z-A)^3$ 的系数变换是首一三角变换：从最高次数依次读取即可普通恢复 $P(\widetilde Q)$ 的全部十三系数。乘 $(z-A)^2$ 同理恢复 $N(\widetilde Q)$ 的九个系数。结合 (5)，在同一条件商中有准确的系数理想等号
$$
\boxed{
\begin{aligned}
([z^j]P(Q):0\le j\le15)
&=([z^j]P(\widetilde Q):0\le j\le12),\\
([z^j]N(Q):0\le j\le10)
&=([z^j]N(\widetilde Q):0\le j\le8).
\end{aligned}}
\tag{6}
$$
双方乘子是首一除法与 (5) 的有限普通多项式。原五个 mean 坐标仍完整保留，不因 (6) 而减少。

### 2.1 实际quartic仍是五列基，不降支撑rank

设 $\mathsf E$ 为原五个支撑列组成的真实 $6\times5$ 矩阵。全部点差、原 $L$ 与参数首项已付，因此同一 confluent Hermite 插值给 $\mathsf L\mathsf E=I_5$；这里只使用旧支撑单位。$Q$ 的 $5\times6$ 系数矩阵为
$$
\mathsf Q=\mathsf E^{\mathsf T}K.
$$
它有实际右逆
$$
\mathsf Y=K^{-1}\mathsf L^{\mathsf T},\qquad
\mathsf Q\mathsf Y=I_5.
$$
令 $\mathsf R$ 为 $\widetilde Q$ 的五个系数列，$\mathsf M_A$ 为乘 $(z-A)$ 的 $5\times6$ 系数矩阵。由 (4)，在同一条件商
$$
\mathsf Q=\mathsf R\mathsf M_A,\qquad
\mathsf R(\mathsf M_A\mathsf Y)=I_5.
$$
所以
$$
\boxed{
\det\mathsf R\,\det(\mathsf M_A\mathsf Y)=1.}
\tag{7}
$$
这给真实 quartic 基的普通单位来源，而非仅看某点 rank。原 $Q(A)$ 不为零时的误差正是 (4) 的常数列，仍由同一 $p,u,v$ 回填。

(7) 没有把 $\widetilde Q$ 的五列宣布为自由变量；它们仍全部来自原固定 $K,L$、三重点和两个实际 simple 点。

## 3. 真第三N系数：不增加参数的新增低式

设完整对称物理 germ 为
$$
G(\epsilon,\xi)=T_0+\xi T_1+\xi^2T_2+\xi^3T_3+\cdots.
$$
第二变量不截为三阶。准确有
$$
N_{A,3}=B_N(T_0,T_3)+B_N(T_1,T_2).
\tag{8}
$$
按 §5.1 的有限专门化记号，若在未取商原环读本节，再保
$$
e_{N,3}=B_N^{\rm actual}(T_1,T_2)
-\sigma[B_N^{\rm actual}(T_1,T_2)],
\qquad
\mathcal E_{N,3}=B_N(T_0,T_3)+e_{N,3}.
$$
$e_{N,3}$ 是 $(p,u,v)$ 的有限普通倍数；以下低式使用同一 $\sigma$ 评估，因而 $N_{A,3}-\mathcal E_{N,3}$ 等于相应低项。

令
$$
B_1=bwB_0+crC_0,\qquad E_1=4F\nu-2B_1.
$$
直接用 (3) 与原 $D$，得到完整式
$$
\boxed{
\begin{aligned}
B_N(T_1,T_2)-\frac{d_2E_1}{2}
={}&-\kappa q\mathcal V_1\\
&+bh[(w-\nu)B_0-Fw]
+cj[(r-\nu)C_0-Fr]\\
&+\frac{bc\ell}{2}(rh+wj).
\end{aligned}}
\tag{9}
$$
例如其原 $D$ 项是
$$
\tau(T_1DT_2)=\kappa q(bw^2+cr^2)+bc\ell(wj+rh),
$$
而
$$
\tau(dT_2)=\kappa\nu q+bB_0h+cC_0j.
$$
因此 (9) 保留了完整 $\kappa q\mathcal V_1$，不是只对 simple 部分计算。

使用前稿同源三参数
$$
y=\nu/w,\quad t=r/w,\quad V=\mathcal V_1/w^2,\quad
z=\kappa q/w,\quad
f=F/\ell,\quad B=B_0/\ell,\quad C=C_0/\ell,
\quad\Lambda=\kappa w^2/\ell^2,
$$
以及 $Y=t(B-c)+(C-b)$，(8)–(9) 给新的真余式
$$
\boxed{
\begin{aligned}
\frac{\Lambda}{w^3}
\left(N_{A,3}-\mathcal E_{N,3}-\frac{d_2E_1}{2}\right)
={}&-\Lambda zV\\
&+b(B-c)[(1-y)B-f]\\
&+c(C-b)[(t-y)C-ft]
+\frac{bc}{2}Y.
\end{aligned}}
\tag{10}
$$
$\mathcal E_{N,3}$ 的两类误差都由既付的 $p,u,v$ 消回。此前原十五来源只列到 $N_2$；本式是尚未用的第三物理 $N$ 系数。没有声称它与全部旧余式代数独立，也不把它当作一个自由新增约束。

## 4. 两个原梯度的完整五坐标表

记三重点幂等元为 $e_A$，两个 simple 幂等元为 $e_B,e_C$。按
$(e_A,\epsilon,\epsilon^2,e_B,e_C)$ 给出两梯度。

由 (3)，
$$
DP(T_1)[Z]
=3\mathcal V_1\,\tau Z
-3\nu\,\tau(T_1Z)+\frac32\tau(T_1^2Z).
$$
因此
$$
\begin{array}{c|ccccc}
Z&e_A&\epsilon&\epsilon^2&e_B&e_C\\ \hline
DP(T_1)[Z]
&3a\mathcal V_1-3\kappa q\nu
&0&3\kappa\mathcal V_1
&A_B&A_C
\end{array}
\tag{11}
$$
其中
$$
A_B=\frac{3b}{2}(w^2-2\nu w+2\mathcal V_1),\qquad
A_C=\frac{3c}{2}(r^2-2\nu r+2\mathcal V_1).
$$

完整 $B_N(T_1,\cdot)$ 表为
$$
\begin{array}{c|ccccc}
Z&e_A&\epsilon&\epsilon^2&e_B&e_C\\ \hline
B_N(T_1,Z)
&L_A&-\kappa\mathcal V_1&\kappa E_1/2&L_B&L_C
\end{array}
\tag{12}
$$
这里
$$
\begin{aligned}
L_A={}&-\kappa Fq-\kappa\nu d_2
+\frac a2E_1+\frac12[B_1-bc\ell(w+r)],\\
L_B={}&b[(w-\nu)B_0-Fw+E_1/2]+\frac{bc r\ell}{2},\\
L_C={}&c[(r-\nu)C_0-Fr+E_1/2]+\frac{bc w\ell}{2}.
\end{aligned}
\tag{13}
$$
特别
$$
D\epsilon=(0,\ 0,\ \kappa q;\ \kappa w;\ \kappa r),
\qquad D\epsilon^2=0
$$
在此条件商中给
$B_N(T_1,\epsilon)=-\kappa\nu^2+\kappa(bw^2+cr^2)/2$；
这核清 (12) 的单位头符号。

按未知坐标顺序 $(\epsilon^2,\epsilon)$，两行的真实头矩阵为
$$
\boxed{
\begin{pmatrix}
3\kappa\mathcal V_1&0\\
\kappa E_1/2&-\kappa\mathcal V_1
\end{pmatrix},\qquad
\det=-3\kappa^2\mathcal V_1^2\in\mathscr R_0^\times.}
\tag{14}
$$
$E_1$ 不必先置零才得到这个单位行列式，也没有引进另一个头。

## 5. 真PA5/NA4与T3两个坐标的完整恢复

对角原等向恒等式 $G(\xi,\xi)=0$ 的三次系数给
$G_{03}+G_{12}=0$。因此真实第三行的首坐标准确为 $-q$，写
$$
T_3=(-q+\eta_3\epsilon+\theta_3\epsilon^2;\ w_3;\ r_3).
\tag{15}
$$
$w_3,r_3$ 是同一实际物理 germ 在两个 simple 点的第三系数，不是新自由列。

未取 $T_0=0$ 商，原来源的全部误差是
$$
\begin{aligned}
\mathcal E_{P,5}
={}&3P^{[3]}(T_0,T_0,T_5)
+6P^{[3]}(T_0,T_1,T_4)
+6P^{[3]}(T_0,T_2,T_3),\\
P_{A,5}-\mathcal E_{P,5}
={}&DP(T_1)[T_3]+\frac12D^2P(T_1)[T_2,T_2],
\end{aligned}
$$
$$
\mathcal E_{N,4}=B_N(T_0,T_4),\qquad
N_{A,4}-\mathcal E_{N,4}
=B_N(T_1,T_3)+N(T_2).
\tag{16}
$$
这些 $\mathcal E$ 全部是 $(p,u,v)$ 的显式有限倍数；没有把原第四、第五行虚设为零。

令
$$
M_{22}=\kappa q^2+bh^2+cj^2,\qquad L_{12}=bwh+crj,
$$
$$
C_{12}
=\frac32(bwh^2+crj^2)-\frac32\nu M_{22}
-3d_2L_{12}+3\nu d_2^2.
\tag{17}
$$
这是完整 $\tfrac12D^2P(T_1)[T_2,T_2]$。完整另一低项为
$$
\boxed{
\begin{aligned}
N(T_2)
={}&\frac12[bB_0h^2+cC_0j^2-FM_{22}]\\
&-d_2(\kappa\nu q+bB_0h+cC_0j)+Fd_2^2\\
&+\frac{\kappa q}{2}L_{12}+\frac{bc\ell}{2}hj.
\end{aligned}}
\tag{18}
$$
其 $D$ 项核为
$\tau(T_2DT_2)=2\kappa qL_{12}+2bc\ell hj$。

### 5.1 原环与p=0评估之间的全部有限差

表 (11)–(13) 及 (17)–(18) 是同一 $p=u=v=0$ 条件商的评估。为了在未取该商的原环内回填，先在原 Gram/trace 多项式呈示上定义 $\sigma$：仅将 $p,u,v$ 置零，保留其余原坐标和 $T_3$ 的实际坐标；$D,d,F$ 必须按原矩阵同步评估，不能把它们的 $p$ 项另行保留。这里不是另造一个可实现的物理族，只是有限多项式差商的记号。

置
$$
W_P=DP(T_1)[T_3]+\tfrac12D^2P(T_1)[T_2,T_2],
\qquad
W_N=B_N(T_1,T_3)+N(T_2),
$$
其中右边在这一定义中使用未专门化的完整原 $T_1,T_2,D,d,F$，并令
$$
e_P=W_P-\sigma W_P,\qquad
e_N=W_N-\sigma W_N,\qquad
e_{E1}=E_1-\sigma E_1.
$$
每个误差都有字面的有限普通表达
$$
W-\sigma W=p\,\delta_pW+u\,\delta_uW+v\,\delta_vW,
$$
按 $p,u,v$ 顺序作差；对单项 $X^m-(X^*)^m$ 使用
$(X-X^*)\sum_{j=0}^{m-1}X^{m-1-j}(X^*)^j$。
若实际坐标有旧单位分母，先乘完整该分母再作同一有限差商。所有这些误差都在 $(p,u,v)$，由此前的 $p\in I+(u,v)$ 普通回填。

所以未取商时应使用
$$
\widetilde{\mathcal E}_{P,5}=\mathcal E_{P,5}+e_P,
\qquad
\widetilde{\mathcal E}_{N,4}=\mathcal E_{N,4}+e_N.
$$
准确有
$P_{A,5}-\widetilde{\mathcal E}_{P,5}=\sigma W_P$、
$N_{A,4}-\widetilde{\mathcal E}_{N,4}=\sigma W_N$。
以下表中 $E_1$ 在这种未取商读法下为 $\sigma E_1=E_1-e_{E1}$；其余 $d,F$ 等也按同一 $\sigma$。这补全了梯度与低项中的 $p$ 费用，不只保留 (16) 的含 $T_0$ 项。

### 5.2 两坐标的普通返回

定义不含 $\eta_3,\theta_3$ 的真实表达式
$$
\theta_*=
\frac{q(3a\mathcal V_1-3\kappa q\nu)
-A_Bw_3-A_Cr_3-C_{12}}{3\kappa\mathcal V_1},
$$
$$
\eta_*=
\frac{N(T_2)-qL_A+L_Bw_3+L_Cr_3}
{\kappa\mathcal V_1},
\qquad
\widehat\eta_*=\eta_*+\frac{E_1\theta_*}{2\mathcal V_1}.
\tag{19}
$$
由 (11)–(16)，有完整 ordinary 恢复
$$
\boxed{
\theta_3-\theta_*=
\frac{P_{A,5}-\widetilde{\mathcal E}_{P,5}}{3\kappa\mathcal V_1},}
$$
$$
\boxed{
\begin{aligned}
\eta_3-\widehat\eta_*
={}&-\frac{N_{A,4}-\widetilde{\mathcal E}_{N,4}}{\kappa\mathcal V_1}\\
&+\frac{E_1(P_{A,5}-\widetilde{\mathcal E}_{P,5})}
{6\kappa\mathcal V_1^2}.
\end{aligned}}
\tag{20}
$$
全部分母都是 (1) 的旧单位。$w_3,r_3$ 和真实位置仍保留；(20) 没有声称任意两个数都可来自原曲线。

## 6. 同一双行的有限高jet递推

对每个固定 $j\ge3$，原 $P_{A,j+2}$ 除去含 $T_0$ 的全部项后，包含未知 $T_j$ 的项恰为 $DP(T_1)[T_j]$；其余是
$$
\mathcal L_j^P=
\sum_{\substack{i_1+i_2+i_3=j+2\\1\le i_\alpha\le j-1}}
P^{[3]}(T_{i_1},T_{i_2},T_{i_3}).
\tag{21}
$$
这是有序三指标的有限和，所以自动保正确重数。原 $N_{A,j+1}$ 同样给
$$
B_N(T_1,T_j)+\mathcal L_j^N,\qquad
\mathcal L_j^N=
\frac12\sum_{\substack{i+k=j+1\\2\le i,k\le j-1}}
B_N(T_i,T_k).
\tag{22}
$$
例如 $j=3$ 时两项分别是 (17) 和 $N(T_2)$。

一旦 $T_j$ 的三项真实坐标
$(T_{j,A0},T_{j,B},T_{j,C})$ 保留，同一矩阵 (14) 就给它两个三重点高坐标的有限 ordinary 恢复。每个固定阶的含 $T_0$ 误差仍是实际有限多项式，按 (16) 相同方式回原 $p,u,v$。

在未取条件商的原环中，每个固定 $j$ 的梯度表与有限低项也加上实际评估减 $\sigma$ 评估的差 $e_{P,j},e_{N,j}$，采用 §5.1 同一有限差商规则；它们全在 $(p,u,v)$。因此这一步同时保原 $T_0$ 高项和 $T_1,T_2,D,d,F$ 专门化费用，而不把两者混为同一项。

这里不存在新增无穷来源：原 $P(Q)$、$N(Q)$ 就是 §2 的十五次、十次物理多项式。将它们在 $A$ 展开、乘原 $L(\xi)^{-3}$ 或 $L(\xi)^{-2}$、以及作已付首项的同一实际参数换元时，每个固定系数都是原十三、九个系数的有限普通组合；只用 $L(A)$ 与参数首项的旧逆。故 (21)–(22) 对超出多项式原次数的规范 germ 系数也只是原有限来源的后果，不需要分析收敛或新的函数方程。

## 7. 准确新增范围

本篇给出的都是同一实际 $u=v=0$ 原图的输入：

- 完整物理系数理想的十三 $P$、九 $N$ 及原五 mean；
- 真实 quartic 系数基的单位来源；
- 同三参数模型中的原第三 $N$ 余式 (10)；
- 真 $P_{A,5},N_{A,4}$ 的双坐标恢复及有限更高阶普通递推。

此前曲率两个整分量、两个实际 simple 点、全部原 $L$、权和尺度、其余物理系数均保持。共同因子没有降低支撑 rank，也没有把 rank H4 或 $3+2$ 的单位迁来。没有进行数学执行或准备一个已注册目标的替代尾；整个 $3+1+1$ 和普通 ISP 仍开放。
