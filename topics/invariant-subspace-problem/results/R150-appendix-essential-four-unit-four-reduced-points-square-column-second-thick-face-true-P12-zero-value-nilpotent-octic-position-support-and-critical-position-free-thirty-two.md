# R150：平方列退化第二厚面的真P一、二阶、零值幂零的八次位置支撑与整临界位置初始32维

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：完整纯数学结论；数学程序、import、AST、pilot与FIRST均为0。

## 1. 准确来源与两个不同的新范围

只续前篇 blob **83bb732a89fbd099efe2e2343f3ce4503df364f5**：
原 unique 2+2 半权、总和二的同一四活动点图中，
$$
a+b=c+d_{\rm wt}=\frac12,\qquad \sum_iU_i-4m=0.
\tag{1}
$$
不把下述半权恒等式迁到一般四权。

前篇的闭面是
$$
J=I+\operatorname{coef}\{k^2-\Phi\operatorname{Rec}(k^2)\},
\quad \Phi(A,B,C)=A\xi^2+2B\xi\upsilon+C\upsilon^2.
$$
全部4阶minor与这个系数理想普通相等。I仍含全原P16/H11、
mean、真实K及所有定义和尺度，不是只取一个自由Gram。

同篇已普通支付
$$
a_\infty,\ b_\infty,\ \sigma,\ h_1,\ k_3,\quad
r=-h_0/h_1,\quad x_i-r,
$$
并保
$$
H=b_\infty\xi-a_\infty\upsilon=h_0+h_1T+\epsilon_H,\quad
e=k(r),\quad e^2\in J.
\tag{2}
$$
没有支付 e、k′(r)、任何位置判别式。

在 r 取
$$
x=q_B^\circ(r),\quad y=q_D^\circ(r),\quad
\mathsf S=abG^\circ_{AB},\quad
\mathsf T=c\,d_{\rm wt}G^\circ_{CD},\quad
\Delta=\mathsf S-\mathsf T=2g_{\rm sc}.
$$
Δ为同图真实旧尺度单位，不是某个位置norm。
记
$$
\mathfrak M=x-y,\qquad
\mathfrak L=\mathsf Sx-\mathsf Ty.
\tag{3}
$$
前篇完整Hermite/真实N零阶已经给
$$
\mathscr R/J\simeq
\mathscr R/(J,\mathfrak M^2)\times
\mathscr R/(J,\mathfrak L^2).
\tag{4}
$$
第一厚面付 x、y、Lfrak，第二厚面付 Mfrak。
本篇§2–6在第二厚面
$$
J_L=(J,\mathfrak L^2)
\tag{5}
$$
工作，得到新的真实切向头和 e 的位置支撑。
§7另研究整个 J 上的条件面 (J,k′(r))，
不把它说成(5)的全部或整个原图。

## 2. 同点实际向量、误差和完整二阶P

所有查询极式、γw和m保持前篇真实定义。置
$$
Q_j=[Z^j]q^\circ(r+Z),\quad
\chi=k'(r),\quad k_2^r=[Z^2]k(r+Z),\quad k_3=[Z^3]k(r+Z).
$$
因此原完整多项式为
$$
\mathcal P^\circ=P(q^\circ)+\gamma_w^3k^3,\qquad
\mathcal H^\circ=N_{G^\circ}(q^\circ)+m\gamma_w^2k^2.
\tag{6}
$$
m继续为原独立实际值，没有先去掉其mean定义差。

