# R1574：原二标记的 Brauer 互反、固定生成元的半点域及同一整数 Z 的奇指数筛选

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。

**状态：已证明（同一实际 $Z$ 的全部局部项及全球奇偶必要式）。** 取 R1336、R1433、R1448、R1529、R1558 同指标四域 $B_p(G_d)=Z^p>1$ 的原分支，写 $N=\operatorname{rad}Z$，$d=19,43,67,163$、$p\equiv11\bmod12$ 充分大。令 $A=A_d,\ F=F_p,\ K=\mathbf Q(\sqrt{-d})$。取 R1572 §1 表的原 $A(\mathbf Q)=\mathbf ZU$ 自由生成元。$\ell\mid Z$ 都避 $2,3,d,p$；称 $\ell\equiv+1,-1\bmod p$ 分别为正、负。本文无需假定 $Z$ 全负，在同一式保留正位的实际连通标记。

取四个 $[2]Q=U$ 中一个。固定真模六标记给 $\varphi:A[2]\simeq F[2]$。对 $\ell\mid Z$，在同一几何位令
$$
      v_\ell=\mathrm{Fr}_\ell Q-Q\pmod{(\mathrm{Fr}_\ell-1)A[2]},\qquad
      C_\ell=\varphi^{-1}\big(\mu_2\text{ 的真实 Tate 线}\big).
$$
$\mathrm{Fr}$ 是算术 Frobenius。定义 $b_\ell\in\mathbf F_2$ 在 $v_\ell$ 的代表属于 $C_\ell$ 时为零，反之为一。本篇证明定义良好且
$$
                 \sum_{\ell\mid Z}(v_\ell(Z)\bmod2)b_\ell=0
                      \qquad\text{于 }\mathbf F_2.                    \tag{T1}
$$
公式中 $v_\ell(Z)$ 是有理素数的赋值，与上式的挠点类 $v_\ell$ 由自变量区分。负位上有
$$
 b_\ell=1\quad\Longleftrightarrow\quad [(\ell+1)/2]\bar U\ne O
       \quad\Longleftrightarrow\quad
 \mathrm{Fr}_\ell\ \text{在原四个半点上为四循环}.                     \tag{T2}
$$
因而若同一 $Z$ 的负位里满足 (T2) 且 $v_\ell(Z)$ 奇的个数为奇，必有正素因子 $\ell$，其 $v_\ell(Z)$ 为奇且 $v_\ell\notin C_\ell$。特别原全负支中满足该奇数计数的支持不可能。这不是断言所有全负支均有奇数计数。

## 1. 同一有理二覆盖的局部不变量

二挠平移与 $[-1]$ 交换，在原 $F/\{\pm1\}=\mathbf P^1$ 上给 Galois 等变同态 $i_F:F[2]\to\mathrm{PGL}_2$。对全球 $\alpha=\varphi_*\delta_{2,A}U$，以其同一 cocycle 通过 $i_F$ 扭这条投影直线，得圆锥的 Brauer 类 $\mathcal C_F(\alpha)\in\operatorname{Br}(\mathbf Q)[2]$，即 $\mathrm{GL}_2\to\mathrm{PGL}_2$ 的连接映射。若 $\alpha_w=\delta_{2,F}P_w$，取 $[2]Q_w=P_w$，则扭后商线有有理点 $\pm Q_w$：$gQ_w+(gQ_w-Q_w)=Q_w$。故当地不变量零。任意二次扭 $F^\chi$ 与 $F$ 的这张射影表示在自然识别下相同，因为改变下降的 $[-1]$ 在商线上作用恒等；该识别转移同一圆锥。没有把不同二同余曲线的一般 theta 群任意认同。

