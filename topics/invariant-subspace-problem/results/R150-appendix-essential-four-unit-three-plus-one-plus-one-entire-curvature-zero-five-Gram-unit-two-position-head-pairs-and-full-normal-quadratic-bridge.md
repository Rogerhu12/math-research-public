# R150：整个曲率零311的五Gram单位、两对真实位置线性头与完整法向高二次桥

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01 UTC。  
性质：纯手证明；研究数学程序、import、AST、pilot、因式程序及新FIRST次数均为0。

## 1. 原范围、依赖与新增结论

$I$ 是原 essential-four、rank H5、同一 $L$ 为单位、实际支撑
$3A+B+C$ 的完整普通理想。始终保留原 $P_{0,\ldots,15}$、
$N_{0,\ldots,10}$、五个 mean、真实固定 $K$、三重 germ、
两个有序 simple 点、全部幅度和定义误差。

本文仅在
$$
J_p=I+(p)
\tag{1}
$$
上付款。$p$ 是原曲率坐标，不将本篇单位迁到一般311，
也不借整个 $\mathcal D=0$ 内由4243付款的 $\ell$。

准确前置为：

- 4183完整六低源：blob
  **3059c924480e37d53948674d68b7824ea7d46cdb**。
- 4188整个 $p=q=0$ 的 ordinary 排除：
  **e981562c043021a4a5d8ca59545817f8aedf7b03**。
- 4185整个 $p=0$ 的 $J_N$ 付款，及4191的
  $\mathfrak A=t+1-3m$ 付款，均只沿各自已刊原范围使用。
- 4195整个 $p=0,F=m$ 的完整普通排除：
  **ca675f0a5ee0d5ceba4fd472fff0cc52cc7e6075**，
  [完整原七源与三面拼合](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-entire-curvature-zero-equal-first-and-second-means-seven-original-ordinary-exclusion.md)。
- 4225完整原二十五源：
  **2f1d33613d8310ab8d0e2b2ec33a6a767f69a763**。
- 4228一般 BN、完整三重 mean 和真实五列：
  **41bd73baad1e0ae21531f8472adc2e853e61c39b**，
  尤其§2、§4及§7。

新增结论是整个 $J_p$ 内的
$$
S_2,\quad 1-2b,\quad1-2c,\quad
Y=1-\frac{mF}{V},\quad \ell,\quad
B-F,\quad C-F,\quad \det G_{\rm pr}
\quad\hbox{均有普通逆}.
\tag{2}
$$
其中最末实际五Gram的准确模型值为
$$
\boxed{\det G_{\rm pr}
=-\frac{4\delta^2VL}{\kappa^2m^2}\,Y
\pmod {J_p}.}
\tag{3}
$$
下文给出全部恢复差的操作数和普通生成规则。

再对真实五列 $U$ 及
$f(T)=T^3(1-xT)(1-yT)$，
原法向
$$
n_f=K^{-1}\operatorname{coef} f,\qquad
\Phi=f^{\mathsf T}K^{-1}f
\tag{4}
$$
有普通单位 $\Phi$。这给实际非退化六框 $(U,n_f)$，
并在两个完整 $A$ 图中支付下列两对线性位置头：
$$
\begin{array}{ll}
A=2:&
\pi+\frac25s+\frac5{16},\quad
\pi+\frac35s+\frac38,\\[2mm]
A=-6:&
s-5\pi-\frac5{24},\quad
128s-655\pi-\frac{435}{16},
\end{array}
\qquad s=x+y,\quad\pi=xy.
\tag{5}
$$
这里未反 $x$、$y$、$\pi$；两个 simple 无穷远和全部 nil 厚度均保留。

本文没有关闭整个 $p=0$，没有声称位置有限。
4233两端全20/S81与4215全七的未返目标仍冻结；
本篇没有调用、重排或继续任何旧程序。

## 2. 同一原D、trace和六低恢复

