# R150：全单位4+1的整个N1线性头零面排除，九维全十五原式ordinary1

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 完成结论与准确原图

在原外均值essential-four、rank H=5、准确支撑4A+B且A≠B、同一L在全支撑为单位的原图中，承接已付的p、q及七原式恢复，记
$$
b=\frac{2x^3}{3x-1},\quad a=1-b,\quad Q=x-b,\quad
A=\frac{x^2(2x-1)}{3x-1},\quad H=x/A,\quad g=xH,
$$
$$
z=\frac{\kappa^2p^3}{u^3},\qquad
w=\frac{\kappa p u_1}{u^2},\qquad
\mathcal H=\frac{A^2}{x}+(5-g)z.
\tag{1}
$$
本篇完成整个闭面的普通排除
$$
\boxed{1\in(I_{\rm original},\mathcal H).}
\tag{2}
$$
因此，\(\mathcal H\)在**同一个全单位4+1原图**中成为普通单位。

这里的\(\mathcal H\)是真N1的w线性头，不是三邻K4的\(h=4n\beta-c\)。本篇不把某一参数根当作整面，不选w根，不丢九维代数中的非约化结构，也不把(2)说成整个4+1或普通不变子空间问题已经完成。

证明用3956登记后的唯一实际FIRST。下面所有运行事实取自真实返回和不可变metadata；本文写作没有再次执行数学程序。

## 2. 原来源、既有单位与整个头零恢复

依赖均为同一原图：

- [原基点配对与完整mean/P/N](R150-appendix-essential-four-unit-four-plus-one-rank-five-base-pairing-mean-and-half-root-units.md)，blob **7fe86788180ad10ff36db5a6dafe1a14afdb38f5**；
- [整个q0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-q-zero-original-exclusion.md)，blob **de6433c3a5e2dbc1493b7f6732651cb6115018dc**；
- [整个p0原排除](R150-appendix-essential-four-unit-four-plus-one-rank-five-entire-p-zero-original-exclusion.md)，blob **d54a2463d86f0d5f70fb55c408776b718b6c73cd**；
- [同七原式完整三参数恢复](R150-appendix-essential-four-unit-four-plus-one-rank-five-seven-original-sources-complete-three-parameter-recovery.md)，发表copy blob **a4ed3a7b76cb0accfdb234ecbd1170a56ec3a20c**；
- [真N1线性来源与完整EB首一三次](R150-appendix-essential-four-unit-four-plus-one-rank-five-original-first-N-linear-source-and-single-mean-monic-cubic.md)，blob **a827258be15b32503976392cc31c7ace6494970d**；
- [本面整个九维原呈示](R150-appendix-essential-four-unit-four-plus-one-rank-five-N1-leading-zero-whole-nine-dimensional-original-model.md)，blob **317b6542f9e416f1a94c50f06bdd8cff3832e07b**。

旧单位为\(\kappa,u,p,q,x,3x-1,2x-1,x-1\)，从而A、z也为单位。a、w仍不预设非零。

头零面上的付款来自精确普通式
$$
1=\frac{x}{A^2}\mathcal H-\frac{xz}{A^2}(5-g).
\tag{3}
$$
因而在\(\mathcal H=0\)商中，\(5-g\)为单位。由于
$$
5-g=\frac{7x-4}{2x-1},
$$
这里才支付\(7x-4\)。继而有
$$
z_*(x)=-\frac{x^3(2x-1)^3}{(3x-1)^2(7x-4)},\qquad
\boxed{z-z_*=\frac{\mathcal H}{5-g}.}
\tag{4}
$$
(4)是原商中的有理普通恢复，不是点集代换。全部恢复后实际分母只用非零有理数和
$$
\boxed{x,\quad x-1,\quad2x-1,\quad3x-1,\quad7x-4.}
\tag{5}
$$
源码逐个通过与(5)乘积的gcd、实际整除、乘回接受实际分母，没有把一个求解头或某个范数当成新单位。

## 3. 同尺度完整物理来源和十五个固定标签

