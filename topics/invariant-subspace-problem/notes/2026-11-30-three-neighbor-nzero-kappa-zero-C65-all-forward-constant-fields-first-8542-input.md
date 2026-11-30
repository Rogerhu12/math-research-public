# 新 FIRST 输入：正向 C65 全 QQ 常数域、全部十六原来源与原重数普通合成

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 已有真实输入、本次新增目标及固定资源

本输入处理三邻、原 $m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0,\mu=1$ 真物理商。唯一新目标是：以已经完整成功返回的正向邻值二次模型及必要 $C_{65}(r)$ 为输入，一次分解整个 $C_{65}$，逐一处理全部完整有理常数域，保留所有原重数，并将每个实际结果回到同一十六个原来源。没有按旧 C51 的因子选择本次域。

本次源码：
2026-11-30-three-neighbor-nzero-kappa-zero-C65-all-forward-constant-fields-first-8542.py。

不可变源码 blob **90eae73f81c42e6d44aae60e6c737d973e5f2cbb**，**63401B**，SHA-256：
**4fa8165aca6b07ec13b8de4413cdf2501dfce1addf759033a5329b28ac0a31b9**。

**本源数学执行数为零。** 仅完成静态文本撰写/读取、文本哈希和 create/fetch 原字节核对；没有 import、AST、pilot、preflight、取样或符号试算。本次是 kappa 家族数学调用第 **6** 次，是本“全部 C65 常数域及原重数”目标的 **FIRST 第 1** 次。根线程登记后统一执行。

前五次真实历史：

| 家族调用 | 实际运行 | 准确范围 |
|---|---|---|
| 1 | run 46309587311 / job 141492732439，0.314631309 秒，退出 1 | 原 mean 桥断言失败；纸面漏了 $-2d^2$ 的 $+2bh^2$。数学已经开始，非 parse-only。 |
| 2 | run 46311154501 / job 141497600695，0.966849332 秒，退出 0 | 更正后的全原定义及十四逆式来源形成；固定旧 $\Psi$/Euler 的 11 阶 Sylvester 恒零，未排空。 |
| 3 | run 46312905743 / job 141503141079，1.918653804 秒，退出 0 | 全十四旧来源返回，普通 $B_{135}$ 删已付 84 度后只给必要 $C_{51}$。 |
| 4 | run 46314923019 / job 141509522345，26.848434659 秒，退出 −6，RSS 1000276 KiB | 全 QQ 分解和前三整域/原重数/累计 ordinary 返回；第四二次域仅到域内 gcd，没有普通模数/厚化/全合成，35 次域未进入。准确剩余必要 $C_{41}$；该资源尾冻结。 |
| 5 | run 46325362943 / job 141542781485，9.732148846999998 秒，退出 0，RSS 98160 KiB | 真正新的正向二次模型：全部十六原来源、十四列和三层普通原回乘完成，26 个固定 minor、57 次除法，支持指数 0；只得到新必要 $C_{65}$，kappa 尚未闭。 |

调用 5 的时间为 2026-11-29 23:49:29.893058–23:49:39.625420 UTC。stdout 134510B，stderr 0；外层因摘要仍超过 64KiB，只回 47 条记录计数和最终记录。此处不为索取其它日志、完整哈希或系数重复运行。

真实 $C_{65}$ 为 degree 65、66 项，原多项式 profile SHA-256：
0a719742d2e8df23efb1ea6910c7da377b613902f9108012f9a7bd5b079e9d81。
已付删去部分 degree 132，SHA-256：
cd25cd9c535641f21b3ac3a6b3041e96993c429f7ffcaf43d4e3190b026ad854。

调用 5 的源码 blob 为 916b597eba7c9b3b4be65001c26c761be4a31dcb，34595B，SHA-256 d24c151e0d2fcf8f99f8e4f15cc944feb2c99f6be34ce79c48dc67891d996093；完整事前输入 blob 为 833c832cfce6af0daec68dde7e3cf4769c483bed。新源自含复用这一成功定义及普通证书前缀，只为构造本次全字段的必要原输入，不另设验证门。它准确断言已成 C65 的次数与上述 profile，并保留全部旧原乘子。旧 C51、C41、旧 $N$ 逆和冻结字段不重建。

