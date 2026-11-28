# R150：W/b0 整个 J−Q 正阶排除及 J−Q、2u−1 的 1009 整单位

日期：2026-11-29（Asia/Taipei）  
会话：Astra-ISP-8542378f-20261127

**已证明。** 在本篇明确的当前正确 W、完整 b0 原物理图，每个1009赋值位置都有
$
\boxed{v(J-Q)=v(2u-1)=0.}
$
下面先完整给出原整性及全剩余域覆盖，再在 §8 列出唯一实际执行。所有未被已付权单位排除的整域，都返回未取商普通环的十二原式恒等式1。此结论不宣称整个W为空。

## 1. 唯一新范围与原单位

固定 $p=1009$，取当前正确 W、完整 $b_0=0$ 原物理图的任意赋值位置。本篇处理整个
$$
v(J-Q)>0.
$$
原准确权身份
$$
J-Q=-\frac{2e^2k(2e+1)}{Vbar},\qquad
u=e+1,\quad Q=ek,\quad Vbar=uk+2
$$
及已付 $e,k,Vbar$ 整单位使该边界等价于
$v(2u-1)>0$，所以 $\bar u=1/2$。

本稿引用完整已成的：

- [e、k、u 整单位](../results/R150-appendix-unit211-W-b0-entire-positive-e-ray-exclusion-and-e-k-u-integral-units.md)；
- [delta 整单位](../results/R150-appendix-unit211-W-b0-entire-delta-positive-exclusion-and-1009-integral-unit.md)；
- [Vbar 整单位](../results/R150-appendix-unit211-W-b0-entire-Vbar-positive-exclusion-and-1009-integral-unit.md)；
- [ell 整单位](../results/R150-appendix-unit211-W-b0-entire-ell-positive-exclusion-and-1009-integral-unit.md)；
- [大写 M 整单位](../results/R150-appendix-unit211-W-b0-entire-M-positive-exclusion-and-original-Gram-integrality.md)。

这些前置结论分别有原完整估值证明，不把物理非零偷换为赋值单位。此处没有借用新的全 Astar 正阶排除；本命名图上 $A_*$ 会直接为单位，也不执行任何旧输入。

写 $L=\bar\ell$，$r=L-1$。在 $\bar u=1/2$ 上的全部权式为
$$
\bar e=-\frac12,\quad k=\frac1r,\quad
Q=-\frac1{2r},\quad\delta=\frac{2L-1}{2r},
$$
$$
\ell=L=\frac{k+1}{k},\quad
m=\frac12-L,\quad
M=\frac{(2L-1)(3L-1)}{4r},\quad bc=\frac{3L-1}{8},
$$
$$
J=A_*=Q,\qquad
\kappa=\frac{uQ\ell}{A_*}=\frac L2,\qquad
T_0=P_{02}=\delta,\qquad \Phi=-1. \tag{1}
$$
这里和以下剩余公式省略权上的横线。前置结果恰支付
$$
L,\quad r,\quad 2L-1,\quad 3L-1,\quad4L-3
\quad\text{全为单位}. \tag{2}
$$
最后一项由 $Vbar=(4L-3)/(2r)$ 支付。所有剩余域都整域处理，不把 $L$ 选为一个数值点。

## 2. 原 q2/R6 排除全部 mu 极点

原参数
$$
\mu=2\lambda-3,\quad
A_2=\frac{\mu^2+4\mu+5}{2},\quad
B_3=\frac{\mu^3+6\mu^2+12\mu+7}{2}
$$
满足 $A_*T=uQ\ell\mu$。由 (1)，$A_*$ 在本图为赋值单位，$\kappa$ 的剩余为 $L/2$。保留完整原
$$
D=\ell A_2-T^2,\quad K=\ell^2B_3-3\ell A_2T+2T^3,
$$
$$
q_2=2C_*A_2+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2,\quad
R_6=MK^2-4m^2D^3.
$$
用 (1) 准确取系数剩余，得到
$$
q_2=q_{\rm sc}\widehat q,\qquad
q_{\rm sc}=\frac{Q(2L-1)}{4r}\in K^\times,
$$
$$
\widehat q=-r(2L^2-2L+1)\mu^2+4r^2\mu+2L^2-9L+5, \tag{3}
$$
$$
D=\frac L4\big((2-L)\mu^2+8\mu+10\big),\quad
K=\frac{L^2}{4}\big(r\mu^3+9\mu+14\big), \tag{4}
$$
$$
R_6=r_{\rm sc}\widehat R,\qquad
r_{\rm sc}=\frac{L^3(2L-1)}{64r}\in K^\times,
$$
$$
\widehat R=
L(3L-1)(r\mu^3+9\mu+14)^2
-r(2L-1)\big((2-L)\mu^2+8\mu+10\big)^3. \tag{5}
$$
这些是完整同一个 $\mu$ 的必要式；源码实际逐项返回两个尺度等式，不只比较零点。