先用已付 $u$ 作同Gram整体缩放，令 $u=1,v=t$。
保留同一个 Frobenius 代数
$$
R[\epsilon]/(\epsilon^3)\times R\times R,\qquad
\tau=(a,0,\kappa;b;c),\quad a+b+c=1,
$$
以及4228(1)的完整 $D=G_{\rm pr}H_\tau$。
$p$ 取零后的实际 Gram 为
$$
G_{\rm pr}=
\begin{pmatrix}
0&0&0&1&t\\
0&0&q&w&r\\
0&q&s_A&h_A&j_A\\
1&w&h_A&0&\ell\\
t&r&j_A&\ell&0
\end{pmatrix}.
\tag{6}
$$
$1_A,\epsilon,\epsilon^2,e_B,e_C$ 是局部代数基；
下文不把 $1_A$ 当成全局单位。

置
$$
m=b+ct,\quad S_2=b+ct^2,\quad
V=m^2-\frac{S_2}{2},\quad L=2m-t-1,
$$
$$
\delta=r-tw,\quad \mathcal D=\kappa\delta^2,\quad
Q=2V+t^2-2mt.
\tag{7}
$$
已付支持是
$$
\kappa,b,c,m,V,L,t,t-1,\delta,q_*,
J_N,\mathfrak A,F-m,
\qquad \mathfrak A=t+1-3m.
\tag{8}
$$
$q_*$ 的定义及来源为
$$
q_*=-\frac{cQ}{2V},\qquad
\alpha=c+q_*,\qquad
\varepsilon_q=\kappa q-q_*\delta
=\frac{P_1}{3V}-\frac{P_0w}{V}.
\tag{9}
$$
$\delta$、$q_*$ 的逆来自原 $q$ 单位与原 $P_1$，
不从几何点值非零来断言。

六低恢复保持 $F$ 为当前真实 $\tau(D1)/2$，定义
$$
B_\bullet=\frac{Vt(1-2c)}{bL},\qquad
C_\bullet=\frac{V(1-2b)}{ctL},\qquad
\ell_\bullet=-\frac{2[V+(t-m)C_\bullet]}b,
$$
$$
B_*=F+B_\bullet Y,\quad C_*=F+C_\bullet Y,\quad
\ell_*=\ell_\bullet Y,\qquad Y=1-\frac{mF}{V},
\tag{10}
$$
以及
$$
\beta=
\frac{(2F-3m)\alpha+c(t-C_*+m)}{V},
\qquad \varepsilon_w=w-\beta\delta.
\tag{11}
$$
4183的普通两向桥明确给
$$
r_B=B-B_*,\quad r_C=C-C_*,\quad
r_\ell=\ell-\ell_*,\quad
\varepsilon_q,\quad\varepsilon_w\in J_p.
\tag{12}
$$
其源是 $P_0,P_1,E_0,E_1,N_0,N_1$，
不是新添五个自由零条件。
$r=tw+\delta$、$\nu=\kappa q+mw+c\delta$ 保其完整定义。

同一 $D$ 和 trace 还给
$$
\kappa h_A=B-a-c\ell,\quad
\kappa j_A=C-at-b\ell,\quad
\kappa^2s_A=2(F-bB-cC+bc\ell).
\tag{13}
$$
未取 $p$ 商时最末还保原 $-2az$，$z=\kappa p$；
本篇返回原环时以 $p$ 的有限差商支付，绝不冻结 $D$ 或 $F$。

## 3. 从完整N2到三权头与Y的普通逆

记
$$
R=(1-2b)(1-2c),\quad
J_N=\frac{mR}{2tL}+q_*^2,\quad
J_0=\frac{VR}{2tL}+mq_*^2.
\tag{14}
$$
4183完整N2（包含 $N(T_1)$）有普通费用
$$
\mathcal E_N=\kappa N_2-\mathcal D(J_0-J_NF)\in J_p.
\tag{15}
$$
这不是删去首jet后的 N2。其完整构造在§9：
同一原迹式先按(12)(13)随动，再按原 $P_0$ 作字面有限替换。

