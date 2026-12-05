# R1177 — 两个变化导子的整轨首矩、指定阶 $p$ 辅助字符的真 Heegner 点及原生辅助素位通常 Sha

设 $E=E_{137}$，$K=\mathbf Q(i)$，设 $p\equiv1\bmod4$ 是充分大的良好素数。保留 [R1166](R1166-negative-neighbour-selmer.md)、[R1168](R1168-fixed-curve-heegner-points-and-faithful-residual-support.md) 的 $\psi$、原环类导子 $2p$、忠实 $\chi=\omega(\psi_{\mathfrak p}/\psi_{\bar{\mathfrak p}})$、$n=p-1$。取任意固定 $\epsilon>0$。以下关于所有 $q$ 的断言对一个分裂素数 $p$ 的相对密度一集成立，例外集只依赖 $\epsilon,E$。

**结论。** 对每个惰素 $q\nmid 2\cdot137p$，若 $q=-1\bmod p,\ q\le p^{2-\epsilon}$，对每个原 $2p$-层全阶字符 $\chi^u$ 与每个新 $q$-层阶恰 $p$ 的环类字符 $\vartheta$，实际 $L(E/K,\chi^u\vartheta,s)$ 在 $s=1$ 恰单零。对原生 $u=1$，其 $\psi\chi\vartheta$ 因子恰单零，$\psi^c\chi\vartheta$ 因子中心非零。用 R1168 同一固定曲线参数化在惰 $q$ 添一邻边、保留全部原 $2p$ 标记、并作 $q$ 处完整 prime-to-$p$ 迹，所得真点 $P(q)$ 的每个 $\chi^u\vartheta$ 复投影皆非挠。特别是所选标记的权二模阿贝尔簇 $\theta(\psi\chi\vartheta)$ 真实秩一，在 $\varpi\mid p$ 有
$$
                         \Sha(A_{\psi\chi\vartheta}/\mathbf Q)[\varpi^\infty]=0 .
$$
秩一用其 Hecke 系数域计，整数模取标记的饱和模型。这是辅助真实秩一簇的结论。

每个固定 $32/17<L<2$ 和充分小的固定 $\epsilon<2-L$，对相对密度一的分裂 $p\in(X,2X]$，在 $X^L<q\le2X^L$ 中同时有 $\gg_L X^{L-1}/\log X$ 个这样的素数。其全部 prime-to-$p$ 迹在 $E(K^{\rm ab})$ 都不可 $p$ 除。指定 $\chi^{-1}$ 正 CM 槽上这个点在 $\mathbf Z_p[\zeta_p]$ 的整线中非零；其 $\zeta_p-1$ 指数仍需控制才能由两惰素下降推出原 $E$ 的通常 Sha。

## 首矩的二处地图和轨

$H_{2p}/K$ 的群为 $C_n$。因 $K$ 类数一，在 $q$ 的相对环类因子为 $C_{q+1}$，其唯一 $p$-商与原 $C_n$ 独立。阶 $p$ 的 $\vartheta$ 已定义于单独的 $q$-环类域：Gaussian 单位的阶整除四，故不改变 $p$-商。$\mathbf Q(\mu_{p})$ 和 $\mathbf Q(\mu_{n})$ 线性无交；在固定 $K\subset \mathbf Q(\mu_n)$ 的各 faithful 轨内，可以独立遍历全部非平凡 $\vartheta$。

用 R1168 的 $\epsilon_u((a))=e(a)\bar a\,\omega(a/\bar a)^u$，随 $u=1,3\bmod4$ 分两轨。在 $q$ 增加 $\vartheta$ 翻转这两个权二 Hecke 因子的根号，见 [R1176](R1176-fixed-critical-centers-and-the-unique-auxiliary-selmer-line.md) 的有限 Gauss 和逐项计算。此处亦可直接核：$K_q/\mathbf Q_q$ 不分歧二次，阶 $p$ 角色在 $\mathbf F_q^\times$ 及 trace-zero 射线上平凡，primitive Gauss 和为 $q$，原酉 Hecke 字符在 $q$ 为 $-1$。其它旧处的未分歧扭在共轭不变的导子乘不同理想上为一（$1+i$ 在环类群仅有至多二阶）。所以原负号 $\epsilon_1=\psi^c\chi$ 变正，而 $\psi\chi$ 原正变负。固定 conductors 为 $N_E p^2q^2$，根号在每完整轨为常数。$q$ 的 Euler 因子被删除。