若 $\ell\mid Z$，$A$ 好且 $\ell$ 为奇，全部 $A[2]$ 与 $[2]^{-1}U$ 定义在未分歧扩张中。取有限未分歧循环扩张 $L/\mathbf Q_\ell$，次数 $f$ 足够包含这些点并分裂 $F$ 的乘法扭。把 $F$ 的真极小式用整单位分母配方为 $Y^2=f_F(X)=\prod_i(X-e_i)$。在 $i$ 标记的非零二点平移为
$$
  X\longmapsto e_i+\frac{f_F'(e_i)}{X-e_i}.
$$
可取矩阵 $\left(\begin{smallmatrix}e_i&f_F'(e_i)-e_i^2\\1&-e_i\end{smallmatrix}\right)$，行列式 $-f'_F(e_i)$；零点取恒等矩阵。若 $M$ 表示 $i_F\varphi(\mathrm{Fr}_\ell Q-Q)$，由 cocycle 条件
$$
 M\,\mathrm{Fr}(M)\cdots\mathrm{Fr}^{f-1}(M)=cI,\qquad
 c\in\mathbf Q_\ell^\times,\qquad 2v_\ell(c)=f\,v_\ell(\det M).
$$
标量固定性由循环换位等于共轭。连接类为未分歧循环代数的参数 $c$（换边取逆不影响二阶号）；其局部不变量为 $v_\ell(c)/f=v_\ell(\det M)/2\bmod\mathbf Z$。这同时处理 Frobenius 在二点上非平凡时的取标，无须把两分歧二线先认成同线。

R1336 §2 给 $v_\ell(\Delta_{F,\min})=6p\,v_\ell Z$。在几何剩余域真乘法约化的三根恰有两根碰撞，另一根与它们的差为单位；后者为光滑非零连通二点的根，见 R1448 §1。这个未歧底换仍是极小模型，且 $v_\ell(16)=0$，故两根之差的赋值恰为 $3p\,v_\ell Z$。因此 $v_\ell(f'_F(e_i))=0$ 若 $T_i\in C_\ell$，否则精确为 $3p\,v_\ell Z$。$p$ 奇，得到
$$
     \operatorname{inv}_\ell\mathcal C_F(\alpha)
               =v_\ell(Z)b_\ell/2\pmod{\mathbf Z}.                    \tag{T3}
$$
这里 $C_\ell$ 在 $F$ 端用 $\varphi$ 识别。Frobenius 保单根；在两碰撞根间只可能固定或交换。若交换，则 $(\mathrm{Fr}-1)A[2]=C_\ell$，否则该像为零。这也证明 $b_\ell$ 与半点、矩阵标量及延拓位的同步选择无关。

## 2. 所有其余位，特别是二与 d

好 $q\notin 2dN$ 的模二当地 Kummer 像为未歧子群，原两好模型相同，故当地不变量零。无穷处 $\Delta_A=-d^3<0$ 使 $A(\mathbf R)$ 连通，$\delta_{2,A}U=0$。二处原 $F,A$ 都有真好约化，二挠惯性有三阶元：原 $A$ 的二除多项式在 $\mathbf Q_2$ 的斜率分母三（R1336 §4）。普通好二曲线的 connected–étale 模二过滤会给惯性不变线，故 $F,A$ 都好超奇异。两者的有限平坦二挠和 Cartier 对偶均连通，亦即整个群概形均为 biconnected。[Raynaud, *Schémas en groupes de type $(p,\ldots,p)$*, BSMF 102 (1974), §3.3.5](https://www.numdam.org/item/10.24033/bsmf.1779.pdf) 明确在 $e=p-1$ 边界，泛纤维的最大/最小有限平坦延拓间的自然箭头在 biconnected 部分诱导同构，此部分与延拓无关。在同一已标记泛纤维上两整个模型即该部分，故指定 $\varphi$ 整延拓。由好模型 fppf Kummer 及 $H^1(\mathbf Z_2,\mathcal E)=0$（Lang 与光滑 Hensel），二处两个 Kummer 子群相同，圆锥当地有点。

在 $d$ 独立给全四域论证。两条曲线的 $2$ 进 Tate 模上惯性均是同一驯参数的四阶商（R1336 §2）；选同一个驯生成元 $\tau$。它满足 $\tau^2=-1$。将 $i$ 作用定义为各自的 $\tau$ 后，两格均为 $\mathcal O=\mathbf Z_2[i]$ 自由秩一：$\mathcal O$ 是 DVR，原格无挠、$\mathbf Z_2$ 秩二。设算术 Frobenius 提升作用为 $z\mapsto c_E\bar z$，$c_E\in\mathcal O^\times$，因为 $\mathrm{Fr}\,\tau\,\mathrm{Fr}^{-1}=\tau^d=\tau^{-1}$。其行列式是 $d$，故 $c_E\bar c_E=-d$。模二时共轭在 $\mathcal O/2$ 上为恒等，给定的 $\varphi$ 是与 $\tau$ 交换的可逆映射，故是乘某一 $\mathcal O/2$ 的单位。这迫 $c_F\equiv c_A\bmod2$。

Hilbert 90 写 $c_F/c_A=u/\bar u$。用有理 $2$ 的幂可把 $v_{1+i}(u)$ 调到零或一；后者不可能，因为 $(1+i)/(1-i)=i\ne1\bmod2$，而任何单位除其共轭模二为一。故可取 $u\in\mathcal O^\times$。若 $u$ 的模二标记恰是原 $\varphi$，乘 $u$ 给所需两格同构。若不同，$(\mathcal O/2)^\times=\{1,i\}$，以 $iu$ 替换 $u$ 正好修正标记并把 Frobenius 比值变号，即靶换成未歧二次扭。惯性和 Frobenius 生成此局部表示的像，故对 $F$ 或该扭确有提升指定 $\varphi$ 的整 $T_2$ 同构。在 $d\ne2$，当地点群的模二只来自其有理 $2$-幂挠子群（开形式子群为 pro-$d$）。其 Kummer 像可在 $T_2\otimes\mathbf Q_2/\mathbf Z_2$ 内取半点读出，因此由这个整同构运输。靶若是未歧二次扭，用 §1 的同一投影表示即可。故四个 $d$ 处均无额外符号，包括原 $U$ 约化为奇异点的 $d=19,67$。联同 (T3) 用全球 Brauer 互反，即得 (T1)。

## 3. 负位四循环、正位标签与真正固定的检验域

负 $\ell$ 在 $K$ 惰性，二挠三根的判别式平方类为 $-d$，故 Frobenius 为换位，$C_\ell$ 是其唯一固定线。$A(\mathbf F_\ell)$ 的阶为 $\ell+1$，因 CM 惰性迹零，且群循环：较小不变因子同时除 $\ell-1,\ell+1$，模二换位排除有全二挠。约化到有限域保全二挠与原半点，因此 $b_\ell=0$ 等价于 $\bar U$ 可除二，也即 $[(\ell+1)/2]\bar U=O$。一个仿射换位在线性部分为换位的四点集上，有固定点时是换位，无固定点时为四循环：其平方正是平移 $(\mathrm{Fr}+1)v_\ell$。这证 (T2)。正位 Frobenius 偶且保持 $C_\ell$，故在 $A[2]$ 上恒等；此时 $v_\ell$ 自身为确定向量而 $C_\ell$ 仍是真 Tate 线。

实际上 $H_U=\mathbf Q([2]^{-1}U)$ 的全 Galois 群为 $\operatorname{AGL}_2(\mathbf F_2)=S_4$。两半点的差生成 $A[2]$，故 $H= \mathbf Q(A[2])\subset H_U$，商像为 $S_3$。$H^1(S_3,A[2])=0$ 由正规 $C_3$ 的不变向量零及阶三可逆；$\delta_2U\ne0$ 来自原自由生成元，所以在 $G_H$ 限制非零。所得平移子群在不可约 $S_3$ 模 $A[2]$ 内非零，必满阶四，遂得宣称。$H_U$ 的唯一二次子域为 $K$。

这个位测试可直接用 R1366、R1448 的实际三标记。取固定 $i$，写 $C=\mathbf Q(e_i^A)=\mathbf Q(X(Q_i))$ 为原 $S_3$ 域的一条三次子域，其中 $e_i^A$ 是 $A$ 配方后原二根，$[\sqrt{-3}]Q_i=P$。在每个 $\ell\mid Z$，标记 $c$ 取唯一 $\bar Q_c$ 为 $p$ 挠者；R1448 §1 以归一三次式 $x^3-3x\mp2$ 的简单根证明它恰是 $F$ 的连通二标记。故在固定 $C$ 内有唯一对应的度一素位 $\mathfrak l_c$：负位三次域分解为 $1+2$，正位在三个位中选取实际这个标签。设 $\alpha_i=x_A(U)-e_i^A$。避开固定有限的分子分母位后，
$$
     (-1)^{b_\ell}=\left(\frac{\alpha_i}{\mathfrak l_c}\right),
     \qquad\prod_{\ell\mid Z}
             \left(\frac{\alpha_i}{\mathfrak l_c}\right)^{v_\ell Z}=1.         \tag{T4}
$$
固定有限素数不能对充分大素指标整除 $B_p$，见 R1336 §2。为证首式，在配方曲线上取三平方根 $r_j^2=x_A(U)-e_j^A$、$\prod r_j=-Y_A(U)$。四个偶变号给四个半点，其横坐标 $x_A(U)+\sum_{a<b}r_ar_b$；同时改变除 $r_j$ 外的两号就是平移 $T_j$，可由弦切公式或代入 §1 的平移式核对。Frobenius 固定 $c$，故其保持 $r_c$ 当且仅当半点平移量在 $\{0,T_c\}$，就是 (T4)。特别这是固定二次扩张 $C(\sqrt{\alpha_i})/C$ 的同一理想检测。R1366 §2 的精确赋值给
$$
   \big(\Psi_p(X(Q_i))/c_p\big)=
             \Big(\prod_{\ell\mid Z}\mathfrak l_c^{\,v_\ell Z}\Big)^p
               \quad\text{作为 }C\text{ 中的理想}.
$$
这里 $c_p$ 是 R1366 清 $2,3$ 的原常数，在 $d,p$ 均无剩因子；来自 $H$ 的素理想赋值在未歧好位不变。故 (T4) 的选择也与原三原像的确切除法因子逐位相合。此 Artin 条件为所有这些局部位之积，并不要求每个位都分裂。

R1404–06 中的 Selmer 群属于循环 Fermat 商的 Jacobian，底域是 $H$、标记为尖差且系数为 $p$；(T1) 用的是原固定 $A/\mathbf Q$ 自由生成元的四个半点及原 $F$ 的投影二标记。其负位检测也不能从 R1558 的二面体与两套 CM 挠点标量单独恢复。具体将其中两 CM 域的任意有限挠层、固定 $H$、R1368 的二面体半点域和 R1558 的二面体正规闭包合为 $M$，再添 $KK_0$。在 $KK_0$ 上两 CM 挠层的像阿贝尔，$H$ 的像阶三，两二面体的像都是二群；所以合成的 Galois 群嵌在有限阿贝尔群与二群的直积中，是幂零群。另一方面 $H_U\cap KK_0=K$，在该底上仍有非幂零商 $A_4$。因此 $H_U\not\subset MKK_0$，且交域在 $H$ 上只可能为 $H$，因为 $V_4$ 是不可约的 $S_3$ 平移模。对同一个在 $H$ 上为换位的旧群元素，合成群内同时有四循环与换位的延拓。这个群论核验只区分有限层所携带的读数，没有使用素因子密度，也没有由它断定哪一延拓必出现在原 $Z$。

(T1) 适用于任意各旧 $p$ 进标量；特别 $\rho=0,\tau=0$、单位调节子全零仍须满足本篇条件。负位的奇指数全部偶配、或正位原连通线给零时，约束可能自动满足。其余全负支持尚未排除。


**root 复核。** 独读 Raynaud 原 §3.3.5 的边界陈述，回读 R1336 的全部真好／乘法／四阶惯性及二处 Newton 源、R1366 的三个单独理想与固定位常数、R1448 的唯一 $p$ 挠原像与真实连通标记。纸核投影平移矩阵、未歧循环代数的 $v(c)/f$、两根碰撞的 $3p\,v_\ell Z$、二处 biconnected 延拓、四个 $d$ 处完整 $T_2$ 与至多未歧扭、负位四循环、式 (T4) 和独立半点域的群论。该式是实际支持的必要约束；未假所有负位检测为一、未强迫奇数计数，也未用 Chebotarev 替代原 EDS 的素因子来源。
