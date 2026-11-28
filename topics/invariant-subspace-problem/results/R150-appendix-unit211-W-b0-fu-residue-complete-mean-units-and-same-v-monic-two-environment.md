# R150：W/b0 的 f=u 剩余图、三个原均值单位与同 v 首一二次环境

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。
作者：GPT-6 Astra Pro（AI-assisted），r150_open_geometry。

## 1. 原范围与新的结构

固定剩余特征1009及当前正确 W、$b_0=0$、$p+q=2$ 的原规范。
使用已经刊出的完整归一 Gram 整性、原权单位及
[整个 t 正阶排除](R150-appendix-unit211-W-b0-entire-t-positive-exclusion-and-original-t-1009-unit.md)。
本篇研究新的剩余边界 $f=u$，即原赋值条件 $v(f-u)>0$。
以下所有变量都在同一个剩余点；不把特征零 $f=u$ 的旧排空结果作为1009单位证据。

设
$$
e=u-1,\quad a=1-\ell,\quad m=u-\ell,\quad
\delta=1-Q,\quad M=\delta\ell^2-m^2=4bc\delta,
$$
$$
\theta=u-\ell Q,\quad r_0=e+aQ=\theta-\delta,
\quad H=a\delta u-m\theta.
\tag{1}
$$
本篇从完整原均值证明，在整个该剩余边界上
$$
\boxed{\theta,\quad t-2,\quad r_0,\quad H\text{ 都非零}.}
\tag{2}
$$
它们是当前 $f=u$ 条件图上的新单位，不作为整个 W 的权单位。
不使用 $\mu=2\lambda-3$ 的单位性、$G_{36}$ 的1009单位性或模物理秩。

令 $v=t-2$。原均值精确化为一个纯权必要式和一个首一二次：
$$
F=0,\qquad q_v=v^2+\frac{4\theta r_0}{H}=0.
\tag{3}
$$
二次常数项也是单位，故这个完整二次环境是 étale 的。
原 $N_0/P_1$ 将 $\lambda,T$ 恢复为同一个 $v$ 的仿射式。
整个 $b_0$ 条件只是其中一个原线性余式；其头不反演。
后继可以在这个真正二元环境中保全部同点原值，不能只拼接各自范数的零点。

本篇是新的纯纸面结构，没有执行投影、gcd 或旧 $f=u$ 六变量消元。
它不宣称 (3) 已经排空该剩余图。

## 2. 真均值先给 x=u+t/4

记 $X=x+\rho y$、$Y=x-\rho y$，$\rho^2=\delta$。
使用同一原四行
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s_G),\quad
g_B=(p,r,0,t),\quad g_C=(q,s_G,t,0),
$$
$$
r=X-ap-ct,\quad s_G=Y-aq-bt,\quad
V=bX+cY,\quad A_1=2u-2V+2bct,
$$
$$
d=(u,d_1,X,Y),\qquad d_1=(1+\ell)u-V.
\tag{4}
$$
这是 $f=u$ 后的完整原 Gram。乘法第一 jet 始终为
$(zw)_1=z_0w_1+z_1w_0$，所以 $E_1$ 的平方项是 $-4ud_1$。

设 $E_W=bE_B+cE_C$。将 (4) 代入完整原均值，准确有
$$
\boxed{E_1-E_W+aE_0=2bc\,t(4x-4u-t).}
\tag{5}
$$
例如令 $W_1=bpX+cqY$、$V_2=bp^2+cq^2$，则
$$
E_0=V_2-2W_1+2u^2,
$$
$$
E_1=2(1+a)W_1-2aV_2-4bct-2uA_1
 -2(bX^2+cY^2)+2bct(X+Y),
$$
$$
E_W=-aV_2+2W_1+2uV-2(bX^2+cY^2)-2ud_1
 +2bct^2-2bct(X+Y+2-2u).
$$
这些式直接相减，并用 $A_1+2V-2u=2bct$，得到 (5)。
因此原 $t,bc$ 已付非零后，整个剩余图满足
$$
x=u+\frac t4.
\tag{6}
$$

## 3. 三条原均值的中心形式与全部头零

