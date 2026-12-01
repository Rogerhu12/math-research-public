# R150：平方列闭面的有限位置之后，真实四权与五幅度的二次—三次普通恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯证明；数学程序、import、AST、pilot和FIRST均为0。

## 1. 准确范围与所用旧付款

仍在 unique 2+2 半权、总和二的平方列整面J：
$$
a+b=c+d_{\rm wt}=1/2,\qquad \sum_iU_i-4m=0.
$$
J保原P16/H11、四mean、真实K和五个幅度、rank与所有定义费用。
本篇不迁移到一般四权图，不把该条件面当作全原问题。

使用：

- 平方列整面及σ、h1、k3的普通付款：
  **83bb732a89fbd099efe2e2343f3ce4503df364f5**。
- 两真实极式和g的普通恢复：
  **6764dd90ccffb81dabdc186d202c0d58ada68238**。
- 同块比值的Hankel源及整个J的有限必要位置：
  **9f9923280b8117995ab78207cb841cf3212b083d**。
- 真实六K边/五尺度和原权范围：
  **784895a4d91267c9ef3c196ad0f24d7faa74f4f1**。
- 旧二次邻值稿
  R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-sum-two-true-K-quadratic-neighbor-full-coefficient-module-and-relative-scale-sextic.md
  §2的准确同图单位h、k、A−B及原零点矩费用。

沿原定义，记
$$
h=b-a,\qquad k_{\rm wt}=d_{\rm wt}-c,\qquad
A=ab,\quad B=cd_{\rm wt},\quad \Delta_{\rm wt}=A-B.
\tag{1}
$$
h、kwt、A、B、Delta_wt以及a∞、b∞均在当前原图已付。
后续σ、h1、k3只在J中付款，仍保该限制。

原坐标为
$$
u_i=\gamma_i v(x_i),\quad
w_{\rm vec}=\gamma_we_5,\quad
K_w=\operatorname{Sym}^5(M_w)^{\mathsf T}K\operatorname{Sym}^5(M_w),
$$
$$
k(T)=K_w(e_5,v(T)),\qquad k_i=k(x_i),\qquad
U_i=\gamma_w\gamma_i k_i.
\tag{2}
$$
所有gamma、ki和活动差有原普通逆；没有任意归一幅度。

新结论是：在完整有限必要位置基上，四个真实trace权和五个幅度的
全部相对值可由一个三系数共同unit的二次式，再接一个真首一三次式恢复。
共同实际幅度仍作为单位变量保留。
这是既有位置有限结论的物理后继，不把旧第二/第三矩本身重报作新源。

## 2. 真实第一矩列与全部四个幅度的成对恢复

令V的第i行为(1,xi,xi²,xi³)，并置
$$
(\mu_0,\ldots,\mu_5)^{\mathsf T}=K_w^{-1}\operatorname{coef}(T-r),
$$
$$
\mathfrak c=V^{-\mathsf T}(\mu_0,\mu_1,\mu_2,\mu_3)^{\mathsf T}.
\tag{3}
$$
V的逆只使用旧活动差。mathfrak ci是纯位置表达式，
不是原trace权，也不作为任意新参数。

前篇的完整真实列给
$$
c^{\rm phys}=
\frac1{h_1}
(b_\infty\gamma_A,-b_\infty\gamma_B,
-a_\infty\gamma_C,a_\infty\gamma_D),
$$
$$
\boxed{
\epsilon_c:=\mathfrak c-c^{\rm phys}
=V^{-\mathsf T}(\epsilon_{00},\ldots,\epsilon_{03})^{\mathsf T}\in J^4.}
\tag{4}
$$
这里epsilon00..03明确来自原ell行、K及点列定义，
而非只是“在恢复商相等”。

每个mathfrak ci亦有普通单位来源：
若ui为ciphys的旧逆见证，则
$$
1-\mathfrak c_i u_i=(1-c_i^{\rm phys}u_i)-\epsilon_{c,i}u_i.
\tag{5}
$$
不在裸有限位置代数中倒未知Norm。

