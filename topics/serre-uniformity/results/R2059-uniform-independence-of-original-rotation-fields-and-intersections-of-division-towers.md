# R2059：原旋转三次域的统一线性独立与两座完整除法塔

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。

## 全部量词

存在绝对常数 $C_1,C_2$，同时满足下列断言。

1. 固定任意非 CM $E/\mathbf Q$ 及任一原非裂 Cartan 二次商域 $K$。对每个原异常 $s>37$、$3\mid s+1$ 且商域为 $K$ 的素数，取实际最低旋转三次角 $\theta_s:G_K\to\mathbf F_3$。对任何有限支撑非平凡关系 $\sum_s b_s\theta_s=0$，有
   $$\prod_{b_s\ne0}s\le C_1.$$
   常数不依赖参与素数的个数、$E,K$、高度或任何分歧支撑。
2. 对同一条任意非 CM $E/\mathbf Q$ 和任意不同素数 $p,r>37$，若 $pr>C_2$，则
   $$\mathbf Q(E[p^\infty])\cap\mathbf Q(E[r^\infty])/\mathbf Q$$
   是阿贝尔扩张；这里包括完整素数幂塔，而非只含首层。
3. 若允许不同原二次商域，令 $K_*$ 为有限集 $T$ 内全部二次商域的合成。只要 $T$ 中的每一素数充分大且为 $2\bmod3$，它们的实际旋转 $S_3$ 域在 $K_*$ 上的合成次数恰为 $3^{|T|}$。
4. 在 R2058 的同一个原混合六分点平面上，一条固定 $E$ 至多有一枚充分大的异常素数；准确假设及两种三进深度见 §6。

这四项均未排除首枚孤立异常。它们也不说明两座只有阿贝尔交的异常塔不存在。全题的绝对异常素数界仍需独立的原点消费。

以下给完整证明；§1–4先证第二项，§5加强其高度估计，§6给原混合族消费，§7证第一、三项。

## 1. 一对相反奇偶的有限主系总有真秩零形式

令 $N=pr$，$\alpha,\beta$ 分别为 $\mathbf F_p^\times,\mathbf F_r^\times$ 的乘法角，$\alpha^2\ne1,\ \beta^2\ne1$，$\alpha(-1)\beta(-1)=-1$。记定模 $N$ 的本原角 $\chi=\alpha\beta$、$\omega=\chi^{-2}$；$\omega$ 在二素处均本原而且偶。空间 $S_2(\Gamma_0(N),\omega)$ 全由新形式组成。令 $f$ 遍历首系数一的新形式，$g=f\otimes\chi$。在 $v=p,r$，$f$ 的导子指数一且中心分歧，故局部为一条未歧角和一条限制到单位为 $\omega_v$ 的主系；$g$ 的惯性两角恰为 $\chi_v,\chi_v^{-1}$，不同且都非平凡。其余有限位未歧，$g$ 中心平凡、真水平 $N^2$。每一分歧位的局部根号为 $\chi_v(-1)$（互逆酉角色 Gauss 因子乘积），无穷根号 $-1$。故全局根号为 $+1$。精确中央式为
$$L(g,1)=2\sum_{(n,N)=1}\frac{\lambda_f(n)\chi(n)}{\sqrt n}e^{-2\pi n/N},\qquad \lambda_f(n)=a_n(f)/\sqrt n.$$
这是将权二 Mellin 积分在 $1/N$ 切开并用中心正号功能方程所得；分歧两位的实际 Euler 因子同为一。

