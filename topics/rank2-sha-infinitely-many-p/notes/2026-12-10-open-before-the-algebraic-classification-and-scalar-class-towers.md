# 原曲线通常主部的无穷素数问题

## 完成目标与当前状态

进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）。须证明一条固定的有理秩至少二曲线，对无穷多个不同研究素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族中每次至少一条通过也足够。**主目标未完成。**

目前固定的主曲线是 $E_{225}:y^2=x^3+225$，有理秩和解析秩均为二；另有已付完整比较的固定两曲线 $E_{37}:y^2=x^3+37$、$E_{81289}:y^2=x^3+81289$，二者各有两个独立有理点。有限个通常主部的结论、非平变域分量或相同函数的非中央值不替代完成目标。

截至本次重排的旧问题页完整保存在 [原页归档](notes/2026-12-10-open-before-original-finite-layer-and-cubic-field.md)。其中保留原 Euler 核、Heegner 塔、全旧标和以前尝试的逐字记录；沿其链接读取更早结论。另读 [GAPS](GAPS.md)、[HANDOFF](HANDOFF.md) 和 [结果索引](results.md)。下面只列现在可以推进的原命题和已经支付的输入。

## 最新的原曲线输入：R1582–R1584

- [R1582](results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) 证明两固定曲线的第二野层在正号时一致非零。故原平 tame 的首活动深度在 split 时至多二，在惯性时至多三（该第二层负号）。设 $r_q=q-\chi_K(q)$。对 $6\mid g\mid r_q$，任意固定 $b<1/3$、$g\le q^b$，每个精确阶 $r_q/g$ 的 tame 轨中，split 有中心非零，惯性有一阶导非零。移动分裂素理想消掉了真实导数权的全部短除数对数。第一野层正号则容许任意固定 $b'<2/3$。非平角色不替代平凡槽。
- 原 $J_m(L)$ 保全部真分母。惯性时原单位类在两种符号交替的同一局部直线上，允许的非平 tame 一阶导非零给真正比值的中心阶 $\le0$。合普通比较与首圈度界，$g_q=(L,r_q)$，任意 $\epsilon>0$，**每个尺寸**的支撑满足 $q\ll_\epsilon g_q^{3+\epsilon}$，原全尺寸上容量 $C_{\rm sup}^S(L)\ll_\epsilon L^{4+\epsilon}$。尚需独立于 native 计数的严格上界：若仅有限多个普通素数的整个通常主部有限，则 Fan–Pollack 序列迫 $\limsup\log(1+C(L))\log\log L/\log L\ge0.6736\log2$。当 $r_q\mid L$ 时无非平 tame 角可选，不能沿用外素排除。
- [R1583](results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md) 给 $p$-only Robert 元的反圆周首除式及全两变量整生成，令 $d=v_p(\bar\pi^{p-1}-1)-1$，其首导在 $[p],[v_0]$ 两列的 Smith 因子皆为 $p^d$。与原逆椭圆单位 $\eta_K$ 的杯才到 $\mathrm{Bar}T$；两行能否控制整个严格群的对偶仍待证。不同权的 Bockstein 非零不解决这个问题。
- [R1584](results/R1584-the-physical-child-masses-and-their-actual-rank-defects.md) 用原测度每筒全支撑，证明任一固定前缀内的非恒子质量父盘数在全层趋无穷，给共同代数子式的全层秩亏和、同时前缀 Heisenberg 块及保留平方分母的原正尾子式。尚缺随前缀变化的足够活跃比例或同一子式的严格高度界。

## R1579–R1581 的输入

- 对任意固定充分大惰性 $p$，R1581 的同轨代数截面与辅助普通素数切向量证明 $\{F_p(\xi X-1):\xi\in\mu_{p^\infty}\}$ 在 $\mathbf C_p(X,\log X)$ 上代数独立。每一盘上的限制非零，但积分零并不意味着限制零。**待证**：对首个活跃父盘即停止的有限截断，给出总活跃电流下界，或直接从原 Hankel 测试除掉比例损失。不能在一个父盘内只保留某个非零后代而丢掉其余有支撑的盘。
- [R1580](results/R1580-short-projective-interpolants-of-the-physical-faces-and-their-actual-global-moments.md) 已给 $B(1)=1$ 的短面插值及所有阶矩同余。双素、密集素群的中心代表把首导高度压至主项 $\log N$，尚缺严格节省；不可忽略换代表引起的 $N$ 倍项。
- [R1579](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md) 已算出原模单位商与 $T_7$ 作用、匹配 Eisenstein 的两向整体扩张、648 点圆分范数的精确 Stickelberger 倍率及固定 $K_3$ 特殊化。该范数杀掉原逆椭圆角色。原严格群 $X$ 除一维严格 MW 线才是 $V_p\Sha$，原 cup 本原只给一行。须界整个 $X$ 的维数。