取两个真实幅度坐标
$$
\boxed{\Lambda=\frac{h_1}{b_\infty},\qquad
\eta=\frac{a_\infty}{b_\infty}.}
\tag{6}
$$
两者均已付；Lambda始终保留，不设为1。
定义纯位置/eta相对幅度
$$
\alpha_A=\mathfrak c_A,\quad
\alpha_B=-\mathfrak c_B,\quad
\alpha_C=-\mathfrak c_C/\eta,\quad
\alpha_D=\mathfrak c_D/\eta.
\tag{7}
$$
则全部实际幅度误差为
$$
\boxed{
(\gamma_i-\Lambda\alpha_i)
=\Lambda(-\epsilon_{c,A},\epsilon_{c,B},
\epsilon_{c,C}/\eta,-\epsilon_{c,D}/\eta).}
\tag{8}
$$
这是本篇的第一条全物理恢复，没有删原K或gamma的定义差。

## 3. 一个真实差头、两个纯位置中心及零邻值

因为deg k≤3，(3)直接给
$$
\sum_i\mathfrak c_i k_i
=\sum_{j=0}^3k_j\mu_j
=e_5^{\mathsf T}K_wK_w^{-1}\operatorname{coef}(T-r)=0.
\tag{9}
$$
这是纯位置中的字面等式；不需要另设第4或第5矩。

定义
$$
\Delta_0=\mathfrak c_Ak_A+\mathfrak c_Bk_B
=-\mathfrak c_Ck_C-\mathfrak c_Dk_D.
\tag{10}
$$
真实a∞=gammaA kA−gammaB kB，于是
$$
\Delta_0-a_\infty/\Lambda
=\epsilon_\Delta,\qquad
\epsilon_\Delta=\epsilon_{c,A}k_A+\epsilon_{c,B}k_B-\epsilon_a/\Lambda,
\tag{11}
$$
其中
$$
\epsilon_a=a_\infty-(\gamma_Ak_A-\gamma_Bk_B)
$$
是独立a∞的原定义差；精确定义时它字面为0。
故Delta0由旧a∞及Lambda普通付款，完整见证是
$$
1-\Delta_0\Lambda/a_\infty
=-\frac{\Lambda}{a_\infty}\epsilon_\Delta.
\tag{12}
$$

置
$$
X=\frac{\mathfrak c_Ak_A-\mathfrak c_Bk_B}{2\Delta_0},
\qquad
Y=\frac{-\mathfrak c_Ck_C+\mathfrak c_Dk_D}{2\Delta_0},
$$
$$
v=\left(X+\frac12,\ X-\frac12,\
\frac{Y+1/2}{\eta},\ \frac{Y-1/2}{\eta}\right),\qquad
s_U=\gamma_w\Lambda\Delta_0.
\tag{13}
$$
X、Y只依原五点及辅助r，Delta0的付款由(11)保全。

由(2)(7)(8)有
$$
\boxed{U=s_Uv+\epsilon_U,\qquad
\epsilon_{U,i}=\gamma_w k_i(\gamma_i-\Lambda\alpha_i).}
\tag{14}
$$
独立U和k的原定义差也同项加入。
因此sU单位有真实gamma、Lambda、Delta0来源，
而不是在有限位置商里任意选一个非零头。

记
$$
\bar m=\frac{X+Y/\eta}{2},\qquad
T_\Sigma=\sum_iU_i-4m,\qquad
\epsilon_m=\frac{\sum_i\epsilon_{U,i}-T_\Sigma}{4}.
$$
则命名面未取商的准确恢复为
$$
\boxed{m=s_U\bar m+\epsilon_m.}
\tag{15}
$$
因为sum vi=4mbar，(15)是字面身份；它保原m，没有提前用tau U替换。

## 4. 原m定义、两个半权与eta的真实旧单位

