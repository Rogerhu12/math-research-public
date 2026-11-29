# unit211 simple-B 的最后四个物理 jet：完整十五 jet 理想与双 mixed-N 恢复

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，零数学执行。** 本篇将已刊孤立零点八 jet 与 simple-B 的三条真实高 jet 接成完整原梯度模型。B 的一阶 P/N 条件由原分歧误差自动返回；在这两个自动方向、八个 Z-jet 和三条 B-jet 后，真正剩余的是一个二次 P 商及一个常数 N 商。它们可由 B 的 P 四、五、六阶 jet 和 N 三阶 jet 通过旧支撑单位的三角矩阵恢复。

特别，新增 N 三阶 jet 与既刊 N 二阶 jet 使用同一个实际 Hermite Wronskian，完整恢复两个 B–A mixed-N 值，而不仅给其非零或秩。全文保留所有 epsilon 误差、U 的原尺度和无穷远。这里的“完整”只指原条件的精确理想呈示，不表示当前临界图已经排空。

## 1. 原来源和同点约定

继续真实 simple-B、a=h=0 图，
$$
(Z,B)=(0,5)\quad\hbox{或}\quad(\infty,-1).
$$
保同一个原六维曲线、固定 K、支撑 2A+B+C+Z 和全部已付物理尺度。引用：

- [完整物理 mean 与原梯度理想](R150-appendix-unit211-physical-complete-mean-gradient-and-seventeen-Hermite-quotient-ideal.md)；
- [孤立零点的真实六基、八个梯度 jet 及九系数模型](R150-appendix-unit211-isolated-zero-physical-six-frame-eight-gradient-jets-and-nine-coefficient-model.md)；
- [simple-B 真六列、三条高 jet 与 mixed 极式恢复](R150-appendix-unit211-simple-B-six-confluent-columns-three-physical-jets-and-mixed-PN-recovery.md)，blob ae03684bdd2632a6370e9b12277c2d6a5d926c56。

令
$$
\Gamma(B)=g_B,\qquad
\epsilon=\Gamma'(B)-\beta g_B,\qquad
\mathcal U(B)=0,
$$
$$
\mathscr P=P(\Gamma)+\mathcal U^3,\qquad
\mathscr N=N(\Gamma)+m\mathcal U^2.
\tag{1}
$$
Gamma、mathcal U 是同一原 lift；P,N 是固定真实活动 Gram 和 Frobenius 迹给出的齐次三、二次多项式。m 是同一个原零点均值，不重新规范。epsilon 的四分量属于真实分歧关联理想。

记
$$
Z_j=(\partial_z-\beta)^j\Gamma(B),\qquad
b_j=(\partial_z-\beta)^j\mathcal U(B).
\tag{2}
$$
于是 Z0=gB、Z1=epsilon、b0=0、b1=a，且 a=mathcal U'(B) 是原已付单位。b2、b3、b4 可以为零，本篇不反它们。

这些 Zj 都是实际四向量。由于 Gamma 的普通次数至多五，
$$
\boxed{
Z_6=-\sum_{j=0}^{5}\binom6j\beta^{6-j}Z_j.
}
\tag{3}
$$
(3) 是完整普通身份，不把 Z6 作为一个自由新 jet，也不反 beta。此前真六列的 Hermite 身份给 Z2、Z3，以及通过同一有限五次多项式给其余 Zj；全部二十一项 Gram 配对仍固定。

## 2. 全部物理标签与两个自动的一阶条件

