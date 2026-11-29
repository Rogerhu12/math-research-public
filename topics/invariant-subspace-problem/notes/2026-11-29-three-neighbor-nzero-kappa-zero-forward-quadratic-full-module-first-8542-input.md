# 新 FIRST 输入：kappa 零支的正向邻值首一二次模型、完整两行列阵与十六原来源普通返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

## 1. 新目标、源码、历史与唯一预算

本输入处理三邻、原 $m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0,\mu=1$ 真物理商。它采用[原非仿射 Cramer 单位](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-original-nonaffine-cramer-unit-and-parameter-source.md)和[正向邻值首一二次恢复及零常数面排除](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-original-neighbor-monic-quadratic-and-zero-constant-face-exclusion.md)，形成全部原矩、同一个 $m$ 的全部节点以及原零点二次式。

两篇纯证明的不可变来源分别为：

- Cramer 稿：blob b7e9e0497869996192264deee6bb729eef247880，11566B，SHA-256 6a3a9b0a58b9a53b698cebbbef508d5e7d20309d52e26a9a0e5bb0f9bc28e5d4。
- 首一二次与 $\ell=0$ 稿：blob d07557165790e228ccbe658acd27931c2c092e8e，10931B，SHA-256 6b5fc312f53678dc9b0e76712a875a1ab505bfff6e93cdda48ea8fb11ee2e891。

本次源码文件名：
2026-11-29-three-neighbor-nzero-kappa-zero-forward-quadratic-full-module-first-8542.py。

源码 blob 916b597eba7c9b3b4be65001c26c761be4a31dcb，34595B，SHA-256
d24c151e0d2fcf8f99f8e4f15cc944feb2c99f6be34ce79c48dc67891d996093。

**本源尚未执行，数学调用数为零。** 已完成的工作只有静态文本撰写与读取、文本哈希、Git blob 保存及取回原字节核对；没有 import、AST、pilot、数学 preflight、取样或符号试算。由根线程登记后统一执行。本源在原 kappa 家族历史中是数学调用第 5 次；它是本“正向首一二次完整模块”新目标的 FIRST 第 1 次。

前四次真实历史全部保留：

| 家族调用 | 实际运行 | 准确返回范围 |
|---|---|---|
| 1 | run 46309587311 / job 141492732439，0.314631309 秒，退出 1，RSS 40260 KiB | 原 mean 桥断言失败；正文遗漏了 $-2d^2$ 所贡献的 $+2bh^2$。数学已开始，不能记为 parse-only。 |
| 2 | run 46311154501 / job 141497600695，0.966849332 秒，退出 0，RSS 47908 KiB | 更正后的真四点、全部十四逆式来源和真 $N$ 逆已经形成；固定 $\Psi$/Euler 的旧 11 阶 Sylvester 恒零，未求伴随或投影，未排空。 |
| 3 | run 46312905743 / job 141503141079，1.918653804 秒，退出 0，RSS 52456 KiB | 全十四旧来源返回，固定带标签生成给普通 $B_{135}(r)$；去已付 84 度后，只付必要 $C_{51}(r)$。 |
| 4 | run 46314923019 / job 141509522345，26.848434659 秒，退出 −6，RSS 1000276 KiB | 全 QQ 分解已返；前三个整常数域、原重数及累计 ordinary 合成闭合。第四二次域只到原分子/分母与域内 gcd，未返 ordinary 模数、厚化或累计合成；35 次域未开始。准确剩余仅必要 $C_{41}=f_3^3f_4$。此资源尾冻结。 |

本源不读取或重建 $C_{51}$、$C_{41}$、旧五个常数域、旧模数、旧重数或旧累计合成；不通过改变存储方式重放资源尾。唯一复用的数学前缀，是同一已更正的完整原四点 $N/P$ 与 mean 定义，随后加入确实不同的正向邻值及首一二次来源。本次不形成原 $N$ 的逆。

