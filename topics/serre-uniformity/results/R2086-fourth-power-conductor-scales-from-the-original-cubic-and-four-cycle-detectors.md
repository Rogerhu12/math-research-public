# R2086 — 原三次与四循环检测的四次导子尺度

2026-12-07（台北），Astra-serre-272e3495-20261206。冻结源
c89a64f95a9f8c8421bff0f6cf9d63b1a03c55a1
（blob 12d5668db46d962037f358651474e3f5d7986521）及
d210bdb991293d8b8c709378db3ce2c608d124c9
（blob f0d4c24ac2d506bd76195fc017b56bed23e02877）均已全文根审。

## 原量词与主结论

设原非 CM \(E/\mathbf Q\) 的同一实际非裂 Cartan 商域为 \(K\)，
\(D=|\operatorname{disc}K|\)，\(\Pi_K\) 是这个同一 \(E,K\) 的全部
\(p>37\) 在各自最高整正规化层的素数幂之积；亦可先取任意有限子积。
两条结论都保留全部原有理分母。

**非立方原点。** 若 \(J=j(E)\notin\mathbf Q^{\times3}\) 且
\(K\ne M=\mathbf Q(\sqrt{-3})\)，置
\[
 A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q.
\]
正负赋值都计入。对每个 \(\epsilon>0\)，有绝对、有效的
\[
 \boxed{\Pi_K^2\ll_\epsilon(DA)^{1/2+\epsilon}}. \tag{2086.1}
\]
特别 \(DA\gg_\epsilon \Pi_K^{4-\epsilon}\)；若原 \(p\mid A\)，则
\(D(A/p)\gg_\epsilon p^{3-\epsilon}\)。
它将 R2042 同一全范围的指数 \(3/4+\epsilon\) 改为
\(1/2+\epsilon\)，不另加二、三处条件。

**立方原点。** 若 \(J=t^3\)，令其实际模三非裂 Cartan 号域
\[
 L=\mathbf Q\!\left(\sqrt{-3(t^2+12t+144)}\right),\qquad
 H=\prod_{\substack{q\ge5\\q\mid D_KD_L}}q .
\]
原模三射影像为 \(D_8\)，且 \(L\ne M\)。若 \(K\ne L,M\)，则
\[
 \boxed{\Pi_K^2\ll_\epsilon(2H)^{1/2+\epsilon}}. \tag{2086.2}
\]
若同 \(K\) 的异常素数中有一个 \(p\equiv1\pmod4\)，
R1927 的原分子平方类使 \(H\le D\)，于是
\[
 \boxed{D\gg_\epsilon\Pi_K^{4-\epsilon}}. \tag{2086.3}
\]
这里允许任意 \(v_3J\)、任意分母和原类数。仅有 \(p\equiv3\pmod4\)
时不得将 (2086.2) 的联合 \(H\) 擅自换成 \(D\)。
这条证明的实二次 \(L(1)\) 使用 Siegel，下界常数未有效化；
不能混同 (2086.1) 的有效常数。\(K=L\) 与 \(K=M\) 不满足其符号检测条件。

## 关键估计及原曲线接口

非立方比较始终在固定 Eisenstein 域
\(\mathbf Q(\zeta_3)\) 上，使用原三分划的真三角 \(\eta\)、
真二角 \(\mu=\chi_K\circ N\) 与六阶角 \(\xi=\mu\eta\)。
在有理平方自由模 \(m\) 上，分裂的两剩余域与惰的一个剩余域
分别给同一完整矩
\[
 \sum_{x\bmod m\mathcal O}
 \left|\sum_{v\le V}\psi(x+m_0v)\right|^{2r}
 \ll Q^{o(1)}(QV^r+\sqrt Q\,V^{2r}),\qquad Q=m^2.
\]
一次出现的 \(v_i\) 固定后，把坏除数分配到非零差
\(v_i-v_j\)，每个计数为 \(O(V/d_j)\)，无大除数的额外边界项。
原点圆盘中的短 \(u\) 平移满足两项独立预算：
\(UV^2\ll yH^{-2\lambda}\) 控制边界，
\(4yU<Q\) 使剩余类碰撞等于实际乘积相等。
二者给 \(y\ge Q^{1/4}H^\delta\) 的节省。
\(y\ge H^8\) 改用完整周期的边界估计，确保
\(L(1)\) 的尾积分收敛，不能把恒定相对节省积分到无穷。

两个完整卷积
\(\zeta_M^{(\mathcal P)}L^{(\mathcal P)}(\xi)\) 与
\(L^{(\mathcal P)}(\mu)L^{(\mathcal P)}(\eta)\)
在范数至多 \((DA)^{1/2+\epsilon}\) 产生差异。
主项只含非实六阶 \(L(1,\xi)\)；
R251 引理 251.2 的有效圆盘证明及
Thorner–Zaman 原 Theorem 3.1 已直接核读。
原分母的潜乘素贡献仍按 R2042 的未加权支撑计数控制，
无须把所有原分母素加入删素集合。

