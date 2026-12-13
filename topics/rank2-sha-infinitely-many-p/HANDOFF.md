# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：f5a7ff9de5484c8b3fa4d44dfd463f86d2a2fffe

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3157 须截断三阶矩超过任一对数幂。R3161–65 的一导整数非零，须无穷多处 $\pi^4\nmid H_4$。R3519–27 对侧 Hermitian 表在指定实处赋值小于九亦够。

R3053、3061、3077、3081 对每个大分裂素数取 $L_b=K((\psi_A/\bar\psi_A)\bmod p^b)$，固定旧迹点 $X_b$。$Y_b=\sum_{a\in(\mathbf Z/p^b)^\times}a\sigma_{a^{-1}}X_b$ 模 $p^b$ 的阶为 $p^{(b-k_p)_+}$，$k_p=e_p+\ell\Sha(A/\mathbf Q)[p^\infty]/2$，$e_p$ 为两有理基的定位指标。R3113、3125、3288、3292 每条固定完全分裂 CM 射线内 $e_p=0$ 之处计数 $\gg(\log X)^2$，可同取任意指定系数类。R3117–29 数可嵌入域。所有大分裂 $p$ 上，嵌入域数 $B_1$ 恰 $p+12$ 当且仅当整个通常主部有限，否则至少 $p^3+p^2+p+12$。须无穷多处 $B_1<p^3$。R3133 绝对判别式计数 $U(p)$ 只差上界，$p\le U(p)<p^3$ 够。R3137–53 真实余类在次数与高度均为对数幂、全本原约化的密度指数为三（有限）或四（无限），须无穷多处取三。R3316–28 须原平移单素不全裂 $K(A[p^{2b}])$，有向单标的完整乘积也恒盲。

R3085、3089 多数标架非零，原极点零仍未证。R3038–46、3093 密度 $1/64$ 双中心单位族中各半除点塔交次数 $p^{\min(b,k_p)}$。R3097–3109 要同一完成重数 $j_b<p^{2b}$ 或单次命中数无界。终端重置后已重作部分克隆并拉取，断线时用直接提交。R3300–56 须属二提升数远大于 $p^{2/3}$。R3082–3102 须平凡支。

- 置 $A=C$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+=R$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。须无穷多处原矩非零。
- R2102–10 以 $C=E_{50625}$ 在角射线塔上有限伴随群的相邻长度增量界原余秩。R2104 各角最小解析秩。
- R2113 相容范数模最终主化秩即余秩。R2115–19 全等变 Hom 秩多一。R2121–34 须在固定三次角域主化次数指数较 $4m$ 节省无界量。R2122–2189 非分歧塔见问题页。R2198 须有全 Pfaffian 非零，R2225–28 原始分母读旧点高度。R2232 普通真理想线商须在无穷多处各有一步 $\ell Q_m<2m$。
- R2238–91 正号层可见，须界负扭群损失。R2295–98 负十一的 $r_pP+2(b\bmod2)=r_pZ$ 或负号不动群维数至多一均足够，单循环域后者最小值为 $\delta$。
- R2236 至 R2334 须界首权射线扭，R2318 一次分量维数至多二即够。R2132、R2306 须界原塔导长。R2240 至 R2319 真导数须有无穷分母素因子，R2313 只需线性权。R2323 至 R2351 得移动主权全部乘子类上的真比双向极值，须控制外分母。R2266 有预印本条件。R2273 须使保护矩不消。
- R2289、2293 的定位同构已给 R2670、2674 顶点单位。须证二槽非零。R2304 至 R2328 的 K3 单剩余仍须上界，线性同源消剩余即消类。R2329、R2333 最小超椭圆盖可见指定类。R2337 两条处处局部可解挠子的最大指标缺口须有界。R2332、R2336 支撑相同可全盲。R2341 指定原像可在单处实现。R2340 至 R2360 须使指定方向的松弛相对密度大于 $p^{-2}$，或构造无穷多互素 $N$ 的低于 $N^2$ 次单处实现域。
- R2226、R2227、R2229、R2231、R2234 说明素数权稠密、两型曲率与几乎全部普通测度仍容许非真截面的二重零。加法核给锐阶 $1/(1-\Delta)$，仅漏加权和有限的普通处时排除二阶最小型误差。须直接用真准周期。
- R2192 给路径截断的点下降。R2195 至 R2208 给可见维数和点秩下界，分裂成对包可达最低新增秩。R2207、R2211 给任意高度缺口的相容新点，R2214 在同一双域点商读整个通常群。R2217、R2222、R2224 需界反圆分可除像、两步可解域的整饱和或独立导子塔饱和指数 $v_p I_j$，无穷多普通处的 $\liminf v_p I_j/j^2<1$ 足够。亦可给非零 Kummer 类造低于 R2224 统一下界的阿贝尔代表。
- R2136–2164 须破准周期相消。
- R1996–2082 的惯性斜率、固定分母、Hurwitz 导数、正负移位与重复壳仍须控原端点。见问题页。
- R2094、R2095、R2101 的两曲线原质量比给非零 $\operatorname{Kum}(p)$ 倍数，须由共同一导消失推出其消失。同曲线两次标定排除单纯相减。
- R2103 至 R2130 的真 Rankin 卷积、留数、整单位、三代测度与非半单格见问题页。须由双坏推派生配对消失或排除原总和相消。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。只在公开仓库 Actions 计算。R2120 的固定 $D_4$ 两种诱导在四个模 24 类的普通处检测相同曲线，仍需匹配类非零。