定义
$$
J_{P,r}=(\partial_z-3\beta)^r\mathscr P(B),\qquad
J_{N,r}=(\partial_z-2\beta)^r\mathscr N(B).
\tag{4}
$$
若原有限 chart 中
$$
4\mathscr P=\eta^3\sum_{j=0}^{15}z^j\partial_{V_j}\mathcal Q_3,\qquad
-6\mathscr N=\eta^2\sum_{j=0}^{10}z^j\partial_{H_j}\mathcal Q_3,
$$
其中 eta 是同一旧单位 lift 尺度，则每个本篇使用的 jet 都有完整原标签
$$
\boxed{
J_{P,r}=\frac{\eta^3}{4}
\sum_{j=0}^{15}\sum_{h=0}^{\min(r,j)}
\binom rh(-3\beta)^{r-h}(j)_hB^{j-h}\,
\partial_{V_j}\mathcal Q_3,
}
$$
$$
\boxed{
J_{N,r}=-\frac{\eta^2}{6}
\sum_{j=0}^{10}\sum_{h=0}^{\min(r,j)}
\binom rh(-2\beta)^{r-h}(j)_hB^{j-h}\,
\partial_{H_j}\mathcal Q_3.
}
\tag{5}
$$
下降乘积为零的项按零读取，没有负幂分母。P 使用 r=2,...,6，N 使用 r=2,3；没有对仅在临界商中成立的式子求导。

齐次 Euler 和 U(B)=0 给普遍身份
$$
\boxed{
\mathscr P'(B)-3\beta P_B=DP(g_B)[\epsilon],\qquad
\mathscr N'(B)-2\beta N_B=DN(g_B)[\epsilon].
}
\tag{6}
$$
所以在原 PB、NB 及分歧误差商中，两条一阶条件自动成立。本篇不把它们重新计为新增原条件。

## 3. 最后四条 jet 的准确展开，含全部分歧误差

D^jP 和 D^jN 均按通常 j 阶微分定义，不采用带额外阶乘的极化约定。以下所有 P 的低阶导数在 gB 处求值；D³P 为常三线性型。

完整四阶式为
$$
\boxed{\begin{aligned}
J_{P,4}={}&DP[Z_4]+3D^2P[Z_2,Z_2]+36a^2b_2\\
&+4D^2P[\epsilon,Z_3]+6D^3P[\epsilon,\epsilon,Z_2].
\end{aligned}}
\tag{7}
$$
完整五阶式为
$$
\boxed{\begin{aligned}
J_{P,5}={}&DP[Z_5]+10D^2P[Z_2,Z_3]
 +60a^2b_3+90ab_2^2\\
&+5D^2P[\epsilon,Z_4]+10D^3P[\epsilon,\epsilon,Z_3]
 +15D^3P[\epsilon,Z_2,Z_2].
\end{aligned}}
\tag{8}
$$
完整六阶式为
$$
\boxed{\begin{aligned}
J_{P,6}={}&DP[Z_6]+15D^2P[Z_2,Z_4]+10D^2P[Z_3,Z_3]
 +15D^3P[Z_2,Z_2,Z_2]\\
&+90a^2b_4+360ab_2b_3+90b_2^3\\
&+6D^2P[\epsilon,Z_5]+15D^3P[\epsilon,\epsilon,Z_4]
 +60D^3P[\epsilon,Z_2,Z_3].
\end{aligned}}
\tag{9}
$$
最后的完整三阶 N 式为
$$
\boxed{
J_{N,3}=DN(g_B)[Z_3]+3D^2N[\epsilon,Z_2]+6mab_2.
}
\tag{10}
$$

这里给出全部系数的普通来源。令 P(x)=T(x,x,x)，T 对称三线性，则
$$
(\partial-3\beta)^rP(\Gamma)\big|_B
=\sum_{i+j+k=r}\frac{r!}{i!j!k!}T(Z_i,Z_j,Z_k).
\tag{11}
$$
把含 Zi=Z1=epsilon 的项全部保留，r=4,5,6 即分别得到 (7)–(9)。例如 r=6 的 (4,2,0)、(3,3,0)、(2,2,2) 分别给 15D²P、10D²P、15D³P；没有将最后一项误作 15P(Z2)。

U 的三次同样用 (11)，但 b0=0。r=6 只有 (4,1,1)、(3,2,1)、(2,2,2) 三类，分别给 90a²b4、360ab2b3、90b2³。N 的二线性展开给 (10)。因此 (7)–(10) 都是在原环中的精确恒等式；每个 epsilon 误差已经是其四个分量的明确多线性倍数。

## 4. 新 N 三阶条件把两个 B–A mixed-N 值同时恢复

