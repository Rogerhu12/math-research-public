# R1774　原二处迹算子的 Smith 因子与 Steinberg whole 输入在三级上的完整首位原函数

2026-12-01，Astra-serre-24b8836b-20261126。设 $p=12g-1>37$、$n=2g-1$、$m=(p-1)/2$，$w=p-1$，$K=2p^2+2$。取 R1773 的同一权二格 $\Lambda$ 及整 even 算子 $E_2=5-T_{\mathrm{Fr}_2^2}$。它在 $\Lambda$ 及 $\mathcal R$ 上的非零 Smith 因子全为单位。第二个结论针对 R1773.(5) 的真实整输入。对 $E_2\Omega=0$，R1678 的实际 $Z_\Omega$ 经下降到三级的两条母多项式，由同一整 reference 的一个除 $p$ 差完全决定。以下求出两条实际三次迹和足够的 Fourier 窗，保留整个 companion 及原正补。

## 1. 三个有标记的二邻居及其反向

先在特征零的满组件（或原一组件与 R1257 的同步运输）上作。$K_2=\mathrm{GL}_2(\mathbf Z_2)$，$e_{K_2}$ 为体积一的平均。以 $g_iK_2$ 表示距标准顶点一条边的三个右陪集，$g_i=c^ig_0$，$c$ 约化为按 R1565 依次循环三个核的三轮。除中心后取偶权 $v$ 的标准右平移算子 $\pi_v$，向前的一条真二商 $\phi$ 在短框的因子是 $2^{-v/2}\mu^v$，$\phi^*\omega_{\rm t}=\mu\omega_{\rm s}$。反向使用其对偶，因子是 $2^{v/2}\mu^{-v}$。向前后二条复合为标量 $[2]$；它在三标记为 $-I$，在偶权的本归一作用平凡。保留图定义中的 Weil 配对分支；单一固定组件上作反向时，靶三标记先按实际同源运输，不能先随意共轭 $\nu$。

对母的一个非平凡三处字符 $\nu$ 取与之匹配的二处 Fourier 符号 $\epsilon=\pm1$，使两三轮在原图上相消。以 $\zeta$ 为原三次根，定义
$$
 D_v f=\sum_{i=0}^2\zeta^{i\epsilon}\pi_v(g_i)f,\qquad
 D_v^\dagger u=\sum_{i=0}^2\zeta^{-i\epsilon}e_{K_2}\pi_v(g_i^{-1})u.
                                                                    \tag{1}
$$
两角各作 (1)。因 $c$ 在像上给 $\zeta^{-\epsilon}$，反向也是 $3e_{K_2}\pi_v(g_0^{-1})u$。设 $\iota_0$ 为固定所选边的二处换位。可先将 $u$ 换成 $u_I=(u+\iota_0u)/2$，因为 $g_0^{-1}\iota_0g_0\in K_2$；此后 $u_I$ 在该边 Iwahori 下固定，$3e_{K_2}$ 正好为反向三个边的未经平均之和。(1) 的有限平均可在充分细的二幂层进行，分母只有 $2,3$，因此作用于 $p$ 整格。

在一条 spherical 局部表示中令 $A_v=2^{-(v-2)/2}a_2$。标准三邻居之和在 spherical 线上是 $A_v$（未规范的经典 $T_2$ 是 $2^{-1}\sum\mu^v$）。$e_{K_2}\pi_v(g_i^{-1}g_j)$ 在该线上于 $i=j$ 为一，于 $i\ne j$ 给共同的距离二值 $\varphi_2$。没有乘 Fourier 权的九项之和是 $A_v^2$：先对 $j$ 取三邻居之和，再用 $e_{K_2}\pi_v(g_i^{-1})=A_v/3$ 在 spherical 线上。故 $\varphi_2=(A_v^2-3)/6$。乘上 (1) 的权，六个非对角系数之和为 $-3$，所以
$$
       D_v^\dagger D_v=(9-A_v^2)/2 .
$$
对原 fixed-component 图 new 的匹配线，$2D_vD_v^\dagger$ 同样给 $9-A_v^2$。确实在 spherical 的 $\mathrm{Std}_2$ 中每个三轮角色仅一次，$D_v$ 的像即对应线；在复尖包上其非零也由三邻居中两个不同尖阶或球形参数的严格界见下。在 special 包上反向目标的 $K_2$ 不变空间全零。于是以 $T_{\sigma,v}$ 表示权 $v$ 的好素矩阵中对 $\sigma=\mathrm{Fr}_2^2$ 的迹极限，原图 new 空间上有整恒等式
$$
              2D_vD_v^\dagger=5-2^{-(v-2)}T_{\sigma,v}.             \tag{2}