取谐权 $1/(4\pi\langle f,f\rangle)$。Petersson 在 $m=1$ 给 $\sum_f^h\lambda_f(n)=\delta_{1,n}+O(\sqrt n\,N^{-3/2})$，误差为绝对一致常数。具体地，模数 $c$ 为 $N$ 的倍数，$|J_1(t)|\le t/2$，而 $|S_\omega(1,n;c)|\le\tau(c)\sqrt c$。后者由 CRT 在不整除 $N$ 处用经典 Weil 界；在 $\ell=p,r$ 的一次模数上用乘法 Kummer 角与 $e((a x+b/x)/\ell)$ 的两简单极点 Weil 界 $2\sqrt\ell$（$a,b$ 均为单位）。对 $\ell^t,\ t\ge2$，乘法角只模 $\ell$，在每个剩余类上常值。若 $t=2s$，按模 $\ell^s$ 及其提升求和，只有 $a x^2=b\bmod\ell^s$ 两个或零个类留下，各贡献至多 $\ell^s$。若 $t=2s+1$，先同样筛至 $a x^2=b\bmod\ell^s$，每个幸存类最后一位给非退化二次 Gauss 和，绝对值至多 $\ell^s\sqrt\ell$，因为 $\ell$ 奇且 $b$ 单位。于是 $\sum_{N\mid c}\tau(c)c^{-3/2}\le4N^{-3/2}\zeta(3/2)^2$。权二及任意 Dirichlet 特征的确切 Petersson 归一见 [Kowalski–Michel–VanderKam §3.1，式(3.5)](https://people.math.ethz.ch/~kowalski/rankin-selberg.pdf#page=8)。加到中央式得
$$\sum_f^h L(f\otimes\chi,1)=2e^{-2\pi/N}+O(N^{-1/2}).$$
因此 $N$ 充分大时每一对上述角色都有一项 $L(g,1)\ne0$。Kato 的秩零定理给同一形式的 $A_g(\mathbf Q)$ 有限。这里只对相反奇偶给此结论。[Kato §14](https://www.numdam.org/item/AST_2004__295__117_0/)。

## 2. 同一原尖的二变量首系

在真正共同 $S_3$ 情形，$p,r\equiv2\bmod3$。Furio–Lombardo 定理1.5给原两素像均为全正规化子。$X_G$ 取两线性正规化子对同一 $S_3$ 商的纤维积（同商的自同构内），故有原有理点 $P$，且含中心、行列式满。令两处射影旋转 $C_s=\mathbf F_{s^2}^\times/\mathbf F_s^\times$，$s=p,r$，择相容三阶角 $\kappa_s$。两主系限制至相应 $C_s$ 是正则表示。在两个相匹配的非平凡三转角上取一对相反角张量及其共轭张量，外反射交换它们，所以有一条 $G$ 不变线。将 $\kappa_r$ 取逆若有必要，可令这两项分别为 $++$ 与 $--$。由上一节，它们的反射不变组合给 $X_G$ 上真实秩零的 $A_g$ 分量。该组合之外的零角成分不用于首系。

若原 $J$ 有分母素 $\ell$，两次 Tate 论证给 $\ell>\max(p,r)+1$、$N\mid v_\ell(\operatorname{den}J)$。两素均势好于自身，故 $\ell\notin\{p,r\}$。在同一未歧扩张取真实尖及 $T=q_E^{1/N}$，$v_\ell T\ge1$。有理尖除子、Manin–Drinfeld 和良约化形式核给每个秩零分量上 $[P]-[c]$ 的像为零。固定满标架和一个嵌入。记 $d_s$ 为非平方、$\tau_s^2=d_s$、$\zeta_s$ 为该尖一个固定的本原 $s$ 次根。在共同剩余域定义
$$F_{s,\pm}(u)=\sum_{x^2=d_s+u}\kappa_s([x+\tau_s])^{\pm1}\zeta_s^x,\qquad u\in\mathbf F_s^\times.$$
两局部有限主系自由直线模型的归一见 [R2056 的同一尖证明](../notes/2026-12-07-an-absolute-bound-for-every-original-two-division-field-equal-to-the-rotation-cubic-quotient.md) §二。对于 $\alpha$，有限坐标是 $\alpha(x^2-d_p)^{-1}\kappa_p([x+\tau_p])^{\pm1}$，$\infty$ 系数一；标准反射作用以 $\alpha(-1)$ 交换两向。$r$ 同理。实际两反射只另带一个与 $\alpha,\beta$ 均无关的三单位 $\eta$。两符号之积是 $-1$。故令
$$S(u,v)=F_{p,+}(u)F_{r,+}(v)-\eta\,F_{p,-}(u)F_{r,-}(v),$$
则对上一节的全部角色，$S$ 在 $(\alpha,\beta)$ 上的乘法 Fourier 系数模 $\ell$ 为零。理由是两 Whittaker 首频乘积就是全微分该首系，$\ell$ 不整除两有限群阶数、两归一 Gauss 和为单位；规范 $g(z/N)$ 平移的整格、有限群不可约性及零积分除 $T$ 同 R2056。特别不需假设两处任何一个给定的环面 Gauss 周期为单位。

$D(u,v)=S(u,v)-S(-u,-v)$ 因而属于“$p$ 处角色平凡或二次”与“$r$ 处角色平凡或二次”两个函数子空间之和。对每个 $s>37$ 和每个 Legendre 符号均有 $u$ 使 $d_s+u,d_s-u$ 同为非平方：展开三个二次角的指示函数、唯一三次和用 Hasse 界并删 $0,\pm d_s$，计数至少 $(s-3-2\sqrt s)/8-3>0$。取 $p$ 端这两种符号的两行，在其上 $D$ 恒零，行的系数矩阵 $\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$ 可逆；所以原有的两个任意 $v$ 系数实际都在平凡、二次两角张成空间。再取 $r$ 端两种符号的空列，得到 $D=0$。

不妨令 $p=\max(p,r)$。取 $v=-d_r$，此处 $F_{r,\pm}(v)=1$。若 $u=x^2-d_p$、$2d_p-x^2$ 为非平方，则 $F_{p,\pm}(-u)=0$，故
$$b\zeta_p^x+b^{-1}\zeta_p^{-x}=\eta\,(b^{-1}\zeta_p^x+b\zeta_p^{-x}),\qquad b=\kappa_p([x+\tau_p]).$$
对固定非平凡三单位 $b$，满足上述两条件的 $x$ 有 $p/6+O(\sqrt p)$ 个，常数绝对。具体将两个指示函数展开；几何上 Lang 三角是范数一环面坐标 $(x+\tau_p)/(x-\tau_p)$ 的三阶 Kummer 沿 $\mathbf P^1$ 拉回，只有 $\pm\tau_p$ 处分歧；二次角有另外两个几何根 $\pm\sqrt{2d_p}$，互不相交。每个非主项几何非平凡，仅至多四点温分歧，Weil 界一致。去 $x=0$ 和退化点只损常数。因此 $p$ 足大时取两个不同的 $x$，其 $\zeta_p^{2x}$ 残值不同。显示式为一个一次多项式，两个系数只可能在 $b^4=1$ 时同时为零，而 $b$ 阶三。矛盾。遂 $J$ 整。

## 3. 两个变化水平中的同一个 Siegel 单位

非零 $s$ 协向量线 $l$ 的稳定子有一个逐点固定代表向量的外元，其射影三商是一个换位，作为该线的颜色。每种颜色有 $(s+1)/3$ 条线，此等变着色在向量与协向量间只差行列式标量。取所有颜色相等的原始 $N$ 阶标记
$$a=v_p/p+v_r/r,\qquad v_s\ne0,$$
并令 $U$ 为相应 Siegel 函数 $g_a^{12N}$ 的积。该集合 $G$ 稳定，$U$ 在 $\mathbf Q(X_G)$ 上；$N=pr$ 非素数幂，$U$ 及其逆整于 $\mathbf Z[j]$，正如 R2056 §三，故 $|U(P)|=1$。[Bilu–Parent §4.1](https://arxiv.org/abs/0907.3306)。

在任一实际阿基米德尖，以 $\delta=1$ 或 $0$ 表示两条竖线的颜色相同或不同，写 $t_s=(s+1)/3$。当两首坐标 $i\bmod p,j\bmod r$ 均非零，每对出现 $A=3t_pt_r-t_p-t_r+\delta$ 次。当仅 $i=0$，每个 $j$ 的个数为 $(p-1)(t_r-\delta)$；当仅 $j=0$ 时对称；两者皆零有 $(p-1)(r-1)\delta$ 项。利用 $\sum_{i\bmod m}B_2(i/m)=1/(6m)$ 及 CRT，有
$$\sum_a B_2(\{a_1\})=\frac{(p^2-1)(r^2-1)}{6pr}\,(\delta-1/3).$$
于是绝对值 $\gg N$，覆盖每一个尖。各非零首坐标 $l/N$ 出现次数至多 $N$，故令 $L=2\pi\Im\tau\ge\pi\sqrt3$，两竖串以外的全部对数尾绝对值 $\ll N^2/L$，由 $\sum_{l,k\ge1}e^{-kLl/N}/k\le N\zeta(2)/L$。首坐标零时，若匹配，这一整列的常数因子绝对值乘积为 $\Phi_{pr}(1)=1$；其余起自深度一，总余量 $\ll N e^{-L}$。零对数等式给 $L^2\ll N$，从而 $h(J)\ll\sqrt N$。两个异常的 Cartan 二次商域相同，故 [R1838 §1 式(1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 用 $d_T=2,\ P_T=N$ 给 $N\ll h(J)+1$。二式合并即得绝对乘积界。

## 4. 从三商回到两条完整除法域塔

对任意有限共同商 $G$，若某一端残像满，Serre 提升给该端 $\mathrm{SL}_2(\mathbf Z_s)$；该群完美（上下幺幂由与对角单位的交换子生成）。如果另一端残像为正规化子，其全部有限商均可解；若两端都满，可能的非阿贝尔简单成分分别只有 $\mathrm{PSL}_2(\mathbf F_p)$、$\mathrm{PSL}_2(\mathbf F_r)$，其阶不同。因此 $G$ 可解，并在满像一端经行列式，故阿贝尔。

以下两端均为全正规化子。设 $P,R$ 分别为两端主同余核在 $G$ 的像，它们是正规 $p$ 群及 $r$ 群且交平凡。$P$ 单射到 $G/R$，后者为线性 $N_r$ 商。若 $P\ne1$，其像在 Cartan 的循环像中（指数至多二）。真实 $r$ 惯性在 $\mathbf F_{r^2}^\times$ 内的指数是 $1$ 或 $3$，故 $p$ 整除 $G/R$ 中 $r$ 惯性像的阶；但原 $r$ 势好，整个 $T_p(E)$ 在 $r$ 的惯性阶属于 $\{1,2,3,4,6\}$，矛盾。对称地 $R=1$，所以 $G$ 已是两首层的公共商。[Furio–Lombardo v2 定理3.1证明中关于一般正规化子的局部计算](https://arxiv.org/html/2305.17780v2#S3.SS1)。

记 $B$ 为 $N_p$ 中线性 Cartan 的循环像，外生成元阶二，作用为 $x\mapsto x^p$。$B$ 的所有 $\ell\ge5$ 部均由原 $p$ 惯性给出（指数一或三），而 $T_r(E)$ 在 $p$ 惯性阶至多六，故无此部；整个二部也必由惯性给出，阶至多四。如果导群含三部，外元必在其三部非平凡，去掉 $B$ 中的素于三部分及三次幂，得到 $S_3$ 商。这在两端都杀中心，正是第二、三节已界定的同一真实旋转三商。

若导群无三部而仍非平凡，则 $B$ 的二部阶四且外元反演；去掉三部后得 $D_8$ 商。这个商在 $r$ 侧也必须由其 Cartan 映到唯一循环四旋转群：像为指数至多二的循环群，在 $D_8$ 中只有该选择。因此 $p,r\equiv3\bmod4$，两端的整个标量群都在此商中消失，因为标量是各自 Cartan 中的 $(s+1)$ 次幂且 $4\mid s+1$。在 $p$ 端，该商的阶四旋转来自 $p$ 惯性；在 $r$ 端，$p$ 处的势好有限惯性至多阶六，射影后其中心对合 $[-1]$ 平凡，阶只可能为 $1,2,3$。矛盾。由此，绝对乘积界以外，所有有限共同商阿贝尔，证明完整塔的结论。
## 5. 同一单位在每个原尖的对数高度

上面的 $h(J)\ll\sqrt N$ 还可加强到 $h(J)\ll1+\log N$。这一步保留原来的颜色匹配，不假设 $p,r$ 可比。下文用复 Tate 参数 $q=e^{2\pi i\tau}$，$L=-\log|q|\ge\pi\sqrt3$。去掉共同 $12N$ 幂，在 Siegel 乘积中展开 $\log|1-z|=-\sum_{m\ge1}\Re(z^m)/m$。标记集在取负下不变，首坐标非零的两条串可只算正串，再乘二。

两处首坐标都非零时固定斜率 $z_p,z_r$。用 CRT 得 $z\bmod N$，标记写成 $(x/N,zx/N)$ 且 $x$ 遍历全部模 $N$ 单位；颜色仅取决于斜率。令 $R_z=q^{m/N}\zeta_N^{mz}$。此斜率对正串第 $m$ 项的未除 $m$ 的和精确为
$$\sum_{\substack{0\le x<N\\(x,N)=1}}\frac{R_z^x}{1-q^m}
=\sum_{d\mid N}\frac{\mu(d)}{1-R_z^d}.$$
以 $P(w)=(1-|w|^2)/|1-w|^2$ 为圆上的 Poisson 核。因 $\sum_{d\mid N}\mu(d)=0$，右方实部为 $\tfrac12\sum_{d\mid N}\mu(d)P(R_z^d)$。每个 $d\mid N$ 都有
$$\sum_{z\bmod N}P(R_z^d)=N P\big(q^{md/(N,md)}\big)\le N\,\frac{1+e^{-L}}{1-e^{-L}}.$$
求和只需实际匹配斜率；以核为正，逐项取上界可用全部斜率。故每个 $m$ 的实和绝对值 $\ll N$，与 $(m,N)$ 无关。当 $mL>N$ 时不用 Poisson 式，按每个斜率直接估正串，得 $\ll N e^{-mL/N}$。

若只有 $p$ 处竖直，固定 $r$ 斜率后，首坐标为 $x/r$、次坐标为 $y/p+z_rx/r$，$x\in\mathbf F_r^\times,\ y\in\mathbf F_p^\times$ 分别全取。先求 $y$ 给实 Ramanujan 和 $c_p(m)$，$|c_p(m)|\le p$。对 $r$ 端的两个除数作同一 Poisson 求和，所得实部 $\ll pr$；当 $mL>N$ 则直接 $\ll pr e^{-mL/r}$。$r$ 竖直对称。两者竖直仍由第三节的 $\Phi_N(1)=1$ 支付首单位，尾从 $|q|$ 起。总尾以 $m\le N/L$ 上 $\sum1/m$、大 $m$ 上 $\sum e^{-mL/N}/m\ll1$ 给出绝对界 $O(N(1+\log^+(N/L)))$。与第三节至少常数倍 $N$ 的原 Bernoulli 系数比较即得 $L\ll1+\log^+(N/L)$，从而得到所称高度界。它对原积分点是有效的。这里使用了 [二素标记与固定二层情况下的 Poisson 求和](../notes/2026-12-07-the-poisson-kernel-on-the-original-two-p-graph-and-logarithmic-integral-height.md) 的实部恒等式。

## 6. 同一原曲线的两条真正混合三商

设 $M=\mathbf Q(\sqrt{-3})$，$H_2=\mathbf Q(E[2])$、$H_J=M(\sqrt[3]{J})$ 为相异的 $S_3$ 域，二次子域均为 $M$。对这一条 $E$，存在**至多一枚超过绝对常数的素数** $p$ 满足如下全部条件：其 Cartan 商为 $M$，其原旋转 $S_3$ 域 $H_{R,p}$ 是 $H_2H_J$ 内异于 $H_2,H_J$ 的两条线之一。这一推论同时包括 $3\parallel p+1$ 与 $9\mid p+1$。

确实，由[两混合线整性](../notes/2026-12-07-integrality-for-the-two-genuinely-mixed-cubic-lines-in-the-original-six-division-field.md)及[同一原混合平面的两项算术分类](../notes/2026-12-07-only-two-residual-cubic-fields-on-the-original-mixed-six-division-plane.md)，有 $J=27UV$，整数 $U+V=16$；无序对 $\{U,V\}$ 由 $E$ 唯一决定。写 $L_x=M(\sqrt[3]x)$。两条混合线恰是 $L_U,L_V$。在 $3\parallel p+1$ 的第一、二行，余线为 $L_2$，而 $H_{R,p}$ 在 $p$ 分歧。第三行的一条线是 $L_p$。在 $9\mid p+1$ 的更深情形，$H_{R,p}$ 本身为 $L_p$，此时并未限制余线。

两条固定线不能同时在 $2$ 未歧。否则 $v_2U,v_2V$ 都是三的倍数；由于 $U+V=16$，两者只能同时为 $0$ 或同时为 $3$。于是 $v_2J=0$ 或 $6$，$J$ 有一个 $\mathbf Q_2$ 中的立方根 $t_2$（每个奇二进单位都是立方）。前一项与 [R2029 原二处条件](R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md) $t_2\equiv0,20\bmod32$ 不合；后一项 $v_2(t_2)=2$ 只容 $t_2\equiv20\bmod32$，给 $v_2(J-1728)=7$，而 $J-1728$ 属平方类 $-3$，其赋值必须为偶数。

现在若 $p,r$ 两者都要求一条线分别为 $L_p,L_r$，这两个不同域都在 $2$ 未歧，与刚证相矛盾。若 $p$ 要求 $L_p$ 而 $r$ 要求余线 $L_2$ 及真旋转在 $r$ 分歧，则 $L_p\ne L_2$ 只能是另一条线，但它在 $r\ne3,p$ 也未歧。最后，两者若均以 $L_2$ 为余线，则它们的真 $H_R$ 必为同一条另一侧线。本文主定理给 $pr\le C$。这证明了所断言的同曲线限制；未排除该曲线在这一混合平面上的第一枚大异常素数。

## 7. 任意多素间没有大水平的线性混合

现固定 $E/\mathbf Q$、其一个实际 Cartan 二次商域 $K$。对每个异常 $s>37$ 且 $3\mid s+1$、商域为 $K$ 的素数，在 $G_K$ 上取实际射影旋转的满三次角 $\theta_s:G_K\longrightarrow\mathbf F_3$，取逆不影响以下结论。存在绝对常数 $C_1$，对任意非平凡关系 $\sum_s b_s\theta_s=0$ 均有
$$\prod_{s:\ b_s\ne0}s\ \le\ C_1.$$
系数属于 $\mathbf F_3$，而且只要求有限支撑。特别，超过绝对阈值的全部这类原旋转三次域在 $K$ 上线性无关。它同时排除多座域间真正的混合关系；两两域不同本身不足以推出此结论。

令 $S$ 为给定关系的支撑，$k=|S|\ge2,\ N=\prod_{s\in S}s$。写 $\kappa_s$ 为各射影 Cartan 的三阶角，使其限制对应 $b_s\theta_s$。用同一复共轭作每个 $S_3$ 商的参考反射（$K$ 虚，故各为反射）。原有理点在如下真实群的模曲线上：Cartan 二号同步，且旋转指数总和为零。各素单独取满标记。各标架的选取可使全部参考反射同时换 $\kappa_s$ 与 $\kappa_s^{-1}$，任一固定尖标架则允许额外三单位常数。这一群包含标量。其行列式满，因为它包含原全局像；群的定义即由原像的共同二号、唯一指定关系与同一参考反射保证，不要求其余方向独立。

在每个 $s$ 选择角 $\alpha_s^2\ne1$，且 $\prod_s\alpha_s(-1)=-1$。第一节完全同样，$N$ 为方自由，但无须恰两个因子。以 $\chi=\prod\alpha_s$，$\chi^{-2}$ 于每个 $s$ 本原，$S_2(\Gamma_0(N),\chi^{-2})$ 仍全新。每个地方的主系及符号如前，平均的绝对误差 $\ll 2^k/\sqrt N$，来自 $\sum_{N\mid c}\tau(c)c^{-3/2}\le2^k\zeta(3/2)^2 N^{-3/2}$。因 $s\ge41$，有 $2^k\le N^{\log2/\log41}$，故得到一致的真秩零 $g$。在 $\bigotimes_sV_{\alpha_s}$ 中取所有 $\kappa_s$ 的特征线张量及所有逆线张量。它们均在真实旋转核上恒等，反射交换。其不变和是原有理 Hecke 商上的真微分。给定任一原分母素 $\ell$ 时，$\ell>\max S+1$ 且 $N\mid v_\ell(\operatorname{den}J)$，秩零论证在同一未歧 Tate 尖给
$$
 S_0(\boldsymbol u)=\prod_s F_{s,+}(u_s)-\eta\prod_s F_{s,-}(u_s)
$$
对所有上述 $\boldsymbol\alpha$ 的 Fourier 系数模 $\ell$ 消失。$\eta$ 为与所有 $\boldsymbol\alpha$ 无关的固定三单位；$\prod\alpha_s(-1)$ 已指定。

设 $D=S_0(\boldsymbol u)-S_0(-\boldsymbol u)$，$L_s$ 为第 $s$ 坐标的平凡、二次两角空间。Fourier 反演说明 $D$ 在全张量中属于那些至少含一坐标 $L_s$ 的子空间之和。对各 $s$，选第二节的两种二次号的空纤 $u_{s,1},u_{s,2}$。以这两个值为插值条件，在该坐标定义投影 $P_s$ 到 $L_s$；两行插值矩阵行列式是 $\pm2$。只要第 $s$ 坐标是其任一空纤，$D$ 恒零，故 $P_sD=0$。这些不同坐标的投影交换，而 $\prod_s(1-P_s)$ 杀掉上述子空间之和，遂 $D=\prod_s(1-P_s)D=0$。固定除最大素 $s_0$ 以外的每个 $u_s=-d_s$，在最大素处取 $x$ 使 $2d_{s_0}-x^2$ 非方。前一张量中每个固定因子都是一；另一张量因最大素处的空纤而为零。第二节同样的两 $x$ 一次式给矛盾。当 $N$ 趋于无穷，$\max S$ 必趋于无穷（支撑是不同的素数），所以这是绝对阈值。原点 $J$ 因而整。

把各线的三种颜色标以 $c_s(l)\in\mathbf F_3$，参考反射为 $0$，已把 $b_s$ 吸收进 $\kappa_s$。旋转加某一指数的两倍，参考反射反号，故 $\sum_s c_s(l_s)=0$ 的标记集是原群不变的。取其每处非零的原始 $N$ 阶 Siegel 单位。为算所有原阿基尖，记垂直线颜色 $d_s'$，$\omega=e^{2\pi i/3}$。给定首坐标 $x_s$，不加权的第二坐标和为 $s-1_{x_s=0}$；权 $\omega^{c_s(l_s)}$ 的第二坐标和为 $\omega^{d_s'}(-1+s1_{x_s=0})$，因为全 $s+1$ 条线三色均分。用 CRT 写总首坐标为 $x/N$，分量为零等价于 $s\mid x$。直接展开各除数及 Bernoulli 分布式即得
$$
 \sum_{x\bmod N}B_2(x/N)\prod_{s\mid N}(a_s+b_s'1_{s\mid x})
 =\frac1{6N}\prod_{s\mid N}(a_s+s b_s').
$$
普通权给零，两份非平凡三次权为共轭。取三项平均以后，真实 Bernoulli 和为
$$
 \frac{2\cos(2\pi\sum_s d_s'/3)}{18N}\prod_{s\mid N}(s^2-1).
$$
其绝对值至少 $N/(18\zeta(2))$，与 $k$ 无关。每个首坐标的标记数至多 $N$；零首坐标的原始标记若出现即取齐，$\Phi_N(1)=1$。完全按第三节给 $h(J)\ll \sqrt N$，常数绝对。R1838 式(1)以全部这些素数为 $T$，实际共同域次数仍恰二，故 $N\ll h(J)+1$。这就给 $C_1$。

不同原二次商亦无额外的混合关系。对任一有限异常素集 $T$（每项 $s\equiv2\bmod3$）令 $K_*$ 为全部 Cartan 二次商域的合成。$G_{K_*}$ 上的三角 $\theta_s$ 在 $\operatorname{Gal}(K_*/\mathbf Q)$ 作用下以二号 $\chi_{K_s}$ 变换。群的阶为二幂，在 $\mathbf F_3$ 上取各二号的正交幂等元，任何关系分为同一 $K_s$ 的多条关系。该组的和若在 $G_{K_*}$ 平凡，其在 $G_{K_s}$ 上的三角经一个二群，自身亦平凡。因而当 $T$ 里各素数均超过上述绝对阈值，全部原 $S_3$ 旋转域在 $K_*$ 上的合成次数精确为 $3^{|T|}$。


## 文献和归一化核对

权二 Petersson 公式采用 E. Kowalski、P. Michel、J. VanderKam，*Rankin–Selberg L-functions in the level aspect*，§3.1、式 (3.5) 的 $\lambda_f(n)=a_n(f)/\sqrt n$ 及谐权 $1/(4\pi\langle f,f\rangle)$。本原特征导子等于整个方自由水平，使旧空间为空。扭后真水平为 $N^2$，中央 Mellin 截断长度是 $N$。这些条件均在 §1 逐项核定。

所用 Kloosterman 界也可直接采用 Ned Carmichael、Noam Kimmel，*Non-vanishing of Poincaré Series on Average*，2025 年 12 月修订版，Lemma 2.5、§2.4；其修正因子 $g(q')$ 在字符导子 $q'$ 方自由时等于一。本文另给了相关素数幂模数的驻相证明，所需常数独立于每个角的阶与素数个数。[作者原文](https://arxiv.org/pdf/2508.17242#page=9)。

单素残像和自身惯性使用 Furio–Lombardo，*Serre's uniformity question and proper subgroups of $C_{\rm ns}^{+}(p)$*，2025 年 11 月 v2，Theorem 1.5 及 §3.1；只将其用于 $p>37$ 的全像/全正规化子分类及实际自身惯性指数一或三。秩零消费为 Kato，Astérisque 295 (2004)，§14；中心非零的代数性使整个有理 Hecke 因子均秩零。

Siegel 单位及其逆的整性采用 Bilu–Parent，*Runge's method and modular curves*，§4.1–4.2；每个标记的精确阶都是含至少两个不同素数的 $N$，所以 $\Phi_N(1)=1$。最后的周期判据是 Samuel Le Fourn，*Surjectivity of Galois representations associated with quadratic $\mathbf Q$-curves*，Math. Ann. 365 (2016)，Proposition 4.1；R1838 §1 已给同一原 $E$、全部所选素数的真实图子群、同源次数 $N^2$、共同域次数二以及每个复嵌入的整周期基核对。本证明没有从两条分别依赖高度的单素界相乘推得 $N\ll h(J)$。

源稿 48cb9d6af9c9c8e3267e7641a6efb2e68f3f3a71、debb21e3da737cf9a336d0bf5336e0f9f84b735d、8c822c008c80151935237171764b86c9ba52268c；root 已全文读源证明并核上述一手公式。无新增原异常素数扫描。
