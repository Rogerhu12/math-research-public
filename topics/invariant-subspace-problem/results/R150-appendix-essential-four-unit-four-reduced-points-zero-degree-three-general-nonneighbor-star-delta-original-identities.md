# R150：三邻完整原图的 D-star 不变量、全误差恒等式与 n=0 边界

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 对三邻原图中与零点不相邻的活动点 D，三个真实活动边的普通对称不变量给出一条保留完整原 $E_D,N_D,P_D$ 标签的乘积恒等式。它不用仿射 D 列、不反演内部系数，也不预设 $n=1-d$ 非零。在完整 $K_4$ 且 $n$ 可逆的原图上，这条恒等式同时支付两个真实单位；在 $n=0$ 面上它只给乘积为零，绝不略去该面。

本篇为纯证明，无数学程序执行。它不排除全部三邻原图或非仿射 D 列。

## 1. 同一个四活动点原字典

使用[原孤立零点完整梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)第 2 节。活动权为 $a_1,a_2,a_3,d$，均为原单位，且
$$
a_1+a_2+a_3+d=1,\qquad n=1-d,\qquad R=1-2d.
$$
第四点为 D，原零点列满足 $U_D=0$。这里只使用它确实给出的
$$
P_D=P(G_{D,\bullet})=0,\qquad
N_D=N_B(G_{D,\bullet})=0,
$$
和原 D mean $E_D=0$。其中 $N_B$、$P$ 始终为
$$
N_B(X)=\tfrac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\tfrac14\tau(X\mathsf DX),
$$
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3.
\tag{1}
$$
$\mathsf D=G\operatorname{diag}(a_1,a_2,a_3,d)$、
$d_{\rm vec}=\mathsf D1$、$F=\tau d_{\rm vec}/2$ 均为全四点原量。全部其它 mean、原十一条 $H$ 和十六条最高方程仍保留，(1) 的节点只是它们的必要来源。

置
$$
T_i=G_{iD}\quad(i=1,2,3),\qquad
\tau_\triangle X=\sum_{i=1}^3a_iX_i,
$$
$$
\mu=\tau_\triangle T,\qquad
Q=\mu^2-\tfrac12\tau_\triangle T^2.
\tag{2}
$$
$Q$ 是这条真实 D-star 的二次不变量，不能与全图 $Q_2$ 混用。

记内部实际矩阵、行和和三角和为
$$
\mathsf A=G_\triangle\operatorname{diag}(a_1,a_2,a_3),\qquad
s=\mathsf A1,\qquad
f=\tfrac12\tau_\triangle s.
$$
因此
$$
d_\triangle=s+dT,\qquad d_D=\mu,\qquad F=f+d\mu.
\tag{3}
$$
此处 $f$ 未被预设为单位。

三个边的普通对称量是
$$
t_1=T_1+T_2+T_3,\quad
t_2=T_1T_2+T_1T_3+T_2T_3,\quad
W=T_1T_2T_3.
$$
定义
$$
\boxed{\kappa=t_1-2\mu,\qquad
\Delta=t_2-2\mu\kappa-2Q.}
\tag{4}
$$
$t_1,t_2,W$ 是三个实际边值的普通对称量；$\mu,Q$ 使用真实权。没有把加权矩与普通对称量混同。即使三个边值碰撞，所有定义及后续恒等式仍成立。

## 2. 原 P_D 的完整 Cayley 返回

三个真实数值各满足
$$
T_i^3-t_1T_i^2+t_2T_i-W=0.
$$
按同一真实权求和，得到不含任何分母的身份
$$
\tau_\triangle T^3-t_1\tau_\triangle T^2+t_2\mu-nW=0.
\tag{5}
$$
原 D 行是 $(T_1,T_2,T_3,0)$，所以它的 $P_D$ 完整等于
$$
2P_D=\tau_\triangle T^3-3\mu\tau_\triangle T^2+2\mu^3.
$$
把 $\tau_\triangle T^2=2(\mu^2-Q)$ 代入 (5)，不先设 $P_D=0$，即得
$$
\boxed{2P_D=nW-\mu\Delta-2\kappa Q.}
\tag{6}
$$
(6) 是原方程的准确普通来源，不是只在除去某个谱碰撞的开集上成立。没有使用 $T_i-T_j$ 的逆。