无外部数学数据依赖。运行环境为 Python 3 与 python-flint。绝对计时器和地址空间限制在 flint 导入前启动：

- 内层总时限 120 秒，包括必要定义、全部来源、全列生成及最后回乘。
- RLIMIT_AS 固定 1 GiB。
- 外层时限固定 135 秒。
- 不重开预算，不在失败后改来源、顺序或目标继续同一次。
- 只输出阶段、次数、项数、标签零/非零结构和 SHA 小摘要；所有系数只在进程内使用，不写可重算矩阵、参数文件、编码块或数据缓存。

## 2. 原参数、真四点及基础单位

完整原恢复沿用[正确的双参数原模型](../results/R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-two-parameter-curve-and-original-node-input.md)，最终更正文 blob 820f9ce088736b574868939c02b36e4b7bb29b79。

设
$$
s=1-r,\quad R=-r^2-4t,\quad A_0=(r+t)(r^2+t),\quad
H_0=4A_0-Rs^2,\quad G_0=3A_0-Rs^2,
$$
$$
c=\frac{4G_0}{3H_0},\quad \delta=1-c=\frac{Rs^2}{3H_0},
\quad a=2-3c,\quad b=3c\delta,
$$
$$
M=\lambda+1=\frac1s,\quad \lambda=\frac r s,\quad
h=\frac{t}{cs},\quad
\omega=\frac{3c^2\delta}{R},\quad
W=\omega(1-R/3),\quad
p=(2c-1)\lambda+c/2,\quad F=1+\lambda/2.
\tag{1}
$$
$c$ 是恢复形状参数，$\delta$ 是其差；原 D 点权重为 $1$。$R$ 是 $bc/\omega$，不是其它分支的 $1-2d$。基础支持为
$$
U_0=sRH_0G_0(3-R).
\tag{2}
$$
此前完整普通 $\lambda$ 付款也支付 $r=s\lambda$；本源不在原参数定义中反演 $r$，仅把它保留于最终已付支持。

同一真实代数是
$$
K=\mathbb Q(r,t)[x]/(x^3-ax^2-bx-\omega),\qquad e=x^2-ax-b,
$$
$$
x^2=b+ax+e,\qquad xe=\omega,\qquad
e^2=-a\omega+\omega x-be.
\tag{3}
$$
原三点迹 $\tau_\triangle$ 取 $(1,x,e)$ 基的 $x$ 系数。完整四点坐标为 $(A,B,C,D)$；其乘法是前三坐标按 (3) 相乘、末坐标相乘，完整迹为第二坐标加第四坐标。

实际 Gram 与三点内部行算子为
$$
H=\begin{pmatrix}0&1&0\\1&a&0\\0&0&\omega\end{pmatrix},
$$
$$
\mathsf A=
\begin{pmatrix}
p&-ap-(a^2+b)\lambda-2\omega h&-bp-(\omega+ab)\lambda/2\\
\lambda&p+a\lambda&\omega h\\
h&ah-bp/\omega-(\omega+ab)\lambda/(2\omega)&-2p-a\lambda
\end{pmatrix}.
\tag{4}
$$
完整四点原算子 $\mathsf D$ 的左上块为 $\mathsf A$，右上列为 $(c,1,0)^{\mathsf T}$，最后一行为 $(1,a+c,0,0)$。程序按实际乘法核回 $HH^{-1}=I$ 和 $\mathsf A H^{-1}$ 的对称性。

原活动行 $\mathsf R_x$ 的前三个坐标由 $\mathsf A H^{-1}$ 的三列与 $(1,x,e)$ 配对，第四坐标为 $x+c$；D 行为 $(c,1,0,0)$。令
$$
d=\mathsf D1=(p+c,\lambda+1,h,1),\qquad F=\tau d/2.
$$
全部原节点直接按
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\bigl[\tau X^3-3(\tau X)\tau X^2+2(\tau X)^3\bigr]
\tag{5}
$$
形成。写
$$
\mathcal N=N(\mathsf R_x)=n_0+n_1x+n_2e,\qquad
\mathcal P=P(\mathsf R_x)=p_0+p_1x+p_2e.
$$
没有把六个系数视为自由变量，也没有先删 D 点。

