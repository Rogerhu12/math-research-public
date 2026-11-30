# unit211 精确二重 ruling 的原 R=0、∞ 两端：完整原排除与唯一首轮普通回返

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**结论。** 在已刊原 unit211 光滑 $(1,4)$、$Q(E)=0$ 且真实单位点在曲线上、精确二重接触的物理图中，外部单位点原像的两个原坐标整面
$$
\boxed{R=\infty,\qquad R=0}
$$
均为空，包含原几何与权重的全部幂零增厚。证明使用完整五输入的一次有理运算，终端返回预注册的字面旧单位 $q^2S^{20}$；所有乘子实际回到四条原位置行、真实 $g=A^2BC$ 的五个定义误差以及整个相位多项式 $\Phi$。

两端未局部化的必要位置商实际各为一维 $\mathbb K$ 商，$\mathbb K=\mathbb Q[\eta]/(\eta^2-3\eta+3)$。因此本次不声称该普通五源理想含 $1$；原排除由旧支撑开图上的单位目标返回给出。一般 $R$、其他接触层、$Q(E)\ne0$ 和整个 ISP 不在本结论内。将一般 $R$ 作常数 Möbius 变换送到某端点会同时改变固定 $K$，不能套用本篇两组数值。

本篇仅只读唯一实际记录并整理普通证明。没有新增数学运行，没有重算、重排或恢复任何旧冻结尾。

## 1. 旧原来源与本次新输入

使用以下已成纯证明：