$$
这里权 $v$ 的有限中心仍平凡，故 spherical 迹为 $a_2^2-2\cdot2^{v-1}$，special 迹为 $5\cdot2^{v-2}$。后式由 Frobenius 比 $2^{\pm1}$ 和行列式 $2^{v-1}$ 给出。球形不可约尖局部表示不能有 Satake 比 $2^{\pm1}$（该可约主系列的 spherical 商为一维），故 $9-A_v^2\ne0$ 于特征零。先在全部特征零包验证 (2)，再用两边保存的同一个满六整尖格无挠。迹极限在所有包的联合有限剩余商取同一列 $\ell_j\equiv1\bmod6$，如 R1773 §2；并可把权二、$w$、$K$ 全部所需的有限多个包同时包含进去。

(1) 在每个 $\Gamma(3)$ 非平凡字符的尖格模 $p$ 上单射，任一本文使用的偶权皆可。若 $D_v f=0$，在满六上单独作用固定第零边的二处换位（母在二处 $K_2$ 固定），就得另一 Fourier 和也零；三个邻居拉回随之相同。一个非零单字符母 $f$ 在同一 Weil 组件的四尖有共同首阶 $r>0$，因为 $\mathrm{SL}_2(\mathbf F_3)$ 在四尖传递且 $f$ 仅乘字符。对原标记 Tate 曲线，$\mu_2$ 支把 $q$ 送 $q^2$，两个 étale 支送至 $\pm q^{1/2}$，三处都是同一靶配对组件。首阶分别按 $2r,r/2$ 缩放，参数根和不变微分只乘单位；两支不可能相同。若源为两个字符之和，先作各匹配投影。由整格的无挠与模 $p$ 单射，模 $p^2$ 仍单射；各所用正权的母尖格基变满，亦可由 $\Gamma(3)$ 属零与下述线丛次数直接核。

## 2. 最高权的 SS 评价给反向满射

在 $v=w=p-1$，乘本原 Hasse 的零除子正是 fine 纤维的全部简单 SS 点 $D_{\rm ss}$。记 $C$ 为尖除子，$\omega$ 为 Hodge 线。评价序列的核为 $\mathcal O(-C)$，余核嵌入 $H^1(\mathcal O(-C))$：
$$
 H^0(\omega^{p-1}(-C))\longrightarrow H^0(D_{\rm ss},\omega^{p-1}|_{D_{\rm ss}}).
                                                                    \tag{3}
$$
核无全局非零截面。对母 $X(3)$，$H^1\mathcal O=0$，四尖的排列表示是 $A_4$ 作用在四点上；单尖稳定子为三轮，故不含 $\nu,\nu^{-1}$。由 $0\to\mathcal O(-C)\to\mathcal O\to\mathcal O_C\to0$，(3) 在两母字符上分别同构。对原满六一组件，十二尖由非零二向量与模正负的非零三向量配对，排列表示是三点与四点的外张量积。其三侧仍无上述两个字符。$X(6)$ 属一，$H^1\mathcal O$ 一维，二侧不可能含必需的 $\mathrm{Std}_2$。$\mathrm{SL}_2(\mathbf F_2)\times\mathrm{PSL}_2(\mathbf F_3)=S_3\times A_4$ 的阶素于 $p$，故在 $\mathrm{Std}_2\otimes\nu^{\pm1}$ 的匹配 Fourier 槽，(3) 也同构。整个图条件在三侧包括 $V_4$ 平凡和两三轮相消，二侧的三轮非平凡排除平凡型及 sign，恰为所取槽。这个同构包括 SS 中的 $j=0,1728$ 全标记点。

