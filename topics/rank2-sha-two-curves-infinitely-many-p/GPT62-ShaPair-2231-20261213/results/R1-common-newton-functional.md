# R1 — 全部周期 Coleman 测试的 Newton 整性与同一个增广邻域泛函

2026-12-13。已证明的是下述局部解析定理，不是 G1/G2。接续 91c4eaf2 的真实 Kronecker 矩整性。这一步把只在实际旧 torsion 点上逐点得到的 Newton 估值，传给**全部整的周期测试函数**，继而构造一个共同的有限厚化上的原泛函，而非为每个临界权重新选局部线。全局算术比较仍须单独付清。

## 1. 结论

取原 $E:y^2=x^3-Dx$，$D=137^2,219^2$，良好惰性素数 $p\ge11$，$K_p=\mathbf Q_p(i)$，$\mathcal O$ 为其整数环，$\breve{\mathcal O}$ 为最大未分歧扩张之完备整数环。取前会的参数 $x=w^{-2}$。以 $\mathcal T$ 表示 formal group 上 $[-p]$ 的正规化迹（迹除以 $-p$）。令 $M$ 为 $\breve{\mathcal O}[[w]]$ 中存在正整数 $r$ 使 $\mathcal T^rG=G$ 的子模，$M_0=M\cap\mathcal O[[w]]$。设 $R_j(Q)$ 是 91c4eaf2 R1 §1 的实际 Kronecker 矩，$Q$ 非零素于 $p$ 阶挠点。

存在整线性泛函 $\ell_j:M\to\breve{\mathcal O}$（$j\ge0$），与 Jaswal 2612.00903v1 Lemma 6.3 的具体极限构造相同。令
$$
\mathcal B_l(G)=\frac1{l!}\sum_{j=0}^l(-1)^{l-j}\binom lj\ell_j(G),\quad
a=\frac{p-4}{p-1},\quad b=\frac{p+3}{p^2-1}.
$$
则对**每个** $G\in M$：
$$
v_p(\mathcal B_l(G))\ge l\ (l\le p-2),\qquad
v_p(\mathcal B_l(G))\ge al-b\ (l\ge0),\qquad
v_p(\mathcal B_l(G))\ge p-2\ (l\ge p-1).                 \tag{1}
$$
$\mathcal B_l$ 将 $M_0$ 映入 $\mathcal O$。因此
$$
L(J,G)=\sum_{l\ge0}\mathcal B_l(G)(J)_l                     \tag{2}
$$
在每个 $|J|_p\le p^s$（$0\le s<a$）解析，对非负整数 $j$ 等于 $\ell_j(G)$。且
$$
L(0,G)=G(0),\qquad L(J,G\circ[u])=(u^p/\bar u)^J L(J,G)
\quad(u\in\mathcal O^\times).                              \tag{3}
$$

更强的 native 共同厚化：$1\le H\le p-2$ 时令 $B_H=\mathcal O[X]/(p,X)^H$，$\breve B_H$ 类似。存在同一个整线性泛函
$$
\mathscr L_H:M\longrightarrow\breve B_H,\qquad
\mathscr L_H(G)=\sum_{l=0}^{H-1}\frac{\mathcal B_l(G)}{p^l}
                   \prod_{t=0}^{l-1}(X-pt).              \tag{4}
$$
它在 $X=0$ 给原常数项（模 $p^H$），在 $X=pj$ 给所有真实 $\ell_j(G)$（模 $p^H$），并满足
$$
\mathscr L_H(G\circ[u])=
 \exp\left(X\frac{\log(u^p/\bar u)}p\right)\mathscr L_H(G)
\quad\text{于 }\breve B_H.                                  \tag{5}
$$
指数在此为有限和，$M_0$ 的值在 $B_H$。特别地，这个有限邻域同时保留全部野权的同一原局部测试，不靠为每个 $j$ 分别选一个 lift。

## 2. 已有逐点输入