对正号用权二中央 Fricke–Mellin 核 $V_+(x)=e^{-x}$，对负号用导数核 $V_-(x)=\int_x^\infty e^{-t}dt/t$，两者共同尺度 $T=c_Epq$。如 R1166 §2，$L$ 或 $L'$ 等于两倍理想和，每项为酉角字符乘 $1/\sqrt{N\mathfrak a}$ 和上述核。导数除以 $\log(pq)$ 后比较。把 Gaussian 生成元写成 $r z$，$r$ 为正整数，$z$ primitive 模单位。$r$ 的原角权为固定有界部分和序列 $b(r)=\chi_{-4}(r)1_{(r,2\cdot137)=1}$；另外删去 $r$ 的 $p,q$ 倍数。按四项容斥与分部求和，$z$-项绝对值在上述归一化后
$$
                         \ll_E |z|^{-1}\exp(-|z|^2/(2T)).
$$
确实 $V_-$ 在 $x\le1$ 至多 $O(1+|\log x|)$，对 $x\ge1$ 指数衰减；在离散 $x=|z|^2/T\ge 1/T$ 上除以 $\log(pq)$ 得同一界，$r$-序列用单调核分部求和。轴 $z=1$ 的归一化主项均趋于 $2L^{(2\cdot137)}(1,\chi_{-4})>0$，对本范围内的 $q$ 一致：截 $r\le B$，固定 $r$ 时 $V_+\to1,V_-/\log(pq)\to1$；尾用有界部分和 $O_E(1/B)$。对角线的 primitive 向量是 $1+i$ 的单位倍，已删去二处。

## 同时控制两个模数的短矢

令 $d\mid n$，在 R1166、R1164 的 Ramanujan 核中，每个 $p$-条件只允许 $O(d)$ 个模 $p$ 射线，且其上的非轴、非对角 primitive $z$ 满足 $p\mid\mathrm{Im}(z^{c d})\ne0$，取固定 $c=8$ 或较小的原幂皆可。原因是 $(z/\bar z)^{c d}=1\bmod\mathfrak p$，而 $\mathrm{Im}(z^{cd})=0$ 在 Gaussian 数域仅允许已排除的轴和对角。对 $R\le\sqrt p$，每条模 $p$ 射线格中 $O(1+R^2/p)=O(1)$ 个 primitive 点。故若 $\lambda_\ell$ 是其中最小合格长度，至多取固定倍的这些首矢；$\sum 1/\lambda_\ell\ll\sqrt d$ 由平面整数点个数 $\ll R^2$，又 $\lambda_\ell\ge p^{1/(c d)}$。因此所有短项估计除以 $d$ 后为 $O(\min(d^{-1/2},p^{-1/(cd)}))$。

在 $q$ 处，对所有非平凡阶 $p$ 角色的平均**恰**为
$$
  \frac{p}{p-1}1_{g_q\in\ker(C_{q+1}\to C_p)}-\frac1{p-1}.
$$
第一项允许 $k=(q+1)/p$ 个模 $q$ 射线，每个模 $p$ 与模 $q$ 射线对的共同原像格的行为列式 $pq$（两个满模同余独立）。对任意模 $m$ 的一个射线格，平面最短基矢 $v$ 可取在该格内 primitive（作为格的一元），$|v|\ll\sqrt m$，其它行间距 $m/|v|$；若圆盘只交中央行，原 $\mathbf Z^2$ primitive 点最多两个，若交其它行则逐行计 $O(1+R^2/m)$。这适用于复合模 $pq$ 的 CRT 格，并不假定其最短矢在 $\mathbf Z^2$ primitive。

于是 $R\ge\sqrt p$ 的 dyadic 壳在上述 $k$ 个允许 $q$-斜率时至多
$$
           \ll d\min(R^2/p,\ k+kR^2/(pq))
$$
个 primitive 点。除 $R d$、乘核 $\exp(-R^2/(2T))$，壳和为
$$
             O_E(\sqrt{k/p}+k/\sqrt{pq}).