由(14)字面有
$$
J_0-mJ_N=-\frac{RS_2}{4tL}.
$$
所以未抹去原 N2 的准确式为
$$
\boxed{
RS_2=-4tLJ_N(F-m)
-\frac{4tL}{\mathcal D}(\kappa N_2-\mathcal E_N).}
\tag{16}
$$
右侧首项是已付单位，余项有明确原源。
若 $\eta_J=1-J_Ne_J$、
$\eta_F=1-(F-m)e_F$，
可取
$$
e_{RS_2}=-\frac{e_Je_F}{4tL}.
\tag{17}
$$
令最后一项为 $\mathcal R_N$，则
$$
1-RS_2e_{RS_2}
=\eta_J+J_Ne_J\eta_F-\mathcal R_Ne_{RS_2}.
\tag{18}
$$
式中 $t,L$ 的 inverse 父费用按§9的固定有限规则并入。
因此 $RS_2$ 已有普通逆，且
$$
e_{S_2}=Re_{RS_2},\quad
e_{1-2b}=(1-2c)S_2e_{RS_2},\quad
e_{1-2c}=(1-2b)S_2e_{RS_2}
\tag{19}
$$
逐项支付三个因子；没有 radical 或选支。

另由(14)
$$
VJ_N-mJ_0=-\frac{q_*^2S_2}{2}.
$$
故
$$
\boxed{
VJ_NY=-\frac{q_*^2S_2}{2}
+\frac m{\mathcal D}(\kappa N_2-\mathcal E_N).}
\tag{20}
$$
可取
$$
e_Y=-2VJ_N e_{q_*}^{\,2}e_{S_2}.
\tag{21}
$$
将(20)乘 $-2e_{q_*}^2e_{S_2}$，
$1-Ye_Y$ 由 $1-q_*^2e_{q_*}^2$、
$1-S_2e_{S_2}$、原 N2、$\mathcal E_N$ 以及旧 inverse 费用组成。
特别没有假设 $F$、$F/V$ 或某个新的单头为单位。

## 4. P0的字面恢复与ell付款

为显示 $\ell_\bullet$ 的完整单位来源，令
$$
e=m-1,\qquad h=2m-1,\qquad A=t+1-3m.
$$
这里 $h$ 与(6)的实际 $h_A$ 不混用。
原 $P_0$ 恰有
$$
2P_0=meh+ct(t-1)A.
\tag{22}
$$
定义
$$
c^\circ=-\frac{meh}{t(t-1)A},\qquad
b^\circ=\frac{m(t-m)(t-2m)}{(t-1)A}.
$$
则准确费用为
$$
c-c^\circ=\frac{2P_0}{t(t-1)A},\quad
b-b^\circ=-\frac{2P_0}{(t-1)A},\quad
V-V^\circ=-\frac{P_0}{A},
$$
$$
V^\circ=\frac{mh(t-2m)}{2A}.
\tag{23}
$$
同一式还给
$$
eh=-\frac{ct(t-1)A}{m}+\frac{2P_0}{m},\qquad
(t-m)(t-2m)=\frac{b(t-1)A}{m}+\frac{2P_0}{m}.
\tag{24}
$$
所以 $e,h,t-m,t-2m$ 都有普通逆，
只用(8)及 $b,c$ 的原单位，不倒任何未知新头。