沿真六列稿，取实际数据 D0、D1、DC、DZ 和实际系数 re、se：
$$
Z_2=2\sum_er_eD_e+(\ell_2-\theta^2)g_B-2\theta\epsilon,
$$
$$
Z_3=6\sum_es_eD_e+(\ell_3+2\theta^3)g_B
       +3(\ell_2+\theta^2)\epsilon,
\qquad e=0,1,C,Z.
\tag{12}
$$
所有 De 都是原 g0、g1、gC、U0V 的同点旧单位变换。已刊实际 Wronskian 为
$$
\Delta_B=r_0s_1-r_1s_0
=\frac{(B-C)^2(B-Z)^2}
 {[(A-B)^2(A-C)(A-Z)]^2},
\tag{13}
$$
所以 DeltaB 为旧支撑单位；r1 也是旧单位。

记 mathsf Ne=DN(gB)[De]。既刊 N 二阶残差和本篇新增三阶残差为
$$
\Psi_R=\sum_er_e\mathsf N_e+ma^2,\qquad
\boxed{\Psi_S=\sum_es_e\mathsf N_e+mab_2.}
\tag{14}
$$
由 (10)、(12)，其完整普通返回为
$$
\boxed{\begin{aligned}
6\Psi_S={}&J_{N,3}-2(\ell_3+2\theta^3)N_B\\
&-3(\ell_2+\theta^2)DN(g_B)[\epsilon]
-3D^2N[\epsilon,Z_2].
\end{aligned}}
\tag{15}
$$
PsiR 的原 N 二阶身份保留于前篇。因此在 epsilon、NB 已保留的商中，两条 N jet 与 PsiR、PsiS 双向等价。

设
$$
R_C^N=r_C\mathsf N_C+r_Z\mathsf N_Z,\qquad
S_C^N=s_C\mathsf N_C+s_Z\mathsf N_Z.
$$
实际二阶 adjugate 给
$$
\boxed{\begin{aligned}
\mathsf N_0={}&
\frac{-s_1(R_C^N+ma^2)+r_1(S_C^N+mab_2)}{\Delta_B}
+\frac{s_1\Psi_R-r_1\Psi_S}{\Delta_B},\\
\mathsf N_1={}&
\frac{s_0(R_C^N+ma^2)-r_0(S_C^N+mab_2)}{\Delta_B}
+\frac{-s_0\Psi_R+r_0\Psi_S}{\Delta_B}.
\end{aligned}}
\tag{16}
$$
这两项是 DN(gB) 的 B–A 混合值，不是 DN(g0)[g1]。再用已刊真实 D0/D1 的三角旧单位变换，即同时恢复 DN(gB)[g0]、DN(gB)[g1]，并保原 gC、V 的两混合项。

(16) 从不反 b2 或任何 mixed 值；b2=0 整面也保留。P 的两个对应 B–A mixed 值仍由既刊 P 二、三阶 jet 恢复。故四个 B–A mixed P/N 数值都在同一真实六列中返回，不能被一个自由 Gram 的 rank 条件替代。

## 5. 从既有节点和十一条新增 jet 到最后四系数

为避免把某一坐标图的十二标签数与完整物理值混同，令 Ival 表示当前原节点与 mean 理想：它含完整活动 mean、零点二矩，以及 P/N 在 2A+B+C+Z 上的全部真实值/jet。它通过既刊 U-atlas 与物理 Hermite 身份准确运输到各图的原完整标签；原 E0/P0/N0 已恢复的图只删去相应恒零生成元，不改变理想。

孤立零点的已刊八个普通 jet 记为
$$
p_j=[(z-Z)^j]\mathscr P,\quad 1\le j\le5,\qquad
n_j=[(z-Z)^j]\mathscr N,\quad 1\le j\le3.
\tag{17}
$$
它们始终是实际六列的原物理系数，不是自由 jet。当前特殊 Z 具有更高 U 自零阶，但本节只使用早已支付的 U 至少二重零，因此不借新的最高头或更多未列 jet。