原四条 mean 是
$$
\mathscr E=e-2\mathsf Dd-2d^2+4Fd.
$$
其中 $e_i=\tau(\mathsf R_i^2)$。程序保真 $-2d^2$，包含更正的 $+2bh^2$。唯一剩余 mean 的准确桥为
$$
J_0=-3r^3+2r^2-3r-6r^2t-10t-6t^2,
$$
$$
\boxed{\Psi=3H_0(R-r-2)+s(RJ_0-18t^2)=6H_0s\,\mathscr E_e.}
\tag{6}
$$
其它三个 mean 以及 D 的 $N/P$ 在本恢复下恒为零，仍保留其原标签。

所有有理系数的分母逐次与已付支持 gcd 除尽，并逐项准确乘回；不以名称或因式猜测代替付款。

## 3. 新的原 Cramer、同 m 及二次常数单位

原 $\mathcal N$ 的乘法矩阵为
$$
M_N=\begin{pmatrix}
n_0&bn_1+\omega n_2&\omega(n_1-an_2)\\
n_1&n_0+an_1&\omega n_2\\
n_2&n_1&n_0-bn_2
\end{pmatrix}.
$$
程序将其与实际三列 $\mathcal N(1,x,e)$ 对回，并形成第三伴随行
$$
L_0=n_1^2-n_0n_2-an_1n_2,\quad
L_1=-n_0n_1+bn_1n_2+\omega n_2^2,
$$
$$
L_2=n_0^2+an_0n_1-bn_1^2-\omega n_1n_2.
$$
核回 $LM_N=(0,0,\det M_N)$ 后，形成
$$
G_\gamma=L_0p_0+L_1p_1+L_2p_2.
\tag{7}
$$
纯证明给完整原身份
$$
\Delta_xG_\gamma+2\det(M_N)\gamma\Delta_v
=\Delta_x\sum_{j=0}^2L_j(\mathcal P-2v\mathcal N)_j,
\tag{8}
$$
全部 $\Delta_x,\Delta_v,\gamma,\det M_N$ 都是此前原单位。因此 $G_\gamma$ 及原邻值的 $e$ 系数 $\zeta$ 都是原单位。式 (8) 保原节点误差；本源不会计算 $M_N^{-1}$。

原邻值 $v=U/(2m)$ 的矩误差为 $\epsilon_j=\tau_\triangle v^j-1/2$。写 $v=v_0+v_1x+\zeta e$，则
$$
\epsilon_1=v_1-\frac12,\qquad
v_0-\frac{3c}{4}+\omega\zeta^2
=\epsilon_2-[2v_0+a(v_1+\tfrac12)]\epsilon_1.
\tag{9}
$$
所以整个厚度上只通过线性普通替换得到
$$
v=A+\frac12x+\zeta e,\qquad A=3c/4-\omega\zeta^2.
\tag{10}
$$
任意后继替换误差由有限差幂式回到 (9)，不选择根。

令原 $\mathfrak m=m^3$，$H=\mathcal N+4\mathfrak m v^2$、
$C=\mathcal P+8\mathfrak m v^3$。原同一个 $m$ 给
$$
\widehat M=-n_1/2,\qquad
\widehat M-\mathfrak m=-\tau_\triangle H/2+2\mathfrak m\epsilon_2.
\tag{11}
$$
故 $n_1=-2m^3$ 是原单位，且
$$
F_N=\mathcal N-2n_1v^2=H+4(\widehat M-\mathfrak m)v^2,
$$
$$
F_P=\mathcal P-4n_1v^3=C+8(\widehat M-\mathfrak m)v^3
\tag{12}
$$
全部是真原来源。这里没有换用另一个独立的 $m$。

