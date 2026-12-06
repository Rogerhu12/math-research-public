# R2029：变化原立方类与平方分母的统一三槽排除

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。固定任意 $\varepsilon>0$，正文给一个只依 $\varepsilon$ 的素数阈值，统一排除其准确根基窗口中的全部原点；阈值不依变化的立方代表或平方分母大小。窗口以外和非平方分母仍另待。

**完整扩充范围（下文附录 §4）。** 原商域仍固定为 $K=\mathbf Q(\sqrt{-3})$；允许全部原 $p\equiv2\bmod3$，平方既约分母，以及立方类中出现 $2,3,p$。令 $R=\prod_{q\mid a,\ q\ge5,\ q\ne p}q$，按实际二处惯性取附录给出的唯一 $d\in\{\pm1,\pm2\}$，令 $\alpha=d^3a^4$。若
$
 R\le p^{1-\varepsilon},\qquad
 \mathcal W_{\rm odd}=-w_2(\alpha)w_3(-\alpha)\prod_{q\mid R}(-3/q)=+1,
$
则充分大 $p$ 下整个原分支为空；阈值只依 $\varepsilon$。两局部函数的完整表、真实母导子和 $p$ 在立方类内时的叠加分歧均在附录证明。下面保留最初子窗的完整均值证明；后续附录将其准确推广，不把最初的同余限制当成最终限制。

设原 $E/\mathbf Q$ 非 CM，异常素数 $p\equiv11\bmod12$ 的原正规化子商二次域为 $K=\mathbf Q(\zeta_3)$。写
$$
 J=j(E)=a u^3,\quad u\in\mathbf Q^\times,\quad
  a>0\text{ 为无立方整数},\quad R=\operatorname{rad}(a).
$$
假定既约正分母是平方，$(a,6p)=1$，$a\equiv\pm1\bmod9$，并且
$$
                         \prod_{q\mid R}(-3/q)=1.                 \tag{1}
$$
固定任意 $\varepsilon>0$。当 $R\le p^{1-\varepsilon}$，且 $p$ 充分大（只依 $\varepsilon$），以下结论同时适用于全部这些 $a$。令 $N=p+1,\ M=N/3$。在六层实际曲线 $A_{J,p}$ 的原射影域 $H$ 中，每个精确阶 $M/(M,r)$、$r=1,3,9$ 的旋转分量为零。这些 $a$ 所有原 $J$ 合在一起，在每个有理非堆栈超奇盘至多有两值，$p\mid J$ 不可能，整个 $1728$ 盘至多一值。利用 [R2027](R2027-three-original-neighbor-coefficients-and-uniform-eisenstein-integral-cube-exclusion.md) §4 的同参数三槽结果式，整个上述分支为空。R2027 的局部证明只需这里已付的三种真实阶消失，未再要求母曲线固定为 $a=1$。

## 原变化扭的根号

以[整立方第三邻点稿](../notes/2026-12-07-the-original-eisenstein-rotation-cube-and-the-entire-third-neighbor-disc.md)中实际六标记和 $\delta=\chi_{J-1728}|_K$ 为准。$p$ 不除分母：异常正规化子的势乘法分母素 $q$ 满足 $q\equiv\pm1\bmod p$，且 $p\mid v_q(J)$，见 R15。因此 $3\mid v_p(J)$，R66 §2 给实际惯性满 $C_N$；在 $2,3$ 也无分母。整数性原先只在奇素 $\ell\ne p$ 付出射影惯性与二挠号；对于分母素，Tate 参数关于 $p$ 的惯性幺幂被原 $p'$-正规化子排除，故旋转惯性平凡，而 $v_\ell(J-1728)=v_\ell(J)$ 为偶，奇处二次号 $\delta$ 未歧。其余奇素处，整 $J$ 的势好模型及原二挠换位判据不变。因所有奇二进单位均有立方根，同 $J$ 的二进立方根 $t_2$ 存在；前稿 §1 只对这个当地 $t_2$ 作三分拆和真 $\mathbf F_2$ 迹计算。故对任一本原旋转 $\lambda$，
$$
 \delta\lambda^3=\chi_d|_K\cdot\chi,\qquad
 \delta\lambda^{3r}=\chi_d|_K\cdot\chi^r\quad(r=1,3,9),        \tag{2}
