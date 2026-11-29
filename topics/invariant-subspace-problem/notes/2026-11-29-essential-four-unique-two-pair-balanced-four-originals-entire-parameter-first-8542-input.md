# FIRST：唯一 2+2 半权平衡图的四个完整原节点值、泛参数普通返回及全部常数域

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。状态：源码仅作静态语法读取，数学执行 0 次。  
本输入在根登记后，只由根安排第一次执行。本文不增加额外审计或确认门。

## 1. 范围与不可混用的旧结论

本输入使用 3808 已刊纯证明：

[R150：唯一 2+2 半权平衡二参数四原节点模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-two-parameter-four-original-node-model.md)。

其实际提交为 57110bd2。本输入只处理该文四邻、$m\ne0$ 范围内的原条件图
\[
 a+b=c+d=\frac12,\qquad \alpha+\beta=0,\qquad S=0,
\]
其中
\[
 A=ab,\quad B=cd,\quad h=b-a,\quad k=d-c,\quad
 \alpha=A x,\quad \beta=B y.
\]
原 $A,B,A-B,\alpha,Z,h,k$ 均已在此图内证明为单位。它不是已经关闭的两等权对族 $(a,a,b,b)$，也不是两半权族 $(a,-a,\frac12,\frac12)$；四个权仍由本图完整恢复，不能交换这些适用范围。

新目标是本图四个完整原节点条件的同点联合返回。单点半权的 $C_{175}$、旧两半权失败源、任何 unit211 冻结目标，都不生成或继续。这个输入也不宣布四邻一般权图或 ISP 已完成。

原图以旧单位 $\alpha$ 同时归一化边、邻值和 $m$。原 $P_i,N_i,\tau N$ 除以 $\alpha^3$，所以
\[
 S_i=2N_i^3-(\tau N)P_i^2
\]
整体除以 $\alpha^9$。这只是原单位缩放，没有额外根选择。

## 2. 完整二参数与原单位

取
\[
 X=A^{-1},\quad Y=B^{-1},\quad L=hkZ,\quad D=X-16,
 \quad t=L/D.
\]
已刊双向关系为
\[
 Y=16+3t^2D,\qquad L=tD,\qquad
 X-Y=D(1-3t^2).
\]
两组原权的二次环境全部保留：
\[
 h^2=\frac D{4X},\qquad k^2=\frac{Y-16}{4Y},
 \qquad
 a=\frac{1-2h}{4},\ b=\frac{1+2h}{4},\
 c=\frac{1-2k}{4},\ d=\frac{1+2k}{4}.
\]
不选 $h,k$ 的任何符号或复嵌入。原 $h,k,A-B$ 单位分别支付 $D,Y-16,X-Y$；原 $L$ 单位支付 $t$。因此
\[
 X,\quad Y,\quad D,\quad t,\quad 1-3t^2
\]
均是此原条件图的单位。$X+8,Y+8$ 和未知矩阵行列式没有被支付。

完整原节点理想还使 $\tau N=-2m^3$。定义
\[
 \mathcal T=12\tau N
 =3(X-Y)(X+Y-8)+4L(X+Y+4),
\]
所以 $\mathcal T$ 也是原单位；这一步使用真实全部节点条件与原 $m\ne0$，没有把裸参数多项式无条件视为单位。

固定支持正目标只有
\[
 W_0=XYD\,t(1-3t^2)\mathcal T.                    \tag{1}
\]
从第一次泛域返回到每个常数域的末普通回返，目标始终是这个完整原多项式的整数正幂。不得用其关于 $X$ 的范数作为新参数单位。

## 3. 四个完整原多项式