$$
具体地把 $\min(R/p,k/R)$ 在 $R=\sqrt{kp}$ 分割，两个几何级数均 $\ll\sqrt{k/p}$；面积项 $kR/(pq)$ 的指数壳和 $\ll k/\sqrt{pq}$。对 $q$-平均第二项 $-1/(p-1)$ 不限 $q$-斜率，改用 $p$-格的 $O(dR^2/p)$ 得除 $d$ 后总误差 $O(\sqrt{pq}/p^2)$。于是某 $d$ 和某指定模四轨的两模数总非轴误差，连同原 $1/d$ 核权，是
$$
                  O_E\big(\min(d^{-1/2},p^{-1/(cd)})+\sqrt q/p\big).
$$
全部常数对 $q$ 一致。这里增长的 $k$ 不可直接当作固定数；同时使用 $p$ 单格及 $pq$ 完整格给出了 $\sqrt q/p$ 的节省。

完整 $p$-核是 $(n/\varphi(n))\sum_{d\mid n}\mu(d)1_{g_p\in C_n[d]}/d$。轨限制插入 $1\pm\chi_{-4}(u)$，其额外有限 Fourier 核如 R1164 (8) 只把斜率范围改到 $C_n[4d]$，轴上为零。因 $q\le p^{2-\epsilon}$，新增 $p^{-\epsilon/2}\tau(n)n/\varphi(n)=o(1)$。其余短矢误差依 R1164 的已证素数平均：$D=\sqrt{\log X}$ 以下有指数衰减，$D<d\le\sqrt X$ 用 Brun–Titchmarsh 对 $d\mid p-1$ 给 $O(1/\varphi(d))$ 频率，$d>\sqrt X$ 用整数倍数界。两个模四类外因子 $n/\varphi(n)\ll\log\log X$ 仍得误差期望 $o(1)$。故各轨首矩在分裂素数中相对密度一意义下趋于上述正数，对其中**每个**可行 $q$ 同时成立。

## 从首矩到每个指定特征与真实整点格

对正号因子，Shimura 中心值等变性把一个非零传给其整个固定 $K$ 的轨，含全部非平凡 $\vartheta$。负号因子的导数首矩给每负号轨内至少一个非零导数。不对导数本身使用临界值等变。两个因子可匹配：$\psi^c\chi^u\vartheta$ 的伴随 $\psi\chi^u\vartheta$ 经复共轭换理想等于 $\psi^c\chi^{-u}\vartheta^{-1}$ 的 $L$ 函数，后者在互补轨的正号中心处已整体非零。于是至少一个联合忠实字符使完整 $L(E/K,\chi^u\vartheta,s)$ 恰单零。

在 R1168 固定模参数化上于 $q$ 取旧球向量的一步降邻平移。惰性 torus 的紧商在 $q+1$ 个邻点上传递，$\vartheta$ 非平凡。球矩阵系数距零为 1、距二为 $-1/q$（$a_q(E)=0$ 的球递推），故移后的局部 toric 自配对非零，未规范 Haar 单位商的值为 $(1+1/q)/(q+1)$。旧二处的 $\vartheta$ 不分歧且在 $1+i$ 上为一，137 的新向量支撑单位，$p$ 的单位 Gauss 和测试仅增加一个不分歧标量，故原已非零的局部测试保持非零。同一套旧向量可以先取真 GZ 非零轨中某个 $\chi^u\vartheta$，再用整点所有共轭；若二处 $u\equiv3$ 的原 toric functional 与 $u=1$ 不同，可优先选**联合标记 $u\equiv1\bmod4$ 的 Rankin** 来应用原固定向量。具体地其负号 $\psi\chi^u\vartheta$ 来自 $u'\equiv3\bmod4$ 的 $\epsilon_{u'}$ 导数，取 $u=-u'$ 及相应的逆 $\vartheta$，正号因子在 $u\equiv1$ 已对整个轨非零。$u\equiv1\bmod4$ 时二处原 $\chi^u$ 与 $\chi$ 在单位及 $1+i$ 均相同。

