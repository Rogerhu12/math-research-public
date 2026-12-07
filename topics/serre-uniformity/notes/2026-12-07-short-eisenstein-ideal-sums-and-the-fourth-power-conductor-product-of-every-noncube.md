# 固定爱森斯坦格的短理想和与任意非立方原点的四次导子乘积下界

设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Q^\times$ 非有理立方。固定同一曲线的一个实际非裂 Cartan 正规化子二次域 $K\ne M=\mathbf Q(\zeta_3)$，写 $D=|\operatorname{disc}K|$，并令
$$
 A=\prod_{\substack{q\ge5\\3\nmid v_q(J)}}q,\qquad H=10+DA .
$$
分子和分母中的赋值均计入。记 $\Pi_K$ 为同一 $K$ 的异常 $p>37$ 在各自最高实际整正规化层的素数幂之积。则对每个 $\epsilon>0$ 有**有效**的、独立于 $E,K$ 的常数使
$$
 \Pi_K^2\ll_\epsilon(DA)^{1/2+\epsilon}.\tag{1}
$$
因而 $p\nmid A$ 时 $DA\gg_\epsilon p^{4-\epsilon}$；$p\mid A$ 时 $D(A/p)\gg_\epsilon p^{3-\epsilon}$。特别，任一固定非爱森斯坦商域上，全部有理非立方原点必须有 $A\gg_{K,\epsilon}p^{4-\epsilon}$。本结论对一般 $K$ 留有 $DA$ 随 $p$ 增大的情形。

[R2042 §1–2](../results/R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md) 已在同一范围得指数 $3/4+\epsilon$。这里以固定六角格中全部主理想的短和替换其乘积在临界线的估计，保留原模三预解式、全部最高层、原分母污染处理。下文证明所用复合模短和，不假设变化域或一般形状上已有同样的 Burgess 定理。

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
[R251 引理251.2及(251.15)、(251.20)](../results/R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md) 对此精确六阶非实角色给任意 $\gamma>0$ 的有效下界 $|L_M(1,\xi)|\gg_\gamma H^{-\gamma}$，并给每一删素乘积的对应下界。其原无零区域见 [Thorner–Zaman, Theorem 3.1](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf)。$\mu$ 可以是真实二次号，但它只出现于无主项的一侧。用主项的绝对值，取 $\gamma$ 小于 $c_3$ 所需的固定倍数，得对每个充分小 $\gamma'>0$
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