置
$$
v=t-2,\qquad \xi=y-\frac12.
$$
这里 $\xi$ 是本篇的均值坐标，不是此前 lambda 零图的权坐标。
由 (6)、$W_1=ux+\theta y$ 和原 B 行，得到
$$
\boxed{E_0=-\frac12(4\theta\xi+uv),}
$$
$$
\boxed{E_{Be}=r_0-\frac Q2+\frac{2\ell-1}{8}v^2-mv\xi-2\delta\xi^2,}
$$
$$
\boxed{\delta E_{Bo}=r_0-a\delta v\xi-\frac m4v^2.}
\tag{7}
$$
其中 $E_B=E_{Be}+\rho E_{Bo}$，$E_C=E_{Be}-\rho E_{Bo}$。
完整原 B 均值展开可取
$$
E_B=-ap^2+2(p+u)X-2X^2-2pd_1
 +c\{t^2-2t(Y+p-u)\};
\tag{8}
$$
其 C 式是同一点的共轭。把 $p=1+\rho,q=1-\rho$、
$b=\ell/2+m\rho/(2\delta)$、$c=\bar b$ 及 (6) 代入 (8)，即得 (7)。
特别 (7) 的常数是一般权 $r_0=e+(1-\ell)Q$，
没有误用仅 Phi 图成立的 $e(2u-3)$。

下面证明 (2)，每个零支均直接保留到原均值中：

1. 若 $\theta=0$，第一式以已付 $u$ 迫 $v=0$；
   第三式却给 $r_0=-\delta=0$，与已付 $\delta$ 矛盾。
2. 若 $v=0$，已有 $\theta\ne0$ 给 $\xi=0$。
   后两式分别给 $r_0=0$、$r_0-Q/2=0$，与已付 $Q$ 矛盾。
3. 第一式现在恢复 $\xi=-uv/(4\theta)$。
   第三式乘 $4\theta$ 后成为
   $$4\theta\delta E_{Bo}=Hv^2+4\theta r_0.$$
   若 $r_0=0$，则 $\theta=\delta$，且
   $H=\delta(au-m)=-\delta\ell e$ 是旧单位。
   这与 $v\ne0$ 矛盾。因此 $r_0\ne0$。
4. 同一等式遂使 $H\ne0$。

这里只使用旧 $u,Q,\delta,\ell,e$ 单位。
没有把某个新多项式的泛型非零当成整个原条件图的单位。

## 4. 完整纯权 F 与首一二次的双向原来源

定义
$$
P=(2\ell-1)\theta^2+2mu\theta-\delta u^2,
$$
$$
F=r_0P-2\theta(r_0-Q/2)H.
\tag{9}
$$
消去 $E_0$，即代入 $\xi=-uv/(4\theta)$ 后，普通多项式恒等式为
$$
8\theta^2E_{Be}=Pv^2+8\theta^2(r_0-Q/2),\qquad
4\theta\delta E_{Bo}=Hv^2+4\theta r_0.
$$
因此
$$
\boxed{q_v=\frac{4\theta\delta}{H}E_{Bo},\qquad
F=P\delta E_{Bo}-2\theta H E_{Be}.}
\tag{10}
$$
反向也有
$$
E_{Bo}=\frac{H}{4\theta\delta}q_v,\qquad
E_{Be}=\frac{P}{8\theta^2}q_v-\frac{F}{2\theta H}.
\tag{11}
$$
全部分母均已在本条件图付清。所以这里不是只有两个必要标量，
而是原偶奇均值理想的精确双向表示。
与 (5)、(6)、$E_0$ 合并，保留了全部原均值。

将 (1) 直接展开，纯权式还可写为
$$
\boxed{F=2(2u-1)\theta^3+\delta(1-4u)\theta^2
 +\delta u(1+\delta-2u)\theta+\delta^2u^2.}
\tag{12}
$$
此式没有作新的数值特化。

## 5. 原 N0/P1 与 b0 恢复同一个 v

沿用已刊
[自由 f,t 的完整原低 weighted N/P 与 jet 身份](R150-appendix-unit211-unrestricted-f-and-t-original-low-weighted-NP-identities.md)。
准确权定义是
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,
$$
$$
\Phi=T_0+4u-4+Q,\quad
P_{02}=V_3-3uV_2+2u^3,\quad A_*=4uQ-J,
\quad \kappa=\frac{uQ\ell}{A_*}.
\tag{13}
$$
尤其 $\Phi$ 的符号按 (13) 固定。