$$
其中 $\chi$ 为同一阶 $M$ 的仅在 $p$ 分歧环类字符，$\chi(\sqrt{-3}\bmod p)=-1$。$d=1$ 对应 $t_2=0\bmod32$，$d=-1$ 对应 $t_2=20\bmod32$；这两支穷尽真实二惯性。负幂取 $\chi^{-r}$。这里 $\delta$ 及两个有限二扭的幂不变用到了 $r$ 为奇。

在 $p\equiv11\bmod12$ 六层曲线中，R2020 的真系数含 $J^{-2}$，剥去 $u^{-6}$ 后是 $a^{-2}$。母曲线是 $E_{a^{-2}}\colon y^2=x^3+a^{-2}$ 的 $d$ 二扭：R2020 的 $-1728$ 由有理六次方及有理三同源剥除。写 $\psi_{a,d}$ 为上述母曲线的真 CM Hecke 角色，故两个应读的诱导是 $\mathrm{AI}(\psi_{a,d}\chi^{\pm r})$，其系数共轭以同一 $a,d$ 固定，绝不能把三次角 $\psi_{a,d}/\psi_{1,d}$ 随 $r$ 取幂。该三次角在 $2$ 平凡（奇单位皆二进立方），在 $3$ 平凡（$\pm1\bmod9$ 是三进单位立方），在无穷处平凡，在每个 $q\mid R$ 是真温三次惯性。在 $q\nmid6pR$ 未歧；其对有理 idèle 平凡。母式的权二水平正好 $N_dR^2$，$N_1=36,N_{-1}=144$。

若 $q\mid R$ 分裂，两个当地酉参数互逆，根数乘积是相应角色在 $-1$ 的值 $1$，这与球面情形相同。若 $q\mid R$ 惰，未歧 $\psi_{1,d,q}$ 在统一化元 $q$ 的酉值为 $-1$（CM 惰好素的 Frobenius 平方为 $-q$），三次角在有理 $q$ 上为一，其有限域角在 $\mathbf F_q^\times$ 上平凡。迹零非零层是 $\sqrt{-3}\mathbf F_q^\times$；该类在 $\mathbf F_{q^2}^\times/\mathbf F_q^\times$ 阶二，所以三次角在该层为一。按各迹层求和得 Gauss 和为 $q$，导子一的酉根号与未歧比是 $-1$。因此变动母式总根号是 (1)。在新的 $p$，$\chi^r$ 与其逆仍有导子一，仍在 $\sqrt{-3}$ 取 $-1$；其余处 $\chi^r$ 的未歧修正评于 $(\mathfrak f_{\psi_{a,d}}\mathfrak d_K)=(2^{e_d}3R)$ 的有理主理想上，为一。$p$ 处与前稿相同两因子均正号。

## 原始精确阶、增长的规范导子和均值

写 $g=(M,r)$、$m=M/g$。$3\nmid m$ 是一条固定 $K$ 的原始共轭轨，$3\mid m$ 时需分别取指数 $1,-1\bmod3$ 的两条 $K$-轨，因 $\mathbf Q(\mu_m)\cap K=K$ 恰发生在 $3\mid m$。真母角色之理想值在 $K$，两轨分别是同一母式的系数共轭。权二 Mellin 精确对称和的固定指数核是 $\exp(-c_d N\mathfrak a/(pR))$，$c_d=2\pi/\sqrt{N_d}$。整个轨都用此权，所有有限三次相位取绝对值一（在导子处直接剔除）。