## 既有全尺寸比较与同一几何类

真实参考仍为 $R_*=a_{22500}/a_{22500}(0)$；原 $F'_p(0)$、非平三次槽、degree-$27$ isogeny 及整个 usual 主部均保留。

- [R1575](results/R1575-the-asymptotic-capacity-of-the-original-hankel-numerator-ideals.md) 的首层活跃 native 极限为 $\tau=1+v_pL$。一般首活动 $h$、$d=p^{h-1}$、$s$ 个活跃父盘给 $(d\tau+v_p(d!))/s$。[R1578](results/R1578-the-tree-capacity-and-the-first-active-layers-of-the-physical-hankel-measure.md) 的不等深树界保留真实电流；[R1581](results/R1581-the-first-wild-layer-at-prescribed-inert-angles-and-the-original-hankel-ideals.md) 给第三层以后正号一致非零。
- **原全部有限层与联合矩近似已统一。** R1576 的未旋转 norm $N^2$ shell 角共用最小分母，$\log D_N\ll N^2P_N\sqrt{\log\log N/\log N}$；原 $CV/VV$ 角幂比同时逼各位真正 $h_n(C)/h_n(V)$，但 entrywise reference 分子还须支付。R1578 的单一有限环面商 $G_N=A_0/B_0$ 保全部 mixed signed 面，$B_0(1)=\pm\prod(p+1)$；去全部 even principal 因子后，bounded $h$ 的系数高度为 $O_h(\log N)$。每个原 odd face 精确，所有 logarithmic moments 同时模 $p^{h_p-c_p}$，$c_p=\sum_{q\ne p}v_p(q+1)$，无随阶数损失。真实 near-simple-pole、全分母和高阶维数仍未消去。复中央 Euler germ 的二阶、primitive 能量或非平值不推出原 $F'_p(0)\ne0$。
- **原同系数 cup 已回到真正 Kato 符号。** [R1577](results/R1577-the-marked-prime-unit-obstruction-and-the-opposite-selmer-group.md) 的 inverse Robert unit 在 $31,67$ 为单位；[R1579](results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md) 对同一固定 $\Xi$ 在 $31$ 的两 ordinary regulator 都证单位，并给辅助层反 Brauer 行整满。它们的系数与原障碍不同。原 $\mathrm{Bar}T_n$ 的 $[v_0]\cup\eta_n$ 现在精确等于全 Tate 塔 Steinberg 符号、亦等于同 Weil 组件两组 CM 标记对同一 Kato Siegel-unit 类的差；新增 $7,13$ 检测先 Cor 回 $K$，未假设扩域 Pic 注入。仍须由这个原 cup 的整关系取得 usual Selmer 秩上界；完整对偶的分离行数本身依未知维数。
[R1571](results/R1571-fixed-multiplicative-eichler-coefficients-and-the-original-global-dwork-class.md) 的固定全 Euler 校正、proper CM 投影与饱和 Kummer 块仍可用。原 $\log_p(u_{n,c})$ 尚未成为可直接套固定代数连接定理的同一个代数形式芽。

以下保留各入口的原定义和此前已关闭的替代步骤。

## 一、固定惯性曲线：保原数据的矩阵

对充分大惯性 $p$，真实原端点满足
$$
 \Sha(E_{225}/\mathbf Q)[p^\infty]\text{有限}
 \quad\Longleftrightarrow\quad N_p(0)\ne0
 \quad\Longleftrightarrow\quad F_p'(0)\ne0 .
$$
这里正的有限赋值也足够，不要求单位。R1561 已给全部原有限图、奇导字符、整插值和完整 Rubin 理想
$$
               (\mathscr L_{225})=(Y^2\Delta_p^2),\qquad \mu_{\Delta_p}=0 .
$$
$\Delta_p(0)$ 与 $N_p(0)$ 相差已知单位和固定非零标尺。负整数的原 $N_p(-d)$ 是同一个 $\Delta_p$ 在非平主字符点的值；这些值非零仍允许 $\Delta_p(0)=0$。

### 全部偶球上的原整数矩

