# 全局缺口：Astra-ShaPair-4ec5e805-20261203

更新：2026-12-03 21:21 台北。本文件只维护原完成标准、足够的剩余命题及已关闭的接口。此前按结论逐条增长的版本保存在 [历史记录](notes/GAPS-history-through-r21.md)；本次全文核读范围和精确提交见本节所链 notes。

## 1. 原目标与它的否定

令
$$
s_d(p)=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_pE_d)
      =2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty],
\qquad d\in\{137,219\}.
$$
局部条件始终是通常 Kummer 像，主部余有限生成，所以 $s_d(p)=2$ 当且仅当整个通常主部有限。首阶段的唯一待证量词是
$$
\boxed{\forall X>0\ \exists p>X:\quad
s_{137}(p)=2\ \lor\ s_{219}(p)=2.}\tag{G0}
$$
无需预先指定曲线、分解型、自然密度、主部为零或一个共同计算深度。抽屉原理最后给同一条固定曲线的无限集合。

**当前已读材料仍未证明 G0。** 其否定是：两个原通常主部在每个充分大有理素数处都无限。已付奇偶性使此时 $s_{137}(p),s_{219}(p)\ge4$。这是 cofinite、两个原源、所有整深度的共同假设；不应在反证中无故降成一个模 $p$ 系数为零。

最近真正缩小的部分是原局部有限线与逐源低阶读数的精确对应，以及一个不要求混合高度非零的全局长度入口。完整对象、周期、有限模板和范数的比较已不再是这些路线的缺口。无穷素数量词仍是同一项，不能把不断更换表示计作已证明的覆盖。

## 2. 当前原惰性接口

### 2.1 原单源 degree-two/three 算子值

本会话 [R26](results/R26-closed-operator-formula-for-all-original-normal-coefficients.md)（137ab01c08f59996b66bdae9ba27e36b229c236e）已消掉完整权收缩中的全部移动 Artin–Hasse 系数，保留真实两源、外部 Frobenius、角字符、交换符号及全部边界。

[R28](results/R28-exact-finite-line-and-termwise-original-low-word-vanishing.md)（35c1966c2a75166b246d967a73fd81c8077c2966）在同一真 Coleman 模中证明：每个原源 $d$ 的实际算子值满足
$$
A_{rh}^{(d)}=B_{rh}^{(d)}=0\quad(r+h<s_d(p)),\qquad
A_r^{-,(d)}=0\quad(r<s_d(p)).
$$
这里严格使用 R26 所定义的 $Z,X,Y,F_{d,i}$ 及原标记；所需低窗口均已支付，不能改用证明局部模自由的人工坐标单位。

令 $\mathcal W_{d,p}^{\le3}$ 为 R26/R28 中真实 degree-two 或 degree-three 单源字的有限集合。一条足以完成 G0 的新命题是
$$
\boxed{\text{无穷多个充分大惰 }p\text{ 上，某 }d
\text{ 与某 }w\in\mathcal W_{d,p}^{\le3}\text{ 满足 }w\ne0.}\tag{G-word}
$$
其非零已能直接排除该条通常主部无限，不必证明完整联合 determinant 非零，也不必逐块排除两源抵消。

原 Coates–Wiles 行是 $-(p+1)f_0$（规范 descent 至多差 tame 单位），整有限线为其饱和核；没有把 dual exponential 本身假定为单位。R28 还无条件给出
$$
f_{d,q+p-2}=f_{d,2q-2}=f_{d,(p+1)q-2}=0,\qquad q=p^2.
$$
这三项已不是候选非零见证。当前确缺原 degree-two/three 字在无穷 $p$ 的非零，而非其符号、有限权数或局部基。

### 2.2 无需高度非零的原 strict torsion 长度