使用 [91c4eaf2 R1 §§1–3](../../GPT62-ShaPair-91c4eaf2-20261213/results/R1-anisotropic-kronecker-newton.md) 的逐点证明，而非只使用最后的加权和。该稿的 $B_l(Q)$ 是全部素于 $p$ 阶非零 $Q$ 上的同一个有限差分
$$
B_l(Q)=\frac{1}{l!}\sum_{j=0}^{l}(-1)^{l-j}\binom ljR_j(Q).
$$
该稿证明 $B_l(Q)$ 的三个下界恰为 (1)，且 $R_j(Q)$ 整。这里保留每个 $Q$；不能用某个加权旧扭点和的估值代替全部 $Q$ 的统一估值。该稿对 Hecke 角色已修正为共轭特征。本节以下把局部估值从扭点移到整个周期模；不假设无限多个 $p$ 上任何原矩非零。

## 3. 具体迹及有限 jet 检测

写 $Z_Q(w)$ 为 $E_1^*(z_Q+z)$ 关于 $z\mapsto iz$ 的四单位平均。$E_1^*(z)=\zeta(z)-\pi\bar z/\Omega^2$，这里 $D>0$，周期格 $\Omega\mathbf Z[i]$。Weierstrass 加法公式及 $\wp(z)=w^{-2}$ 给
$$
Z_Q(w)=E_1^*(z_Q)-\sum_{m\ge1}x(Q)^{2m-1}y(Q)w^{4m}.
$$
例如将加法公式中的 $y(z)$ 项对 $z,-z$ 消去，再对 $z,iz$ 平均，剩 $y(Q)x(Q)/(x(Q)^2-w^{-4})$，展开即得。$E_1^*(z_Q)=R_0(Q)$ 整由上节；$x(Q),y(Q)$ 整因 $Q$ 不约化到原点。故 $Z_Q\in\breve{\mathcal O}[[w^4]]$。

对 $0\ne\alpha\in\mathbf Z[i]$，有分布恒等式
$$
\sum_{t\in E[\alpha]}E_1^*(z+z_t)=\alpha E_1^*(\alpha z).
$$
两边反全纯导数相同（$N(\alpha)=\alpha\bar\alpha$），极点及留数相同；差为椭圆全纯函数故常数，奇性迫其为零。因而
$$
\mathcal T Z_Q=Z_{[-p]Q},\qquad
Z_Q\circ[\alpha]=\alpha^{-1}\sum_{[\alpha]Q'=Q}Z_{Q'}
\quad(p\nmid N(\alpha)).
$$
第一式用形式 $p$-挠点求迹与上述分布恒等式，第二式用素于 $p$ 的分布。它们是实际椭圆函数及常数项恒等式，在选定未分歧实现上保真。故 $Z_Q$ 周期。

令 $q_0=p^2$。在约化上 $[-p]$ 为二次 Frobenius（$a_p=0$，Frobenius 的二次特征方程），故 $[-p](w)\equiv w^{q_0}\pmod p$。Weierstrass division 使 $\breve{\mathcal O}[[w]]$ 成为 $\breve{\mathcal O}[[[-p](w)]]$ 上秩 $q_0$ 自由模；其模 $p$ 域迹是纯不可分扩张的零迹，故正规化迹 $\mathcal T$ 整。它与 $[u]$ 复合交换（$[u]$ 置换核），保留四个 $[i]$ 本征空间。由 $w^{q_0}=[-p](w)-ph(w)$ 和迹的投影公式，展开 $w^{q_0 A}$ 得
$$
\mathcal T(w^{q_0 A}\breve{\mathcal O}[[w]])
 \subset p^v\breve{\mathcal O}[[w]]
       +w^{\max(0,A-v+1)}\breve{\mathcal O}[[w]]\quad(v\ge1).
$$
所以对每个固定 $v$，迹及其任何固定次迭代都保持模 $p^v$ 的有限 jet 连续性。

以下检测引理是关键：一个从 $\breve{\mathcal O}[[w^4]]$ 到 $\breve{\mathcal O}/p^v$ 的整线性泛函，若杀足够高的 $w$ 次数、常数 1、全部 $Z_Q$，则为零。否则乘一个最高允许的 $p$ 幂，得一个非零模 $p$ 有限 jet 泛函。设其在 $w^{4m}$ 的值为 $\mu_m$，则约化函数 $\sum_{m\ge1}\mu_m x^{2m-1}y$ 在所有非零约化点为零。超奇异椭圆曲线的几何点均为素于 $p$ 阶挠点，且每个这样的点有唯一素于 $p$ 阶提升。故该有限和在整个仿射曲线为零，约化坐标环中不同 $x^{2m-1}y$ 线性独立，所有 $\mu_m=0$，与非零矛盾。对全部 $\breve{\mathcal O}[[w]]$ 使用该引理时还须杀其它三个本征空间，下文的泛函皆如此。

