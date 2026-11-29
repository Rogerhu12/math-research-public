

# R1078：惰性水平双矩、全物理标记与Brandt读数

**状态：本卷逐项几何恒等式与明确列出的强迫结论已证明；主目标未完成，原指定双矩的独立非零尚缺。** 承[前卷](R1078-e89-full-primitive-divisors-and-global-frobenius-readers.md)§§27–28，固定两条原曲线，编号连续。

## 29. 原物理单位的一般同源Fourier与两惰性水平素

取 $K=\mathbf Q(\omega)$，$\delta=1+2\omega$，$f=n\delta$，正支 $n=178$、负支 $n=356$。在同一物理周期 $\Lambda=\Pi\mathcal O$ 上写 $T_t=t\Pi/f$，$V=m^{-1}\sum_t\varepsilon(t)\psi_{T_t,m}$，$m=1068$，$G=D\log V$。这里和只取原全部本原标记。$\varepsilon(\bar t)^{-1}=\varepsilon(t)$ 由物理曲线定义在 $\mathbf Q$ 得到。固定 $\omega_E$ 与 $D$ 配对为一。$G$ 的每个留数是原 $\varepsilon(t)$，在 $O$ 正则且 $G(O)=0$，由原正秩的 CW 一次底类消失。以下是关于这同一个 $G$ 的特征零等式，故可在任何好处先整化再约化。

### 29.1. 一般同源Fourier

对 $d\in\mathcal O$ 非零且与 $f$ 互素，用核 $E[d]$ 与 $E[\bar d]$ 的完美相位
$$
 e^{[d]}(U,B)=\exp((d z_U\bar z_B-z_B\overline{d z_U})/A_\Lambda),
 \qquad A_\Lambda=\mathrm{area}(\mathbf C/\Lambda)/\pi.
$$
它逐格周期。若对所有 $U$ 平凡则 $z_B\in\Lambda$，两侧同阶给完美性。有精确自对偶式
$$
 \sum_{U\in E[d]} e^{[d]}(U,B)G(U)
      =d\,\varepsilon(d)^{-1}G([f^{-1}] B).                         \tag{AF1}
$$
标记 $[f^{-1}]$ 是 $E[\bar d]$ 上的真逆映射。$d=\ell$ 有理时使用 $e_\ell$，不是在 $E[\ell]$ 上退化的 $e_{\ell^2}$。

为证之，用 reduced theta 的 $K(z,w)=\exp(-z\bar w/A_\Lambda)\Theta(z,w)$ 与 $K^*(z,w)=\exp(-w\bar z/A_\Lambda)\Theta(z,w)$，$\Theta(z,w)=\theta(z+w)/(\theta(z)\theta(w))$，$\theta'(0)=1$。$K$ 在 $w$ 周期，$K^*$ 在 $z$ 周期，两个另一变量的平移乘子由上式与 reduced theta 周期即得。令 $X(z)=\theta'(z)/\theta(z)-\bar z/A_\Lambda$。$G(z)=\sum_t\varepsilon(t)X(z-T_t)$：右侧因总权零成为椭圆亚纯函数，和左侧同留数；$[a]_*X=aX\circ[a]$（在这里左方指枚举 $E[a]$ 平移而不换变量）由全部极、实解析的反全纯一次项与奇性，且 $G$ 同样有 $[a]$ 的真实 Miller 范数律。取 $a\equiv1\bmod f$ 的充分大正整数，常数差满足 $a^2c=ac$ 而为零。对 $B\ne O$，
$$
 \sum_U e^{[d]}(U,B)G(P+U)=d\sum_t\varepsilon(t)K(d(P-T_t),B).
$$
两侧每个 $T_t-U$ 留数相同，差正则且有非平凡的 $E[d]$ 本征，故为零。选 $B$ 的代表使 $\bar d z_B\in f\Lambda$，可行因 $(\bar d,f)=1$（$f$ 与其共轭同理想）。在 $P=O$ 右边可换 $K^*$，相位 $\exp((z_T\overline{\bar d z_B}-(\bar d z_B)\bar z_T)/A_\Lambda)=1$。重标 $t\mapsto dt$ 后剩 $d\varepsilon(d)^{-1}\mathcal F([f^{-1}]B)$，其中 $\mathcal F(Z)=\sum_t\varepsilon(t)K^*(-T_t,fZ)$ 确为椭圆函数。在 $T_b$ 的留数是 $f^{-1}\sum_t\varepsilon(t)e^{[f]}(T_b,T_t)$。本原 $b$ 时为 $f^{-1}g_f\varepsilon(b)$，非本原 $b$ 时原角色在丢失的最后一层非平凡，有限和为零。$g_f=\sum_t\varepsilon(t)e^{[f]}(T_1,T_t)$。在 $O$ 所有 $1/(fz)$ 由总权零相消，余常数为 $\sum_t\varepsilon(t)X(-T_t)=G(O)=0$。遂 $\mathcal F=(g_f/f)G$。$B=O$ 的式由全 $[d]$ 范数在 $O$ 直接得。

为定准整体物理号，写 $\Lambda=\Pi\mathcal O$。直接代入 $\mathrm{area}(\mathcal O)=\sqrt 3/2$ 给 $e^{[f]}(T_1,T_t)=\exp(2\pi i\,\mathrm{Tr}(t)/(3n))$。在 $\delta$ 处的加法分量为 $\exp(2\pi i\,n^{-1}\mathrm{Tr}(t)/3)$，原角色为 $\mathbf F_3^\times$ 的符号。因 $\mathrm{Tr}(t)\equiv2t\bmod3$，其 Gauss 和在 $n=178,356$ 分别为 $-\delta,+\delta$。在惰性 $89$ 处加法为某非零有理标量的迹，原本原六次角 $\chi$ 在 $\mathbf F_{89}^\times$ 平凡，且 $\chi(\delta)=-1$（$\delta^{88}=-1$，$90/6=15$ 为奇数）。故迹零的非零线质量为 $-88$，每个非零迹纤维的质量共同为 $1$，Gauss 和是 $-89$。在正支二处 $\mathbf F_4^\times$ 的真三次角与 $\exp(\pi i\mathrm{Tr}(t))$ 的和是 $2$。在负支四处写 $t=r(1+2z)$，$r=1,\omega,\omega^2$，$z\in\mathbf F_4$；权 $r(-1)^{\mathrm{Tr}z}$。CRT 的加法为 $\exp(-2\pi i\,\mathrm{Tr}(t)/4)$，$z$ 和只有 $r=1$ 非零，给 $-4$。所以两支皆 $g_f=f$，得到 (AF1) 的全号。若在两物理支间运输，仍须原 $2^{-1}[g_2]^{-1}$、父标负号和各自微分，不由此识别两支。

### 29.2. 两个惰性水平素

取研究素 $p>1069$，水平有理素 $\ell_i$ 互异，在 $K$ 惰性，$\ell_i\equiv-1\bmod p^b$；可附加 $\ell_i\equiv-1\bmod 3n$，使 $l_i=-\ell_i\equiv1\bmod f$。$E[\ell_i]$ 为 $\mathbf F_{\ell_i^2}$ 一维。原射线离散对数 $L_i:(\mathcal O/\ell_i)^\times\to\mathbf Z/p^b$ 在 $\mathbf F_{\ell_i}^\times$ 平凡，因 $p\nmid\ell_i-1$。亦有 $L_i(\delta)=0$，因 $\delta^2=-3$。故以原 CRT 本原点作原点标尺时，$L_i(C)$ 在每条 $\mathbf F_{\ell_i}$ 线上对非零点恒定。选取每一 $L_i$ 的生成元只改变单位。$\sum_C L_i(C)=0\bmod p^b$，因各值等重数且 $p$ 奇。因此 §28 原混合和精确等于
$$
 \sum_{C_1,C_2} L_1(C_1)L_2(C_2)\,
       \sum_{U\in C_1+C_2}G(U)\pmod {p^b}.                         \tag{AF2}
$$
添加两条坐标轴及 $O$ 也精确由前述总质量消失。

在交替 $e_{\ell_i}$ 下每条线正交补为自身。$\varepsilon(\ell_i)=-1$ 由物理 Frobenius $(\ell_i)$ 为 $[-\ell_i]$（或由选定的 $-\ell_i\equiv1\bmod f$）。离散 Poisson 与 (AF1) 逐线给
$$
 \sum_{U\in C}G(U)=-\sum_{U\in\delta C}G(U).                       \tag{AF3}
$$
此处 $f^{-1}$ 到射影线的作用等同 $\delta$，因 $f=n\delta$ 且 $\delta^2$ 有理。因此任何 $\delta$ 不变的单边权在 $O$ 读零，包含全部该射线的纯 $p$ 幂字符。两素则对 $d=\ell_1\ell_2$ 用同一 Poisson，$C_1+C_2$ 自正交且 $\varepsilon(d)=1$，故全表 $S(C_1,C_2)=\sum_{C_1+C_2}G$ 满足 $S(C_1,C_2)=S(\delta C_1,\delta C_2)$。写两对合为 $J_1,J_2$，二者乘积固定全表，原 (AF2) 只测 $(1+J_1)(1+J_2)/4$ 的 $(+,+)$ 分量；另有 $(-,-)$ 分量，不能把同时固定当作分开固定。

### 29.3. 惰性研究素上的带级结构有限模