先在两个半权的可逆线性坐标中写
$$
(a,b,c,d_{\rm wt})=
\left(\frac14-\frac h2,\frac14+\frac h2,
\frac14-\frac{k_{\rm wt}}2,\frac14+\frac{k_{\rm wt}}2\right).
\tag{16}
$$
若独立保两个半权误差
$$
\epsilon_A=a+b-1/2,\ \epsilon_B=c+d_{\rm wt}-1/2,
$$
则前两权各增加epsilonA/2，后两权各增加epsilonB/2。
所有后续trace差都按这些实际增项运输，不把条件定义漏掉。

保原m定义
$$
T_0=\tau U-m.
$$
由(14)(15)，
$$
M_0:=\tau v-\bar m
=\frac{T_0-\tau\epsilon_U+\epsilon_m}{s_U}.
$$
用(16)计算tau v，得到
$$
\boxed{
\epsilon_k:=k_{\rm wt}+\eta h
=-2\eta\left(M_0-\epsilon_AX-\epsilon_BY/\eta\right)\in J.}
\tag{17}
$$
这里两项恰是独立半权误差在tau v中的完整两块和；
精确半权坐标中epsilonA=epsilonB=0。

令
$$
E_{\rm half}=\epsilon_A(1+\epsilon_A)-\epsilon_B(1+\epsilon_B).
$$
实际4Delta_wt=kwt²−h²+Ehalf，
所以未取商准确身份是
$$
\boxed{
(\eta^2-1)h^2
=4\Delta_{\rm wt}-E_{\rm half}
+2\eta h\epsilon_k-\epsilon_k^2.}
\tag{18}
$$
它给eta²−1的普通逆见证：
$$
1-(\eta^2-1)\frac{h^2}{4\Delta_{\rm wt}}
=\frac{E_{\rm half}+\epsilon_k^2-2\eta h\epsilon_k}{4\Delta_{\rm wt}}.
\tag{19}
$$
这里h、Delta_wt的付款范围正是原唯一2+2图，
未借某个特殊零边或另一个权族。
epsilonk²不可丢；eta本身已经由(6)付款。

## 5. 两个零点原矩的完整普通运输

令
$$
E_w^{\rm lit}=\tau U^2-2(\tau U)^2,\qquad
P_0=P_\tau(U),
$$
$$
P_\tau(Z)=(\tau Z)^3-\frac32(\tau Z)(\tau Z^2)
+\frac12\tau Z^3.
$$
Ew来自原零点第二矩；P0是原完整P在零点的实际评价，
其gammaw的三次尺度沿原零点字典付款。
不另添一个外部均值。

对保独立m的矩，定义
$$
E_2=\tau U^2-2m^2,\qquad E_3=\tau U^3-4m^3.
$$
准确有
$$
E_2=E_w^{\rm lit}+2T_0(\tau U+m),
$$
$$
\boxed{
E_3=2P_0+3mE_2+
T_0\{3\tau U^2-2[(\tau U)^2+m\tau U+m^2]\}.}
\tag{20}
$$
所以E2、E3都是原ordinary源，而不是只在m定义商里写出的矩。

令tau*的四权为
$$
\left(\frac14-\frac h2,\frac14+\frac h2,
\frac14+\frac{\eta h}2,\frac14-\frac{\eta h}2\right).
\tag{21}
$$
此处只先恢复kwt=−eta h，h尚未恢复。
于是
$$
\begin{aligned}
\delta\tau_j:=\tau(v^j)-\tau_*(v^j)
={}&-\frac{\epsilon_k}{2}(v_C^j-v_D^j)\\
&+\frac{\epsilon_A}{2}(v_A^j+v_B^j)
+\frac{\epsilon_B}{2}(v_C^j+v_D^j).
\end{aligned}
\tag{22}
$$
两个半权定义误差在(22)明列，不隐藏在tau*里。