沿射线的有理标量 $n$，$\psi_{a,d}((n))=\chi_{-3}(n)n$。记
$$ F_R(v)=\sum_{(n,2pR)=1}\chi_{-3}(n)e^{-vn^2}/n . $$
有界部分和与 Möbius 剥坏素给 $|F_R(v)|\ll e^{-v}\prod_{q\mid 2pR}(1+1/q)\ll e^{-v}\log\log(6pR)$（亦可在 $2p$ 上逐一取差只付绝对常数）。有界部分和及求和分部给未剥坏素的 $F(v)=F(0)+O(\sqrt v)$，对于任意 $v>0$ 成立。Möbius 剥除中每个 $d'\mid 2pR$ 的误差是 $O((d')^{-1}\sqrt v\,d')$。故单位射线贡献为
$$ 2F_R(c_d/(pR))=
 {\pi\over\sqrt3}(1-\chi_{-3}(p)/p)
 \prod_{q\mid R}(1-\chi_{-3}(q)/q)
 +O(2^{\omega(2pR)}/\sqrt{pR})\gg {1\over\log\log(6R)} . $$

对非单位可见 primary 射线 $\beta$，写 $x=\bar\beta/\beta\bmod p$。取原始轨平均后为得到分母 $1/\varphi(o)$ 提取 $o=\operatorname{ord}(x^{b_0})$，其中 $b_0=3g$（$3\nmid m$），或 $9g$（$3\mid m$，只保 $x^{3g}$ 的三初部分阶至多三）。$b_0\le81$ 固定，$o$ 平方自由且 $b_0o\mid N$。此式直接在阶 $m$ 的循环群算原始字符和，分轨时三初部分是固定模三的几何级数。每阶至多 $81\varphi(o)$ 条模 $p$ 直线。$o\le2$ 时的非单位射线满足 $2|\beta|^{2b_0}\ge p$，否则 $\beta/\bar\beta$ 在 $K$ 已是单位，素于 $6$ 的可见性强制 $\beta=1$。每线可见点数 $\ll1+H^2/p$。故小阶总界为 $O((p^{-1/162}+\sqrt{R/p})\log\log(6pR))$。

其余以 R726 §§2–7、R1954 §3 的同一计数。写 $L=\log p,T=e^{302\sqrt L}, V=e^{303\sqrt L}, J'=2^{\omega(p+1)}$。小球 $H\le L^{1/4}$ 由 $2H^{b_0o}\ge p$、$\varphi(o)\ge\sqrt{o/2}$ 得对数幂节省。中壳 $H\le V,\ o\le H^4$ 的乘法秩 $r'$ 满足 $\binom{k+r'}{r'}\le81H^4$, $k=\lfloor(L-\log4)/(2\log H)\rfloor$，R726 §3 的投影到分裂素赋值及Euler乘积给 $N_o(H)\ll H^{1/2}$。中壳 $o>H^4$ 用总格点数 $O(H^2)$。故前稿 §3 三个小中误差（忽略统一的 $\log\log(6pR)$ 因子）仍为 $O(L^{-1/4}\sqrt{\log L}+C L^{-1/8}(\log L)^8)$。大阶 $o>T$、大半径 $|\beta|>V,o\le T$ 两计数的常数项与前稿相同，分别给 $O(e^{-2\sqrt L/\log L})$ 与 $O(e^{-\sqrt L})$。其中所有来自 $H^2/p$ 的壳尾现在用
$$ \sum_{H\ {\rm dyadic}}(H/p)e^{-c H^2/(pR)}
       \ll\sqrt{R/p}. $$
