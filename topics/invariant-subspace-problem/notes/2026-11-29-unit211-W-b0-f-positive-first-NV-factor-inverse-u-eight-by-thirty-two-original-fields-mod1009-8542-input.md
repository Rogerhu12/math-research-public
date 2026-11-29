# FIRST：W/b0/f0 第一 NV 因子的倒 u 三角八元、四原式与完整三十二列

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**执行前冻结输入；数学源尚未执行。** 这是新的第一因子 T+uσ=0 原图输入，不是 e207 的更正重跑，不生成旧 F104、旧三权核、旧 f0 投影或任何冻结尾。源码只使用新显示参数定义、真实完整 Gram 和普通多项式来源。

源 basename：

2026-11-29-unit211-W-b0-f-positive-first-NV-factor-inverse-u-eight-by-thirty-two-original-fields-mod1009-8542.py

源准确字节 30177，SHA256 5e005009fb7b3f77d1bd50b1d6c2dd8f5de0f4d655f0ee07497b5ceebc548f7c。自含、零文件依赖；Fp1009 从最初定义开始固定。唯一预算为内部绝对 120 秒 / 1 GiB、外层 135 秒。时钟及内存上限在 import flint 之前设定且不重置。运行者为根代理；本文没有实际秩、覆盖次数、因子或空性预记。

## 1. 本次原范围与原 E1 的定义纠正

范围是当前特征 1009 的 W/b0 原剩余图，附加

$$
f=0,\qquad T+u\sigma=0,\qquad
\zeta=u\sigma=-T,\qquad v=1/u,\qquad \mu=2\lambda-3.
\tag{1}
$$

u、σ、κ=uQell/A* 都是此原图已有单位。因此 ζ、v 为单位；原 b0 的 T=κμ 又在本附加图给 μ 单位。μ 的这个支付不移到整个 W。

本源明确不使用 e207 得出的 Bv 单位。e207 原 E1 误用 singleton 平方，因而它的泛型覆盖及整个 Bv0 排除已撤回；十四个已定 μ 域中 E1_bad 末乘子为零的条件结论与本次无关。这里不加载 C124、任何 e207 目标或其终端系数。

真实 dual 乘法是

$$
(vw)_0=v_0w_0,\quad (vw)_1=v_0w_1+v_1w_0,
$$

singleton 两分量逐点相乘。若 d=K1、F2=τ(d)，第 1 原均值必须是

$$
E_1=2\tau(\mathrm{row}_0\mathrm{row}_1)
-2\tau(d\,\mathrm{row}_1)-4d_0d_1+2F_2d_1.
\tag{2}
$$

源码直接写出 (2)。没有一个统一 singleton mean(1) helper，也不把 f=0 当作两个交叉项消失的理由。EB、EC 仍用各自 singleton 平方，并回返全部共轭系数。

本文的纯来源是两篇已成原推导：

- R150-appendix-unit211-W-b0-f-zero-first-NV-factor-entire-polarization-monic-four-and-original-u-quadratic.md；
- R150-appendix-unit211-W-b0-f-zero-first-NV-factor-inverse-u-monic-two-eight-generator-original-model.md。

它们的第一因子极化、原 N0 运输、首一四次与倒 u 二次不依赖 e207 的 E1。原先两篇末段由 Bv 排除推出的单位支持已撤回，本源没有采用那些支持。

## 2. 两条新首一关系及八元真自由环境

记

$$
A=2\lambda^2-2\lambda+1,\qquad
B=4\lambda^3-6\lambda^2+3\lambda-1,\qquad
w=\lambda-1+\zeta.
$$

完整纯值四次为

$$
\begin{aligned}
F={}&4(\lambda-1)\zeta^3+4(3-2\lambda)\zeta^2\\
&+(-12\lambda^3+8\lambda^2+4\lambda-6)\zeta\\
&-8\lambda^4+12\lambda^3-8\lambda^2+4\lambda-1.
\end{aligned}
$$

固定

$$
q_\lambda=-F/8,
$$

$$
q_v=v^2-\frac{9A+2\zeta^2+2\mu\zeta}{4\zeta^2}v
+\frac{\mu A-4B}{4\zeta^3}.
\tag{3}
$$

首一 λ⁴ 的头是常数单位，首一 v² 只用已有 ζ 单位。未知 μA−4B 整零面只是 qv 的常数项零面；没有把它倒掉。

在

$$
R_0=\mathbb F_{1009}[\zeta,\zeta^{-1}]
$$

上，依次取首一 λ⁴、首一 v² 商，得到真实自由八元环