将上标圈表示只作(23)替换，直接有限收项得到
$$
q_*^\circ=\frac{e(t-m)(t-h)}{t(t-1)A},\qquad
\alpha^\circ=\frac e{t-1},\qquad
b^\circ-tq_*^\circ=\frac{t-m}{t-1},
$$
$$
B_\bullet^\circ=-\frac{V^\circ(t+e)}{m(t-m)},\qquad
C_\bullet^\circ=-\frac{V^\circ(t-m-1)}{me},
$$
$$
\boxed{\ell_\bullet^\circ
=\frac{h(t-1)^2(t-2m)}{me(t-m)}.}
\tag{25}
$$
$\ell_\bullet-\ell_\bullet^\circ$ 是(23)的字面有理有限差，
其全部分母仅为已经付款的(8)(24)支持。
因此(25)支付 $\ell_\bullet$。由
$$
\ell=\ell_\bullet Y+r_\ell
$$
得到 $e_\ell=e_{\ell_\bullet}e_Y$，其误差明确为
$$
1-\ell e_\ell
=(1-\ell_\bullet e_{\ell_\bullet})
+\ell_\bullet e_{\ell_\bullet}(1-Ye_Y)
-r_\ell e_{\ell_\bullet}e_Y.
\tag{26}
$$
同理(19)令 $B_\bullet,C_\bullet$ 为单位，
(10)(12)遂支付 $B-F$ 和 $C-F$。

这里的 $\ell$ 付款独立于4243：
它覆盖整个原 $p=0$，而4243只在整个 $\mathcal D=0$ 付款。
二者没有互相迁移条件单位。

## 5. 实际五Gram的完整Schur身份

先保持(6)的所有条目。将 $C$ 列、行减 $tB$，
再以 $A_0,B$ 的真实双曲块
$\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ 作Schur，
剩余块是
$$
\begin{pmatrix}
0&q&\delta\\
q&s_A&j_A-th_A\\
\delta&j_A-th_A&-2t\ell
\end{pmatrix}.
$$
外双曲块行列式为 $-1$，所以字面
$$
\boxed{\det G_{\rm pr}
=s_A\delta^2-2q\delta(j_A-th_A)-2t\ell q^2.}
\tag{27}
$$
这一步不需要 $\delta$ 或任一未知 Gram 头的逆。

暂记 $k=\kappa q/\delta$。仅代(13)，(27)成为字面
$$
\det G_{\rm pr}
=\frac{2\delta^2}{\kappa^2}
\{F-(b-tk)B-(c+k)C+(b-tk)(c+k)\ell\}.
\tag{28}
$$
随后 $k-q_*=\varepsilon_q/\delta$，其完整费用保留。

在(23)(25)及六低恢复后，置
$$
l^\circ=b^\circ-tq_*^\circ=\frac{t-m}{t-1},
\qquad \alpha^\circ=\frac e{t-1}.
$$
有 $l^\circ+\alpha^\circ=1$，且
$$
l^\circ B_\bullet^\circ+\alpha^\circ C_\bullet^\circ
=-\frac{2V^\circ}{m},\qquad
l^\circ\alpha^\circ\ell_\bullet^\circ
=\frac{h(t-2m)}m
=\frac{2AV^\circ}{m^2}.
\tag{29}
$$
因此(28)中的括号准确化为
$$
-\frac{2V^\circ L}{m^2}
\left(1-\frac{mF}{V^\circ}\right).
$$
这给(3)，并且可以把费用写成完全指定的有限差：
$$
\begin{aligned}
\mathcal E_G
&=\det G_{\rm pr}
+\frac{4\delta^2L(V-mF)}{\kappa^2m^2}\\
&=\{\det G_{\rm pr}-\det(\sigma G_{\rm pr})\}
-\frac{4\delta^2LP_0}{\kappa^2m^2A}.
\end{aligned}
\tag{30}
$$
$\sigma$ 是§9列明的当前参数同态；
第一项按(27)或逐列行列式望远镜返(12)(23)及 $p$ 费用。
没有只验证 reduced 点，也没有把 $T_1$ 置零。

令
$$
d_*=-\frac{4\delta^2VLY}{\kappa^2m^2}.
$$
各因子现已普通付款。若 $e_*$ 是其明确乘积逆，
取 $e_{\det G}=e_*$，则
$$
1-e_{\det G}\det G_{\rm pr}
=(1-e_*d_*)-e_*\mathcal E_G\in J_p.
\tag{31}
$$

## 6. 真五列、法向单位与六框