用同一 adelic Gross–Zagier 定理给实际 $P(q)$ 的一个 $\chi^u\vartheta$ 投影非挠。新 $q$ 的 prime-to-$p$ 迹在该角色上只乘 $k\ne0$；旧迹与 $q$ 邻边在不同素处交换。因 $(n,p)=1$，全部 $\chi^u\vartheta$ 是循环群 $C_n\times C_p$ 的一个联合忠实轨，$P(q)$ 为真正点，对标量的 Galois 自同构使每个投影非零。再次应用 GZ 或高度公式的正定性，得每个完整 Rankin 导数非零，由因子乘积及符号得所述逐因子解析秩。对 $\theta(\psi\chi\vartheta)$ 的模阿贝尔簇用 Gross–Zagier–Kolyvagin–Logachev 得系数域秩一和有限通常 Sha；亦可由上述实际非挠投影经 Shapiro 给其非零 Mordell–Weil 线。[R1176](R1176-fixed-critical-centers-and-the-unique-auxiliary-selmer-line.md) 已证明同一原生离散有限 Selmer 群余秩一且无额外有限项，故 usual $\varpi^\infty$-Sha 为零。$P(q)$ 的正槽整数完成确非零：在 $\chi^{-1}$ 的全部 order-$p$ 分量中，其另 CM 槽属于正号 rank-zero 因子，故全部在所述槽；正号 rank-zero 新形式的 Mordell–Weil 为零。这里“正槽”命名自添加 $q$ 前的 $\psi\chi$，在加 $q$ 后其根号是负。

## 可用辅助素数与高度

Fouvry, *On binary cyclotomic polynomials*, §2.6 Lemmas 6–7（印刷页 1212）。其 Lemma 6 对任何固定 $A,B>0,\ L>32/17$，在 $|s|\le(\log R)^B,\ s\ne0$ 时，在 $R<r\le2R$ 的全部整数模数中至多 $O(R/\log^A R)$ 个例外。Lemma 7 更给 $K_0<17/32,\ R<x^{K_0}$ 时除至多 $R/(\log R)^2$ 个模数外，有 $\gg x/(\varphi(r)\log x)$ 个 $x<q\le2x,\ q\equiv s^{-1}\bmod r$。令 $r=4p,\ R=4X,\ s=-1,\ x=X^L,\ 1/L<K_0<17/32$。映射 $p\mapsto4p$ 单射，故不合格的 split 素数数目至多 $4X/(\log(4X))^2=o(X/\log X)$，而 split 素数数目渐近 $X/(2\log X)$。得到所称辅助素数数目和通常相对密度。$q<p^2-1$ 自动得 $v_p(q+1)=1$。

R1168 的固定高度比较给未作新 $q$ 迹之点 $\hat h\ll\log(pq)$。为核复合导子，不妨写 CM 阶导子为 $c=c_0pq$，$c_0$ 固定有界。reduced primitive 形式中，对 $\ell=p,q$，若 $\ell\mid a$ 则 $\ell\mid b$，而当 $v_\ell(a)=1$ 时判别式迫第三系数亦被 $\ell$ 整除，矛盾。$v_\ell(a)=e\ge2$ 时，模 $\ell^e$ 的 $b$ 至多 $2\ell$ 个解，因为 $b^2\equiv-4c^2$ 且 $v_\ell(c)=1$，写 $b=\ell b'$ 后对单位平方根提升即可。故在 R1168 的 $\sum1/a$ 中这种处的额外总因子至多 $1+2\ell\sum_{e\ge2}\ell^{-e}=1+O(1/\ell)$。其余旧处和 coprime Gaussian 理想数的调和和不变，环类数 $\gg c$。这证明了复合导子的高度界。取全 $k$ 迹得到 $\hat h(P(q))\ll k^2\log(pq)=o(p^2)$。由已证非挠及 Baker 对 $E(K^{\rm ab})$ 的固定正高度下界，$P(q)$ 不能是 $p$ 倍点。这个全点下界与指定槽 $(\sigma-1)$ 的统一元指数不同。

