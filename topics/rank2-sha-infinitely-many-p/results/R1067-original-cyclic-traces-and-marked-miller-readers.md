

# R1067（续）：真实循环商迹与原有限标记的Miller读者

本卷接[§§128–140](R1067-original-full-moment-descent-and-two-variable-comparisons.md)。前卷91055B，按自然证明段续同编号，保固定E17、原完整源、全部外权与Tate方向。主目标未完成。

## 141. 全部真实p循环商的倒数余数及指定驯系数

涉及非零邻接时使用[R1073§45](R1073-original-reciprocal-truncations-and-delta-branches.md)的同一复共轭素类；全线范数段明确保该子列的真实标记条件。

### 141.1. 真实循环商的倒数余数及两个真簇

取原物理 E:y²=x³+1，p=6n−1>211 惰性，k=(p+1)/2=3n，h=k−1。取固定未分歧扩域 Φ 包含原层所需好标记，及任一 Fp 线 L⊂E[p]。原第一 LT 层的惯性为 Fq×，q=p²，稳定这条线者为 Fp×，故线的实际定义域 Φ_L/Φ 全驯分歧指数 p+1。在线域整数环中取 L 的阶 p 有限平坦闭包：它的特殊纤维连通，是 ker Fr（超奇异椭圆曲线的唯一 αp 子群）。商允许 good 模型，φ:E→E_L=E/L 在特殊纤维经商的规范同构指定为相对 Fr 到 E^(p)。这两条输入也见原 R1073 §8(P5)–(P6)、R1067 §76(AR2)。可在必要固定未分歧扩域选合适标记，该操作不改变 e。

p>3。以 [-1] 偶/奇的极阶二、三 Weierstrass 坐标 x_L,y_L 整抬目标 E^(p) 上的 x,y，取 y_L²=x_L³+a₂x_L²+a₄x_L+a₆。可先提升整短模型及其不变微分，按剩余域的 admissible 坐标变换整抬对应 u,r；再平移 x_L 使 x_L(φR)=0，R=(0,1)，该次平移在余域为零。今 ω_L=dx_L/(2y_L) 为实际整基。令 φ*ω_L=aω。以两端整参数，形式同源在 O 是整单位乘 distinguished 核多项式，其所有 p−1 个非零根的 p 赋值均 1/(p²−1)。所以 v_p(a)=(p−1)/(p²−1)=1/(p+1)。a 在 Φ_L 中，确为此线域整数环的一个 uniformizer。

置 F(x)=x_L(φP)，Y(x)=y_L(φP)/y(P)。它们为 Φ_L(x) 中的真有理函数，F′=aY，特殊纤维的一般点有 Fbar=x^p，Ybar=y^{p−1}=(1+x³)^h。令
Γ_L=red((F(x)F(1/x)−1)/a)。
整性在高斯赋值 a 的一般点成立：F 和 F(1/x) 可各以分母一般点为单位的整多项式表示，约化乘积为1，所以分子在这个DVR内属于(a)。不要求 F(1/x) 在整个 x=0 管内是单位。取相对微分，用 dF/a=Y dx（等价用 a⁻¹ dlog(F(x)F(1/x))），精确约化得
dΓ_L=(1+x³)^h(x^{−p}−x^{−k}) dx。
p/a 仍在极大理想，分开处理 F(x)/x^p 不会出现普通位的 −dx/x 项。Γ_L 可依整坐标及线，但这个微分不依线。以下始终保留实际 Y，不在特征零假定其恒等于 1。

原 f_b(x)=Σ_T barρ_T y_T/(x−x_T)（b 是原反角色）的指标在 x=0 为 1 mod 3，因六轨相位。于是
−Res_{x=0} x f_b(x)Ybar(x)⁻¹ dΓ_L
=[x^{k−2}]f_b−[x^{p−2}]f_b=[x^{h−1}]f_b。
最后一格是 R1073 §45 已证复共轭素位不为零的真实相邻项所需固定量，原邻接差本身还带不为零的二项系数及该节的符号。Y⁻¹ 是实际 φ 的 Jacobian 比 a/F′，并非删除 y^{p−1} 的自由归一。

特征零下在 x=0 整个管选 y≡1，B_L(x)=x f_b(x)/Y(x) 在此管无极：f_b 的标记 x_T 都是单位，P≡R 导致 φP≡R^(p)，y_L(φP) 为单位，故 B_L(0)=0。原整余数可从
B_L dlog(F(x)F(1/x))/a
计算。此式在一般点的约化就是上一式的被积；对管中几何点用完整零、极簇求和再除 a。φ 未分歧于特征零。x_L(φR)=0、y_L(φR) 为单位，F(x) 在管内的零恰 x(R+U)，U∈L，每个为单；−R+U 由 ± 同 x 不加第二次。F 无管内极。F(1/x) 在管内无零，其极来自 Q∈L；U≠O 的 ± 对在 x=1/x(U) 给二重极，O 在 x=0 给一重极。零、极如果重合，按带重的除子相加。于是完整整迹为
Σ_{U∈L} B_L(x(R+U)) − Σ_{U∈L} B_L(1/x(U))，约定 1/x(O)=0；
各逆点的 y_L(φQ) 分母留在 B_L，不将逆簇当作 φR 的原同源纤维。该总和整除 a，且除 a 后的剩余等于 +Res_{x=0} x f_b Ybar⁻¹dΓ_L。证法使用管边界 Laurent 的 dx/x 系数：在避开所有点的外环计算，特征零留数等于管内的几何留数和；可在单位外边的 Gauss 整环先化简为 F,F′ 和 Y, 再约化取该系数。等价地在 x=0 的局部整模型作水平留数专化；上式中多重极来自 dlog 只保留重数。

令 H(P)=x(P)y(P) f_b(x(P))。第一簇严格等于 Σ_{U∈L} H(R+U)/y_L(φR)，且 H 在原标记的留数权（相对于 ω）为 barρ_T x_T y_T，H 在 O 至多单极。相应推前可由完整除子及水平ζ加法核查，以 φ 在这些标记的像保全 w_T=barρ_T x_T y_T 及 O 的反总质量。第二簇则严格为 Σ_{U∈L} x(Q(U))f_b(x(Q(U)))/Y(x(Q(U)))；± 根号差同时改变 y(Q) 和 y_L(φQ)，所以没有 sheet 选择。两簇虽均由真实有理同源定义，第二簇还不是原 §101(BQ1) 的带 Tate 角色 Robert 范数标记。无论 BU 给各 k 的全域截断，或 CB8 给当地 I³，尚须从原完整线轨及其角投影传至这个带密度双簇余数才能使用 §45 非零。单取一条线的裸 Γ 或省略另一簇/密度均不能支付此步。

### 141.2. 两个真循环迹各自的首位

沿§141.1的全部符号，a 为实际线域 uniformizer，s₀是所选非零 L 生成元的严格LT坐标，t(s)=1/√x 是原 O 的正切一致物理参数。在整数环包含所有第一层点后也不改变原两个迹位于线域这个事实。

第一簇单独有精确式
B_L(x) dlog F(x)/a = x f_b(x) dx/F(x)。
在 x=0 管内左式极仅来自 x(R+U)，右式在高斯点整。取环带 Laurent 留数再约化给 [x^{p−2}]f_b=0（μ₃ 权），故该簇的真实和 Σ B_L(x(R+U)) 实际属于 (a²)。

第二簇有可独立核查的有限幂和证明。将 B_L(z)=z f_b(z)/Y(z) 在 z=0 的整 Taylor 展开与 z=t(s)² 合成，系数都在真实线域整数环；因 x=0 管里 y 和 y_L(φP) 均为单位。取 [i]s₀，i∈Fp×，点坐标恰是 [Teich(i)]s₀=Teich(i)s₀，这里用 [i] 与 [Teich(i)] 在 p 挠点的作用相同。求和消去所有非 p−1 倍数的指数。常项为零，2(p−1) 以上的项总在(a²)。令 g_L(s)=B_L(t(s)²)。故
Σ_{U∈L}B_L(1/x(U)) ≡ (p−1) s₀^{p−1}[s^{p−1}]g_L mod a²。
用目标严格参数在 O 取与 ω_L 同切向，特殊纤维同源的参数映射以 s^p 起且首系数1。Weierstrass 核多项式之外的整单位在 O 约化为1；非零核参数在LT坐标准确是 Teich(i)s₀。于是 a/(s₀^{p−1})≡−1（单位积），并且 s₀^{p−1} 位于线域。除a求余所得为 [s^{p−1}]g_L mod a。

至该格，Ȳ(z)=(1+z³)^h，而 (1+z³)^−h=(1+z³)^{1/2}(1+z³)^−p/2 的最后一因子从 z^{3p} 才改变常数。一致的首格所以来自固定未投影物理函数
g(s)=t(s)² √(1+t(s)⁶) f_b(t(s)²)。
用 u(t)=s 和 u′(t)=(1+t⁶)^−1/2，从 (t/u)^p=1+O(t^{6p}) 得
[s^{p−1}]g(s)=[t^{p−1}]t² √(1+t⁶) f_b(t²)u′(t)
=[x^{h−1}] f_b(x)。
这是第二簇真实和除 a 的约化。它恰是 §45 的非零全标记邻接所需标量，不涉及第一簇的任何未付误差。因 Y(z) 仅在完整这一个系数窗中可按上式撤除，不能在有限特征零逆簇中将 Y 提前换成常数。

特别，当前尚需原 BU 全k 的某个实际对偶读者迫
Σ_{U∈L}B_L(1/x(U)) ∈ (a²)
或等价地迫上述固定 g 的循环迹再多一位。通常的 φ 直接范数只给第一簇或同源上实际原Cauchy源，尚未给第二簇的这种整除。

### 141.3. 原全部循环商的精确转移与互补驯系数

取§141.1的惰性物理 E₁，p=6n−1，h=(p−1)/2，R=(0,1)，f=f_barρ，η=fω。沿原完整有限标记的乘法张量 M_b 取对数微分 dlog M_b=η。这里各有限权采用其实际标量张量；在未分歧有限系数层 Φ 上基变换，排有限坏位。原 CM 范数 [−p]_*M_b=M_b 在本段选择的 c-Frob 子列成立（−p 在真标记上平凡，或按已固定真实范数归一）。即使乘法常数另取规范，本段只用其对数微分。

#### 141.3.1. 原全部线的一次转移

逐条直线 L⊂E[p]，取实际 φ_L:E→E_L=E/L，η_L=(φ_L)_*η=f_Lω_L。ω_L 是§141.1特殊纤维切向一致的好微分，a_L=φ_L^*ω_L/ω。作为特征零的有理函数
a_L f_L(φ_L P)=Σ_{U∈L} f(P+U)。
所有 p+1 条线中非零的 p 挠点分别恰出现一次，O 出现 p+1 次。又 (−p) f([−p]P)=Σ_{U∈E[p]}f(P+U)，这里负号来自 [−p]^*ω=−pω。因此
Σ_L a_L f_L(φ_L P)=p f(P)−p f([−p]P)。                              (141.1)

对固定 L₀ 上的 U，P=P_U 为 x(P)=1/x(U) 且落在 R 盘的真反向点，O 对应 P=R。Y₀=y_{L₀}(φ_{L₀}P)/y(P) 在该盘为单位。由§141.1，完整 (141.1) 乘 x(P_U)/Y₀(P_U)，对 U 求和，并保持原 1/(p a_{L₀})。右端的 [−p] 倍点项在再除 a_{L₀} 后约化为零。因为 s(U) 的赋值是 1/(p²−1)，P_U−R 的赋值为 2/(p²−1)；[−p]R=R 且 [−p](s)=−ps+s^q，把这个深度送到至少 1+2/(p²−1)，并且 f(R)=0。余下项给原§141.1的非零 [x^{h−1}]f，没有把反簇冒作同源的原第一簇。

#### 141.3.2. 有限真实支数与辅助母曲线的导数

在 R 盘取物理不变对数 z_R(x)=∫₀ˣ dx/(2√(1+x³))。在 φ_LR 的目标盘用与 ω_L 相应对数 z_L。记
d_m(R)=D^m f(R)/m!，c_m(L)=D_L^m f_L(φ_LR)/m!，
其中 D,D_L 分别对 ω、ω_L 取导。原图严格把 z_L 拉到 a_L z_R，故 (141.1) 给
Σ_L a_L^{m+1} c_m(L)=p(1−(−p)^m)d_m(R)。                          (141.2)
本段取 m≤h−1<p，全部阶乘为单位，f_L 在 φ_LR 盘整且无极，因原 p′ 阶极不会归入该盘。全原 R 盘的 f 只有 x^{1+3j}，而 z_R 的逆参数有相同 µ₃协变性，所以 d_m 只有 m=1,4,…,h−1。原相邻母位完整地等于
Σ_{m≡1 (mod 3), m≤h−1} d_m(R)[s^{p−1}]t(s)²√(1+t(s)⁶) z_R(t(s)²)^m mod p。
这是 n 条真源导数，所有 z_R 的实分母在窗内素于 p。应先在 (141.2) 总求和除 p 后再约化。

#### 141.3.3. 单个真线域中的因子层与精确系数

取 s₀ 为 L₀ 的真生成元，u=s₀^{p−1}。严格 [−p](s₀)=0 给 u^{p+1}=p。Φ(L₀)=Φ(u)，其 Galois 群为 µ_{p+1}，τ(u)=ξ_τ u。§141.2已证 a_{L₀}/u≡−1，因此可把目标 ω_{L₀} 乘单位 −u/a_{L₀} 使 a_{L₀}=−u，全特殊纤维规范保持。其余线按 Galois 搬运。令 c_m(L₀)=Σ_{j=0}^p c_{m,j}u^j 为原实际 c_m 的唯一整幂基表示，c_{m,j}∈O_Φ。对 0≤m≤h−1 有严格算术线迹
Σ_L a_L^{m+1}c_m(L)=(−1)^{m+1}(p+1)p c_{m,p−m}。
结合 (141.2)，c_{m,p−m}=(−1)^{m+1}(1−(−p)^m)d_m(R)/(p+1)。在取第一幂基系数前已经折入所有更高 u^{p+1} 的真实项。此计算不需要逐条作非整的 1/p 投影。p 的素性使 [L₀:Φ]=p+1 本地线迹本身无损。

已付的真实倒数母故化为 n 个目标曲线的指定驯系数之和，每个读数都是其原 p 同源范数 f_L 的物理导数，u 的指数为 p−1,p−4,…,h+2。选择性 CM 投影原只有 τ、τ^p 两型；即使已知 (141.1) 和后者的全野低阶消失，仍需证它们对这些 c_{m,p−m} 的完整加权和添付一位。不能仅以其为规范线迹再除 p 的事实宣称该整除。

## 142. 原反角色的纯十七Miller张量、完整Weil谱与一次Cartier角

原曲线是固定$E_{17}:y^2=x^3+17$。按同一个$\theta^6=17$运输至$E:y^2=x^3+1$，$\omega_E=dx/(2y)$，$D=\omega_E^{-1}d$，物理复参数$P(z)$在原点满足$dz=\omega_E$、$y\sim-z^{-3}$。用$\omega$记三次单位，$\delta=1+2\omega$。全稿用R298(12)–(16)的物理标记$T=[c]P_{17}-[u]Q$、$\rho_T=-u\chi_{17}(c)$，$Q=(2\omega,3)=(-\omega,0)-R$，$R=(0,1)$；$c\in\mathbb F_{289}^{\times}$、$u\in\mu_6$、$\chi_{17}(c)=c^{48}$为原提升。$\chi_{17}(u)=1$、$\chi_{17}(2)=1$、$\chi_{17}(\delta)=-1$，后者由$\delta^{17}=-\delta\bmod17$。反角色$\bar\rho$始终是上述同一标记的共轭系数。