## 3. 原 D mean 的完整误差

直接把 (3) 代入原
$$
E_D=\tau_\triangle T^2-2(\mathsf Dd_{\rm vec})_D-2\mu^2+4F\mu,
$$
并保
$$
(\mathsf Dd_{\rm vec})_D=\tau_\triangle(Ts)+d\tau_\triangle T^2,
$$
得到
$$
\boxed{-\frac12E_D
=RQ+\tau_\triangle(Ts)-2f\mu.}
\tag{7}
$$
令 $\mathcal E=-E_D/2$，则 (7) 等价于
$$
\tau_\triangle(Ts)=2f\mu+\mathcal E-RQ.
\tag{8}
$$
后面始终保留 $\mathcal E$ 的原标签。

## 4. 三条内部边展开给真正 N_D，而非辅助形式

按 (1)、(3) 计算完整 D 节点。所有含外权 $d$ 的项准确合成 $dP_D$，因此
$$
\begin{aligned}
N_D-dP_D={}&
\tfrac12\tau_\triangle(sT^2)-\tfrac f2\tau_\triangle T^2\\
&-\mu\tau_\triangle(sT)+f\mu^2
+\tfrac14\tau_\triangle(T\mathsf AT).
\end{aligned}
\tag{9}
$$
这条等式保全部 D 贡献；$dP_D$ 是原节点误差，没有被先删除。

为直接证明所需简化，给每条内部边定义实际系数
$$
x_{ij}=a_i a_jG_{ij}\quad(i<j).
$$
于是
$$
f=\sum_{i<j}x_{ij},\qquad
\tau_\triangle(sT)=\sum_{i<j}x_{ij}(T_i+T_j),
$$
$$
\tau_\triangle(sT^2)=\sum_{i<j}x_{ij}(T_i^2+T_j^2),\qquad
\tau_\triangle(T\mathsf AT)=2\sum_{i<j}x_{ij}T_iT_j.
\tag{10}
$$
若 $k$ 是与 $i,j$ 不同的指标，则
$$
T_i+T_j=t_1-T_k,\qquad
T_iT_j=t_2-t_1T_k+T_k^2.
$$
所以每条边在 (9) 中的系数准确为
$$
\begin{aligned}
&\tfrac12(T_i^2+T_j^2+T_iT_j)-\mu(T_i+T_j)+Q\\
&\qquad=\tfrac12[\kappa(T_i+T_j)-t_2+2Q].
\end{aligned}
\tag{11}
$$
按 (10) 求和，再代入 (8)，得到
$$
N_D-dP_D
=\tfrac12[\kappa\tau_\triangle(sT)-f(t_2-2Q)]
=\tfrac12[\kappa\mathcal E-RQ\kappa-f\Delta].
$$
故完整普通恒等式是
$$
\boxed{
f\Delta+RQ\kappa
=-\frac{\kappa}{2}E_D-2N_D+2dP_D.}
\tag{12}
$$
本推导不需要 $N_B(U)=0$，不需要将 D 列写成 $1,v,e$，也不需要反演 D 列中某个坐标。它直接来自三个内部真实边和完整原节点。

## 5. 全误差乘积身份及可合法付款的范围

用 (6)、(12) 消去 $Q\kappa$，利用 $4d+2R=2$，得到
$$
\boxed{
\Delta(R\mu-2f)
=RnW+\kappa E_D+4N_D-2P_D.}
\tag{13}
$$
这就是所需的全来源普通乘积返回。各项均为原权和边的多项式，所有误差都显示为实际 $E_D,N_D,P_D$ 的乘子。

在原完整节点商中，(13) 化为
$$
\Delta(R\mu-2f)=RnW.
\tag{14}
$$
完整 $K_4$ 已支付 $W$ 为普通单位，当前三邻原图也已支付 $R$ 为单位。因此：

1. **在 $n$ 可逆的原开图上**，$\Delta$ 和 $R\mu-2f$ 都成为普通单位，逆分别为
   $$
   \Delta^{-1}=\frac{R\mu-2f}{RnW},\qquad
   (R\mu-2f)^{-1}=\frac{\Delta}{RnW}.
   \tag{15}
   $$
   若回到未取原节点商的环，(13) 显示这些逆关系的全部原误差乘子。