由(14)(15)，全部二次和三次差为
$$
R_2=2s_U\tau(v\epsilon_U)+\tau(\epsilon_U^2)
-4s_U\bar m\epsilon_m-2\epsilon_m^2,
$$
$$
\begin{aligned}
R_3={}&3s_U^2\tau(v^2\epsilon_U)
+3s_U\tau(v\epsilon_U^2)+\tau(\epsilon_U^3)\\
&-12s_U^2\bar m^2\epsilon_m
-12s_U\bar m\epsilon_m^2-4\epsilon_m^3.
\end{aligned}
\tag{23}
$$
故
$$
\boxed{
E=\tau_*v^2-2\bar m^2
=\frac{E_2-R_2}{s_U^2}-\delta\tau_2,\qquad
C=\tau_*v^3-4\bar m^3
=\frac{E_3-R_3}{s_U^3}-\delta\tau_3.}
\tag{24}
$$
R2/R3的全部平方和立方误差保留，
尤其没有把raw m的误差提前设零。

## 6. 权差的线性恢复和primitive二次

对(13)(21)直接收项，
$$
E=-\frac{XY}{\eta}
+\frac18(1+\eta^{-2})
+h(Y/\eta-X).
\tag{25}
$$
三次矩与二次矩的完整组合是
$$
\boxed{
C-3\bar m E
=-\frac{1-\eta^{-2}}8
\left[h-\frac32(X-Y/\eta)\right].}
\tag{26}
$$
它只使用显示四值和半权，不要求四个邻值互不相等。

令
$$
h_*=\frac32(X-Y/\eta),\qquad
\epsilon_h=h-h_*.
$$
(19)(24)(26)给
$$
\epsilon_h=-\frac{8(C-3\bar m E)}{1-\eta^{-2}}\in J.
\tag{27}
$$
再把(27)代回(25)，得到真原二次
$$
\boxed{
q_\eta=(1-12X^2)\eta^2+16XY\eta+(1-12Y^2)
=8\eta^2\{E+\epsilon_h(X-Y/\eta)\}\in J.}
\tag{28}
$$
全k、h的恢复误差为
$$
h-h_*=\epsilon_h,\qquad
k_{\rm wt}-(-\eta h_*)=\epsilon_k-\eta\epsilon_h.
$$
因此最终四权
$$
(a_*,b_*,c_*,d_*)=
\left(\frac14-\frac{h_*}2,\frac14+\frac{h_*}2,
\frac14+\frac{\eta h_*}2,\frac14-\frac{\eta h_*}2\right)
\tag{29}
$$
与实际四权之差准确为
$$
\boxed{
(a-a_*,b-b_*,c-c_*,d_{\rm wt}-d_*)
=\frac12(-\epsilon_h,\epsilon_h,
-\epsilon_k+\eta\epsilon_h,\epsilon_k-\eta\epsilon_h).}
\tag{30}
$$
(16)的两个半权误差仍各按两项加回。

定义三个纯位置系数
$$
A_\eta=1-12X^2,\qquad B_\eta=16XY,\qquad C_\eta=1-12Y^2.
$$
有整系数有理恒等式
$$
\boxed{
1=A_\eta+C_\eta-A_\eta C_\eta+\frac9{16}B_\eta^2.}
\tag{31}
$$
故二次q_eta的三个系数共同生成单位理想。
**没有**把Aeta单独付成单位，也不删除其首项零面。

## 7. 全Artin底环上的二次环境，包含所有零头

令Bpos为前篇的完整必要位置代数，再按(5)(12)保全部实际位置支持。
它是有限Artin代数，长度delta至多599040；
独立r、全部四根及原重数都已保留。
再考虑准确商
$$
B_{\rm wt}=B_{\rm pos}[\eta,\eta^{-1}]/(q_\eta),
\tag{32}
$$
并保eta²−1、恢复的四权、h/k及其它旧单位像。
不选择位置根，不反某个未知位置Norm。

(31)使(32)在整个Artin底环上有限，长度至多2delta。
为避免把primitive多项式一般误称首一，给出完整论证。

对Bpos的每个完整Artin局部分量：

