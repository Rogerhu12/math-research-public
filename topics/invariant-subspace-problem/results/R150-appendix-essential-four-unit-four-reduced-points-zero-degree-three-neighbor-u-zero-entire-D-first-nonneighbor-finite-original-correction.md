# R150：4078 命名非邻商的有限普通回填——低 jet 的完整 UD 余商

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 更正的范围与已经返回的实际结果

4078 的固定整 K8、真 Q1 二次、全部16列、QQ rank16、唯一目标1及其位置普通回返均已实际完整返回。该次唯一运行是 run46456526283 / job141980942986，执行字节不更改，不再运行。

原输入§9.1明确在命名非邻 $U_D=0$ 的定义商中使用 $\tau_\triangle v=1/2$。源码的普遍低 jet 多项式含 u、r2、r3，但不含非邻位移；所以 input(I23)中最后低 jet 的机器核验，准确地说是在这个命名非邻商中。终端虽然已有 $K(w,u_D)$ 标签，机器并未另行形成本篇下面的 JP、JN 有限余商。

本篇只补全从该商返回施非邻条件之前的原局部化环的一步。新增的是一个**纯有限多项式普通证明**，不是一次新执行，也不是重跑低 jet 或16列。它保持原 target 和实际有限代数结论；旧 I23 若解读为施非邻之前的字面恒等，须加入本篇明确的非邻乘子。不能把这个新增乘子记为机器已算出。

引用：

- 4078 冻结 source blob84b407b7f48cdd0ae040a7b2fb471ab1a76821ed，input blob10d4615dbedafb5ff361d0b06c8bc70856eceeb7，特别 input(J1)–(J19)、(I18)–(I23)；
- 原低 jet 与实际三点基，blob cf942d2daccb8a6a79b1449eb179bf752cba5121；
- 一般原三邻矩阵，blob9f140b4d7024cff5cbe2fd2f08569e60eef5567f，只沿用其实际算子和原 N 定义，不把矩商公式当未取商字面式。

## 2. 实际归一、完整基点与方向

本勘补就地固定
$$
n=\tau_\triangle1=1-d,\qquad R=2n-1=1-2d,\qquad c_d=1+2d.
$$
其中 $c_d$ 就是4078旧 source 中的 c，不是简单活动点 C 的权。n、d、R 均为同图已付原单位。

沿4078的实际规范
$$
G=G_{\rm phys}/\gamma,\qquad
q_i(s)=K(u_i,\boldsymbol v(s))/\gamma,\qquad
U=q(0),\qquad m=\tau U.
$$
因此这里的 U、m 都在同一 gamma 规范下。记原非邻标签
$$
\varepsilon=K(w,u_D),\qquad
t=\frac{q_D(0)}{2m}=\frac{\varepsilon}{2\gamma m}.
\tag{1}
$$
分母 $2\gamma m$ 是旧原单位；不得漏掉 gamma。

三个实际邻值仍是 $v_i=U_i/(2m)$，$e_i=v_i^2-v_i$。用同一三点基写实际极式
$$
q/(2m)=(A_0+Bv+Ce,D_0).
$$
在曲线参数 s=0，
$$
A_0=C=0,\qquad B=1,\qquad D_0=t.
$$
故相对于 B 的完整归一坐标是
$$
x=(A_0-D_0)/B,\qquad y=D_0/B,\qquad \zeta=C/B.
$$
记其真实导数为 $x_1,y_1,\zeta_1$，并令 $\omega=B'(0)$。于是
$$
x_1=A_0'(0)-D_0'(0)+\omega t,\qquad
y_1=D_0'(0)-\omega t,\qquad
\zeta_1=C'(0).
\tag{2}
$$
去掉 B 的公共一阶变化后，完整基点与方向是
$$
Y_t=(v_A,v_B,v_C,t),\qquad
Z=x_1e_\triangle+y_1\,1+\zeta_1e.
\tag{3}
$$
这里 $e_\triangle=(1,1,1,0)$，$e=(e_A,e_B,e_C,0)$。Z 的三个活动分量是 $x_1+y_1+e_i\zeta_1$。

