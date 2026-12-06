# R2031：原非平方分母的单素数窗口越过环类长度障碍

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。对原 $K=\mathbf Q(\sqrt{-3})$、有理立方 $J$，若分母平方自由部分为一个 $q\equiv1\bmod4$ 的素数且 $q\le p^{1+1/10000}$，则异常素数 $p$ 有绝对界。其余分母的偶赋值及分子没有大小限制。原 Tate 条件强迫 $q\ge3p-1$，故本条处理的是此前 $R<p$ 窗口实际未触及的非平方分母范围；不宣称该范围有已知全局异常例。


2026-12-07（UTC+8），Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$p>37$ 为原异常素数，$K=\mathbf Q(\sqrt{-3})$ 为原非裂 Cartan 商域。设 $J=j(E)\in\mathbf Q^{\times3}$，其既约正分母的平方自由部分恰是一个素数 $q$。若
$$
 q\equiv1\pmod4,\qquad q\le p^{1+1/10000},
$$
则 $p$ 绝对有界。分母内任意偶赋值、分子大小及 $v_p(J)$ 均不另设界。R2003 已排 $p\equiv5\bmod12$，$p$ 在 $K$ 惰，所以以下只处理 $p\equiv11\bmod12$。R15 的原 Tate 惯性给 $p\mid v_\ell(J)$、$\ell\equiv\pm1\bmod p$ 对每个分母素 $\ell$。其真 Frobenius 在 $\ell\equiv1\bmod p$ 时射影标量，在 $\ell\equiv-1\bmod p$ 时为有两个有理本征线的对合，分别在 Cartan 内、外。因此 $\ell\equiv(-3/\ell)\bmod3p$，特别 $q\ge3p-1$。这里平方自由部分指保留奇赋值素数的乘积；其余分母素可任意大。

## 原角色与三个同点的非零目标

记 $N=p+1,\ M=N/3,\ \delta=\chi_{J-1728}|_K$。$p\equiv11\bmod12$，$J$ 是立方，原惯性为满 $C_N$（R66）。取真实本原旋转 $\lambda$。以 $\xi_q=(\cdot/q)$ 为实二次 Dirichlet 角色，$\xi_{q,K}=\xi_q\circ N_{K/\mathbf Q}$。对 $r=1,3,9$，恰有
$$
 \delta\lambda^{3r}=\chi_d|_K\,\xi_{q,K}\,\chi^r,\qquad
 \delta\lambda^{-3r}=\chi_d|_K\,\xi_{q,K}\,\chi^{-r},\qquad d\in\{1,-1\}.
 \tag{1}
$$
其中 $\chi$ 是同一个仅在 $p$ 分歧的精确阶 $M$ 环类角色。验证只须在[整立方原式](../notes/2026-12-07-the-original-eisenstein-rotation-cube-and-the-entire-third-neighbor-disc.md)及[平方分母证明](../notes/2026-12-07-varying-cubic-twists-in-the-same-original-supersingular-discs.md)中改动 $q$。因 $v_q(J-1728)$ 奇，$\delta$ 的二次惯性非平凡（$K/\mathbf Q$ 在 $q$ 未歧），而 $\lambda$ 在分母素处惯性平凡。$\xi_{q,K}$ 在上述惰或裂的 $q$ 处均给唯一二次惯性；惰处用未歧范数在剩余单位上满射。故其乘积无歧。其余分母素为偶赋值，亦无歧。$q=1\bmod4$ 使 $\xi_q$ 的导子正好为 $q$，不改已付的二处惯性；在 $p,3$ 也未歧。$K$ 类数一，固定 $p$ 单位和二处惯性后，不再有处处未歧的差角色。有理主 idèle 上平凡，原 $\chi(\sqrt{-3}\bmod p)=-1$ 保留。$r$ 为奇数，有限二次角不受 $r$ 改变。

因此原六层真母形式在两个因子上分别是
$$
    \operatorname{AI}\big(\psi_d\,\xi_{q,K}\,\chi^{\pm r}\big).
$$
$\operatorname{AI}(\psi_d\chi^{\pm r})$ 的平凡中央角色、正根号及水平 $N_dp^2$ 由整立方证明给出，$N_d=36$ 或 $144$。素于水平的实二扭的根数相乘因子为 $\xi_q(-N_dp^2)=+1$，新水平为 $N_dp^2q^2$。这还直接说明为何不能在同一证明中任意删除 $q\bmod4$ 的假设。

## 模 $p$ 射线上的真二次字符