1. 若Aeta是单位，q/Aeta真首一二次，初始自由秩2。
2. 若Aeta为nil而Beta为单位，q有一个完整一次准备。
   以r0=−Ceta/Beta起步，在nil理想(Aeta)中作有限Newton提升；
   每次q′(r)=Beta+2Aeta r都以有限几何级数取逆。
   误差阶每步平方，nil理想消尽后得到q(r*)=0。
   然后字面分解为
   $$
   q_\eta=(\eta-r_*)(A_\eta\eta+B_\eta+A_\eta r_*).
   $$
   第二因子是常数单位加nil系数多项式，有限几何和给其逆。
   因而这个完整商等于首一一次商，未删任何nil。
3. 若Aeta、Beta均为nil，(31)迫Ceta单位；
   q/Ceta为1加nil系数多项式，故q本身为多项式单位，
   该分量为零商。

这些是所有Artin分量，而不是挑一个共轭或约化点。
局部分解及各自普通逆可由全有限代数的Fitting分解/有限伴随实现；
这里只使用有限结构证明，没有计算它们。
eta和其余实际支撑的局部化又是完整商分量，长度不增加。

因此
$$
\boxed{\dim_{\mathbb Q}B_{\rm wt}\le2\delta.}
\tag{33}
$$
(29)在同一个Bwt中恢复所有四个权。
所有首项零面和二次双根厚度均保留；
不声称完整商在Bpos上自由2。

## 8. 真实零点幅度：固定P9给首一三次

令
$$
\zeta=\gamma_w/\Lambda,\qquad
Q_i(T)=\alpha_iK_w(v(x_i),v(T)),\qquad
\bar G_{ij}=\alpha_i\alpha_jK_w(v(x_i),v(x_j)).
\tag{34}
$$
Q与Gbar完全由有限位置/eta和(7)定义，仍是同一个真实K。
真实四活动幅度及零点幅度为
$$
(\gamma_A,\gamma_B,\gamma_C,\gamma_D,\gamma_w)
=\Lambda(\alpha_A,\alpha_B,\alpha_C,\alpha_D,\zeta)
+\text{完整定义误差}.
\tag{35}
$$
zeta是实际已付比值，不任意设定公共尺度Lambda。

记tau_f为(29)最终恢复的权，
$$
\bar P(T)=P_{\tau_f}(Q(T)),\qquad p_9=[T^9]\bar P(T).
\tag{36}
$$
因为本J已支付k3且deg k=3，
$$
[T^9]k^3=k_3^3
$$
为旧单位。
故原完整P的**固定第九系数**恢复
$$
\boxed{q_\zeta=\zeta^3+p_9/k_3^3\in J.}
\tag{37}
$$
这是真首一三次，不需要另找一个成功的系数或反P的未知头。

为逐项说明(37)的未商来源，置
$$
q^{\rm raw}=\Lambda Q+\epsilon_q,\qquad
R^{\rm raw}=\Lambda\zeta k+\epsilon_R.
$$
这些误差由(8)、K、实际R及独立zeta定义全部给出。
对当前实际tau，记P3为满足P3(Z,Z,Z)=P(Z)的对称三线性极化。
则完整原P多项式满足
$$
\mathcal P^{\rm raw}
=\Lambda^3(\bar P+\zeta^3k^3)+E_P,
\tag{38}
$$
其中准确可取
$$
\begin{aligned}
E_P={}&3\Lambda^2P_{3,\tau}(Q,Q,\epsilon_q)
+3\Lambda P_{3,\tau}(Q,\epsilon_q,\epsilon_q)
+P_\tau(\epsilon_q)\\
&+\Lambda^3\{P_\tau(Q)-P_{\tau_f}(Q)\}\\
&+\epsilon_R\{(R^{\rm raw})^2
+R^{\rm raw}\Lambda\zeta k+\Lambda^2\zeta^2k^2\}.
\end{aligned}
\tag{39}
$$
每一项都含已显示的原定义或恢复误差。
最后括号保整个立方差，不丢gammaw的实际三次尺度。
因此(37)的准确普通乘子就是
$$
q_\zeta=
\frac{[T^9](\mathcal P^{\rm raw}-E_P)}
{\Lambda^3k_3^3}.
\tag{40}
$$