写$X_T=\zeta(z_T)-\bar z_T/S_\Lambda$为规范挠抬升的纵坐标，$S_\Lambda=\operatorname{area}(\mathbb C/\Lambda)/\pi$。$F_1(P,Z)=Z$，用通用扩张的真正群平移。对$w=\rho,\bar\rho$，$f_w=\sum_Tw_T F_1(\widetilde P-\widetilde T)=\sum_T w_Ty_T/(x-x_T)$；已用$\sum\rho_T X_T=0$的原中央值及$\sum\bar\rho_T X_T=0$的六单位权。本节$ f=f_{\bar\rho}$，$\Delta_R f=f(P+R)-f(P-R)$，$\operatorname{Tr}_\delta f=f(P)+f(P+R)+f(P-R)$。

### 142.1. 全部三十四层极和三个纯二挠边界

令$V=S_s+U_t\in E[34]=E[2]\oplus E[17]$，$s\in\mathbb F_4,t\in\mathbb F_{289}$为相应加法标号，$U_t=[t]P_{17}$。$S_s=(c_s,0)$对$s\ne0$，$c_s=c_1\eta(s)$，$\eta(u)=u^{-2}$。令$w_V=\bar\rho_{V+R}$在$s,t$均非零时取该物理值，其余置零；于是$\bar\rho_{V+eR}=e w_V$、$e=\pm1$。写$w_{S_s+U_t}=\kappa_0\bar\eta(s)\bar\chi_{17}(t)$，$\kappa_0=w_{S_1+U_1}$，字符在零处扩零。$w$是偶权。置$W=\sum_V w_V F_1(\widetilde P-\widetilde V)$；其质量为零，故$W$是底椭圆曲线上的奇函数。真实三点$F_1$分布及$w_{\delta V}=-w_V$给
$$
 f=W(P-R)-W(P+R),\quad \operatorname{Tr}_\delta f=0,\quad
 \Delta_R f=3W(P)+\delta W([\delta]P).                         \tag{J1}
$$
后一式也可比较$\sum_{e=0,\pm1}W(P+eR)=-\delta W(\delta P)$的简单极留数，奇性排常数。

令$X=x([17]P)$、$Y=y([17]P)$，定义固定Kummer张量与斜率
$$ B=\tfrac1{34}\sum_{c^3=-1}c^{-2}(X-c),\quad b=D\log B=3/Y,$$
其中乘法张量用加法书写，导数由$3dx/(2(x^3+1))=(1/2)\sum c^{-2}d\log(x-c)$给出。在$T=V+eR$有$[17]T=[u]Q$、$e=u^3$、$b(T)=e$。$H=\Delta_R f+b f$在每个$T$处的$\omega_E$留数是$-w_V+w_V=0$。它在$[17]V=S_s$的简单极留数为
$$ h_V=2w_V+f(V)/(17c_s^2).                                    \tag{J2}$$
这里$Dy(S_s)=3c_s^2$。其它处无极，奇性排全纯差；$H=\sum_V h_V F_1(\widetilde P-\widetilde V)$。特别在三个$V=S_s$处，$w_V=0$但第二项应保留。

为核这三项，暂将$T=S_s+U_m$按$E[2]\oplus E[17\delta]$分开，写原$\rho=\eta(s)\chi(m)$（相应CRT基和常相位沿原R298、R307）。$Z_s=\sum_m\bar\chi(m)X_{S_s+U_m}$满足$Z_{us}=u^{-2}\eta(u) Z_s$，故$Z_0=0$、$Z_s=\bar\eta(s)C$。$3C=\sum_T\eta(s)\bar\chi(m)X_T$是R307(6),(7),(12)的原$\varepsilon_5$完整和，$\delta$二次角实，十七角取五次。其非零由同归一$L(E_{17^5},1)/\Omega=6$（R307、R757）给出。因$X_{S_r}=0$，$f(S_r)=-\sum_s\bar\eta(s)Z_{s+r}=-2C\eta(r)$；两个非零Jacobi项各为$\eta(r)$。从而三个留数各为$-2C\eta(s)/(17c_s^2)$。原正支$f_\rho(S_s)=0$来自$[2]$范数、$\mu_3$不变及$f_\rho(O)=0$，它不适用于这三项。

### 142.2. 真δ下降、原点与二挠值

$17R=-R$，$y(P+R)=(y-3)/(y+1)$、$y(P-R)=-(y+3)/(y-1)$。所以
$$
 g=\Delta_R b=-6(Y^2+3)/(Y^2-9),\quad
 \operatorname{Tr}_\delta b=27(Y^2-1)/(Y(Y^2-9)),\quad 3b-\operatorname{Tr}_\delta b=bg.
$$
$\operatorname{Tr}_\delta f=0$使$2\operatorname{Tr}_\delta(bf)=(3b-\operatorname{Tr}_\delta b)f+g\Delta_Rf=gH$。取$r(P)=X/Y$；$x([\delta]Z)=-(x_Z^3+4)/(3x_Z^2)$、$y([\delta]Z)=-y_Z(x_Z^3-8)/(3\delta x_Z^3)$给$g=2\delta r(\delta P)/r(P)$。因此$H/r$在整$\delta$核平移下不变，唯一底函数$J_\sharp$满足
$$ H(P)=r(P)J_\sharp(\delta P).                                \tag{J3}$$
$[17]P=S_s$时$r$确有简单极，消去$H$可能的简单极。$r$只在$[17]P=O,\pm R$有简单零，这正是$[\delta]^{-1}E[17]$。因此$J_\sharp$仅在$E[17]$有可能简单极。其在$O$正则，因为$H$在$O$奇而正则，$r\sim-17z$。反支$H$与$r$在物理$\mu_6$下皆为权一，故$J_\sharp$是$x^3$的有理函数。由$r$在$[17]V=S_s$的实际留数$1/(51c_s)$读得
$$ J_\sharp(\delta V)=51c_s h_V=102c_s w_V+3 f(V)/c_s,\qquad J_\sharp(S_s)=-6C/c_1\ne0.   \tag{J4}$$
原点须另算。$J_\sharp(O)=-2Df(R)/17=4\sum_T\bar\rho_T y_T/(17x_T^2)$。用$x(T-R)-x(T+R)=4y_T/x_T^2$按$T=V\pm R$配对，该和（未乘$4/17$）是$\tfrac14\sum w_V(2x(V)-x(V-R)-x(V+R))=\tfrac34\sum w_V(x(V)+x([\delta]V))$。两平移和为$4/x(V)^2$，$\delta$置换所有本原$V$而$w_{\delta V}=-w_V$，所以$J_\sharp(O)=0$。

### 142.3. 纯十七Miller张量和原两个对数斜率的交替积

$U\in E[17]$，$m_A=\operatorname{res}_A J_\sharp\omega_E$。在$U$处$r\sim-17z$，$b(U)=0$，目标切向$\delta z$，所以
$$ m_{\delta U}=-\tfrac\delta{17}\Delta_R f(U)=-\tfrac\delta{17}(3W(U)+\delta W(\delta U)),\quad m_O=0.    \tag{J5}$$
$m_{uA}=u m_A$。在真实$P_{48}$商中（$\Psi_{17}(x)=17P_{48}(x^3)$），完整有理分式为
$$ J_\sharp(P)=J_\sharp(O)+6\sum_{A\in E[17]^\times/\mu_6}
          \frac{m_A y_A x_A^2}{x(P)^3-x_A^3}.                  \tag{J6}$$
可逐个真简单极核定，再在$O$核常数。设$L=x([17]P)$、$a=D\log L=34Y/X$、$h_0=(y-1)/(y+1)$。真平移比$L(P+R)/L(P-R)=-h_0([17]P)^{-1}$，所以$\Delta_R a=-102/X$。从$b/r=3/X$得
$$ 34 J_\sharp(\delta P)=a(P)\Delta_R f(P)-f(P)\Delta_R a(P).   \tag{J7}$$
$a,\Delta_Ra$是$[17]$拉回，$f,\Delta_R f$的完整$E[17]$平移和为零，因$\chi_{17}$非平凡。$\delta$置换$E[17]$，故$\sum_AJ_\sharp(P+A)=0$。取任一$\psi_A$有除子$17([A]-[O])$。$\sum_{A\ne0}(m_A/17)d\log\psi_A$与$J_\sharp\omega_E$有相同简单极留数，差为$c\omega_E$；每个$[17]$范数$\operatorname{Nm}\psi_A$为常数，推前后$c=0$。故
$$ J_\sharp\omega_E=\sum_{A\ne O}\tfrac{m_A}{17}d\log\psi_A.    \tag{J8}$$
乘法张量可投物理权一的$e_+$，因为微分已具有该权。实际复共轭Frobenius类之惰性$p$满足$p\equiv-1\bmod17$（Weil配对），$[-p]$固定每个$A$，范数与原张量的常数差由$e_+$消去。全部固定系数在该素数的物理$q=p^2$次Frobenius下固定。因此$C^2(J_\sharp\omega_E)=J_\sharp\omega_E$，没有未定的全纯常数；$S_s$处的首Coates–Wiles读数确为(J4)。这里的$C$作算子时指Cartier，与上文固定常数$C$由上下文区别。

### 142.4. 纯十七Weil谱、原六挠参考与固定非零Cauchy和

固定$e_N(t,U)=\operatorname{pair}(-t,NU)$，$\operatorname{pair}(z,w)=\exp((z\bar w-w\bar z)/S_\Lambda)$，及未归一$\widehat A(t)=\sum_Ue_N(t,U)A(U)$；逆变换有因子$1/N^2$。设$K(z,w)=\exp(-z\bar w/S_\Lambda)\sigma(z+w)/(\sigma(z)\sigma(w))$。非零$t\in E[N]$时，
$$ \sum_{U\in E[N]}e_N(t,U)X(z+U)=N K(Nz,t).                 \tag{J9}$$
左端先由非平凡字符消$X$的反全纯线性项。两端的$E[N]$平移字符及所有一阶留数相同，正则常数由非平凡字符消去。用$K(z,w)=\operatorname{pair}(w,z)K(w,z)$并保$K$在第二变量的格周期。