再令研究 $p$ 对 $K$ 惰性。物理曲线 $E/\mathbf F_p$ 有 $a_p=0$、$\mathrm{Fr}_{p^2}=[-p]$。所以每个上述 $C_1+C_2$ 在 $\mathbf F_{p^2}$ 上都是子群概形，即使个别标记不在那里有理。对其商同源 $\phi:E\to E'$ 取唯一的 $\omega'$ 使 $\phi^*\omega'=\omega_E$，将全部原 $f$ 标记及权经 $\phi$ 运输。给带标记与微分的顶点定义
$$
 \mathscr E(E',T',\omega')=
   \left.\frac{d\log(m^{-1}\sum_t\varepsilon(t)\psi_{T'_t,m})}{\omega'}\right|_O .
$$
Miller 函数各自 $O$ 首项规范，所得导比不受乘法常数影响。对 $\phi$ 的函数域范数，其除子是 $\sum_t\varepsilon(t)[\phi T_t]$；取全原 $\phi$-迹并对 $\omega'$ 微分，故 $\mathscr E(E',\phi T,\omega')=\sum_{U\in\ker\phi}G(U)$。微分缩放 $a$ 时值乘 $a^{-1}$，共同 O-标签 $t\mapsto ct$ 重标乘 $\varepsilon(c)^{-1}$。把原标记基固定在能容纳 $E[m]$ 的 $\mathbf F_{p^{2t}}$，$t=\mathrm{ord}_m(-p)$；全部 $\phi$ 与微分在 $\mathbf F_{p^2}$ 定义，故顶点有限。对任意这类顶点的未归一 $\ell$-邻接和为
$$
 \sum_{C\subset E'[\ell]} \mathscr E(E'/C,\phi_C T',\omega'_C)
 =\ell\big(1+\varepsilon(\ell)^{-1}\big)\mathscr E(E',T',\omega').
$$
左边的非零 $\ell$ 挠点各计一次，$O$ 多计 $\ell$ 次。全 $[\ell]$ Miller 函数范数在标签上就是 $\varepsilon(\ell)^{-1}$，其导数因子为 $\ell$，证明公式。对这里的惰性 $\ell$ 该相邻和处处为零。$(+,+)$ 有权相邻并非此未加权算子。$L_i$ 依原 CM 标尺，跨过第一条同源后第二素处的标尺须同步运输。有限图、既知单边零和原函数的极均不能自行推出 (AF2) 非零。以上几何事实独立于有限层 Selmer 强迫。

[Bannai–Kobayashi，reduced theta 与 Eisenstein–Kronecker 核](https://arxiv.org/abs/math/0610163)。

## 30. 惰性研究素的通常全坏迫两条水平原导数整零

沿§29的(AF1)–(AF3)。每次只固定一条物理 $E=E_{89}$ 或 $E_{-89}$，不假设两支的全 Selmer 余秩相同。设 $p>1136$ 在 $K$ 惰性，$\Phi=K_p$，$\mathcal A=\mathcal O_\Phi$，$A_b=\mathcal A/p^b$。在物理 $E$ 上取 $\rho$ 为原 $\mathcal A$ 一维 Tate 角色，$W=\rho^{-1}(1)$，$V=W^*(1)=\rho$；对偶中的系数对偶用 $\mathcal A$-线性定义，因 $\Phi$ 未分歧，整数的迹对偶确为本格。以下不要求 $\theta_+$ 或 $\theta_-$ 在 $\mathbf Q_p$。所有有限层在同一 $p$ 上作。

### 30.1. 有限层Fitting零

两曲线根数 $+1$，各自秩恰二已由原 §26 鉴定。对 $\mathbf Q$ 上椭圆曲线的通常 $p$-parity 给 $s_E$ 偶（好超奇异处同样适用）。全 $\Sha[p^\infty]$ 无限故 $s_E\ge4$。在 $K/\mathbf Q$，两半差一个二次扭 $\chi_K$，其对应曲线与 $E$ 有有理三同源。因此 $K$ 上通常 $p^\infty$ Selmer 的 $\mathcal A$ 余秩为 $s_E$。这一步用 $p\ne2,3$ 的两项有理分解及度三同源，不要求在 $\mathbf Q_p$ 上分裂 $\mathcal A$。唯一 $p$ 位的有限 Kummer 子群 $\mathcal A$ 余秩一，由 $E(\Phi)$ 形式对数可见。其余坏位有非平凡素于 $p$ 的惯性特征，模 $p$ 时特征仍非平凡，局部余维不变。故对偶的 strict Selmer 至少含 $(\Phi/\mathcal A)^{s_E-1}$。将通常 Selmer 限制到唯一 $p$ 位的零核即得此下界，无须先定其有限余项。

用 Burns–Sakamoto–Sano 的基域 $F=K$，母塔取避固定平滑素并含全 $p$-射线及圆分 $\mathbf Z_p$ 的最大允许阿贝尔 pro-$p$ 扩张。类数一，$\mathcal O^\times=\mu_6$，故他们的 $K(1)=K$、$K_{p^\infty}=K(\mu_{p^\infty})$。这里的秩一 Euler 系统即先在全 $f$ 射线用原 Robert 单位取物理 $\rho^{-1}$ 扭、再取层间真实 corestriction 的 $1069$-平滑源。Kato 15.9.1–2 的平滑是 $1069^2-1069[g_{1069}]$；在含额外水平标记时 $g_{1069}$ 同时移动全部标记。素理想 $\mathfrak l$ 的欧拉因子为 $1-\rho(\mathrm{Fr}_{\mathfrak l})^{-1}[\mathrm{Fr}_{\mathfrak l}]^{-1}$，正是 $\det(1-\mathrm{Fr}_{\mathfrak l}^{-1}X\mid W^*(1))$。其来源是新 $\mathfrak l$ 的全本原标取范数，包含所有 $\mathfrak l$ 分点减零分支、同步移动旧标和逆 Tate 基；这是椭圆单位的 Euler 分配式。到任意有限阿贝尔 $p$-层以原射线的 corestriction 定义，按真实射线最小模去除多余因子。全 $p$-塔的相容 Kummer 类及此加素关系在 §2.2 源与原 JLK §3 所给；不使用在含水平 $p$-挠群环上的 Iwasawa 主猜想。

核 BSS III §3.1。塔含除有限例外外的一切 $K(\mathfrak l)$ 及所需圆分塔。H0 来自 $W$ 的好 Frobenius 数复绝对值为 $\sqrt{N\mathfrak l}$，其任何 $p$ 幂非一。H1 因 $\bar W$ 一维。H2 可取 $\tau=1$。H3 的 $K(W)K(\mu_{p^\infty})/K$ 阿贝尔，$p$ 位物理 LT 惯性包含同时在 $\bar W,\bar V$ 上为 $-1$ 的元素（其行列式一）；Sah 引理杀两个 $H^1$。H4 因 $p>3$。H5 在 $p$ 处两剩余角色是 $\tau,\tau^p$，均非平凡；在原 $f$ 的每个素处由本原导子有非平凡的有限惯性，阶素于 $p$。为同时满足平滑的禁入条件和 BSS II 假设6.4，明确取 $S=S_p\cup S_{\rm ram}(W)\cup\{\mathfrak c,\bar{\mathfrak c}:\mathfrak c\mid1069\}$。在1069的两素，$\rho$、$W$ 均未分歧。由 Hasse 界 $\#E(\mathbf F_{1069})<(\sqrt{1069}+1)^2<1136<p$，两格的 $\mathrm{Fr}-1$ 皆为单位；故两剩余局部 $H^0$、Tate对偶的 $H^2$ 和非$p$处Euler公式给的 $H^1$ 全零。加入这两位不改变原或strict Selmer。母塔在这两处不分歧而在其余允许素包含全部阿贝尔pro-$p$扩张，故确含每个 $\mathfrak q\notin S$ 的 $K(\mathfrak q)$；III的H5在新增两位亦已支付。以上给出有限层 canonical Selmer 的 core rank 一和需要的 cartesian/core-vertex 条件，见 BSS III 定理 3.14 与 §3.7。canonical 在 $p$ 为 relaxed，其对偶在 $p$ 为零。

取 $\mathfrak l_i=(\ell_i)$ 如 (AF2)，$\ell_i\equiv-1\bmod 3n p^b$，避相同固定有限例外。两者是 $K$ 的真素，剩余大小 $\ell_i^2$。物理 $\mathrm{Fr}_{\mathfrak l_i}=[-\ell_i]\equiv1\bmod p^b$，$\mu_{p^b}$ 与 $\mu_6^{1/p^b}$ 的分裂条件同样满足。BSS II §6.3 的 $\mathcal P_b$ 因此确含所用两个素，容许度二素；其全群 $H_i=\mathrm{Gal}(K(\mathfrak l_i)/K)$ 各循环、阶为 $(\ell_i^2-1)_p$，张量 $H_i\otimes A_b$ 自由秩一。取生成元 $\sigma_i$。$\mathcal A$ 自对偶且局部 $p$ 位两角无不变量，$p^\infty$ 的严格可除子群的 $p^b$ 挠提升为有限层的 strict Selmer：全域 $H^0(K,V\otimes\Phi/\mathcal A)=0$，在 $p$ 同为零，故期望的零局部确提升为零；在其余良位标准未分歧条件由非分歧类的长正合或有限 Kummer 条件给出，原导子位仍无不变量。于是有限层对偶 $D_b^\vee$ 有商 $A_b^{s_E-1}$，故当全坏时 $\operatorname{Fitt}_{A_b}^i D_b^\vee=0$，$i=0,1,2$。这里每一个 $b$、每一对已选定的水平素上直接应用，不从整数极限推回。

用 BSS II 接受稿定理 5.4(iii) 与 6.15（arXiv 早稿的前者为 5.2）。Kolyvagin 系统的第 $i$ 理想由所有 $\nu(\mathfrak n)=i$ 分量在 $A_b$-线性泛函下的值生成，包含在上述 Fitting 理想内。$A_b$ 为自内射的主 Artin 局部环，有限模的 $A_b$ 对偶分离每个元素，故 $\kappa_{\mathfrak n}=0$ 对这里 $\nu=0,1,2$ 的各平方自由 $\mathfrak n$。特别不能把三个控制理想零只读成一个 augmentation 数值零。由同书命题 6.13、定理 6.15 前的修正公式，$\kappa'_{\mathfrak n}$ 是
$$
 \mathrm{res}\,\kappa'_{\mathfrak n}=
   \prod_{\mathfrak l_i\mid\mathfrak n}\!
      \left(\sum_{j=1}^{|H_i|-1}j\,\sigma_i^j\right)
        c_{K(\mathfrak n)} \pmod {p^b}.                              \tag{AK1}
$$
$\mathfrak n=1$ 时无修正；单素时一阶对角行列式为零；两素时除裸 $\kappa'_{\mathfrak n}\otimes(\sigma_1-1)(\sigma_2-1)$ 外，只有 $\kappa'_1$ 乘 $-\bar P_1^{\,2}\bar P_2^{\,1}$。$\kappa'_1=0$，而两个循环的一次张量经所选生成元是 $A_b$ 本身，故右方实际裸导数对两素也严格为零。若将其置入更大水平群，仅作 restriction，未除新层次数。上述证明适用一切合格的两素，纵使选择它们时完全不看 Mordell 点或旧严格 Selmer 的局部值。

### 30.2. LT标记运输及真实一次微分

令 $\varpi=-p$，$\Phi$ 残域大小 $q=p^2$；好超奇异物理曲线满足 $[\varpi]\equiv\mathrm{Fr}_q$，其形式群为 $\Phi$ 上严格 LT 模型。唯一正切一的整坐标变化可如原 CB 的逐阶 LT 构造。$\xi_j=\Pi/p^j$ 为原物理分点，改为 $P_j=(-1)^j\xi_j$ 后 $[\varpi]P_{j+1}=P_j$。在原 $f\mathfrak l_1\mathfrak l_2 p^j$ CRT，$f$ 权先给 $\varepsilon(p)^j=(-1)^j$，两水平分量同时有 $p^{-j}$，原野分量为 $(-1)^j[\alpha w]P_j$，$\alpha=(fl_1l_2)^{-1}\in\mathcal A^\times$。用 $V_f(-P)=-V_f(P)$ 的乘法张量记号，两个 $(-1)^j$ 精确抵消，将水平位换成 $\varpi^{-j}$。好约化与素于 $p$ 挠点的唯一非分歧提升说明在这些标记上算术 $\sigma=\mathrm{Fr}_q$ 正是 $[\varpi]$。原物理 $V_f$ 在 $K$ 定义：每个实际射线元 $a$ 作用为 $[a/\varepsilon(a)]$，其有限权为一，故各整标系数下降，无须 $\theta_\pm$ 分别在 $\Phi$ 有根。于是所读实际 Coleman 系数列为完整纤维和
$$
 U_h(Z)=\sum_{u,v\mapsto h}
 V_f\big([u]R_1+[v]R_2+[\alpha]Z\big),
 \qquad u_j=(\sigma^{-j}U_h)(P_j).                                  \tag{AK2}
$$
原 $\Delta$ 投 $e_\tau$、连续 $\langle w\rangle^{-1}$ 逆 Tate 扭同步进行。核 $p'$ 的所有 $f$、$\ell_i$ 标签、$\mu_6$ 都先在各 $h$ 纤维加总再作半局部非分歧 $p$-扩张上的读者。$\mathcal NU_h=\sigma U_h$ 在实际 $e_\tau$ 上由 $[\varpi]_*V_f=V_f$ 确立，规范常数不贡献；无普通 $\beta$ Euler 或另一独立 $p$-素。导子 $f$ 之外的非零辅助分量使原函数在此盘为整单位。绝对 Dlog 用物理 $\omega$。

为说明 (AK1) 真能在 $p^b$ 上传递，令 $L/\Phi$ 为 $K(\mathfrak l_1\mathfrak l_2)$ 的任一 $p$ 处完成，未分歧且为 $p$ 幂度。中心剩余时 $\mathrm{H}^0(L,\bar W)=\mathrm{H}^2(L,\bar W)=0$，两者均由未分歧扩张仍保留的惯性 $\tau,\tau^p$。在 $L$ 上的原 $\Phi$-LT 竖塔以 $\mathcal A[[\Gamma_p]]$ 表其逆 Tate 扭；当地完美复形模极大理想只有一次（该次维数 $2[L:\Phi]$），以消单位矩阵/Nakayama 得一次自由模及所有系数商的基变换，尤其
$$
 H^1_{\rm Iw,tw}(L)/(\Gamma_p-1,p^b)
        \ \simeq\ H^1(L,W/p^b).                                    \tag{AK3}
$$
左边指原 $\Delta$ 所选一支的扭后当地上同调，$L$ 未被当作新的 LT 基域。以 Kummer–Shapiro 将它认作 $\Phi$ 竖塔 norm-coherent units 的原等型；可能的 valuation 商为平凡 $\Delta$ 角，根单位的角为 $\operatorname{Norm}\tau=\tau^{p+1}$，均不进入所选分量。原整 Coleman 映射 $\mathrm{CW}_1=(D\log U)(O)$ 在实际 $\sigma$-扭系数上定义，作用 $[\gamma]^*$ 的导比乘 $\gamma$，故经物理逆 Tate 扭杀 $\Gamma_p-1$。其整性及有限层相容用 CB8 的当地坐标或 Z12 的同一个有限范数紧性证明，此处模 $p$ 为 $\mathcal N U=\sigma U$ 是 $q$ 次 Frobenius。只用它自 (AK3) 到 $\mathcal O_L/p^b$ 的映射，既不要求此映射单射，亦不除未分歧度。

给 (AK1) 的实际局部零施此整映射，固定几何嵌入后按 (AK2) 展开，各 $j$ 加到相应全 $p'$ 陪集的 $L_i(u)$，两次导数的反标签负号相乘为正。$[\alpha]$ 的导为 $\alpha$，纯 Tate、拟同构及 $1/6$ 只作共同 $p$ 单位。$1069$ 的第二项同步移动两个水平标，其在原 $A_b[H_1\times H_2]$ 是可逆因子（增广 $1069^2-1069$ 是单位）。更具体地，换 $u,v\mapsto1069u,1069v$ 后，两个对数平移；其多出的常数、单对数和由完整 $[l_i]$ 分配 $\sum_{U\ne O}G(P+U)=l_iG([l_i]P)-G(P)$、$G(O)=0$、$l_i\equiv1\bmod p^b$ 精确消去，见 Z13。故两素原完整 (AF2) 在每个有限精度严格为零。结论是全坏 $\Longrightarrow$ 所有指定原 $(+,+)$ 水平矩为零；证明不含惰性位有限射线 $\mu=0$ 假设，也没有给出这些矩的反向非零。

[BSS II，命题 6.13、定理 5.4 与 6.15](https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf)。[BSS III，§§3.1、3.4、3.7](https://arxiv.org/abs/1902.07002)。[Dokchitser–Dokchitser，$\mathbf Q$ 上通常 $p$-parity](https://arxiv.org/abs/math/0610290)。

## 31. 原双水平四元数坐标与完整超奇异母的非零

**状态：以下坐标恒等式与母形式非零已证明，尚未给原指定双矩非零。**

沿§§29–30的AF1–3、AK1–3，取特征 $p$ 惰性，原物理曲线和全部原 $f=n\delta$ 标记保持，$n=178$ 或 $356$。本节的四元数式仅在特征 $p$ 使用；它不把特征零的 $p^b$ 读数放到特殊纤维上。

### 31.1. 两个角是同一 $K$ 数的局部剩余符号

设 $\Pi_p$ 是物理曲线 $E/\mathbf F_p$ 的真实 $p$ 次 Frobenius。$\Pi_p^2=-p$，且 $\Pi_p c=\bar c\Pi_p$ 对原 $\mathcal O$ 作用成立，故
$$
 \operatorname{End}^0(E)=K+K\Pi_p,\qquad
 \operatorname{Nrd}(a+b\Pi_p)=N_{K/\mathbf Q}(a)+pN_{K/\mathbf Q}(b).
$$
关系由 $\omega$ 在 $p$ 剩余中的共轭和 Frobenius 特征式得出。$K+K\Pi_p$ 四维且为除代数，已是全部几何有理自同态。对每个实际能到达的带级结构、带标定微分终顶 $v=(E_v,T'_t,\omega_v)$，选一次固定可分 $h_v:E_v\to E$，度 $d_v$ 与 $fp$ 互素。例如可取任一先前到达它的同源的对偶。终顶只有有限多个，故以下可一并避 $\ell_i\mid d_v$。令
$$
 I_v=h_v\operatorname{Hom}(E,E_v)\subseteq \operatorname{End}(E),\qquad
 h_v^*\omega_E=c_v\omega_v .
$$
取 $\mathcal A_v(\ell_1,\ell_2)$ 为 $I_v$ 中满足以下三件事的 $\alpha=a+b\Pi_p$：$N(a)+pN(b)=d_v\ell_1\ell_2$，$\alpha T_t=h_vT'_t$ 对全部原标记成立，$\alpha^*\omega_E=c_v\omega_E$。此末式等同 $a\bmod p=c_v$，按原 $\mathcal O\hookrightarrow\operatorname{End}(\operatorname{Lie}E)$ 的嵌入。确切地，由 $\omega\alpha-\alpha\omega=(\omega-\bar\omega)b\Pi_p$ 可写出 $a,b\Pi_p$ 的两个有理投影。$\omega-\bar\omega$ 在 $p$ 是单位，故 $a,b$ 在 $K_p$ 均整（后者也由除代数赋值 $v(b)+1/2\ge0$ 得）。Frobenius 的导数为零。在 $\ell_i\nmid 3p$ 这两投影同样整。不同晶格 $I_v$ 无须取相同基。

每个 $\alpha$ 唯一分解为 $h_v\phi$，因 $h_v$ 是同源。对 $f$ 挠点 $h_v$ 单射，且 $c_v\ne0$，所以原标及 $\phi^*\omega_v=\omega_E$ 均由以上条件准确恢复。$\deg\phi=\ell_1\ell_2$，其核唯一地为 $C_1+C_2$。反向从给定的两条线及其终顶，唯一同构至所选 $v$，因固定全部本原 $f$ 标可推出固定 $E[89]$，因此消去所有非平凡曲线自同构。例如标记的加法张成 $\mathcal O/f$，且该模内含 $E[89]$。这给出真的双射，无须除自同构群阶。

固定各原 CRT 基 $R_i$，用 $\Pi_p R_i=[u_i]R_i$ 定义 $u_i\in\mathbf F_{\ell_i^2}^{\times}$，则 $u_i\bar u_i=-p\bmod \ell_i$。$\ell_i$ 惰性且在 $N(\alpha)$ 中指数一。若 $a$ 或 $b$ 在此处零，范数式迫另一项也零，而相应范数有至少二次 $\ell_i$，矛盾。于是对 $\ker\alpha$ 在 $E[\ell_i]$ 的非零点 $[t]R_i$ 有
$$
 a t +b u_i\bar t=0,\qquad 2 L_i(C_i)=L_i(b/a)+L_i(u_i).
$$
这里 $L_i(\bar t)=-L_i(t)$，且 $L_i(-1)=0$。对上述所有 $\phi$ 加总，每个 $\ker h_v$ 在这些素处为零，所以 $\ker\alpha[\ell_i]=C_i$。过顶计的常数平移不依 $v$：两个 $R_i$ 是原出发曲线的标签。由真实 $[\ell_i]$ 分配和 $G(O)=0$ 得全零或单对数的横纵边和在模 $p$ 严格零（未加权的邻接和亦由 AF 有符号式为零）。故
$$
 4\mathcal K_{\ell_1,\ell_2,1}=
 \sum_v \mathscr E(v)
     \sum_{a+b\Pi_p\in\mathcal A_v(\ell_1,\ell_2)}
       L_1(b/a)L_2(b/a) \quad \text{in }\overline{\mathbf F}_p.      \tag{AN1}
$$
所有 $L_i$ 都落原 $\mathbf F_p$。每处 $L_i(b/a)$ 由这一处的 $p$ 次剩余符号确定，例如选择 $\mathbf F_{\ell_i^2}^\times$ 的生成元后先取 $(\ell_i^2-1)/p$ 次方，再在所得 $\mu_p$ 中取相对对数。若只选择 $p$-Sylow 生成元，则此式和 $L_i$ 可差一个固定 $\mathbf F_p^\times$ 倍，须两边同步。两个符号的自变量是同一个 $b/a$，且所有 $a,b$、终顶以及原 $f$ 射线条件都在 (AN1) 中。独立指定两个辅助素的 Frobenius、同时忽略 $\operatorname{Nrd}\alpha=d_v\ell_1\ell_2$，不能证明此和非零。

### 31.2. 原带级函数在每一完整 Weil 分量的超奇异限制非零

用 $M=3n$，$\delta^{-1}=-\delta/3$，故 $T_t$ 在真正 $E[M]$ 上的二坐标是
$$
 t=a+b\omega,\quad (x,y)=(2b-a,b-2a)\pmod M .
$$
此处 $M=534$ 或 $1068$ 都杀相应标，原 $1068$ 归一与它给同一 $D\log$，因两 Miller 函数相应幂的除子相同。对任意标记的光滑椭圆曲线作同一 $D\log$ 在 $O$ 的读数，得权一模形式 $\mathscr E$。光滑处由逐标 Miller 对数微分及总留数零可见。在任一个 cusp 用 Tate 参数 $q$、点 $w_t=\zeta_M^x q^{y/M}$、$0\le y<M$；真实 Miller 比的乘法表达（差一个不影响 $D\log$ 的常数）是
$$
 w^{-y}\big(\theta(w/w_t)/\theta(w)\big)^M,\quad
 \theta(w)=(1-w)\prod_{k\ge1}(1-q^kw)(1-q^k/w).
$$
$w\mapsto qw$ 不变由实际 $\theta(qw)=-w^{-1}\theta(w)$。$\sum_t\varepsilon(t)=0$ 消去统一的分母导数。在 $w=1$ 用 $D\log\theta(1/u)=1-D\log\theta(u)$，$D=w\,d/dw$，得剩余各项在 $q^{1/M}$ 无负幂；$y=0$ 的标记有 $1-\zeta_M^x\ne0$，固定 $p\nmid M$ 时是整单位。故所有 cusp 均整且无极，权一由微分尺度 $a^{-1}$ 给出。

在上述标准 cusp，$Q=q^{1/M}$ 的一次项只来自 $y=\pm1$。$y=1$ 给 $+\zeta_M^x$，$y=-1$ 给 $-\zeta_M^{-x}$；$t\mapsto-t$ 的原权为 $-1$，两束相加给二倍。$y=1$ 即 $t=\omega+a\delta$、$a\bmod n$，$x=3a+2$。于是
$$
 [Q]\mathscr E=2\zeta_M^2\sum_{a\bmod n}
             \varepsilon(\omega+a\delta)\zeta_n^a.                  \tag{AN2}
$$
这些 $t$ 在 $2,3,89$ 全部本原，$\delta$ 权沿整个纤维恒定。对 $2$ 或 $4$ 与 $89$ 用 CRT 分离加法特征，局部频率各自素于模数。$89$ 因子是 $\sum_{a\in\mathbf F_{89}}\chi_{89}(\omega+a\delta)\zeta_{89}^{ja}$，$j\ne0$。$\operatorname{Tr}(\omega+a\delta)=-1$，此 $89$ 点在射影化后遍历除迹零线以外的所有 $\mathbf F_{89}$ 线。$\chi_{89}$ 在有理标量上平凡，是射影循环商阶 $90$ 上的六次角，故被加权的 $89$ 个值并非全相同。$\Phi_{89}(X)=1+\cdots+X^{88}$ 在 $\mathbf Q(\mu_{12})$ 仍不可约，故该非零频率和非零。正支二处的两项为 $\omega-\omega^2$。负支四处 $a\mapsto a+2$ 使乘性因子与奇加法频率均变号，因为在 $\mathbf F_4$ 有 $\operatorname{Tr}(1/(\omega+a))=1$。剩余 $2(\varepsilon_4(\omega)+i^j\varepsilon_4(\omega+\delta))$，$j$ 奇，因 $\pm i\notin\mu_6$ 而非零。各因子互乘得 (AN2) 为固定非零代数整数。改变 Weil 配对分量相当于把加法 $\zeta_M$ 换作其它本原根；上述全部局部非零证明仍成立。

所以在除有限素之外的每个 $p$，模 $p$ 的该固定 $\mathscr E$ 在各几何 Weil 分量上为非零权一形式。若在该分量所有超奇异点均为零，除以 Hasse 不变量（权 $p-1$，每个超奇异零点恰为简单，cusp 非零）将给紧光滑模曲线上权 $2-p$ 的全纯形式。Hodge 线丛次数正，故此形式必零，矛盾。这样得到真正的原权一函数在超奇异有限模上非零，而出发点因原正秩有 $\mathscr E(E)=0$。这个结论仍没有分离 (AN1) 的 $\mathscr E$ 与其中的指定两处局部对数权，亦未证明 (AF2) 非零。

[Katz，Hasse 不变量与完整级模曲线，§2](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf)。

## 32. 真实两角形式的首项与固定第一Cartan后的原邻点非恒

**状态：本节所列恒等、整性及比较已证明；原指定读数的独立非零或目标估值上界仍未证明。**

采用 AF、AK、AN 的两条物理曲线，$M=3n$。固定足够大、惰性于 $K$ 的研究素 $p$，排除 (AN2) 固定系数的有限异常素。水平素 $\ell_i\equiv-1\bmod Mp$，另取 $\ell_i\equiv3\bmod4$，互异。原研究只准两条实际 $\mathcal O/\ell_i$ 标尺；以下把能证明的换帧结果与此保留条件写明。

### 32.1. 满级曲线上实际两条角的译形

在 $X(MD)$ 上（$D=\ell_1\ell_2$），以每个固定的 $\mathbf F_{\ell_i}$-线性标尺辨认 $\mathbf F_{\ell_i^2}\simeq\mathbf F_{\ell_i}^2$。满级结构再将它送入 $E[\ell_i]$，由此在各条线定义原 $L_i$。$B_{12}$ 是逐线的 $L_1(C_1)L_2(C_2)$ 乘真商曲线上 $\mathscr E$，总和即物理 (AF2) 所用形式的译算子；在出发点须代入指定的两真实标尺。$B_1$ 只保第一条线，定义在 $X(M\ell_1)$。所有同源在该特征均有限 étale，微分逐次按拉回等于原微分规范。它们延至 cusp 的权一性也由以下 Tate 计算。

给 Tate 曲线参数 $q$，阶 $\ell_i$ 的线有 $\mu_{\ell_i}$ 及 $C_j=\langle\zeta_{\ell_i}^j q^{1/\ell_i}\rangle$，$j\in\mathbf F_{\ell_i}$。若均取后一类，真商是参数 $\zeta_D^j q^{1/D}$ 的 Tate 曲线，$j\bmod\ell_i=j_i$，同源由乘法坐标恒等给出，因而微分不变。取 $Q=q^{1/(MD)}$ 及根 $\zeta_D^{\,j M^{-1}}Q$，其 $D$ 次方恰 $q^{1/M}$。原满 $M$ 标的二指标遂为 $(x,Dy)=(x,y)\bmod M$。若含至少一个 $\mu_{\ell_i}$，原商的 Tate 指数为 $\prod_{\mathrm{mult}}\ell_i/\prod_{\mathrm{other}}\ell_i$；在 $Q$ 中首非常数项的可能次数至少 $\prod_{\mathrm{mult}}\ell_i^2>1$，满 $M$ 标只置换常数根与级点，微分也仅乘单位。故在这个 cusp
$$
 [Q]B_{12}=c\,\prod_{i=1}^{2}\sum_{j\in\mathbf F_{\ell_i}}
       L_i(C_j)\zeta_{\ell_i}^{h_i j},\qquad
 h_i=(M\ell_{3-i})^{-1}\bmod \ell_i,                               \tag{AP1}
$$
$c$ 即相应原 (AN2)，含全部驯标而非任取函数。对 $B_1$ 同理 $h=M^{-1}$，原 $M$ 帧在商处为 $(x,-y)$。此时 $y' =1$ 对应原 $y=-1$，首系数为原 $c$ 的一次非零频率共轭乘符号，明确为 $-2\zeta_M^{-2}\sum_{a\bmod n}\varepsilon(\omega+a\delta)\zeta_n^{-a}$，由原 AN2 的同一次局部判别仍非零。每个 Weil 配对分量的本原根选择可以改变 $h_i$ 与固定 $c$ 中的单位加法频率，均保以下论证。

在 $\mathbf F_{\ell^2}$ 写一张仿射线图为 $[B(j+k)]$，$B\ne0,\ k\notin\mathbf F_\ell$；遗漏线为 $[B]$。减 $L(B)$ 后所得函数 $r(j)=L(j+k)$ 满足 $r(-j-\operatorname{Tr}k)=-r(j)$，因 $-j-\operatorname{Tr}k+k=-(j+\bar k)$，且 $L(\bar t)=-L(t)$。$r$ 非恒，因全射影线上各 $p$ 值等重数，去掉一点后仍非恒。$\ell\ne p$ 的加法 Fourier 可逆，其非零频率中必有非零值，且上述反对称使 $\pm h$ 成对非零。$\ell\equiv3\bmod4$ 使两者各在一个平方类。保持满级 Weil 值的 $\operatorname{SL}_2(\mathbf F_\ell)$ 的对角元在 $j$ 上作用全部平方尺度。因此可在同一 Weil 分量选 cusp 使指定的 $h_i$ 分别非零。可在两个素独立选 cusp 而保持原 $M$ 帧，因 $\operatorname{SL}_2(\mathbb Z)\to\operatorname{SL}_2(\mathbb Z/MD)$ 满射与 CRT。该改变只用于计算一个模形式的某个 cusp 展开，不改变其定义。故 $B_1,B_{12}$ 均为各几何分量上的非零权一形式。

再核原椭圆点计重。固定任一满级分量，令 $\mu=[\operatorname{PSL}_2(\mathbb Z):\overline{\Gamma(N)}]$，$N=M\ell_1$ 或 $MD$。$N\ge3$、$p\nmid6N$，满级刚性，$X(N)\to X(1)$ 粗曲线映射次数为 $\mu$。权十二判别式只在 cusp 以各宽度为阶为零，宽度和 $\mu$，故 Hodge 线丛在该分量的次数 $\mu/12$。$p>3$ 时 $j=0$ 的堆稳定群为 $\mu_6$，除泛点所共有的 $\{\pm1\}$ 后粗映射分支指数三，故其上几何点恰 $\mu/3$。非零权一截面不能在多于 $\mu/12$ 个不同点为零；所以两条完整 $L$ 的 $B_{12}$ 在至少四分之三的此纤维满级帧非零。该计数含原驯级与两个水平级的全部帧，未指定实际 CM 帧。

### 32.2. 固定出发点、原驯标与第一条实际水平标

固定出发物理 $E$、全部真 $M$ 标及实际 $E[\ell_1]$ 的 $\mathcal O/\ell_1$ 标尺，并取相应有序满基。对第二水平素 $\ell_2\equiv-1\bmod 4Mp\ell_1$（互素重复因子可用最小公倍数），令
$$
 S(D_2)=\sum_{C_1}L_1(C_1)\mathscr E(E/(C_1+D_2),
                      \text{全原标运输},\omega_{C_1+D_2}).         \tag{AP2}
$$
这等于 $B_1$ 在原点的 $\ell_2$-邻顶的值，其中整个 $M\ell_1$ 满基均沿 $\ell_2$ 同源运输。两种求商次序给同一标和微分。对上述同余类任意充分大的 $\ell_2$，该真实 $S(D_2)$ 不是常数，理由如下。

先在目标 Weil 分量中选 $B_1$ 非零的超奇异顶点，由 (AP1) 除 Hasse 不变量的负权论证，或上面 $j=0$ 纤维的计数即得。同一目标分量也有 $B_1$ 零的顶点。具体取出发点的全部满基同时作复共轭，原 Weil 值取逆，正是 $\ell_2$ 的目标分量。对原物理 $\bar\varepsilon$ 在该参数格上用 AF 的 Fourier 证明：$g_{\bar\varepsilon}=-\bar g_\varepsilon=f$ 由加法相位及 $t\mapsto-t$，$G_{\bar\varepsilon}(O)=0$ 亦由非平凡 $\mu_3$ 权（$G_{\bar\varepsilon}(uP)=u^{-2}G_{\bar\varepsilon}(P)$）。故 $\bar\varepsilon$ 的单水平原 $L_1$ 全和同样准确为零。将此特征零恒等式整体复共轭，权转回原 $\varepsilon$，在全量共轭帧上给所需原 $B_1=0$，继而在指定研究素约化。以全基运输作这一步，避免默认每个标记本来在 $\mathbf F_{p^2}$ 有理。

现只用满级 $M\ell_1$ 的几何超奇异点，暂忘微分框架，因为一个权一值是否为零与此框架无关。Codogni–Lido 定义 1.3、定理 1.6 及 §2.2 给出真实邻接算子 $A_{\ell_2}$ 的谱。在每个 Weil 纤维常数的空间，$A_{\ell_2}$ 为 $(\ell_2+1)$ 乘 Weil 值的 $\ell_2$ 次方置换；其正交补上算子正规、谱半径小于 $2\sqrt{\ell_2}$。满级各自同构群相同（实际平凡），故这里可用标准计数内积。若目标顶的 Weil 值等于源的 $\ell_2$ 次幂，令 $d$ 为一个 Weil 纤维大小，按常数投影及其正交补即有
$$
 \left|(A_{\ell_2})_{v,w}-(\ell_2+1)/d\right|\le2\sqrt{\ell_2}.
$$
$d$ 依 $p,M,\ell_1$ 固定，故两指定顶均可由一条真实 $\ell_2$ 同源到达。对应两个 $D_2$ 在 (AP2) 中一项值零、另一项非零，不需要约定两同源各自诱导的微分框架相同。

最后，$\operatorname{SL}_2(\mathbf F_{\ell_2})$ 作用在原 $L_2$ 权上的线性轨道张成全部质量零的线函数（工作在 $\overline{\mathbf F}_p$）。其各权质量为零，因 $p\mid\ell_2+1$ 且各离散对数等重。反向，对给定非零加法频率按 (AP1) 先用对角改变使其 Fourier 值非零，再在平移子群上按该频率投影。所得向量在无穷线为零，在仿射线为该纯加法特征乘非零常数。所有非零频率给出在此仿射线上的全部点差；变换遗漏线即可张成整条射影线的全部点差。既然 (AP2) 非恒，必有一个真实 $\operatorname{SL}_2$ 换帧的第二 $L_2$ 使双和非零，第一标尺与驯标自始至终已固定。第二个框架若局限于原 CM 标尺上的乘法及共轭，只会把 $L_2$ 变为 $\pm L_2+c$，而常数项被实际未加权分配消去。上述存在的换帧尚不能认作这一组原框架，故不从此结论断言主定理。

[Codogni–Lido，Spectral theory of isogeny graphs，定理 1.6，§2.2](https://arxiv.org/pdf/2308.13913)。

## 33. 两条原不可分裂Cartan角的中心特化与剩余测试直线

固定 AF、AK 的一条物理曲线 $E_{\pm89}$，$\Lambda=\Pi\mathcal O$ 以该曲线的良约化微分规范。取惰性研究素 $p>1136$，两个不同的惰性有理素 $\ell_i\equiv-1\pmod {3np}$，$f=n\delta$，$F=f\ell_1\ell_2$。$R_i=\Pi/\ell_i$，$T_t=t\Pi/f$，每处 $L_i$ 为 (AF2) 的实际 $p$ 商字符，$\chi_i(t)=\zeta_p^{L_i(t)}$。$\chi_i$ 在 $\mathbf F_{\ell_i}^{\times}$、$\mu_6$ 及 $\delta$ 上平凡，最后一项由 $\delta^2=-3$。类数一给全域理想角色 $\chi_i((a))=\chi_i(a\bmod\ell_i)$，且 $\chi_i(\bar a)=\chi_i(a)^{-1}$。以下先对两条原 CM 标尺作特征零求和，再在原研究位约化。

### 两乘性特化的混合首项

写 $S(C,D)=\sum_{U\in C+D}G(U)$，$G=d\log V_f/\omega_E$。对任意固定 $C$，$\sum_D S(C,D)=0$ 在特征零成立。事实上按 $C$ 先商，再用 AF 的未加权邻接因子 $\ell_2(1+\varepsilon(\ell_2)^{-1})=0$。固定 $D$ 同理。因 $\chi_i$ 各非平凡，去掉坐标轴亦不改变双边和。因此
$$
 \begin{aligned}
 P(\chi_1,\chi_2)&=\sum_{C,D}\chi_1(C)\chi_2(D)S(C,D)\\
 &=\sum_{u,v\ne0}\chi_1(u)\chi_2(v)G([u]R_1+[v]R_2)\\
 &=\sum_{C,D}(\chi_1(C)-1)(\chi_2(D)-1)S(C,D).
 \end{aligned}                                                       \tag{AQ1}
$$
两处水平的全部非零原标记均与 $f$ 标不碰，$S(C,D)$ 在 $p$ 整。取 $\varrho=\zeta_p-1$，则 $P/\varrho^2$ 在研究位整，其剩余正好是原 (AF2) 的 $\mathcal K_{\ell_1,\ell_2,1}$。因此该量非零当且仅当 $v_p(P)=2/(p-1)$，其中 $v_p(p)=1$。

用 (AF1) 中的全 $G(z)=\sum_t\varepsilon(t)X(z-T_t)$。每一项的原点 $[u]R_1+[v]R_2-T_t=w\Pi/F$，其中 $w\bmod f=-\ell_1\ell_2t$，$w\bmod\ell_1=f\ell_2u$，$w\bmod\ell_2=f\ell_1 v$。$\varepsilon(-\ell_1\ell_2)=-1$，而 $\chi_i(f\ell_{3-i})=1$。故整和是 $-\sum_{w\in(\mathcal O/F)^\times}\varepsilon(w)\chi_1(w)\chi_2(w)X(w\Pi/F)$。用 Eisenstein–Kronecker 的恒等 $X(z)=K_1^*(z,0,1;\Lambda)$，先在绝对收敛的 $\Re(s)>3/2$ 写 $\sum_{\lambda\in\Lambda}\overline{z+\lambda}/|z+\lambda|^{2s}$，再延拓到 $s=1$。换元按全部原剩余类合成每个 $(a,F)=1$ 的 $a\in\mathcal O$；尺度在 $1$ 处为 $F/\Pi$。单位作用后每个理想得到六项，其共同理想角色由 $\psi((a))=a/\varepsilon(a)$ 决定。于是
$$
 P(\chi_1,\chi_2)=-6\frac{F}{\Pi}L(1,\bar\psi\chi_1\chi_2)
                 =-6\frac{F}{\Pi}L(1,\lambda),\qquad
 \lambda=\psi\chi_1^{-1}\chi_2^{-1}.                              \tag{AQ2}
$$
第二等式把理想作复共轭，$E$ 在 $\mathbf Q$ 定义故 $\psi(\bar{\mathfrak a})=\overline{\psi(\mathfrak a)}$。$L$ 是原始值，$f,\ell_1,\ell_2$ 上的角色均分歧。更换两个 $R_i$ 仅乘单位 $\chi_1(c_1)\chi_2(c_2)$ 或其逆，对 (AQ1) 的整首项无影响。物理两支仍分别算自己的 $\Pi$ 和六次 $\varepsilon$。

### 固定双导子 Hecke 角色的规范周期

上述 $\lambda$ 自对偶且无穷型 $(1,0)$。Burungale–He–Kobayashi–Ota 的 §6.1.2 定义惰性分歧处 $\mu_p(\lambda_q)=\inf_{x\in\mathcal O_{K_q}^{\times}} v_p(\lambda_q(x)-1)$。在 $q=\ell_1,\ell_2$，实际惯性像恰 $\mu_p$，故每处为 $1/(p-1)$。原来的惰性 $89$ 与 $2$ 各有非平凡素于 $p$ 的惯性值，故贡献零。$\delta$ 在 $K/\mathbf Q$ 分歧。于是 $\mu_p(\lambda)=2/(p-1)$ 恰为 (AQ1) 的总损失。由于 $6F$ 是 $p$ 单位，(AQ1–2) 给出
$$
 \mathcal K\ne0\iff v_p(L(1,\lambda)/\Pi)=\mu_p(\lambda)
            \iff v_p(L(1,\lambda)^2/\Omega_\lambda)=0 .             \tag{AQ3}
$$
最后一步是同书定理 1.11 的 $v_p(\Omega_\lambda/\Pi^2)=2\mu_p(\lambda)$；按研究素良约化选择的 CM 周期与本 $\Pi$ 仅差 $p$ 单位。定理 1.1 在另一个 $r\ne p$ 的反圆分塔的几乎所有正号字符给下界等号，(AQ3) 读的是不附加该字符的原 $\lambda$。

同书引理 3.2 的确定四元数代数在此仅于 $3,\infty$ 分歧。取定义 3.4、3.10、§3.2.3 的原 $p$-整本原 toric 测试向量 $\varphi_\lambda$。公式 (3.7) 在外部字符 $1$、$s=0$ 时用未稳定化向量与实际最优嵌入。$G_0=\mathrm{Pic}(\mathcal O)=1$，故未稳定化环面和为单一 $\varphi_\lambda(x_0)$，并保 $[\mathcal O^\times:\mathbf Z^\times]=3$。此处全部有限导子只有非分裂素，$\lambda,\lambda^c$ 在各处均分歧，故 (3.7) 中删去的局部标准 Euler 因子全为一。固定的 $2$ 次幂、$3$ 与 $\sqrt3$ 均为 $p$ 单位。该测试向量的特征线有实结构。中心特征平凡的 CM 模形式有实 Hecke 特征值，局部测试线的一维性使全向量与其复共轭成比例；取 Hecke 域上的 §3.2.3 本原规范，或在 (3.7) 的分子分母中用同一比例改成平方双线性配对。因此 (AQ3) 正等价于这个指定 $x_0$ 的约化值非零。此处 $B_{3,\infty}$ 用于特征零自守转移；(AN1) 的 $B_{p,\infty}$ 用于原曲线在研究素的几何自同态。二者通过 (AQ1–3) 比较实际读数。

### 两个原惯性位置各自的剩余测试线

以下对 $q=\ell_i$，$k=\overline{\mathbf F}_p$。可将 $B_q$ 的最大整序选为 $M_2(\mathbf Z_q)$，使 $\mathcal O_{K_q}$ 为原不可分裂 Cartan，$T=\mathbf F_{q^2}^{\times}/\mathbf F_q^{\times}$ 在其自身给出的 $\mathbb P^1(\mathbf F_q)$ 上单传递。因为 $\lambda_q$ 的单位角色为正则的 $p$ 阶 $\chi_i^{\pm1}$，其深零超尖表示的 type 是 $\mathrm{GL}_2(\mathbf F_q)$ 的有限尖表示 $\Theta_{\chi_i^{\pm1}}$ 的 inflation。乘未分歧特征不改该 type。$\Theta|_T$ 的特征为 $\mathrm{Reg}_T-\chi_i-\chi_i^{-1}$，可由不可分裂半单元的特征表与 $\dim\Theta=q-1$ 核实。在此有限 type 中有一条 $T$-不变复直线。由于 $K_q^\times=\mathbf Q_q^\times\mathcal O_{K_q}^\times$、中心特征平凡，且 $\pi_q$ 的环面测试直线的重数为一，该直线即 BHKO 的局部测试直线。

令 $D_q$ 是 $k$ 值射影线函数中总和零者对常数的商；$p\mid q+1$ 保证此商有定义。任一稳定整格的 $\Theta$ 约化皆同构 $D_q$。确切地，在 $p$-正则的标量、非平凡幺幂乘标量、互异分裂半单元、不可分裂半单元上，$\Theta$ 的 Brauer 特征为 $q-1,-1,0,-2$。不可分裂情形中 $\chi_i$ 在 $p$-正则元上为一。$D_q$ 的特征恰为射影线置换特征减二份平凡特征，给同一表。在 $D_q$ 上仿射平移群阶 $q$ 素于 $p$，其每个非平凡频率出现一次，平凡频率不出现；$\operatorname{diag}(a,1)$ 传递所有非零频率。因此 $D_q$ 简单，前面的 Brauer 特征等式已决定整个约化。

在原 Cartan 上，若 $[u]\in D_q^T$，则每个 $t$ 的 $u(ts)-u(s)$ 与 $s$ 无关，构成 $T\to k^+$ 的加性同态。因 $T$ 循环且 $p\mid q+1$，该同态是原离散对数 $L_i$ 的一倍，余项为常数。反向 $\sum_s L_i(s)=0$，且 $L_i$ 非恒，故 $D_q^T=k[L_i]$。原始整测试向量的约化非零，故恰张成这条指定直线。两个局部向量均已确定；确认其在全球的指定 $x_0$ 同时被检出，等价于 (AQ3) 的原双导子等号，目前未由测试向量各自在本地非零推出。

[BHKO，定理 1.1、1.11，引理 3.2、3.8，式 (3.7)，备注 4.10 及引理 6.1](https://arxiv.org/pdf/2408.13932)。[Vatsal，*Test vectors for some ramified representations*，§1.3、§2，深零不可分裂环面 type](https://arxiv.org/pdf/1806.07856)。

## 34. 原两角在固定判别式三向量上的完整收缩

固定 $E_{89}$ 或 $E_{-89}$，保留其完整物理 $f,\varepsilon,\Pi$。取 (AQ1–3) 的研究惰性素 $p$ 和两水平惰性素 $q_1,q_2$，$q_i\equiv-1\pmod{3np}$，$c=q_1q_2$，$\chi=\chi_1\chi_2$。这里只使用原 $\mathbf F_{q_i^2}^{\times}$ 设定的两不可分裂 Cartan。

取 BHKO 定义 3.10 中原 $\psi$ 自身在 $B=B_{3,\infty}$ 上的向量 $F_\psi$。可取固定的实有理整向量：来自 $E/\mathbf Q$ 的全部好 Hecke 本征值是整数，各处分歧 toric 不变性和层级由有理线性方程给出，强重数一及各局部测试线重数一给一条有理直线。取其本原整数生成元使对全部充分大 $p$ 属 §3.2.3 的原始规范。$\Omega_\psi=8\pi^2(\phi,\phi)/\langle F_\psi,F_\psi\rangle$ 使用同一选择。令 $\mathcal R_f=\mathcal O_K+f\mathcal O_K j$，最大整序 $\mathcal O_B=\mathcal O_K+\mathcal O_K j$，$j^2=-1, ja=\bar a j$。$\mathcal R_f$ 的判别式 $3N(f)$ 等于 CM 新形式的原导子，各素 $q\mid f$ 的局部描述是 $\mathcal O_{K,q}+f\mathcal O_{B,q}$，为最优嵌入的 BHKO 定义 3.6 的局部序。原 R736 §1 的极大性、双边范数欧几里得及 $\mathcal O_B^\times=\mu_6\sqcup\mu_6j$ 在此直接适用。令 $x_0$ 是相对于该原 toric 嵌入的单位类。

令 $T_i=\mathbf F_{q_i^2}^{\times}/\mathbf F_{q_i}^{\times}$，在原 Cartan 上以固定基将其等同于 $\mathbb P^1(\mathbf F_{q_i})$ 的出线。选择初始线只给下面每处乘性特化乘 $\mu_p$ 单位，并在加性首项给常数平移。Cai–Shu–Tian 定理 1.8 对固定 $\pi_\psi$ 取环类特征 $\chi$、合成原始导子 $c$。在 $q_i$ 不分歧的 $\pi_{\psi,q_i}$ 使用朝原格相邻顶的一步 translate；其余位置仍用原测试向量。因为 $\chi$ 在 $f$ 各处分歧度为零，在有理 $2,89$ 的一致化元上平凡，在 $3$ 上同样因 $\chi(\delta)=1$ 平凡，原分歧位置的局部 test 未变。其实际环类群为
$$
 \operatorname{Pic}(\mathcal O_c)=(T_1\times T_2)/\operatorname{im}(\mathcal O_K^\times),
 \qquad |\operatorname{im}(\mathcal O_K^\times)|=3 ,
$$
由类数一及 $\mathcal O_c^\times=\{\pm1\}$。用未经稳定化的测试向量记合成导子 toric 和为
$$
 Q_\chi=\frac13\sum_{C,D}\chi_1(C)\chi_2(D)F_\psi(x(C,D)),       \tag{AR1}
$$
其中 $x(C,D)$ 的两个新位置是原 $x_0$ 沿 $C,D$ 走出的真相邻格，分歧级仍为原 $f$。相同的格可从局部 $\mathbf Z_q+q\mathcal O_{K,q}\subset\mathcal O_{K,q}$ 的 $T_i$ 全轨取得，稳定子为有理标量。射线反互反约定若取逆，须两个特化同步取逆，对以下乘积与两次导数均无影响。每一边缘的总和在特征零准确为 $a_{q_i}(E)F_\psi(x_{\rm other})=0$，因为 $q_i$ 惰性。故 $Q_\chi/\varrho^2$ 整，$\varrho=\zeta_p-1$，在研究位的剩余是 $K_B/3$，其中
$$
 K_B=\sum_{C,D}L_1(C)L_2(D)F_\psi(x(C,D)).                        \tag{AR2}
$$
$Q_{\chi^{-1}}/\varrho^2$ 有同一个剩余。

Cai–Shu–Tian 定理 1.8、1.10 的导子因子为 $\lVert c^2\rVert^{1/2}=c$；BHKO 修订本印页 21 式 (3.7) 把单素导子 $r^s$ 放在 $|P|^2$ 的分母第一幂。两处基本均是固定未分歧表示、原始一次分歧环类特征，局部格的最优导子为 $q_i$，两处相乘给 $c=q_1q_2$。原 $f$ 各处分歧的两项 $L$ 因子均一，在 $q_i$ 由于 $\chi_i$ 分歧也是一。$[\mathcal O_c^\times:\mathbf Z^\times]=1$，$\Sigma_D=\{3\}$。固定实向量的 $Q_{\chi^{-1}}$ 是 $\overline{Q_\chi}$。因此
$$
 \frac{Q_\chi Q_{\chi^{-1}}}{c}
 =2\sqrt3\frac{L(1,\psi\chi)L(1,\psi\chi^{-1})}{\Omega_\psi}.
                                                                    \tag{AR3}
$$
这里用原 CM 分解，同书式 (1.6)。另一方面把 (AQ2) 同时用于 $\chi$、$\chi^{-1}$，得两值之积乘 $36 f^2 c^2/\Pi^2$，其 $\varrho^4$ 系数为 $\mathcal K^2$。合并得
$$
 (K_B/3)^2=\overline{\frac{2\sqrt3\Pi^2}{36 c f^2\Omega_\psi}}\ \mathcal K^2 .
                                                                    \tag{AR4}
$$
这里 $c\equiv1\bmod p$。余系数存在且非零，因固定原 $\psi$ 的各 ramified inert 局部 $\mu_p=0$，BHKO 定理 1.11 给 $v_p(\Omega_\psi/\Pi^2)=0$。$K_B\ne0$ 与原发生在 $E$ 物理研究素上的 $\mathcal K\ne0$ 完全等价。向量 $F_\psi$、其全部有限维整值和判别式三的 $X_f=\mathcal O_B^\times\backslash\widehat{\mathcal O}_B^\times/\widehat{\mathcal R}_f^\times$ 均固定，与 $q_1,q_2,p$ 无关。

其整数四元数式也可逐项固定。出发右理想由 $\alpha=a+bj$、$N(a)+N(b)=c$ 生成，按 R736 (19) 返回的 $f$ 处代表是 $\bar\alpha=\bar a-bj$ 作用于 $x_0$；每个理想的生成元共十二个。出线是 $\operatorname{im}\alpha\bmod q_i=\ker\bar\alpha\bmod q_i$。在原不可分裂表示 $j(z)=u_i\bar z$、$u_i\bar u_i=-1$ 中，出线 $[z]$ 因而满足 $\bar a z=b u_i\bar z$，所以 $2L_i([z])=L_i(ab)+L_i(u_i)$。$a,b$ 均为单位模 $q_i$，否则两范数均被 $q_i^2$ 整除。选择原标尺的乘法基使 $L_i(u_i)=0$ 总可行，因 $p$ 为奇数；不作这项选择，边缘总和仍消掉所有常数。故
$$
 48 K_B=\sum_{N(a)+N(b)=c} L_1(ab)L_2(ab)\ F_\psi((\bar a-bj)x_0).
                                                                    \tag{AR5}
$$
此处两个角的自变量是同一完整 $ab$；$\ell$ 出线用像以及返回标记用左 $\bar\alpha$ 的次序不能互换。所有 $a,b$ 非零，$\gcd(Na,Nb)=1$，因其共有有理素若存在只能是 $c$ 的惰性素，迫该素平方整除 $c$。原 Néron 微分尺度留在 (AR4) 的固定常数。

[Cai–Shu–Tian，*Explicit Gross–Zagier and Waldspurger formulae*，定理 1.8](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)。[BHKO，式 (1.6)、(3.7)，引理 3.2、定理 1.11 与备注 4.10](https://arxiv.org/pdf/2408.13932)。

**状态：本节各显示恒等与局部/行/图非零只按各自范围使用；原双角总周期的独立非零仍未证明。**

## 35. 两个原Cartan的完整长行非零占比

沿用 (AR1–5)，令 $l=q_1,\ r=q_2,\ M=3n$。固定充分大的研究素 $p$，再取 $l\equiv-1\bmod Mp$ 充分大，最后取 $r\equiv-1\bmod Mp$ 充分大。全程保留 $F=F_\psi$ 及其原 $f$ 级。$\Gamma=\mathcal O_B^\times$ 有十二元。$\beta,\eta$ 分别遍历范数 $l,r$ 的全部整四元数。在 $\alpha=\beta\eta$ 中，两个原出线依次是 $\operatorname{im}\beta\bmod l$ 与 $\beta D,\ D=\operatorname{im}\eta\bmod r$；返回的原标记是 $\bar\eta\bar\beta x_0$。对每个总右理想，先取其唯一指数 $l$ 第一邻理想，再取第二个邻理想，生成元对恰有 $12^2$ 个。设 $\mathcal V$ 为模 $M$ 的可逆四元数中减范数为 $-1$ 的全体。定义
$$
 H_v(D)=\sum_{N\beta=l} L_1(\operatorname{im}\beta)
       F(\bar v\bar\beta x_0)L_2(\beta D),\qquad
 K_B={1\over 12^2}\sum_{N\eta=r}H_{\eta\bmod M}(\operatorname{im}\eta).
 \tag{AS1}
$$
$M\mathcal O_B\subset f\mathcal O_B$，所以 $v$ 足以决定上式的原标记。$\eta$ 的十二个右生成元给同一求和项。$H_v$ 中所有 $\beta D$ 都来自 (AR2) 的实际格乘法。

保留原标尺。置 $c_i=L_i(u_i)$，其中 $j(z)=u_i\bar z$，故 $L_i(jD)=c_i-L_i(D)$，而 $L_i(uD)=L_i(D)$ 对 $u\in\mu_6$ 成立。设 $L_i^\circ=L_i-c_i/2$，这是对同一原数值取中心。原 $K_q^\times$ 不变测试线受 $j$ 的标量为 $\epsilon(\pi_q)\epsilon(B_q)$，见 BHKO 引理 3.13 证明引用的局部定理；好处 $j$ 本在极大紧群，标量一。有限处标量积为 $+1$，因为原 $E$ 全局符号 $+1$，无穷处两个符号都为 $-1$。所以 $F(x\bar u)=F(x)$ 对原对角的 $u\in\Gamma$ 成立，$\bar u x_0$ 使用 $x_0=1$。从每个左 $\Gamma$ 轨选 $\beta$。因 $AB+(c_1-A)(c_2-B)=2(A-c_1/2)(B-c_2/2)+c_1c_2/2$，故 $H_v/12=\sum_{[\beta]}F(\bar v\bar\beta x_0)(L_1^\circ(\operatorname{im}\beta)L_2^\circ(\beta D)+c_1c_2/4)$。令 $c_{\beta,v}=L_1^\circ(\operatorname{im}\beta)F(\bar v\bar\beta x_0)$，其符号随代表与第二个中心化角同步改变。原标尺附加项完整留在这个逐行式内。

在 $r$ 处将 Cartan 识别为 $\mathbf F_{r^2}^\times/\mathbf F_r^\times$。令 $z$ 为 $D$ 的 $\mathbf F_{r^2}$ 坐标，固定两线性嵌入作比 $U_\beta(D)=(\beta z)/\overline{\beta z}$。作为 $\mathbf P^1$ 到范数一代数环面的有理映射，其一个几何零点和一个极点是两非分裂 Cartan 特征线的 $\beta^{-1}$ 像，二者被 $r$ 次 Frobenius 交换。对不同左轨及充分大的 $r$，这些二点集彼此不交。确实若在特征零重合，$\beta'\beta^{-1}$ 归一化 $K$：一条 $K$ 特征线重合后其共轭线也重合。此元减范数一、在 $l$ 外整，而 $N_{B^\times}(K)=K^\times\sqcup K^\times j$；$l$ 在 $K$ 惰性，加上范数一迫其所有地方估价零，即属于 $\Gamma$。给定 $l$ 共有限多对，特征零不重合只需再删有限多个 $r$；可直接在 $K$ 上固定分裂矩阵模型并约化这两个共轭线来验证。

只要某个 $c_{\beta,v}\ne0$，则以 $0,\ldots,p-1$ 整数代表构造 $R_v=\prod_\beta U_\beta^{[c_{\beta,v}]}$，其几何除子有一处重数非 $p$ 倍。把 $L_2$ 限制到范数一群，$L_2(U_\beta(D))=2L_2(\beta D)$。故 $2H_v(D)/12-L_2(R_v(D))$ 是上式已明确、与 $D$ 无关的域内常数。$L_2$ 在范数一群上满射，取 $k_v$ 具有这个常数的 $L_2$ 值。范数一环面的 $[p]$ 经 $k_vR_v$ 的回拉是几何连通的次数 $p$ Kummer 覆盖，每个 $\mathbf F_r$ 有理点都不分歧；其核的 $p$ 元均在 $\mathbf F_r$。一个有理纤维完全分裂当且仅当原 $H_v(D)=0$。分歧点数至多 $2(l+1)$；Riemann–Hurwitz 给属数 $\le(p-1)l$，Hasse–Weil 遂给
$$
 \left|\#\{D\in\mathbf P^1(\mathbf F_r):H_v(D)=0\}
                  -(r+1)/p\right|\le 2l\sqrt r .
 \tag{AS2}
$$

最后说明所有 $v$ 均真有这样的 $\beta$。BHKO 命题 5.12 给 $F$ 在正号范数分支非零。固定一处 $F(gx_0)\ne0$，除有限个 $p$ 后剩余仍非零。可取 $g$ 在模 $M$ 减范数一：右乘 $\widehat{\mathcal R}_f^\times$ 可调节其减范数，BHKO 引理 3.11 在本原各处分歧级给其范数为 $\operatorname{N}_{K_q/\mathbf Q_q}\mathcal O_{K,q}^\times$，全局仅在 $3$ 留二分支；$x_0$ 属正分支。对每个 $v$，由 $\bar v\bar b=g\bmod M$ 确定一个模 $M$、减范数 $-1$ 的类 $b$。

在这里固定的主同余层 $U(M)$ 上，给定可逆 $b\in\mathcal O_B/M$ 且 $\operatorname{Nrd}b\equiv l\bmod M$，有
$$
 \#\{\beta:N\beta=l,\ \beta\equiv b\bmod M\}
 =\kappa_b(l+1)+O_M(\sqrt l),\qquad \kappa_b>0.
 \tag{AS3}
$$
可取足够细固定层后推回。由范数一群在分裂的 $l$ 处强逼近，固定层 $l$-图内惟一一维本征表示均经减范数。全范数陪集指示函数到这些表示的投影是固定正质量。相应 Brandt 矩阵的其余本征值为绝对值 $\le2\sqrt l$，由 Jacquet–Langlands 与权二 Deligne 界。范数 $l$ 的右理想和落入指定 $\Gamma$-轨的生成元，给这一个矩阵元；对 $M>2$，固定模 $M$ 代表在十二个互异生成元中恰取一个，从矩阵元恰还原 (AS3)。固定有限多类可取公用正下界。至多 $12(l+1)/p$ 个生成元的第一原角等于 $c_1/2$。因此对 $p\gg_M1,\ l\gg_{M,p}1$ 每个 $v$ 皆有 $c_{\beta,v}\ne0$。

并集界和 (AS2) 给出原实际的 $r+1$ 条第二因子线中，至少
$$
 (1-|\mathcal V|/p)(r+1)-2|\mathcal V|l\sqrt r
 \tag{AS4}
$$
条的 $H_{\eta\bmod M}(\operatorname{im}\eta)$ 非零。所有第一方向及真实的两 Cartan 相对框都已保留。判据 (AR4) 要求 (AS1) 的总和；(AS4) 没有排除这些真正非零的行在 $\mathbf F_p$ 中相消。

[BHKO，引理 3.11 与 3.13、命题 5.12](https://arxiv.org/pdf/2408.13932)。

**状态：本节各显示恒等与局部/行/图非零只按各自范围使用；原双角总周期的独立非零仍未证明。**

## 36. 原双角总和的节点环面与有限端点乘积

取 (AR1–5) 的 $l=q_1,r=q_2,M=3n$，先固定充分大的 $p$，再取 $l,r$ 如 (AS1–4)。两素均为 $-1\bmod Mp$。在 $M$ 主同余层上保留从 $x_0$ 出发、减范数模 $M$ 为 $+1,-1$ 的两部分。顶点为 $\Gamma\backslash(\mathcal O_B/M)^\times$ 中这两个纤维；$\Gamma=\mu_6\sqcup\mu_6j$ 由左作用。一个顶点选代表 $g_v$ 后，由 $D=\operatorname{im}\eta\subset\mathbf F_r^2$ 给出的 $r$ 出边到 $\bar\eta g_v$ 的类，其中 $N\eta=r$。每个 $D$ 共十二个右生成元，给同一终点；不可把十二个生成元的选择误作十二条边。反边在未重选框的终点由 $\bar\eta$ 给出，双步返回 $r g_v=-g_v\bmod M$，即原顶点。重选代表 $ug_v$ 时所有半边同步变换 $D\mapsto uD$。这是未合并平行边的真 $r$-Brandt 图 $\mathscr G$。$M>2$，实际顶点的标记稳定子平凡（$\Gamma$ 的缩约单射），每顶有 $r+1$ 条可区分的半边。把忘去主级后的原测试向量拉回，仍记 $F$。

固定每条无向边的方向为负范数顶 $v$ 到正顶 $w$，置 $h(v,w)=F(w)-F(v)\bmod p$，反向取负。BHKO 命题 5.12 在此曲线的正根数上给 $F(v)=0$ 对所有这些负顶成立。即使不用该条，任一顶从顶向外的流量也是真 $T_rF-(r+1)F=0\bmod p$。故 $h\in H_1(\mathscr G,\mathbf F_p)$。该类有整提升 $\widetilde h\in H_1(\mathscr G,\mathbf Z)$，因为图的 $H_0$ 无挠。$\widetilde h$ 在每条边即使增加整 $p$ 倍，也不影响下面的剩余离散对数。选减范数为一的真标记 $g$ 且 $F(g)\ne0\bmod p$，如 (AS3) 前部所证；到它的边给 $h(e)\ne0$。

在 $k=\mathbf F_{r^2}$ 上把每个顶换作一条 $\mathbf P^1$、每个其上的 $\mathbf F_r$ 半边点与反边半点粘合为一节点，记所得分裂节点曲线为 $X_0$。对任一逐分量次数零线丛，归一化上各条直线的限制可平凡化；节点处的过渡量模顶点标量就是 $H^1(\mathscr G,k^\times)$。因此 $\operatorname{Pic}^0(X_0)(k)=H^1(\mathscr G,k^\times)$，整图循环的特征由有向边过渡量乘其流量次幂得到。这里直接用其构造，不需要把切换判别式 $3r$ 的特征零新形式与原 $E$ 先作识别。

令原第二个不可分裂 Cartan 在 $k$ 上的两个特征点为 $\tau^+,\tau^-$，方向按物理坐标 $z/\bar z$ 的零、极排列，两者互为 $r$ 次 Frobenius 共轭。对每个 $l$ 处原出线 $C$，选 $N\beta=l,\ \operatorname{im}\beta=C$，$v=v(C)=[\bar\beta]$。为使所有 $C$ 在同一顶的局部框相同，从十二个右生成元中选 $\bar\beta\equiv g_v\bmod M$ 的唯一者。置
$$
 t_C^\pm=\beta^{-1}\tau^\pm\in\mathbf P^1(k)\setminus\mathbf P^1(\mathbf F_r),
 \quad Z=\sum_C [L_1(C)]\,([t_C^+]-[t_C^-])_{v(C)} .
 \tag{AT1}
$$
$[L_1(C)]$ 是任意整提升，处处在光滑轨，每分量次数零。若重选 $g_v'=ug_v$，代表改为 $\beta\bar u$，局部特征点及半边同随 $u$ 变换；故保全真实相对框。(AT1) 的 $p$ 商与提升无关。于每个负顶取
$$
 u_v(X)=\prod_{C:v(C)=v}\left(\frac{X-t_C^+}{X-t_C^-}\right)^{[L_1(C)]},
 \qquad u_w=1\quad(w\text{ 正}).
 \tag{AT2}
$$
在 $\infty$ 的比值取一。$u_v$ 是 (AT1) 在该分量的精确主除子的函数。取由目标平凡化框在来源框的坐标为节点过渡量的约定，于负向正的节点 $e=(v,w,D)$ 它为 $u_v(D)$：$\mathcal O(Z)$ 的来源框是 $1/u_v$，目标框是一。故用这个约定有 $\widetilde h([Z])=\prod_e u_v(D)^{\widetilde h(e)}$。用相反过渡约定同时将特征取逆。

把物理 $L_2$ 延展到 $k^\times$，杀 $\mathbf F_r^\times$。各 $(D-t_C^+)/(D-t_C^-)$ 与 $z(\beta D)/\overline{z(\beta D)}$ 都是几何次数一的有理函数、有相同零极，因此仅差一个常数。在 $\mathbf F_r$ 半边处其值均属范数一群。前者的 $L_2$ 值就是 $2L_2(\beta D)$ 加仅依 $C$ 的常数。每顶 $h$ 总和零使这样所有常数整齐消去。又 $\beta$ 置换 $r+1$ 出线，$\sum_D L_2(\beta D)=0$。由 (AS1) 的两步真实次序得
$$
 L_2(\widetilde h([Z]))=
 \sum_e h(e)L_2(u_v(D))=2\sum_{C,D}L_1(C)L_2(\beta D)
                                      F(\bar\eta\bar\beta x_0)=2K_B .
 \tag{AT3}
$$
中间 $D$ 是 $\beta$ 后第二因子的线，原出发第二线是 $\beta D$。这里每个 $l$ 线一次、每个 $r$ 线一次；若在两处都用生成元写，应同时除 $12^2$。

对 $p\gg_M1$、$l\gg_{M,p}1$，至少一个 $C$ 有 $L_1(C)\ne0$。在其负顶，任意两不同 $C,C'$ 的 $(t_C^+,t_C^-)$ 无共同点，对 $r$ 充分大成立。确实先在特征零看两个特征线，重合迫 $\beta'\beta^{-1}\in K^\times\sqcup K^\times j$；范数一、可能的分母仅是惰性 $l$，所以 $\beta'\beta^{-1}\in\Gamma$。同时 $\bar\beta'\equiv\bar\beta\equiv g_v\bmod M$ 及 $l\nmid M$ 迫 $\beta'=\beta$。约化只删有限多个 $r$。因而 (AT2) 的 Kummer 覆盖几何连通，支点至多 $2(l+1)$；如在 (AS2) 的覆盖上作所有常数扭，对每个 $a\in\mathbf F_p$ 有
$$
 \#\{D\in\mathbf P^1(\mathbf F_r):L_2(u_v(D))=a\}
         =(r+1)/p+O(l\sqrt r).
 \tag{AT4}
$$
于是 $r$ 充分大时原同一个 $v$ 的节点取遍 $p$ 个数值。如果 $[Z]\in p\,\operatorname{Pic}^0(X_0)(k)$，全部边的 $L_2$ 胶合量应是顶点余边界。对固定 $v$，这种余边界取值至多正顶个数，仅依 $M$。取 $p$ 大于该数便矛盾。甚至存在两个同起讫的真实平行边，其双边整循环的特征已在 $Z$ 上测出非零。

把相同 $(v,w)$ 的所有半边合成端点乘积
$$
 W_{vw}=\prod_{D:\,v\to w}u_v(D),\quad
 2K_B=\sum_{v-,w+}F(w)L_2(W_{vw}),\qquad
 \prod_w W_{vw}=(-1)^{\sum_{C:v(C)=v}[L_1(C)]}.
 \tag{AT5}
$$
最后一式由 $\prod_{D\in\mathbf P^1(\mathbf F_r)}(D-t)/(D-\bar t)=(t^r-t)/(\bar t^r-\bar t)=-1$。所以每行原始对数总和恰零。具体计算 $W_{vw}$ 可置 $P_{vw}(X)=\prod_{D:\,v\to w,\ D\ne\infty}(X-D)\in\mathbf F_r[X]$，按 $C$ 将 $P_{vw}(t_C^+)/P_{vw}(t_C^-)$ 乘起即可。所需端点乘积数至多为此固定主级顶点数的平方。已证 $h\bmod p$ 与 $[Z]\bmod p$ 各自非零。平行双边上 $h$ 的两个值相同，(AT4) 的双边检测没有排除 (AT5) 的固定 $F$ 列投影为零。

[BHKO 修订本，命题 5.12 与印页 21 式 (3.7)](https://arxiv.org/pdf/2408.13932)。

**状态：本节各显示恒等与局部/行/图非零只按各自范围使用；原双角总周期的独立非零仍未证明。**

## 37. 两个原Cartan的整群环卷积与列乘积精度

在 (AR1–5) 的固定物理曲线上写 $\ell_1=l,\ell_2=r,\ c=lr$。取惰性研究 $p$ 如 (AK)，$b_i=v_p(\ell_i+1)$，$1\le b\le\min(b_1,b_2)$，并取 $\ell_i\equiv-1\bmod 3n$。$T_i=\mathbf F_{\ell_i^2}^\times/\mathbf F_{\ell_i}^\times$ 的典范 $p$ 幂商 $H_i$ 为阶 $p^{b_i}$ 的循环群。选生成元 $\gamma_i$，令 $[C]$ 是实际线 $C$ 在该商内的乘性标，$[C]=\gamma_i^{d_i(C)}$；$d_i(C)\in\mathbf Z/p^{b_i}$。$H=H_1\times H_2$。群环中的 $\#$ 同时取逆两个群标，固定所有系数。

原 $G=D\log V_f$ 定义在 $K$。记 $\Phi=K_p$，$\mathcal A=\mathcal O_\Phi$。删固定整模型的有限例外。$G$ 的极点在原非零 $f$ 标记，所有 $U\in C+D$ 的阶除 $c$，这种标记与极点的阶互素，约化为不同点：好约化椭圆曲线上素于 $p$ 的挠在非分歧域的约化单射。故 $(AF)$ 的 $S(C,D)=\sum_{U\in C+D}G(U)$ 是非分歧整数。$\mathrm{Fr}_{p^2}=[-p]$ 在这两个真有理直线上分别是可逆有理标量，置换全和；因此 $S(C,D)\in\mathcal A$。令 $\mathcal A'$ 为 $\mathcal A$ 的有限整数扩环，包含固定的代数周期比因子；估价统一以 $v_p(p)=1$ 归一。BHKO 定理 1.11 对固定原 $\psi$ 给该因子为 $p$ 单位。在 $\mathcal A'[H]$ 置
$$
 \Theta_B=\tfrac13\sum_{C,D}F_\psi(x(C,D))[C][D],\qquad
 \Theta_G=\sum_{C,D}S(C,D)[C][D],\qquad
 u_c=\frac{2\sqrt3\,\Pi^2}{36c f^2\Omega_\psi}\in(\mathcal A')^\times .
 \tag{AU1}
$$
$1/3$ 是实际环类商的单位轨度。两项各自的任一边缘在特征零均为零。对 $\Theta_B$ 用 $T_{\ell_i}F_\psi=0$。对 $\Theta_G$，所有 $\ell_i+1$ 条线相交的原点多算 $\ell_i$ 次；完整 $[\ell_i]$ 分配给 $\ell_i\varepsilon(\ell_i)^{-1}G([\ell_i]P)$，而 $\varepsilon(\ell_i)=-1$ 且另一条线被 $[\ell_i]$ 置换。这两个贡献逐边缘相消。

有整群环的精确恒等
$$
                 \Theta_B\Theta_B^\#=u_c\,\Theta_G\Theta_G^\#.
 \tag{AU2}
$$
逐个取 $H$ 的特征 $\chi=\chi_1\chi_2$。任一分量平凡时，两边由上一段都零。两边均非平凡时，每个 $\chi_i$ 的群阶即使小于 $p^{b_i}$，其射线导子在 $\ell_i$ 仍恰有一次，且都杀有理标量、$\mu_6$ 与 $\delta$。故在原复嵌入，(AQ2) 的 CRT 六单位计算及 (AR3) 的相同原 toric 测试向量对这对特征仍然完整适用：第一式给两个 $P_{\chi^{\pm1}}$ 的乘积为 $36(f c)^2 L(1,\psi\chi)L(1,\psi\chi^{-1})/\Pi^2$，第二式给两个 $Q_{\chi^{\pm1}}$ 的乘积为 $2c\sqrt3 L(1,\psi\chi)L(1,\psi\chi^{-1})/\Omega_\psi$。所取研究位的代数系数化后即为 (AU2) 的 $\chi$ 特化。若在任一原 Cartan 改用其乘法原点，额外群标与其 $\#$ 相消。有限阿贝尔群的特征在特征零上分离群代数，整群环嵌入其中，因此 (AU2) 本身不需除 $|H|$。

在 $\mathcal A'[H]$ 中置 $X=\gamma_1-1,\ Y=\gamma_2-1$。每个分布的双边缘为零，故其在 $X=0$ 或 $Y=0$ 的像均零。对群环先模 $p^b$ 再加 $X^3=Y^3=0$，所得恰为
$$
   (\mathcal A'/p^b)[X,Y]/(X^3,Y^3).
$$
事实上 $(1+X)^{p^{b_1}}-1$ 的线性和二次系数均被 $p^b$ 整除，因为 $p>3$；第二个关系同理。各单项式 $X^iY^j,\ 0\le i,j\le2$ 仍是自由基，未按整个总次数二截断。$X,Y$ 在 $\#$ 下分别变为 $-X+X^2,-Y+Y^2$，夹在矩形窗内的 $XY$ 之系数不变。因此取 (AU2) 的 $X^2Y^2$ 系数准确得到
$$
 (K_{B,b}/3)^2=u_c K_{G,b}^2\bmod p^b,\quad
 K_{B,b}=\sum_{C,D}d_1(C)d_2(D)F_\psi(x(C,D)),\quad
 K_{G,b}=\sum_{C,D}d_1(C)d_2(D)S(C,D).
 \tag{AU3}
$$
三个系数都只按上述模取。原 (AK1–3) 给坏时 $K_{G,b}=0\bmod p^b$；与其原本原两标的形式相较，$C+D$ 多出的两边界乘 $\sum_D d_2(D)$ 或 $\sum_C d_1(C)$，两者均为零模 $p^b$。$K_{B,b}$ 的任一整提升均为有理整数。因此
$$
 \Sha(E/\mathbf Q)[p^\infty]\text{ 无限}
          \quad\Longrightarrow\quad K_{B,b}=0\bmod p^{\lceil b/2\rceil}.
 \tag{AU4}
$$
特别任取 $d\ge1$ 与 $\ell_i\equiv-1\bmod 3n p^{2d}$，原固定向量的这个两变量整数须被 $p^d$ 整除。平方模 $p^b$ 本身给 (AU4) 所示精度。

(AT1–5) 亦保这一整精度：将 $Z$ 的系数改为原 $d_1(C)\bmod p^b$ 的整提升，把 $\mathbf F_{r^2}^\times$ 上的第二 $p$ 对数取为 $d_2$ 后再模 $p^b$。$r+1=0\bmod p^b$ 使 $h=F(w)-F(v)$ 在 $\mathbf Z/p^b$ 上仍为图循环，$H_0$ 无挠给整循环提升；原除子、十二个右生成元、$\beta$ 后实际第二条出线 $\beta D$ 均无改动。由完全相同的归一化过渡量，
$$
 2K_{B,b}=\sum_{v-,w+} F(w)\,d_2(W_{vw}^{(b)})\bmod p^b .
 \tag{AU5}
$$
$W_{vw}^{(b)}$ 使用 (AT2) 的真实 $d_1$ 指数。两边缘总乘积仍是符号。因而 (AU4) 检验的是原 $F$ 选定的完整列投影。已证的单行占比和 $\operatorname{Pic}^0(X_0)(k)$ 中 $Z$ 的非 $p$ 可除性尚未给出这个列投影在上述精度下的非零。

[Burungale–He–Kobayashi–Ota，修订本 §3.2、印页 21 式 (3.7)、定理 1.11](https://arxiv.org/pdf/2408.13932)。[Cai–Shu–Tian，定理 1.8、1.10](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)。