Python 3 / python-flint；无外部系数数据依赖。固定总预算：

- 内层 **120 秒**，从 flint 导入前起算，包含成功 C65 必要输入构造及全部新目标。
- RLIMIT_AS **1 GiB**。
- 外层 **135 秒**。
- 前缀结束不取消或重开计时器，不追加资源，不在数学失败后更改来源、次序或目标。
- 所有系数只留进程内。只输出各阶段的小 profile、标签结构及哈希，不保存可重算的参数文件、编码块或系数缓存。总 stdout 大小不预作保证，外层可以在原运行内部提取记录计数/最终摘要，不据此重跑。

纯来源参考包括原 Cramer 稿 b7e9e0497869996192264deee6bb729eef247880、正向首一二次及 $\ell=0$ 稿 d07557165790e228ccbe658acd27931c2c092e8e。以下第 2–5 节完整保持成功输入的原定义和普通标签。新 $T'$/Cramer 范数短稿及 $\theta$ 子面纯推均不用于增加本源支持，不改变已固定物理输入。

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

## 6. 已成功 C65 普通输入的保留与列标签共同分母

本源先在原同一总预算内自含形成 (1)–(20)，并保持调用 5 的固定生成与实际原回乘，得到其完整必要输入。记 $R_a$ 为第 4 节的十六个真有理来源，$D_{\rm src}$ 为它们全部系数的实际公分母，$N_a=D_{\rm src}R_a$。保留成功前缀的十六个多项式乘子 $O_a$，而非只保最终 C65：

$$
\boxed{\sum_{a=0}^{15}O_aN_a=K_{\rm old}C_{65}(r).}
\tag{21}
$$

这里
$$
K_{\rm old}=D_{\rm tag}D_{\rm src}\,\mathrm{Removed}_{132}
$$
就是原前缀实际返回的已付单位乘积。它不是新增假定：所有分母和逐次支持整除都在成功前缀按原乘法返回。源码核 (21) 的完整原等式、C65 的次数及固定 profile，然后保留 $O_a,N_a,K_{\rm old},C_{65}$。只释放已无用途的旧 Euclid 临时对象；这不改变原证书或本次数学目标。

为统一新域中的原列回填，再取 (20) 中所有 $\widetilde T_{ia}$ 的真实共同分母 $D_{\rm col}$，逐次按 (16) 的已付支持除尽，令
$$
A_{ia}=D_{\rm col}\widetilde T_{ia}\in\mathbb Q[r,t,\zeta],
\qquad U_{\rm col}=D_{\rm col}D_{\rm src}.
$$
此时已有完整普通身份
$$
\boxed{\sum_a A_{ia}N_a
=U_{\rm col}(\widetilde A_i+\widetilde B_i\zeta).}
\tag{22}
$$
$U_{\rm col}$ 是真实已付多项式单位。后继始终保留这个字面因子；不为了形式统一再把它、$K_{\rm old}$ 或各基证书单位膨胀成额外的 $S$ 幂。

原 mean 的真 $+2bh^2$、全部 $N/P$、同一个 $m$、完整 D 贡献、$Q_\zeta$ 原误差及 $\zeta$ 倍数均已在 (21)–(22) 中保留。本次不用原 $N$ 的逆，也不以旧十四逆式来源替代这十六正向来源。

## 7. 一次完整 QQ 分解及每个整个常数域

只对新的整个 $C_{65}$ 作一次 $\mathbb Q[r]$ 分解：
$$
C_{65}=c_{\rm fact}\prod_{\nu=1}^s f_\nu^{m_\nu},
\qquad c_{\rm fact}\in\mathbb Q^\times,
\tag{23}
$$
其中 $f_\nu$ 首一不可约，$m_\nu\ge1$ 是实际原重数。源码把完整乘积实际乘回 C65。固定次序为：先按次数，再按升幂有理系数字符串元组排序。全部因子均处理，不选根、不选复嵌入，不按旧 C51 因子匹配或删去字段。