## 4. 具体极限构造与统一估值

为不把未审论文的算术定理当黑盒，直接重建局部逼近。固定 $j$，有多项式 $P_j(x,y,Z)\in\mathbf Q(i)[x,y,Z]$ 使
$$
R_j(Q)=P_j(x(Q),y(Q),E_1^*(z_Q)).
$$
理由：在 Kronecker 核的指数中，$z_2$ 的一次系数为 $E_1^*(z_Q)$；其正阶 $z_1$ 导数及 $z_2$ 的高阶系数是 $\zeta$ 的正阶导数，即 $\wp,\wp'$ 及其微分多项式。$\sigma(z_2)/z_2$ 的 Taylor 系数由 Weierstrass 方程有理确定。抽取固定双指数只涉及有限项；$p/u$ 为有理数。令 $p^{c_j}$ 清掉多项式的 $p$ 分母，$c_j\ge0$。$j=0$ 时 $P_0=Z$。

置 $m_k=(-p)^k$ 和 $\rho_k(z)=E_1^*(m_kz)-m_k E_1^*(z)=\zeta(m_kz)-m_k\zeta(z)$。这是定义在 $K$ 上的椭圆有理函数（也可逐次用 $\zeta$ 加法公式），极点只在 $E[p^k]$。将 $P_j$ 的三个变量分别换成 $x\circ[m_k],y\circ[m_k],\rho_k$，所得函数 $F_{j,k}$ 投影为 $[i]$ 本征值 $-i$ 的函数
$$
\varphi_{j,k}=\frac14\sum_{e=0}^3i^e F_{j,k}\circ[i^e].
$$
设 $\widehat A$ 是 $\mathcal O[x,y]/(y^2-x^3+Dx)$ 的 $p$ 进完备。极点只在 $p$ 幂挠点，非零这些点的 $x$ 有负赋值（约化到原点）。故清极多项式 $H=\prod_{T\ne O,\,[p^k]T=O}(x-x(T))$ 除常数 $H(0)$ 后在 $1+p\mathcal O[x]$，为完备环的单位；从而 $\varphi_{j,k}\in\widehat A[1/p]$。这里乘积重复的 $x$ 根不妨碍清极，可取足够高幂。

对所有实际 $Q$，$\rho_k(Q)$ 与 $E_1^*(m_kz_Q)$ 相差 $-m_k E_1^*(z_Q)$，即 $p^k$ 倍整数；另外两个输入整。由多项式的分母控制和 $R_j([i]Q)=-iR_j(Q)$（前会的核变换），得
$$
\varphi_{j,k}(Q)\equiv R_j([m_k]Q)\pmod{p^{k-c_j}}.       \tag{6}
$$
$k\ge c_j$ 时每个值都整，故 $\varphi_{j,k}\in\widehat A$：若不整，乘最小正 $p$ 幂后约化得到一个非零仿射函数，却在全部几何点消失，矛盾。其本征性给唯一展开 $\sum_{m\ge1}d_m x^{2m-1}y$，其中 $d_m\in\mathcal O$ 趋于零。

对 $G=\sum a_n w^n$ 设 $\ell_{j,k}(G)=-\sum_{m\ge1}d_m a_{4m}$。和收敛，泛函整，杀常数及其它三个本征空间，模任意 $p^v$ 仅依有限 jet。且 $\ell_{j,k}(Z_Q)=\varphi_{j,k}(Q)$。由 (6) 和迹恒等式，$\ell_{j,k+1}-\ell_{j,k}\mathcal T$ 模 $p^{k-c_j}$ 在全部 $Z_Q$ 与 1 上为零。它具有有限 jet 连续性，故 §3 检测引理给在整个形式级数模上为零。若 $G$ 有周期 $r$，则沿 $r\mid k$、$k\to\infty$ 取极限 $\ell_j(G)=\lim_k\ell_{j,k}(G)$，每次步长 $r$ 的误差至少 $k-c_j$；换周期取公倍数，极限不变。这样得到论文 Lemma 6.3 的实际泛函，并有 $\ell_j(Z_Q)=R_j(Q)$。它把 $M_0$ 映到 $\mathcal O$。