若 $v(\mu)<0$，$q_2$ 的二次头迫
$$
A(L):=2L^2-2L+1=0.
$$
但完整 $R_6$ 的六次头在该关系下准确为
$$
[\mu^6]R_6\equiv\frac{L^3(2-L)(4-3L)}{64}\pmod{A}. \tag{6}
$$
这是单位：$A(0)=1,A(2)=5,A(4/3)=17/9$ 均在特征 1009 非零。于是 $R_6$ 具有唯一最低项，矛盾。故
$$
v(\mu),v(\lambda),v(T),v(D),v(K)\ge0. \tag{7}
$$
没有反演 $A(L)$，也没有删去其完整零域；它只用于极点反证。有限 $\mu$ 下的所有 q/R 头降次仍保持原容量。

## 3. 真 E1 支付 f 整，全部 Gram 和谱可合法取剩余

选择整个二次代数 $\rho^2=\delta$，两根都保留：
$$
p=1+\rho,\quad q=1-\rho,\quad
b=\frac{L+m/\rho}{2},\quad c=\frac{L-m/\rho}{2},\quad a=1-L.
$$
$b,c,\rho,p-q$ 都是已付单位；实际运算采用
$b^{-1}=c/bc$、$c^{-1}=b/bc$、$\rho^{-1}=\rho/\delta$，不做任何新权 norm 反演。

原完整仿射恢复为
$$
G=\lambda P_{02}-(1-u)T_0,\quad
P_f=T_0(J-Q),\quad
P_c=QP_{02}(\ell+T)-GT_0,
$$
$$
t=-\frac{P_ff+P_c}{bcQ\Phi},\quad
V=\frac{Jf+bcQt-G}{Q},\quad
W_1=2uf+T_0/2,
$$
$$
X=\frac{W_1-qV}{b(p-q)},\quad
Y=\frac{pV-W_1}{c(p-q)},\quad
A_1=2f-2V+2bct,
$$
$$
r_B=X-ap-ct,\qquad r_C=Y-aq-bt. \tag{8}
$$
真原 N0 的来源在此明确为
$$
\mathcal N(R_0)=
2\big((1-u)T_0+Jf-QV+bcQt\big).
$$
故 (8) 的 $G$ 必须使用 $1-u$；这里 $u=1/2$，不能改成 $1-\ell$。该恒等式由真 Gram 的 $\tau(dR_0^2)=2W_1-QV$、$\tau(R_0\mathcal KR_0)=2bcQt$ 直接推出，源码返回完整 N0 后才继续。旧 d237/17295 是尚未执行的入口草稿，本版本在首次派发前纠正它，绝不记作运行失败。

全部仿射系数整；其中 $P_f$ 可以为正阶，不反演它。在剩余图准确有
$$
t_f=0,\quad V_f=1,\quad
X_f=(2b)^{-1},\quad Y_f=(2c)^{-1},\quad (d_1)_f=1.
$$
原行
$$
R_0=(0,0,p,q),\ R_1=(0,A_1,r_B,r_C),\
R_B=(p,r_B,0,t),\ R_C=(q,r_C,t,0)
$$
使用真实 dual 乘法和迹
$$
(vz)_1=v_0z_1+v_1z_0,\qquad
\tau(v)=(1-L)v_0+v_1+bv_B+cv_C.
$$
令 $d=\mathcal K\mathbf1$、$(\mathcal Kv)_j=\tau(R_jv)$、$F_2=2f$。真 $E_1$ 用
$2\tau(R_0R_1)$ 和 $(d^2)_1=2d_0d_1$，不是错误的 $d_1^2$。
因 $[(\mathcal Kd)_1]_{f^2}=L/(4bc)$，得到
$$
\boxed{[f^2]E_1=4-\frac{L}{2bc}
 =\frac{4(2L-1)}{3L-1}\in K^\times.} \tag{9}