分解 Eisenstein 整数 $\alpha=t\beta$，$\beta$ 为可见方向（有理整数坐标互素，按单位及固定 primary 约定取代表）。同一 Mellin 对称公式和原始 $K$-系数轨平均如平方分母稿，指数核现在是 $\exp(-c_dN\mathfrak a/(pq))$，$c_d=2\pi/\sqrt{N_d}$。有理标量 $t$ 上新角恒一，只剔除 $q\mid t$。单位方向给正主项
$$
 \frac{\pi}{\sqrt3}\,(1-\chi_{-3}(p)/p)(1-\chi_{-3}(q)/q)
     +O((pq)^{-1/2})\gg1 .
$$
可以逐个用 $2,p,q$ 的有限包含排除；常数绝对。非单位方向的真实新增权是 $\xi_q(N\beta)$。剩余权是 $1/|\beta|$ 乘固定角函数、模固定整数 $B_0$ 的函数（来自 $d$, primary 及单位选择）及
$$
 F(v)=\sum_{(t,2pq)=1}\chi_{-3}(t)e^{-vt^2}/t,\quad
 v=c_d|\beta|^2/(pq).
$$
在各二进壳上 $|F(v)|+|vF'(v)|\ll1$，$v\gg1$ 时指数衰减；由对 $2,p,q$ 的至多八项包含排除与 $\chi_{-3}$ 有界部分和求和分部即得。固定角函数按扇形积分分部，径向函数按半径分部；在 $H\le|\beta|\le2H$ 处，有符号计数的上界乘 $O(1/H)$ 即可。计数区域只须圆盘与半角不超过 $\pi$ 的扇形的交（可用两个凸集的差）。

取 $\tau=1/1000,\ H_0=q^{1-\tau}$。在 $H\le H_0$ 的壳保留 R726、R1954 及平方分母稿原来的小球、中壳、低阶/高阶的绝对值证明。新角绝对值至多一。该证明中单位射线已单列，所有与指数尺度有关的面积项原为
$$
 p^{o(1)}\sum_H (H/p)e^{-cH^2/(pq)}.
$$
在此截断下其上界是 $p^{o(1)}H_0/p=o(1)$；小球对数节省、中壳秩界和 $e^{-\sqrt{\log p}}$ 误差不变，$F$ 的固定坏素个数还使其一致为 $O(1)$。这一截断是使用旧绝对估计的唯一处。$H>\sqrt{pq}\log^2p$ 可由指数核直接舍去。

对于每个非零模 $p$ 的一维 $\mathbf F_p$ 子空间，取其在 $\mathbf Z[\zeta_3]$ 内的逆像格 $\Lambda$，指数 $p$。每个固定原始系数轨在该射线的归一化 Ramanujan 权 $c_\Lambda$ 满足
$$
 \sum_{\Lambda}|c_\Lambda|\ll 81\,2^{\omega(p+1)}=p^{o(1)}. \tag{2}
$$
确实 $\beta\mapsto\bar\beta/\beta$ 把 $p+1$ 条射线与范数一群双射；在原始阶 $m=M/(M,r)$ 上，阶 $o$ 的归一化 Ramanujan 和绝对值至多 $1/\varphi(o)$，且只在平方自由 $o$ 非零。每个商群元素的原像数 $N/m=3(M,r)\le27$。若 $3\mid m$ 需分成两个固定模三符号的 $K$-轨，则三初部分只在阶至多三有贡献，至多再付三倍。故只须对每一射线一致给出幂节省。

## 每个原射线的长壳

下证对 $H_0\le H\le\sqrt{pq}\log^2p$，每个上述凸区域、每个固定 $B_0$ 剩余类、每条 $\Lambda$ 都有
$$
 \left|\sum_{\substack{\beta\in\Lambda\ \mathrm{visible}\\
        \beta\bmod p\ne0}}\xi_q(N\beta)\right|
 \ll \frac{H^2}{p}\,q^{-\tau+o(1)}.                \tag{3}
$$
和式仅在该壳和指定区域内取。取平面 Gauss 约化整基 $b_1,b_2$，平行四边形面积 $p\sqrt3/2$，夹角正弦有绝对正下界，$|b_1|\le|b_2|$ 且 $|b_1|^2\le p$。写 $\beta=x b_1+y b_2$。设 $L_i=H/|b_i|$，有 $L_1L_2\asymp H^2/p$。短轴 $y=0$ 唯一可能可见向量为 $\pm b_1$，其长度远小于 $H_0$。对原环境坐标的可见条件，先在格基要求 $(x,y)=1$，再去掉 $\beta\in p\mathcal O_K$；两者与原条件等价，因为格行列式为 $p$。删除的非零点数 $\ll H^2/p^2$（$H<p$ 时为空，在 $H$ 与 $p$ 可比处同样按绝对常数），足以吸收。计算时全程可删 $y=0$。