令\(\lambda=\kappa p/u\)，作原单位变换
$$
\epsilon=\lambda e,\qquad
\Gamma^\sharp(\xi)=\Gamma(\lambda\xi)/u.
$$
trace精确为
$$
\tau(f_A,f_B)=a f_0+z^{-1}f_3+b f_B,
\qquad
\mathcal A=\mathbb Q(x,w)[e]/(e^4)\times\mathbb Q(x,w).
\tag{6}
$$
这里只使用整数幂的单位尺度，不从z选择p或任何立方根。

完整模型中的\(D,\Phi,L,C,U,M,T,V,J,\mathcal R,\mathcal S\)沿七源恢复的原定义，全部五行为
$$
\begin{aligned}
T_0&=(ze^2+zQe^3,1),\\
T_1&=(-2ze-zQe^2+z^2\mathcal R e^3,w),\\
T_2&=(z-zQe+z^2\mathcal S e^2+z^2T e^3,zU),\\
T_3&=(zQ+z^2\mathcal R e+z^2T e^2+z^2V e^3,z(D-a)),\\
T_B&=(1+we+zUe^2+z(D-a)e^3,0).
\end{aligned}
\tag{7}
$$
原算子在完整有限代数中是
$$
\mathsf DZ=a z_0T_0+
z^{-1}(z_0T_3+z_1T_2+z_2T_1+z_3T_0)+b z_BT_B.
$$
因此
$$
d=\mathsf D1=(x,L,zM,zJ;D),\qquad \tau d=2\Phi,
$$
$$
e_0=aT_0^2+2z^{-1}T_0T_3+2z^{-1}T_1T_2+bT_B^2,\qquad
E=e_0-2\mathsf Dd-2d^2+4\Phi d.
\tag{8}
$$
P、N没有换成孤立高次系数，而用真有限乘法：
$$
P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-\Phi)Z^2]
-(\tau Z)\tau(dZ)+\Phi(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{9}
$$
\(P_j,N_j\)取真\(\Gamma^\sharp(\xi)\)的0至3阶系数，而不是\(P(T_j),N(T_j)\)。只在单点B使用真\(P(T_B),N(T_B)\)。

固定十五原标签如下；全部先形成后才作九维投影。

| 索引 | 真原来源 | 索引 | 真原来源 |
|---:|---|---:|---|
| 0 | \(P_0\) | 8 | \(E_B\) |
| 1 | \(P_1\) | 9 | \(E_2\) |
| 2 | \(N_0\) | 10 | \(E_3\) |
| 3 | \(E_0\) | 11 | \(N_2\) |
| 4 | \(P_2\) | 12 | \(N_3\) |
| 5 | \(E_1\) | 13 | \(P(T_B)\) |
| 6 | \(P_3\) | 14 | \(N(T_B)\) |
| 7 | \(N_1\) | | |

记恢复后原值为\(R_i=n_i/d_i\)，分子分母是程序实际约分保存的多项式。0至6在同七源恢复后恰为零；它们的标签及恢复前误差仍保留。

## 4. 真N1与EB的首一呈示，保全九维厚度

同原N1精确为
$$
N_1=\mathcal H w+K_2z^2-K_0z,\qquad
K_0=\frac{x(7x^2+1)}{3x-1},\quad
K_2=\frac{4g^2-5g-5}{A}.
$$
令
$$
J_3=49x^3-42x^2+28x-10,\qquad q_X=J_3/49.
$$
在(4)的整个模型中，首一关系是
$$
\boxed{
q_X=A_XR_7,\qquad
A_X=-\frac{(5-g)(3x-1)(2x-1)}{49zx},}
$$
$$
\boxed{q_W=A_WR_8,\qquad A_W=\frac z{2x-1}.}
\tag{10}
$$
\(q_W\)是完整真EB所得的w首一三次。两式均于实际运行逐项乘回；不是只在某个根上成立。

于是整个有限代数为
$$
\mathcal E=
\bigl(\mathbb Q[x]/(q_X)\bigr)[w]/(q_W),
\qquad\dim_{\mathbb Q}\mathcal E=9.
\tag{11}
$$
基固定为
$$
1,x,x^2,\quad w,xw,x^2w,\quad w^2,xw^2,x^2w^2.
$$
qX首一三次；qW首一三次，所有w根、重根及其幂零厚度全部保留。五个(5)因子与qX互素的付款已经在原模型证明中给出，源码也仅对这五个实际因子构造有限逆并回乘。没有反演任何w多项式、conjugate norm或未知头。

## 5. 唯一FIRST的完整普通返回

固定源码blob：
**cb5ba0bee679edbb4f2da0d00bd3f416d7741b97**，22137B、689行，SHA256
$$
\texttt{6d1acc7cabbb8a6e78308f286922692396eca925da1331afa871396773ffd25b}.
$$
固定输入blob：
**054e6a6c1b3a4ebae0c25b7ccec98af504ea037d**，12068B，SHA256
$$
\texttt{8c7ad814685a3a8c6daca6cd749843eb1483a4161343cfffbd39dd75b5208560}.
$$
正式登记commit **ca1a2882cd70588053615316ed0e2de6010e1bb8**。数学目标始终是(11)中十五原值生成的理想包含1；没有运行前试算、参数采样、挑域或备用目标。

实际阶段如下：

| 已返回阶段 | 累计秒数 |
|---|---:|
| 全十五真实物理来源及实际分子分母 | 0.081579115 |
| 全首一三次乘三次呈示 | 0.082455842 |
| 全135条原列及qX/qW普通余商 | 0.234772274 |
| 全135列固定扫描、rank9、目标1余量0 | 0.249278074 |
| 全十五原NUM/DEN的普通身份 | 0.255536521 |
| 整头零面ordinary unit最终返回 | 0.255698883 |

对每个原值\(R_i\)和九个固定基单项式m，程序先在原\(\mathbb Q(x)[w]\)中形成并实际乘回
$$
\boxed{
mR_i=\mathrm{NF}_{i,m}+B_{X,i,m}q_X+B_{W,i,m}q_W.}
\tag{12}
$$
这一步不是只有九坐标相等：完整qX、qW余商及原有理分母均返回。135条(12)全部完成后才扫描列。

135条列profile的实际SHA256为
$$
\texttt{dd9269c194718a675fb8cc44fcdee89ea78e4462a187e7da9d7eef56c47864cc}.
$$
固定扫描rank为9。求得目标1的非零解列恰为81至89，即索引9真E2乘全部九基；其余126列仍实际扫描并保留。

这一解先给
$$
1=\sum_i T_iR_i-B_Xq_X-B_Wq_W.
$$
按(10)只作真实标签回填
$$
T_7\longleftarrow T_7-B_XA_X,\qquad
T_8\longleftarrow T_8-B_WA_W,
$$
便实际得到
$$
\boxed{\sum_{i=0}^{14}T_iR_i=1.}
\tag{13}
$$
因此最后非零原标签为N1、EB、E2；不是仅E2的九维逆被误认成原身份。十二个零标签仍按十五原顺序保存。

## 6. 实际分母清算与原商的ordinary1

对(13)的每个实际\(R_i=n_i/d_i\)，程序约分\(T_i/d_i\)，以这些实际分母的lcm作\(D_{\rm clear}\)，然后完整乘回
$$
M_i=D_{\rm clear}T_i/d_i\in\mathbb Q[x,w],
\qquad
\boxed{\sum_{i=0}^{14}M_i n_i=D_{\rm clear}.}
\tag{14}
$$
这里没有用“gcd为1”替代模数cofactor，也没有把未知分母列为单位。

实际\(D_{\rm clear}\)仅含(5)已付因子；它是x度17、14项的纯x多项式，profile SHA256
$$
\boxed{\texttt{c1c0eec6c036a728328ea072a08edf613d06dc3c25d7738ab892a29ce3caf899}.}
\tag{15}
$$
完整普通证书SHA256为
$$
\boxed{\texttt{bd465ed4b73360c285d94a5ee5b14043f0cd07b0d21fd660d4932ebbc9379f84}.}
\tag{16}
$$

实际非零普通分子乘子profile：

| 原标签 | 度(x,w) | 项数 | SHA256 |
|---|---:|---:|---|
| N1 | (18,2) | 48 | 2e3a042d2f9946360e313de4e542f6ab924d08c7d2af4c4215b14bfd9ca50669 |
| EB | (17,2) | 35 | 1cacc3b07224efa5fcbe8d1065b26edd5a98eec4165f2d961d14d30d0e6be79a |
| E2 | (13,2) | 30 | f1e100d956d069379178b6a1232e0864e87a87e958ecdb716fe928f479fe628a |

由(3)–(5)，\(D_{\rm clear}\)在原头零商中已有普通逆；(14)遂给恢复后的ordinary1。回到恢复前还须保下列真实误差：

1. 七源恢复按原论文逐变量的有限差商回\(P_0,P_1,N_0,E_0,P_2,E_1,P_3\)；
2. z的恢复差精确为(4)，乘子分母是本面由(3)付清的\(5-g\)；
3. qX、qW已经通过(10)回真N1和EB，未遗留辅助关系；
4. \(\Gamma^\sharp\)运输的尺度全部为原\(\kappa,u,p\)的整数幂单位，mean系数乘\(\lambda^j/u^2\)，P/N系数乘\(\lambda^j/u^3\)；
5. 对有理式，逐变量差的分母仍是实际已付因子的乘积，不能把变量的幂零差忽略。

具体地，先在已付局部环中用
\[
F(t)-F(t_*)=(t-t_*)\,\frac{F(t)-F(t_*)}{t-t_*}
\]
的有限多项式差商，并对倒数用
\[
a^{-1}-b^{-1}=(b-a)/(ab).
\]
以原论文固定恢复顺序代回所有(14)乘子，得到有限普通加乘的来源身份。再清除有限实际单位分母，即为(2)。这保全部非约化厚度；没有使用“所有复点为空所以理想为1”的替代推论。

## 7. 唯一实际调用回执

| 项目 | 实际值 |
|---|---|
| Actions run / job / attempt | 46359253723 / 141650435801 / 1 |
| 数学调用 | 本固定新目标唯一FIRST |
| 开始UTC | 2026-11-30 05:23:41.328141 |
| 结束UTC | 2026-11-30 05:23:41.642829 |
| 总时间 | 0.314545198秒 |
| exit code | 0 |
| peak RSS | 39508KiB |
| stdout / stderr | 16940B / 0B |
| 固定预算 | 120秒 / 1GiB / 外135秒 |
| Python / python-flint | 3.12.14 / 0.9.0 |
| restart / 外部timeout | 均无 |

stdout SHA256：
$$
\texttt{09c94fcd92595a773fc1c1415421abd9f011928f13bea22fc51b65fbea4e6e61}.
$$
完整不可变实际metadata blob：
**2400b30e79ed29a7ac0dc005906813bc843391c0**。

执行前最后实际git pull/rebase为05:23:41.092094 UTC，取得
**96b58e407fafcb28105839980535bf9ec15906b5**；先前登记发布于05:23:32.909936 UTC成功。两README blob分别为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18和
5fbd905291dd044c88d35bd9c07ac0e586ff795a，规则无变。这些为实际pull与push回执，不是仅远端头查询。

原输出只保有界profiles，没有另外生成完整系数附件；本文不宣称存在未保存的系数文件。源码已经实际执行了(12)–(14)的完整等式返回，metadata记录其阶段、计数及散列。写作中没有复跑或重建这些系数。

## 8. 全图的直接付款及后继边界

设J为同一全单位4+1原图的已付局部理想。由(2)存在有限普通身份
$$
1=I_0+\mathcal H V,\qquad I_0\in J.
$$
故
$$
\boxed{\mathcal H\in(\mathscr R/J)^\times.}
\tag{17}
$$
后续一般4+1可合法使用真N1恢复
$$
w=\frac{z(K_0-K_2z)}{\mathcal H},\qquad
w-\frac{z(K_0-K_2z)}{\mathcal H}=\frac{N_1}{\mathcal H}
$$
并保其完整普通误差。这里不把头零面特有的z=z*、J3=0或7x−4单位移到一般图。

整个\(\mathcal H=0\)闭面已完成；一般\(\mathcal H\ne0\)的原十五来源、其它长度五分拆及原算子问题按各自新输入继续。