$$
它使实际原 $f$ 整，继而 (8) 的完整 Gram 坐标整。这里先证明系数整和单位头，再取原点剩余；没有先把原 $P_f$ 精确施为零以漏掉潜在的 $f$ 极点。

采用同一点的原谱
$$
h_B=1+\frac{T-m\sigma}{L}+\rho\sigma,\quad
h_C=1+\frac{T-m\sigma}{L}-\rho\sigma,\quad
w=\lambda-1-T.
$$
完整二矩给 $M\sigma^2=D$，故 $\sigma$ 整；所有 $\sigma$ 根都保留，不反演 $D$。

## 4. 新固定八阶投影及完整常数域

源码固定容量 $(2,6)$，以八个原行
$$
\widehat q,\mu\widehat q,\ldots,\mu^5\widehat q,\quad
\widehat R,\mu\widehat R
$$
对 $1,\mu,\ldots,\mu^7$ 构造方阵 $S(L)$。新纯权定义 $F(L)=\det S(L)$，且逐八坐标返回
$$
F=\sum_{j=0}^{5}a_j\mu^j\widehat q
     +(b_0+b_1\mu)\widehat R. \tag{10}
$$
每个 Bareiss 短除均逐多项式回乘；所有临时主元零纤维由最终完整多项式恒等式保留。行容量不随任何 $L$ 的最高系数退化改变。

$\widehat q$ 的 L 次数至多 3，$\widehat R$ 至多 5，所以
$$
\deg_LF\le6\cdot3+2\cdot5=28.
$$
若实际 $F=0$，本门保留整个图，不宣有限。若为非零常数，(10) 本身给原 q/R 单位组合及相应点排除。否则完整 Fp 因式分解及每个重数逐项乘回，只有整个不可约因子迫 (2) 中某一已付权单位为零时删除。

每个其余因子 $\phi$ 都取完整
$$
K_\phi=\mathbb F_{1009}[L]/(\phi).
$$
所有系数逆均在整域中准确乘回；不挑一个复根、一个有限域根，不把模因子当 QQ 因子。对真实专门化的两原 $\mu$ 多项式作全部 Bézout：
$$
g=b_q\widehat q+b_R\widehat R,\qquad g\text{ 首一}.
$$
$\widehat q$ 的一次头 $4r^2$ 始终为单位，故它不成为整式零，$\deg_\mu g\le2$。所有 $\mu$ 重数与降头保留。

## 5. R6 到原两矩的完整运输，不以模幂零升级

在每个 $K_\phi$ 中先计算完整原
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-A_2,\quad
E_3=b(h_B-1)^3+c(h_C-1)^3-B_3.
$$
它们是原矩的中心化组合，不要求额外目标。设
$$
H_+=K+2mD\sigma.
$$
因为本输入以原 $\sigma=v_1$ 作参数，正号必须保留。准确有
$$
LE_2=M\sigma^2-D,\qquad
H_+=L(3T-2m\sigma)E_2-L^2E_3,
$$
$$
R_6=MH_+(K-2mD\sigma)+4m^2D^2LE_2. \tag{11}
$$
源码将 (11) 在普通 $K_\phi[\mu,f,\sigma]$ 全部乘回。因此 $g$ 有准确的原 $q_2,E_2,E_3$ 来源；不是由 $R_6$ 的模幂零偷付 $K$ 或 $D$ 的原理想归属。

完整原值定义为
$$
\mathcal N(v)=2\tau(dv^2)-F_2\tau(v^2)
 -4\tau(v)\tau(dv)+2F_2\tau(v)^2+\tau(v\mathcal Kv),
$$
$$
\mathcal P(v)=\tau((v-\tau(v)\mathbf1)^3).
$$
源码在整个 $\rho^2=\delta$ 代数先返回原 E0、N0、P1、F2 和所有恢复式，再构造完整 E1/EB/EC、N1、NB/NC、PB/PC、NV。两个 singleton 标签同时保留，直接检查共轭一致性；真实 invariant 行的 rho 奇部必须为零。

写 $E_B=E_{Be}+\rho E_{Bo}$ 等，则 $E_C=E_{Be}-\rho E_{Bo}$；因 $2,\rho$ 是单位，两原行同时零等价于偶奇两行同时零。实际十二源为
$$
q_2,E_2,E_3,E_1,E_{Be},E_{Bo},N_1,
 N_{Be},N_{Bo},P_{Be},P_{Bo},NV. \tag{12}