这说明 input(I19)可在施非邻之前保持为字面：
$$
F_\omega(t_i)=\frac{2\gamma m}{\gamma_w\gamma_i'}
(x_1+y_1+e_i\zeta_1),\qquad
\epsilon_D=\frac{2\gamma m}{\gamma_w\gamma_D'}y_1,
$$
$$
\epsilon_0=\frac{\varepsilon}{\gamma_w\gamma_D'}.
\tag{4}
$$
因为 $\epsilon_D$ 本身就是 D 极式的导数减 ω 倍原值，(2)中的 $-\omega t$ 恰不可省。

若沿用旧商内代表
$\bar x_1=A_0'-D_0'$、$\bar y_1=D_0'$，其完整差为
$$
\bar x_1=x_1-\omega t,\qquad \bar y_1=y_1+\omega t.
\tag{5}
$$
因此任何旧坐标代表也可用有限多项式差商换成(2)，并只增加 ε 的乘子。下文固定采用真实投影坐标(2)作为原商中各系数的延拓，不把两种延拓在未取商环中混称相等。

## 3. 原矩与特征式的非邻误差

设
$$
\widehat r_2=\frac{E_w}{4m^2},\qquad
\widehat r_3=\frac{2C_w+3mE_w}{8m^3},
$$
其中 $C_w=P(U)=P_0$，原自极式在0点至少二阶，故这是真实 P0；不是 P(U)+m³。

由 $\tau U=m$ 和完整四点迹，准确有
$$
m_1:=\tau_\triangle v=\frac12-dt,
$$
$$
m_2:=\tau_\triangle v^2=\frac12+\widehat r_2-dt^2,\qquad
m_3:=\tau_\triangle v^3=\frac12+\widehat r_3-dt^3.
\tag{6}
$$
第二式直接来自原 Ew；第三式来自原三次
$P(U)=\tau U^3/2-3m\tau U^2/2+m^3$。这同时保留非邻二次与三次厚度。

令
$$
u=\sum_i v_i-1,\quad z=\prod_i v_i,\quad
\sigma=\sum_{i<j}v_iv_j,\quad
\sigma_0=2nz+u+2(1+u)\widehat r_2-2\widehat r_3.
$$
对三个真实根的特征式
$v^3=(1+u)v^2-\sigma v+z$
取实际迹，得
$$
\boxed{\sigma-\sigma_0
=2dt\{\sigma-(1+u)t+t^2\}.}
\tag{7}
$$
未反 $1-2dt$，也未选择根或删除新头。

为了给 JP/JN 一个唯一的有限构造，引入只用于写多项式的形式变量 T，定义
$$
m_1(T)=\frac12-dT,\quad
m_2(T)=\frac12+\widehat r_2-dT^2,\quad
m_3(T)=\frac12+\widehat r_3-dT^3,
$$
$$
s_2(T)=\sigma_0+2dT\{\sigma-(1+u)T+T^2\},
$$
$$
m_4(T)=(1+u)m_3(T)-s_2(T)m_2(T)+z\,m_1(T).
\tag{8}
$$
在 T=t 时它们全是实际同三个根的矩；在 T=0 时恰为4078普遍模块使用的矩和 σ。对任意其它 T 不声称存在一个物理点；这里只定义有限多项式。

## 4. 实际 lambda、eta 与三点坐标费

记实际内部度数和 D 列为
$$
s_{\rm op}=s_0+s_1v+h e,\qquad
T_{\rm col}=\alpha+\beta v+e,
$$
$$
\lambda=\tau_\triangle s_{\rm op},\qquad
\eta=2\tau_\triangle(vs_{\rm op})-\lambda.
$$
λ 是内部 trace，与共同尺度 λsc 不同。代(6)给
$$
\lambda=ns_0+s_1/2+h\widehat r_2
+dt(h-s_1-h t),
$$
$$
\begin{aligned}
\eta={}&ds_0+s_1/2+(2s_1-3h)\widehat r_2+2h\widehat r_3\\
&-d\{(2s_0-s_1+h)t+(2s_1-3h)t^2+2h t^3\}.
\end{aligned}
\tag{9}
$$
同时
$$
\tau_\triangle T_{\rm col}
=n\alpha+\beta/2+\widehat r_2+d(1-\beta)t-dt^2.
\tag{10}
$$
这些是 input(J8)在未施非邻时的全部差；不能只补 r2/r3 而省略 λ/η 的实际定义。

若 s0、s1、h、α、β、jet 坐标暂作独立变量，仍使用原(J1)–(J5)的九条 cofactor 乘法及固定差幂
$$
F(X)-F(Y)=\sum_j(X_j-Y_j)\mathcal D_jF(X,Y).
\tag{11}
$$
其每个差又由同三个真实评价点和原旧邻值差返回。本篇没有新增自由节点或未付分母。采用直接实际拉回时这些均为定义身份；采用独立呈示时则保全部定义标签。

## 5. JP 的完整有限构造

记
$$
E_0(T)=m_2(T)-m_1(T),\qquad
E_2(T)=m_4(T)-2m_3(T)+m_2(T).
$$
原三次梯度为
$$
DP(Y)[Z]=\frac32\tau\{(Y^2-2\tau Y\,Y+
2(\tau Y)^2-\tau Y^2)Z\}.
$$
在实际 $Y_t$ 上，
$\tau Y_t=1/2$、$\tau Y_t^2=1/2+\widehat r_2$；
P 的共同平移导数字面为0。于是定义
$$
\boxed{
\mathfrak P(T)=\frac{12}{R}
\{x_1[E_0(T)-n\widehat r_2]
+\zeta_1[E_2(T)-\widehat r_2E_0(T)]\}.}
\tag{12}
$$
T=t 时它准确等于 $8DP(Y_t)[Z]/R$。T=0 时由4078已核的普遍恒等，
$$
\mathfrak P(0)=-6z\zeta_1+C_P,
$$
其中 CP 就是旧(J17)/(J19)，使用 $\widehat r_2,\widehat r_3,\sigma_0$。

定义有限多项式
$$
\boxed{
J_P=\left.\frac{\mathfrak P(T)-\mathfrak P(0)}T\right|_{T=t}.}
\tag{13}
$$
这个除号只表示普通差商：对每个 $T^j$ 使用
$(T^j-0^j)/T=T^{j-1}$，不反 t。其系数只含旧 R 逆及(8)已明列的实际变量。

真实 P 的低 jet 因原自极式至少二阶而给
$$
F_{P,1}=\frac{P_1-3\omega P_0}{m^3R}
=\frac8R DP(Y_t)[Z].
$$
故施非邻之前的准确身份是
$$
\boxed{F_{P,1}=-6z\zeta_1+C_P+tJ_P.}
\tag{14}
$$

## 6. JN 的完整有限构造

以下每一项均是 T 的显式多项式，分母只有有理常数与旧 n、R。写
$$
\begin{aligned}
\mu_T(T)&=n\alpha+\beta m_1(T)+E_0(T),\\
T_v(T)&=\alpha m_1(T)+\beta m_2(T)+m_3(T)-m_2(T),\\
T_e(T)&=\alpha E_0(T)+\beta[m_3(T)-m_2(T)]+E_2(T),\\
E_s(T)&=s_0E_0(T)+s_1[m_3(T)-m_2(T)]+hE_2(T),\\
F(T)&=\lambda/2+d\mu_T(T),\\
X_d(T)&=(\lambda+\eta)/2+dT_v(T).
\end{aligned}
\tag{15}
$$
零对角真实三角的逐边式不需矩商：
$$
K_{vv}(T)=-\lambda s_2(T)+u(\lambda+\eta)-2E_s(T),
$$
$$
X_{ev}(T)=\{(u-1)K_{vv}(T)-z\lambda\}/2.
\tag{16}
$$
在 T=t 时这些是同一个原 G 的真实配对，来源仍为4078(J10)的逐边乘法。

定义以下完整原二次值/导数多项式：
$$
\begin{aligned}
4N_0(T)={}&2E_s+2dT_e+(2-4m_1)X_d\\
&+F(4m_1^2-2m_2)+K_{vv},\\
D_1(T)={}&(X_d-2Fm_1)/2,\\
D_D(T)={}&d[-X_d-m_1\mu_T+2Fm_1+T_v/2],\\
D_\triangle(T)={}&D_1-D_D,\\
D_e(T)={}&z(\lambda+d\mu_T)+(u-s_2)X_d
+(u-m_1)(E_s+dT_e)\\
&-F(m_3-m_2)+E_0(2Fm_1-X_d)+X_{ev}/2.
\end{aligned}
\tag{17}
$$
右侧每个参数都在同一 T 评价。直接从完整
$$
N(Y)=\frac12\tau((d_{\rm vec}-F)Y^2)
-\tau Y\,\tau(d_{\rm vec}Y)+F(\tau Y)^2
+\frac14\tau(Y\mathsf D Y)
$$
微分得到，在 T=t 时分别是
$N((v,0))$、$DN((v,0))1$、
$DN((v,0))e_D$、$DN((v,0))e_\triangle$、$DN((v,0))e$。

再定义
$$
\begin{aligned}
D_{DZ}(T)=d\{&
x_1[-\lambda-\mu_T/2+2nF]
+y_1[\mu_T/2-F]\\
&+\zeta_1[(2F-\mu_T)E_0-E_s+RT_e/2]\},
\end{aligned}
$$
$$
N_D(T)=dR(\mu_T-F)/2.
\tag{18}
$$
这两式分别是完整 $DN(e_D)[Z]$、$N(e_D)$；它们保真实第四点全部交项，未以内部三点二次代替。

由 N 的二次性，施非邻之前
$$
N(Y_t)=N_0(t)+tD_D(t)+t^2N_D(t),
$$
$$
DN(Y_t)[Z]=
x_1D_\triangle(t)+y_1D_1(t)+\zeta_1D_e(t)+tD_{DZ}(t).
\tag{19}
$$
令
$$
\boxed{
\begin{aligned}
\mathfrak N(T)={}&\frac8R
[x_1D_\triangle+y_1D_1+\zeta_1D_e+TD_{DZ}]\\
&+\frac{4c_d\zeta_1}{nR}[N_0+TD_D+T^2N_D].
\end{aligned}}
\tag{20}
$$
在 T=t，真实 H0/H1 给
$$
\mathfrak N(t)
=\frac{2(H_1-2\omega H_0)}{m^2R}
+\frac{c_d\zeta_1H_0}{nm^2R}=F_{Nj}.
\tag{21}
$$
因为原自极平方在0点至少四阶，所以 $H_0=4m^2N(Y_t)$，
而非在未施非邻时直接写成 $4m^2N((v,0))$。

在 T=0，(15)–(20)逐式就是4078源中已核的完整普遍 N 模块；
故
$$
\mathfrak N(0)=2\mathcal N_{01}x_1+2h_*y_1+
2zU_{12}\zeta_1+C_N.
$$
这里 $\mathcal N_{01},h_*,U_{12},C_N$ 均按4078(J11)–(J19)的同一实际 λ、η 拉回，不改旧 Qlambda 比较式。

与(13)同样定义
$$
\boxed{
J_N=\left.\frac{\mathfrak N(T)-\mathfrak N(0)}T\right|_{T=t}.}
\tag{22}
$$
有限多项式差商保证无需反 t，并准确给
$$
\boxed{
F_{Nj}=2\mathcal N_{01}x_1+2h_*y_1+
2zU_{12}\zeta_1+C_N+tJ_N.}
\tag{23}
$$
式(15)–(22)是 JP/JN 余商的完整可逐项展开定义；本篇没有执行该展开或声称其系数已由4078输出。

## 7. 最终普通乘子、符号和尺度

4078(I18)在原命名商中的两线性恢复，现在完整写成
$$
\zeta_1=-\frac{F_{P,1}-C_P-tJ_P}{6z},
$$
$$
2h_*y_1=F_{Nj}-C_N-tJ_N
-2\mathcal N_{01}x_1-2zU_{12}\zeta_1.
\tag{24}
$$
令原终端组装中乘这两个恢复值的系数为 cP、cN。于是正确的低 jet 项是
$$
c_P(F_{P,1}-C_P-tJ_P)
+c_N(F_{Nj}-C_N-tJ_N).
$$
与机器在命名非邻商中组装的式子相比，新增项准确为
$$
\boxed{
-\frac{c_PJ_P+c_NJ_N}{2\gamma m}\,K(w,u_D).}
\tag{25}
$$
符号为负，gamma 因子不能遗漏。所有系数仍用原 Dphys 正乘；若 cP/cN 已包含该正乘，则(25)中不再重复乘一次。

本篇固定采用(2)的实际坐标延拓。若外部显示式先取旧 $\bar x_1,\bar y_1$ 代表，再使用(5)、(11)逐项替换，它只再增加同一 K 标签的有限乘子；例如裸 $M_x\bar x_1$ 的修正就是 $-M_x\omega K/(2\gamma m)$。不能在一半项中用 barred 坐标而在另一半项中默用完整投影坐标。

JP/JN 分子是有限多项式；其分母只由本篇明列的 $n,R,\gamma,m$、既有三根差和原已付物理尺度组成。先合并同一 K 标签，再取显示有限表达式及原 DAG 中这些实际分母的有限乘积 $\mathscr D_{\rm fin}$。这是真旧单位的普通正乘，不是位置范数或一个未知头。乘 $\mathscr D_{\rm fin}$ 后，得到施非邻之前的字面普通身份
$$
\mathscr D_{\rm fin}D_{\rm phys}W_{\rm pos}
=\sum_j \widetilde M_j\,{\rm RAW}_j.
\tag{26}
$$
标签仍是原十一项；只增加 K(w,uD) 的乘子以及原坐标定义差的有限回填。没有增加新的原方程，也没有改变16维必要商的计算目标。

## 8. 结果解释

4078机器返回的完整16列、秩、字面1与命名非邻商中的终端恒等式保持不变。本篇对施商前普通回返补足 tJP/tJN、全部 r1/σ/λ/η 和坐标差，并说明如何正乘回同一原 K 标签；这些新增有限差商是本次纯证明，不是机器已计算的系数。

因此原命名非邻图的排除与其 nilpotent 厚度均保留。不能把 input(I23)在机器未构造的 UD 余商也记为“原执行已逐项验证”，也不需要为这一纯有限回填重跑任何成功或冻结输入。普通复 Hilbert ISP 的其它开放分支不因此完成。