对每个因子仅采用整个常数域
$$
K_\nu=\mathbb Q[r]/(f_\nu),
$$
以及其普通多项式环 $K_\nu[t]$ 和 $K_\nu[t,\zeta]$。常数域逆元由 $\mathbb Q[r]$ 扩展 Euclid 得到，逆元和模数项均乘回；源中有理常数按真实分子/分母进入。每域逆元缓存最多 2048 项并在下一域清空，此为同一算法的内存管理，不删原证书。

**任何域内 gcd 之前必须先形成：**

1. 全十六个 $R_a$ 每个 $\zeta$ 系数的真实分子／实际分母在 $K_\nu[t]$ 的像；保存分母是否恒零的 profile，不能先逆 $t$ 分母。
2. 全十六个共同清分母后的 $N_a$。
3. 全十四条完整两行列 $(\widetilde A_i,\widetilde B_i)$。
4. 真支持 $S$ 和原列单位 $U_{\rm col}$ 的像。

若 $\overline S=0$，该整域位于已付支持的零面。仍先完成上述全部原输入，再以真实普通关系
$$
S=f_\nu B_\nu
\tag{24}
$$
返回此面，不在域内逆任何原分母，全部十六原乘子为零。

若 $\overline S\ne0$，已付分母保证没有某个原分母整体变成零多项式；源码逐项核该断言及 $\overline U_{\rm col}\ne0$。$t$ 分母仍不进入有理函数域：后继只用清分母后的列和标签，未知 $t$ 纤维继续保留。

这一步没有反演 $\theta$、二次判别式、$T'$、任意 $t$ 首项或完整 quartic 的判别式。即使 $\theta=0$ 或某些源列变零，也仍在同一整个域中处理。

## 8. 每域固定两列生成、真实支持和开放结果

在所有原输入已成后，按唯一字典序
$$
(i,j),\qquad 0\le i<j<14
\tag{25}
$$
形成
$$
\overline\Delta_{ij}
=\overline{\widetilde A_i}\,\overline{\widetilde B_j}
-\overline{\widetilde A_j}\,\overline{\widetilde B_i}
\in K_\nu[t].
$$
零项保留原位置。非零项按这个顺序带标签 Euclid；第一次达到常数 $1$ 即停止增加 Euclid 步，否则遍历全部 91 对。全部十四列本已形成，早停不省原输入。每次商、余式、Bézout 对和累计乘回均在同一 $K_\nu[t]$ 实际核对。

设所得首一 gcd 为 $g_\nu$。

- 全部 minor 为零时，保留完整 $f_\nu^{m_\nu}$ 为未闭因子。
- $g_\nu$ 非常数时，只可逐次除它与实际 $\overline S$ 的公因子；每次除法及支持幂关系均乘回。
- 只有实际得到
  $$
  g_\nu H_\nu=\overline S^{e_\nu}
  \tag{26}
  $$
  才把域内 Bézout 乘子乘上 $H_\nu$，目标为字面 $\overline S^{e_\nu}$。
- 若仍有未付余因子，不反演、不因式分解、不换目标或选纤维。只把原 gcd 的必要关系按下一节完整返回，并保留整个 $f_\nu^{m_\nu}$ 开放。

每个非零 $K_\nu[t]$ 多项式的 leading coefficient 属常数域，Euclid 可以反演这个常数；源码将其逆元及模数式乘回。它不反演一个未知的 $t$ 多项式，也没有把未付 gcd 当成单位。

实际得到 (26) 时，记域内乘子为 $w_{ij}$，则
$$
\sum_{i<j}w_{ij}\overline\Delta_{ij}=\overline S^{e_\nu}.
\tag{27}
$$
目标、遍历顺序和停止条件在执行前已经固定，不根据未见字段结果改变。

## 9. 每个基证书必须展开返回十六原式和真实模数项

由 (22)，对每个两列 minor 的原标签为
$$
U_{\rm col}\Delta_{ij}
=\sum_a(\widetilde B_j A_{ia}-\widetilde B_i A_{ja})N_a.
\tag{28}
$$
在整个 $K_\nu[t,\zeta]$ 中按 (27) 合并：
$$
a_a=\sum_{i<j}w_{ij}
(\overline{\widetilde B_j}\,\overline A_{ia}
-\overline{\widetilde B_i}\,\overline A_{ja}).
$$
程序首先实际核
$$
\sum_a a_a\overline N_a
=\overline U_{\rm col}\,\overline S^{e_\nu}.
\tag{29}
$$
所有十六个标签、零标签以及 $\zeta$ 次数都保留；这里没有把一个完整 $A+B\zeta$ 的两个系数分别设为原零式。