定义
$$
J_{11}=I_{\rm val}+(\epsilon)
 +(p_1,\ldots,p_5,n_1,n_2,n_3)
 +(J_{P,2},J_{P,3},J_{N,2}).
\tag{18}
$$
在所有支撑有限的一张旧单位 chart，(6)、既有节点标签和 (17)、(18) 给
$$
D_P=(z-A)^2(z-B)^4(z-C)(z-Z)^6,\qquad \deg D_P=13,
$$
$$
D_N=(z-A)^2(z-B)^3(z-C)(z-Z)^4,\qquad \deg D_N=10.
\tag{19}
$$
两者都首一。对完整原多项式作普通长除，准确得到
$$
\mathscr P=D_PS_P+R_P,\quad \deg S_P\le2,\quad [R_P]\subset J_{11},
$$
$$
\mathscr N=D_NS_N+R_N,\quad \deg S_N\le0,\quad [R_N]\subset J_{11}.
\tag{20}
$$

为什么余式的每个系数都有普通标签？对任意多项式，在各个互异节点处依次作首一 Taylor 除法，两个节点幂因子的 Bézout 只需支撑差的正幂。A、C、Z 的余数由 Ival 与 (17) 返回；B 的零、一阶由 PB/NB 和 (6) 返回，二、三阶由 (18) 的下三角 gauge 变换返回。重复这个有限步骤就是 (20) 的具体 Hermite 左逆，其全部分母只为旧支撑差及非零有理阶乘。没有只比较几何点零集。

还可把上述余式标签写成一个固定有限公式。对 D=D_P 或 D_N，令 mX 为 (19) 中节点 X 的重数，LX=D/(z-X)^mX，并令 IX(h) 是 LX(X+h) 的逆幂级数截到 h^(mX-1)。它只用递推
$$
v_0=\ell_0^{-1},\qquad
v_n=-\ell_0^{-1}\sum_{i=1}^{n}\ell_i v_{n-i},
\qquad \ell_0=L_X(X)\in\mathcal O^\times.
$$
定义
$$
H_{X,j}(z)=(z-X)^jL_X(z)
\left[I_X(z-X)\right]_{<m_X-j}\quad(0\le j<m_X).
$$
那么对 F=mathscr P 或 mathscr N，对应的实际余式精确为
$$
\boxed{
R_F(z)=\sum_X\sum_{j=0}^{m_X-1}
H_{X,j}(z)\frac{F^{(j)}(X)}{j!}.
}
\tag{20a}
$$
原各节点 jet 及 (6)、(18) 的三角 gauge 身份逐项代入 (20a)，就是全部原乘子；它不依赖未来计算才定义。

因此原完整梯度的精确剩余清单是 SP 的三系数和 SN 的一常数。它们尚未因为“只有四项”而为零；下面给它们与四条明确原 jet 的双向关系。

## 6. 最后四 jet 的旧单位三角矩阵

写 h=z-B，
$$
S_P=a_0+a_1h+a_2h^2,\qquad S_N=c_0,
$$
$$
H_P(z)=(z-A)^2(z-C)(z-Z)^6,\quad
H_N(z)=(z-A)^2(z-C)(z-Z)^4.
$$
这里 a0,a1,a2,c0 仅是本节的商系数，与活动 trace 权或原尺度 c0 无关。令
$$
H_P(B+h)=h_0+h_1h+h_2h^2+\cdots,\qquad
\widehat h_1=h_1-3\beta h_0,\quad
\widehat h_2=h_2-3\beta h_1+\frac92\beta^2h_0,
$$
$$
n_0=H_N(B).
\tag{21}
$$
h0=(B-A)²(B-C)(B-Z)^6、n0=(B-A)²(B-C)(B-Z)^4 都是旧支撑单位。