[R1568](results/R1568-integral-moments-on-all-signed-spheres-of-the-original-definite-table.md) 已把原 definite 表的判据延伸到每个惯性 $p>5$。令 $h_{p,m}(k)$ 为半径 $2m$ 的实际 tame 六单位除后行，以反射中心取对称整数代表，$k\bmod p^{2m-1}$。有 $h(k)=h(-k)$、总质量零，且
$
 a_{p,m}=(-1)^{m-1}p^{1-m}\sum_{k>0}k^2h_{p,m}(k)\in\mathbf Z,
 \qquad a_{p,m}\equiv [S]\Theta_p(S)\pmod{p^m}.
$
全部旧局部因素的非零标尺只影响值，不影响增广阶。因此整 usual 主部无限，当且仅当每一层原二次矩均被 $p^{2m-1}$ 整除；任何一层失败即给有限。Actions 已精确列出 $17,29,41$ 的整个首球，首矩模这些素数分别是 $7,2,15$，故三者的通常主部均有限；没有据此宣称群为零。

还有保单个原 $F$ 的 mixed $C,B$ 行 $b_{p,h}(j)$：在保留素数处，
$
 -(p+1)F'_p(0)\equiv
       p^{1-h}\sum_{j\bmod p^{2h-1}}j\,b_{p,h}(j)\pmod{p^h}.
$
这些系数来自同一固定旧整矩阵群，每项是 $p+1$ 个固定代数数之和，其所有复嵌入的界为 $O(p)$，与深度无关。原 quaternion 图的完整相位也已确定为 $(-1)^h\rho((Q/p^h)^{-1}\bmod180)$；没有剩余的逐图未知标量。

真整数行满足 $|h_{p,m}(k)|\le(p+1)/3<p/2$，故 $\Theta_p\bmod p$ 通过逐系数的平衡整提升唯一恢复整个 $\Theta_p$。这比一般 CRT 重构多一个真实限制。下一位矩的变化由首、尾 wild digit 的实际相关给出，并须保留前层 carry。Cornut–Vatsal 在真 norm 纤维上的应用还给任意生成元下 $\Theta_p\bmod p$ 非有理；非有理性仍允许 $S^2$ 因子。

**现在的直接待证命题。** 对无穷多个惯性 $p$，至少一个深度的上述真实整数矩不满足增强整除。固定旧向量、全相位及全部层已统一，不能用任意有界字母序列代替，也不能从非周期、非有理或单条 graph 非零推出这个命题。

### 固定 CM 分量与完整 Eichler 约束

[R1570](results/R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md) 已把任意 principal 角色的全部有限行降到 level $3\cdot180^2$ 的同一固定 CM 整格。精确非本原项为 $M_L^f=E_L^f-V_pE_{L-1}^{\operatorname{Tr}f}$；所有奇数 $L$ 的 $E_L^f$ 为零。分裂球完整相位给旧 unary 表示 $W$，每个旧坐标都精确由同一 $W(b)^{-1}$ 作用于两槽得到。用真实算术参考 $R_0=a_{5625}/a_{5625}(0)$，完整 $7,13,19$ 核纤维校准将 27 个候选收为唯一 $E_9$：
$
 (\mathcal V_p^0)_c(q)=
 -\frac{24D_0(p+1)}{p\delta}F'_p(0)
 \sum_{n\equiv c^2\ (180)}a_n(E_9)q^n .
$
每个有限偶行也有同一 Fourier 形状。这里固定的是 CM 形式，前面的原标量仍随 $p$。

必须保留 $K(\sqrt[3]5)$ 的非平三次角色：degree-$27$ 的有理 isogeny 将 $\operatorname{Res}_{\mathbf Q(\sqrt[3]5)/\mathbf Q}E_9$ 与 $E_9\times E_{225}\times E_{5625}$ 的整个通常 $p>3$ 主部逐项对应。$E_9(\mathbf Q)$ 的点被该非平投影杀掉，原两独立点在三嵌入的线性 logarithm 行共线，不能由辅助秩一曲线的点直接推出原标量非零。完整谱还须区别 $B$ 与 $R_0$：$F=UF_0$、$U(0)=1$，R1568 的全卷积已纠正为保留 $UU^\iota$；原一导和有限素数证书不变。

[R1571](results/R1571-fixed-multiplicative-eichler-coefficients-and-the-original-global-dwork-class.md) 保原 $C,B$ 整表，定义固定的范数一代数乘积
$
 u_{n,c}=\prod_{N\alpha+N\beta=n,\ \alpha\beta\ne0}
 (\alpha\beta/\overline{\alpha\beta})^{w_c(\alpha,\beta)},\quad
 I_{p,c}=\sum_{n\ge1}\log_p(u_{n,c})q^n/n .