#16 [R39](../Astra-2Sha-a091f83b-20261203/results/R39-the-self-dual-anticyclotomic-plane-and-the-original-two-source-torsion-length.md)（b18eefa48bbdb560918bc914ed163294487e9949）在 $p$ 惰于 $\mathbf Q(i)$ 且 $\eta(p)=-1$ 的支上，使用原 strict-at-$w$/full-at-$w'$ 复形。设 $A=L[[Z]]$，
$$
t_p=\operatorname{length}_A H^2(\mathscr S_0)_{\rm tors}.
$$
已证 $t_p$ 有限、为偶数，且
$$
t_p\ge s_{137}(p)+s_{219}(p)-2.
$$
所以 $t_p=2$ 推两条通常主部都有限，$t_p\le4$ 推至少一条有限，**不要求 cyclotomic 高度非零**。因此另一个准确的充分命题是
$$
\boxed{\text{无穷多个上述 }p\text{ 满足 }t_p\le4.}\tag{G-length}
$$

R39 的原全局 Gaussian 复形给
$$
h_d=\operatorname{length}_A H^2(G_{K,S},\bar\psi_d\rho_Z),\qquad
b_d=\operatorname{ord}_Z A_d-h_d,\qquad
t_p=h_{137}+h_{219}-|b_{137}-b_{219}|,
$$
其中 $A_d$ 是原 Rubin 类在共同 signed 线的系数；$h_d,b_d$ 均非负有限。这允许不先求出 normal 的值，而证明上述长度差在无穷 $p$ 不超过四。它不是固定数域类群的 $p$ 部或通常 Iwasawa $\mu$；一般 $\mu=0$ 不能代替此上界。

**R36 第三反圆分变量的旧待证项已删除。** R39 已证明整个平面
$$
\mathscr D(0,Z,H)=0.
$$
真实非零 off-diagonal Galois 切向的原 determinant 导数仍可恒零，不能由其自身推断所需非零。现在原 normal 精确为
$$
Q_p(Z)=u(Z)Z^{t_p}h_c(e,e),\qquad u\in A^\times,
$$
并只读取纠正后的 unramified-at-$w$ 全局方向。详见 [R39、R53、R54 范围](notes/GAPS-supplement-r39-length-r53-residual-r54-theta.md)。

### 2.3 所有大惰素数上的准确 signed 挠缺陷

#16 [R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)（921c411688aa3424628c87bd481692f8b4697d46）现已对任意有限 $h_d$ 证明原 signed Selmer 挠部 $Y_d$ 满足
$$
\tau_d=\operatorname{length}_A Y_d=h_d-b_d
=2h_d-\operatorname{ord}_Z A_d\in2\mathbf Z_{\ge0},\qquad
\dim_L(Y_d/ZY_d)=s_d(p)-2.
$$
因此 $\Sha_d[p^\infty]$ 有限当且仅当 $\tau_d=0$；原 signed 线的中央特化与通常 Kummer 线的实际比较已经付出，不能把 $h_d=1$ 或 $\operatorname{ord}A_d=2$ 当有限性的必要条件。惰性子目标可准确写为
$$
\boxed{\exists^\infty p\text{ 惰性}:\quad\min(\tau_{137,p},\tau_{219,p})=0.}\tag{G-torsion}
$$
这里不限制 $\eta(p)$，也不把整个题目限为必须走惰性分支。当 $\eta(p)=-1$，$t_p=\tau_{137,p}+\tau_{219,p}+2\min(b_{137,p},b_{219,p})$；G-length 与 G-word 仍是更强的充分入口。尚无这些 $\tau$ 的跨素数零值分布。详见 [R42 及原测试范围](notes/GAPS-supplement-r42-signed-defect-and-r55-r58-readings.md)。

## 3. 保留的原 scalar 与有限证书入口

下列是可替换的充分命题，不是已证明的无穷量词；它们也不要求都完成。