沿4228实际合法 A 图，取
$$
\begin{aligned}
U_0&=\gamma E_0,&
U_1&=\gamma\lambda(E_1+\beta_gE_0),\\
U_2&=\gamma\lambda^2(E_2+\alpha_gE_1+\delta_gE_0),&
U_B&=\Gamma_Bv_{\rm hom}(x,1),\quad
U_C=\Gamma_Cv_{\rm hom}(y,1).
\end{aligned}
\tag{32}
$$
$\gamma,\lambda,\Gamma_B,\Gamma_C,x-y$ 都是原支持单位。
原共同 Gram 因子记为 $\omega$，即
$$
H:=U^{\mathsf T}KU=\omega G_{\rm pr}.
\tag{33}
$$
若当前把(33)作为独立定义，保留每个条目差作为原定义源。

令 $f=(0,0,0,1,-s,\pi)^{\mathsf T}$，$s=x+y,\pi=xy$。
则 $U^{\mathsf T}f=0$ 字面成立，包含 $x=0$ 或 $y=0$。
设
$$
S_U=\gamma^3\lambda^3\Gamma_B\Gamma_C(x-y).
$$
按删第 $j$ 行并乘 $(-1)^j$ 的六个五阶子式定义
$\operatorname{cof}(U)$。
删第三行的三重上三角块和两个 simple 行直接给
$$
\operatorname{cof}(U)=-S_U f.
\tag{34}
$$
这里的第三行按 $0,\ldots,5$ 编号；其 cofactor 为 $-S_U$。

Cauchy--Binet/Jacobi的完整普通身份为
$$
\boxed{
\det H=\det K\,
\operatorname{cof}(U)^{\mathsf T}K^{-1}
\operatorname{cof}(U)
=\det K\,S_U^2\,\Phi.}
\tag{35}
$$
没有倒 $\Phi$ 来证明它自身是单位。
由(31)(33)，取
$$
e_\Phi=\frac{\det K\,S_U^2}{\omega^5}\,e_{\det G}.
\tag{36}
$$
若 $\mathcal E_H=\det H-\omega^5\det G_{\rm pr}$，
则准确误差为
$$
1-\Phi e_\Phi
=1-\det G_{\rm pr}e_{\det G}
-\frac{e_{\det G}}{\omega^5}\mathcal E_H.
\tag{37}
$$
$\mathcal E_H$ 由(33)的逐列行列式差给出。

再以最后一列展开，得到
$$
\boxed{\det(U_0,U_1,U_2,U_B,U_C,n_f)=S_U\Phi.}
\tag{38}
$$
故是整个 $p=0$ 的真实非退化六框。
没有把某个零 Gram 配对解释为物理向量零。

## 7. 两个真实A上的Phi完整二次与线性头

4228的两个固定矩阵为
$$
K_A=
\begin{pmatrix}
0&0&0&-q_0&5&-r_0\\
0&0&q_0&b_3&5r_0&-1\\
0&q_0&s_0&-4r_0&5&0\\
-q_0&b_3&-4r_0&-8&0&0\\
5&5r_0&5&0&0&0\\
-r_0&-1&0&0&0&0
\end{pmatrix},
$$
$$
(q_0,s_0,r_0,b_3)=
(-16,-42,3,16)\quad\hbox{或}\quad
(144,-234,-5,112).
\tag{39}
$$
其 determinant 是原已知常数 $-25600$。
以下是直接线性解 $K_A n=f$ 的完整六坐标，
不是一次程序求逆。

在 $A=2$：
$$
n_+=
\begin{pmatrix}
-\frac18-\frac3{20}s-\frac34\pi\\
\frac38+\frac9{20}s+\frac54\pi\\
-1-\frac75s-3\pi\\
\frac{15}8+\frac{27}{10}s+\frac{11}2\pi\\
-\frac{27}{10}-\frac{96}{25}s-8\pi\\
\frac{11}2+8s+16\pi
\end{pmatrix}.
\tag{40}
$$
在 $A=-6$：
$$
n_-=
\begin{pmatrix}
\frac78-\frac{83}{20}s+\frac{85}4\pi\\
\frac{35}8-\frac{83}4s+\frac{421}4\pi\\
21-\frac{499}5s+505\pi\\
\frac{783}8-\frac{4653}{10}s+\frac{4707}2\pi\\
\frac{4653}{10}-\frac{55296}{25}s+\frac{55944}5\pi\\
\frac{4707}2-\frac{55944}5s+56592\pi
\end{pmatrix}.
\tag{41}
$$
逐行乘回(39)分别为 $(0,0,0,1,-s,\pi)^{\mathsf T}$。