第三矩和两个非零 $F_N$ 系数准确为
$$
T(\zeta)=16\omega^2\zeta^4+32c\delta\omega\zeta^3
+8a\omega\zeta^2-8\omega\zeta+c^2=-32\epsilon_3/3,
$$
$$
F_0=n_0-n_1[3c(4-c)/8+2\omega\zeta-(4-3c)\omega\zeta^2+2\omega^2\zeta^4],
$$
$$
F_2=n_2-n_1[1/2+3c\zeta-2b\zeta^2-4\omega\zeta^3].
\tag{13}
$$
由完整普通组合
$$
n_0-c\delta n_2-cn_1-n_1\omega(3-R)(\zeta-2\delta\zeta^2)
=F_0-c\delta F_2+(n_1/8)T
$$
定义
$$
\ell=\frac{n_0-c\delta n_2-cn_1}{n_1\omega(3-R)},\qquad
Q_\zeta=\zeta-2\delta\zeta^2-\ell.
\tag{14}
$$
首项 $-2\delta$ 已付，因此除以这个二次式保留完整首一二次代数，包括重根。

前置纯证明的 $\ell=0$ 整面普通返回明确保留 $K_0^2$：由 $\zeta$ 单位付 $\zeta=1/(2\delta)$，$K_0=\omega+c\delta^2$，第三矩给 $T=K_0^2/\delta^4$。原完整 $N_w=N(A,1/2,\zeta,0)$ 给
$$
64\delta^4N_w=-8c\delta^4+2\delta^2U K_0+V K_0^2.
$$
取 $B=64\delta^4N_w-VK_0^2$、$q_0=8c\delta^4$，则
$$
q_0^2=4\delta^4U^2K_0^2-B(B+2q_0).
\tag{15}
$$
故 $\ell$ 为原单位。此付款没有把 $K_0^2=0$ 换成 $K_0=0$，也没有付 $\theta=1-2\delta\ell$。

本源按顺序先核每个实际有理式的分母，再将 $n_1,G_\gamma,\ell$ 的真实分子加入支持。最终已付支持字面为
$$
\boxed{S=r\,sRH_0G_0(3-R)\,
       \operatorname{num}(n_1)\operatorname{num}(G_\gamma)
       \operatorname{num}(\ell).}
\tag{16}
$$
对 $t,r+t,r^2+t,\theta,\omega+2c\delta^2,1-4\delta\ell$、任意 $t$ 首项或行列式因子均没有新增付款。

## 4. 必须先形成的十六原来源

程序以 (10) 在实际代数 (3) 中求 $v^2,v^3$，直接核 (13) 的第三矩身份及 $(F_N)_x=0$。

原零点 $N_w$ 由完整四点 (5) 的十个真实二次系数形成：先对四个坐标基取 $N(e_i)$，再对六对取 $N(e_i+e_j)-N(e_i)-N(e_j)$，代入 $(A,1/2,\zeta,0)$。它不依赖另一个短式副本，也不丢任何 D 交叉项。

固定索引为：

| 索引 | 原来源 |
|---:|---|
| 0, 1, 2, 3 | 四个原 mean：常数、$x$、$e$、D |
| 4, 5 | 原 D 节点 $N_D,P_D$ |
| 6, 7, 8 | 正向同 $m$ 的 $F_N$ 三个系数 |
| 9, 10, 11 | 正向同 $m$ 的 $F_P$ 三个系数 |
| 12, 13, 14 | 原第一、第二、第三矩误差 |
| 15 | 原零点 $N_w$ |

记它们为 $R_0,\ldots,R_{15}\in\mathbb Q(r,t)[\zeta]$。所有十六项连同恒零项先形成，全部系数的真实分母先返回；此后才开始二次短除和生成步骤。