将每个 $K_\nu$ 系数提升为唯一 $r$ 次数小于 $\deg f_\nu$ 的有理多项式代表，得到 $\widetilde a_a\in\mathbb Q[r,t,\zeta]$。以实际差值除以 $f_\nu$：
$$
B_\nu=
\frac{U_{\rm col}S^{e_\nu}-\sum_a\widetilde a_aN_a}{f_\nu}.
$$
源码对每个 $\zeta$ 系数作真实整除并乘回，得到普通基证书
$$
\boxed{\sum_a\widetilde a_aN_a+B_\nu f_\nu
=T_\nu,\qquad T_\nu=U_{\rm col}S^{e_\nu}.}
\tag{30}
$$

随后必须回到未共同清分母的实际原来源：
$$
\boxed{
\sum_a(D_{\rm src}\widetilde a_a)R_a+B_\nu f_\nu=T_\nu.}
\tag{31}
$$
(31) 不是名称相消：源码逐个乘子系数与原来源系数相乘，对每个实际分母精确整除，再完整加总乘回 (31)。所有多项式分母仅为已付原单位或有理常数。

$\overline S=0$ 的情形以 (24) 作基证书：$T_\nu=S$、$B_\nu=S/f_\nu$、十六个 $\widetilde a_a=0$、基单位为 $1$、支持指数为 $1$；同样没有省略全原输入。

若第 8 节有未付 gcd，取其唯一 $r$ 低次提升 $\widetilde g_\nu(r,t)$，仍完整执行 (29)–(31)，把右边换为 $U_{\rm col}\widetilde g_\nu$。这只是一条必要关系，不进入下一节的闭合累计；$f_\nu^{m_\nu}$ 完整保留开放。

**域内 gcd 为 1 不等于该域已经闭合。** 只有实际 (30)、(31)、原重数及累计合成全部返回后，才把对应因子计入已闭部分。

## 10. 原重数与全域合成：完整有限多项式 DAG

只有基证书 (30)–(31) 展开计算。原重数与全域合成采用完整有限多项式 DAG，避免没有用途的巨大乘子展开。每个叶子为确切 $\mathbb Q[r,t,\zeta]$ 多项式，内部节点仅有加法、乘法及非负整数幂；所有十六个乘子和模数项都在 DAG 中保留，绝不只保一个状态标志。

### 10.1 原重数

给定已实际验证的
$$
\sum_a\widetilde a_aN_a+Bf=T,
$$
并保原 multiplicity $m$，令
$$
G_m=\sum_{j=0}^{m-1}T^{m-1-j}(Bf)^j.
$$
有限差幂式给
$$
\boxed{
\sum_a(\widetilde a_aG_m)N_a+B^mf^m=T^m.}
\tag{32}
$$
每个 $\widetilde a_aG_m$、$B^m$、$f^m$、$T^m$ 都有确切节点。若基目标 $T=uS^e$，厚化目标就是 $u^mS^{em}$，并记录真实已付 $u$，不把 $u$ 再强制改为支持幂。

这正支付原厚度；没有把 $f^m=0$ 降成 $f=0$，没有用点集零性取代普通理想。

### 10.2 全部已闭域累计

设当前累计为
$$
\sum_a A_aN_a+B_{\rm acc}F_{\rm closed}=T_{\rm acc}
=U_{\rm acc}S^E
$$
和下一原重数证书
$$
\sum_a a'_aN_a+B'f^m=T'.
$$
固定乘积更新为
$$
A_a^{\rm new}=T'A_a+B_{\rm acc}F_{\rm closed}a'_a,\quad
B_{\rm acc}^{\rm new}=B_{\rm acc}B',
$$
$$
F_{\rm closed}^{\rm new}=F_{\rm closed}f^m,\qquad
T_{\rm acc}^{\rm new}=T_{\rm acc}T'.
\tag{33}
$$
把这两条已成普通式相乘并代入，立即给全部十六原标签的准确新等式。DAG 保前后目标节点、全部乘子节点、模数节点、原重数、字面单位及支持指数。原单位乘积是 $U_{\rm acc}=\prod u_\nu^{m_\nu}$，支持指数是相应 $e_\nu m_\nu$ 的和。