$$
\mathcal E=R_0[\lambda,v]/(q_\lambda,q_v),
$$

基的顺序预先固定为

$$
1,\lambda,\lambda^2,\lambda^3,\quad
v,\lambda v,\lambda^2v,\lambda^3v.
\tag{4}
$$

源中普通短除先除 v²，再除 λ⁴。qλ 不含 v，所以每一步严格降低对应次数，最后只剩 (4)。每一次短除都完整回返

$$
P=Q_\lambda q_\lambda+Q_vq_v+\operatorname{rem}(P)
\tag{5}
$$

的普通 λ、v 多项式全部系数。没有把八坐标当作不明乘法的容器，也没有忽略 overlap。

## 3. 反向权恢复及必须保留的完整 W

定义

$$
\Omega=2A\zeta v+B,\qquad \Lambda=2\zeta^2v-A,
$$

$$
u=1/v,\quad Q=\frac{\Omega}{\zeta^3v^2},\quad
\ell=\frac{\zeta\Lambda}{\Omega},\quad
e=\frac{1-v}{v},\quad k=\frac{\Omega}{\zeta^3v(1-v)}.
\tag{6}
$$

所有新写出的分母都有原身份

$$
v=1/u,\qquad 1-v=e/u,\qquad \Omega=Q\zeta^3v^2.
\tag{7}
$$

本源在构造原有理式时只按这些旧原单位清分母。进入八元环前，所有依赖 λ、v 的分母均已乘回原行；不在八元环内求 Ω 的逆，也不求其范数或其他支持范数的逆。

令 V2=2u−ellQ、V3=2V2−Qu。由 (6) 有普通身份

$$
V_2=A/(\zeta^2v^2),\qquad V_3=-B/(\zeta^3v^3),
$$

$$
E_2=V_2\sigma^2-A=0,\qquad
E_{3,c}=-V_3\sigma^3-B=0.
\tag{8}
$$

此外

$$
T_0=\frac{A-2\zeta^2}{\zeta^2v^2},\qquad
P_{02}=\frac{2\zeta^3-3A\zeta-B}{\zeta^3v^3}.
$$

T0、P02 的分子只在当前原图按旧单位支持处理。它们在裸八元环的全部零分量仍存在。

其余量始终按完整原定义：

$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$

$$
V_b=uk+2,\quad J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$

$$
T_0=V_2-2u^2,\quad
P_{02}=V_3-3uV_2+2u^3,\quad
\Phi=T_0+4u-4+Q,\quad \theta=u-\ell Q.
$$

完整 W 是本次的第一原行：

$$
\mathscr W=\ell Q(uQ+2e)-u[(Q+2e)^2-2Qe^2].
\tag{9}
$$

源普通回返

$$
\ell-\frac{u[(k+2)^2-2ek]}{kV_b}
=\frac{\mathscr W}{Q(uQ+2e)}.
$$

uQ+2e=eVb 为旧单位。W 没有被提前按 qλ/qv 设成零，也没有借以前的必要权标量代替。

## 4. 真 f0 恢复及六个完整原来源

设 T=−ζ、σ=ζv，

$$
S=\frac{(1-u)T_0-\lambda P_{02}}Q,\qquad
t=-\frac{T_0S+(\ell+T)P_{02}}{bc\Phi},\qquad
V=S+bct,\quad W_1=T_0/2.
\tag{10}
$$

这是当前正确 G=λP02−(1−u)T0 的原 N0/P1 恢复。源保普通等式

$$
(1-u)T_0-QV+bcQt-\lambda P_{02}=0,
$$

$$
T_0S+(\ell+T)P_{02}+bc\Phi t=0.
$$

与旧 b0 坐标恢复之间的误差也普通回返：

$$
t-t_{\rm old}=-\frac{P_{02}}{A_*bc\Phi}L_b,\qquad
L_b=A_*T-uQ\ell\mu.
\tag{11}
$$

没有在尚未施加 qv 时假称 Lb 已为零。

再以

$$
x=(\theta V-mW_1)/M,\qquad
y=(\ell W_1-uV)/M,\qquad A_1=-2S
$$

在完整 ρ²=δ 二次代数中恢复 b,c,p,q,X,Y,rB,rC 与原四行。每一步是同一个原点，两个 ρ 嵌入全部保留。源码用真 dual 乘法得到 F2=0、E0=0，回返 EC 为 EB 的共轭，并使用 (2) 得 E1。

完整 NV 按五项原迹计算：