[Fouvry 原文 §2.6](https://msp.org/ant/2013/7-5/ant-v7-n5-p07-p.pdf)；[Cai–Shu–Tian 的 adelic Gross–Zagier](https://arxiv.org/pdf/1408.1733)；[Baker](https://arxiv.org/abs/math/0212132)。单导子首矩、Galois 等变性和固定参数化的基准引文分别见 R1164、R1166、R1168。

## 同一批小辅助素数对固定 Mordell–Weil 子群的检测

固定 $E=E_{137}$ 和两个 $\mathbf Z$-线性独立点 $P_1,P_2\in E(\mathbf Q)$。取 $32/17<L<2$，写 $X<p\le2X$，$p\equiv1\bmod4$。记 $\mathcal Q_p(X)$ 为 $X^L<q\le2X^L,\ q\equiv-1\bmod4p$ 的良好素数。则对相对密度一的 $p$，其中 $1-o(1)$ 比例的 $q$ 满足
$$
 \langle \widetilde P_1,\widetilde P_2\rangle
       \longrightarrow E(\mathbf F_q)/pE(\mathbf F_q)
                \text{ 是满射。}
$$
Fouvry 的完整例外估计及双导子首矩已证明同一 $\mathcal Q_p(X)$ 有 $\gg_L X^{L-1}/\log X$ 个成员，且每一成员的原标记真实辅助 Heegner 点在指定阶 $p$ 字符上非挠；此处在同一集上加的是固定 Mordell–Weil 检测。两个点都定义于 $\mathbf Q$，故只检验 $\mathbf F_q$ 的有理 Frobenius 直线。没有将其与移动的原标记 $z$ 相同。

写 $k=(q+1)/p$。CM 惰性给 $\#E(\mathbf F_q)=q+1$，且 $v_p(q+1)=1$，故目标一维。如果检测失败，约化子群 $\Gamma_q=\langle\widetilde P_1,\widetilde P_2\rangle$ 落在大小恰 $k$ 的 $pE(\mathbf F_q)$。$\mathbf Z^2\to\Gamma_q$ 的核指数至多 $k$。对一个边长 $\lceil\sqrt{k}\rceil+1$ 的整格盒用抽屉原理，存在非零整向量 $(u,v)$ 满足 $\max(|u|,|v|)\ll\sqrt{k}$ 且 $R_{u,v}=uP_1+vP_2$ 在 $q$ 约化为无穷远。原点独立确保 $R_{u,v}$ 非扭。

固定一个整数 Weierstrass 模型，把非扭有理点 $R$ 的仿射 $x$ 写成既约分数。对所有良好素数，$R\bmod q=O$ 意味 $q$ 整除该分母（有限不整模型素数另行排除）。固定曲线的高度比较给分母对数至多 $2\hat h(R)+O_E(1)$；其常数对点统一。Néron–Tate 二次型给 $\hat h(R_{u,v})\ll_{P_1,P_2}u^2+v^2$。这里 $k\ll K_0=X^{L-1}$，将 $\max(|u|,|v|)\ll\sqrt{K_0}$ 且非零的全体整数向量分母取积，其对数 $\ll K_0^2$。于是全部坏的不同 $q$ 至多 $O(X^{2L-2}/\log X)$。又 $q+1<X^2$ 对充分大 $X$ 成立，所以它只能被一个 $p\in(X,2X]$ 整除；这也是整个 dyadic 区间的坏配对数上界。

Fouvry, *On binary cyclotomic polynomials*, §2.6 Lemma 7，按本文前述证明取 $r=4p,\ R=4X,\ x=X^L,\ 1/L<K<17/32$。除 $O(X/\log^2 X)$ 个 $p$ 以外，$|\mathcal Q_p(X)|\gg X^{L-1}/\log X$。若坏配对占比超过 $\delta_X=X^{-(2-L)/2}$，其输入除 Fouvry 例外外至多 $O(X^{L-1}/\delta_X)=O(X^{L/2})=o(X/\log X)$。与分裂 prime number theorem 比较即得所述密度及 $1-o(1)$。结论仍可与本文前述证明的密度一输入相交。

这个短关系计数也说明两点的作用：若先对单点的各个 $[k]P_i$ 分母取积，会产生 $O(K_0^3)$ 的对数预算；使用真实指数 $|\Gamma_q|\le k$ 后，只需 $O(K_0^2)$，恰覆盖 $L<2$ 的全部区间。

[Fouvry 原文 p.1212](https://msp.org/ant/2013/7-5/ant-v7-n5-p07-p.pdf)；固定曲线、原标记及辅助点见 R1168 与本文首矩证明。