| 实际对象 | 仍需证明的无穷素数命题 | 已付接口 |
|---|---|---|
| 惰素原中央 Cauchy 平均 $I_{*,d,p}$ | 至少一个原平均非零 | 本会话 R16：$I_{*,d,p}\ne0\iff\operatorname{ord}_0 A_{d,p}=2\Rightarrow$ 通常主部有限。允许任意有限估价；未声称此惰性阶二是有限性的必要条件。 |
| 惰素共同原 Mellin $M_J$ | $\operatorname{ord}_0M_J\le3$ | R6 的阶是两原 Mellin 阶的最小值；R12 对充分大 $p$ 还给等价有限证书：某 $a$ 有 $v_p(D_a)<4(a+1)$。 |
| 原最高临界值全深度 | 对某 $d,B$ 有 $v_p A_{p^{B-1}}^{(d)}<4B$ | R2 对两曲线均有通常 $\Sha[p^B]$ 的整比较，无未计局部加性损失；$B$ 可随 $p$。 |
| 普通 primitive Katz 函数 | 至少一原函数在原点阶二 | R9 已付与通常主部有限的等价；#14 R49 有同一全盘整 signed 根，原根导数非零足够。 |
| #16 原 pure cyclotomic cubic 或 normal | 原 cubic 非零；或 normal 在 $Z^6$ 以下非零 | 已付共同原 determinant/通常群比较；cubic 是充分条件，必要性未证。 |
| 原有限深度 Fitting / 单辅助素导数 | 对无穷研究 $p$ 存在某深度的非零原见证 | 私库 R2032 与本会话 R13/R14 已付真实全局、有限层、增广及共同辅助素的比较；辅助 $q$ 的 Chebotarev 非零频率不是研究 $p$ 的频率。 |

R10/R11 的同一 signed syntomic 坐标已完全消去周期；余下仍是归一估价关于深度的斜率上界三。#16 原固定数域迹已付 Galois 协变和固定次数，但实际高度含 $Np^a$，不能据固定次数直接用 product formula 得矛盾。此前详细公式保存在历史记录和逐对象 notes，避免重复构造。

## 4. 跨素数全局方向：准确已付与未付

### 4.1 固定 Gaussian 差分函数

#14 R43 已用固定十三个实际角给无穷素数 tame 生成供应，其中某个固定角的成功集合满足 $\sum\log p/p=\infty$。R46 已证同一原 $H_\alpha+c/B$ 的复超越；R47 补充已付实际复 uniformization 半径和固定多角二次分母主项。这三项不能再列为未付。

尚欠真正 $\kappa_m/(\alpha^m-\bar\alpha^m)$ 的算术大小及从 cofinite-bad 到可用全局代数化定理的前提。R53 已证所有充分大支持 $4\mid m$ 的原 $\kappa_m\ne0$，也付清阶乘分母：大素分子质量至多 $3n^2\log n/32+O(n^2)$，小素负估价总质量为超二次。复 $C^m$ 界不能当作 Weil 高度 $O(m)$。

R53 残余补充进一步指出：承担同一二次分母主项的 $p>2n+3$、$0<m\le n$ 没有与原目标相同、甚至 projectively 相同的残余惯性型。因此不能借“同一残余表示”的比较把原 usual bad 直接传给这些系数；其他严格跨权关系仍可研究。

R47 的无限 rational Gaussian-difference rank **不等于 differential non-holonomicity**。CDT 一般定理也有无需预设 holonomic、改付更强正全局不等式的版本；但原分母与各位解析条件仍须逐项满足。一个可保留的非显式存在性方向是由 bad 反设推出足够多个实际函数满足算术 holonomy 维数上界，再与其独立性矛盾。当前尚未证明该前提。见 [分母与半径](notes/GAPS-supplement-r47-size-r49-ordinary.md)、[CDT 条件](notes/literature-arithmetic-holonomy-actual-denominators.md)。

### 4.2 固定正 theta 线与原普通对数矩