先同时定义
\[
\begin{aligned}
 p_A&=3X(X+8)+(5X-8)L,\\
 q_A&=8-X-(X+8)t,\\
 n_A&=3X^2+8X-XY+8Y+6XL,\\
 w_A&=3X+3t^2D+2(X+8)t.
\end{aligned}
\]
第一个原权对的两个节点是
\[
 P_{A,\epsilon}=\frac{p_A}{6}+r_\epsilon Dq_A,\qquad
 N_{A,\epsilon}=\frac{n_A}{12}-\frac{r_\epsilon Dw_A}{6},
 \qquad r_\epsilon=\frac{\epsilon}{4h},\
 r_\epsilon^2=\frac X{4D}.
\]
令
\[
 S_{A,\epsilon}=2N_{A,\epsilon}^3-\frac{\mathcal T}{12}P_{A,\epsilon}^2
               =S_A^0+r_\epsilon S_A^1.
\]
固定
\[
\begin{aligned}
 F_{A0}&=n_A^3+3XD\,n_Aw_A^2
          -2\mathcal T p_A^2-18\mathcal T XDq_A^2,\\
 F_{A1}&=3n_A^2w_A+XDw_A^3+12\mathcal T p_Aq_A.
\end{aligned}                                                   \tag{2}
\]
其原标度是
\[
 F_{A0}=864S_A^0,\qquad F_{A1}=-432S_A^1/D.       \tag{3}
\]

第二原权对必须同时作 $(X,Y,L)\mapsto(Y,X,-L)$ 和原公共尺度变号，不能只代换一个变量。记
\[
 D_B=Y-16=3t^2D,\qquad c_t=3t,
\]
并定义
\[
\begin{aligned}
 p_B&=3Y(Y+8)-(5Y-8)L,\\
 n_B&=3Y^2+8Y-XY+8X-6YL,\\
 \widetilde q_B&=3t(8-Y)+(Y+8),\\
 \widetilde w_B&=9tY+3tD-2(Y+8).
\end{aligned}
\]
若 $r^2=Y/(4D_B)$，完整缩放节点为
\[
 c_tP_B=-c_tp_B/6-rD_B\widetilde q_B,\qquad
 c_tN_B=-c_tn_B/12+rD_B\widetilde w_B/6.
\]
固定
\[
\begin{aligned}
 F_{B0}={}&c_t^2n_B^3+3YD_Bn_B\widetilde w_B^2
       +2\mathcal T c_t^2p_B^2+18\mathcal T YD_B\widetilde q_B^2,\\
 F_{B1}={}&3c_t^2n_B^2\widetilde w_B+YD_B\widetilde w_B^3
       -12\mathcal T c_t^2p_B\widetilde q_B.
\end{aligned}                                                   \tag{4}
\]
设真实 $S_B=S_B^0+rS_B^1$，则
\[
 F_{B0}=-864c_t^2S_B^0,\qquad
 F_{B1}=432c_t^3S_B^1/D_B.                       \tag{5}
\]
固定源序为
\[
 (F_{A0},F_{A1},F_{B0},F_{B1}).                  \tag{6}
\]
源码先形成全部四式；没有先试三式或根据结果换序。

## 4. 普通原来源，不只点值相消

原节点记
\[
 C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,\quad
 E_w=\tau U^2-2m^2,\quad m=\tau U.
\]
在原定义商里有完整普通身份
\[
\begin{aligned}
 2N_i^3-(\tau N)P_i^2
 ={}&2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
 &-(\tau H-mE_w)U_i^6
   -(\tau N)C_i(P_i-U_i^3).
\end{aligned}                                                   \tag{7}
\]
这里 $\tau H-mE_w=\tau N+2m^3$。所以四个标量不是把自由节点的某些非原偏导另添为条件；它们有真实 $C_i,H_i,E_w$ 来源。

源码保留两条完整二次商身份。将未取 $r$ 商的
\[
 S_A(r)=2(n_A/12-rDw_A/6)^3
      -(\mathcal T/12)(p_A/6+rDq_A)^2
      =\sum_{j=0}^3s_jr^j
\]
代入，有
\[
 4D S_A-\frac D{216}F_{A0}
       +\frac{D^2}{108}rF_{A1}
 =(4Dr^2-X)(s_2+s_3r).                          \tag{8}
\]
同样令
\[
 S_{Bc}(r)=2(c_tN_B)^3
    -c_t(\mathcal T/12)(c_tP_B)^2
    =\sum_{j=0}^3b_jr^j=c_t^3S_B(r),
\]
则
\[
 4D_BS_{Bc}+\frac{D_Bc_t}{216}F_{B0}
          -\frac{D_B^2}{108}rF_{B1}
 =(4D_Br^2-Y)(b_2+b_3r).                        \tag{9}
\]
两条等式的每个 $r$ 坐标实际乘回。既保偶部也保奇部；不把一个错误的奇归一化强称纯参数。