二次原标签准确为
$$
\boxed{
Q_\zeta=-\frac{R_6}{n_1\omega(3-R)}
+\frac{c\delta\,R_8}{n_1\omega(3-R)}
+\frac{4R_{14}}{3\omega(3-R)}.}
\tag{17}
$$
程序逐项乘回验证 (17)。因此后续除法的 $Q_\zeta$ 误差始终回到原标签，不单独添加一个未返还的方程。

## 5. 完整原列、固定次序及两个系数不能分别设零

固定七项依次是
$$
\Psi,\quad F_2,\quad (F_P)_0,\quad(F_P)_x,\quad(F_P)_e,\quad T,\quad N_w.
\tag{18}
$$
它们的原索引为 $2,8,9,10,11,14,15$，缩放依次是
$6H_0s,1,1,1,1,-32/3,1$。

每项先取自身、再取其 $\zeta$ 倍数。程序必须先完成全部十四列，随后才进入任何两列生成。对第 $i$ 列，首一短除实际给
$$
E_i=q_iQ_\zeta+(A_i+B_i\zeta),\qquad \deg_\zeta(A_i+B_i\zeta)\le1.
$$
这里仅反演 $-2\delta$。借 (17)，完整回填是
$$
A_i+B_i\zeta=\sum_{j=0}^{15}T_{ij}R_j.
\tag{19}
$$
将余式的实际分母公倍数 $d_i$ 清掉，得到多项式两行列
$$
\binom{\widetilde A_i}{\widetilde B_i}
=d_i\binom{A_i}{B_i},\qquad
\widetilde A_i+\widetilde B_i\zeta
=\sum_{j=0}^{15}\widetilde T_{ij}R_j.
\tag{20}
$$
$d_i$ 逐次按已付支持 (16) 整除乘回；$\widetilde T_{ij}=d_iT_{ij}$ 的分母也同样付款。程序在清分母前后各将全十六标签乘回。

**每一列一直是完整的 $\widetilde A_i+\widetilde B_i\zeta$。没有把 $\widetilde A_i=0$ 与 $\widetilde B_i=0$ 分别加为原关系。** 加入每项的 $\zeta$ 倍数是同一个二次代数中的真实乘法。程序不除 $\theta$，不除判别式，也不反演任何未知 $t$ 头。

## 6. 固定两列行列式与 QQ(r)[t] 带标签生成

全部十四列完成后，唯一顺序为
$$
(i,j)\quad\text{按字典序},\qquad 0\le i<j<14.
\tag{21}
$$
对每对取
$$
\Delta_{ij}=\widetilde A_i\widetilde B_j-\widetilde A_j\widetilde B_i.
$$
零行列式也保留位置及零标签。非零项按 (21) 在 $\mathbb Q(r)[t]$ 中逐项带标签 Euclid，目标为 $1$；首次达到 $1$ 后停止增加 Euclid 步。没有试探其它顺序、挑选下一对、换目标或分参数域。

每个 Euclid 商、余式和新 Bézout 对都实际乘回。若遍历全部固定对后生成元 $g$ 仍非恒数，只允许除它与 (16) 支持的公因子。每次除法及
$$
g\,H=S^E
\tag{22}
$$
均按实际多项式乘回。若有未付余因子，则停止该既定目标，只返回必要关系，不将该因子反演、分解或另选纤维。

$\mathbb Q(r)$ 内出现的所有除数最后完整收入真实纯 $r$ 公分母 $D_r$。于是已支持情形有
$$
\sum_{i<j}M_{ij}\Delta_{ij}=D_rS^E
\tag{23}
$$
的普通 $\mathbb Q[r,t]$ 返回。若存在未付模块生成元，则右边保 $D_rg$，也是准确的普通必要关系。此清分母步骤保留所有被 $\mathbb Q(r)$ 泛域临时跳过的 $r$ 纤维；只有后文实际已付部分可删。