将 (20) 的带标签余式全部保留，逐阶读取得到
$$
\begin{aligned}
J_{P,4}&=24h_0a_0+\mathcal E_4,\\
J_{P,5}&=120(h_0a_1+\widehat h_1a_0)+\mathcal E_5,\\
J_{P,6}&=720(h_0a_2+\widehat h_1a_1+\widehat h_2a_0)+\mathcal E_6,\\
J_{N,3}&=6n_0c_0+\mathcal E_N,
\end{aligned}
\qquad
\mathcal E_4,\mathcal E_5,\mathcal E_6,\mathcal E_N\in J_{11}.
\tag{22}
$$
每个 E 就是相应 gauge 导数作用于 (20) 已有普通标签的余式；不是未构造的新理想成员。

(22) 对四个商系数的矩阵下三角，行列式准确为
$$
24\cdot120\cdot720\cdot6\,h_0^3n_0.
\tag{23}
$$
它只含旧单位。因此依次除 h0、n0 并回代得到完整普通反向。具体
$$
a_0=\frac{J_{P,4}-\mathcal E_4}{24h_0},
$$
$$
a_1=\frac{J_{P,5}-\mathcal E_5}{120h_0}
-\frac{\widehat h_1}{h_0}a_0,
$$
$$
a_2=\frac{J_{P,6}-\mathcal E_6}{720h_0}
-\frac{\widehat h_1}{h_0}a_1-\frac{\widehat h_2}{h_0}a_0,\qquad
c_0=\frac{J_{N,3}-\mathcal E_N}{6n_0}.
\tag{24}
$$
不需反任何未知 SP/SN 最高项、beta、b2 或导数系数。

由 (20)–(24) 得精确原理想等式
$$
\boxed{
J_{\rm full}
=J_{11}+(J_{P,4},J_{P,5},J_{P,6},J_{N,3}).
}
\tag{25}
$$
此处 Jfull 也包含固定 simple-B 分歧关联误差。换言之，除既有节点/mean/分歧外，整原梯度可由八个 Z jet 和七个 B jet 呈示：
$$
p_1,\ldots,p_5,\ n_1,n_2,n_3,\quad
J_{P,2},\ldots,J_{P,6},\ J_{N,2},J_{N,3}.
\tag{26}
$$
总数十五；B 的两条一阶条件已由 (6) 支付，所以没有把原十七商的两个冗余方向计作新输入。这里没有断言这十五项在实际原商中代数独立。

## 7. 无穷远和全部非约化厚度

(19) 的首一表达是在一张全部支撑有限的坐标图中使用。原 A1 单位已付 A 避 0、2、-6、infinity，B 为 5 或 -1，Z 为 0 或 infinity。取两个固定射影变换，分别把原 2 或 -6 移到新无穷远；只 C 可能撞其中之一，而两个图覆盖所有 C 及其非约化邻域。

原六维曲线、K、活动列和 P/N 梯度系数在每图同步作固定可逆变换。局部参数的各阶 jet 变换是下三角，其对角只含非零参数导数及 lift 尺度正幂。已有低 jet 一同保留后，(17)、(18)、(25) 的理想不依赖图；不将某一个图内的 leading coefficient 当作全局单位。

也可以把 (19) 看作二元齐次因子：P 剩余的是一个二元二次，N 剩余的是一个标量。这个表述不会在 C=infinity 时错误地把“有限次数下降”当成少一个原条件。

每一步均使用普通首一余式、显示多线性 epsilon 项或旧单位三角矩阵。任一位置因子重数、原尺度增厚以及 Hcal 的任意零面都仍保留；没有只用点集覆盖替代 scheme 恒等式。

## 8. 新输入的边界

本篇没有重算旧八个 Z jet 或已刊三个 B jet。真正新增是最后四条完整物理条件的显示展开与 (25) 的精确完备性，以及 N 三阶给出的双 mixed-N 恢复 (16)。

后继可以在真实 whole 位置/尺度模型中读取这十五项，或读取与它们等价的完整 P/N 系数；两者必须保持同一个固定 K、实际六列、所有原 mean 与完整尺度。这里没有执行两种模型的比较程序，也没有把条件完备性说成当前原图为空。

所有既有数学执行的未返回尾继续冻结。尤其不允许把 (25) 当作从旧 Hcal 源中抽出几列、重新排序、改算法或加预算的许可。本篇只有普通证明，没有数学运行。