现在固定 $l$ 和任意一个整数下界 $b_l\ge0$，只要 §2 已证明所有 $B_l(Q)$ 有 $v_p\ge b_l$。取共同 $k\ge \max_{0\le j\le l}c_j+v_p(l!)+b_l$。整泛函
$$
U_{l,k}=\sum_{j=0}^{l}(-1)^{l-j}\binom lj\ell_{j,k}
$$
杀 1 与其它本征空间，且模 $p^{v_p(l!)+b_l}$ 仅依有限 jet。由 (6)，它在 $Z_Q$ 上与 $l!B_l([m_k]Q)$ 同余，故在每个 $Z_Q$ 上模该幂为零。检测引理给
$$
U_{l,k}(\breve{\mathcal O}[[w]])\subset p^{v_p(l!)+b_l}\breve{\mathcal O}.
$$
对任意周期 $G$ 沿周期公倍数取极限并除以 $l!$，即 $\mathcal B_l(G)\in p^{b_l}\breve{\mathcal O}$。取 §2 的三个下界（非整数用向上取整），得全部 (1)。注意不必先在整个 $w$ 模中用拓扑稠密性替换周期模；此处是对有界精度的真实近似泛函逐次检测，严格支付 $l!$。

## 5. 权空间身份与共同有限厚化

$R_j(Q)$ 的格点绝对收敛式（$j\ge1$，$j=0$ 用分布式）给
$$
\sum_{[\alpha]Q'=Q}R_j(Q')=\alpha^{pj+1}\bar\alpha^{-j}R_j(Q)
\quad(p\nmid N(\alpha)).
$$
因此利用 §3 的 $Z_Q$ 分布式及 (6)，
$\ell_{j,k}(G\circ[\alpha])-(\alpha^p/\bar\alpha)^j\ell_{j,k}(G)$
模 $p^{k-c_j}$ 在 1 和每个 $Z_Q$ 上消失；它有有限 jet 连续性且杀其它本征空间，故检测引理适用。取周期极限，得 $\ell_j$ 的权变换式。对任意 $u\in\mathcal O^\times$ 以 $\alpha$ 逐次逼近：$[p^n](w)\in(p,w)^{n+1}$（由 $[p](w)\in(p,w)^2$ 和无常数项归纳），所以复合 $[u]$ 的有限 jet 模任意 $p^v$ 连续。固定周期、先取精度足够的 $\ell_{j,k}$，再逼近 $u$，得到所有 $u$ 的身份。

对 $j=0$，同一个检测引理给 $\ell_{0,k}(G)\equiv(\mathcal T^kG)(0)-(-p)^kG(0)\pmod{p^k}$：在 $Z_Q$ 上由 (6)，在 1 上因 $\mathcal T1=-p$；其它本征空间两边皆零。周期极限给 $\ell_0(G)=G(0)$。

(1) 保证 (2) 的 Gauss 收敛，因为 $(J)_l$ 在 $|J|\le p^s$ 的 Gauss 赋值至少 $-sl$。Newton 有限差分反演给每个非负整数 $j$ 的值；$\theta(u)=u^p/\bar u$ 落在 $1+p\mathcal O$。$s<a<1-1/(p-1)$ 保证 $\exp(J\log\theta(u))$ 在同一盘解析，故由非负整数中 $p^n\to0$ 的恒等定理，得 (3)。

最后 $B_H$ 通过 $X\mapsto pJ$ 单射到 $(\mathcal O/p^H)[J]$：每个 $X^k$ 的系数恰模 $p^{H-k}$，乘 $p^k$ 后检出它，$k<H$。由 (1)，$\mathcal B_l(G)\in p^H$ 对全部 $l\ge H$ 成立；且 $l<H$ 时 $\mathcal B_l(G)/p^l$ 整。因此 (4) 在该单射下是 (2) 的逐系数模 $p^H$。$\exp(J\log\theta(u))$ 的 $n\ge H$ 项也都在 $p^H$：$n<p$ 时 $n!$ 为单位，$n\ge p$ 时 $n-v_p(n!)\ge p-1\ge H$（利用 Legendre 公式）。故 (3) 下降为 (5)，证毕。式 (4) 在 $H$ 下降时相容。

## 6. 两个原对象的接口和严格边界