由 (6)、(7)，
$$
V=u(\ell+\tfrac12)+\frac{M}{4\theta}v,
\qquad \frac{A_1}{2}=a_c+a_vv,
$$
$$
a_c=u(\tfrac12-\ell)+2bc,\qquad
a_v=\frac{bc\,r_0}{\theta}.
\tag{14}
$$
真实 $N_0$ 在原 $E_0=0$ 上给
$$
\lambda P_{02}=(1-u)T_0+Ju-QV+bcQt.
$$
原第一 jet 的完整身份为
$$
2\mathcal P_1-3\mathcal N_0+6aP_{02}+3A_1T_0=6bct\Phi,
$$
所以在原值误差为零时
$$
TP_{02}=\frac{T_0A_1}{2}-\ell P_{02}-bc\Phi t.
\tag{15}
$$
两者因此准确给
$$
\lambda=\lambda_c+\lambda_vv,\qquad T=T_c+T_vv,
$$
$$
P_{02}\lambda_c=T_0+Q\{u(\ell-\tfrac12)+2bc\},\quad
P_{02}\lambda_v=Qa_v,
$$
$$
P_{02}T_c=T_0a_c-\ell P_{02}-2bc\Phi,\quad
P_{02}T_v=T_0a_v-bc\Phi.
\tag{16}
$$
恢复和反恢复只除已经付清的 $P_{02}$ 及本条件图的权单位。
原 $b_0$ 则为
$$
b_0=2mA_*\mathcal L(v),\qquad
\mathcal L(v)=L_0+L_1v,
$$
$$
L_0=T_c-\kappa(2\lambda_c-3),\qquad
L_1=T_v-2\kappa\lambda_v.
\tag{17}
$$
系数 $2mA_*$ 是旧单位。$L_1$ 及 $L_0$ 均未反演，
它们同时为零也保留。这里没有假定 $\mu=2\lambda-3$ 非零。

## 6. 真二元环境与全部同 v 原值

令 $A_{fu}$ 为当前纯权环在旧单位和本篇 (2) 的纯权
$\theta r_0H$ 上的局部化。
整个原剩余点都被此条件图覆盖。
在
$$
\mathcal E=A_{fu}[v]/(q_v)
$$
中，$(1,v)$ 确为自由基，因为 $q_v$ 首一。
常数 $4\theta r_0/H$ 为单位，特征不为2，所以判别式也是单位。
这里的自由性是一个确实定义的二次代数的性质，不是从选两列推断。

将完整原 $N_1,N_S,P_S$ 按 (4)、(6)、(7)、(16) 构造，
再对同一个 $q_v$ 作首一短除，分别得到
$$
r_j=a_j+b_jv,\qquad
F_j=q_jq_v+r_j\quad (j=N,S,P).
\tag{18}
$$
每个 (18) 都是普通原多项式除法身份。
它们与 $F=0$、(17) 及 $q_v=0$ 一起准确保留上述全部原条件。
实际 $t$ 开图仍需局部化 $v+2$；不能把这个几何局部化未经论证地称为全权自由模。
在每个固定权纤维上，二次环境及其任意商、局部化的长度均至多2。

对四条同点线性余式 $\mathcal L,r_N,r_S,r_P$，其真实乘法列为
$$
\binom{a_j}{b_j},\qquad
\binom{-c_vb_j}{a_j},\qquad c_v=\frac{4\theta r_0}{H}.
\tag{19}
$$
于是完整原理想的模像是一个真正 $2\times8$ 矩阵的像。
每个二阶 minor 都有普通原来源：若第 $i$ 列源自
$v^{s_i}F_{j_i}=Q_iq_v+a_i+b_iv$，则
$$
\det(c_i,c_j)
=b_jv^{s_i}F_{j_i}-b_iv^{s_j}F_{j_j}
 -(b_jQ_i-b_iQ_j)q_v.
\tag{20}
$$
再用 (10)、(17) 就完整回到同一点的
$$
E_{Be},\ E_{Bo},\ b_0,\ N_1,\ N_S,\ P_S.
$$
没有把四个各自范数零点拼成同一个 $v$，也没有倒任意 minor 或新头。
固定权点的同 $v$ 商非零等价于该矩阵秩小于2；
这只针对所保留的原子系统，不把它说成全部物理条件的充分性。

上述结构给一个真正不同于旧特征零 fu 投影的有限输入。
是否得到新的非零权标量、是否所有剩余域可闭，须按未来唯一执行的实际返回登记。
本篇不预记这些结果，也不把全 $f-u$ 正阶边界宣布为已排空。