利用原 $h,k,D,D_B,c_t$ 单位，(3)、(5)、(7)–(9) 将最终四原普通证书运输回真实节点理想。所有参数分母仅来自上述已付原单位和非零有理常数。

## 5. 泛参数第一次固定目标

只从四个完整多项式构造 $\mathbf Q(t)[X]$。系数域实现以 $\mathbf Q[t]$ 分子分母保存，所有精除及每次 $X$ 除法都乘回；不反演 $X$ 多项式。

按(6)固定顺序求完整扩展 gcd，且每一步保留四个原源乘子：
\[
 g=\sum_{i=0}^3 a_iF_i.
\]
每一步先返回这条全四源身份再发 prefix 记录。$g$ 正规为首一；若某原源降次或为零，完整保留其实际多项式。

固定目标规则：
- $g$ 是非零常数：目标 $1$；
- $\deg_Xg=d>0$：只尝试目标 $W_0^d$；
- $g=0$：泛图保留，不生成异常覆盖。

第二种情况仅做 $W_0^d$ 对 $g$ 的准确多项式除法。余式非零时，保留该泛图并结束这次固定输入，不临时增目标或分解 $X$ 根。余式为零时，合并四个真实原乘子，不使用仅必要但未回返的中间结果。

设末四乘子的实际系数分母 LCM 为 $D_0(t)$。源码先返回
\[
 D_0(t)W_0^a=\sum_{i=0}^3 A_i(X,t)F_i(X,t),     \tag{10}
\]
其中 $a=0$ 或 $\deg_Xg$。只允许同时整除 $D_0$ 和四个末普通乘子全部 $X$ 系数的纯 $t$ 因子取消。取消并作非零有理常数归一后，再次逐字乘回
\[
 D(t)W_0^a=\sum_{i=0}^3 \widetilde A_iF_i.       \tag{11}
\]
这才是异常参数覆盖。Euclid 中出现但已在实际末乘子消失的参数分母不另增覆盖。

若 $D$ 为非零常数，(11)已经在原 $W_0$ 单位环返回单位；本输入直接完成，无常数域尾。若泛目标没有返回，不预告任何 $D$ 或因子。

## 6. 全部常数域和旧单位零图

若 $D$ 非常数，只作一次完整 $\mathbf Q[t]$ 因式分解，保
\[
 D=\kappa\prod_i\phi_i^{e_i},\qquad \kappa\in\mathbf Q^\times.
                                                               \tag{12}
\]
先完整乘回(12)。固定排序为因子次数、随后其准确有理系数串字典序。所有 $e_i$ 记入结果，不以平方自由化替换原覆盖。

对每个 $\phi_i$ 使用整个域
\[
 K_i=\mathbf Q[t]/(\phi_i).
\]
不选复根、实根或单个嵌入；每次系数求逆都返回完整 $\mathbf Q[t]$ Bézout 身份。它只是整常数域内的逆，绝不视为全参数环已付单位。

先在该域形成全部四个实际 $K_i[X]$ 多项式和 $W_0$ 的完整像。特别：
- 若 $\phi_i\mid t(1-3t^2)$，它来自明确旧单位；
- 更一般若整个 $W_0$ 像在 $K_i[X]$ 恒零，则直接返回
\[
 W_0=\phi_i B_i\quad\text{于 }\mathbf Q[X,t],                    \tag{13}
\]
四个原乘子全零。该域与原单位环不相容；
- 只要 $W_0$ 像不是恒零，任何单个 $X$ 零点仍保留，不能反演其范数。

其余域按同一(6)顺序完整 extended gcd，固定目标依旧为 $1$ 或 $W_0^{\deg_X g_i}$。$g_i=0$、或正幂目标准确除法有非零余式，均保留整个该域；不挑 $X$ 根，不拆成未经登记的子输入。源码可继续处理之后已预定的其他域，终端准确列保留列表。

## 7. 每个域必须返回字面原单位

成功域先合并全部四个域乘子，然后取它们的次数小于 $\deg\phi_i$ 的普通代表 $B_{ij}\in\mathbf Q[X,t]$。