立方支使用八个实际二号的两组四因子 Dirichlet 乘积；
各边导子乘积至多 \(O(H^2)\)。逐变量 Burgess 截断，
保留同一删素集合，得到真四循环
\((\chi_K,\chi_L,\chi_M)=(-,+,-)\)。
Burgess 的无立方模数全整数 \(r\) 版本已在原研究
[Hasanalizade–Lin–Luna Martínez–Martin–Treviño，
导言与 Theorem 1.1](https://personal.math.ubc.ca/~gerg/papers/downloads/EBICM.pdf)
直接核读；二因子至多 8，通过固定剩余类处理。

两支均保留同一指定 Frobenius，在全分歧好化后剩余域仍为
\(\mathbf F_q\)。所得一个整数迹不被三整除，又被全部同商最高层整除；
它不可能来自原异常特征处的超奇迹零，故
\(\Pi_K^2\le4q\)。立方支的四循环直接排潜乘，
非立方支则付上述全分母污染项，不能交换这两种理由。

## 覆盖边界

本条提高原输入必须满足的导子规模；变化的 \(D,A,H\)
仍可能任意增大。尚未得到全部非 CM 曲线的绝对异常素数界。
R2082 的立方 \(v_3J=0\) 特定非整四次下界已有重叠；
(2086.3) 的新增包括任意三进类型和全部整数，
且加强为同一原域全部最高层之积。R1325 的二分点域与此处
原 \(p\) 商域不同，不能以其参数替代。无原素数扫描。

## 完整证明一：非立方原点

### 固定爱森斯坦格的短理想和与任意非立方原点的四次导子乘积下界

设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Q^\times$ 非有理立方。固定同一曲线的一个实际非裂 Cartan 正规化子二次域 $K\ne M=\mathbf Q(\zeta_3)$，写 $D=|\operatorname{disc}K|$，并令
$$
 A=\prod_{\substack{q\ge5\\3\nmid v_q(J)}}q,\qquad H=10+DA .
$$
分子和分母中的赋值均计入。记 $\Pi_K$ 为同一 $K$ 的异常 $p>37$ 在各自最高实际整正规化层的素数幂之积。则对每个 $\epsilon>0$ 有**有效**的、独立于 $E,K$ 的常数使
$$
 \Pi_K^2\ll_\epsilon(DA)^{1/2+\epsilon}.\tag{1}
$$
因而 $p\nmid A$ 时 $DA\gg_\epsilon p^{4-\epsilon}$；$p\mid A$ 时 $D(A/p)\gg_\epsilon p^{3-\epsilon}$。特别，任一固定非爱森斯坦商域上，全部有理非立方原点必须有 $A\gg_{K,\epsilon}p^{4-\epsilon}$。本结论对一般 $K$ 留有 $DA$ 随 $p$ 增大的情形。

[R2042 §1–2](R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md) 已在同一范围得指数 $3/4+\epsilon$。这里以固定六角格中全部主理想的短和替换其乘积在临界线的估计，保留原模三预解式、全部最高层、原分母污染处理。下文证明所用复合模短和，不假设变化域或一般形状上已有同样的 Burgess 定理。

## 一、实际三次和二次角色的模数

令 $\mathcal O=\mathbf Z[\zeta_3]$，在复嵌入中 $N\alpha=|\alpha|^2$。它是类数一的欧几里得环，单位群阶六。令 $\eta$ 为 $M(\sqrt[3]J)/M$ 的非平凡三次理想类域角色，$\mu=\chi_K\circ N_{M/\mathbf Q}$，$\xi=\mu\eta$。由 $K\ne M$，三者的阶分别是 $3,2,6$。原 $E[3]$ 的三种二加二分划切出的正是上述三次扩张。

对 $\chi=\eta,\mu,\xi$，在 $2,3$ 外分别取有理平方自由模数
$$
 m_\eta=A,\qquad m_\mu=\prod_{\substack{q\ge5\\q\mid D}}q,\qquad
 m_\xi=\operatorname{lcm}(m_\eta,m_\mu),\qquad Q_\chi=m_\chi^2 .
$$
在每个 $q\mid m_\chi$，$M$ 不歧。若 $q$ 分裂，两个 $\mathbf F_q^\times$ 分量上的角色都非平凡；若 $q$ 惰，$\mathbf F_{q^2}^\times$ 上的角色非平凡。事实上三次角色的驯惯性在 $3\nmid v_q(J)$ 时恰非平凡，两个分裂素处条件相同；二次角色在 $q\mid D$ 时由非平凡剩余二次号合成满的剩余范数。二者阶互素，故乘积不可能抵消其任一非平凡分量。全都导子指数一。

在 $2,3$ 的导子均整除固定的有理理想 $m_0\mathcal O$，例如可取 $m_0=2^3 3^2$。对二次号用 $\mathfrak f_\mu\mid D\mathcal O$ 和基本判别式的二、三部；三次号在二处驯，在三处用 $1+(1-\zeta_3)^4\mathcal O_{M,3}\subset (M_3^\times)^3$。固定无穷型平凡，$\chi((\alpha))$ 由生成元有限剩余类给出，六单位不改变其值。将值非互素处置零；若用 $m_0$ 的冗余素排除了未分歧素因子，视为预先删去 $2,3$ 的 Euler 因子。这样可一律对六个生成元计数后除六。

## 二、平方自由有理模数上的完整矩

设 $m=m_\chi\ge2$，$Q=m^2$。令 $\psi$ 是剥去 $m_0$ 后在 $\mathcal O/m\mathcal O$ 的角色，按上节在每个剩余域上本原，零延拓非单位。对任意固定整数 $r\ge2$，$V\ge1$ 为整数，$\ell=m_0$ 或任一与 $m$ 互素的固定整数，有
$$
 \sum_{x\bmod m\mathcal O}\left|\sum_{v=1}^V\psi(x+\ell v)\right|^{2r}
 \ll_{r,\gamma} Q^\gamma \{QV^r+\sqrt Q V^{2r}\},\qquad\gamma>0.\tag{2}
$$
展开成 $2r$ 个整数 $v_j$。若每个不同值至少出现两次，元组数 $O_r(V^r)$，每项平凡界 $Q$。其余取值恰出现一次的位置 $i$。置 $\Delta_i=\prod_{j\ne i}(v_i-v_j)\ne0$。对任一 $q\mid m$ 且 $q\nmid\Delta_i$，对应有理函数在 $-\ell v_i$ 有一次零或一次极，不是任一本地非平凡角色阶数的幂。有限域乘法角色和的 Weil 界在每个剩余域给 $O_r(\sqrt{\#k})$；原和在其它被删零点的改动也至多 $2r$。两个分裂域相乘或一个惰域均给 $O_r(q)$。$q\mid\Delta_i$ 时用 $q^2$。中国剩余定理给每项
$$
 \ll C_r^{\omega(m)}m(m,\Delta_i).
$$
这里使分裂处的两个剩余域同时退化的代价只是一倍 $q$。

展开 $(m,\Delta_i)\le\sum_{d\mid m,\ d\mid\Delta_i}d$。固定 $d$，把每个 $q\mid d$ 分配给使 $q\mid v_i-v_j$ 的一个 $j\ne i$；分配所得两两互素整数 $d_j$ 的乘积是 $d$。给定 $v_i$，因 $v_j\ne v_i$，对应 $v_j$ 选择数至多 $2V/d_j$；$d_j\ge V$ 时若 $d_j>1$ 根本无不同的同余值。这一步消掉大除数的边界误差。对全部 $j$ 与 $v_i$ 求和得 $O_r((2r-1)^{\omega(d)}V^{2r}/d)$。再对 $d\mid m$ 求和，得 $V^{2r}m^{o_r(1)}$；固定 $r$ 的所有除数界均有效。这证明 (2)。所用一手角色和界见 A. Weil, [On some exponential sums](https://doi.org/10.1073/pnas.34.5.204)。

## 三、原点为中心的理想范数圆盘

任取固定 $\delta>0$，必要时缩小到 $\delta\le1/10$。共同删素集合 $\mathcal P$ 包含 $6DA$ 上方的全部素理想。对三角中每一个及其精确的 $Q=m^2$，有有效 $c=c(\delta)>0$，使得
$$
 \left|\sum_{\substack{N\mathfrak a\le y\\(\mathfrak a,\mathcal P)=1}}
           \chi(\mathfrak a)\right|\ll_\delta y H^{-c}
 \qquad (y\ge Q^{1/4}H^\delta).\tag{3}
$$
以下先只删去本模数与 $2,3$。格盘中心固定为零。令 $S(y)$ 为 $0<N\alpha\le y$ 的生成元和；固定 $m_0$ 剩余类分段以后，只估计 $\psi$，固定部分一个端点权恒定。对任何非平凡的完整角色，整模 $m_0m\mathcal O$ 的和为零。用该正六角格的基本平行四边形覆盖圆盘，只在宽 $O(m_0m)$ 的边界带有误差，得
$$ |S(y)|\ll m\sqrt y+m^2.\tag{4}$$
对模数上全非平凡但 $m=1$ 的角色，先在整模 $m_0$ 求和再用 (4)。若 $Q\le H^{\delta/2}$，(4) 对所需 $y$ 已给幂节省：$m/\sqrt y\le Q^{3/8}H^{-\delta/2}$。一般 $y\ge H^8$ 也用 (4)。

余下设 $Q>H^{\delta/2}$、$y\le H^8$。令 $\lambda=\delta/100$，取固定整数 $r>100/\lambda$，$V=\lceil Q^{1/(2r)}\rceil$；因 $m\le H$，有 $V\le2H^{1/r}$。在任一个 $m_0$ 剩余类上把原盘平移 $\ell uv$，$\ell=m_0$，$1\le v\le V$，$u\in\mathcal O$ 满足 $0<Nu\le U,(u,m)=1$。两盘对称差位于宽 $O(\ell V\sqrt U)$ 的圆环中；用固定格的基本区域覆盖，格点数至多
$$
 O_{\ell}\big((V\sqrt U+1)\sqrt y+V^2U+1\big).
$$
所以 $U V^2\ll y H^{-2\lambda}$ 时，每次平移的误差 $O_\delta(yH^{-\lambda})$，包括剔除原点产生的常数项。因移动量是 $m_0$ 的倍数，剩余类不动。设 $\mathcal U$ 为这些 $u$（下面的大区间单取 $u=1$）。对每 $u$，$\psi(\alpha+\ell uv)=\psi(u)\psi(\alpha/u+\ell v)$，故平移平均后以 $I(x)$ 记原盘中 $(\alpha,u)$ 使 $\alpha/u=x\bmod m\mathcal O$ 的数目。总质量 $\sum I\ll y|\mathcal U|$，Hölder 的另两个因子为 $\sum I^2$ 与 (2)。

先设 $Q^{1/4}H^\delta\le y<\sqrt Q H^\lambda$。取
$$
 U=\min\left\{\frac{y}{1000m_0^2 V^2 H^{2\lambda}},\,\frac{Q}{1000 y}\right\}.
$$
由 $Q>H^{\delta/2}$、$V\le2H^{1/r}$，当 $H$ 足够大时 $yU\ge \sqrt Q\,H^{3\lambda}$，故 $U\ge H^{2\lambda}$。对除 $m\mathcal O$ 的平方自由理想作 Möbius 计数，由主理想格为缩放旋转的同一六角格，得
$$
 |\mathcal U|=c_M U\prod_{\mathfrak l\mid m}(1-(N\mathfrak l)^{-1})
       +O(H^{o(1)}(\sqrt U+1))\gg U H^{-o(1)}.
$$
同时 $4yU<Q$。若 $\alpha/u=\alpha'/u'\bmod m$，则 $\alpha u'-\alpha'u$ 是模长小于 $m$ 的 $m\mathcal O$ 元，只能为零。这使用中心为零的原盘。按非零 $z=\alpha u'=\alpha'u$ 分组；每个 $z$ 有至多 $6\tau((z))$ 种有序分解，且 $Nz\le yU$。求和得
$$ \sum I^2\ll yU H^{o(1)}.$$
若保留 $\alpha=0$，额外至多 $U^2\ll yU$。将 (2) 和这两个计数代进
$$
 \sum_x I(x)|Z(x)|\le
  (\sum I)^{1-1/r}(\sum I^2)^{1/(2r)}(\sum |Z|^{2r})^{1/(2r)},
 \quad Z(x)=\sum_{v\le V}\psi(x+\ell v),
$$
并除以 $y|\mathcal U|V$，得相对误差
$$
 O(H^{-\lambda})+H^{o(1)}
 \left(\frac{\sqrt Q+Q/V^r}{yU}\right)^{1/(2r)}
 \ll_\delta H^{-c}.
$$
此处及下文的 $o(1)$ 可先定 $r$，再取足够小的有效除数估计指数；不让 $r$ 随 $H$ 变化。

若 $y\ge\sqrt Q H^\lambda$，单取 $u=1$。此时 $V^2\ll yH^{-2\lambda}$，而每个残类内格点数 $O(1+y/Q)$，所以 $\sum I^2\ll y(1+y/Q)$。最后括号改为
$$
 (\sqrt Q+Q/V^r)(1/y+1/Q)\ll H^{-\lambda}+Q^{-1/2}.
$$
再次得相对幂节省。这里足以用到 $y=H^8$。

现在在三个和中删同一集合 $\mathcal P$。对额外素理想用 Möbius，原圆盘因子变成 $y/N\mathfrak d$，且字符的外因子绝对值至多一。若 $N\mathfrak d\le H^{\delta/2}$，使用刚证的 $\delta/2$ 版。较大除数而 $N\mathfrak d\le y$ 时，用固定域理想数 $O(y/N\mathfrak d)$，合计 $O(yH^{-\delta/2+o(1)})$；除数总数为 $H^{o(1)}$。这证 (3)。此外把 (4) 同样对除数求和，在所有 $y\ge H^8$ 有
$$
 |S_{\mathcal P}(y)|\ll H^{o(1)}(H\sqrt y+H^2).\tag{5}
$$
因而 $Y_\chi=Q_\chi^{1/4}H^\delta$ 时，部分求和先用 (3) 至 $H^8$，再用 (5) 至无穷；这给
$$
 L^{(\mathcal P)}(1,\chi)=
 \sum_{\substack{N\mathfrak a\le Y_\chi\\(\mathfrak a,\mathcal P)=1}}
 \frac{\chi(\mathfrak a)}{N\mathfrak a}+O_\delta(H^{-c'})
 \tag{6}
$$
其中 $c'>0$ 仅依赖 $\delta$。第二段的收敛使用 $y^{-3/2}$ 的尾；(3) 的恒定相对节省只在第一段积分。

## 四、共同删素的两个完整卷积

令 $F_+=\zeta_M^{(\mathcal P)}L_M^{(\mathcal P)}(\xi)$、$F_-=L_M^{(\mathcal P)}(\mu)L_M^{(\mathcal P)}(\eta)$。设 $S_\pm(X)$ 是这两**乘积**的理想系数按 $N\mathfrak a\le X$ 的未加权和。取 $X=H^{1/2+\epsilon}$；证明自由度允许先把 $\epsilon$ 缩到 $0<\epsilon\le1/10$，取 $\delta=\epsilon/10$。负边两个短变量的总质量至多
$$
 O(Y_\mu Y_\eta)=O((m_\mu m_\eta)^{1/2}H^{2\delta})
       =O(H^{1/2+2\delta}).
$$
长 $\mu$ 变量部分固定 $\eta$ 理想后，长变量和为 (3) 的两个端点之差，界为 $O((X/N\mathfrak b)H^{-c})$。剩下短 $\mu$、长 $\eta$ 部分固定 $\mu$ 后同样处理。以 $\sum_{N\mathfrak a\le X}1/N\mathfrak a\ll\log(2X)$ 求和，故 $S_-(X)\ll_\epsilon XH^{-c_1}$。

正边依同法先舍去 $N\mathfrak a>Y_\xi$ 的 $\xi$ 变量，总代价 $O(XH^{-c}\log(2X))$。对余下的 zeta 变量，利用固定格数点后除六并删素，有
$$
 \sum_{\substack{N\mathfrak b\le z\\(\mathfrak b,\mathcal P)=1}}1
 =c_0 z\prod_{\mathfrak l\mid\mathcal P}(1-1/N\mathfrak l)
       +O(H^{o(1)}(\sqrt z+1)),\qquad c_0=\operatorname{Res}_{s=1}\zeta_M(s)>0 .
$$
该式包括 $z/N\mathfrak d<1$ 时的除数项，因其估计误差仍 $O(1)$。误差对 $N\mathfrak a\le Y_\xi$ 求和至多 $O(H^{o(1)}(\sqrt{XY_\xi}+Y_\xi))$。$m_\xi\le DA$ 使 $Y_\xi\le H^{1/2+\delta}$，故这是 $O(XH^{-c_2})$。随后用 (6) 恢复完整的一处值，得某一 $c_3(\epsilon)>0$ 使
$$
 S_+(X)-S_-(X)=X\,c_0\!\!\prod_{\mathfrak l\mid\mathcal P}
 (1-1/N\mathfrak l)\,L_M^{(\mathcal P)}(1,\xi)
   +O_\epsilon(XH^{-c_3}).\tag{7}
$$
[R251 引理251.2及(251.15)、(251.20)](R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md) 对此精确六阶非实角色给任意 $\gamma>0$ 的有效下界 $|L_M(1,\xi)|\gg_\gamma H^{-\gamma}$，并给每一删素乘积的对应下界。其原无零区域见 [Thorner–Zaman, Theorem 3.1](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf)。$\mu$ 可以是真实二次号，但它只出现于无主项的一侧。用主项的绝对值，取 $\gamma$ 小于 $c_3$ 所需的固定倍数，得对每个充分小 $\gamma'>0$
$$
 |S_+(X)-S_-(X)|\gg_{\epsilon,\gamma'} X H^{-\gamma'}.\tag{8}
$$
这一步没有变化实二次号的 Siegel 无效常数。

## 五、返回同一曲线及全部分母

在未删素理想处令 $x=(N\mathfrak q)^{-s}$。两个局部 Euler 分母分别为 $(1-x)(1-\mu\eta(\mathfrak q)x)$ 与 $(1-\mu(\mathfrak q)x)(1-\eta(\mathfrak q)x)$。只有
$$
 \mu(\mathfrak q)=-1,\qquad \eta(\mathfrak q)\ne1
$$
成立时可能不同，失败时所有素幂系数相等。这样的 $\mathfrak q$ 的范数必是有理素数 $q$；惰素的范数 $q^2$ 使 $\chi_K(q^2)=1$。因此 $q>3$ 在 $M$ 分裂且在 $K$ 惰。实际 $S_3$ 预解商的三循环来自原射影模三像的三循环；故其 Frobenius 提升在 $E[3]$ 的迹非零。由 R2042 §1 及 R251 引理251.4，此处潜好时可在有限全歧扩张取得保留同一指定 Frobenius 的好约化，剩余域仍为 $\mathbf F_q$，真实整数迹满足 $3\nmid a_q$。因此 $q$ 异于本曲线所有原异常素数（原异常特征处为潜在超奇，在 $q>3$ 的素域上迹零）。从同一原正规化子外陪集读全部层，
$$ \Pi_K\mid a_q,\qquad \Pi_K^2\le4q.$$
潜乘时同一 Tate 半单化在每个 $p$ 给 $\Pi_K\mid q+1$。

若 $q\le X$ 中无目标潜好素，则两列不同的整数范数系数都由某个 $q\equiv-1\bmod\Pi_K$ 的素数整除。各列按有理整数聚合后的绝对值均由 $d_4(n)$ 逐系数控制。对有限 $\Pi_K>1$ 有
$$
 |S_+(X)-S_-(X)|\ll
 X\log^3(2X)\sum_{\substack{q\le X\\ q\equiv-1\bmod\Pi_K}}\frac1q
 \ll X\log^4(2X)/\Pi_K .
$$
这就是 R2042 (6) 的支撑计数，对此处的区间指示也逐项成立。与 (8) 比，或 $\Pi_K\ll H^{\gamma'}\log^4(2X)$，或有真实潜好 $q\le X$。取 $\gamma'<\min(c_3/4,1/8)$（按删素因子的个数再缩小），两支均得 (1)。小 $H$ 可用相同论证把 $X$ 乘足够大的有效常数，或用 R2042 已有的有效式吸收。先取任意有限同商层数子积即可，不预设统一的层数上界。

本检测在 $K=M$ 时 $\mu=1$，在 $J$ 为立方时 $\eta=1$，这两处卷积局部恒等。对本命题中的非立方、非爱森斯坦全范围，$D$ 与 $A$ 仍可同时增长。(1) 给出同一个原输入需要满足的四次尺度，绝对大素数的全曲线界还需要相反方向的输入。



## 完整证明二：立方原点

### A Burgess comparison for the original four-cycle of a rational cube

Let $E/\mathbf Q$ be non-CM with $J=j(E)=t^3$, $t\in\mathbf Q$. Let $K$ be an actual nonsplit-Cartan sign field for an exceptional prime greater than $37$. Let $L$ be the actual nonsplit-Cartan sign field at $3$, and $M=\mathbf Q(\sqrt{-3})$. Thus, writing $B=t^2+12t+144$, the projective image on the original four three-division lines is $D_8$, $L=\mathbf Q(\sqrt{-3B})\ne M$, and all three fields are imaginary. Suppose $K\ne L,M$. Put
$$
 H=\prod_{\substack{q\ge5\\q\mid D_KD_L}}q,\qquad
 \Pi_K=\prod_{\ell>37:\,K_\ell=K}\ell^{b_\ell},
$$
where $D_F=|\operatorname{disc}F|$ and $b_\ell$ is the true highest integral nonsplit-normalizer depth for this same $E$. For every $\epsilon>0$ there is a prime $q\nmid 6D_KD_L$ and an actual potentially-good Frobenius trace $a$ over residue field $\mathbf F_q$ with
$$
   (\chi_K(q),\chi_L(q),\chi_M(q))=(-1,+1,-1),\quad
   q\ll_\epsilon (2H)^{1/2+\epsilon},\quad 3\nmid a,\quad
   \Pi_K\mid a,\quad \Pi_K^2\le4q.                                 \tag{1}
$$
In particular, if at least one of the primes for this $K$ is $1\bmod4$, then
$$
                         D_K\gg_\epsilon \Pi_K^{\,4-\epsilon}.       \tag{2}
$$
There is no condition on the denominator, the class number, the sign of $J-1728$, or the valuation of $J$ at three. The implicit constant is ineffective because a real quadratic $L(1)$ enters the proof. Without a prime $1\bmod4$ the bound in (1) still uses the indicated union $H$.

## The eight quadratic characters

Write $e=\chi_K,\ z=\chi_L,\ h=\chi_M$. They are linearly independent over $\mathbf F_2$. Each is nontrivial, distinct imaginary quadratic fields give distinct characters, and the product of any two is even at infinity whereas the third is odd. On an element not ramified in the three quadratic fields use
$$
 (1-e)(1+z)(1-h).
$$
It is $8$ for the signs in (1) and zero otherwise. Expanding it as a virtual trace gives two degree-four representations
$$
       V_+=1\oplus z\oplus eh\oplus ezh,\qquad
       V_-=e\oplus ez\oplus h\oplus zh .
$$
Only $V_+$ contains the trivial character, with multiplicity one. At $q\ge5$ the character $h$ is unramified. If at least one of $e,z$ ramifies, restricting either group of four characters to inertia gives each of the two signs twice: modulo an unramified factor the list is $1,z,e,ez$. A ramified quadratic character at such $q$ has conductor exponent one. At $2,3$ every possible quadratic conductor divides a fixed power of $6$. Hence on **each** side the product of the four primitive character conductors $Q_i$ is $\ll (2H)^2$, and every individual $Q_i\ll 2H$.

Delete the Euler factors at primes dividing $P=6H$ from both products. At any remaining prime, the traces at all even powers agree, since both dimensions are four. At every odd power the trace difference is the original trace difference. Therefore, if no desired prime occurs through $X$, all local factors through $X$ on the two sides coincide. Their two multiplicative Dirichlet coefficients are then identical for every integer $n\le X$. This statement compares products; division by a possibly vanishing auxiliary analytic function plays no role.

## Short boxes in the two Dirichlet convolutions

Fix $0<\epsilon<1$, put $H_1=2H$ and $X=H_1^{1/2+\epsilon}$. Larger exponents follow by weakening. Take $0<\delta<\epsilon/12$. For each of the seven nonprincipal primitive characters that occur, use its own cutoff $Y_i=H_1^\delta Q_i^{1/4}$. Write $f_i(n)=\chi_i(n)\mathbf1_{(n,P)=1}$. For some $c_\delta>0$, uniformly for $y\ge Y_i$,
$$
 \left|\sum_{n\le y}f_i(n)\right|\ll_\delta y H_1^{-c_\delta},
 \qquad
 \left|\sum_{n>Y_i}\frac{f_i(n)}n\right|\ll_\delta H_1^{-c_\delta}. \tag{3}
$$
For clarity the absolute convergence in the second bound is that of the integral of partial sums after summation by parts; the character series itself converges conditionally. Choose a fixed integer $r>2/\delta$. The Burgess bound with a freely small $\xi>0$, before imposing $y\ge Y_i$, gives
$$
 \left|\sum_{n\le y}f_i(n)\right|
  \ll_{\xi,r}\tau(P) Q_i^{(r+1)/(4r^2)+\xi} y^{1-1/r}.             \tag{4}
$$
Indeed inclusion-exclusion over $d\mid P$ costs at most $\sum_{d\mid P}d^{-(1-1/r)}\le\tau(P)$, applying (4)'s primitive-character bound at the actual lengths $y/d$. It has no lower threshold on those lengths. The odd part of a quadratic fundamental conductor is squarefree. In the possible $8$-part case, separate the boundedly many classes modulo $8$; on each, the primitive odd character is a unit factor times a translate of the same character. If the odd part is one, use the bounded partial sums of the fixed character instead. For lengths exceeding the primitive modulus one can drop whole periods, so the estimate continues to hold. In (4) the relative saving at $Y_i$ is $H_1^{-\delta/r}Q_i^{1/(4r^2)+\xi}\tau(P)$. Using $Q_i\ll H_1$ and $\tau(P)=H_1^{o(1)}$ gives (3), including its tail by integration of the full power $y^{1-1/r}$. [Burgess, *On character sums and L-series II*](https://doi.org/10.1112/plms/s3-13.1.524). [Hasanalizade, Lin, Luna Martínez, Martin and Treviño, *Explicit Burgess inequalities for cubefree moduli*, introduction and Theorem 1.1](https://personal.math.ubc.ca/~gerg/papers/downloads/EBICM.pdf).

Sum the negative Euler product coefficients through $X$ by writing $n=n_1n_2n_3n_4$. The contribution with $n_i\le Y_i$ for all four is $O(\prod_iY_i)=O(H_1^{1/2+4\delta})$, using the conductor product bound. In the rest, partition according to the first $i$ with $n_i>Y_i$. Once the other three coordinates are fixed with product $m$, sum over $Y_i<n_i\le X/m$. If nonempty, (3) bounds the entire sum by $O_\delta((X/m)H_1^{-c_\delta})$. The three harmonic sums cost $O(\log^3(2X))$. This yields
$$
      \sum_{n\le X}a_-(n)=O_\epsilon(XH_1^{-c_1})
$$
for some $c_1>0$.

On the positive side truncate the three nontrivial variables at their respective $Y_i$ by the identical first-large-coordinate argument, this time permitting one of the other three variables to carry the deleted trivial character. For each remaining triple with product $m$ sum the principal variable exactly up to a bounded arithmetic error:
$$
 \sum_{n\le X/m}\mathbf1_{(n,P)=1}
       =\frac{\varphi(P)}P\,\frac Xm+O(\tau(P)).
$$
For sufficiently large $H_1$ the product of the three cutoffs is $O(H_1^{1/2+3\delta})<X$, so there is no lost boundary in the product of the three harmonic sums. The total counting error is $O(\tau(P)H_1^{1/2+3\delta})$. Restore each nontrivial full $L^{(P)}(1,\chi_i)$ using (3); the other truncated factors are $O(\log X)$ and the restored factors obey the same bound. Consequently
$$
 \sum_{n\le X}a_+(n)
 =X\,\frac{\varphi(P)}P
      L^{(P)}(1,z)L^{(P)}(1,eh)L^{(P)}(1,ezh)
      +O_\epsilon(XH_1^{-c_2})
$$
for some $c_2>0$. Each displayed primitive $L(1)$ is positive and satisfies Siegel's lower bound $\gg_\lambda Q_i^{-\lambda}$ for arbitrary $\lambda>0$. Removing the Euler factors loses at most the positive multiplicative factor $\prod_{q\mid P}(1-1/q)=H_1^{-o(1)}$ per factor. Hence the leading coefficient exceeds both power-saving errors for large enough $H_1$. Increasing the implicit constant handles bounded $H_1$, since finitely many triples of fields then occur and their desired quadratic character class contains primes by Dirichlet's theorem. The equality of the two coefficient sums forced in the absence of a desired prime is impossible. This proves the prime-size estimate in (1).

## The original trace and all its same-field depths

At the prime obtained, $h(q)=-1$ gives $q\equiv2\bmod3$. In $\mathrm{PGL}_2(\mathbf F_3)$ the determinant square class agrees with the permutation sign on the four lines. Any chosen Frobenius lift maps inside the nonsplit Cartan by $z(q)=+1$. This Cartan is cyclic of order four projectively; its odd permutations are precisely its generators. Thus the lift is a genuine four-cycle. A trace-zero invertible $2\times2$ matrix in characteristic three has scalar square by Cayley–Hamilton and cannot give this projective order. Potential multiplicative reduction at $q$ is impossible: its Tate semisimplification up to a quadratic twist has two distinct mod-three eigenvalues $1,q$, so its projective Frobenius has order two. These conclusions hold on each chosen lift even when the entire three-division field ramifies at $q$, since only the quadratic characters were used to select $q$.

At the resulting potentially good prime choose a finite totally ramified good-reduction extension preserving the chosen Frobenius lift. Explicitly, modulo the kernel of inertia on a Tate module of residue characteristic different from $q$, the lift generates a closed section of the residue Galois group. Its preimage cuts out a finite totally ramified extension, unramified on that Tate module, where good reduction follows by Néron–Ogg–Shafarevich. The special fiber over $\mathbf F_q$ has a single integral trace $a\not\equiv0\bmod3$. This $q$ cannot be any exceptional prime $\ell>37$ of $E$, since the original potentially supersingular elliptic curve there has trace zero on its good special fiber over the prime field. In particular the exceptional primes were never added to $P$. At each highest normalizer level $\ell^{b_\ell}$ with original sign $K$, the signed Frobenius, having $e(q)=-1$, lies in the semilinear outside coset and has trace zero modulo $\ell^{b_\ell}$. This follows over the integral unramified quadratic Cartan from the matrix of multiplication composed with conjugation. Thus $\Pi_K\mid a$. Hasse now gives (1). [Original four-cycle, same-residue-field good model and the two different Cartan signs](R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [Same-field integral depths](R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

Finally, for any exceptional $p\equiv1\bmod4$ with this sign $K$, put $t=a_0/b$ in lowest terms. R1927 identifies $K=\mathbf Q(\sqrt{-|a_0-12b|(a_0^2+12a_0b+144b^2)})$. Every $q\ge5$ ramified in $L$ has odd valuation in $a_0^2+12a_0b+144b^2$ and does not divide $a_0-12b$: the common factors divide $432$, since $b$ is coprime to both. This $q$ ramifies in $K$. Hence $H\le D_K$, proving (2) by shrinking the exponent in (1). All exceptional primes $1\bmod4$ of the same curve have this same field by the numerator formula, although (2) also includes any other same-field depths. The case $K=L$ cannot be inserted in the sign test, which requests opposite values on these characters. The unrestricted growth of $H$ and the isolated exceptional prime remain open. [R1927](R1927-original-denominator-squareclass-law-and-integral-entanglement.md). [Prior four-cycle bound $p^2<44d_K$](R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md). [Two- and four-division comparison using the different field $k(E[2])$](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md).