$
原主部无限**等价**
$
 I_{p,c}(q)-p^{-2}I_{p,c/p}(q^{p^2})\in\mathcal O_{K,p}[[q]]
$
对全部旧 $c$ 成立。这已保留真正的 $p^2$ 去非本原项。等价地，原整条 logarithmic theta 的 Eichler 原函数统一在 $p^{-1}$ 整格；原一导非零时，$q^{p^{2h}}$ 的实际系数给趋向 $-\infty$ 的精确赋值。固定 $L=K(E_1[180])$ 的一组全局正常基在所有 $p$ 上以全部 completions 使用，满足 $\phi^2e_c=e_{pc}$；因此也得到一个真正的 Dieudonné–Dwork 指数整性判据，数域和基不随研究素数改变。

已完成的[原乘积支撑证明](notes/2026-12-10-positive-density-split-valuations-and-saturated-kummer-blocks-in-the-fixed-multiplicative-eichler-coefficients.md) 由真 $89$ 非零推出固定 split ray 上 $v_\lambda(u_{A N\lambda+B,c})=d\ne0$，且此前全部系数的同一赋值为零。原乘积在前 $X$ 项的秩至少 $\gg X/\log X$，并在每个指定 $p^k$ 进度的真 primitive quotients 上给饱和 Kummer 子式。坏 $p$ 将这些真扩张在 $p$ 处全分裂；全局独立本身不排除这个局部条件。

**现在继续的入口。** 证明上述固定乘积的真正 Dwork 缺陷在无穷多个惯性 $p$ 非零，或把单一 CM 标量接入有非消失上界的算术互反律。系数含 $\log_p(u_{n,c})$，不能仅由固定数域和正常基把它们当成一个代数系数形式芽而直接套代数化定理。

### 已有同一有理矩阵和有效非零窗

在 $E_1:y^2=x^3+1$ 上保留固定两截面
$$
 C(z)=-27P(w^6)(\sigma/w)^{90}/64,\qquad
 B(z)=(\sigma/w)^{90},\qquad w=x^{-1/2},\quad dz=dx/(2y).
$$
定义原有理数 $R_n=C^{(n)}(0)/B^{(n)}(0)$。在每个允许的惯性素数处，$r=p+1$、$g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$ 满足
$$
                    R_{ri}=F_p(g^{ri}-1).