此时目标明确设为完整原多项式 $W_0^{r_i}$，而不是某个模 $\phi_i$ 的小次数代表。源码先核其域像相同，再普通短除差：
\[
 W_0^{r_i}-\sum_{j=0}^3 B_{ij}F_j=\phi_i Q_i.   \tag{14}
\]
每个域只有(14)或(13)完整乘回后才记 closed。所有 $X$ 根、重根及四源实际降头都已进入同一一元 gcd。没有把必要域支持、泛域1或某个低维秩当作该普通终端。

参数图是旧 $X$ 单位下的准确仿射图。程序没有把所有 $X$ 多项式硬装进固定最高次齐次容器；它保每个实际降次。物理范围已经支付 $A,B$ 非零，故 $X=1/A,Y=1/B$ 的无穷远不属于本原图；若要研究该边界需要不同原图，本输入不暗示其被排除。$h,k$ 的两个实际二次根始终由(8)、(9)保全。

## 8. 原重数与未展开的完整全局返回

仅当全部新域都已普通 closed，才能得整个命名条件图排除。

这是普通理想论证，不把 reduced fibers 空性直接提升为未检查的厚度结论。记 $I=(F_{A0},F_{A1},F_{B0},F_{B1})$。每个已核(14)给
\[
 W_0^{r_i}\equiv\phi_i Q_i\pmod I.
\]
按原 $e_i$ 乘起来：
\[
 W_0^{R}\equiv
 \prod_i\phi_i^{e_i}\prod_i Q_i^{e_i}
 =\frac D\kappa\prod_iQ_i^{e_i}\pmod I,\qquad
 R=\sum_i e_i r_i.
\]
再用已核(11)，得到字面旧单位
\[
 \kappa W_0^{a+R}\in I.                          \tag{15}
\]
这定义了有限乘法 DAG 的完整普通全局证书。所用输入只有实际返回的(11)、每个(13)/(14)以及实际因式乘回(12)；不需要选根、CRT、根式理想或重复任何已关闭域。

代码如实标明“全局乘法 DAG 已由逐式验证的普通身份定义，展开后的大乘子未计算”。这不是机器已展开的声称。若有任一保留域，(15)不成立为已返回结论，代码只报告其完整因子和原重数。

## 9. 固定预算、记录和失败范围

源码固定 120 秒 CPU 无关的单一墙钟、1 GiB 地址空间；计时先于 FLINT 导入，任何定义、完整四源、Euclid、终端清分母、因式分解及全部常数域都算入同一预算。外层 driver 上限 135 秒，不补时。

建议由根使用已核 Python 3.12.14、python-flint 0.9.0 环境；若依赖安装在 /runtime-deps 或根当前 deps 目录，由根 driver 设置实际 PYTHONPATH，并将其记入回执。

只有代码、本文、固定参数、真实 run/UTC/hash 和紧凑阶段 metadata 进入版本库。大乘子、完整 stdout 或可由源码重生的系数不作为额外缓存目标提交。

源码每条记录含从最初起算的真实秒数和实际统计。超时/错误只承认最后已完整返回的阶段；未输出域或终端不推测完成。执行前没有任何数学 pilot。

已知实现错误按根 README12/3795 保留第一次真实身份，另行明记修复与第二次执行；不得静默覆盖失败、换数学输入、算法顺序或预算。数学资源界和未返回尾仍如实保留，由根统一决定后续授权。

## 10. 精确静态身份与拟入库路径

源码文件：  
2026-11-29-essential-four-unique-two-pair-balanced-four-originals-entire-parameter-first-8542.py

本地交付：  
/tmp/isp-8542-publication-1845/staging/unique-two-pair-balanced-four-first.py

源码 UTF-8：18795 bytes，554 lines。  
SHA-256：
25233c304e9073ebfc0b8a40a049030f6d5972cc4cf7f00e8dc8d6e9be26b9e1

拟说明文件：  
2026-11-29-essential-four-unique-two-pair-balanced-four-originals-entire-parameter-first-8542-input.md

源码只作 AST 语法读取、字节和 SHA 校验，没有 import/exec/run。尚无数学 run、时间、gcd 次数、覆盖次数、因式数量或闭合结论；这些必须来自根登记后的唯一真实第一次执行。