开放因子独立乘入 $C_{\rm open}$，仍保原 multiplicity。全因子最终必须核
$$
C_{65}=c_{\rm fact}F_{\rm closed}C_{\rm open}.
\tag{34}
$$

### 10.3 最后代回已成功 C65 输入及全部原分母

从 (21)、(33)、(34)，固定最终十六个分子乘子：
$$
V_a=K_{\rm old}C_{\rm open}A_a+
\frac{B_{\rm acc}}{c_{\rm fact}}O_a.
$$
因为 $c_{\rm fact}\in\mathbb Q^\times$，这是普通有理系数多项式，不反演新的参数。完整有限 DAG 给
$$
\boxed{\sum_a V_aN_a
=K_{\rm old}C_{\rm open}U_{\rm acc}S^E,}
$$
$$
\boxed{\sum_a(D_{\rm src}V_a)R_a
=K_{\rm old}C_{\rm open}U_{\rm acc}S^E.}
\tag{35}
$$
这里的旧输入只有本次正向 $C_{65}$ 的已成功普通证书，不是冻结的 C51/C41 模数或字段目标。

(35) 的基叶全部来自已展开核回的 (21)、(22)、(30)、(31)；乘积及差幂规则 (32)–(34) 自身是完整多项式恒等式。因此原分母、原标签与厚度都由有限表达式准确保留，没有用泛域 gcd 口号替代实际来源。

本源最后记录 DAG 的所有节点类型、子节点/幂次数、叶 profile 和每条明确的普通合成规则的联合哈希。系数留在进程内，不输出大 DAG 系数包。源码明确报告“不展开厚化或全局乘子”；不会把未展开的大型表达式冒称已作逐系数乘回。真正已展开核的是全部基证书；整体正确性由上述固定普通恒等式逐步支付。

## 11. 结果分类、checkpoint 及准确边界

最终唯一字面目标为
$$
\boxed{K_{\rm old}\,C_{\rm open}\,U_{\rm acc}\,S^E.}
\tag{36}
$$
除已列真实单位外不增加付款；保全部 $\theta=0$、二次重根、各未知 $t$ 头面及所有原常数域。

允许报告的准确范围：

- 若某一步必要输入、真分母或原身份断言失败，只记录实际完成阶段及错误，不报告此后的字段/模数/重数或全合成。
- 若某域全部 minor 为零，或者留下不能由已付支持除尽的 gcd，原 $f_\nu^{m_\nu}$ 全部进入 $C_{\rm open}$；允许报告其已完成的普通必要式，不报告排空。
- 每域只有完成全十六原基证书、实际分母回乘、原重数与累计合成 checkpoint，才能记相应整域闭合。
- 最后若 $C_{\rm open}$ 仍非常数，只报告新的必要纯 $r$ 覆盖及完整原重数。没有新增执行、换次序、选域或另选目标。
- 仅当所有因子已计入、(35) 的完整普通 DAG 返回且 $C_{\rm open}$ 是非零常数，才报告本 $n=0,\kappa=0$ 正向物理模型的普通单位结论。它不单独宣布一般三邻 $K_4$ 或普通 ISP 完成。

固定 checkpoint：成功前缀的完整 C65 普通输入；新列共同单位；唯一完整 QQ 分解及乘回；每域全十六实际分子/分母及全十四列；固定 lex 生成；支持整除；展开基模数/十六原回乘；原重数；累计完整 DAG；最终 (35) 与准确开放覆盖。

资源上限或断言失败时，只有已经输出的完成阶段有效。尤其域内 gcd 为 1 但尚未回出模数与厚度时，不记整域已闭；这条与旧 C51 第四域的准确历史一致。此次也不以“新的存储方法”重放旧未返尾，它从另一组已经成功返回的十六正向原来源和新 C65 出发。

**当前数学状态仍是必要 C65，kappa 尚未排空。本输入只是完整事前的新目标；其结果必须以根线程登记后的真实执行为准。**