在 $\mathbf F_{p^2}$ 上检验有限 SS 函数的伴随，再作标量扩张。每个几何 SS 椭圆曲线可取 $\mathrm{Fr}_{p^2}=[-p]$ 的模型，任意两者之间的底曲线同源及同构均定义于 $\mathbf F_{p^2}$。满三、六乃至当前四倍二标记的十二层也均可在该域取，因为 $-p\equiv1\bmod12$。在每个曲线上选该域的不变微分。函数值配上 $\sum_P f(P)\overline{g(P)}$，横线在此段指有限域的 $p$ 共轭。该式换框不变，因任意微分比 $\mu\in\mathbf F_{p^2}^\times$ 有 $(\mu^{p-1})^{p+1}=1$；$2^{-w/2}$ 亦范数一。于更细满层按标记纤维数归一总和，有限 étale 拉回成为等距嵌入；所用二幂层的标记纤维数为 $p$ 单位。也可以在标准 SS 模型的准同源类上保持全部二进标记、以紧开体积一的平均定义相同的有限和：换边对应及逆换边互逆，纤维指数相同（左右的 Iwahori 指数都是三），故平移的伴随为逆平移。有限群投影的伴随按 $\zeta^p=\zeta^{-1}$ 取，母两角与图匹配槽各自配对非退化。这样 (1) 在**全部**相应有限函数空间上互为伴随，(3) 把它搬回两个尖格；不需要设正定，也不用以某个向量自配对非零来证明。于是 $D_w$ 模 $p$ 单射迫 $D_w^\dagger$ 模 $p$ 满射，$2D_wD_w^\dagger$ 的模 $p$ 秩为母的完整维数 $n$（R1770 §3）。

用 R1257.(10) 在同一列分裂素数上将该式接回 $\Lambda/p\Lambda$。$\ell_j\to4\bmod p$，$\ell_j^{m+1}=4^{m+1}=4=2^{-(w-2)}\bmod p$ 对充分大的 $j$ 成立。故 (2) 的约化恰是 R1773 的 $\bar E_2$，包含广义分量上的作用。R1773 的原权二 $E_2$ 特征零秩也是 $n$。比较秩得到
$$
 \ker(E_2|\Lambda)/p\xrightarrow{\sim}\ker(\bar E_2|\bar\Lambda),
 \qquad E_2\Lambda\text{ 在 }\Lambda\text{ 中饱和}.                 \tag{4}
$$
由于 $E_2$ 保两个整 deck，(4) 在各 deck 上也成立；用 $r\mapsto qre$ 得 $\mathcal R$ 上与之相同的结论。因此 $\ker\bar E_2$ 中每个真实最高多项式有被 $E_2$ 整杀的 pure 提升，且它们全由 $D_w^\dagger\mathcal F_T=0$ 确定。对完整周期乘子格 $\mathcal J$，(4) 本身不保证其像饱和；本文下一步实际采用 R1773.(5) 已给出的整 whole 核。

## 3. 原 $p^2$ 截面和三级原函数

取 $E_2\Omega=0$ 的一个整 pure 输入，特别允许原 $\mathcal M$ 中满足该条件的 whole 输入。用 R1630、R1678.(9–14) 的 $H_1,\Theta_{\rm phys}(\Omega),\Theta_H(\mathcal Q\Omega)$，其中 $\mathcal Q$ 是已固定的同一 $W$-线性参考。令 $\widehat\Theta=H_1^{2p}\Theta_{\rm phys}$。主极全是 $p$ 倍 SS 简单极，$H_1$ 是字面的 Hasse 提升，在相同局部化中 $p/(x+pu)=p/x\bmod p^2$，故 $\widehat\Theta$ 及 $H_1^{2p}\Theta_H$ 在模 $p^2$ 均为权 $K$ 全纯尖式。无穷、三 CM 及全部 SS 采用 R1678 的真实展开。原 $\Theta_{\rm phys}$ 及 companion 本身仍保这些极。

对 $(\ell,6p)=1$ 的每条原分支，R1630.(6–7) 的 $R_\phi=\mu^{p-1}H_{1,\rm t}/H_{1,\rm s}\equiv1\bmod p$ 给 $R_\phi^{2p}=1\bmod p^2$。先在 ordinary 核，随后由无挠的共同局部化回到上述全纯截面，故升权的 good 算子与乘 $H_1^{2p}$ 交换，原 $\chi_\ell=[\ell]^{m+1}$ 仍在。对该联合 Chebotarev 列，有 $[4]^{m+1}=[2]^2$，而 $2^{K-2}=2^{2p^2}\equiv[2]^2\bmod p^2$。由 (2) 及 R1630.(7)，
$$
 2D_K D_K^\dagger \widehat\Theta(\Omega)
   =\widehat\Theta(E_2\Omega)\pmod {p^2}.