取 $G_d=\sum_{c\in(\mathbf Z[i]/f)^\times}\overline{\chi_d(c)}Z_{Q_c}$，$f=8d$、$z_{Q_c}=\Omega_d c/f$。$G_d$ 是实际旧对象，不换标；它属于周期模，且按 91c4eaf2 R1 的共轭角色校正，$L(J,G_d)/(4f)=\Phi_d(J)$，即原 $V_j$ 的插值。因此 (4) 不是另一个非中心系数的整性。

**共同局部 lift 的代数推论。** 假定一个自由有限秩 $\Lambda=\mathcal O[[1+p\mathcal O]]$ 模 $N$ 有一个 $\mathcal O$ 共轭线性、群作用相容的映射 $\xi\mapsto g_\xi\in M_0$（真实 Coleman 比较的具体算术核查另列 open）。复合 (4) 再共轭系数，给 $N\to B_H$ 的半线性读数，其角色为 $\overline{\theta(u)}$. 此读数实际上 $\Lambda$ 线性于角色专门化：由 (5)，乘任一 $\gamma-1$ 在值端乘属于 $(X)$ 的元素，故它杀 $(p,I)^H N$，模该理想是有限群环，可用群元素和整标量检验线性，不需未经证明的连续性。角色环映射 $\lambda_H:\Lambda\to B_H$ 满射：取 $u=1+p$，$\log\theta(u)/p\equiv-1\bmod p$，其 $e^{cX}-1$ 的一次系数是单位，模 $(p,X)^H$ 有有限形式逆。对 $N$ 的任一自由基逐项抬起，便有一个 $\Lambda$ 线性泛函 $\rho_H:N\to\Lambda$，其沿所有 $X=pj$ 专门化模 $p^H$ 都等于原局部读数，且 $X=0$ 是原常数项。若原常数项在地面模上的像为 $\mathcal O$，则 $\rho_H$ 满射（某基值是局部环单位）。这是一个共同 lift，不依赖 $j$。本推论的线性代数完整，但没有在这里以未公认外稿为黑盒宣布真实全局 Fitting 比较。

**同一行列式的预算。** 对任意方阵 $A\in M_m(B_H)$，若 $A(0)$ 的 Smith 指数为 $0\le e_1\le\cdots\le e_m\le H$（$H$ 表示模 $p^H$ 的零因子），则把地面 Smith 行列变换常数抬起，得
$$
\det A\in\prod_{i=1}^m(p^{e_i},X)\ B_H.
$$
证明：变换可逆，变换后第 $i$ 列在 $(p^{e_i},X)$ 内，逐列多线性。对 $0\le k\le m$，$X^k$ 系数模 $p^{H-k}$ 被 $p^{\sum_{i=1}^{m-k}e_i}$ 整除；经 $X=pJ$ 后 $J^k$ 系数至少有 $\min(H,k+\sum_{i=1}^{m-k}e_i)$ 的赋值。这同时计算 ground torsion 与 rank 损失，而不是把不同 $j$ 的估值随意拼起来。要把此公式用于原 $\Phi_d$，仍须在**同一个** $B_H$ 方阵上证明 Kato/Fitting 身份及 ground usual Selmer 的准确余核。这一步没有在本稿证明，故不登记任何 Sha 有限性结论。

## 7. 本轮文献核查及剩余

Jaswal, Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two, 2026-12-09, [Hexagon v1](https://hexagonmath.org/pdf/2612.00903v1), [作者页/Zenodo](https://manvirjaswal.github.io/papers/congruent-rank-two/), DOI 10.5281/zenodo.24993588。此次原 PDF pp.40–42 的局部逼近及 pp.43–48 的 Proposition 6.4/Th1.2 接口已读取；在 p.45–47 的原页确认共轭特征方向正确，旧会错误不是 Jaswal 原文的错误。§§3–5 的实际局部证明如上；其未审的全局 Euler system/Fitting Lemma 3.3 与全部 Coleman 算术比较尚未独立闭合。没有把其 Th1.2 或其他新外稿用作无条件 Sha 黑盒。

本轮未取得跨 $p$ 的原非零，也没有证明一个新增成功研究素数。新的共同有限厚化及真实 Newton 泛函可用于构造同一全局矩阵和跨素数估值；不能仅以精度提高或不同局部权的可用性宣称 G1/G2。