对格基互素性作 Möbius 反演。$d>q^\tau$ 的项用绝对值。在 $y\ne0$ 的膨胀回缩格上有 $O(L_1L_2/d^2)$ 个点：若有点，则 $L_2/d$ 至少为一绝对正量，横、纵坐标界分别为 $O(L_i/d)$。因此这一尾为 $O(L_1L_2 q^{-\tau})$。对 $d\le q^\tau$ 置 $L'_i=L_i/d$，$L'_1L'_2\gg q^{1-4\tau}$；$q\nmid d$，除去 $d$ 不改二次角。在每个固定剩余类上对 $(x/d,y/d)$ 的要求仍是有限个模 $B_0$ 类。

若 $L'_1\ge q^{1/2+4\tau}$，沿每个非零纵坐标对横坐标求和。$|y/d|\ll L'_2\ll\sqrt q\log^2p<q$，故模 $q$ 非零。$N(b_1)$ 在 $q$ 不为零且 $Q(x,y)=N(xb_1+yb_2)$ 的判别式为 $-3p^2$。因此每行是非退化二次多项式的二次特征和；固定剩余等差类只改参数，步长素于 $q$。整周期和绝对值一，非平凡加性扭的 Weil 界 $O(\sqrt q)$（在 $\mathbf F_q$ 上对平方自由二次多项式），傅里叶完成给每行 $O(L'_1/q+\sqrt q\log q)$。有 $O(L'_2)$ 行；故总界 $\ll L'_1 L'_2 q^{-4\tau+o(1)}$。

若 $L'_1<q^{1/2+4\tau}$，则 $L'_2\gg q^{1/2-8\tau}$。在任一固定剩余类中用边长 $s=\lfloor q^{9/20}\rfloor$ 的坐标方格覆盖，所需 $O(L'_1L'_2/s^2)$ 格。每个凸区域与方格相交仍凸，含于半径 $2s$ 的盘。固定同余类的平移仍可用齐次二元型：将 $B_0 x+c$ 写成 $B_0(x+c')$ 模 $q$，取 $B_0c'\equiv c\bmod q$ 的整提升，将求和区域平移；乘 $B_0^2$ 不改二次角。二元型行列式素于 $q$。Heath–Brown 的 Theorem 3 取 $r=4$，范围 $q^{3/8}\le2s\le q^{13/24}$，给每格
$$
 O_\epsilon\big(s^{2-1/4}q^{3/32+\epsilon}\big)
      =O_\epsilon\big(s^2q^{-3/160+\epsilon}\big).
$$
删去 $y=0$ 的代价 $O(L'_1)$ 也被吸收。对 $d\le q^\tau$ 按 $(L'_1L'_2)=(L_1L_2)/d^2$ 求和，合两情形与 Möbius 大尾，即得 (3)。这里是素模数 $q$，单行 Weil 界没有关于复合模数的假设。

最后，(2)、(3) 和 $H$ 壳权 $O(1/H)$ 给长壳总贡献
$$
 \ll p^{o(1)}\frac{\sqrt{pq}}p\,q^{-\tau}
      =p^{o(1)}\sqrt{q/p}\,q^{-\tau}=o(1).
$$
故每个所需真系数轨平均都被有理标量正主项支配。Shimura 临界值的共轭与 Kato 的 CM 秩零结果逐轨给 (1) 的两因子非零和三个相应实际旋转分量全零。原 $p$ 盘只用 $J=t^3$、$p$ 不在分母及真实三个标记；(1) 不改变该盘。由[固定六层三个 Fourier 槽的证明](../notes/2026-12-07-varying-cubic-twists-in-the-same-original-supersingular-discs.md)末节所链接的同一 Picard–Fuchs 结果式，非堆栈、$0$、$1728$ 三种盘均给矛盾。结论只对所列变化素数 $q$ 与同一原 $\chi$ 成立；不对任意多个分母素、任意大小的 $q$ 或变化的原 $K$ 给界。

二元型边界的原始出处为 D. R. Heath-Brown, *Small solutions of quadratic congruences, and character sums with binary quadratic forms*, Mathematika 62 (2016), 551–571, Theorem 3。[作者原稿](https://arxiv.org/abs/1411.4816) · [期刊 DOI](https://doi.org/10.1112/S0025579315000364)