$$
N_4(V_{\rm val})=
2\tau(dV_{\rm val}^2)-F_2\tau(V_{\rm val}^2)
-4\tau(V_{\rm val})\tau(dV_{\rm val})
+2F_2\tau(V_{\rm val})^2+\tau(V_{\rm val}KV_{\rm val}),
$$

$$
V_{\rm val}=(1,w,1-p\sigma,1-q\sigma).
$$

两个 F2 项均在定义中保留。源还普通回返 N4(row0)=2λP02，因而没有把一个新定义的 N0 残差直接宣布为零。

六原的固定顺序为

$$
(F_0,\ldots,F_5)=
(\mathscr W,E_1,E_{B,e},E_{B,o},NV,L_b).
\tag{12}
$$

本次实际参数恢复使 E0、原 Naff、E2、E3c 为普通零身份，所以两条首一关系的完整来源是

$$
q_\lambda=-\sigma NV/8,\qquad
q_v=L_b/(4\zeta u^3).
\tag{13}
$$

这些身份在取商之前由完整原式回返，不是模首一关系的循环核对。

若 Fj=Nj/Dj 是约分后的实际原有理式，则源定义

$$
\alpha_\lambda=-\frac{\sigma}{8D_4},\qquad
\alpha_v=\frac1{4\zeta u^3D_5}
$$

并普通返回 qλ=αλN4、qv=αvN5。这里 N4、N5 是索引 4、5 的原分子，不是另一个 N4 值名。两实际 α 的最终分母只含旧 ζ 支持；源会逐项检查。

## 5. 四原式、全部三十二列与固定目标

四 seed 固定为六原中的前四个实际分子

$$
N_0,\ N_1,\ N_2,\ N_3.
$$

按 (4) 的八个基元顺序，每个基元依次乘这四行，形成完整 8×32 矩阵。所有列都先完整返回 (5)，再进入高斯消元；不会只选择某些恰好非零的 minor。

这三十二列是四行理想在真实八元环中的完整模像。每个消元后的列及组合、最终基以及每个目标的八坐标都完整乘回原列。

目标顺序事前固定：

1. 常数 1；
2. 仅若 1 未返回，测试预定的 Sred 的 8 次幂。

这里 Sred 是全部旧原单位分子的乘积在 qλ,qv 下的余式，而不是用一个范数把它付成单位。源按预定 oldSupportAtoms 顺序逐项相乘，保留每步的两个普通短除商，回返

$$
S_{i-1}a_i=Q_{\lambda,i}q_\lambda+Q_{v,i}q_v+S_i.
\tag{14}
$$

这整条 DAG 证明 Sred 与实际 Sold 在两首一原关系商中相同。若返回 Sred^8，则它在旧原局部化图上是真单位目标。若两个目标都未返回，源如实保留整个泛型图或对应整域；不改目标、排序或预算。

8 次幂只是事前固定的候选。本文没有宣称它必定返回。

## 6. 所有旧支持及禁止的额外逆

基础分母支持只取 ζ、v、1−v、Ω，其原来源为 (7)。其余权分子支持来自

u、e、k、Vbar、Q、δ、ell、M、m、k+2、Q−2、Φ、k+4、T0、A*、J−Q、2u−1、P02。

此外只把已付几何单位 D、σ、K3、λ、t，以及本第一因子由 b0 推得的 μ，加入正幂支持目标。它们没有成为八元环里的矩阵逆。

每个原分母先按上述旧来源逐层 gcd 精除并乘回；不会仅凭一个名称把整多项式的零集删掉。所有未知原头、μA−4B、λ/v 判别式零面、W 的特殊纤维和共轭分量都保留。

明确不使用 Bv、μ+2ζv、G36、J、f、A1 的全图单位，也不反演任何依赖 λ/v 的支持范数。尤其 Bv0 图在当前纠错后仍保留，本次第一因子模型与其可相交。

## 7. 泛型终端：普通六原回返后才取纯 ζ 覆盖

泛型系数域固定为 Fp1009(ζ)，没有 ζ 数值抽样。设矩阵目标返回后得到四个普通 λ,v 乘子 γi。源重新普通短除

$$
\sum_{i=0}^3\gamma_iN_i-\mathcal T
=Q_\lambda q_\lambda+Q_vq_v.
$$

于是完整六原分子身份是

$$
\boxed{
\mathcal T=
\sum_{i=0}^3\gamma_iN_i
-Q_\lambda\alpha_\lambda N_4
-Q_v\alpha_vN_5.
}
\tag{15}
$$

两个普通首一商没有丢掉，最终回到完整 NV、Lb，而不是仅在八维余类里报一个目标或秩。