对$N=17$记$G(t)=\sum_c\kappa_0\bar\chi_{17}(c)e_{17}(t,U_c)$，$G(0)=0$。$G([d]P_{17})=\bar\chi_{17}(d)G(P_{17})$：$[d]$的Weil伴随是$[\bar d]$，外十七字符在有限共轭下取逆。$G(P_{17})$为非零真Gauss和，和逆角色Gauss和相乘为$289$的单位倍。令$z=[2]^{-1}t\in E[17]$，$x'=x(z),y'=y(z)$。由(J9)及$t=2z$，$K(-17S_s,t)=K(t,S_s)$，交换相位为一，因为$2S_s,17z$皆为格向量；$-17S_s=S_s$。精确有
$$ K(2z,S_s)=-\frac{x'^2-2c_sx'-2c_s^2}{2y'}.$$
两侧平方均为$x(2z)-c_s$（直接用倍点式），$z=0$处的$+1/(2z)$主项确定负号。将$W(U)$先对$U$作十七Fourier，$U\mapsto U+U_c$给正$G(t)$，$\sum_s\bar\eta(s)K(2z,S_s)$只保$3c_1x'/y'$。于是$\widehat W(t)=51c_1G(t)x'/y'$（此处$W$指限制在$E[17]$上的值向量）。由(J5)、$\bar\delta=-\delta$，
$$
 \widehat m(t)=-\tfrac\delta{17}\{3\widehat W(-\delta t)+\delta\widehat W(t)\}
      =36c_1G(t)\frac{x'y'}{x'^3-8}
      =9c_1G(t)\frac{x'^2}{y'x(t)},\qquad \widehat m(0)=0.     \tag{J10}
$$
中式用$G(-\delta t)=-G(t)$、$x(-\delta z)/y(-\delta z)=-\delta x'(x'^3+4)/((x'^3-8)y')$；末式用$x(2z)=x'(x'^3-8)/(4y'^2)$。非零十七挠点不在这些分母的零点。

该固定全因子也是原六挠支撑上的实际Kummer斜率。取$A_2=\sum_{a^3=8}a^{-1}(x-a)$为乘法张量，$D\log A_2=6xy/(x^3-8)$，$\widehat m(t)=6c_1G(t)D\log A_2(z)$。它的两条真$\delta$平移之差给$2D\log(\Delta_R A_2)=-36x/(x^3-8)=g_0^-$。在每个$u(2,-3)$其留数为$u^{-1}$，无其它极，故它是R1067 §134原$G_0=e_+h_0((-1,0)+P)$的**外系数共轭**斜率；这是保持标记、对外系数取另一个嵌入。相应原正斜率$g_0^+=-6(y^2+3)/(y^2-9)$在这些点留数为$u$、原点值$-6$。

逆(J9)在底曲线上给$J_\sharp(P)=\frac1{17}\sum_{t\ne0}\widehat m(t)K(17P,t)$：可用(J8)或$\sum m_AX(P-A)$的规范挠形式，因$\sum m_A=0$及全$[17]$迹零没有常数。$P=S_s$时同一交换相位为一，$K(17S_s,t)=K(t,S_s)$。$\sum G(t)=0$且完整$\mu_6$重排只留$x'^2$分子项。因此
$$
 \boxed{\displaystyle J_\sharp(S_s)=\frac{144c_1}{17}
               \sum_{t\ne0}\frac{G(t)}{8-x'^3}
       =\frac{2c_1}{17}\sum_{t\ne0}G(t)g_0^+(z)=-\frac{6C}{c_1}.}     \tag{J11}
$$
直接代(J10)和$K$先得到$-(18c_1/17)\sum G(t)x'^3/(x'^3-8)$。第二种核验是$\widehat m=-c_1G(t)y'g_0^-(z)$及$x'^2g_0^-=4g_0^+-12$；$\mu_6$及$\sum G=0$消其余。六次压缩后(J11)是在真实$P_{48}$上的整份Cauchy和。

对$\xi=\chi_{17},\bar\chi_{17}$定义原纯十七张量$J_\xi(P)=\sum_c\xi(c)F_1(\widetilde P-[c]\widetilde P_{17})=6x(P)^2y(P)\sum_{c/\mu_6}\xi(c)/(x(P)^3-x(U_c)^3)$。$[17]$全迹零和简单极比较同样证明$J_\xi\omega_E=\sum_{c}\xi(c)d\log\psi_{U_c}/17$。$\chi_{17}(2)=1$、$x_Q^2 y_Q=12\omega^2$、$G(t)=G(P_{17})\bar\chi_{17}(t)$，于是(J11)恰为
$$ J_\sharp(S_s)=\frac{12c_1G(P_{17})}{17\omega^2}J_{\bar\chi_{17}}(Q).
                                                                    \tag{J12}$$
原$\rho$中央零是$J_{\chi_{17}}(Q)=0$，因为$\rho_T=-u\chi_{17}(c)$且$J_{\chi_{17}}([u]P)=u^{-1}J_{\chi_{17}}(P)$，因此$f_\rho(O)=-6J_{\chi_{17}}(Q)$。惰性处对每个物理Miller对数微分作Cartier只对外权取$p$次根，精确有
$$ \mathcal C(J_{\chi_{17}}\omega_E)=J_{\bar\chi_{17}}\omega_E.     \tag{J13}$$
因此(J12)要求的是同一个原$Q$盘的严格$p-1$格；它不是$J_{\chi_{17}}(Q)$的$p$次根。在真$\rho$物理投影中$f_\rho(P(z))=-\sum_{u\in\mu_6}J_{\chi_{17}}(Q+P(u^{-1}z))$，只见$6\mid k$的那些Taylor系数，而$p-1\equiv4\bmod6$。真实系数外共轭会同时交换十七及二三小角。有关BU的结论仍限于它原有的两列；确切尚缺的是坏全$\Sha$强迫(J12)这一次Cartier角为零。

在原惰性有限层，对$B$还可直接核验Hilbert投影。$G_0$如上，$\Delta_R B=[17]^*G_0/17$源于$D\log$真斜率，非平凡$\mu_6$权消常数。CD6给同一原逆Tate行$Y_+=Y_-=-Y_O/2$。无权三点Hilbert和的测试是$B_0-(B_++B_-)/2$，在$[-1]$下偶；$Y_O$奇、目标$\mu_{p^k}$的行列式在$[-1]$处为一，故此和恒零。有符号两点差则正是$-\langle Y_O,([17]^*/17)G_0\rangle/2$。若只共轭$B$外系数并保持物理标记$c_s$，斜率变为$-3X/Y$，不能沿用$3/Y$。这些精确公式不把(J7)的斜率乘积直接代入Vostokov或Wiles的Frobenius原函数项。

### 142.5. 同一三十四向量的独立有限Fourier核验

以$\phi(V)=1/x(V)$、$\phi(O)=0$。真三挠差$X(Z-R)-X(Z+R)=2/x(Z)$在$Z=O$也给零，故在全部$E[34]$有$f(V)=2(w*\phi)(V)$。令$\lambda(s)=-c_s$、$\lambda(0)=0$，由(J2)其全向量为$h=2w+(2/17)\lambda(w*\phi)$。此处$(s,t)=(0,0)$及$t=0,s\ne0$的边界均照原值，$s=0$的留数全为零。对同一(J9)取$N=34$，$P'=[\delta]^{-1}P\in E[34]$、$P=\delta P'$选相容代表。交换相位$\operatorname{pair}(P,34R)=\operatorname{pair}(34P',\bar\delta R)=1$。$34\equiv1\bmod3$，$K(\delta P',-R)=-(y'+\delta)/(\delta x')$、$K(\delta P',R)=-(y'-\delta)/(\delta x')$：两侧有同样除子（$[\delta]^{-1}(\pm R)$处$x'^3=-4$、$y([\delta]P')=-y'/\delta$）及$O$处主项$1/(\delta z)$。故$\widehat\phi(P)=-34\phi(P')$，$P=0$由三次单位给零。在$\mathbb F_4$上$\widehat\lambda=2\lambda$，由三非零项的交替Weil配对直接相加。在两处完整Gauss给$\widehat w=\kappa w$，$\kappa$依赖真实标记及上述Weil取向、非零。

对$t\ne0$置$X'=x([\delta]^{-1}U_t)$，由二挠因子逆Fourier中的$1/4$得到
$$ \widehat h(r,t)=2\kappa\kappa_0\bar\chi_{17}(t)B_r(X'),\quad
 B_0=-9c_1 X'^2/(X'^3-8),\quad B_{r\ne0}=3\bar\eta(r)X'(X'-c_r)(X'+2c_r)/(X'^3-8). $$
直接核算为$B_r=\bar\eta(r)+\sum_{j\ne0}c_{r-j}\bar\eta(j)/x([\delta]^{-1}U_t+S_j)$，$c_0=0$仅指扩零标号。$1/x(P+S_j)=1/c_j-3/(x(P)+2c_j)$。$r=0$三项相加得第一式；$r\ne0$的两项给$\bar\eta(r)(1+\sum_{d=\omega,\omega^2}(X'-dc_r)/(X'+2d c_r))$，即所列第二式。$t=0$所有谱均零，因$\widehat w(r,0)=0$且$\lambda$仅依赖二挠标号。于是各纯二点的固定非零留数与同一二挠纤维中其余288项的总和严格相消。这里的全部固定Fourier运算都是在真实标记群上进行。

## 143. 同一十七Gauss的双六挠源与二处降层补项

沿§142的同一标记、Weil配对及非零常数C。记R=(0,1)、S_s=(c_s,0)、T₀=(2,−3)，原十七Gauss和为G(t)=Σ_c κ₀barχ₁₇(c)e(t,cP₁₇)，G(0)=0。已证的双六挠参考为g⁺=−6(x³+4)/(x³−8)、g⁻=−36x/(x³−8)，保持同一外Gauss，不把它们当坐标域共轭；x²g⁻=4g⁺−12。本节只续证完整双源与降低二导子的补项，不重列§142的Weil谱。乘法张量仍用加法记号。

### 143.1. 真双源在整曲线上的精确匹配


定义 F⁺(P)=Σ_{t≠0}G(t)g⁺(P+t/2)，F⁻(P)=Σ_{t≠0}G(t)g⁻(P+t/2)。点 U+uT₀ 上的唯一奇项来自 t=−2U，故两个留数分别为 G(−2U)u 与 G(−2U)u⁻¹。有限 Gauss 和 G(t) 在非零点与 barχ₁₇(t) 相差同一个非零常数，含 κ₀ 与原加法配对。于是 F⁻ω 为原 E₁₇ 的完整反分量，F⁺ω 为原 E_{17^5} 的完整正分量，均保同一个标记和 Gauss 规范。任何基准因子可以在同一个 U=P₁₇ 的非零留数直接作比，不需要重选两个平方根。若从原 f 的归一重定两个常数，应各自按该处实测留数运输再使用此处等式。真 [17] 迹均零，因 Σ_t G(t)=0，故留数比较无全纯差。本稿规范下，全域 F⁺(P)=¼Σ_tG(t)x(P+t/2)²g⁻(P+t/2)，F⁺(O) 非零。

### 143.2. 在二处降层的原δ Miller微分

X=x([17]P)，hδ(P)=(y−1)/(y+1)，bδ=2/X=(1/51)Dlog(hδ([17]P))。因为 [17](U+uT₀)=−uT₀，bδ(U+uT₀)=u²。故 J₂=F⁺−bδF⁻ 在全部原本原支撑上逐点无极，只在 U+eR（e=±1）有可能的简单极，留数相对 ω 为
m_{U,e}=e F⁻(U+eR)/17。
确实 [17](U+eR)=−eR，dX/dz=−34e，因而 bδ 的留数为 −e/17。F⁻(±R)=0 由 µ₃ 型得，故无纯 δ 项。O 正则且 J₂(O)=F⁺(O) 是§142所得同一非零量。对各 e 都有 Σ_U m_{U,e}=0，来自 F⁻ 的完整 [17] 迹。bδ 在平移 E[17] 下不变，故 J₂ 的完整 [17] 迹也为零。

这还严格给 J₂ω 一个 norm-coherent 乘法张量。在各 U+eR 取 ψ_{U,e} 的除子为 51[U+eR]−51[O]，用 Σ(m_{U,e}/51)ψ_{U,e} 的几何 +1 特征投影。其 [17] 像的除子按每一 e 的总质量零而消，故对完整投影范数为 1。微分与 J₂ω 的差全纯，取其 [17] 迹迫为零。c 子列 [−p] 固定全部相应标记，给准确 norm-coherence。这个补项来自实际角2的原 hδ 参考乘原反分量，没有更换十七权或从形式插值补出任意试元。

在惰性 Cartier 中，外部同一点的 G(t) 也取 p 次根。因此 C(F⁻ω) 在两嵌入中读得原 E₁₇ 的另一支，不是上述固定 G 的 F⁺ω。要由原坏条件推出矛盾，仍需对 bδF⁻ 与完整 J₂ 的合量给真正已授权的 Kummer/配对等式，或同等地证明保固定 G 的那个非零值消失。

### 143.3. 反角色在二挠真盘上的交叉投影

在 F₄ 的二挠加法标号中，S₀ 对应1，T₀=S₀+R。在 E[6] 的 O、三个 S_s、两个 ±R、六个 uT₀ 已含全部可能极位置。考虑
H_s(P)=(1/3)Σ_{v∈µ₃}g⁻(S_s+vP)。
三个纯二挠及 O 无极；±R 的单极系数在 µ₃ 平均时相消（R 固定，正切乘 v，而三份中心值相同）。H_s 为偶有理、µ₃ 不变，故其余至多同一 µ₆ 的六本原极，H_sω 各留数由 T₀ 的那一个及 +1 角固定。当 s=S₀，v=1 的目标是R正则，v=ω,ω² 的目标分别是 S_{1+v}+R；从 z↦vz 的真局部参量换元，各贡献 v⁻¹(1+v)⁻¹=1（1+v 按 F₄ 加法再以µ₃标回）。因此 T₀ 的留数为2/3。H₀(O)=g⁻(S₀)=−4=(2/3)g⁺(O)，所以没有全纯差。转动 S_s 并用 g⁻(vP)=v⁻²g⁻(P) 得
H_s(P)=(2c_s/(3c₀))g⁺(P)，c₀=x(S₀)=−1。
有限 Gauss 核 G(t) 在 v∈µ₃ 下不变，逐 u 移 t 后有相同整域式
F⁺(P)=(c₀/(2c_s))Σ_{v∈µ₃}F⁻(S_s+vP)。
在单位级将每项的 [v]^*τ_{S_s}^*U⁻ 乘 v⁻¹ 来补微分的链法则；[17]零迹与几何对角规范同前。于是固定 C 的实际读者是原反单位在真二挠盘的正投影 e₊τ_{S_s}^* U⁻。§114 的真两嵌入给 e_ττ_{S_s}^* U⁺ 与 e_{τ^p}τ_{S_s}^* U⁻ 各自的源，本交叉项不由那两个分量自动给出。

## 144. 原二与十七Jacobi平移的同一目标及真正Tate角

沿R1067 §§104、114，$\theta^6=17$将物理$E_{17}$传到$E_1$，$\delta^2=-3$。写原$E[34\delta]=E[2]\oplus E[\delta]\oplus E[17]$的加法CRT标号为$(s,e,c)\in\mathbb F_4\times\mathbb F_3\times\mathbb F_{289}$。$S_s,U_c$为对应纯二、十七点，$R=(0,1)$固定$e=1$，$U_c=[c]P_{17}$，$\eta$为$\mathbb F_4^\times$的三次角色，$\eta(u)=u^{-2}$；$\lambda(e)=e$为二次小角，$\chi(c)=c^{48}$为原十七角的$\mu_6$提升，$\chi(u)=1$。三角色在零处都扩零，外系数在$K=\mathbb Q(\sqrt{-3})$。原$ρ$在此基为$w_+=\kappa\eta(s)\lambda(e)\chi(c)$，$\kappa=\rho_{S_1+R+U_1}$，而$w_-=\bar\kappa\bar\eta(s)\lambda(e)\bar\chi(c)$。保持R298的物理$T$支撑，不独立改变$-T$符号。记$V_+,V_-$为除子各为$\sum w_\pm[T]$的原Coleman单位张量；相对R1067 §114的$e_\pm M_\theta$分别除原$-\omega,-\bar\omega$（它们为单位）。三个字符均已明确，故这些单位也可取原$\mu_6$非平凡权$\pm1$的规范代表。固定目标权$w_*=\bar\eta(s)\lambda(e)\chi(c)$。

在乘法张量的加法记号里定义
$$ T_2=\sum_{v\in\mathbb F_4^\times}\eta(v)\tau_{S_v}^*,\qquad
 T_{17}=\sum_{a\in\mathbb F_{289}^\times}\chi(a)^2\tau_{U_a}^*.  $$
$\tau_A^*V(P)=V(P+A)$，故在$(s,e,c)$处读的原权是$(s+v,e,c)$或$(s,e,c+a)$。对$s\ne0$，$\sum_v\eta(v)\eta(s+v)=2\bar\eta(s)$：$v=s$的项零，另两个在除$s$后各为一；$s=0$时$\sum_v\eta(v)^2=0$。对$c\ne0$，令
$$ J=\sum_{a\in\mathbb F_{289}}\chi(a)^2\bar\chi(1+a). $$
真实平移给$\sum_a\chi(a)^2\bar\chi(c+a)=\chi(c)J$。$c=0$的和为$\sum\chi(a)=0$，所以两个算子均无新增未本原极。由于$\chi(-1)=1$，$J$也等于通常加法取向的$J(\chi^2,\bar\chi)$。为核其非零及$p$整性，取任一非平凡加性字符$\psi$，置$G_\nu=\sum_x\nu(x)\psi(x)$。三乘法角$\chi^2,\bar\chi,\chi$均非平凡，按$x+y=t$分组得$G_{\chi^2}G_{\bar\chi}=JG_\chi$。每个Gauss平方绝对值为$289$，来自将$(x,y)$重标为$(uy,y)$及完整加性正交；$J\in\mathbb Z[\omega]$、$J\bar J=289$。因此对$p>211$本位$J$为单位。

两边的完整物理除子分别为$2\kappa w_*$、$\bar\kappa Jw_*$。$T_2V_+$从原权$1$变成$-1$，因为$[u]^*\tau_{S_v}^*V_+=u\tau_{S_{u^{-1}v}}^*V_+$，重标多$\eta(u)=u^{-2}$；$T_{17}V_-$保$-1$，因为$\chi(u)^2=1$。非平凡物理单位权使两规范张量的常数差为零，故
$$ (2\kappa)^{-1}T_2V_+=(\bar\kappa J)^{-1}T_{17}V_-=V_*.        \tag{K1}$$
从$E[2\delta]$、$E[17]$两个实际平移方向得到的确为同一目标单位。设$Q=(2\omega,3)$如R298；用$t\mapsto ut$重标，$D\log V_*$在$Q$中心保真$\chi_{17}$及外小角$\bar u$，因而其惰性$p-1\equiv4\bmod6$的Cartier格是§142的(J12)的非零$J_{\bar\chi}(Q)$乘前述原单位。此句只识别目标，未使用坏条件。

对原惰性LT层$p>211$和全部原野权/模$p^k$，取R1067 §114的实际逆Tate$Y_S$。CD6给$Y_{S_s}(V_+)=-Y_O(V_+)/3$（$s\ne0$），故在原$e_\tau$角$T_2V_+$的整群环像恒零；其物理单位权是$-1$，目标Kummer读者却是$e_{\tau^p}$。只在外系数环应用非平凡嵌入时，$\eta,\chi$及逆Tate系数都同步共轭，不能保留$\chi$而只换$\eta$或只换Tate角。$T_{17}V_-$确实保$e_{\tau^p}$所需的物理角，$e_{\tau^p}$对任意真单位的表示可逐项施在每个平移后；但(CD6)只处理十二个$E[2\delta]$中心。$T_{17}$用了全部非零十七挠盘，未由原$O$盘零或无权$[17]$范数得到这一非平凡$\chi^2$卷积。

还可在共通原射线场中核实其全域作用。考虑原$E_1$的p塔与十七标记合成，取固定$p$点与$E[2\delta]$、在$E[17]$作用为$[d]$的CM自同构$\sigma_d$。这一步在$E_1$原物理模型作；若另固定$\theta$，可用的$d$相应缩到固定$\theta$的核，改变底域时必须同时运输原扭下降。对存在的各$\sigma_d$，$\sigma_dT_{17}\sigma_d^{-1}=\chi(d)^{-2}T_{17}$，$\sigma_d V_-=\chi(d)V_-$，目标为$\bar\chi(d)$。后两式按实际原除子和非平凡$\mu_6$规范可核。于是该非平凡驯卷积不是在这两个不同十七同型间的一个标量CM群环算子。素于$p$的十七加性塔可实际实现平移：在$17^2$层，$1+17a$固定父点并给指定子点加$U_a$，而对该完整核作范数会把$T_{17}$的系数因子变成$\sum_a\chi(a)^2=0$。这说明从旧无权范数并不已付(K1)的目标。一个足够的仍待证明的全球输入是，原坏类在保持$e_{\tau^p}$的这一整个十七平移卷积的相关中央读数消失。

角与前稿常数可再定死。在R298的$T=U_c-u Q$处，$w_*(T)=-\bar u\chi(c)/\bar\kappa$，因为$\bar\rho_T=-\bar u\bar\chi(c)=\bar\kappa\bar\eta(s)\lambda(e)\bar\chi(c)$。因此
$$ f_*(P(z))=-\bar\kappa^{-1}\sum_{u\in\mu_6}u^{-2}J_\chi(Q+P(u^{-1}z)). $$
以物理$\omega_E$作单位系数，在惰性位的原标签逐个Miller对数给$\mathcal C(f_*\omega_E)(O)/\omega_E(O)=-6\kappa^{-1}J_{\bar\chi}(Q)$。在特征零也可只作用外系数非平凡嵌入：所有标记保持，$w_*^{\rm ext}(T)=-u\bar\chi(c)/\kappa$，$e_{\tau^p}$同步变为$e_\tau$，因此其真实一阶CW也是$-6\kappa^{-1}J_{\bar\chi}(Q)$。两种读数取得同一个实际非零值。它是原$E_{17^5}$秩零角色的真正原点值。小卷积单独用(CD6)所给的恒零处在另一个Tate角。

## 145. 选择性非CM自同源的有限精度提升及完整核轨

在惰性好素数$p>211$的$E_1:y^2=x^3+1$特殊纤维，$\mathrm{Fr}$为$p$次坐标Frobenius，$\mathrm{Fr}^2=[-p]$，$\mathrm{Fr}[a]=[\bar a]\mathrm{Fr}$。$Q=(2\omega,3)$有$\mathrm{Fr}Q=[\omega]Q$。对$n\ge1$设
$$ \gamma_n=[18]+[17(-1)^n\bar\omega p^{n-1}]\mathrm{Fr},\qquad D_n=324+289p^{2n-1}. $$
由四元代数共轭取范数，$\deg\gamma_n=D_n$，与$6\cdot17\cdot p$互素。$\gamma_n$在$E[17]$恒等，且$\gamma_n([u]Q)=[\bar u]Q$：$18$杀$E[2\delta]$，$17\equiv p\equiv-1\bmod2\delta$，故$17(-1)^np^{n-1}\equiv1\bmod2\delta$。因此$\gamma_n$对$T=U_c-uQ$给$U_c-\bar u Q$；两个角的相位分开。

它确实是$E/W_n$的群自同源，其中$W_n=W(\bar{\mathbb F}_p)/p^n$。给特殊纤维的$\mathrm{Fr}:E\to E$在源的仿射开上利用目标光滑性任取局部态射提升到$W_n$。在交上任意两提升的差是约化为$O$的点，其形式参数在$p$中；$[p]$将$p^i$形式核送到$p^{i+1}$（线项$p$，其余至少二次）。所以$[p^{n-1}]$后的局部态射完全拼合。相同论证在$E\times E$将群律误差杀掉，给真正群同态。起始局部提升的微分约化是零，再乘$p^{n-1}$使该项微分在$W_n$为零；整个$\gamma_n$的微分准确为$18$。它的核$C_n$有限étale：特殊纤维度$D_n$且所有点微分可逆，有限性及étale性从有限幂零扩张提升。作为$E[D_n]$的子群，$C_n$在特征零好模型的严格Hensel底上有唯一有限étale提升，取商的椭圆曲线$E_n'$模$p^n$与$E$同构；不宣称$E_n'$在特征零等于$E$。各素于$p$的有限标记上，上述作用由有限étale唯一性原样提升。

对每个物理标记取其规范Miller单位，原完整$\bar\rho$张量的微分为$f_{\bar\rho}\omega_E$。在$W_n$沿$\gamma_n$作真核范数，因它将标记送到$U_c-\bar u Q$，所得除子准确是以$v=\bar u$重标的$-v\bar\chi(c)$张量的除子。单位比的除子为零，因此是底环常数（两者的水平Cartier除子及重数已经由有限étale核逐项相同）。以目标不变微分归一，拉回的因子为$18$。在$O$得
$$ \sum_{A\in C_n} f_{\bar\rho}(A)=-108 J_{\bar\chi_{17}}(Q)\pmod {p^n}. $$
各核点均避开原零极，因为$(D_n,34\delta)=1$。右边的原Gauss/周期相位沿§142的(J12)，非零固定代数数在充分好素数为单位。这是一个有真实逐层精度的核和，未由坏条件推其为零。

$C_n$不在任何$\mathcal O_K$理想核族中。若它$\mathcal O_K$稳定，因$D_n$与$p$互素、$E[D_n]$是一个秩一$\mathcal O_K/D_n$模，它是某理想的核。类数一给$[a]$具有同一核，两个可分到$E$的映射只差$E$的一个单位自同构；$p>3$此自同构在$\mu_6$。这会使$\gamma_n\in\mathcal O_K$，与非零的$\mathrm{Fr}$反线性项矛盾。

取$C_n$在群$(\mathcal O_K/D_n)^\times$下的完整轨。把所有核和再相加后，核点的重数只依其实际$\mathcal O_K$消理想；每一此类本原挠点和由理想Möbius反演成为若干原CM理想核的全和。每个相应的$d$与原导子互素，真CM分布把核和在$O$处化为一个单位相位乘$d f_{\bar\rho}(O)=0$。在此反角色，即使只按物理$\mu_3$重标，非平凡权也使完整轨总和零。故旧无权CM范数不能把这一零拆成每个非CM核的零。CM互反在与固定导子互素的$D_n$处用CRT给同样的完整自由重标；若改用带核角色的迹，仍需给出原全域Kummer类对该独立标记的控制。原首层的$p+1$个分支或模$p^n$自同源提升自身均不提供这个控制。

## 146. 原十七卷积的相对Miller符号与深层Tate补偿

沿 R1067 §114 与本卷§144的(K1)。设 $K=\mathbf Q(\sqrt{-3})$，$\mathscr R=\mathcal O_K[1/102]$，$E=E_1$，原曲线通过 $\theta^6=17$ 运输。先在含 $\theta,E[102]$ 的数域 $F$ 上写所有标记，可对任意扩域变基。乘法群、Milnor 符号及 Somekawa 群外张量 $\mathscr R$，所有 $a$ 次幂都指这个双线性记号。$U=V_-$ 是原向量，$\mathrm{div}(U)=\sum_T w_T[T]$，$w_T=\bar\kappa\bar\eta(s)\lambda(e)\bar\chi(c)$，各角在零标号延成零。设 $A=U_a\ (a\in\mathbf F_{289}^\times)$，$v_A=\chi(a)^2$，$\psi_{A,m}$ 的除子为 $m[A]-m[O]$（$[m]A=O$），在 $O$ 取一个固定参数使最高 Laurent 系数为一。令
$$ V=\frac1{17}\sum_A v_A\psi_{A,17},\qquad B(Z)=\sum_A v_A U(A+Z)=\bar\kappa J V_*(Z),\qquad J=\sum_a\chi(a)^2\bar\chi(1+a). \tag{S1}$$
$\sum v_A=0$，所以 $V$ 在 $O$ 正则可逆，归一给 $V(O)=1$。真 $J\bar J=289$，零十七标从完整 Jacobi 和消去。$V_*$ 的物理权为 $\bar\eta\lambda\chi$，$U$ 保原 Robert 代表。给 $V$ 再乘一个常数不会改变 (S1) 的 $B$。

取独立变量 $P,Z\in E$，先将 $Z$ 视为 $F(E_Z)$ 上的一般点。在 $E_P$ 上取
$$ C(Z)=\{U(P+Z),V(P)\},\qquad b_T(Z)=V(T-Z)^{-w_T},\quad d_A(Z)=U(A+Z)^{v_A}. \tag{S2}$$
采用 $\partial_x\{f,g\}=(-1)^{v_x(f)v_x(g)}f^{v_x(g)}/g^{v_x(f)}(x)$。$P=T-Z$ 与 $P=A$ 是不交的两组水平截面，留数分别为 $b_T,d_A$，其余为一。乘积互反给 $\prod_T b_T\prod_A d_A=1$，其中 $\prod_A d_A=B$。所得完整纠正是
$$ \Xi=C-\frac1{102}\sum_T\{b_T,\psi_{T,102}(P+Z)\}-\frac1{17}\sum_A\{d_A,\psi_{A,17}(P)\}. \tag{S3}$$
第一类纠正在 $T-Z$ 消去 $b_T$，在 $-Z$ 留 $b_T$；第二类在 $A$ 消去 $d_A$，在 $O$ 留 $d_A$。因而在乘法余因子的加法记号下
$$ \partial\Xi=B[O]-B[-Z]. \tag{S4}$$
所有 102 与 17 都对应标记本身的实际 Miller 函数。$p>211$ 时可对任意 $p^k$ 精度减模，不需除 $p$。这也证明，在 $Z=O$ 的专门化，两张支撑 $T$ 与 $A$ 互不相交（原 $T$ 有非零 $2$ 与 $\delta$ 分量）。$V(T-Z),U(A+Z)$ 于 $Z=O$ 都是单位；(S3) 中另四种有理函数 $U(P+Z),V(P),\psi_{T,102}(P+Z),\psi_{A,17}(P)$ 在整条纤维的一般点均为单位且有非零专门化。故没有 $Z=O$ 的垂直留数，可直接对这些单位逐项专门化；最后在共同点 $P=O$ 的因子为 $\prod_T b_T(O)\prod_A d_A(O)=1$。所得 $\Xi(O)$ 属 $\ker\partial_E$。若记两除子的 diamond 为 $\sum_{T,A}w_T v_A[T-A]$，$\Xi(O)$ 这个具体代表的 diamond 恰是 $\mathrm{div}(B)$；纠正在这个纤维的第一项都为常数，其 diamond 是零。此处不需把 diamond 升格成某个未经证明的实现函子。

直接由 Somekawa 的曲线互反关系可将 $\sum_P t_P[P]$ 送入 $\sum_P\{t_P,P\}_{k(P)/k}\in K(k;\mathbf G_m,E)$；它消去 $\partial\{g,h\}$。的确取曲线 $E_P$，两个系数分别为 $g(P)$ 及恒等 $P\in E(k(E))$，试函数为 $h(P)$。恒等映射处处良好，曲线互反给正是 $\sum_P\{\partial_P\{g,h\},P\}=0$；若采用相反局部符号约定，整条关系同时变号。于是对 $k=F(E_Z)$，以及逐项可专门化的任意域上的 $Z$，
$$ \{B(Z),Z\}=0\ \text{in }K(k;\mathbf G_m,E)\otimes\mathscr R. \tag{S5}$$
无需援用 $SK_1(E)$ 的结构同构或 Galois 符号的单射。$S5$ 对位于 $O,S_s$ 等驯中心上方的非零形式参数都适用，条件是 (S2) 各实际值是单位；若极截面在专门化相遇，可先逐项检查相遇，而非沿用一般留数表。对本文所用 $Z=S_s+Q+h$，非零的形式分量同任一驯点不同，故交集条件成立。

对 $n=p^k$ 的 Somekawa Galois 符号是 Kummer 杯与核限制，对同域两坐标有
$$ \kappa_{\mathbf G_m,n}(B(Z))\cup \kappa_{E,n}(Z)=0\ \text{in }H^2(G_k,\mu_n\otimes_{\mathbf Z/n}E[n])\otimes\mathscr R. \tag{S6}$$
模为 $E[n](1)$。在标记域 $F/K$ 上最初得到 $G_F$ 的等式，下降需实际投影或核限制，目标 $G_K$ 模仍为 $E[n](1)$。对原 $E_{17}$ 的比较沿 $\iota_\theta:E_1\to E_{17}$，$(x,y)\mapsto(\theta^2x,\theta^3y)$；在 $G_K$ 上须用 $\iota_\theta^{-1}\sigma\iota_\theta$ 运输几何表示。$\mathscr R$ 是外系数，在 $G_K$ 上取常值；外共轭同时改变 $w,v,J$。仅在确实已含 $E[n]$ 的局部域 $L$ 上可把 $H^2(L,\mu_n\otimes E[n])$ 用 local invariant 识别为 $E[n]$。在此之下，杯积给局部 Artin 作用在 $Z$ 的 $n$ 分点上的差，若反取互反映射，全部局部符号同时变号。Somekawa 原命题 1.5 的杯积归一亦见 Gazaki–Hiranouchi Def. 2.6，原始文献见下。

在惰性 LT 塔取 $Q=P_j$，$L$ 同时含 $E[p^k],Q$，令 $h$ 是 $\widehat E(\mathfrak m_L)$ 中实际深非挠点。任取固定 $S\in E[2\delta]$。记 $B_S(X)=B(S+X)$；$S$ 在 $E(L)/p^k$ 中为零，因为在 $E[2\delta]$ 上 $p^k$ 可逆。故 (S6) 给 $\langle B_S(X),X\rangle=0$。其所有实际 Teich 角也逐项成立：令 $\Delta=\mu_{p^2-1}\subset\mathcal O_{K_p}^\times$，取
$$ B_{S,\nu}(X)=|\Delta|^{-1}\sum_{a\in\Delta}\nu(a)^{-1} B(S+[a]X). \tag{S7}$$
这是模 $p^k$ 单位 Kummer 类及其 $p$ 进外系数中的等式。对每个 $a$，$\kappa_E([a]X)=[a]\kappa_E(X)$：对任一形式分点 $Y$ 满足 $[p^k]Y=X$，$[a]Y$ 是 $[a]X$ 的分点，且 $[a]$ 在本 CM 完备底上与 Galois 交换。用目标 $E[p^k]$ 上的 $[a]^{-1}$ 去掉该因子，再乘外 $\nu(a)^{-1}$ 求和，给 $\langle B_{S,\nu}(X),X\rangle=0$。此法也用于相应好约化的 $p$ 进 CM 曲线。$S$ 在每一项均保持固定，$[a]$ 只作用形式变量及椭圆 Kummer 因子。记 $b=B_{S,\nu}(Q)$，$d(h)=B_{S,\nu}(Q+h)/B_{S,\nu}(Q)$，从两次 (S6) 严格相减得
$$ \langle b,h\rangle=-\langle d(h),Q\rangle-\langle d(h),h\rangle. \tag{S8}$$
适用全 Tate 及全部野层。若取 $H\subset\Delta$ 的中心 $(a-1)Q+h$，则原 (S6) 在该中心的第二个 Kummer 因子是 $(a-1)\kappa_E(Q)+\kappa_E(h)$，需随同 $a$ 平移；对 $a=1$ 直接保留深点。对于真正互补的角，$d(h)$ 在 torsion $Q$ 的配对通过 Artin 的 norm 作用于 $p^k$ 分点计算。这保留 $d(h)$ 的完整值。其一阶展开所见的是 $D\log B_{S,\nu}(Q)\log_E h$，和 Wiles 的线性项来自同一组系数；单由左边配对的极化并未消去右侧第一项。

主来源：M. Somekawa, On Milnor K-groups attached to semi-Abelian varieties, K-Theory 4 (1990), 105–119, https://doi.org/10.1007/BF00533151 。E. Gazaki 与 T. Hiranouchi, Def. 2.6 的 Galois 符号及同一命题编号，https://numdam.org/item/10.5802/jtnb.1269.pdf 。


原典核对范围：Gazaki–Hiranouchi, *Abelian geometric fundamental groups for curves over a p-adic field*, JTNB 35 (2023), 905–946，Def. 2.6（印刷909–910页）将同域Kummer杯及扩域核限制定义为Galois符号，并明确它经Somekawa曲线互反商分解。本文(S5)直接逐项使用该互反，(S6)只使用已核的分解性质，不需要该符号单射。Somekawa DOI页面未能取回正文，故不把其未读页码当额外输入。

## 147. 原六野除子的整主因子与两种Brauer全纤维转移

令 $p>211$ 惰性，$j=k+1$, $n=p^k$, $A_j=(\mathcal O_K/p^j)^\times=\Delta G_j$, $\Delta=\mu_{p^2-1}$，保留 R1067 §100/103–104/114 的原 Tate 基、六次根 $\theta$、平滑及两个主单位坐标。取含 $\theta,E[102],E[p^j]$ 和原射线标记的共同有限数域 $L$。$E=E_1$ 是通过 $\theta^6=17$ 运输的物理曲线，$P_w=[w]P_1^{(j)}$ 其中 $P_1^{(j)}$ 为原 $p^j$ 生成元。外系数取 $\mathscr O=\mathcal O_{K_p}$，外张量均指在 $\mathbf Z$ 上。$U_-=V_-$ 是固定原 $e_-M_\theta/(-\bar\omega)$，单位权 $[v]^*U_-=v^{-1}U_-$，原标 $T_{c,u}=U_c-uQ_6$ 有 $w_{c,u}=-\bar u\bar\chi(c)$。$u\in\mu_6$，$c\in\mathbf F_{289}^\times$，$Q_6$ 如 R298，$\chi(u)=1$。

写 $z_c,z_a$ 为两个固定的野群环坐标，$g\in G_j$ 取两坐标的 $[0,p^k)$ 整数代表，并据此取一个 $\tilde g\in1+p\mathscr O$ 的提升。$d\in\Delta$ 用精确 Teich 提升。对 $r+s\le2$ 取
$$ \lambda(dg)= (\bar d\,\overline{\tilde g})^{-1} \binom{-z_c(g)}r\binom{-z_a(g)}s. \tag{W1}$$
这是原两变量有限群环逆 Tate 六行的反嵌入；若原野基在外共轭传输下发生可逆换元，须同步运输六行。负号对应 $[g]^{-1}$。局部或全域都只使用原 BU3 在系数截断中的像。原 $103^2-103[g_{103}]$ 在 $I^3$ 商中为单位，因常项 $103\cdot102$ 为 $p$ 单位；$e_-$ 是对全原实 $M_\theta$ 模式作外系数共轭的对应投影。因此坏 full Sha 的实际输入为
$$ B_\lambda(U_-)=\sum_{w\in A_j}\lambda(w)U_-(P_w)=0\quad\text{in }(L^\times/(L^\times)^n)\otimes\mathscr O. \tag{W2}$$
实际 Robert 取值、两个变量与精度 $j=k+1$ 都在场。

**原除子已整主。** 置 $W_\lambda=\sum_w\lambda(w)[P_w]$。度为零由 $\sum_d\bar d^{-1}=0$。验其 Abel–Jacobi 像必须保留 $E[p^j]\otimes\mathscr O$ 的两个分量。在这两个嵌入下，$P_{dg}$ 的 CM 坐标分别是 $d\tilde g,\bar d\overline{\tilde g}\bmod p^j$。第一分量 $\sum_d d/\bar d=0$。第二分量成为 $(p^2-1)\sum_{g}\binom{-z_c(g)}r\binom{-z_a(g)}s$。对于 $0\le l\le2$，$\sum_{t=0}^{p^k-1}\binom{-t}l$ 被 $p^k$ 整除，由一、二次幂和公式及 $p>3$ 直接得；故二重和被 $p^{2k}$ 整除，$2k\ge j$。于是 $W_\lambda$ 在 $\mathrm{Pic}^0(E_L)\otimes\mathscr O$ 中也是零。$\mathscr O$ 对 $\mathbf Z$ 平坦及 $O\in E(L)$，给真正乘法张量
$$ F_\lambda\in L(E)^\times\otimes\mathscr O,\qquad \mathrm{div}F_\lambda=W_\lambda,\qquad F_\lambda(O)=1. \tag{W3}$$
此处无 $1/p^j$。O 值规范是张量在 O 处的单位值；可等价地用固定参数取首系数，因度数在 O 为零，两者相等。规范使代表唯一。改变 (W1) 的模 $n$ 提升可能改变 (W3) 的实际代表，本文对上面指定的提升证明全部式子；未以“除子模 $n$ 相同”断言两个代表是 $n$ 次幂。

外部物理 $v\in\mu_6$ 给 $[v]^*F_\lambda=vF_\lambda$，因为 $\lambda(vw)=v\lambda(w)$ 且 $O$ 值同。对原当地惰性 LT 的 $\sigma_d\in\Delta$，在固定所有驯标的未分歧底上 $\sigma_d F_\lambda=\bar d F_\lambda$，因为 $\sigma_d P_w=P_{dw}$ 且 $\lambda(d^{-1}w)=\bar d\lambda(w)$。$U_-$ 被此当地惯性固定。若换用原曲线而非 $E_1$ 写作用，须按 $\iota_\theta^{-1}\sigma\iota_\theta$ 运输。

令 $\mathscr K=\{U_-,F_\lambda\}$ 为具体 Milnor 符号模 $n$（亦用其 norm-residue 在 $H^2(L(E),\mu_n^{\otimes2})\otimes\mathscr O$ 的像）。$P_w$ 与 $T$ 支撑不交。乘法留数依次为 $U_-(P_w)^{\lambda(w)}$ 与 $F_\lambda(T_{c,u})^{-w_{c,u}}$；其它留数一。以下同源推前均为实际有限映射的 corestriction，与此留数按封闭点 norm 交换。

**第一个转移。** $b=17p^j$，置 $\mathcal B_\lambda=[b]_*\mathscr K$。$P_w$ 的像均为 $O$，其留数正是 (W2)。$[b]T_{c,u}=-[b]uQ_6$ 为六个不同小中心。在固定 $u$ 的中心写原 Miller $\psi_{T,102}$，除子 $102([T]-[O])$，在 O 取首系数一。$F_\lambda(O)=1$，Weil 互反给
$$ 102F_\lambda(T)=\sum_w\lambda(w)\psi_{T,102}(P_w) \tag{W4}$$
（乘法张量加法记号）。置 $U_u=102^{-1}\sum_c w_{c,u}\psi_{T_{c,u},102}$。$\sum_u U_u$ 与 $U_-$ 同除子；常数在 $B_\lambda$ 中由 $\sum_w\lambda(w)=0$ 消。$[v]^*U_u=v^{-1}U_{u/v}$ 模常数，从 $w_{vc,u}=v^{-1}w_{c,u/v}$、$[v]^{-1}T_{c,u}=T_{c/v,u/v}$ 得。$w\mapsto vw$ 给 $B_\lambda([v]^*U_u)=v^{-1}B_\lambda(U_u)$，故六个 $B_\lambda(U_u)$ 全部等于 $B_\lambda(U_-)/6$。所以每一小标留数分别为零。全域坏时 $\mathcal B_\lambda$ 无分歧。

**第二个转移保留整层野标及完整十七标。** 对每个 $a=dg\in A_j$ 取非零 $\alpha_a\in\mathcal O_K$，使 $\alpha_a\equiv a\bmod p^j,\ \alpha_a\equiv1\bmod102\mathcal O_K$。CRT 给出，每个 $[\alpha_a]$ 均可分且次数素于 $p,17$。置
$$ \mathcal D_\lambda=\sum_{a\in A_j}[\alpha_a]_*\mathscr K . \tag{W5}$$
对每一原 primitive $P_t$，其完整留数是 $\sum_{aw=t}\lambda(w)U_-(P_w)=B_\lambda(U_-)$。每一个 $T$ 仍为同一 $T$，留数为 $-|A_j| w_T F_\lambda(T)=0\bmod p^k$，因 $|A_j|=(p^2-1)p^{2k}$。没有压掉任何 $p^j$ 点或原物理 $17$ 标。还可指定 $\alpha_{dg}\bmod102$ 为仅依赖 $d$ 的任一单位：每个固定 $d$，原标被同一个置换搬运，而 $p^{2k}$ 个 $g$ 精确杀该组每个留数。各 $a$ 的 $p^j$ 剩余仍必须是 $a$。故在坏时 (W5) 也在全域无分歧。此处真无分歧充分条件 (W2) 实际又是 (W5) 无分歧的必要条件，从每一个 $P_t$ 即可读回；没有把这一个等价本身冒作新的坏类矛盾。

**从无分歧到严格的当地零。** $L$ 含 $\mu_n$，故两类均在 $\operatorname{Br}(E_L)[n]\otimes\mu_n(L)\otimes\mathscr O$。先沿 $O$ 截面剥下常数。由 $\operatorname{Br}(\bar E)=0$、$O$ 截面及 $\operatorname{Pic}(\bar E)=\mathbf Z\oplus E(\bar L)$，Hochschild–Serre 将余项单射入 $H^1(L,E)[n]\otimes\mu_n(L)\otimes\mathscr O$。在 $[\omega]^*$ 下几何非恒部的 $\operatorname{Pic}^0$ 由 dual $[\bar\omega]$ 作用。两类都来自 $[v]^*U_-=v^{-1}U_-$ 与 $[v]^*F_\lambda=vF_\lambda$ 的乘积，符号严格在 $\mu_6$ 下不变，实际推前与 $[\omega]^*$ 交换。$1-\bar\omega$ 可逆模 $p^k$，故两类已为全球常数。根本不必选择 $H^1(L,E[n])$ 提升。

在原 $p$ 位真分裂驯标记的未分歧底与 LT 塔的合成完备域 $L_v$ 上，$\Delta$ 保该位，$\mathcal B_\lambda,\mathcal D_\lambda$ 两者的外特征均为 $\bar d$。常数 $\operatorname{Br}(L_v)[n]$ 的 local invariant 在域自同构下不变，而紧贴的 $\mu_n(L_v)$ 的真实惯性角为 $N(d)=d\bar d$（Weil 配对）。取 $d\ne1\bmod p$ 即得两类在 $\operatorname{Br}(E_{L_v})[n]\otimes\mu_n(L_v)\otimes\mathscr O$ 完全为零。此处物理 $[v]$ 作用同 Galois $\sigma_d$ 不可合并。若 $L$ 另含冗余扩张，只需先在原射线、驯标及 $p^j$ 分点的合成作上述证明，随后任意限制。

特别对 $X\in E(L_v)$，在所有分母取值有定义处有
$$ \sum_{a\in A_j}\ \sum_{[\alpha_a]Z=X}^{\rm closed}\operatorname{Cor}_{L_v(Z)/L_v}\{U_-(Z),F_\lambda(Z)\}_n=0. \tag{W6}$$
在极上用无分歧延拓。第一个转移同样给以 $[17p^j]$ 的单个完整封闭纤维替代上式的零。若 $X=P_t+D$，$D$ 为驯挠点，(W5) 的每个逆像的 $p$ 分量恰 $P_{a^{-1}t}$，另有全部 prime-to-$p$ 根及 $[\alpha_a]$ 核。其所需当地扩张在原 $p^j$ 层之上未分歧，须保全部封闭点 corestriction，不能在更大的野层把 Hilbert 符号限制成零再除次数。对深非挠点，prime-to-$p$ 同源在形式群上的逆同样已在 $L_v$，另有完整驯核。这里得到的是有已知原留数和局部 Tate 角的真全局转移；从 (W6) 取到跨角 $e_\tau\tau_S^*U_-$ 的目标仍需进一步证明。

可核原典：A. Merkurjev 与 A. Suslin，Cohomology of Severi–Brauer varieties and the norm residue homomorphism，https://doi.org/10.1070/IM1983v021n02ABEH001793 。曲线的无分歧 Brauer 及赋值配对见 《The elliptic sieve and Brauer groups》§4.1–4.2 对 Grothendieck purity 的应用，https://doi.org/10.1112/plms.12520，另见 M. Çiperiani 与 D. Krashen，Relative Brauer groups of genus 1 curves，https://web.ma.utexas.edu/users/mirela/BrauerGroups.pdf 。


原典已核：Çiperiani–Krashen, *Relative Brauer groups of genus 1 curves*, Lemma 3.2及Theorem 3.5（印刷930–931页），给有理截面归零的无分歧Brauer类与H¹(Pic)的对应及逐点Tate专门化；Merkurjev–Suslin正文引言及§§9–11确证K₂/n到H²(μ_n^{⊗2})为同构。上述μ₆及当地Δ消去是本文在这些标准映射上的直接计算，不引用任何Sha消失结论。可读正文：[Merkurjev–Suslin](https://www.mathnet.ru/links/007ec9e219cd5ce7f872367fe011652e/im1657_eng.pdf)、[Bhakta–Loughran–Rydin Myerson–Nakahara](https://wrap.warwick.ac.uk/id/eprint/175726/2/Proceedings%20of%20London%20Math%20Soc%20-%202023%20-%20Bhakta%20-%20The%20elliptic%20sieve%20and%20Brauer%20groups.pdf)。

## 148. 真实互补Wiles双回路、首进位及不拆野权的完整迹

取已定 c-Frobenius 惰性好位 p=6n−1，3∤n。这个附加条件在原子列内仍允许无穷素数：原 E₁ 的 CM Hecke 导子在 δ 指数一，K(E[34δ])/K 的 3 处惯性只含 2 部。所有 λ_T 的平方扩张仍不会增加 3 次惯性，X_T 由固定 Dlogψ₁₀₃(T) 在原标记域。若保 θ=17^{1/6}，17≡−1 mod9 使其立方部分在 Q₃ 已分裂。故 K(µ₉)/K 的全分歧三次与旧固定域线性无交；令旧Frob仍c，新域取 p≡2或5 mod9，用Chebotarev。

写 q=p²,b=q−1，j=k+1，s_j 为真正原 π=−p 兼容LT点，u=s₁^{p−1}，u^{p+1}=p。n≡1或2(mod3)时分别取 e=1或2，κ=e b/3，κ≡2(mod6)。t=−1−e(p+1)/3。取真 L(P)=2/x([17]P)=(Dlog hδ([17]P))/51，在 O 整且零阶二，在 U+e′R 有简单极。Δ=µ_b 上投影 e_κ。真实
ξ_Q=exp_F(p u^t e_κ L(Q))， Q=P_j
属于本地形式群，因对数估值至少 1−e/3−1/(p+1)>1/4，严格高于LT收敛界1/b。采用 §123 中Wiles公式，所用 f_θ 是同一个原Coleman张量；原Euler及τ逆扭随BU、CM3搬运。log_F ξ_Q 对Δ的指数恰 (p−1)t+κ=−(p−1)，故是原反物理角的合法对偶。µ₆ 逐标记中只选 F⁻ 分量；未将F⁻改成外共轭的十七权。

### 148.1. 全部极仅需固定驯点的实际 p 级平移

令 H=ker(ζ↦ζ^κ)，阶 b/3。ζ↦v_ζ∈µ₃ 由 v_ζ²=ζ^κ 定，因 κ≡2(mod6) 是到µ₃的分裂满射，ζ/v_ζ遍历H、每点三次。L([v]P)=v²L(P)。所以
L_Q(P)=|H|⁻¹ Σ_{α∈H} L(P+([α]−1)Q)
精确满足 L_Q(Q)=e_κL(Q)。在每个T=U+wT₀有 L_Q(T)≡w² mod s_j。其所有新极仅 B+(1−[α])Q，其中 B=U+e′R,e′=±1。没有另添非p分点。

固定 Q 时 F⁻L_Qω 为第三类微分。乘积的极集不相交，各新位的实际位数可分别核：原T的剩余是 m_T |H|⁻¹Σ_α L(T+([α]−1)Q)，在 B+(1−α)Q 的剩余则 −(e′/17)|H|⁻¹F⁻(B+(1−α)Q)。[p^j] 把后面全部送到 [p^j]B，当所用Q随真实外Frob搬运时也保持。这两个全位列表是在同一源上，F⁻的[17]迹零、L_Q在[17]核平移下不变，故乘积的[17]迹零，不含自由全纯修正。真正Wiles域迹同时搬运 Q，不能以固定Q的[p^j]曲线推前代替。

### 148.2. 真双回路及一次进位的首位

在 φ_j/Φ 的完整 Galois 迹中同时搬动两输入。取实两个坐标 z_i:Γ_j→Z/p^k，采用固定整代表0,…,p^k−1和对应的实际主单位基，v 坐标描述源模p^k的野逆Tate权与P_α(z(v))（总度≤2，可用二项式，2单位）。令 r,s 分别为源和测试在野群的坐标。则 v=r/s。在两个驯指标 a,c∈Δ 上，源和指数 a^{1−p}、测试指数 c^{−κ}，两者已经分别全和。确实把外迹的指标d,g，源的指标ζ,v和测试的h∈H换为a=dζ,c=dh,r=gv,s=g；d^{(p−1)t}ζ^{1−p}=a^{1−p}c^{−κ}。|H|与归一项相消。剩余相依精确在 v=r/s 的实野权，不可预先令两处同一个17标记。

两个整代表坐标满足
z_i(r/s)=z_i(r)−z_i(s)+p^k E_i(r,s)，E_i=1_{z_i(r)<z_i(s)}。
实际 v/bar v 的乘法提升与 [r/bar r]/[s/bar s] 差在 p^{k+1}，因为实际指数是以 1+pO 为底的两真幂。Wiles归一含单位乘 p^(-k)u^t。这说明 P_α 的一次 p^k 进位须实际估价，双进位在全 p^k 读者亦须保留。

在本 ξ 的首剩余格，一次进位最终消去。固定 r,s 的每个低 k−1 位，最后两坐标合成 R,S∈F_q。一个 E_i 的最高位部分为 1_{R_i<S_i}+1_{R_i=S_i}E_i(low)。小于指示在Fp两元的总次数≤p：选整数代表 A,B，q₀(X)=(X^p−X)/p modp 用degree≤p−1多项式插值，将(C modp)按代表读；则
1_{A<B}=((A−B)^p−A^p+B^p)/p+q₀(A)−q₀(B)−q₀(A−B) modp。
相等指示次数p−1。在总度≤2的P_α内一次进位再乘最多一个一次坐标；k>1时其模p仅用低位，k=1时仍总次数≤p+1。每个 Fp 线性投影 R_i、S_i 是各自 R,R^p 或 S,S^p 的线性组合。因此模p的权是 R,S 的总次数≤p(p+1) 的多项式。将系数及 R,S 的幂作Teich提升，误差 p 整。

改变最深位时真实 Q 参数变为 F(s_Q,[R′]s₁)，其中 R′ 是固定非零 k 标量乘 R 的真线性识别，且Q自身坐标依赖低位和驯位。对 f⁻,L 采用其在O的实际整级数，在 F(s_Q,Z) 按 Z 展开系数都整，同理测试S。对最高 R,S 各自的完整Teich和，幂正且非 b 倍时严格零，幂0对应 q，已有2位。因此任何仍可能的 Taylor 格 i,l 须 i+l≥2b−p(p+1)=q−p−2，并带 s₁^{i+l}。合并误差 p 后，完整一次进位和的估值 ≥(q−p−2)/b。再乘 u^t，其估值仍严格正。Tate乘法修正 p^{k+1} 也严格正。二次进位在此首格有额外 p^k，乘 u^t后同样严格正，无需作未付的全精度删除。

因此只能在共同剩余域的首格把 P_α(z(r/s)) 展为两个独立野矩的有符号乘积之和。原Wiles坐标属于Φ，首格就是其 modp；没有称这些留在 Φ_j 的个别矩相差 pO_{Φ_j}。本计算解释了何以在L_Q(T)保到原G时，实际首位却尚不直接产生F⁺(O)。更高归一位保持一次和双进位与两真实嵌入，不能用首格的估价将它们全部略去。

### 148.3. 不拆野进位的恰当整迹

保持完整 Wiles 外和。固定源和参考的驯因子 a,c∈Δ、实野比 v∈Γ_j。以 P=[av]Q_j、Q′=[c]Q_j，选实际 α∈O_K 在 p^j 等于 c/(av)，在 34δ 等于1；这些同余相容，α素于p且使 Q′=[α]P。随着真正外域迹的 g 遍历Γ_j，gP 遍历 [π^k] 的整个纤维 [π^k]⁻¹([a]Q₁)，gQ′=[α]gP。因此完整一次和的精确值是
Σ_{g∈Γ_j} F⁻(gP)L(gQ′)=π^k H_{α,k}([a]Q₁)，
H_{α,k}ω=[π^k]_*(F⁻(P)L([α]P)ω)。
这是特征零微分推前的链法则，π^k 的单位与符号绝对保留；它准确抵掉 Wiles 正则化 p/π^{k+1} 中的 k 次分母，留 p/π=−1 及 u^t。P_α、真 v/bar v 与两个外嵌入都在外和原位。没有取 [α] 的未选分支，亦无用整数代表减法取代真实群运算。

H_{α,k} 在整个原 O 管上整。原F⁻极T的 2 分量非零，L∘[α] 的极点处[17α]P=±R，两集合在特殊纤维仍互不相交且内部有限 étale。目标水平极集取 [π^k] 的相应像，仍避开O，且彼此余点可按该 radicial 特殊同源分开。有限平坦同源对相对对偶化微分的迹，扭上该目标有效 Cartier 除子，给出整推前：源极除子不超过目标极除子的完整拉回，故原整第三类微分属于所需的迹定义域。在特征零这正是上式的通常微分推前。也可按各目标真留数与[17]零迹定它。虽然 α 的具体 CM lift 可很大，H_{α,k}([a]Q₁) 的真值只依其在 p^j 的剩余与实际源、参考。

用同一α≡1 mod34δ，F⁻·(L∘[α])ω 保原标记极的留数恰等 F⁺ω。令 J^αω=F⁺ω−F⁻(L∘[α])ω，则 J^α 只余 [17α]⁻¹(±R) 的简单极，且 [α]_*(J^αω)=J₂ω，因为两原 CM 张量在 α 的真微分推前都是本身，投影公式保 L。又 [π^k]_*(F⁺ω)=F⁺ω，所以传到真实外和后的 H_{α,k} 为 F⁺−[π^k]_*J^α 的完整不变微分系数。由于每个 c 选择同一条 α≡1 mod34δ，裸 F⁺([a]Q₁) 不含 c，Σ_{c∈Δ}c^(−κ)=0；这项在真实全测试中严格消失。变换不同6处的α相位产生的纠正必须由同一补项同步支付。

移后极的剩余还可不求特征零大阶导数：在被 [17α] 送至 e′R 的各 A，J^α 留数与 F⁻(A)/(17α) 成正比（以 [17α]A=e′R 写，J^α 留数为 −F⁻(A)/(17α e′)）。这些 p′ 挠点在好模型上属于未分歧扩域，算术 q-Frobenius 在其上准确等于 [−p]，因为两个自同态在特殊纤维相同且p′挠约化单射。因此[π^k]_*在 A 的留数由 F⁻(σ_q^(-k)A)=σ_q^(-k)F⁻(A) 严格给出，所有固定原相位在Φ。重建核函数的位置 A 也具真实 Frobenius 轨道，不能把这个差项的整迹当成任意 Frobenius coboundary 的无条件零。

## 149. 保持原十七χ²的零驯角探针及全部低极补偿

沿§§143–144的同一真单位，令 F⁻ω 为原 E₁₇ 的反角色分量，真17乘法 Gauss 在 U 上与 barχ(U) 成正比。目标 F★ω 的留数在同一点 U+wT₀ 相比 F⁻ω 多 χ²(U)，小六挠型保持 w⁻¹；这是 §144的T₁₇V₋/(̄κJ) 同一单位按原留数单位重定，Dlog F★ 的记号在本篇统一写为 F★ 本身。由已证 §142的(J12)及§144的(K1) 的真实 E₁₇⁵ 正分量原点值，C(F★ω)(O)/ω(O) 非零，在所用 c 位为 p 单位（排固定有限素数）。本篇追求的就是这一实际相反十七相位，而不是同时共轭两个位置。

### 149.1. 固定物理函数与真实底层

对纯十七本原 U，x([2δ]U)³ 的 48 个 µ₆ 轨道值互异，χ²在每轨常值。取唯一 deg≤47 的固定多项式 B 插值 B(x([2δ]U)³)=χ²(U)，置 L(P)=B(x([2δ]P)³)。它对 µ₆ 不变，只在十二个 E[2δ] 点有极，阶 d≤282。所有系数在旧固定标记域，c 子列的本地Φ包含它们，排有限分母。p>300并避原异常。对原 T=U+wT₀ 准确 L(T)=χ²(U)。原 [17] 范数角在 L 中不是标准Euler源，本段只把其物理值作为合法LT测试的对数。

严格LT第一点 q₁，s₁^b=p，b=p²−1，u=s₁^{p−1}，e₀=(1/b)Σ_{c∈µ_b}[c]。在每层 Q_j 的单位输入可取 ξ_j=exp_F(p u⁻¹ e₀L(Q_j))。其对数具有互补真Δ角−(p−1)。即便L在O有极，其形式 Laurent 负阶皆 >−b，故全Δ平均消去全部负幂，e₀L(Q_j)整。所用log深度至少1−1/(p+1)>1/b，Wiles有效。本节先取 j=1。在该层原 bad 给 §112 的整 Kummer p³ 消失；Wiles 对 E[p] 的本式只读取其模p，不能凭 π^-1 宣称已经利用多出的两位。

去除完整外单位、固定外嵌入及一个绝对无关的符号，实际 Wiles 读数为
W₁=u⁻¹ e_{p−1}F⁻(Q₁)·e₀L(Q₁)∈O_Φ。
e_{p−1} 的系数 a^{1−p}/b，物理微分是原不变 D，所以这个角作用于函数 F⁻。原坏迫 W₁≡0 modp，事实上已有秩二的低零也给这个首位。真相反位
R★=u⁻¹e_{p−1}F★(Q₁)≡[s^{p−1}]F★(P(s))≡(C(F★ω)(O)/ω(O))^p modp
是已证 p 单位。最后用惰性严格 ℓ′≡1 及原两嵌入实际Cartier，不同时共轭 χ² 标签。

### 149.2. 每个余位的完整函数式

逐 a,c∈µ_b 取实际 CM 整数 α≡c/a modp，α≡1 mod34δ，且取α素p。使 L([c]Q₁)=L([αa]Q₁)。定义
J^α(P)ω=F★(P)ω−F⁻(P)L([α]P)ω。
每个原T上两项的简单极残数相等，故 J^α 只可在 E[2δα] 有至多 d 阶极；在 O 原 F⁻ 起四阶，故实际甚或较低。与§143的bδ 不同，这个固定L只具有 E[2δ] 平移不变性，因此此 J^α 未主张 [17]迹零、纯 dlog 或没有全纯常数。其完整函数已由上式定常，标记中无需扔掉任何低极。于是
u⁻¹ b⁻² Σ_{a,c}a^{1−p} J^{α(c/a)}(aQ₁)=R★−W₁≡R★≠0 modp。
这是同一原17χ²的真非零补偿，包括高阶主部和常数。CRT选择虽可改变整函数，在待取的具体 aQ₁ 的值相同。

若希望把极严格留在原12个盘而不用辅助α，可用真实p平移。在 P=aQ₁ 处令
L_a(P)=b⁻¹Σ_{c∈µ_b}L(P+([c]−[a])Q₁)。
则 L_a(aQ₁)=e₀L(Q₁) 对每个 a 正好相同，新极均在 S+([a]−[c])Q₁，S∈E[2δ]。在原T处只得 L_a(T)≡χ²(U) mod s₁；要进入 u⁻¹ 精确首位必须保经 a^{1−p} 全投影后的 p−1 格，不能以 mod s₁ 的近似替代。全函本身仍可取 F★−F⁻L_a，前述有限读数等式逐 a 完全相同，原T剩余此时不再恰零，必须连同原12管的全部主部一起支付。

### 149.3. 高层的计数与边界

在 j=k+1 的原BU用全部野权、原Tate、两嵌入。§148的完整联合野迹仍可按 [π^k] 的全纤维推前再除 π^k。对这个零角L，CRT代表的原primitive F★ 部分在测试c的全和内保留，但还乘 Σ_{v∈Γ_j}(v/̄v)P_α(z(v))，本项的野重数不能删去；与 j=1 不同。第 n 阶主部随 [π^k] 微分推前在物理线性 z 参量确乘 π^{k(n−1)}，但新增各极可能同像而且全纯定常仍须核；在余下 u⁻¹ 前不能逐项声称完整 p^k 消失。§112 的底层 p³ Kummer若要用足三位，须另用真实整除/Artin高精度读者或升层并保原野计数，不能把刚得到的模p非零补偿称为矛盾。

## 150. 首层整弦除p、四十八留数及固定第八矩的真深点

**状态：本节所述恒等式与边界均已证明；不宣称主无穷素数结论。**

取惰性 $p>300$ 的原 $c$-Frobenius 子列，$p\equiv-1\pmod{102}$，排几何模型与固定插值中的有限个例外。置 $q=p^2$, $b=q-1$, $\Delta=\mu_b$，$Q=Q_1$ 是原第一层 LT 点；$L$ 为第一层与分裂驯标记域的合成，或其原 $p$ 位完备域，$\mathscr O=\mathcal O_{K_p}$ 作外系数。每一 $d\in\Delta$ 取真 Teich 而非只取模 $p$，$P_d=[d]Q$，$\lambda_d=\bar d^{-1}$。沿§147的 (W1)–(W6) 的物理 $U_-$ 及 $T_{c,u},w_T$。R1067 §112 的首层原类直接给
$$ B_\lambda U_-:=\sum_{d\in\Delta}\lambda_d U_-(P_d)\in p^3(L^\times\otimes\mathscr O)\quad\text{在原 }p\text{-进Kummer意义下}. \tag{X1}$$
该式在每次需要的有限系数商读取，毋需假设 $\mu_{p^3}\subset L$。

令 $W=\sum_d\lambda_d[P_d]$。$W$ 的度为零，两个几何 CM Abel 分量为零及 $bQ$ 的相应外分量；后一项恰为 $p$ 阶。整主的是 $pW$。以各 Miller 在 $O$ 处的首系数一规范
$$ F=\sum_d\lambda_d\psi_{P_d,p},\quad\mathrm{div}(F)=pW,\quad F(O)=1. \tag{X2}$$
以下乘法张量用加法记号。$[v]^*F=vF$ 对 $v\in\mu_6$；当地 $\sigma_d F=\bar d F$。取 $\mathcal S=E[2\delta]$ 的原十二个标记。对 $S\ne O$ 令 $N_S=\mathrm{ord}(S)$，$g_{Z,S}(P)$ 为除子 $[Z]+[S]-[Z+S]-[O]$ 的弦线除以穿过 $Z+S$ 的竖线，定 $P=O$ 处首系数一。在特殊点取其有理函数延拓。定义
$$ H_S=N_S^{-1}\sum_d\lambda_d\psi_{S,N_S}(P_d),\qquad G_S(Z)=\sum_d\lambda_d g_{Z,S}(P_d),\qquad D_S=H_S-G_S. \tag{X3}$$
$S=O$ 时直接取 $D_O=0$。在一般 $Z$ 与 (X2) 逐个作乘积互反，$O$ 的共同首系数及 $(-1)^p$ 由 $\sum_d\lambda_d=0$ 消去，得到 $F(S)=pH_S$ 和
$$ \tau_S^*F-F=pD_S,\qquad
\mathrm{div}(D_S)=\sum_d\lambda_d([P_d-S]-[P_d]). \tag{X4}$$
故 $D_S$ 是带固定常数的全函数，无需选择不定的 $p$ 次根。两点同极时可先取一般点证函数恒等，专门化时在有理函数中合并公共因子，不能分别代入零与极。$[p]_*F$ 的除子为零；推 (X4) 给 $p[p]_*D_S=0$。$[p]_*D_S$ 只能为常数 $p$ 挠，$D_S$ 的当地 $\Delta$ 角为 $\bar d$，常数 $\mu_p$ 的角却为 $d\bar d$，所以实际上
$$ [p]_*D_S=0. \tag{X5}$$

记 $x_3(Z)=x([2\delta]Z)^3$，它是实际 $E[2\delta]\rtimes\mu_6$ Galois 商，次数 $72$。先保持四十八个值 $r_c=x([2\delta]U_c)^3$，$c\in\mathbf F_{289}^\times/\mu_6$。原反测元乘法像 $\mathscr K=\{U_-,F\}$ 有物理 $\mu_6$ 不变性。置
$$ C=(x_3)_*[p]_*\mathscr K,\qquad
 C_1=\frac1{12}(x_3)_*[p]_*\sum_{S\in\mathcal S}\{\tau_S^* U_-,D_S\}. \tag{X6}$$
两者先在 $K_2^M(L(t))\otimes\mathscr O$ 中取，$t=x_3$。$\sum_S\tau_S^*U_-$ 同时是常数与非平凡 $\mu_6$ 角，故为零。把 $x_3$ 的全十二平移施于 $\mathscr K$，用 (X4) 得 $\sum_S\tau_S^*\mathscr K=p\sum_S\{\tau_S^*U_-,D_S\}$。$[p]$ 置换 $\mathcal S$，$x_3$ 杀这些平移。故整 Milnor 符号中严格有
$$ C=pC_1. \tag{X7}$$
由实际弦式给的 $C_1$ 在除 $p$ 以前已经确定。

$\partial_{P_d}\mathscr K=p\lambda_d U_-(P_d)$；$\partial_T\mathscr K=-w_T F(T)$，其它处为零。逐 $T$ 的 Weil 互反给 $F(T)=p\sum_d\lambda_d\psi_{T,102}(P_d)/102$。$[p]T=-T$，$x_3(-T)=r_c$。于是将 $\partial C$ 除以 $p$ 的候选为
$$ R_r=-\frac1{102}\sum_{T:\ x_3(T)=r}w_T\sum_d\lambda_d\psi_{T,102}(P_d),\qquad R_\infty=B_\lambda U_-. \tag{X8}$$
$(X7)$ 还须排除 $p$ 挠留数才可断言这就是 $\partial C_1$。在 $r,\infty$ 上，$R_r,R_\infty$ 以及 $(X6)$ 的真实留数都有角 $\bar d$，而原真标记域处的 $\mu_p$ 有角 $d\bar d$，故消 $p$ 合法。其他点也须检查，不能因它们或许不被 $\Delta$ 单点固定而消 $p$。由 (X4)，$\mathrm{div}(\tau_S^*U_-)$ 在 $T-S$，$\mathrm{div}(D_S)$ 在 $P_d-S,P_d$，三者经 $x_3\circ[p]$ 只到 $r$ 或 $\infty$。无额外留数。因此 (X8) 完全成立；全乘积互反给 $\sum_r R_r+R_\infty=0$。

Bass–Tate 的 $K_2^M(L(t))$ 留数列给
$$ C_1(t)=\sum_r\{R_r,t-r\}+C_{1,0} . \tag{X9}$$
$\infty$ 处必须保 (X8)，也可直接由 $\mathrm{ord}_\infty(t-r)=-1$ 检查。以 $1/t$ 为参数，(X9) 的有限部分定义所写常数。当地取模任意 $p^k$，$H^2(L_v,\mu_{p^k}^{\otimes2})$ 的 local Tate 对偶为 $H^0(L_v,\mathbf Z/p^k(-1))$，其残余惯性角是 $N(d)^{-1}$，故常数本身只容 $N(d)$，(X9) 的 $\bar d$ 强制 $C_{1,0}=0$。该论证没有假定第一层含 $\mu_{p^k}$；即使在同态之下只保留 norm-residue 模 $p^k$ 的像也已足够。从 (X1) 得坏时 $R_\infty=0\bmod p^3$。以同一个固定 48 点插值 $B(r_c)=\chi(c)^2$ 取 $\sum_r B(r)R_r$（有效系数是 $\mu_3\subset\mathscr O$ 的真 Teich），就是原第一层逆 Tate 所读对跖十七角色单位的负值，与已核原 $E_{17^5}$ 正参考仅差§144的 (K1) 规范的非零单位。原目标值的模 $p$ 非零来自同一单位外共轭的一阶 CW，已经在首层（规范形式展开有线性单位系数，$\Delta$ 投影保留它）。此模 $p$ 非零不从坏条件推出。相反，(X9) 是一个有真实非零余数的显式类，不能因坏时 $\infty$ 留数消失就删去其余四十八处。

在 $t=x_3(Q_m)$，$Q_m$ 是原相容的 $p^m$ 生成点，$x_3$ 的逆像严格为 $S+[u]Q_m$；继续拉回 $[p]$ 得 $S'+[u]Q_{m+1}+E[p]$（若用 $\pi=-p$ 原塔，相应同时将 $u$ 换成 $-u$）。因此 (X6) 与 (X9) 把完整 48 极式与只在十二盘原后一野层上的实际弦/Hilbert 和相等。这里须按封闭点取 corestriction，在 $L_{m+1}$ 中先取 restriction 再除 $p^2$ 会丢失全部模 $p^2$ 信息。(X5) 是真实 relative norm 核条件，仍待将其三阶野差与原 BU 局部截断直接配对。如果先经插值 $B$ 映到三个值，会加入 $B$ 的其它逆支；本文 (X6)–(X9) 保留 $x_3$ 的全部真实单独标记。

还可将十二弦合回一个规范二因子。令 $K=12^{-1}\sum_S\tau_{-S}^*D_S$。因 $x_3\circ[p]$ 对 $\mathcal S$ 平移不变，
$$ C_1=(x_3)_*[p]_*\{U_-,K\},\quad 12pK=12F-\sum_S\tau_S^*F,\quad \mathrm{div}(K)=W-12^{-1}\sum_S\tau_S^*W. \tag{X10}$$
$K$ 的物理 $\mu_6$ 角为 $+1$（(X3) 逐项或对 (X10) 的 $p$ 倍取角，再以当地 $\bar d$ 排除 $\mu_p$），其当地 $\sigma_d$ 角为 $\bar d$。故 $[p]_*K=0$，也有 $\sum_S\tau_S^*K=0$。两者若先由除子或 $p$(X10) 得到常数，再用几何非平凡角或外 $\Delta$ 去掉 $p$ 挠。没有变更 (X3) 的规范。

第一层 $L_v$ 仅含 $\mu_p$ 时，常数 $H^2(L_v,\mu_{p^4}^{\otimes2})$ 仅阶 $p$，因此未除的 $C=pC_1$ 的所有 $L_v$ 点值自动为零；函数域的四十八个 $pR_r$ 仍可非零。除后 $C_1\bmod p$ 是 (X6) 指定的整类的约化。此外即使已除 $p$，$t=x_3(Q_m)$ 仍被 $\mu_6\subset\Delta$ 的真实 Galois 作用固定。每个 $r$ 在未分歧底上，也固定。于是单个 $\{R_r,t-r\}$ 的 $\mu_6$ 角为 $\bar v$，当地目标的角为 $N(v)=1$，故在这些指定同余盘中心各项已逐项为零。深点 $t=x_3(Q_m+D)$ 只有在 $D$ 打破该稳定子时才是新的标量测试；所需实际三阶相对野差和 (X10) 的第二单位仍在场。

### 150.1. 保留四十八余数的明确深点非零检验

仍在第一层当地域 $L_v$，取 $\pi=s_1$，$v_\pi(\pi)=1$，$e=v_\pi(p)=p^2-1$；允许驯标的未分歧扩域。记 $N=p^2+p-1=e+p$。固定 $B(r)=\chi(c)^2$ 的原插值余数，置 $R_*=\sum_r B(r)R_r$。按 (X8) 及§144的 (K1)，$R_*$ 在 $L_v^\times/(L_v^\times)^p$ 的单位第一分次外张量中非零。为核所用精度，先对原外系数取非平凡嵌入；其 $e_\tau$ 物理单位在原点的一阶 CW 为已证非零的 $-6\kappa^{-1}J_{\bar\chi}(Q_6)$ 乘固定单位。物理 $[a]Q_1$ 的第一层线性项为 $a\pi$，$\sum_a a^{-1}a=b\not\equiv0\pmod p$。单位 $p$ 次幂没有 $\pi^1$ 项；将外嵌入复原保持单位分次。这给所说的第一分次，强于只知道某个高阶点值非零。

真局部 Hilbert 配对在 $\mathrm{gr}^1\times\mathrm{gr}^{N}$ 的左根为零。可直接核：$A=1+c\pi$，$c$ 为单位；$\alpha^p=A$、$\beta=\alpha-1$ 给由 Eisenstein 多项式生成的全分歧循环 $p$ 次扩张，其 $\beta$ 是统一元。任一非平凡 $\sigma$ 的 $\sigma\beta-\beta=(\zeta-1)\alpha$ 的扩张域整数赋值为 $p e/(p-1)=N+1$，故唯一 ramification break 为 $N$。局部 Artin 互反与上编号给相应特征在 $U^N$ 非零并杀 $U^{N+1}$。若 $A\in U^2$，同一 Hilbert 单位滤过给其与 $U^N$ 配对零（亦可用 $U_i,U_j$ 在 $i+j>pe/(p-1)$ 时正交，Fesenko–Vostokov, Local Fields and Their Extensions, Ch. I §5.7及Ch. VII §4，https://ivanfesenko.org/wp-content/uploads/2021/10/vol.pdf ）。这里也可不用显式互反公式而直接支付所需正交界：对 $v(A)\ge i,v(B)\ge j$，Steinberg 关系给
$$\{1+A,1+B\}=-\left\{1+\frac{AB}{1+A},-A(1+B)\right\}.$$
若 $i+j>pe/(p-1)$，右侧第一单位的 $\exp(\log(\cdot)/p)$ 收敛，故为实际 $p$ 次幂。取 $i=2,j=N$ 即得本文正交；下文深度误差均由同式处理。因此作为 $\mathbf F_p$ 向量空间的第一分次嵌入 $\mathrm{Hom}(\mathrm{gr}^N,\mu_p)$，张量外域仍单射。可取一个实际 $\xi\in\pi^N\mathcal O_{L_v}$，使
$$ \{R_*,\exp(\xi)\}_p\ne0. \tag{X11}$$
$\exp,\log$ 在此深度互逆。

设 $\eta=1/t=1/x_3$。在原形式参数 $s$ 上 $\eta(s)=c_0s^6(1+O(s))$，$c_0$ 是单位，$[2\delta]$ 在微分上为单位。选 $48$ 个严格 Teich 标号 $a$，使其 $a^6$ 的剩余互异，故 $\eta_a=1/x_3([a]Q_1)$ 的赋值皆为 $6$，各差 $v_\pi(\eta_a-\eta_{a'})=6$。令
$$ M_{ar}=\frac{r}{1-r\eta_a}=\frac1{r^{-1}-\eta_a}. $$
固定四十八个 $r$ 非零且模 $p$ 互异（排固定有限素数）。此 Cauchy 矩阵的逆元每项的 $\pi$ 分母至多 $6\cdot47=282$：以 $J(X)=\prod_r(r^{-1}-X)$ 将 $\sum_r x_r/(r^{-1}-X)$ 化成 $J$ 分母上的次数 $\le47$ 多项式；$J(\eta_a)$ 为单位，在 $48$ 个 $\eta_a$ 作 Lagrange 插值只除 $\prod_{a'\ne a}(\eta_a-\eta_{a'})$；最后在 $r^{-1}$ 回收残数只除 $r^{-1}-r'^{-1}$ 的单位。对每个 $r$ 取实际向量
$$ M^{\rm t}(\delta_{a,r})_{a}=-\xi\,e_r,\qquad v_\pi(\delta_{a,r})\ge N-282. \tag{X12}$$
$(X1)$ 使 $R_\infty=0\bmod p$，所以 (X9) 的 $\eta$ 分母项消失。在这些深度，$1-M_{ar'}\delta_{a,r}$ 与 $\exp(-M_{ar'}\delta_{a,r})$ 的比为 $p$ 次幂：对数误差赋值至少 $2(N-282)>N+1$，而 $U^{N+2}\subset (L_v^\times)^p$ 由 $p$ 进指数。由 (X12) 逐 $r'$ 合并，并保 $B(r)$ 为外系数，得精确非零读数
$$ \sum_{r,a}B(r)\Big(C_1\!\left(\frac1{\eta_a+\delta_{a,r}}\right)-C_1\!\left(\frac1{\eta_a}\right)\Big)
 =\{R_*,\exp(\xi)\}_p\ne0. \tag{X13}$$
这里在当地 $K_2/p$ 或同一归一的 Hilbert 符号中读取。每个基点项已由 $\mu_6$ 稳定子分别为零。(X13) 先独立变更各盘的真实深物理输入，后在外部合并 $B(r)$；未将外系数的非平凡嵌入当作可随意移到物理数域的乘法。

每个新 $\eta$ 都来自 $[a]Q_1+D_{a,r}$ 的原小盘。事实上若 $s=s([a]Q_1)$，$\eta(s(1+h))/\eta(s)$ 的 $h$ 导数模 $\pi$ 为 $6$，Hensel 逆给 $v_\pi(\Delta s)\ge v_\pi(\delta_{a,r})-5$；形式群减法有单位线性系数，故 $v_\pi(D_{a,r})\ge N-287=e+p-287$。$p>300$ 时这严格大于 $e+1$，在 height-two LT 的 $v_\pi>1$ 对数等距域中有同域实际解 $[p]d_{a,r}=D_{a,r}$，$v_\pi(d_{a,r})\ge p-287>1$（在原 tower 若取 $[-p]$ 则同时纠正符号）。所有原后继分点正是 $S+[u]([a]Q_2+d_{a,r})+E[p]$。$d_{a,r}\in L_v$ 被相对 $\Gamma_1$ 固定，无额外野扩张。若同时假定坏 $p$，(X13) 说明在这些原十二盘加真实深偏移的完整 (X10) 中至少一个 Hilbert 和非零。要以此排除坏 $p$，仍必须由原 BU 的三阶野约束证明这个已明确的整组合为零。

### 150.2. 原整 $\Delta$ 上的 Fourier 读者及固定第八矩

仍用 $b=p^2-1$，$\pi=s_1$。原 $c$-Frobenius 的 $p$ 位可取标记的未分歧底 $\Phi=K_p$、残域 $k=\mathbf F_q$：$[-p]$ 在 $E[102]$ 上为一，$\theta^6=17$ 在 $\Phi$ 中有原运输所需根。$\mu_6$ 的物理不变性和严格 LT 参数给 $\eta(P(s))=h(s^6)$，$h\in\mathcal O_\Phi[[Y]]$，$h(0)=0$, $h'(0)$ 是单位。在全部真 $a\in\Delta$ 上设 $\eta_a=h((a\pi)^6)$，对 $0\le m\le47$ 置
$$ D_m(r)=\frac1{b\pi^{6m}}\sum_{a\in\Delta}a^{-6m}\frac{r}{1-r\eta_a}.
 \tag{X14}$$
$D_m(r)$ 属未分歧底的整环。事实上令 $r/(1-rh(Y))=\sum_{n\ge0}d_n(r)Y^n$；各系数整，$d_n(r)$ 为最高次数 $n+1$、首系数 $h'(0)^n$、且无常数项的 $r$ 多项式。精确 Teich 正交在 (X14) 只留 $n\equiv m\bmod(b/6)$，故 $D_m(r)=d_m(r)+\sum_{i\ge1}d_{m+i b/6}(r)\pi^{ib}$；$\pi^b=p$（若固定相容尺度给单位倍数，整性及以下模 $\pi$ 不变）。$D_m(r)\bmod\pi=d_m(r)\bmod\pi$。因此四十八行在四十八个 $r$ 上可逆，又能以全 $\Delta$ 的纯 $a^{-6m}$ 代替 (X12) 所挑的四十八点。需要 (X13) 的逐个 $r$ 孤立时，用这张整可逆矩阵的逆，再令各单角扰动为 $-\xi\,c_m (a\pi)^{-6m}/b$；由 (X9) 的深度线性，它们可以分别求值后合并，最大损仍为 $282$。

现不用四十八列的全部。为避免混淆内外作用，设 $m_\sigma:k\otimes_{\mathbf F_p}(\mathscr O/p)\to k$ 为 $z\otimes c\mapsto z\bar c$ 的**分次读者**。$r$ 在以下固定代数矩中是物理点的坐标。$m_\sigma(\mathrm{gr}^1R_r)$ 可从原 $T=U_c-uQ_6$, $w_T=-\bar u\bar\chi(c)$ 逐项读出。其固定 $r$ 组的 $\sum w_T=0$，因此各 $\psi_{T,102}$ 在 $O$ 的公极消失；有限对数微分为 $-102X_T$，来自 $D\log\psi_{T,102}=102(X(P-T)-X(P))$。外共轭使 $w_T$ 变 $-u\chi(c)$、$\lambda_a$ 变 $a^{-1}$，物理点与坐标不动，$\sum_a a^{-1}a=b$。设 $\Omega_s=(\omega/ds)(0)$（原 $s$ 与物理不变微分尺度），则
$$ m_\sigma(\mathrm{gr}^1 R_r)=
   -b\,\operatorname{red}(\Omega_s)\sum_{c:\ r_c=r}\chi(c)g(U_c)
   \quad\text{于 }k.
 \tag{X15}$$
此式中 $\operatorname{red}(\Omega_s)$ 仅记 $\Omega_s$ 的剩余，非外共轭，固定非零尺度。$X$ 是原规范的完成 zeta，$g(P)=\sum_{u\in\mu_6}u X(P-uQ_6)$；$\sum u=0$ 使这是真亚纯椭圆函数，按 $[v]$ 换标见 $\mu_6$ 不变。在 $P=O$ 有 $g(O)=-6X(Q_6)$。$Q_6=S-R$，$S=(-\omega,0)$、$R=(0,1)$，各自由 $-1$ 或 $\omega$ 固定得 $X(S)=X(R)=0$；完成 zeta 的真实加法给 $X(Q_6)=1/x(S)=-\omega^2$。$g$ 在 $uQ_6$ 仅有单极，在 $Q_6$ 留数系数为 $1$，$D(x^3)(Q_6)=72\omega^2$。故整个函数是
$$ g(P)=6\omega^2+\frac{72\omega^2}{x(P)^3-8}
       =6\omega^2\frac{x(P)^3+4}{x(P)^3-8}. $$
特别固定代数数
$$ M_8=\sum_{c\in\mathbf F_{289}^\times}\chi(c)\,x([2\delta]U_c)^{24}g(U_c)\ne0. \tag{X16}$$
可在固定素处 $17$ 手证：选满足原 $\chi(c)=c^{48}$ 的剩余嵌入，严格 LT 第一层参数 $s(U_c)=[c]\varpi$，$\varpi=s(P_{17})$。原 $E_1$ 在 $17$ 好约化，$x$ 在 $O$ 的二阶极首系数为单位，$[2\delta]$ 的微分为 $17$ 单位。故 $x([2\delta]U_c)^{24}$ 为 $s(U_c)^{-48}$ 乘一个与 $c$ 无关的固定首单位。$g(O)=6\omega^2$ 亦为 $17$ 单位。用 $\varpi^{48}$ 清最低阶后每项的剩余都等于同一非零数，$288\not\equiv0\pmod{17}$。如此证明的是真 $M_8$，不对 $p$ 做计算。其在所用 $c$ 射线处除固定有限集外均为单位。

说明如何在 (X14) 中用**物理**的 $r^8$，不擅将 ${\chi^2}$ 或未分歧数移到张量的另一边。记 $B_\mathrm H(x,y)$ 为 gr$^1$ 与 gr$^N$ 的真实模 $p$ Hilbert（给 $\mu_p$ 取同一基）。对 $a\in k^\times$，真实 Teich 在两分次的作用为 $a,a^N=a^p$，在目标上为 $a^{p+1}\in\mathbf F_p^\times$。于是
$$ B_\mathrm H(a x,y)=a^{p+1}B_\mathrm H(x,a^{-p}y)=B_\mathrm H(x,ay).
$$
这证明 **两物理分次** 上 $k$ 的标量自伴，仍让外系数保持在外。由 (X15)–(X16)，物理分次向量 $\sum_r r^8\cdot_{\rm phys}\mathrm{gr}^1R_r$ 经 $m_\sigma$ 为非零；结合 (X11) 的非退化性，可取实际 $v_\pi(\xi)=N$，使 $\sum_r\{R_r,\exp(r^8\xi)\}_p\ne0$。这里每个 $R_r$ 均为主单位 Kummer 张量（赋值及 Teich 常数的相应外 $\Delta$ 部分为零）。规范角 $\bar d$ 及 $N(d)$ 都在此前处理完毕。

以 $m=0,\ldots,7$ 的八个 $d_m(r)$ 作三角消元，取 $c_m\in\mathcal O_\Phi$ 使 $\sum c_m D_m(r)\equiv r^8\bmod\pi$，这是对所有四十八个实际 $r$ 同时成立的多项式模等式，$c_7$ 是单位。取
$$ \delta_{a,m}=-\xi c_m (a\pi)^{-6m}/b . $$
应用 (X9) 的同一深线性化及坏时 $R_\infty=0\bmod p$ 后，得
$$ \sum_{m=0}^7\sum_{a\in\Delta}
  \left[C_1\!\left(\frac1{\eta_a+\delta_{a,m}}\right)-
        C_1\!\left(\frac1{\eta_a}\right)\right]
  =\sum_r\{R_r,\exp(r^8\xi)\}_p\ne0. \tag{X17}$$
$(X14)$ 的模 $\pi$ 误差把第二物理单位送入 $U^{N+1}$，与每个 $R_r\in U^1$ 正交。实际 $v_\pi\delta_{a,m}\ge e+p-6m$，$[p]d_{a,m}=D_{a,m}$ 在 $L_1$ 中有真深解，$v_\pi s(d_{a,m})\ge p-6m-5\ge p-47$，$m=7$ 取等号。(X17) 的目标是由 $M_8$ 独立支付的物理第八矩；(X13) 的外 $\chi^2$ 目标和此式分别保留。它们都给实际第二野层的非零几何 Hilbert 测试，仍需从原三阶野条件推出冲突才可得到主无穷素数结论。

## 151. 深偏移的Artin–Hasse两总次数与原三次野差

**状态：本节所述恒等式与边界均已证明；不宣称主无穷素数结论。**

沿§150的 (X10)–(X13)，将固定素数界加强至 $p>1000$，其余原 $c$-射线条件相同。用 $\pi=s_1$ 计值：在 $L_1$ 中 $v_\pi(p)=e=p^2-1$，在 $L_2$ 中 $v_\pi(s_2)=1/q$, $q=p^2$。$\Phi$ 可取原驯标所需未分歧扩张。$A_{a,r}=[a]Q_1+D_{a,r}$ 的后继原分点为 $Z_0+[u]d_{a,r}$，$Z_0=S+[ua]Q_2$，$S\in E[2\delta]$，$[p]d_{a,r}=D_{a,r}$（若原塔用 $[-p]$，以 $u\mapsto-u$ 保持真点）。$\Gamma_1=\mathrm{Gal}(L_2/L_1)$ 固定 $d_{a,r}$。取 (X11) 的 $v_\pi(\xi)=N=e+p$。Cauchy 逆的逐项乘积式分子仅由 $r^{-1}-\eta_a$ 的单位组成，分母的四十七个 $\eta_a-\eta_{a'}$ 各值六，其余 $r^{-1}-r'^{-1}$ 皆单位；故 (X12) 每个 $v_\pi\delta=N-282$，每个 $v_\pi s(D)=N-287$，每个
$$ v_\pi s(d)=p-287. \tag{Y1}$$

将 (X12) 中的 $\xi$ 乘 $t\in\mu_{p-1}\subset\mathbf Z_p^\times$。在相应 $C_1$ 值中可以用 $[a]Q_1+[t]D$ 代替重新解得的目标点。设 $z=s([a]Q_1)$，在形式加法中 $\eta([a]Q_1+P(h))$ 的 $h$ 首导数估值 $5$，二阶余差的系数估值至少 $4$（$\eta(s)$ 从 $s^6$ 开始，群律整且在 $h=0$ 的 $z$ 为一次）。严格参数 $s([t]D)=t s(D)$；故所替换的实际 $\eta$ 与 $\eta_a+t\delta$ 的差估值至少 $4+2(N-287)=2(N-282)-6$。该深度大于 $N+1$，(X9) 各 $1-r\eta$ 之比是 $p$ 次幂，$R_\infty=0\bmod p$ 时 $C_1$ 值相同。后继偏移因此可直接用严格的 $[t]d$ 处理。

对 $A=U_-,K$ 各自取 $A(Z_0+[t]u d)/A(Z_0)$。在每一普通标量代表上作唯一乘法分解 $\prod_{i\ge1}E_p(c_i t^i)$，$E_p(X)=\exp(\sum_{l\ge0} X^{p^l}/p^l)\in1+X\mathbf Z_p[[X]]$。对于乘法张量先逐标量，再用双线性合并。$(X10)$ 中 $K$ 还可直接用固定 $\psi=x y(x^3-8)$ 表示：
$$ K(P)=-\frac1{12}\sum_{d'\in\Delta}\bar d'^{-1}\psi(P-P_{d'}). \tag{Y2}$$
的确 $\mathrm{div}\psi=\sum_{S\in E[2\delta]}[S]-12[O]$；两边同除子，物理 $\mu_6$ 角均 $+1$，固定常数消去。$\psi$ 自身的 $\mu_6$ 标量为某常数，平移后该常数仍被 $\sum\lambda=0$ 消去。$U_-$ 可用每个固定 $T$ 的 $102$-Miller 代表，常数不影响比值。故各标量在 $Z_0$ 同一开盘内最近可能的零/极为 $S+P_{d'}$ 或 $S$，与 $Z_0$ 的严格参数距离估值至多 $1/q$。由光滑模型的局部因子分解（每个该盘标记给一个线性参数因子，垂直标量和正规单位另留），第 $i$ 次系数估值至少 $i h$，$h=p-287-1/q$。$E_p$ 的整系数和逐次消最低项说明 AH 的 $c_i$ 也有同下界。$t\in\mu_{p-1}$ 使 $E_p(c_i t^i)=E_p(c_i)^{t^i}$，这是正式 $\mathbf Z_p$ 幂级数恒等再代入，未在临界处假定 $\log/\exp$ 互逆。

记 $U_i,K_i$ 为相应 $E_p(c_i)$ 的实际单位张量，$U_0=U_-(Z_0), K_0=K(Z_0)$。$2p-1$ 倍 $h$ 大于 $p^2+p$。故总次至少 $2p-1$ 的单因子为 $p$ 次幂；两正次因子总次至少此数时由 Hilbert 升高单位滤过正交。$L_2$ 的整数刻度是 $qv_\pi$，故此界等价于该域的 $p e(L_2)/(p-1)$。先取每个实际封闭点的 Hilbert 值，再作 corestriction，取 $t^{-1}$ 的 $\mu_{p-1}$ 全投影后，只剩
$$
 \{U_1,K_0\}_p+\{U_0,K_1\}_p
 +\{U_p,K_0\}_p+\{U_0,K_p\}_p
 +\sum_{i=1}^{p-1}\{U_i,K_{p-i}\}_p. \tag{Y3}
$$
$t^{-1}$ 的选择来自 (X13) 对实际 $\xi$ 的线性，故完整 $r,a,S,u$、$B(r)$ 和局部 corestriction 的 (Y3) 总和仍为 (X11) 非零。所有 $p$ 次混合谱保留，单独第一行不足以取代 (X13)。

现付一条具体三次野差。令 $A=P_h$ 为非零 $p$ 挠点，$t_h=s(A)=h\pi$；对于 $Z_0=S+P(z)$，$z=s([ua]Q_2)$。写 $\omega=w(z)dz$，$w(0)$ 为单位，$\nabla_A=\tau_A^*-1$。因 $d$ 在 $L_1$，相关配置中一个真实 $g\in\Gamma_1$ 的 $(g-1)^3$ 正是这个 $\nabla_A^3$，$A$ 随 $g,a,u$ 的实际非零标号取值。固定外系数的非平凡嵌入，然后将其与实际系数乘入 $L_2$，只用于对数微分和单位分次。这不是给乘法群施以不存在的 $L_2$ 指数。该分量里 $\bar d'^{-1}$ 成为 $d'^{-1}$。$(Y2)$ 在 $S$ 的盘中给极零因子
$$ \prod_{d'\in\Delta}(z-d'\pi)^{m_S\bar d'^{-1}},\qquad
 m_O=11/12,\qquad m_{S\ne O}=-1/12 .
$$
正规单位及可有的垂直常数仍留。$D\log$ 消常数，正规微分的每个整系数在非平凡惯性角 $d$ 上，故被 $\pi$ 整除；此点也可从 $\sigma_d$ 同步换 $P_{d'}$ 逐项核。于是 $D\log K$ 的该分量在 $v_\pi z=1/q$ 的奇异贡献精确为
$$ \frac{m_S b\pi}{w(z)z^2}\frac1{1-(\pi/z)^b}, \tag{Y4}$$
因 $\sum_{d'}d'^{l-1}=b$ 仅在 $l\equiv1\bmod b$。正规积分幂级数经三次平移差后被 $\pi^4$ 整除：每次形式平移量 $t_h\in(\pi)$，使整幂级数的差多一个 $\pi$。对 (Y4) 在 $t_h/z$ 的确实收敛开盘作三次有限差。到三次的形式平移系数由同一不变导子 $D=w(z)^{-1}\partial_z$ 及形式对数给，$2,3$ 为单位。$kA$ 的前两次项关于整数 $k$ 的次数至多二，在 $k=0,1,2,3$ 三阶差下消失。第三次的 $z^{-5}$ 系数只有 $\partial_z^3 z^{-2}=-24z^{-5}$；三个 $w(0)$ 因子由平移参数的三个不变对数首系数抵消。较低极阶的次项估值均更高，四次以上可直接用整形式群律和分母 $z$ 的收敛几何级数估值，不需除以 $4!$ 或 $p!$。于是
$$ \operatorname{in}\big(\nabla_A^3 D\log K(S+P(z))\big)
 =-\frac{24m_S b\pi t_h^3}{w(0)z^5},\qquad
 v_\pi=4-5/q. \tag{Y5}$$
此处 $\operatorname{in}$ 表示等价到更高估值，第二嵌入不在此式内冒称相同。

再令 $d_0=[u]d_{a,r}$，$l=v_\pi s(d_0)=p-287$。在 $P(z)$ 处增 $d_0$，$(\nabla_A^3 K)(S+P(z)+d_0)/(\nabla_A^3 K)(S+P(z))$ 的首乘法项是 (Y5) 乘 $w(0)s(d_0)$。各标量比的二次及更高项至少 $2(l-1/q)$，高于 $l+4-5/q$。在该线性范围，乘法的第一增量可以在外张量中逐系数相加，再在分次中取上述非平凡嵌入。另一个嵌入的正规项也至少四，奇异部分第一次为 $\pi^p z^{-p-1}$，所以不会在此前给更低项。得到实际单位分次
$$ m=q(l+4)-5=q(p-283)-5,\qquad p\nmid m. \tag{Y6}$$
$m<q(p^2+p)$，故 (Y6) 中的非零首分次在 $L_2^\times/(L_2^\times)^p$ 中存活：低于顶界的 $p$ 次幂若有非零单位首分次，其整数指标必被 $p$ 整除。即使仅取实际 $[t]d$、保完整归一 $K$，该 ${\Gamma_1}$ 三次差已非零。这个计算付出一条实际野差，不蕴含 (Y3) 的全带权 Hilbert 和非零或为零；其同 $U_-$ 的完整角及 (X13) 的确切原权才是需要比较的对象。