因此完整未约化二次为
$$
\begin{aligned}
\Phi_+={}&\frac{15}8+\frac{27}5s+11\pi
+\frac{96}{25}s^2+16s\pi+16\pi^2\\
={}&16\left(\pi+\frac25s+\frac5{16}\right)
       \left(\pi+\frac35s+\frac38\right),
\end{aligned}
\tag{42}
$$
$$
\begin{aligned}
\Phi_-={}&\frac{783}8-\frac{4653}5s+4707\pi
+\frac{55296}{25}s^2-\frac{111888}5s\pi+56592\pi^2\\
={}&\frac{432}{25}
\left(s-5\pi-\frac5{24}\right)
\left(128s-655\pi-\frac{435}{16}\right).
\end{aligned}
\tag{43}
$$
(42)(43)只作精确多项式乘法，不使用因式程序。

若实际合法坐标另有 $K=s_KK_A$，则
$\Phi=s_K^{-1}\Phi_A$，$s_K$ 只为既有尺度单位。
由(37)，$e_{\Phi_A}=e_\Phi/s_K$。
对 $\Phi_A=c_A L_1L_2$ 分别取
$$
e_{L_1}=c_A L_2e_{\Phi_A},\qquad
e_{L_2}=c_A L_1e_{\Phi_A},
\tag{44}
$$
两个误差都字面等于 $1-\Phi_Ae_{\Phi_A}$。
这支付整个允许位置上的两个线性头，含各自全部零厚度；
不只剔除某些几何点。

## 8. 实际投影曲线与五条高二次K身份

现在仅使用上文已付的 $H$ 与 $\Phi$ 逆。
令
$$
\mathcal Q(T)=U^{\mathsf T}Kv(T),\qquad
\Pi=I-UH^{-1}U^{\mathsf T}K.
$$
$\Pi$ 是 $K$ 自伴的普通投影，
$\Pi n_f=n_f$、$\operatorname{im}\Pi=Rn_f$。
因 $f_3=1$，$e_3^{\mathsf T}Kn_f=1$，
无需反某个法向坐标就有
$$
\boxed{\Pi v(T)=n_f\,\frac{f(T)}{\Phi}.}
\tag{45}
$$
该式等价于真实六框(38)中的唯一坐标分解。

固定 $K$ 满足 $v(T)^{\mathsf T}Kv(T)=0$。
所以
$$
\boxed{
\mathcal Q(T)^{\mathsf T}H^{-1}\mathcal Q(T)
=-\frac{T^6(1-sT+\pi T^2)^2}{\Phi}.}
\tag{46}
$$
这不是另选一条物理曲线。
投影后的 $UH^{-1}\mathcal Q$ 本身的 $K$ 平方恰为右侧，
不能再把它误称为原RNC的零自极向量。

写 $\mathcal Q(T)=\sum_{j=0}^5 Q_jT^j$，
令 $C_k=\sum_{i+j=k}Q_i^{\mathsf T}H^{-1}Q_j$。
完整高五行是
$$
\boxed{
\begin{aligned}
C_6&=-\Phi^{-1},&
C_7&=2s\Phi^{-1},&
C_8&=-(s^2+2\pi)\Phi^{-1},\\
C_9&=2s\pi\Phi^{-1},&
C_{10}&=-\pi^2\Phi^{-1}.
\end{aligned}}
\tag{47}
$$
低 $C_0,\ldots,C_5$ 也全部为0。
尤其 $C_6$ 是整个 $p=0$ 的实际单位，
其源只来自同一个固定K和上文普通付款。