其中权差的普通系数也完全指定：
对任一出现的多项式F(a,b,c,d)，按A、B、C、D顺序逐个替换成(29)，
每步用
$$
x^j-y^j=(x-y)\sum_{i=0}^{j-1}x^{j-1-i}y^i.
$$
这样F(tau)−F(tau_f)给四个固定有限多项式乘子，
乘(30)和两个半权定义差返回。
该差商不取权差的逆。

## 9. 完整N/H和四mean在同一个有限核心中

原完整二次型采用
$$
N_{G,\tau}(Z)=
\frac12\tau((d-F)Z^2)-(\tau Z)\tau(dZ)
+F(\tau Z)^2+\frac14\tau(ZDZ),
$$
$$
D=G\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
d=D1,\quad F=\frac12\tau d.
\tag{41}
$$
它对G为一次、对Z为二次；没有只取某个自由矩阵条目。
BN仍为未除二的双极化。

记
$$
G^{\rm raw}=\Lambda^2\bar G+\epsilon_G,\qquad
m=\Lambda^2\zeta\Delta_0\bar m+\epsilon_m^{\rm all}.
\tag{42}
$$
若zeta独立，epsilon_mall由(15)再加
$$
\Lambda\Delta_0\bar m(\gamma_w-\Lambda\zeta)
$$
及实际m定义费用。
这些原量均随动，不把D、d、F或权保持错误的旧值。

由(41)准确有
$$
N_{G^{\rm raw},\tau}(q^{\rm raw})
=\Lambda^4N_{\bar G,\tau_f}(Q)+E_N,
$$
$$
\begin{aligned}
E_N={}&\Lambda^2 N_{\epsilon_G,\tau}(Q)
+\Lambda B_{N,G^{\rm raw},\tau}(Q,\epsilon_q)
+N_{G^{\rm raw},\tau}(\epsilon_q)\\
&+\Lambda^4
\{N_{\bar G,\tau}(Q)-N_{\bar G,\tau_f}(Q)\}.
\end{aligned}
\tag{43}
$$
G的线性与Z的二次保证(43)保全所有混合项；
权差仍按(30)(40)后的有限四步差商回返。

若原N保独立Draw、draw、Fraw，则再向EN加入以下完整定义费。
置
$$
\delta D=D^{\rm raw}-G^{\rm raw}\operatorname{diag}(\tau),\
\delta d=d^{\rm raw}-G^{\rm raw}\operatorname{diag}(\tau)1,\
\delta F=F^{\rm raw}-\tau(G^{\rm raw}\operatorname{diag}(\tau)1)/2.
$$
其准确附加项（在Z=qraw）为
$$
\frac12\tau((\delta d-\delta F)Z^2)
-(\tau Z)\tau(\delta d\,Z)
+\delta F(\tau Z)^2+\frac14\tau(Z\delta D Z).
$$
这些delta是原D/d/F定义差的有限线性组合，
不是重新冻结在尚未恢复的旧D或旧F。

同时
$$
m(R^{\rm raw})^2
=\Lambda^4\zeta^3\Delta_0\bar m\, k^2
+\epsilon_m^{\rm all}(R^{\rm raw})^2
+\Lambda^2\zeta\Delta_0\bar m\,
\epsilon_R(R^{\rm raw}+\Lambda\zeta k).
\tag{44}
$$
所以完整原H在去除已付Lambda⁴后，余下的基环多项式恰为
$$
\boxed{
\bar H(T)=N_{\bar G,\tau_f}(Q(T))
+\zeta^3\Delta_0\bar m\,k(T)^2.}
\tag{45}
$$
全部11系数都保留，(45)不是单个必要节点的替代。