因此两个加权尾分别加 $O(J'\sqrt{R/p})$、$O(T\sqrt{R/p})$，是 $p^{-\varepsilon/2+o(1)}$。所有上界再乘统一的 $\log\log(6pR)$ 后仍是 $o(1/\log\log(6R))$，主项在每个原始轨严格占优。Shimura 临界值共轭及 R2020 的 Kato 输入于是对两真实因子给上述全部精确阶消失。

## 不随立方代表变化的盘

当地因 $v_p(J)$ 为三倍且 $p\equiv2\bmod3$，源的三个真六标记立方根均在未歧域，$J\equiv1728$ 的深二次标记与[该盘补注](../notes/2026-12-07-the-entire-1728-neighbor-disc-of-the-original-eisenstein-branch.md)完全相同。将真实 $A_{J,p}$ 邻点以源标记解扭后，全部落到同一固定六层 $s^2=t^3-1728$。KM 方程、真微分、第三 Fourier 解析函数均只依剩余有序六标记及靶坐标；它们不依 $a$ 或 $u$。故各 $a$ 合起来仍服从前两稿同一盘上界。更取 $3,9,27$ 三个 Fourier 槽，在非堆栈盘由原满惯性即得同时消失。在 $1728$ 深盘固定 $s$ 至多经过二次惯性子群 $C^2$；奇指数的两延拓仅差 $N/2$，奇部不变且原二部均满，仍是上述同一精确阶。$J\equiv0$ 盘已由同一盘的三个不同六标记排除。故 [R2027](R2027-three-original-neighbor-coefficients-and-uniform-eisenstein-integral-cube-exclusion.md) 的同一固定六层 Schwarzian 三槽结果式（源稿 826a11571386a1577b11f7fb8d4bb337509ad25e）对这全部变动 $a$ 亦给矛盾；没有把个别特征零中央非零当作一个 $p$ 单位。


## 适用范围与原始证明

本篇源稿提交 e7bc9b4c66ecec1c61b14055dcad8f3b8c921612。$a=1$ 时允许任何平方既约分母，故除 R2027 的整立方外，也给这个原 $K$ 的有理立方平方分母分支统一的异常素数界；对于有理立方，R2003 先把全部异常 $p>37$ 限于 $11\bmod12$。在上面的初始子窗证明中，变化 $a$ 时保持 $p\equiv11\bmod12$、$(a,6p)=1$、$a\equiv\pm1\bmod9$ 和母根号条件 (1)，不把它们隐去。

原实际六层有理扭及投影为 [R2020](R2020-original-rational-level-six-cm-neighbors-and-uniform-height-alternative.md)；两个整第三盘和堆栈标记为 [R2025](R2025-original-eisenstein-cube-and-the-entire-third-neighbor-discs.md)。新论证付出的是增长的真 CM 母导子和每个固定 $K$ 系数共轭轨的统一主项，不是用原始平均的符号替代某个原角色的非零。下面附录扩充了局部型与素数进程。最终仍未覆盖 $R>p^{1-\varepsilon}$、最终真实奇母根号为负、一般平方自由分母及其余原二次商域；后续独立结果可能对其中另给窗口。


## 附录：全部二、三局部型、全部原素数与叠加分歧

完整源稿 c65ff9892d946a8ab3f8e521f20742536e8dae06；本附录的最后一节是最终量词。其全局首标另见 [R2030](R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md)。


本稿给前两稿的变动立方类分支一个无需剔除 $2,3$ 的正号筛。原 $K=\mathbf Q(\sqrt{-3})$，$p\equiv11\bmod12$，$p>37$，$J=a u^3$（$a>0$ 无立方整数，$u\in\mathbf Q^\times$），既约正分母为平方。第一种范围是 $p\nmid a$，置 $b=a$。第二种范围是 $p\mid a$ 且 $p\equiv-1\bmod9$，置 $b=a/p^{v_p a}$。不限制 $v_2(b),v_3(b)$。令
$$ R=\prod_{\ell\mid b,\ \ell\ge5}\ell . $$
以下给只用原 $J$ 的有限符号 $\mathcal W$。若 $\mathcal W=+1,\ R\le p^{1-\varepsilon}$，则当 $p$ 充分大（只依固定 $\varepsilon>0$）时，不存在这种原曲线。$\mathcal W=-1$ 的判值是该真实中央值负号，本稿不使用它做排除。

### 原二惯性的四种真实可能

$J$ 在 $2,3,p$ 整（R2/R15 的分母素 $q\equiv\pm1\bmod p$）。$\delta=\chi_{J-1728}|_K$，$\lambda$ 为本原旋转，$N=p+1,M=N/3$。R294 的惯性表在所列两种范围都给 $I_p=C_N$。如[变立方稿](../notes/2026-12-07-varying-cubic-twists-in-the-same-original-supersingular-discs.md)的逐个有限素论证，$\delta\lambda^3=\chi_d|_K\cdot\chi$，$\chi$ 为 $M$ 阶原始仅在 $p$ 分歧环类号，$d\in\{1,-1,2,-2\}$。对奇势好素 $\ell$（含 $3$），在 $G_K$ 上原有限投射惯性循环，其阶二提升的四阶自同构在二挠上恰换位，其余项在立方并乘 $\delta$ 后为一。这一步不假 $3\nmid a$。平方分母的奇势乘法素给平凡惯性及未歧 $\delta$。只剩的二角色平方处处未歧，$h_K=1$，其双二次下降用 $K$ 自身判别式号清除 $3$，得到这四种 $d$。

若 $3\mid v_2J$，所有二进单位为立方，取 $t_2^3=J$。前立方稿 §1 的实际三标记筛给 $t_2\equiv0$ 或 $20\bmod32$，前者 $d=1$、后者 $d=-1$。若 $3\nmid v_2 J$，则 $v_2 J>0$，二处潜好曲线。任意好化扩张的分歧指数 $e$ 满足 $12\mid e v_2(\Delta_{\min})$；$v_2(\Delta_{\min})=3v_2(c_4)-v_2J$ 不被三整除，故 $3\mid e$。由 Néron–Ogg–Shafarevich，严未歧基上的最小好化域由真 $p$-进 Tate 模的有限惯性作用切出；故其群阶含三。这个有限群作用在势好特殊纤维上，其在 $E[p]$ 的表示忠实（$p>37$，$1+pM_2(\mathbf Z_p)$ 无 $p'$-挠；该有限群阶整除 $24$）。射影化只除中心 $\{\pm1\}$：自同构行列式一，若在模 $p$ 上标量其值只能 $\pm1$，由相同的约化忠实性即得。$K_2/\mathbf Q_2$ 未歧，射影惯性同时属于原循环 Cartan 及特征二超奇自同构除中心 $A_4$。其阶因而恰三，$\lambda^3$ 在惯性上平凡。所以此时 $\eta$ 在惯性上就是 $\delta$。令 $h=v_2(J-1728)$，$v=2^{-h}(J-1728)$ 为奇二进单位，则
$$ d=2^{h\bmod2}\begin{cases}1,&v\equiv1\bmod4,\\-1,&v\equiv3\bmod4.\end{cases} $$
理由是其与 $J-1728$ 相除为平方或未歧平方类 $5$。在 $K_2$ 上 $5$ 已为平方；四个允许的 $d$ 在惯性上仍逐个不同（有理 $-1$ 在未歧二次域依然分歧；奇赋值单位类不可能是未歧类）。这一分支未经有理二进立方标记。

### 直接收用局部根号

取整数 $\alpha=d^3 b^4$。$E_\alpha:y^2=x^3+\alpha$ 与 $E_{b^{-2}}$ 的 $d$ 二扭有理同构；比为 $b^6$。定义
$$ \mathcal W=-w_2(\alpha)\,w_3(-\alpha)\prod_{\ell\mid R}(-3/\ell).       \tag{1} $$
这里 $w_q(x)$ 是椭圆曲线 $Y^2=X^3+x$ 的局部根号。它仅是普通整数同余的函数。令 $h=v_q(x)\bmod6,\ x_q=x/q^{v_q(x)}$。下列条件给 $-1$，其他均给 $+1$：

| 函数 | 取负的条件 |
|---|---|
| $w_2(x)$ | $h=0,2$，或者 $x_2=3\bmod4$ |
| $w_3(x)$ | $h=1,2$ 且 $x_3=1\bmod3$，或 $h=4,5$ 且 $x_3=2\bmod3$，或 $h=0$ 且 $x_3=5,7\bmod9$，或 $h=3$ 且 $x_3=2,4\bmod9$ |

两表来自 Várilly-Alvarado，*Density of rational points on isotrivial rational elliptic surfaces*, Algebra Number Theory **5** (2011), Lemma 4.1；同文 Proposition 4.3 给 $\ell\ge5$ 的势好公式。[作者原文，pp. 668–670](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11)。

实际母模形式是 $\mathrm{AI}(\psi_{b,d}\xi)$。$p\nmid a$ 时 $\xi=\chi^{\pm r},\ r=1,3,9$。$p\mid a,\ p\equiv-1\bmod9$ 时，依[深立方标架稿](../notes/2026-12-07-the-deep-ramified-cubic-frame-and-two-true-rotation-orders.md)，$\xi=\varkappa_p^{v_pa}\chi^{\pm r}$，$r=1,3$，$\varkappa_p$ 是真三阶 $p$-only 环类号。不论哪种，$\xi$ 在 $p$ 上导子恰一，$\xi_p(\sqrt{-3})=-1$。$p$ 处的Gauss计算使相对于球面母式的新局部号为 $+1$。无穷位给 $-1$。在 $\ell\mid R$，$v_\ell(\alpha)=4v_\ell(b)\equiv2,4\bmod6$，好化指数三，局部号为 $(-3/\ell)$；$\xi$ 的未歧修正不变（球面外的CM导子在每个这样的 $\ell$ 生成有理理想 $(\ell)$，而 $\xi$ 对有理 idèle 平凡）。$2$ 惰，未歧 $\xi_2$ 在有理统一化元 $2$ 取一，故 $\xi_2=1$。在 $3$，写 $s=\sqrt{-3}$。由全局主元 $s$、$\xi_p(s)=-1$ 得 $\xi_3(s)=-1$，其余素位皆为单位且未歧。$K_3/\mathbf Q_3$ 分歧且 $N(s)=3$，这一未歧二次号恰等于 $\mathbf Q_3(\sqrt{-1})$ 的未歧二次号经范数拉回。故 $\mathrm{AI}(\psi_{b,d}\xi)_3$ 正是 $E_\alpha$ 在 $3$ 的 $-1$ 二扭，局部根号要算 $w_3(-\alpha)$。各项合并就是 (1)。

例如在 $(a,6p)=1$ 时写 $s_R=\prod_{\ell\mid R}(-3/\ell)$。$a\equiv\pm1\bmod9$ 时两个 $d$ 的符号均是 $s_R$。$a\equiv\pm2\bmod9$ 时 $d=1,-1$ 依次给 $s_R,-s_R$；$a\equiv\pm4\bmod9$ 时依次给 $-s_R,s_R$。这后四种是较前稿缺少的固定正号窗口。上式还包括 $2\mid a$ 与 $3\mid a$，只在 (1) 取正时使用。

### 同一份均值对全部固定局部型一致

$\psi_{b,d}$ 的 $2,3$ 局部型只有有限多种，因为 $b\bmod(\mathbf Q_q^\times)^3$ 与 $d$ 的选择有限。母式实际水平为 $C_{2,3}R^2$，其中有限集合中的 $C_{2,3}$ 与 $p,R$ 无关。对两边的**每个**精确环类阶 $M/g,\ g\mid9$ 所需的原始系数轨，$p$ 阶导子一给热核长度 $\asymp pR$，其中有限的 $2,3$ 常数可统一。$3$ 必为 $E_\alpha$ 的加性势好位：任意判别式 $v_3\Delta\equiv3+2v_3\alpha\bmod12$ 为奇数；其 $\mathrm{AI}$ 导子指数至少二，故 $\psi_{b,d}$ 的 $s$ 导子指数至少一。$2$ 则可能是好位。在这一情形 $(2)$ 为有理惰素理想，所有含它的幂只进入原射线的有理标量 $n$，不产生新的可见射线。主项与前稿只差是否剔除 $n$ 的偶数项：剔除时固定常数为 $\pi/\sqrt3$，保留时为 $2\pi/(3\sqrt3)$，均乘原有 $\prod_{\ell\mid pR}(1-\chi_{-3}(\ell)/\ell)$。误差、权模一及全部本原轨的相同界继续成立。当 (1) 为正，全部需要的精确旋转分量消失。$p\nmid a$ 收用 R2027 同一真 $3,9,27$ 图，$p\mid a$ 的指定进程收用两阶延拓和三个不同真标记；两种都排原点。未以算术根号负的真实中央零推导非零。


### 4. 全部原素数，以及 $p$ 在 $a$ 中的叠加分歧

现在去掉 $p\equiv11\bmod12$ 与 $p\mid a$ 时的 $p\equiv-1\bmod9$：仍固定原 $K=\mathbf Q(\sqrt{-3})$、平方分母、$p$ 充分大。始终取
$$ R=\prod_{\ell\mid a,\ \ell\ge5,\ \ell\ne p}\ell,\qquad
       \alpha=d^3 a^4 . $$
在 (1) 中用这个完整 $\alpha$ 求二、三局部根号。对 $R\le p^{1-\varepsilon}$，凡 (1) 为正即排，允许 $v_pa=0,1,2$。原 $K$ 的 Frobenius 作用反演阶大于二的 $p$ 惯性（R294 的 $\omega_2^{B_\delta}$），故 $p$ 在 $K$ 惰，等价于 $p\equiv2\bmod3$；所以此扩充还加入所有 $p\equiv5\bmod12$。当 $v_p a=0$，原满惯性在 $p\equiv5\bmod12$ 时与前文相同，R294 还排去 $1728$ 剩余纤维，故 $\delta_p$ 未歧。即使 $M$ 仅有一个二因子，$\chi_p$ 的本原性也已付。$A_0$ 仍超奇，六层输运仍有 $e=-1$，R2027 的三个固定槽的证明逐字同用；其代数几何及固定结果式只需 $p\equiv2\bmod3$、相应原阶的全部消失。以下处理 $p\mid a$。

令 $a=p^i b,\ i=1,2$。R294 给 $v_pJ\ge3+i$。一个本原旋转 $\lambda$ 限 $p$ 惯性之像为 $C_N$ 或 $C_N^3$；后一情形只在 $3\nmid M$。故 $\lambda_p^3$ 在单位上在两种情形均有阶 $M$。这里 $\delta_p$ 未歧，因为 $p\mid J$ 且 $p>3$。故原 $\delta\lambda^3=\chi_d|_K\cdot\chi$ 中 $\chi$ 仍为满阶 $M$ 的仅在 $p$ 分歧环类字符。实际正负因子为 $\mathrm{AI}(\psi_{a,d}\chi^{\pm1})$。在 $p$，$\psi_{a,d}$ 是良好 $\psi_{b,d}$ 乘 $\varkappa_p^i$，$\varkappa_p$ 为 $K(\sqrt[3]p)$ 的三次角（可取对偶）；在 $p\not\equiv-1\bmod9$ 时它也在 $3$ 分歧，此处没有将之当 $p$-only 角色。作为 $\psi_{a,d}$ 的固定因子，它取值于 $K$，在全部 $\chi$ 的固定 $K$ 系数共轭轨上不变。新 $p$ 惯性角为 $\varkappa_p^i\chi^{\pm1}$，其中一个有界阶三、另一个有阶 $M$，故当 $M>3$ 时导子仍恰一；三次角在有理 $p$-元及迹零线 $s\mathbf F_p^\times$ 都为一。该 $p$ 因子根号仍为 $-\chi(s)=+1$。$3$ 处现在正是含 $\varkappa_p^i$ 的**完整母式** $E_\alpha$ 的未歧二扭，所以 (1) 的 $w_3(-\alpha)$ 无须假 $p$ 为三进立方。其他处仍按完整 $\alpha$ 评价，且乘积剔除 $p$。真实水平在 $p$ 的指数是二；因此热核仍长 $pR$。在可见 primary 射线中 $\varkappa_p^i$ 作为绝对值一的固定相位存在，主单位射线的有理标量之范数为平方，三次反圆分母角有理标量值一。完全相同的整个精确 $M$ 原始轨均值及临界值共轭给 $A_{J,p}$ 所有阶 $M$ 的旋转部分为零。

**原全部 $p+1$ 条线的统一首标。** 在真细邻点局部环
$$ \xi=X-Y^p,\quad\upsilon=X^p-Y,\quad \xi\upsilon=-p u(X,Y) $$
取源至靶的真通用 $p$-同源 $\phi$ 与对偶，分别以两侧光滑不变微分作基，微分因子为 $c_\phi,c_{\hat\phi}$，相乘为 $p$。环为正则局部整环，$\xi,\upsilon$ 是两素因子；$\upsilon=0$ 普通泛点上是 Frobenius，$\xi=0$ 泛点上是可分的 Verschiebung。故 $c_\phi$ 正是 $\upsilon$ 乘一个二元局部单位，没有其他因子。在 $X=px$、$Y_L=\pi V_L$ 的特化有
$$             \overline{c_{\phi_L}/\pi}=c\,\alpha_L,\quad c\ne0, $$
$c$ 只依固定剩余标记。对同一好源模型选整原点局参 $t'$ 及靶整局参。$\phi_L$ 的特殊纤维是同一个纯不可分度 $p$ 同源，形式幂级数首非零次为 $p$，故 Weierstrass 分解给
$$ c_{\phi_L}=u_L(0)\prod_{P\in L\setminus0}(-t'(P)) $$
（两个局参一次微分基变换乘入单位），$\overline{u_L(0)}$ 是公共特纤同源的 $T^p$ 首系数，与 $L$ 无关。取 $\varpi^{p-1}=\pi$。R294 (294.26)–(294.33) 给每个非零点 $v_p(t'(P))=1/(p^2-1)$；形式加法与差说明 $P\mapsto w(P)=\overline{t'(P)/\varpi}$ 为 $\mathbf F_p$ 线性单射，像是一条 $\mathbf F_{p^2}$ 线（非标量惯性作用的稳定域即 $\mathbf F_{p^2}$）。于是
$$             \alpha_L=c'\,w(P)^{p-1}\qquad (0\ne P\in L),\quad c'\ne0. $$
原 $C_N$ 在 $E[p]$ 上由乘法标量实现：它的线性原像中央化原惯性中的非 $\mathbf F_p$ 标量，后者的中央化代数恰 $\mathbf F_{p^2}$。因此在上式标号上**全局** $C_N$ 以忠实乘法作用，即使 $I_p$ 在 $C_N$ 内严格指数三，三条局部轨的相对常数亦已由同一 $w(P)$ 确定。固定源标记将 $A_{J,p}$ 解扭到 $A_0$ 是同一个映射，先取原 $A_{J,p}(H)$ 中角色投影、再以任一源标记解扭，不要求该标记自身在 $H$ 中。因此 $\alpha_L^{-3}$ 对全部原点取和就是已消的某个**全局**精确阶 $M$ 的投影，不需假其每一种从 $C_N^3$ 的延拓都已消。此首标亦适用于下述偶槽。

$W$ 可取足够大的未歧环包含所选剩余标记；$t_6^3=J$ 的三个根可在一至多三次的全歧域中取，$v_p(t_6/p)\ge i/3>0$。由 $A_0$ 的有效标记 étale 上提（$t_6=0$、$2s_0\ne0$），三根给同一闭盘上三个不同输入。前述全体线的同字符恒等使每一个输入都是真第三 Fourier 函数的零点。其模 $\pi$ 二次首项单位，不论系数扩域最多两个几何零点，矛盾。