$$
这里 NB/PB 两原误差使用同一个 $h_B,h_C$，不是几个独立 norm 零的拼接。

## 6. 原三角有限环境及实际单位目标

若 $g=1$，先通过 (10)–(11) 合回普通十二源，实际返回 1 后才关闭该整域。否则令 $d=\deg g$，使用
$$
q_f=\frac{E_1}{4(2L-1)/(3L-1)},\quad
q_\sigma=\sigma^2-D/M=\frac LM E_2,\quad g(\mu).
$$
$q_f$ 对 f 首一二次、不含 sigma；$q_\sigma$ 对 sigma 首一二次、不含 f；g 只含 mu。真实环境以
$$
L^j\mu^i f^a\sigma^b,\qquad
0\le j<\deg\phi,\ 0\le i<d,\ 0\le a,b<2
$$
为自由基，维数 $N=4d\deg\phi\le224$。自由性只用于此显示首一环境，原条件商不假定自由。全部 mu、f、sigma 重数保留。

十二源按冻结顺序乘每个基，做 f→sigma→mu 三个首一短除；每步完整原 tag 与普通多项式回乘。Gaussian 只组合这些实际原列。唯一目标是 $1$；一旦 target 已在实际原列张成空间中，便合并终端全部十二乘子，在未取商的普通环中准确返回
$$
\boxed{\sum_{i=1}^{12}\Omega_iF_i=1
          \quad\text{于 }K_\phi[\mu,f,\sigma].} \tag{13}
$$
若未找到 1，必须完整遍历全部 $12N$ 列，保留该整个因子。若已找到，允许停止增加后续列，因为 (13) 本身是充分的原单位证据；回执须准确报告实际构造列数，不冒称已执行所有后续列。

只有每个整域都已由原单位或 (13) 排除后，才关闭整个命名的 $v(J-Q)>0$ 边界。它是原赋值剩余点的全覆盖，不是有限域好点向 QQ 泛型的提升；完整 U/L 投影幂次只作覆盖记录，不给 scheme 长度。所有 $D=0,\lambda=0,t=0$ 剩余图都保留，实际只试单位目标，不用几何正幂替代。

## 7. 唯一实际源、预算和首次前的定义更正

唯一新自含源：
2026-11-29-unit211-W-b0-internal-J-minus-Q-positive-complete-original-residue-fields-8542.py。

源 21832 字节，SHA-256
7bae160949afe868828f57abb4142e2492986602ae82dcf84ca4c4ab4a771a3b。

固定首次 120 秒 / 1 GiB，外层实际 135 秒，零源码执行依赖。标准 Python 精确算术与 python-flint 0.9.0 的完整有限域因式分解；只新 q/R 固定八阶投影和当前 J−Q 剩余图的原有限模型。未执行旧 Q=2、k=-2、Phi、N5 投影或其他冻结门。




## 8. 唯一实际全域结果

唯一 run46187611373 / job141110953446 的原投影非零，实际次数22（输入容量上界28）。其固定 canonical 定义为21项、86字节，SHA-256：
b7a99f43e981a872164da5d66abf5d526f4cdf4e665b227e8dd2754147164aa1。
八个伴随坐标、868个 Bareiss 除法乘回及完整 Fp 因子乘积均已返回。

完整七个因子及全部域的实际处理如下：

| 因子编号 | 不可约次数 | 投影重数 | 全域处理 |
|---|---:|---:|---|
| 0 | 1 | 2 | 整域迫 ell=0，与已付 ell 单位矛盾 |
| 1 | 1 | 1 | 四维原模型完整返回1 |
| 2 | 1 | 2 | 整域迫 M=0，与已付 M 单位矛盾 |
| 3 | 1 | 2 | 整域迫 delta=0，与已付 delta 单位矛盾 |
| 4 | 1 | 1 | 四维原模型完整返回1 |
| 5 | 1 | 2 | 整域迫 r=1/k=0，与已付 k 单位矛盾 |
| 6 | 12 | 1 | 整个十二次域的四十八维原模型返回1 |

三个未排域的实际 q/R 同 mu gcd 均为首一次数1，分别返回完整 Bézout。随后三首一关系和真正原 rho 二次代数中的所有十二个原条件均已构造。实际模型：