$$
原 $89$ 主部已证为零；设 $c=v_{89}(F'_{89}(0))<\infty$。对任意 $90\mid a_j$，取
$$
 n=89^\ell-m+1,\qquad 89^\ell\ge m,\qquad
 \ell>c-\min_j(1+v_{89}a_j).
$$
则矩阵 $V_{ij}=R_{a_j(n+i+j)}/(n+i+j)^2$ 经逐列归一后在模 $89$ 恰为可逆反对角矩阵。其精确 Smith 指数为 $1+v_{89}a_j+c-\ell$。可以统一取 $\ell=\max(1,c,\lceil\log_{89}m\rceil)$，故真实非零窗随 $m$ 线性增长。见 [线性窗完整证明](notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md)。

原各 native 列的 Hankel 秩无穷，且任意固定步长、移位和多项式权的连续 Casoratian 在所有充分大起点非零。它们给原矩阵的非零证书，不给原中央一导非零。

### 当前真正的低阶剩余矩阵

若原通常主部无限，则 $F_p(0)=F'_p(0)=0$。令 $u=a\log g$、$K(s)=F_p(e^{us}-1)/s^2$。当 $p>2m+1$ 时，原 $K(n+i+j)$ 的两边差分并除去 $u^{i+j+2}$ 后，得到整矩阵 $S$，其约化为
$$
 \overline S_{ij}
   =\frac{\bar\eta_{i+j+2}}{(i+j+1)(i+j+2)}
   =(i+j)!\,c_p^{-i-j-2}
          \overline{[V^{i+j+2}]H_p(V)} ,
$$
其中 $\eta_d=\int x^d\,d\mu_{F_p}(x)$，$c_p\in k^\times$ 是实际有限平坦相位标尺，并且
$$
 H_p(V)=
 \frac{\sum_{j\ge0}[z^{rj}]C(z)\,V^j}
      {\sum_{j\ge0}[z^{rj}]B(z)\,V^j}.
$$
两条输入级数先在特征零作商，再约化；不能把它们各自的含 $p$ 分母项先删掉。首个连接群概形上完整范相位给 $Z=c_pz^{p+1}$，取仅模 $p$ 指定的准有理 CM lift 时还必须保其 Fermat/Weil 相位。

等价地，令 $M(X)$ 插值真实 level-$p$ 角质量，原两零矩给 $\deg M\le p-3$；取两次零常数原函数 $Q$，则
$$
                    \overline S_{ij}=\sum_{x\in\mathbf F_p}Q(x)x^{i+j}.
$$
正的或无穷的 Smith 指数个数恰为 $m-\operatorname{rank}\overline S$。这使用真实 $C,B$，不是任意有限质量模型。见 [原 degree-90 的首 Smith 层](notes/2026-12-10-the-first-positive-smith-layer-as-a-finite-weil-trace-of-the-original-degree-ninety-sections.md)。

R1566 已对原两条截面共同 fiber 的 primitive 扭点值付出全地方 projective height：精确阶 $p^{2h-1}$ 的值之高度至多 $(h-1)\log p/2+3\log(p+1)/4+\eta h\log p+O_\eta(1)$，参考分母一并估计。首层的精确 Cayley 相位和两积短 Teichmüller 斜率计数已把高度系数降到 $5/8$：首层值非零时，$\lambda_p\le(5/8+\eta)(p-1)$；当 $m\le\lambda_p-1$，原剩余矩阵秩恰为 $\max(0,2m+1-\lambda_p)$。见 [R1566](results/R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md)。

**待证。** 在一个已知非零的原有理子式上，证明坏素带来的额外正 Smith 因子与其全部真分母、同一行窗的高度比较足以矛盾；或者由原 $H_p$ 的特殊结构直接排除无穷多 $p$ 的精确中心零。首层整层为零尚未排除，$\lambda=2$ 的坏情形也不由已证高度上界排除。继续处理原 tame projector 的真正 Weil 相位与同一原值矩阵。

首反分圆扩张的真参考分子 $X_B$ 给极大理想的正规整基，原零迹分子 $X_C=F(\tau-1)X_B$ 的群环余商恰为 $\pi\mathcal O_\zeta/F(\pi)\mathcal O_\zeta$，长度 $v_\pi F(\pi)-1$。这是同一有限层的精确指数；它尚未排除 $X_C=0$。首层全 wild 测试另已写成所有 $p+1$ 个 norm-$p$ isogeny graph 的和，保留各自 Teichmüller 位移。原 $C$ 的 degree-$90$ 除子给一固定旧 $B$ 平移，使正密度 Gaussian ray 上一条补偿 graph 的值为固定非零常数乘 $p$；其余 $p$ 项仍可能抵消。

原积分 wild 行还满足 $H(k)=H(-k)$、$\sum H(k)=0$，所以反射中心 $H(0)$ 必为偶数。Actions 完整整数表验证 4608 条合格 Gaussian square ray 的固定值全为零，中心奇偶路线已关闭。十三 Hecke 真比较为 $B(k)=-7H(k)-H(k+b)-H(k-b)$；正密度 ray 的非中心奇偶现在准确剩下两项实际配对计数，而不是未投影单项的奇偶。完整证明均在 R1566，后续不能重提中心奇测试。

### 整数化的作用及已证明的边界

新的有限差分 carry 精确保原一导，去掉每步 $i!$ 的成本。整数 $J_n$ 满足
$$
 \sum_{n\le X}\log J_n
 \le\frac{X^2}{2}\sum_{p\in\mathcal P}\frac{\log p}{(p+1)^2}
       +O(X\log^2(2X)).
$$
已知 $89$ 的非零反角只需浅精度，故它只付 $O(X)$。若 $M(n)=\prod_{p+1\mid n,\ p\ \mathrm{retained}}p$，则 $J_n/(nM(n))^2$ 的分母素支撑恰是所保留的原通常主部有限素数。短反角矩阵在单个 $p$ 上的高度主项和坏整除主项准确相等，尚非严格不等式。

已有 [任意导数模式的完整实现定理](notes/2026-12-10-prescribed-derivative-patterns-in-the-finite-difference-reconstruction.md)：只令 $89$ 非零、所有其余预定一导为零，仍能构造同高度、同非零反角和同重构局部差分界的整数序列。因此一般 CRT 性质本身不能证明无穷素支撑；后续必须保留上述原 theta 的有限层数据或其他原算术结构。所有构造、界和反例模型见 [R1563](results/R1563-fixed-rational-binomial-returns-and-smith-lattices-of-the-original-signed-derivative.md)。

## 二、固定普通曲线：完整投影与单个三次迹

在已付完整旧射线上的普通研究素数处，$\alpha+\beta=a_p$、$\alpha\beta=p$，$\alpha$ 为单位根。R1562 的真实单列 theta 值级数满足
$$
 (1+U)e_{\mathrm{ord}}\mathcal F
       =\frac{12\alpha^2}{\alpha-\beta}\Theta_f g_\alpha .
$$
两列选择的完整有限原子式是 $D_{M,n}=C_{M,n}+C_{M,n-1}$。野导子 $p^a$ 的整球迹准确为 $12\alpha^a\Theta_f(\chi)g$；概率球平均的导子分母不能遗漏。原通常主部无限迫原平 tame 测度的增广阶至少四，故证明原投影后二阶在无穷 $p$ 非零足够。固定范数 $13,19$ 的未投影 log 平方确有非零值，它们还不能代替这个系数。

### 完整移动除子与同一有理曲率矩阵

[R1569](results/R1569-old-torsion-traces-and-full-frobenius-germs-of-the-native-theta-section.md) 用真正 scalar old trace 构造全局 polynomial primitive，并保留所有移动零点。canonical primitive 的微分系数自身亦 exact，故原读数精确为 $y_p=H\operatorname{Res}G\,d\log R=-H\operatorname{Res}\Lambda R_2$。完整非原点移动除子经固定 Stieltjes moments 与 sigma addition 化为 $H[z^{p-1}]U(z)\log(\sigma(z)/z)$；原点给互补高半，二者合起来才是原 $y_p$。所有深 étale 原始点的单位控制和无权中心迹非零均已支付，不能删掉原非恒权重。

同一固定有理数 $Z_k=u_{12k}-180[z^{6k}]\log(\sigma/z)\,u_{6k}$ 同时测两型 $p=6k\pm1$：$v_pZ_k<1$ 足以通常有限。在完整普通 split ray 它为 $182y_p\bmod p$；惯型保留原导数的下一位。更完整的固定矩阵
$
 Z_{k,m}=\frac{((6k)^2-1)^{2m-2}}2
 ((2m)!\,u_{12km}-4m!\,c_k^m u_{6km}),\quad
 c_k=90[z^{6k}]\log(\sigma/z)
$
在每个坏素数处整行增强可除，且 $m=p^a$ 的真实赋值斜率精确区分通常有限性。磁平移分离不同旋转格给每一进度的实际 theta 复阶恰为二，故任意有限行在删去任意有限列后仍独立。仍要在**同一个非零有理子式**上控制见证列、所有素数的真分母和坏素增益，不能由逐行非退化直接推出无穷素数。

### 已消去其他新增分歧的伴随族

R1565 由二元三次素值定理取 $u=d\ell$，其中 $d$ 支持任意已指定的有限 split 素集，$\ell$ 是唯一新辅助素数。可同时指定有限 Frobenius 和原旧局部立方条件。$E_u:y^2=x^3+225u^2$ 有实际非挠有理点，故其原中央值为零。全 primitive 因子、旧 $2,3,5$ 和 conductor-one Godement 积分已付。

对 $d=1$ 的 $\ell=x^3+30y^3$，真圆盘/环带测试把全部 $X$ 横列消掉，留下一个 CM 方向上的完整三次加权 primitive $\ell^h$ 除点迹。原普通坏条件迫该伴随测度二阶为零。以真实 even spheres 读取时，对所有偶 $n\ge4$ 有统一精度
$$
 D_n-\beta^2D_{n-2}
   \equiv12\alpha^n(1+\beta/\alpha)\Theta_\ell(\log_p^2)
                                                     \pmod{p^{n+1}}.
$$
统一性针对实际归一化向量的整值，不能由有限 Hecke 系数相同推出。

### 已付固定数域与两处局部分母

在完整加权除点迹中保留 Gauss 因子，记其整数截断版本为 $X_r$。它在一个至多三次的域中；其 Galois 角色来自相反 CM 方向。connected 方向的整相对迹消掉全部深度分母，对侧的损失至多 $r+e/3$，$e\in\{1,2\}$。

若 $b$ 生成相反的分裂素理想，则存在一个固定数域 $F_*$ 和固定坏素集 $S$，独立于 $\ell,p,n,r$，使
$$
         Y_r=b^r(\sqrt[3]b)^eX_r\in\mathcal O_{F_*}[S^{-1}].
$$
原通常主部无限迫 $v_p(Y_r)\ge n+1$。所有缩放和局部损失均已给出。见 [单向迹](notes/2026-12-10-a-uniform-ordinary-tail-and-one-cubic-division-trace-for-the-positive-rank-companion.md) 与 [固定域和局部分母](notes/2026-12-10-the-cubic-field-and-the-two-local-denominators-of-the-moving-division-trace.md)。

**待证。** 对无穷多原研究素数，选一个合格辅助 $\ell$、偶 $n$ 和深度 $r$，证明同一个真实 $Y_r$ 不被 $p^{n+1}$ 整除。允许辅助输入随 $p$ 变，因为第一因子始终是固定 $E_{225}$。单个 $\ell$ 的深度读取无条件只按显式单位比例变化，归一化右平移只有有限字母，故这些深度不是独立的非零输入。

### 研究素数自身作为唯一新分歧

R1565 已完成无穷素值 $p=x^3+30y^3$ 上的 ordinary newvector 与双 tame Mellin 比较。若 $d_i$ 是 primitive Katz 分支 $\varphi\nu^i$ 的增广阶，则真测度满足
$$
 B_{a,i}=\iota B_{a,2a-i},\qquad
 2\operatorname{ord}_0B_{a,i}=d_i+d_{2a-i}.
$$
实际正秩同伴是 $E_p:y^2=x^3+225p^2$，给 $d_2\ge2$，不假定 $E_{p^2}$ 正秩。原坏条件给 $d_0\ge4$，故 $B_{1,0},B_{1,2}$ 二阶均为零。对偶导子 $p^n$ 的完整原曲面公式为
$$
 B_{a,i}(\chi)=\frac{G_1(\theta^a)}{p^2}\alpha^{2-2n}
 \sum_{A,B\in(\mathbf Z/p^n)^\times}
 \theta^i(A)\theta^{2a-i}(B)\chi(A/B)S([A]P_n,[B]P_n).
$$
正确 dual 的上左字符、两 Tate Gauss 和旧 theta 曲面均保留，所有深度只付两个研究素数位。见 [完整双分支证明](notes/2026-12-10-a-pair-of-tame-ordinary-mellin-branches-and-a-uniform-two-digit-trace-on-the-original-theta-surface.md)。**仍待证**无穷多个合格 $p$ 的同一配对二阶非零；首层整格、两平行 CM 坐标和低秩推前继续推导。

### 全有限角色及原一元分布

R1567 已把研究素数条件放宽到充分大 $p\equiv7\pmod {12}$，无须再假定其为二元三次素值。对全部有限 tame/wild 角色 $\theta$，真实单位根为 $\alpha_\theta=\alpha\theta(u^2)$；全部单位扭点经第二坐标 $B/u^{2n}$ 平移组成一个有界整二维测度。原坏条件迫其首变量二重增广，且完整第二槽系数的原一导均为零。

现已算出这些系数的实际空间：完整旧局部匹配使 $S(P,Q)=C_0U_{225}(P)U_{225}(Q)$，故独立两主坐标的测度恰为 $C_0\mathscr U_p\otimes\mathscr U_p$。原 ratio 测度为 $C_0\mathscr U_p\iota\mathscr U_p$，二阶是 $-C_0\mathscr U'_p(0)^2$。原混合高度非退化的完整比较已给 $\mathscr U'_p(0)\ne0$ 与整个通常主部有限等价。第二槽角色变化没有提供新的独立一导。

固定 norm-$13,19$ 返回的两个完整紧平均也已算出：在非轴 index-$\ell$ 格上，平均为 $1_{\ell O}\boxtimes1_{\ell O}+(1_O-1_{\ell O})\boxtimes(1_O-1_{\ell O})/(\ell-1)$。付真实球伸缩后，它只是上述同一张量的有限群环倍，不能降低任一一元因子的零阶。因此下一原命题是无穷 $p$ 的 $\mathscr U'_p(0)\ne0$，而非增加第二槽角色或再次读取 raw norm-$19$。

R1565 的完整 ratio 回绕权还给对侧损失至多两位；显式缩放落固定数域。按实际旧 automorphic 值压组后同一读数的全复高度为 $O_p(p^{n/2})$。其临界有界格恰与该系数零等价，不能从有界性推出矛盾。完整原整测度在 level two 的六条迹截面亦已给出，秩六本身不保证非零。

### 同一个 CM Frobenius 的原留数

R1567 现已给只用有限域算术的真实测试。设 $p=6k+1$，$D=(1+t)^{-1/2}$、$d_k=[t^k]D$、$L=\sigma/w$、$V=z/w$、$C=P(t)L^{90}D$、$V_0=V-d_kt^k/p$，其中 $P$ 始终是原 $E_{225}$ 的 degree-$14$ 多项式。则
$
 y_p=[t^{2k}]CV_0-d_k[t^k]C\log V_0\pmod p
$
整且原通常主部无限迫 $y_p=0$。在已付全部旧归一的固定分裂射线上，第三个真实正权排除第二权的符号歧义，给
$
 y_p=d_k\big(C_k/p-[t^k]C\log V_0\big)\pmod p.
$
这是首个精度的非零充分测试；$y_p=0$ 本身不证明通常主部无限。

该测试的两条输入均来自固定坐标曲线 $E_1$ 的同一个实际 CM Frobenius $[\pi]$。其平方根坐标满足 $\Delta_\pi w=wQ_p(w^6)+\kappa_pw^p$；同一除法映射的 monic 分子 $A_\pi$ 给 $N_\pi=(1-x^{-p}A_\pi)/(2p)$，其完整 degree-$2k$ 多项式恰为 $\log L$ 的所需 jet。原有理三挠点定出 $\kappa_p=d_kq_p(2)/3$。保原 $P$ 后，以这两条整输入和通用 Witt 加法、有限指数可构成只在 $0,\infty$ 有极点的 $\Psi_p$，并对 $p>110$ 精确满足
$
                 \mathcal C_p^2\Psi_p=y_p\,dt/t .
$
全部第二 Cartier 像已算完。输入微分仍随 $p$ 变化；没有因此取得固定连接的全 $p$-curvature 定理。

**待证。** 证明无穷多个原普通 $p$ 有这个真实留数非零，或在它为零时读取全部高精度以证明原一导仍非零。继续使用同一除法映射、原旧标记和原多项式；单个有理原函数、任意截断或固定单位的一个 Fermat quotient 不能替代完整留数。

## 三、固定两曲线：完整十三平移

$E_{37}$ 和 $E_{81289}$ 组成一个已付完整 usual 比较的固定有限族。真实 degree-$962$ 的十三个平移 $u_t$ 经原旋转权零读取后，恰好由两条原端点 $A_p,B_p$ 线性表示；全部十三个端点为零当且仅当 $A_p=B_p=0$。各 $u_t$ 的质量本来全零。

绝对 Yang 比较、$13,37$ 处分歧环带、全部旧 Euler 因子、原 Néron 变量、$Q_{13}$ 的先 $K$ 后 $\mathbf Q$ 下降和真实 rank-zero 参考均已付。对每个充分大惯性 $p$，
$$
       \operatorname{ord}_{\gamma-1}\mathscr L_{E_B}
             =2\operatorname{ord}_{X=0}M_{d_B,V_B},
                 \qquad B=37,81289.
$$
任一个十三平移的原端点非零，就迫其中一条曲线 usual Selmer 余秩二，因而其通常主部有限。无穷 $p$ 各有一条通过即由有限抽屉原理完成目标，无须预先固定平移编号。

**待证。** 无穷多个惯性 $p$ 不会同时消去这两个原端点。Heisenberg 不可约、交换两 split axes 或已知质量零均不证明这一断言。

真实一阶 Lie 导数另外给两个非零权四中心值。完整 balanced CM 三重积确实同时含两条原椭圆因子，但还有 sign-minus 因子，总中心阶至少五。四次环类 Artin 收缩的七项修正对角投影是两曲线上的固定代数系数有理点。联合 $p$-adic 解析子群定理排除了非零固定代数点投影成为 strict 类；真正派生类的随 $p$ 系数仍需互反律。见 [R1564](results/R1564-fixed-rank-two-first-character-families-and-their-genuine-local-transfers.md)。不再为这些已知不匹配增加有限特殊值核算。

## 四、保留而不重复的其他原接口

原第一/第六 Euler 核有确切有理系数和 56 个有限 Smith 证书。native 第一极圈已全部支付，剩余 analytic disk 及原正负格也有明确界；高 Euler 核还含首圈 log，不能把它们当有限秩极部丢掉。欠的是同一个非零原子式的全素分母及比较商的正 Smith 成本。原同一行窗的复估计及固定核完整表达均在本页归档和 R1557–R1561。

固定 $E_{17}$、$389a1$ 的 Heegner 输入已在变域非平角色给出无界研究素数上的真实 usual 上界。返回 $\mathbf Q$ 的 prime-to-$p$ 范数杀掉该非平部分；固定曲线的平凡槽仍未得到上界。R1560 保留全部真迹和模结构，不把塔的非平活性记作本题完成。

这一轮已缩短有限层、局部分母、角色和 usual 比较的缺口；三项核心命题中的无穷原非零仍未证明。继续工作的具体对象是本页定义的原值、同一矩阵或固定两曲线，而不是自由重构的替代函数。