本次不分解 $D_r$，不做常数域、重数、模数或总合成。它不调用旧 C51 目标。

## 7. 全部十六原来源与真实分母的最终普通回乘

每个两列行列式都有完整原来源
$$
\Delta_{ij}
=\sum_{a=0}^{15}
\bigl(\widetilde B_j\widetilde T_{ia}
-\widetilde B_i\widetilde T_{ja}\bigr)R_a.
\tag{24}
$$
这是两条 (20) 的直接线性组合，$\zeta$ 项精确相消，不把余式的两系数分别当原式。将 (23) 代入 (24)，程序首先核
$$
\sum_{a=0}^{15}V_aR_a=T_{\rm actual},
\tag{25}
$$
其中已支持情形 $T_{\rm actual}=D_rS^E$；未付情形保真实的 $D_rg$。

此时所有 $V_a$ 的有理分母，只来自已付款的原列标签。程序再取其实际公分母 $D_{\rm tag}$，以及所有十六原式系数的实际公分母 $D_{\rm src}$；两者均逐次验证只含已付支持。令
$$
M_a=D_{\rm tag}V_a,\qquad N_a=D_{\rm src}R_a.
$$
必须完成两次最终普通返回：
$$
\boxed{\sum_a M_aN_a=D_{\rm tag}D_{\rm src}T_{\rm actual},}
$$
$$
\boxed{\sum_a(D_{\rm src}M_a)R_a
       =D_{\rm tag}D_{\rm src}T_{\rm actual}.}
\tag{26}
$$
全部 $M_a,N_a,D_{\rm src}M_a$ 在 $\mathbb Q[r,t,\zeta]$ 中，零乘子原封保留。第二式直接回到十六原式的实际分母，不只报一个抽象域内 gcd。

(9)、(11)、(12)、(17) 与完整物理恢复的有限差幂式，将 (26) 返回最初原矩、原 $H/C$、原 mean 和原零点 $N_w$。这层回填只使用已付原参数单位与有理常数，不反演新的原分支头。

## 8. 可报告的结果及边界

源码只允许以下实返范围：

1. 若某个已付真实参数在必要定义中恒零，准确输出该参数边界，并明确没有本次 ordinary 模块返回；不将定义中断写为新计算排空。
2. 若全十四列的固定两列行列式全零，准确报全零模块目标，没有排空结论。
3. 若模块生成元有未付款部分，只有完成 (26) 后才报完整原必要关系；不再分解或换来源。
4. 若 (23) 已成立，只从 $D_r$ 删去实际与 (16) 支持共有、且逐次整除乘回的部分，得新的纯 $r$ 必要覆盖。分母零纤维留在覆盖中。
5. 仅当真实新覆盖为非零常数、且 (26) 已全部完成，才允许报告本 $n=0,\kappa=0$ 支的 ordinary 单位返回。即使如此，也不据此宣布一般三邻 $K_4$ 或普通 ISP 已完成。

主要 checkpoint 固定为：真四点 $N/P$ 与 mean；实际 Cramer 及二次常数单位；全部十六正向原来源；逐列普通返回；全部十四列完成；固定模块生成；支持整除；全部十六原式及实际分母普通回乘；最终准确范围。

资源截止或任何断言失败时，只保已实返 checkpoint。特别不能因泛域 gcd 为 $1$ 而提前写 (26) 已成；不能因原定义已成而写全列已成。本次输入不预先猜测成功、覆盖次数或所需行列式个数。

$\theta=0$、$\theta$ 与其常数项同时为零、二次判别式为零、全部尚未付款 $t$ 头零面均完整保留。$\ell$ 与 $\zeta$ 的付款只来自前置完整原证明，并未支付这些其它因子。

普通 ISP 仍未完成。本输入的新增内容是可核验的完整正向物理来源及唯一固定普通目标；实际结论以根线程登记后的这一次真实执行为准。