- [两端四个原低位置式](R150-appendix-unit211-exact-double-ruling-original-R-zero-infinity-four-low-position-equations.md)，blob **c5377b9fe8c3bc73dcf775f5686e08b6e712c022**；该文准确保原 $R=0,\infty$、真实 $A^2BC$、整个余二次和两中心。
- [整个位置代数与四十长度界](R150-appendix-unit211-original-R-zero-infinity-entire-finite-position-algebras-and-forty-length-bound.md)，blob **96cb3b9f4ad98a2a4be1f3bbe9904cfb843f834c**；每端整个 $\mathbb K[s,w]$ 位置商长度至多 $20$，没有先反参数头。
- [同根三次与完整原 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob **3da43c8664ddb71b8362c3e689d868a55fec0ae6**。
- [normal 极式与第三阶原接触](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，blob **b70bc071de2edb69b94e408d423223bdc54e8c37**。
- [第二原中心、相位和第三阶位置模型](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob **c43abc1d8415df4ab1ca01ef0589f3000767de85**。
- [固定 K 的真实四次矩阵](R150-appendix-unit211-smooth-one-four-fixed-K-activity-quartic-four-by-five-kernel-and-original-position-atlas.md)，blob **b256b91764e2a064bd79e2461716dc59e194e218**；保真实 quartic pencil 无基点这一独立条件。

本次在四条原位置必要式之外，把
$$
g(T)=(T-A)^2(T-B)(T-C)
\tag{1}
$$
的完整判别必要条件实际加入，并保持五个系数定义标签。完整两端五输入先形成，之后才按固定次序运行带标签 Buchberger。它是首次登记的五源输入，不是旧 Hcal、K16、$R_g$ 或其他未返目标的补轮。

$A$ 是双活动参数，$Z$ 是孤立零参数，$R$ 是单位点的外部原像，三者不互换。一般双点 trace、原权重、原尺度和活动/confluent mean 均保留；本篇没有向外部 $R$ 施加 mean。

## 2. 两个固定原端点和整个系数域

固定原核为
$$
K=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{2}
$$
原余 cubic
$$
h(Z,T)=-(Z+1)T^3+(3Z^2+3Z+5)T^2
-Z(Z^2-3Z+22)T-Z^2(Z-5)
$$
在精确二重层满足真正的 $h(Z,R)=0$。已成普通返回分别给原 $R=\infty$ 时 $Z=-1$，原 $R=0$ 时 $Z=5$；相应导数为 $5,-160$，未删低头或平方零误差。

为统一只写一个普通双变量环，使用下表：

| 原面 | 使用的核 | 适配的零点 $z_Z$ | 参数与余二次 | $V(T)$ 升幂系数 |
|---|---|---:|---|---|
| $R=\infty$ | $K$ | $-1$ | $w=d,\ t=s+w,\ H=T^2+sT+t$ | $(6,38,63,36,5)$ |
| $R=0$ | $K^\sharp=P_{\rm rev}KP_{\rm rev}$ | $1/5$ | $w=D,\ t=(w-s)/5,\ H=T^2+sT+t$ | $(-6,155,-1260,3975,-4000)$ |

第二行同时反序原齐次列与 $K$；原零点仍是 $5$，原零列的 $5^5$ 比例保留。这是原 $R=0$ 的独立数值恢复，不是复制第一行。

全程使用
$$
\Phi=\eta^2-3\eta+3,\qquad
\mathbb K=\mathbb Q[\eta]/(\Phi),\qquad
\mathbb K[s,w].
\tag{3}
$$
两根作为整个二次域保留，不选嵌入。只有非零常数 $a+b\eta$ 可反演：
$$
(a+b\eta)^{-1}
=\frac{a+3b-b\eta}{a^2+3ab+3b^2}.
\tag{4}
$$
没有在理想计算中进入 $\mathbb K(w)[s]$，没有反非恒定头、support、判别式或 norm。

已刊两端的首一线性恢复给真实 $g,u,n$ 的完整表，唯一非恒定分母是 $w$。设
$$
q=w^2,\qquad G=qg.
\tag{5}
$$
所有五种子、support 和终端对象在 $\mathbb K[s,w]$ 中均实际断言指数非负。恢复的 $12$ 行
$$
Ku=\operatorname{coef}(Yg),\quad
Kn=\operatorname{coef}((X+Y)g)
$$
或
$$
K^\sharp u=\operatorname{coef}(Yg),\quad
K^\sharp n=\operatorname{coef}((Y-5X)g)
\tag{6}
$$
每端全部实际核等。$g$ 以原 $g(R)$ 单位归一成首一四次；没有引入任意自由 Gram。

## 3. 四位置行的原标签

令 $(v_0,v_1)$ 为 $V$ 的四次、三次系数，分别是 $(5,36)$ 或 $(-4000,3975)$，并令
$$
F_{\rm can}
=V-\eta H\{v_0T^2+(v_1-v_0s)T\}.
\tag{7}
$$
两个中心在同一个 $H$ 上满足
$$
u(H)=u(TH)=n(H)=n(TH)=0.
\tag{8}
$$
定义
$$
\begin{aligned}
&E_0=n(T^2H),\quad d_u=u(T^2H),\quad e_u=u(T^3H),\\
&d_n=n(T^3H),\quad s_u=u(V),\quad t_u=u(TV),\quad t_n=n(TV),\\
&E_1=s_u-\eta v_0d_u,\quad
E_2=t_n-\eta v_0d_n,\\
&E_3=t_u-\eta\{v_0e_u+(v_1-v_0s)d_u\}.
\end{aligned}
\tag{9}
$$
其中配对按齐次五次的实际系数理解；如 $E_0=n(X^2YH)$。四个原行记为
$$
R_0=E_0,\quad R_1=u(YF_{\rm can}),\quad
R_2=n(XF_{\rm can}),\quad R_3=u(XF_{\rm can}).
$$
完整普通差式为
$$
\begin{aligned}
&E_0=R_0,\qquad E_1=R_1,\\
&E_2=R_2+\eta(v_1-v_0s)R_0,\qquad E_3=R_3,\\
&n(YF_{\rm can})=-\eta v_0R_0.
\end{aligned}
\tag{10}
$$
本次全部实际核对 (8)–(10)，没有省略第二中心。

已刊两端原稿的 (22)、(42) 把这些行接回真正 $E_s,E_t,E_c$、$\mathfrak Q_R,\mathfrak K_R,\mathfrak J_R$ 的普通误差；其前篇接回完整原 $P/N$ 和真实第三阶 jet。因此四条 $qR_i$ 属于原物理理想的旧单位局部化。所有位置分母仅为已经原式支付的 $w$ 正幂，不能因必要模型而更换原梯度。

本次四种子是 $qE_i$；与两端原稿所用 $25qE_i$、$1024qE_i$ 只差非零有理常数。

## 4. 真实双活动判别源的普通回代

以
$$
\mathcal B(T,U)
=\frac{G(T)G'(U)-G(U)G'(T)}{T-U}
\tag{11}
$$
定义 $4\times4$ 对称 Bézout 矩阵 $B_G$。按这个分子、分母顺序，四次情形的正号准确为
$$
\boxed{\det B_G=q^2\operatorname{Disc}(G)
=q^8\operatorname{Disc}(g).}
\tag{12}
$$
源实际形成字面矩阵和 determinant，精确除已知单项式 $q^2=w^4$，得到第五种子。此处不反未知头；$q^2$ 最终全部正乘回目标。

把真实双活动参数 $A$ 保为形式变量。设
$$
d_j(A)=[T^j]\frac{G(T)-G(A)}{T-A},\qquad
e_j(A)=[T^j]\frac{G'(T)-G'(A)}{T-A}.
$$
若 $a_{\rm row}$ 为 $\operatorname{adj}(B_G)$ 第一行，置
$\alpha=a_{\rm row}e,\ \beta=a_{\rm row}d$。实际完整核对
$$
B_G(1,A,A^2,A^3)^{\mathsf T}=G'(A)d-G(A)e
$$
及 adj 行的四坐标，因而
$$
\boxed{q^2\operatorname{Disc}(G)
=\beta(A)G'(A)-\alpha(A)G(A).}
\tag{13}
$$

同时保五个原定义误差
$$
D_j=[T^j]\{G(T)-q(T-A)^2(T-B)(T-C)\},
\quad0\le j\le4.
\tag{14}
$$
$D_4$ 字面为零，仍保其标签。实际核
$$
G(A)=\sum_{j=0}^4A^jD_j,\qquad
G'(A)=\sum_{j=1}^4jA^{j-1}D_j.
\tag{15}
$$
没有选 $A,B,C$ 根；判别为零只作必要条件，未代替实际支撑和双活动结构。

完整五源顺序固定为
$$
F=(qE_0,qE_1,qE_2,qE_3,\operatorname{Disc}(G)).
\tag{16}
$$
从本次普通五源表示 $T=\sum_{i=0}^4m_iF_i$，乘 $q^2$ 后，四条 $qR_i$ 的乘子准确为
$$
q^2[m_0+\eta(v_1-v_0s)m_2],\quad
q^2m_1,\quad q^2m_2,\quad q^2m_3,
\tag{17}
$$
五条 $D_j$ 的乘子为
$$
m_4\{j\beta(A)A^{j-1}-\alpha(A)A^j\}.
\tag{18}
$$
$j=0$ 时第一项取零。这就是本次完整九原标签，全部在形式 $A,B,C$ 上回乘，没有根据根或实测零项删掉定义。

## 5. 整个相位的普通 QQ 回升

每个 $\mathbb K$ 系数取字面代表 $a+b\eta$。对 (17)–(18) 得到的全部九乘子和原源，写
$$
q^2T-\sum_{\nu=0}^{8}L_\nu{\rm Raw}_\nu
=\Delta_0+\Delta_1\eta+\Delta_2\eta^2.
$$
本次逐边实际核
$$
\Delta_0=3\Delta_2,\qquad \Delta_1=-3\Delta_2,
$$
故
$$
\boxed{
q^2T=\sum_{\nu=0}^{8}L_\nu{\rm Raw}_\nu+\Delta_2\Phi.
}
\tag{19}
$$
这里
$$
{\rm Raw}=(qR_0,qR_1,qR_2,qR_3,D_0,D_1,D_2,D_3,D_4).
$$
这是普通 $\mathbb Q[\eta,s,w,A,B,C]$ 恒等式；字段逆全部被 $\Phi$ 余商吸收。没有把模 $\Phi$ 的等式裸升为有理恒等，也没有未付参数分母。所有实际标签指数非负。

## 6. 唯一字面旧单位目标

令
$$
J=\operatorname{Res}(H,V),\qquad
G_Z=G(z_Z),\qquad S=wG_ZJ.
\tag{20}
$$
固定唯一普通目标始终是
$$
\boxed{q^2S^{20}=w^4(wG_ZJ)^{20}.}
\tag{21}
$$
三个因子的原单位来源如下。

第一，两端已经普通支付
$$
wu_0=-1/5\quad(R=\infty),\qquad
wu_1=1/32\quad(R=0).
\tag{22}
$$
第二，$G_Z=qg(z_Z)$；原活动支撑避 $Z$ 给 $u(K_Z)$ 单位，且准确比例为
$$
g(-1)=u(K_Z),\qquad
5^5g(1/5)=5g_{\rm old}(5)=u(K_Z)
\tag{23}
$$
分别适用于两端。适配坐标的常数 $5^5$ 没有遗漏。

第三，实际 quartic pencil 是 $(F_{\rm can},Y^2H)$，其原无基点条件一直单独保留。完整原比例
$$
F_{\rm can}(R)=v_0(1-\eta),\qquad
(\eta-1)(\eta-2)=-1,
$$
$$
\boxed{
\operatorname{Res}_4(F_{\rm can},Y^2H)
=[v_0(1-\eta)]^2\operatorname{Res}(H,V)
}
\tag{24}
$$
支付 $J$。两端常数头分别 $5(1-\eta)$、$-4000(1-\eta)$。原可逆 pencil 基变换使 (24) 左侧为单位；这条来源不能用某个左核 $2\times2$ determinant 代替。

若 $V\equiv a+bT\pmod H$，本次实际使用
$$
J=a^2-sab+tb^2.
\tag{25}
$$
所以 $H$ 的完整二次代数，包括其二重根，均保留；没有反 $H$ 的 discriminant。计算中 $J$ 仅作为终端 support 正乘因子，不用于除法。

(22)–(24) 表明 (21) 是字面原单位。九原加 $\Phi$ 的普通返回再按 (10) 的已刊原链运输，即在原完整物理理想中得到一个旧单位，故得到 $1$。整个非约化原商随之为零，不需要逐几何点选择节点或分拆跨层增厚。

## 7. 本次算法、固定二十步和厚度

两端的五源全部形成后，顺序为 $R=\infty$、$R=0$，共用一个120秒内部墙钟、1 GiB 内存及135秒外预算。源只用标准库和精确有理数；固定运行环境中的 flint 没有被调用。

固定 $s>w$ graded reverse lexicographic、输入次序 (16)、S-pair 次序和基插入次序全部按已登记源执行。每个基元只除非零 $\mathbb K$ 常数，所有完整标签回乘；只使用 leading monomial 互素的 product criterion。全五输入最后再由完整基约为零并回乘。

两端完整基均非单位基，故执行已预注册的同一目标分支：
$$
r_0=1,\qquad
Sr_{i-1}-r_i=\sum_{j=0}^4m_{ij}F_j,
\quad i=1,\ldots,20.
\tag{26}
$$
每个 $r_i$ 为完整普通基的余式。每一步都先实际五源回乘，再按 (17)–(19) 实际返回九原加 $\Phi$。即使中间余式为零，也完整执行剩余固定步。

将第 $i$ 步的普通身份乘字面 $S^{20-i}$，相加给
$$
q^2(S^{20}-r_{20})
=\sum_{i=1}^{20}S^{20-i}\{q^2Sr_{i-1}-q^2r_i\}.
\tag{27}
$$
本次两端 $r_{20}=0$，于是 (27) 正是预注册目标 (21)。完整乘子以这个确定 DAG 表示；每个内边已实际回乘，外边只有显式正整数幂和普通加法，不需要展开巨大可再生的 $S^{20}$ 系数表。

固定幂不是按实际结果挑选。旧整位置证明在未局部化 $\mathbb K[s,w]$ 上给长度至多 $20$；因此若物理支撑开图空，$S$ 在整个 Artin 商中的幂零指数至多 $20$。这里保所有位置根、参数降头与重数，未选择任何剩余域或成分。实际长度 $1$ 是这一次完成后返回的数据，不用于改动预先固定的幂或算法。

## 8. 全部实际完成的结果

唯一首轮在两端分别得到：

| 实际阶段 | 原 $R=\infty$ | 原 $R=0$ |
|---|---:|---:|
| 完整五输入、$12$ 条固定核行及 support | 1.201614957 s | 2.455355930 s |
| 完整普通 Gröbner 基 | 33.872800612 s | 100.706455267 s |
| 基元数 | 15 | 15 |
| 整个 $\mathbb K[s,w]/(F)$ 的长度 | 1 | 1 |
| 九原加 $\Phi$ 的首个固定边 | 34.606667371 s | 102.151241208 s |
| 完整二十步及终端 $q^2S^{20}$ | 34.630842602 s | 102.175093328 s |

全部时间均相对于同一个源起点。源最终记录在 **102.175498614 s** 返回两端已闭。

本次实际输入的总次为：

| 输入 | 原 $R=\infty$ | 原 $R=0$ |
|---|---:|---:|
| $qE_0,qE_1,qE_2,qE_3$ | $5,4,5,5$ | $5,4,5,5$ |
| $\operatorname{Disc}(G)$ | 21次、129项 | 22次、145项 |
| $S$ | 9次、33项 | 9次、33项 |

实际所有四十条普通边均成功，完整统计为：30个基元插入、180个已处理 S-pair、30个 product-criterion 跳过、240次完整五源返回、3786步普通约除、40个固定幂边、40次九原加 $\Phi$ 返回。参数头反演为零，选根为否。

还有一个由实际记录直接支持的加强。两端第1边的九乘子中仅四条位置乘子非零，项数依次 $26,29,19,24$，五个 $D_j$ 乘子全部为零；$\Phi$ 乘子各有65项。第2至20边的目标和所有乘子均为零。由 (26)、$r_{20}=0$ 及普通多项式环是整域，得到 $S^{19}r_1=0$，而 $S\ne0$，故 $r_1=0$。所以同一首边已经给出
$$
\boxed{q^2S\in(qR_0,qR_1,qR_2,qR_3,\Phi)}
\tag{28}
$$
的普通返回。它不是另一次运行或另选目标；所有五输入和全部定义标签仍按登记先形成，最后严格完成固定二十步。

(28) 解释了本次实际证书不需要非零判别乘子，但不删改原首源，也不将两个端点推广为一般 $R$。未局部化商长 $1$ 与原支撑开图为空并不矛盾；本篇没有将前者记作普通理想含 $1$。

两个完整普通望远镜 DAG 的规范 SHA256 为：

- 原 $R=\infty$：**d1664dff38f20e4f32eec6c87057c31f4528ceb7a49d0cf1244d006e9c13be7a**。
- 原 $R=0$：**46e66f65726119126b2ac56051677a7b90a50125459d1999211eb25d955cf34c**。

## 9. 唯一执行身份与保存规则

源码为 **2026-11-30-unit211-R-zero-infinity-four-position-double-activity-QQ-first-8542.py**：

- blob **8b514bde76b82beed304af9d188a054befad3c7f**；
- 27805字节，SHA256 **8c5a6e46b11a123f44953c8df46c0bd7230491107174de1744eef9b962f7dee7**。

最终输入为同 stem 的 **-input.md**：

- blob **93470eec0103752015c9069b30438fe88572d50c**；
- 13686字节，SHA256 **5ed2c570e0cfc2c659a7edcffaf6915f342e9e687ad630c429b44afcafdf03e4**。

旧输入 **9aaeefcac9d9e58bd1bd46de68af61389a3eaaf2** 只保历史。首次前只修资源冻结与已识别实现错误的规则措辞；源码、公式、算法、目标、次序和预算没有改变。本次不存在解析失败、实现修补或数学重启。

登记3954在 main 的提交为 **82c8382cda2ca837102a3ad98dc142bb39e14e05**。唯一 Actions：

- run **46358768025**，job **141648907277**，attempt **1**；
- 开始 **2026-11-30 05:19:21.960576 UTC**；
- 结束 **2026-11-30 05:21:04.178022 UTC**；
- 驱动实测 **102.217274113秒**，exit **0**，外层未超时；
- RSS **25120 KiB**，Python **3.12.14**；环境 flint **0.9.0**，本源未调用。

实际 stdout 为119085字节，SHA256
**29bd883d17ba6fa3567d2bc1ecca5deb5e78cef7ce317d4fafa955627c62bbaa**。
stderr为空，SHA256
**e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855**。

完整有界实际元数据只读身份为 blob **7cf40aac86e9399900253404101739cd53317eaa**，90618字节，含78条数学记录。只省重复零profile与已列基元profile的副本；所有记录、非零profile、DAG身份与终端均已全文只读核对。它不包含可再生系数payload。本证明与小元数据保存原定义、首次身份、规模、hash和普通回返链，不再提交 stdout、系数表或基/乘子payload。

## 10. 结论的原厚度与剩余范围

将 (27) 或 (28) 沿真实位置恢复、原 $P/N$ 与第三阶 jet 的普通链回原，目标全部因子由 (22)–(24) 支付。原物理环因此含单位 $1$，原 $R=0$ 与 $R=\infty$ 的两整面连同所有非平坦增厚同时消失。整个相位、$H$ 的重根、活动四次定义以及全部旧权重/尺度边界没有被点集选择替代。

本次关闭的是固定原核下这两个端点。其余 $R$ 的位置相容仍需真正新原输入；本篇不从坐标迁移、抽象必要商或全参数 mean 推出额外空性。所有历史未返计算尾继续保持原边界。