可正乘 $\det H$ 与 $\Phi$ 写成原多项式身份
$$
\Phi\,\mathcal Q^{\mathsf T}\operatorname{adj}(H)\mathcal Q
+\det(H) f(T)^2=0.
\tag{48}
$$
所有条目定义误差仍按有限乘法还原。
若 inverse 被实现为普通代表，(45)--(48)再加
$1-\det(H)e_{\det H}$、$1-\Phi e_\Phi$ 的显式 inverse 费用，
并不只在一个抽象域里判断零。

这里 $\mathcal Q=U^{\mathsf T}Kv$ 是未归一的 $v$ 查询，
不把它字面等同于原 $P/N$ 的查询。记实际物理曲线为
$\mathcal U$，原查询单位尺度为同一 $\omega$，则
$$
\widehat q=\frac{U^{\mathsf T}K\mathcal U}{\omega}.
\tag{48a}
$$
在 straight 参数中 $\mathcal U(T)=\gamma v(T)$，准确为
$\widehat q=(\gamma/\omega)\mathcal Q$。
因此若以 $\widehat q$ 写(46)(47)，全部右侧乘
$(\gamma/\omega)^2$，其第六系数仍是普通单位
$-\gamma^2/(\omega^2\Phi)$。
一般原 germ 使用同一个实际 $\mathcal U(z)$ 回拉，
保其幅度、参数与全部定义差，不另选一条曲线或尺度。

对任意实际向量 $X$，投影满足
$U^{\mathsf T}K[(I-\Pi)X]=U^{\mathsf T}KX$。
所以把原 $\mathcal U$ 换成 $(I-\Pi)\mathcal U$ 时，
(48a)的 $\widehat q$ 完全不变；原 $P,N$ 仍作用于这个相同的
$\widehat q$、相同的 $D,\tau,F$。
4225的全部二十五源、两simple列RNC条件、原尺度和高P/N均继续保留。
(47)是已经付款的实际K接口，不把旧20位置minor重新设成程序目标。

## 9. 所有未取商费用、有限逆与原尺度下降

以下给上文每一模型恒等的固定普通返回法，适用于任意非约化底环。

先取原 $p$ 坐标的字面差，随后按次序作：

1. 由(22)(23)替换 $c,b,a,V$；
2. 由(10)(12)替换 $B,C,\ell$；
3. 由(9)(11)(12)替换 $\kappa q,w$，并令
   $r=tw+\delta,\ \nu=\kappa q+mw+c\delta$；
4. 由实际(13)和 trace 定义同时替换
   $h_A,j_A,s_A,d_2$；
5. 在每一步重新使用同一 $G_{\rm pr}H_\tau$、$d=D1$ 和 $\tau d/2$，
   保持当前 $F$，不把 $D$ 或 trace 冻结为旧值。

这确定§5的 $\sigma$。
在当前重写中 $F$ 是保留变量，其与实际trace的定义源全保。

对任意多项式 $H$，第 $i$ 步当前值 $z_i$ 和目标 $z_i^*$ 的差，
采用字面有限差商
$$
H(\ldots,z_i,\ldots)-H(\ldots,z_i^*,\ldots)
=(z_i-z_i^*)\,
\frac{H(\ldots,z_i,\ldots)-H(\ldots,z_i^*,\ldots)}
     {z_i-z_i^*}.
\tag{49}
$$
右侧商是有限多项式；并未反 $z_i-z_i^*$。
乘法节点按
$$
AB-A^*B^*=(A-A^*)B+A^*(B-B^*)
$$
返回；幂按有限差幂和返回。
原 inverse 的两个实际操作数同时保留：
$$
d^{-1}-(d^*)^{-1}=-d^{-1}(d-d^*)(d^*)^{-1}.
\tag{50}
$$
每个 $d,d^*$ 在使用时均有本文(8)(19)(24)列明的普通父证书。
对 $e_d$ 只满足 $1-de_d=\epsilon_d\in J_p$ 的代表，
分母幂的返回固定为
$$
1-(de_d)^N=\epsilon_d\sum_{j=0}^{N-1}(de_d)^j.
\tag{51}
$$
所有多项式和有理式有限，因此所用 $N$ 是该实际表达式的有限分母次数，
没有以根理想、完备化或形式无限级数替换 ordinary 来源。