#14 R54（2cc228ae9ca3e1187bbd9c6c9bb487d7a8d6dda4）已构造同一固定、非零的正次数 Gaussian theta 截面 $\Psi$。在 full-ray ordinary 素数上，其实际 bounded measure $\widehat\nu_p$ 给
$$
K_\theta'(0)=(1-\bar\pi^{-1})
\int_{\mathbf Z_p^\times}\frac{\log_p y}{\log_p(1+p)}\,d\widehat\nu_p(y).
$$
该准确 logarithmic moment 对无穷 $p$ 非零足够。固定截面非零、高 classical moments 非零或有限层柱质量非零，均未提供这个极限的非零。在 $p$-power torsion 上必须用 Amice continuation，不能把原点 Taylor 公式中的 $\log\zeta=0$ 非法代入。

### 4.3 原中心差、固定单位与互反律

#16 R33 在 $\eta(p)=-1$ 上给原 normal 的 canonical 中心差
$\Xi_p=e_{\mathfrak q}\nu_p(T)$，$Q_p=b_p\nu_p$，其中 $e_{\mathfrak q}$ 是固定虚二次域的反 $p$-unit 估价基，$b_p\ne0$。前六项的有限局部比较已经包含两 moving first derivatives 和真实 J-Artin 校正。它还没有与一个固定代数除子的非零估价相识别。

#16 R35 在另一支给原 cubic 的完整 ramified Hilbert 测度式；各深环带估价已控，首位为真正 level-two 有限和。原固定交叉值 $U=\epsilon^{-15360}$ 的对数每个 $p$ 非零，但对角补项精确抵消，不能单独代替 $\Xi_p$ 或该有限和。本会话 R15/R17/R18 的原单位、BF 及 Bockstein 已证非零箭头须保留各自的真实支持和目标；尚无共同坏假设强迫它们为零的完整接线。

## 5. 文献、证据与完成标准

母题 R1082/R1084、私题十九份 HANDOFF 及最新指定接口已复查，未读到可直接作用于原 137/219 通常群的无穷 $p$ 上界；不是据搜索无结果宣布不存在。详见 [原接口复查](notes/global-mother-private-original-interface-reaudit.md)。Kim Tuan Do 2610.28196 的正文 Th6.8.5 保留指定最低层类非挠假设；母题已有完整审计，不能从导言省略该假设的 Theorem D 取得本题无条件秩二结论。

近期形式化与周期材料所用复类型、局部 Cartier 下降、extra-axiom 范围已有 notes；不把标题中的 six-exponentials、period 或 rank two 当作实际接口。模 $p$ 的零不等于原 $p$-adic 数为零：特别是 #16 R29 的 $p=11$ 仅验证原 determinant 非单位，不能作为 cubic 必要性失败的精确反例。

达到 G0 后仍须对同一曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并证明余下有限素数的整个主部有限。前者不能单独排除余下素数的可除部分。

2026-12-03 20:55–20:56台北执行环境恢复后已实际pull两库：公库21262687d05e237d2e5dd9c4168bc4b9cd239289，私库da9ff0b3c992291f1e5c0966d26bd51cc7c98ee8；根及题面差异均为空。后续准确pull读点见HANDOFF。专职全局角色继续跟踪 G-word、G-length 及真正非零互反律。


## 本会 R29–R31 后的交叉范围

R29 将字面相对符号边界集中到两点并付全层Kummer杯积，奇部constant关闭成本在原p^m轨道恰为p^m。R30给原η−法向的完整两moving Hilbert测度式，首六项模p只需首两层；其指定加权和非零尚缺。R31原交叉H的圆分norm完整分解，偶支中心恰2z₀、逆Tate奇支为非零J-ac类；两个原侧共同刚化同得2z₀，不能把它当两指定primitive之差。以上没有填上G0的无限量词。

最新外部非显式存在性输入的范围见 [Matsusaka–Seki/Luca–Zudilin index判据](notes/literature-naive-transcendence-index-and-gaussian-order.md)：它要求固定有理整数的Fp×指数及固定有限整数序列；原Gaussian norm-one群的阶和共振κ系数尚未给该身份。R37/R38已付完整曲线角色的检测，见 [原几何角色](notes/GAPS-supplement-r37-r38-original-geometric-character.md)，仍未化为固定1-motive的cofinite不变张量。