| 因子 | 常数域次数 | mu gcd次数 | 环境维数 | 实际构造原列 | 如需遍历的列上限 | rank | 最终目标 |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 4 | 19 | 48 | 4 | 1 |
| 4 | 1 | 1 | 4 | 19 | 48 | 4 | 1 |
| 6 | 12 | 1 | 48 | 228 | 576 | 48 | 1 |

每次只在原单位目标已经进入实际列空间、并完成普通原乘子回乘之后停止增加后续列。因此实际列数合计266，不能写成已经遍历全部672列。全部十二个原条件的定义仍在每一域中完整返回。

三个终端结果都实际满足
$$
\sum_{i=1}^{12}\Omega_iF_i=1
\quad\text{于未取商普通环 }K_\phi[\mu,f,\sigma].
$$
最终非零乘子准确只落在 q2、E2、E3、真E1、EB偶部；其余七个乘子为零。所有 $\mu,f,\sigma$ 原重数和整个 rho 二次代数同时保留，未挑一个代数根或只检查一个嵌入。

所以实际 closedFields=[1,4,6]、paidAbsentFields=[0,2,3,5]、retainedFields=[]，七因子覆盖完整。任意假设原 $v(J-Q)>0$ 点已由 §2–3 付清所有坐标整性，剩余必须落在这些整域之一；上述恒等式在每个剩余嵌入都有效，故均矛盾。

J−Q 本来由整权定义为整，正阶全图不可能，所以 $v(J-Q)=0$。再由 §1 的准确恒等式
$$
J-Q=-\frac{2e^2k}{Vbar}(2u-1),
$$
外面系数为单位，得到 $v(2u-1)=0$。这不是有限域一个好点向特征零泛型的推断，而是全部原1009位置的完整剩余覆盖。

## 9. 实际运行与来源记录

[源码](../notes/2026-11-29-unit211-W-b0-internal-J-minus-Q-positive-complete-original-residue-fields-8542.py)；
[首次正确输入](../notes/2026-11-29-unit211-W-b0-internal-J-minus-Q-positive-complete-original-residue-fields-8542-input.md)；
[小回执](../notes/2026-11-29-unit211-W-b0-internal-J-minus-Q-positive-complete-original-residue-fields-receipt-8542.json)；
[唯一run/job](https://github.com/Rogerhu12/math-research-public/actions/runs/46187611373/job/141110953446)。

源 blob878345fdca42e7f741de82ae24d7da7c17673bc0，21832字节；
SHA-256 7bae160949afe868828f57abb4142e2492986602ae82dcf84ca4c4ab4a771a3b。
输入 blob5a94dfb0e1b80d25685577543881f09027faf593，10680字节；
SHA-256 e47928ea46ee8f10f6725ed9ea873dd888b2564d1c9eba5a06255ec0375e7e09。

实际 driver 为5.027196387000004秒、41508KiB峰值RSS、source退出0；
数学最后完整 stage 为4.954594665000002秒。
16条数学记录重组 stdout25443字节，SHA-256：
7a0ed5f1f84896a87d3a00fe0d5d58a7a5810de6354d4156020397e4158c3a2a。
root已逐条读取全部16记录，并重组核同字节数和SHA。

除上述投影坐标/因子乘积外，最后统计为63个原定义返回、9个原首一关系、
266个原列/短除、56个Gaussian坐标、3个最终普通原身份、
147个完整常数域逆、12个mu Bézout、9个mu除法。
这些是实际完成项，不用外层workflow绿色替代内层原返回。

source与实际pull后commit均为bc09752c574ff9e0bfa7717f53e79fec9b120051；
实际pull时刻2026-11-28T20:40:31.370637+00:00。
两README blob为99c5ad8d06e939e6cfbbab1afdeffa5463f15f18及5fbd905291dd044c88d35bd9c07ac0e586ff795a，规则无变。

首次前草稿d237/17295误将 G 的1−u写为1−ell，已经按 §3 显示的真原N0身份修正；该草稿从未执行，不能记成一次数学失败或将它的字节与本次源混用。唯一运行使用正确8783源，保留并实际通过全部N0/P1原断言。预算未提高，旧Q2/k−2及其他门没有重播。

只保存定义、源、run、SHA和小profile；不保存系数或可重算缓存。一般mu极点、其他原纤维及普通Hilbert ISP按各自完整范围继续。