$$
为用到整权 $K$ 的作用，可在满六上用正次数消 $H^1$ 以提升尖式，再取分母为单位的图投影；模 $p^2$ 恒等与提升无关。由 §1 的单射，$D_K^\dagger\widehat\Theta(\Omega)=0\bmod p^2$。这个推论用的是原 $\Omega$ 的整核条件，同一真等式用于两个角。

写 $R=q^{1/6},Q=R^2=q^{1/3}$，$e=\eta^2$，$d_{\rm T}$ 是 R1678 保持的 Tate 框常数。在满六取
$$
 F_Z=sZ_\Omega,\qquad U_\Omega=(\bar d_{\rm T}e)^{2p}sZ_\Omega .
$$
对原满组件及图槽用匹配投影；在 Tate 框两支为 $s Z_0(B)$ 及 $s b^2 Z_2(B)$。各 fine 尖 $e^2$ 一阶零，两支极阶分别至多 $p-1,p-2$，故 $U_\Omega$ 为权 $2p$ 尖式，有限各处均正则。由 $R\partial_R(e^{2p})=0\bmod p$，R1678 的真实 (12) 恰给
$$
 \Theta_{\rm phys}-\Theta_H=p\,\Theta_R U_\Omega\pmod {p^2}.
$$
在特征 $p$ 中权 $2p$ 线是另一线的 $p$ 次张量，取 $p$ 次局部框的系数微分定义规范联络；用 KS 读出权 $2p+2$ 的 $\Theta_R$。归一平移逐支和该导数交换：KS 微分的同源因子是 $\mu^2/2$，正好等于相差两权的归一因子；也可在 Tate 两类分支按 $q\mapsto q^2$ 或 $\pm q^{1/2}$ 作链式法则。在级三统一保留同一 $\Theta_R=2Q\partial_Q$。另 $\overline H_1=\mathrm{Ha}$ 按同源无标量变化，其 $2p$ 次的二处归一因子 $2^{-p(p-1)}=1\bmod p$。因此在各母角成立
$$
 \boxed{\quad
 \mathrm{Ha}^{2p}\Theta_R(D_{2p}^\dagger U_\Omega)
  =-\overline{\frac{ D_K^\dagger(H_1^{2p}\Theta_H(\mathcal Q\Omega))}{p}} .
 \quad}                                                            \tag{5}
$$
右侧的整除在该整输入子格上由相同完整截面差而来。即使 $\Omega$ 不为 whole，此处是模形式格中的整除；在原 Abel 末行另一次除 $p$ 时仍须 whole 共同根的 $I$ 内条件。加投影时，先以 $p'$ 标记群的同一图幂等对 (5) 两侧投影；两臂按目标组件相反的三次角色全保。

$X(3)$ 属零，四尖各宽三，$\omega^2(-C)\simeq\Omega_{X(3)}$，故 $\deg\omega=1$。任一非零单字符权 $2p$ 尖式在每尖有相同阶，首阶至多 $m=\lfloor2p/4\rfloor<p$。所以 (5) 的左端唯一确定整个 $D_{2p}^\dagger U_\Omega$，不存在可再添的 $p$ 次母函数。实际只需同三级尖 $1\le j\le m$，其中每角只读其相位所支持的槽；因 $\mathrm{Ha}(Q)=1$，这些系数准确是
$$
 [Q^j]D_{2p}^\dagger U_\Omega
  =-\frac1{2j}\overline{\frac{[Q^j]D_K^\dagger
                   (H_1^{2p}\Theta_H(\mathcal Q\Omega))}{p}} .     \tag{6}
$$
两角分别采用其实际标记 transported cusp。判别上充分的短窗在这里恢复的是原始函数的两条迹；不以某一个非零 Fourier 槽代替指定 $N_y$。

## 4. 两条迹在原 Fermat 坐标

以下把 §2 的 $D_w^\dagger\mathcal F_T$ 与 (5) 的 $D_{2p}^\dagger U_\Omega$ 统一写在原几何二商。设 $v=12G-2$；前者取 $G=g$、后者 $G=2g$。省去外共同标量仅为显示系数，实际 $\mathcal F_T$ 原带 $12$、$U_\Omega$ 保 Tate 框 $(\bar d_{\rm T}e)^v$，从相对短框回到靶 Tate 框必须恢复它们。源输入在短框形如 $sR(B)$ 或 $s b^2R(B)$，写 $R(B)=R_e(Y^2)+Y R_o(Y^2)$，$Y=2B-1$。对选定边，以 R1565 的 $t=b+s,\ z=t^3,\ e_0=b-s,\ \beta^3=-16,\ \mu^4=\beta t$：
$$
 bs=(z-1)/(3t),\quad Y=e_0(2z+1)/(3t),\quad Y^2=V(z)=(4-z)(2z+1)^2/(27z),