为明示四mean也全部同步，令带横线的D、d、F使用Gbar和tau_f，
并设
$$
\epsilon_D=D^{\rm raw}-\Lambda^2\bar D,\quad
\epsilon_d=d^{\rm raw}-\Lambda^2\bar d,\quad
\epsilon_F=F^{\rm raw}-\Lambda^2\bar F.
$$
明列原定义差
$$
\Delta_D=D^{\rm raw}-G^{\rm raw}\operatorname{diag}(\tau),\
\Delta_d=d^{\rm raw}-D^{\rm raw}1,\
\Delta_F=F^{\rm raw}-\tau d^{\rm raw}/2.
$$
则准确为
$$
\epsilon_D=\epsilon_G\operatorname{diag}(\tau)
+\Lambda^2\bar G\operatorname{diag}(\tau-\tau_f)+\Delta_D,
$$
$$
\epsilon_d=\epsilon_D1+\Delta_d,\qquad
\epsilon_F=
\{\tau\epsilon_d+\Lambda^2(\tau-\tau_f)\bar d\}/2+\Delta_F.
$$
完整Draw、draw、Fraw都随同一实际参数恢复。

对
$$
e_i=\sum_j a_jG_{ij}^2
$$
有完整差
$$
\epsilon_{e,i}=
\Lambda^4\sum_j(a_j-a_{*,j})\bar G_{ij}^2
+\sum_j a_j(2\Lambda^2\bar G_{ij}\epsilon_{G,ij}
+\epsilon_{G,ij}^2).
$$
若ei也保独立变量，其原定义差再加到epsilon_e,i；
这里没有冻结未恢复的e、D、d或F。
原mean
$$
E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i
$$
于是满足
$$
\boxed{
\begin{aligned}
E_i^{\rm raw}-\Lambda^4\bar E_i
={}&\epsilon_{e,i}
-2(\epsilon_Dd^{\rm raw}+\Lambda^2\bar D\epsilon_d)_i\\
&-2\epsilon_{d,i}(d_i^{\rm raw}+\Lambda^2\bar d_i)
+4\epsilon_Fd_i^{\rm raw}
+4\Lambda^2\bar F\epsilon_{d,i}.
\end{aligned}}
\tag{46}
$$
全平方和交项都保留，四个Ei使用同一组恢复权和实际K。

因此完整P16、H11、四mean及其余原定义，
均能在同一个有限位置/eta/zeta基上写出，Lambda仅保其显示齐次幂。
所有实际节点、零点和原平方列条件继续加入；
没有只用(28)(37)替代完整系统。

## 10. 有限必要数据核心与保留的共同幅度

在Bwt上取初始首一三次
$$
B_{\rm rel}=B_{\rm wt}[\zeta]/(q_\zeta),
\tag{47}
$$
再保实际zeta及所有其它旧单位像。
其初始长度至多3倍Bwt；后续Artin支撑和商不增加长度。
由(33)，
$$
\boxed{
\dim_{\mathbb Q}B_{\rm rel}\le6\delta
\le3\,594\,240.}
\tag{48}
$$
若另处于旧k′(r)=0条件位置核心，delta≤768，
同一恢复给该条件面上的相对数据长度至多4608。
这里没有重算E8或复播任何旧结果。

(29)(34)(35)在Brel中恢复四权、四个活动幅度相对值和零点幅度相对值。
所有实际数据再映入
$$
B_{\rm rel}[\Lambda,\Lambda^{-1}],
\tag{49}
$$
并继续施全部(38)(45)(46)、原平方列系数、同点定义、rank和旧支撑。
Lambda仍是原h1/b∞，不是人为设定的公共尺度。
本篇只为这组真实位置/权/五幅度数据给有限相对核心；
不把整个ISP或任何未恢复的外部变量宣称有限。

每一步反向恢复都带(4)(8)(14)(15)(17)(23)(30)(39)(43)(46)的完整误差。
原已付逆的有限差继续用
$$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1},
\qquad
1-U_*e_U=(1-Ue_U)+(U-U_*)e_U.
\tag{50}
$$
因此不是从几何点选权、选根、任意选幅度后再声称回原。
全部零头、同一共轭域和nil厚度都在同一个必要代数中。

剩余原系数在该核心上的相容性、哪个Artin分量实际保留、
以及J是否为空均未判定；没有数学执行或新FIRST。
