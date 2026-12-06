# R2029：变化原立方类与平方分母的统一三槽排除

**状态：已证明。** Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。固定任意 $\varepsilon>0$，正文给一个只依 $\varepsilon$ 的素数阈值，统一排除其准确根基窗口中的全部原点；阈值不依变化的立方代表或平方分母大小。窗口以外和非平方分母仍另待。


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

本篇源稿提交 e7bc9b4c66ecec1c61b14055dcad8f3b8c921612。$a=1$ 时允许任何平方既约分母，故除 R2027 的整立方外，也给这个原 $K$ 的有理立方平方分母分支统一的异常素数界；对于有理立方，R2003 先把全部异常 $p>37$ 限于 $11\bmod12$。变化 $a$ 时正文仍保持 $p\equiv11\bmod12$、$(a,6p)=1$、$a\equiv\pm1\bmod9$ 和母根号条件 (1)，不把它们隐去。

原实际六层有理扭及投影为 [R2020](R2020-original-rational-level-six-cm-neighbors-and-uniform-height-alternative.md)；两个整第三盘和堆栈标记为 [R2025](R2025-original-eisenstein-cube-and-the-entire-third-neighbor-discs.md)。新论证付出的是增长的真 CM 母导子和每个固定 $K$ 系数共轭轨的统一主项，不是用原始平均的符号替代某个原角色的非零。$R>p^{1-\varepsilon}$、不同局部母根号、一般平方自由分母及其余原二次商域仍未由本条覆盖。