$$
$$
 x'=\frac{z-16}{3t\mu^4},\quad Y'=\frac{2 e_0(z+32)}{3t\mu^6},
 \qquad (Y')^2=V(16/z).
$$
$R$ 的自变量若用 $X=1-B$，须先字面作该反射。R1607 §2 的真实半平移交换 $b,s$，保边零（横坐标 $e_0$ 及纤维缩放同时变号），其 Tate $\eta$ 因子在 $v/2$ 为奇数时给负号。故 $u_I$ 在两臂依次是
$$
 -\frac{e_0}2\{R_e(V)-(2z+1)R_o(V)/3\},\qquad
 \frac{bs\, e_0}2\{R_e(V)+(2z+1)R_o(V)/3\}.
$$
向靶逐边乘 $2^{v/2}\mu^{-v}$，分别除靶母框 $Y'$ 与 $(x')^2Y'$。式 (1) 所得两个母系数即为
$$
 -\frac{3\,2^{v/2}}4\beta^{2-3G}
 \operatorname{Tr}\!\left[\frac{z^{1-G}}{z+32}
       \{R_e(V)-(2z+1)R_o(V)/3\}\right],
$$
$$
 \frac{9\,2^{v/2}}4\beta^{4-3G}
 \operatorname{Tr}\!\left[\frac{(z-1)z^{2-G}}{(z-16)^2(z+32)}
       \{R_e(V)+(2z+1)R_o(V)/3\}\right],                            \tag{7}
$$
其中 $\operatorname{Tr}$ 是可分三次 $\mathbf k(z)/\mathbf k(V(16/z))$ 的未平均迹。确实固定一般靶 $x',Y'$ 后边轨的三个 $z$ 正是 $V(16/z)=(Y')^2$ 的三个根。$x'$ 确定 $t$ 的三次相位，$Y'$ 确定 $e_0$ 与 $\mu^6$ 的同步号，除靶框后它们均已由上式消掉。反过来固定一根后取相配的 $t^3=z$、$e_0^2=(4-z)/(3t)$、$\mu^4=\beta t$，所得 $b=(t+e_0)/2,\ s=(t-e_0)/2$ 给 R1565 的该边；单换 $e_0$ 与 $\mu^6$ 的符号正是已平均的边稳定子。一般点的等式按有理函数延拓至分歧处，故 $z=16,-32$ 不以逐项代分母。每个母系数为 $(Y')^2$ 的多项式，次数上界依次 $G-1,G-2$。例如靶短框中 $\eta^8 M_{v-4}$、$\eta^{16}M_{v-8}$ 的 $E_4,E_6$ 字面给 $x',Y'$ 的常数倍，$(Y')^2=1-4(x')^3$，逐 $4i+6j=v-4,v-8$ 的单项即得上述两母形及次数。或由 (7) 在各有限处分支求和及无穷极界得到。当 $v=2p$，(6) 判定的是 (7) 的两个完整多项式及其原外框。

在 R1773 的 $r_M=n,d_+=2$ 分支，前文 $g-3$ 个导数核方向都可先选该整核中的真实 $\Omega$，再施 (5–7)。若用这些测试读原式 $N_y=-K'(C_\star/p+D_{\rm SS})+G_\star$，$C_\star/p$ 是共同根上合并整输入以后的记号，全部正 $p$ 补、$Z_\Omega$ 的迹零部分与 $G_\star$ 仍保留。两条已定的三级母迹不自动决定原单 CM 测试，亦未给其中某一条必在公共 $\delta D_y$ 线外。

来源：R1257.(7,9–10)、R1268.(4–32)、R1565 §§1–3、R1607 §2、R1630.(6–14)、R1678.(6–17)、R1687 §4、R1714 §3、R1770、R1773。[Rezk，Proposition 3.9，标准 SS 模型](https://msp.org/agt/2012/12-3/agt-v12-n3-p06-p.pdf)；[Conrad–Diamond–Taylor，Lemma 4.2.4](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf)；[Carayol，Théorème A](https://numdam.org/item/10.24033/asens.1512.pdf)。