前篇给以下未商表示：
$$
Q_{\rm pair}=(x,x,y,y),\quad
c_e=\frac{b_\infty^2\chi}{\sigma h_1},\quad
V_e=(a_\infty c_e/b_\infty,0,c_e,0),
$$
$$
Q_0=Q_{\rm pair}+eV_e+E,\qquad
E=(\delta_A,0,\delta_C,0),
\tag{7}
$$
其中
$$
\delta_C=-\frac{\widetilde F'(r)}{2\sigma h_1},\quad
\delta_A=(a_\infty\delta_C+\epsilon_H(r))/b_\infty,
\qquad e^2=\widetilde F(r)/b_\infty^2.
\tag{8}
$$
E的每个坐标和e²都已逐项回原J，没有把它们删去再宣未取商。

令
$$
A=ab,\qquad B=c\,d_{\rm wt},\quad
X=Q_{1,A}-Q_{1,B}=\xi'(r),\quad
Y=Q_{1,C}-Q_{1,D}=\upsilon'(r),
$$
$$
\psi=AX^2-BY^2.
\tag{9}
$$
A、B是原trace权的单位乘积；它们不是前篇Rec(k²)的系数AΦ、BΦ。

P的对称三线性极化P3规范为P3(X,X,X)=P(X)。
半权给字面
$$
P(Q_{\rm pair})=0,\quad DP(Q_{\rm pair})=0,
$$
$$
P_3(Q_{\rm pair},U,V)
=\frac{\mathfrak M}{2}
\{A(U_A-U_B)(V_A-V_B)
-B(U_C-U_D)(V_C-V_D)\}.
\tag{10}
$$
可直接由
$
P=3M(A\xi^2-B\upsilon^2)/2
-2A(a-b)\xi^3-2B(c-d_{\rm wt})\upsilon^3
$
展开，其中
$
M=2(aq_A+bq_B-cq_C-d_{\rm wt}q_D).
$
该恒等式只用于本半权范围。

记 $\mathcal P_j=[Z^j]\mathcal P^\circ(r+Z)$。
完整二阶原式是
$$
\mathcal P_2=
DP(Q_0)[Q_2]+3P_3(Q_0,Q_1,Q_1)
+3\gamma_w^3(e^2k_2^r+e\chi^2).
\tag{11}
$$
按(7)作普通有限展开，定义
$$
B_{P2}=
6P_3(Q_{\rm pair},V_e,Q_2)
+3P_3(V_e,Q_1,Q_1)+3\gamma_w^3\chi^2,
$$
$$
\begin{aligned}
E_{P2}={}&3e^2\{P_3(V_e,V_e,Q_2)+\gamma_w^3k_2^r\}\\
&+6P_3(Q_{\rm pair}+eV_e,E,Q_2)
+3P_3(E,E,Q_2)+3P_3(E,Q_1,Q_1).
\end{aligned}
$$
于是
$$
\boxed{\mathcal P_2=\frac32\mathfrak M\psi+eB_{P2}+E_{P2}.}
\tag{12}
$$
E_P2的每项都由(8)回J；真实γw³两项均保。
令
$$
Z_P=\frac23(\mathcal P_2-E_{P2})\in J.
$$
有
$$
\mathfrak M\psi=Z_P-\frac23eB_{P2},
$$
$$
\boxed{
\mathfrak M^2\psi^2
=Z_P\left(Z_P-\frac43eB_{P2}\right)
+\frac49e^2B_{P2}^2.}
\tag{13}
$$
在J_L内，Mfrak已由原CRT支付，所以ψ²有完整ordinary来源。
这里只先得到平方，不把ψ直接设零。

## 3. 两个真实切向值的完整单位见证

由(2)置
$$
\epsilon_h=b_\infty X-a_\infty Y-h_1=\epsilon_H'(r)\in J.
\tag{14}
$$
为了支付Y，定义独立多项式
$$
f_Y(Z)=A(h_1+a_\infty Z)^2-Bb_\infty^2Z^2,\qquad
\kappa_Y=A^2h_1^4.
$$
则
$$
f_Y(Y)=b_\infty^2\psi-E_Y,\qquad
E_Y=A\epsilon_h\{2(h_1+a_\infty Y)+\epsilon_h\}.
$$
因此
$$
f_Y(Y)^2=b_\infty^4\psi^2
-E_Y(2b_\infty^2\psi-E_Y)\in J_L.
\tag{15}
$$
其常数项为κY，它是已有单位。首一Z差商
$$
R_Y(Z)=\frac{f_Y(Z)^2-\kappa_Y}{Z}
$$
是普通多项式，并没有取Z或Y的逆。
令
$$
Y^\#=-R_Y(Y)/\kappa_Y.
$$
有明确
$$
\boxed{1-YY^\#=f_Y(Y)^2/\kappa_Y\in J_L.}
\tag{16}
$$

同理定义
$$
f_X(Z)=Aa_\infty^2Z^2-B(b_\infty Z-h_1)^2,\qquad
\kappa_X=B^2h_1^4,
$$
$$
E_X=B\epsilon_h\{2(b_\infty X-h_1)-\epsilon_h\}.
$$
完整式为
$$
f_X(X)=a_\infty^2\psi-E_X,\qquad
f_X(X)^2=a_\infty^4\psi^2-E_X(2a_\infty^2\psi-E_X).
$$
取
$$
R_X(Z)=\frac{f_X(Z)^2-\kappa_X}{Z},\qquad
X^\#=-R_X(X)/\kappa_X,
$$
得到
$$
\boxed{1-XX^\#=f_X(X)^2/\kappa_X\in J_L.}
\tag{17}
$$
两式保ψ²、epsilon_h及所有原source，不借残域非零或未知范数。

由此可以在J_L使用真实切向比
$$
\theta=X/Y,\qquad
\left(\theta^2-\frac BA\right)^2=\frac{\psi^2}{A^2Y^4}\in J_L,
$$
$$
1-(b_\infty\theta-a_\infty)\frac Y{h_1}
=-\epsilon_h/h_1.
\tag{18}
$$
这给一个完整首一四次的必要呈示，保两根及其平方厚度。
它不是宣称整个物理商自由4；其余原条件、支撑与原尺度均仍加入。
没有选平方根，也没有支付 A a∞²−B b∞² 的未知norm。

## 4. 原P一阶支付e乘真实临界头

定义
$$
T_{\rm dot}=A(a_\infty/b_\infty)X-BY.
$$
从(9)(14)有完整字面式
$$
\boxed{
a_\infty\psi-b_\infty XT_{\rm dot}
=BY(h_1+\epsilon_h).}
\tag{19}
$$
令
$$
U=-\frac{BYh_1}{b_\infty X},\qquad
\eta_T=\frac{a_\infty\psi-BY\epsilon_h}{b_\infty X}.
$$
X、Y的逆只按(16)(17)使用，故U为有普通来源的单位，
$$
T_{\rm dot}=U+\eta_T,\qquad \eta_T^2\in J_L.
$$
取完整两项逆
$$
T_{\rm dot}^\#=(U-\eta_T)/U^2,\qquad
\boxed{1-T_{\rm dot}T_{\rm dot}^\#=\eta_T^2/U^2\in J_L.}
\tag{20}
$$
没有先反一个含ψ的未知参数头。

完整一阶P为
$$
\mathcal P_1=DP(Q_0)[Q_1]+3\gamma_w^3e^2\chi.
$$
按(7)(10)逐项展开，得
$$
\boxed{\mathcal P_1=3\mathfrak M c_e eT_{\rm dot}+E_{P1},}
\tag{21}
$$
其中全部误差为
$$
\begin{aligned}
E_{P1}={}&3e^2\{P_3(V_e,V_e,Q_1)+\gamma_w^3\chi\}\\
&+6P_3(Q_{\rm pair}+eV_e,E,Q_1)+3P_3(E,E,Q_1).
\end{aligned}
\tag{22}
$$
真实γw³项在此完整保留。
$\mathcal P_1$是原16系数的有限移点组合，E_P1由(8)回J。

由于 $c_e=b_\infty^2\chi/(\sigma h_1)$，
且Mfrak、b∞、σ、h1和Tdot均已普通支付，有
$$
\boxed{
e\chi=\frac{\sigma h_1}
{3\mathfrak M b_\infty^2T_{\rm dot}}
(\mathcal P_1-E_{P1})\in J_L.}
\tag{23}
$$
所有逆均指(16)(17)(20)及前篇的真实见证；
有限乘积误差还回同一原理想。

式(23)没有把χ、e单独付款。
特别χ=0整面与e的一阶nil仍保，不能从这个乘积推删任一分支。

## 5. 两厚面各自的真实N零值法向恢复

本节把前篇N0 CRT后的真实Q0写成精确形式，
便于继续一阶H，而不是把原N0当自由两因子。

令 eA=(1,1,0,0)、1=(1,1,1,1)。完整N给
$$
N(1)=0,\quad B_N(1,e_A)=\Delta/2.
\tag{24}
$$
前篇(53)–(54)给
$
\mathfrak M\mathfrak L=Z_N-2e\mathfrak B
$
且e²、ZN在J。
故在J_M=(J,Mfrak²)中，由Lfrak单位付 eMfrak∈J_M；
在J_L中，由Mfrak单位付 eLfrak∈J_L。
例如取 $l^\#$ 与 $\epsilon_L=1-\mathfrak Ll^\#$，
完整身份是
$$
e\mathfrak M
=l^\#eZ_N-2l^\#e^2\mathfrak B+\epsilon_Le\mathfrak M.
\tag{25}
$$
后一面用Mfrak的原逆作相同字面式。
所以各自的两个nil量的全部二次积都保来源。

在第一厚面置 $W_M=\mathfrak M e_A+eV_e+E$。
由(7)，Q0=y1+WM，其中y已付。
完整误差
$$
\mathcal E_M=yB_N(1,E)+N(W_M)+m\gamma_w^2e^2
$$
在J_M中，因为每个Mfrak²、eMfrak、e²、E坐标均有上述普通来源。
于是
$$
\mathcal H^\circ(r)
=y\{\Delta\mathfrak M/2+eB_N(1,V_e)\}+\mathcal E_M.
$$
定义
$$
\mu_M=-2B_N(1,V_e)/\Delta,\qquad
\epsilon_M=\frac{2(\mathcal H^\circ(r)-\mathcal E_M)}{y\Delta}.
$$
有
$$
\mathfrak M=\mu_Me+\epsilon_M,\quad
Q_0=y1+e\widetilde V_M+\widetilde E_M,
$$
$$
\widetilde V_M=V_e+\mu_Me_A,\quad
\widetilde E_M=E+\epsilon_Me_A,\quad
B_N(1,\widetilde V_M)=0.
\tag{26}
$$
这是全厚度的实际恢复，不把Mfrak直接设为0。

在第二厚面定义
$$
W_0=e_A-\frac{\mathsf S}{\Delta}1.
$$
它的两块值为 $-\mathsf T/\Delta,-\mathsf S/\Delta$，
因此
$$
N(W_0)=0,\qquad B_N(W_0,1)=\Delta/2,\qquad
Q_{\rm pair}=\mathfrak M W_0+\frac{\mathfrak L}{\Delta}1.
$$
置
$$
W_L=\frac{\mathfrak L}{\Delta}1+eV_e+E,
$$
$$
\mathcal E_L=\mathfrak M B_N(W_0,E)+N(W_L)+m\gamma_w^2e^2.
$$
由于eLfrak、e²、Lfrak²、E都有原来源，E_L∈J_L。
于是
$$
\mathcal H^\circ(r)
=\mathfrak M\{\mathfrak L/2+eB_N(W_0,V_e)\}+\mathcal E_L.
$$
取
$$
\mu_L=-2B_N(W_0,V_e),\qquad
\epsilon_L'=\frac{2(\mathcal H^\circ(r)-\mathcal E_L)}{\mathfrak M},
$$
即得
$$
\mathfrak L=\mu_Le+\epsilon_L',\quad
Q_0=\mathfrak M W_0+e\widetilde V_L+\widetilde E_L,
$$
$$
\widetilde V_L=V_e+\frac{\mu_L}{\Delta}1,\quad
\widetilde E_L=E+\frac{\epsilon_L'}{\Delta}1,\quad
B_N(W_0,\widetilde V_L)=0.
\tag{27}
$$
没有倒S、T、N的某个主子式或新接触参数。

两式统一写作Q0=A0Wbase+eVtilde+Etilde，
其中第一面(A0,Wbase)=(y,1)，第二面为(Mfrak,W0)。
完整H一阶继续是
$$
\boxed{
\mathcal H_1
=A_0B_N(W_{\rm base},Q_1)
+e\{B_N(\widetilde V,Q_1)+2m\gamma_w^2\chi\}
+B_N(\widetilde E,Q_1).}
\tag{28}
$$
全部m、γw²及tildeE费用保。
虽然A0已付，这只把对应真实线性值恢复为e的倍加原误差，
不将那个线性值直接删除。

## 6. 固定K的八次位置多项式与e的普通支撑

沿前篇完整原两图，J内可取原零点的有限坐标w，且w,w−2,w+6已经支付。
原固定K及真实 $M_w=((w,-1),(1,0))$ 给
$$
k(T)=(w+1)+5T-2wB_{\rm pos}T^2+w^2A_{\rm pos}T^3,
$$
$$
A_{\rm pos}=w^2+4w-12,\qquad B_{\rm pos}=w^2+3w-6.
\tag{29}
$$
这里的 Apos、Bpos 只表示显示的位置多项式，与§5振幅 A0 区别。

写
$$
k(r+Z)=e+\chi Z+B_2Z^2+a_3Z^3,\quad
a_3=k_3=w^2A_{\rm pos},\quad B_2=-2wB_{\rm pos}+3a_3r.
$$
三次判别式在平移后完全不变，直接标准四系数展开给
$$
\begin{aligned}
\mathfrak D_k
={}&B_2^2\chi^2-4a_3\chi^3-4B_2^3e-27a_3^2e^2
+18a_3B_2\chi e\\
={}&eU+\chi V,
\end{aligned}
$$
$$
U=-4B_2^3+18a_3B_2\chi-27a_3^2e,\qquad
V=\chi(B_2^2-4a_3\chi).
\tag{30}
$$
这只是原k的字面系数身份，不借任何判别式约化理想。

把(29)代入同一四系数式，得
$$
\mathfrak D_k=w^2E_8(w),
$$
$$
\begin{aligned}
E_8(w)={}&100B_{\rm pos}^2-500A_{\rm pos}
+32w(w+1)B_{\rm pos}^3\\
&-27w^2(w+1)^2A_{\rm pos}^2
-180w(w+1)A_{\rm pos}B_{\rm pos}.
\end{aligned}
\tag{31}
$$
每项的w²因子在未商式中已显示。
E8最高系数为32−27=5，
$$
E_8(0)=9600,\quad E_8(2)=13888,\quad E_8(-6)=1673280.
\tag{32}
$$
例如在2或−6，A0=0，分别只需 Bpos=4 或12代入两项。
这不是调用任何旧三邻E8程序结果，也没有导入其条件单位。

在J_L中，将(30)乘e，并用(23)，立即得到
$$
\boxed{
eE_8(w)=w^{-2}\{e^2U+(e\chi)V\}\in J_L.}
\tag{33}
$$
所以e这层nil的支撑落在实际八次位置上。
这不是E8∈J_L，也不是e∈J_L或χ为单位。
只有另在真正E8开图，才可沿(33)支付e本身属于相应局部化原理想。

## 7. 另一个准确条件面：整k′(r)零的32维初始位置代数

本节独立取
$$
J_{\rm crit}=(J,\chi),\qquad\chi=k'(r),
\tag{34}
$$
可以涵盖两个CRT厚面，未假定Lfrak²。
保持e²的原费用，不把e设零。

由(30)有完整平方身份
$$
\boxed{
w^4E_8(w)^2
=e^2U^2+\chi(2eUV+\chi V^2).}
\tag{35}
$$
w已付，故E8²在整个Jcrit有普通来源。
这保了完整平方厚度，没有先在E8约化商选择一个位置根。

初始常数代数取
$$
B_{16}=\mathbb Q[w]/(E_8(w)^2/25).
\tag{36}
$$
分母25仅为非零有理数；它真首一16次，故以1,…,w15为基自由16。
在整个B16中，w、w−2、w+6都已有明确普通逆。
对u=0,2,−6，记cu=E8(u)≠0，并取
$$
q_u(w)=\frac{E_8(w)^2-c_u^2}{w-u},\qquad
e_u=-q_u(w)/c_u^2.
$$
有限首一差商给
$$
\boxed{1-(w-u)e_u=E_8(w)^2/c_u^2.}
\tag{37}
$$
所以a3=w²(w−2)(w+6)的逆可以在整个B16用这些实际多项式相乘，
不取未知Norm或挑一个因子。

令b2=−2wB0。真实临界方程是
$$
\chi=3a_3r^2+2b_2r+5=0.
$$
因此接完整首一二次
$$
\boxed{
B_{32}=B_{16}[r]/
\left(r^2+\frac{2b_2}{3a_3}r+\frac5{3a_3}\right).}
\tag{38}
$$
这里的a3逆由(37)在整个B16支付；
B32初始以 $w^ir^j$（0≤i<16，j=0,1）为基自由32。
实际e²、所有活动点、权、尺度、germ和原P/H仍必须在同一点加入，
故不把实际物理商或其后支撑局部化误称自由32。

甚至r也有显示的普通逆
$$
\boxed{1-r\left(-\frac{3a_3r+2b_2}{5}\right)=\chi/5.}
\tag{39}
$$
这仅在(34)付款，不迁整个J。
原旧坐标中移动点是(wr−1:r)，(39)在此条件面将其完整送入有限图；
其它J面r=0的原无穷点此前始终保留。

“32维”仅指上述两实际位置(w,r)的初始必要常数代数。
它不计四活动点、trace权、γ尺度或其它物理参数，
不等于整个四邻图零维，更不等于整Jcrit已排空。

## 8. 全部未取商费用和当前开放边界

式(11)(21)(28)均从同一实际Qj得到。对每个原系数多项式A(T)，
$$
[Z^s]A(r+Z)=\sum_{j\ge s}\binom js r^{j-s}A_j.
\tag{40}
$$
所以这些jet只是全P16/H11标签的有限组合，不是新增导数条件。

沿前篇保持
$
q^{\rm raw}=q^\circ+\Delta q,\ 
R^{\rm raw}=\gamma_wk+\Delta R,\ 
G^{\rm raw}=G^\circ+\Delta G.
$
原全误差仍为
$$
\begin{aligned}
E_P={}&3P_3(q^\circ,q^\circ,\Delta q)
+3P_3(q^\circ,\Delta q,\Delta q)+P(\Delta q)\\
&+3(\gamma_wk)^2\Delta R+3\gamma_wk(\Delta R)^2+(\Delta R)^3,
\end{aligned}
$$
$$
\begin{aligned}
E_H={}&B_{N,G^\circ}(q^\circ,\Delta q)+N_{G^\circ}(\Delta q)
+N_{\Delta G}(q^\circ+\Delta q)\\
&+m\{2\gamma_wk\Delta R+(\Delta R)^2\}.
\end{aligned}
\tag{41}
$$
对(41)施(40)，就是本篇每个Pj/Hj的真实raw来源。
X、Y、epsilon_h及G中的S/T也同时按同一实际有限差替换。
原m与τU°的定义差仍保在前篇原来源中。

(13)(15)(17)(19)(22)(25)(30)(35)已列出全部新增平方/乘积费用。
单位付款顺序准确为：
前篇σ/h1及J的CRT头，随后ψ²，X/Y，再Tdot，最后eχ与eE8。
没有在付款前反X/Y/Tdot、χ、e、E8或任一位置norm。
每个旧或新inverse像均保
$
U^{-1}-U_*^{-1}=-(U-U_*)U^{-1}U_*^{-1}
$
及实际 $1-U_*e_U=(1-Ue_U)+(U-U_*)e_U$ 的普通费用。

整个J、两个CRT厚面及Jcrit是否为空均仍开放。
本篇没有新增FIRST，不重开旧62列、S960、PID或E8固定目标，
也不由两个位置信息推整个原图的维数或空性。