R2391–2429 正则周期最低赋值 $s_r$，无损 Pfaffian 与 $\gamma_r$。R2410–49 含异常。R2465–77 全射线去条件。R2433–41 须使 $B_2(q)/(q-1)$ 全分母均值超任意对数幂，或 R2489 两惯性整表 $W_{EE}$ 阶素支撑无穷。R2493–97 单阶频率反求原群，R2529–37 共同标量。R2461 原维数有正下对数密度四分之一界，R2573 密度一半界。R2577–89 控一般射线全部扭曲。R2503–51 须固定两处真导非零或得单位迹。R2556 须界类群，R2564–2636 须把真点交换子接原标量。R2640–52 须排额外方向。R2546–67、2574–82 须取种子、由属支回平凡支或证归一点集无限。R2566、2570 真 Heegner 标量须压半长。R2583–91 须界外积。

R2593–2621 单惯真迹最低含量 $s_p/2-1$。R2571–79 须两迹等长。R2625–41 两型三生成域一条点轨道实现全部通常核。$n=p^m,s_p=2k+2\le p+1$，单槽轨道余群自由秩 $\sum j^2$，其不变群长 $\min(m,t_p/2)$，须界增长。R2680 须余维二。R2684–2752 回避族须有 $M(q)^2\ne1$。R2691–2955 须自身一导非零。R2813–3499 须控一导。R2841–3284 须扭群指定分量非零。R3014 另给混合导子。R2714–26 须破相消，R2746–2809 须造同域低点，R2814–3074 须界类群。389a1 上 R2678–2710、2721–69 同标量，Kato 首导由除子给出。须每 $4\mid M$ 有 $q\equiv-1\bmod M$ 原张量非零。R2631–55、2661–89 原 Robert 格、$E_9$ 三次表、度九十交叉和同标度。模 $p^a$ 角阶 $p^{a+1}$ 的平方理想读一导全精度，须某层无二阶增广平方根。R2696、2645–57 同表恢复整轴全谱。R2665 首野层上实范数核秩 $2\lambda_p$ 于 $\mathbf Z/p^h$，其旋转不变群须某层满长项仅二。

## 新增数学结论

### R3128：A palindromic integer polynomial of logarithmic coefficient height reads the original half Katz degree at the study prime

系数 $\ll p^{11}$ 的整数回文群环多项式，在 $v=g+g^{-1}-2$ 的模 $p$ 初次恰为半 Katz 次数（截于 $p$），一个平方加权整数即可判别 $\lambda=2$。[完整证明](results/R3128-a-palindromic-integer-polynomial-of-logarithmic-coefficient-height-reads-the-original-half-katz-degree-at-the-study-prime.md)。

### R3129：A first Fourier term proof of simple central zeros for the eleven auxiliary cubic twists

CM 域为 $\mathbf Q(\sqrt{-3})$、符号负且 $9\mid N$ 时，若 $4\mid N\le24300$ 或 $N$ 奇且 $N\le6075$，首个傅里叶项严格压住一导尾和。R3117、3121 的十一条负号辅助曲线由此有单零，全部辅助输入免用低余秩逆定理。[完整证明](results/R3129-a-first-fourier-term-proof-of-simple-central-zeros-for-the-eleven-auxiliary-cubic-twists.md)。

### R3130：Prescribing every new finite Tate–Shafarevich elementary divisor in a point-stable cyclic block with trivial Galois action

一条点不增长的循环 $p^a$ 塔可任意指定新增有限 $B\oplus B$（指数小于 $p^a$）的每个初等因子及其各层长度，且 Galois 对整个通常 Selmer 作用平凡。[完整证明](results/R3130-prescribing-every-new-finite-tate-shafarevich-elementary-divisor-in-a-point-stable-cyclic-block-with-trivial-galois-action.md)。

### R3131：An integral global-to-local isomorphism for the reference point character on the entire anticyclotomic tower

逆权参考角色在反圆分塔每层的通常主部为零，点模与单侧局部上同调整同构，并自由秩一于整群环。[完整证明](results/R3131-an-integral-global-to-local-isomorphism-for-the-reference-point-character-on-the-entire-anticyclotomic-tower.md)。

### R3132：The first positive tame critical value reads the inverse CM point digit and bounds the full original anticyclotomic order

正驯首权平方值与逆权真点对数平方模 $p^3$ 相同。原 Katz 反圆分中心阶不超过 $(3/4+o(1))\varphi(p-1)$。[完整证明](results/R3132-the-first-positive-tame-critical-value-reads-the-inverse-cm-point-digit-and-bounds-the-full-original-anticyclotomic-order.md)。