只有全部六个实际终端乘子和目标的 ζ 分母才进入 LCM。高斯临时 pivot 不单独变成旧单位。清分母后，源只除这六个乘子和目标共同的纯 ζ 内容，并重新返回整个普通身份。

最后再用实际 Dj 乘回：

$$
\mathcal T_{\rm int}=\sum_{j=0}^5(\beta_jD_j)F_j.
\tag{16}
$$

得到的非零纯 ζ 分母 d(ζ) 只在完整旧单位局部化下成为必要覆盖：若目标是 1，直接如此；若目标为 Sred^8，须同时使用 (14)、(13)，因为 Sold 在该原图为单位。

仅纯 ζ 的旧支持 ζ 可从 d 中精除；每层乘回。余下所有新 ζ 零点必须进入第 8 节。若余下常数才可以凭这个完整原返回关闭命名第一因子图。若没有泛型目标，则没有纯 ζ 覆盖，不会越过失败点继续做其它猜测。

## 8. 完整 ζ 因子与全部八元整域

对本次新非恒定覆盖作一次完整 Fp1009 因式分解，验证所有因子及重数乘回，按 (次数,完整系数序列) 排序一次固定，不按中途结果换序。

每个不可约 φ 都取整个

$$
K_\phi=\mathbb F_{1009}[\zeta]/(\phi),
$$

继而保全部

$$
K_\phi[\lambda,v]/(q_\lambda,q_v)
$$

的八维自由环境。不挑 λ 或 v 的根，不假可分，不删 λ⁴/v² 的重数。

如果某个旧单位分子在普通 Kφ[λ,v] 中恒零，则源码完整回返该分子为 φ 的普通倍数，才把整个域标为原支持禁止。不会因为它在某个选择的根上为零而删全域。

否则重新构造同一 8×32 全原矩阵，按固定 1、Sred^8 两目标求解。返回时，所有 Kφ 系数取次数小于 degφ 的完整代表，获得普通 Fp1009[ζ,λ,v] 身份

$$
\mathcal T_{\rm lift}
=\sum_{j=0}^5\beta_jN_j+\eta\phi.
\tag{17}
$$

φ 乘子由整个差的精确普通除法给出并乘回。再乘各原 Dj 返回六个真实原式及 φ。这里 qλ/qv 的乘子已由 (15) 完全进入 NV/Lb，没有藏一个不明的额外商关系。

若某域未返回目标，整个域及原重数都保留；即便其他域全成，也不宣布整图为空。所有记录只报实际完成 checkpoint，资源边界之后无输出的域不推测内部进度。

## 9. 原覆盖重数与厚度提升

不能只说所有约化剩余点为空。设新纯覆盖为

$$
C(\zeta)=c\prod_i\phi_i^{a_i}.
$$

第 7 节的完整终端身份先给 C 属于六原理想在旧支持局部化中的扩张。第 8 节的目标 1 或 Sred^8，通过普通 (14)、(13)、(17) 给

$$
(I,\phi_i)=(1)
$$

于同一个旧原局部化环。Sred^8 的这一步用的是逐 oldatom 的普通 DAG，不是支持集合或模幂的猜测。

先以互素 φi 的幂作 CRT 分解。在各 I+φi^ai 的 primary 分量内，写 1=x+yφi，x∈I；只有在这个分量里 yφi 幂零。有限几何级数遂将 1 提升入 I+φi^ai。所有 i 合并才关闭完整 C 厚度。既没有在全商中把某一个 φi 宣称幂零，也没有遗失大于 1 的重数。

若各域全返回，则结论仅是当前 Fp1009 W/b0/f0 且 T+uσ=0 命名原支排除。它不自动给特征零排空，不支付整个 W 的 μ，不推整个 f0、W 或不变子空间问题已关闭。

## 10. 执行边界与保存

本次只执行一个新的原输入、固定顺序和统一预算。全部有理参数定义、真 Gram、两首一来源、四 seed 与全三十二列从头作为这个新来源构建；没有恢复任何旧失败目标或其缓存系数。

发布前允许读取源码及 AST 语法，不运行数学。首算由根代理在准确源码发布后唯一启动。若超时、内存或实现错误，先保存真实最后完整 checkpoint 和退出状态，不额外继续、换顺序或提高预算。

输出仅小 profile、次数、因子重数、统计与规范 SHA；不保存可重算的完整多项式、矩阵或 stdout 系数缓存。正式结论须按唯一实际记录写出，尚未执行前不填成功、空性或因子列表。