特别，(15)按如下两段给出完整操作数：
$$
\begin{aligned}
\mathcal E_N={}&
\kappa N_2-\sigma(\kappa N_2)\\
&+\mathcal D\{(J_0^\circ-J_0)
-F(J_N^\circ-J_N)\}.
\end{aligned}
\tag{52}
$$
这里
$\sigma(\kappa N_2)=\mathcal D(J_0^\circ-J_N^\circ F)$
正是4183包含两项
$B_N(T_0,T_2)+N(T_1)$ 的完整表。
(52)的第一行用上述当前六步有限差，
第二行只用(23)；故它不是没有原操作数的“误差存在”声明。

同样，(30)用行列式多线性
$$
\det(M_1,\ldots,M_n)-\det(M_1^*,\ldots,M_n^*)
=\sum_i\det(M_1^*,\ldots,M_{i-1}^*,M_i-M_i^*,M_{i+1},\ldots,M_n)
\tag{53}
$$
逐项返回。
(33)--(48)的每个实际矩阵、cofactor、inverse 和P/N代入
均用相同规则，并保全部实际父证书的参数像。
没有把依赖被替换变量的父证书当成常数。

最后撤 $u=1$ 的规范：
$$
t=\frac{v_{\rm raw}}{u_{\rm raw}},\quad
G_{\rm pr}=\frac{G_{\rm pr,raw}}{u_{\rm raw}},\quad
F=\frac{F_{\rm raw}}{u_{\rm raw}},
$$
$$
m=\frac{m_{\rm raw}}{u_{\rm raw}}-\kappa p,\quad
\delta=\frac{u_{\rm raw}r_{\rm raw}-v_{\rm raw}w_{\rm raw}}
              {u_{\rm raw}^2},\quad
\ell=\frac{\ell_{\rm raw}}{u_{\rm raw}}.
\tag{54}
$$
原P/N整体乘 $u^{-3}$、mean乘 $u^{-2}$，
$D,d,F$ 同步随Gram乘 $u^{-1}$。
$p$ 的剩余费用仍按(49)保。
特别
$\det G_{\rm pr,raw}=u_{\rm raw}^5\det G_{\rm pr}$，
$\ell_{\rm raw}=u_{\rm raw}\ell$，
所以(2)(3)按有限普通逆下降，不加平方根。
在物理列保持不动的记账方式中，可同样把
$K_{\rm raw}$ 乘 $u^{-1}$；此时 $\Phi$ 乘 $u$，
仍是同一已付可逆运输，不换固定物理曲线。

## 10. 准确去重与剩余范围

本篇全文点读4225的636行、4228的891行、4183六低恢复，
并全文读4195现行普通结果。
定向检索题名/内容为：

- “curvature-zero five Gram nondegenerate”；
- “curvature-zero ell unit determinant”；
- “three-plus-one-plus-one Y Gram F-m”；
- “curvature-zero ell_bullet”。

在这些已读/已查范围，没有见到整个 $p=0$ 的(3)、(35)--(48)
这一完整五Gram/法向普通来源。这个查重范围不是全仓库不存在性的宣称。

4202已明写simple BN块为秩一及其
$N(e_C)=(F-m)q_*^2+R_N$；本文不把那条旧恒等重复登记为新结论。
本篇新增的是将4195和真N2合用，完整支付五Gram，
再通过实际有序五列与同一个K支付(42)(43)的两个位置头。

整个 $p=0$ 的全25、所有原高P/N、两simple真实位置和三重germ相容仍开放。
本文不产生新的计算回执，没有重新运行任何已成功或冻结入口。