2. **在 $\Delta=0$ 或 $R\mu-2f=0$ 的整闭面上**，原商中有 $n=0$。例如
   $$
   n=(RW)^{-1}\bigl[
   \Delta(R\mu-2f)-\kappa E_D-4N_D+2P_D
   \bigr].
   \tag{16}
   $$
   因而这是包含全部 nil 厚度的普通理想归属，不是只作点集判断。

3. **在 $n=0$ 的完整原闭面上**，(13) 只给
   $$
   \Delta(R\mu-2f)=0.
   \tag{17}
   $$
   本篇没有由此单独选择某个因子为零，没有把 $d=1$ 面删除，也没有支付其中任一个因子为单位。

若在 $n$ 可逆图继续恢复，可直接使用同一来源
$$
f=-\frac{RQ\kappa}{\Delta},\qquad
R\mu-2f=\frac{RnW}{\Delta}.
\tag{18}
$$
这仍不支付 $\mu,Q,\kappa$ 为单位；它们的零面必须保留。

## 6. n=0 面上的新原覆盖：(mu,Q) 是单位理想

本节仍不排除整个 $n=0$ 面，但完整支付一个可用于继续分支的普通覆盖。结论是
$$
(\mu,Q)=1
\quad\text{在加入 }n=0\text{ 的完整原商中}.
\tag{19}
$$
这不表示 $\mu$ 或 $Q$ 各自为单位。

证明保留完整厚度。在原理想上同时加入 $n=\mu=Q=0$，将三角权暂记为 $a,b,c$，所以 $a+b+c=0$，且 $abc$ 是旧单位。令
$$
T_1=t,\qquad T_2=t+x,\qquad T_3=t+y.
$$
则
$$
\mu=bx+cy,\qquad
\tau_\triangle T^2=2t\mu+bx^2+cy^2.
\tag{20}
$$
由 $Q=\mu^2-\tau_\triangle T^2/2$，新增关系给 $\tau_\triangle T^2=0$。所需的精确普通身份是
$$
\boxed{
c\tau_\triangle T^2-2ct\mu-\mu^2+2bx\mu=-abx^2.}
\tag{21}
$$
因此 $x^2$ 属于同一个原增广理想，$y=-bx/c$，差理想
$$
J=(x,y)
$$
在该商中满足 $J^2=0$。没有直接把 $x^2=0$ 改写成 $x=0$。

模 $J$ 时三条实际 D 边全等于同一个 $t$，而 $t$ 仍由完整 K4 的原边单位付款。已刊[常数 D-star 整面普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-constant-nonneighbor-star-is-empty.md)因此给一个原有限普通式
$$
1=F+xA+yB,
$$
其中 $F$ 在原增广理想中，$A,B$ 只用已经付款的原逆。由于 $J^2=0$，
$$
1=F(2-F)+(1-F)^2
\tag{22}
$$
是完整普通返 $1$：第二项通过 (21)、(20) 和旧 $c$ 逆也属于原增广理想。

于是 $1$ 属于 $I+(n,\mu,Q)$；回到只加入 $n=0$ 的原商，即得 (19)。该覆盖来自真实三边的移动差、原二次矩及已刊完整常数面，不需要选点、取根理想或新的有限执行。

## 7. 与当前仿射和非仿射工作的界限

三邻仿射图此前由实际 $\beta$ 的单位得到 $n$ 为单位，这只是那个图的付款来源。不能把它移入一般非仿射 D 列。本篇 (6)、(7)、(12)、(13) 不使用仿射假设，所以可直接作为后续全 D 列的原输入，同时原样保留 $n=0$。

如果用原邻值基写
$$
T=\alpha+\beta v+\gamma(v^2-v),
$$
本篇也不要求 $\gamma$ 可逆。即使后续某个独立完整返回排除 $\gamma=0$ 面，才可用其普通单位规范 $\gamma=1$；本篇没有预先使用该未来结论。

本篇已经完整支付全 D-star 来源恒等式、(15)–(18) 的准确范围，以及 n=0 面上的普通单位理想 (19)。一般非仿射图、$n=0$ 新支、剩余完整物理 $H/P$ 和普通 ISP 的最后结论均继续保留。
