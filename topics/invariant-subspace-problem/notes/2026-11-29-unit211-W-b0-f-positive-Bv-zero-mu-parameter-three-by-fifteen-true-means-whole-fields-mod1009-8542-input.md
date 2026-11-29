> **2026-11-29 更正：原整个 Bv 排除/单位性已撤回。** 此输入使用的 e207 第一 dual 均值错误；泛覆盖不属于正确原系统。只保留最终坏E1乘子为零的十四个条件原纤维。见[完整更正](../results/R150-appendix-e207-dual-E1-correction-withdrawn-Bv-cover-and-retained-fourteen-conditional-fibers.md)。源不重跑。

# W/b0/f=0/Bv=0：新 μ 参数、首一 ξ³、五个真实原行及完整 μ 剩余域首次输入

## 1. 冻结身份、范围与唯一预算

本文只定义一个尚未执行的真正新目标。它位于当前 W/b0 原图的 **f=0、Bv=0 附加剩余图**，系数特征固定为 p=1009。不能把该附加图中的 μ、J、2−ξ 等单位移到整个 W。

冻结源码：

- 文件：2026-11-29-unit211-W-b0-f-positive-Bv-zero-mu-parameter-three-by-fifteen-true-means-whole-fields-mod1009-8542.py。
- Git blob：e207f66feecb80956918149eb05418ffc2cdbde7。
- UTF-8：27,565 B。
- SHA256：2366552ac1f5cebb27f5bea724a980c90c20a08ed31c0a59c5e7c09ada050ce9。
- 状态：已全文静读并 create/fetch 逐字核回；**未执行数学**。
- 零源码依赖，自含 Fp1009 算术及原 Gram 定义。唯一首次绝对 120 秒、1 GiB，外驱动 135 秒。从入口设定一个时钟；不重置、不补时、不重试、不换顺序。

本输入不再生已成 C14/C17/C20，不执行旧 qλ、36 类 minor、固定 47 阶投影或任何冻结尾。此处五个原行、μ 参数与 ξ³ 的十五列是新数学输入，不是对任何旧目标改域或换算法。

直接来源为：

1. [Bv0 的 J 单位与完整 NV 首一 μ²接口](../results/R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)，blob 0a81586056b6cc0fc987c7aca09377419edabdd4。
2. [Bv0 的 μ、Y 与 singleton shift 单位](../results/R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)，blob 38147c2f3d3efaa51f6d40b7726f54311065203c。
3. [新 μ 参数首一 ξ³与完整 NV 接口](../results/R150-appendix-unit211-W-b0-Bv-zero-mu-parameter-monic-xi-cubic-and-original-NV-interface.md)，blob 1992286745f69f1e578059ef07cfd8da1cf65ef5，9,670 B，SHA256 ed888487ab56fe943f9c17f353a73e2b35f8ced4cff01a88aa696fe376ff1c4f。
4. 当前原 W 的 1009 单位结果。特别 D、σ、K3 的来源是 [整 D 正阶排除](../results/R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)。λ 和 t 已在各自完整原剩余支中支付。这些量在本源只作为正目标的旧单位支持，不发生对 D、σ、K3、λ、t 的除法。

不反演 G36，不预设整个 W 的 μ、f 或 A1 为单位，不借模物理秩。

## 2. 新参数及普通 W3 来源

为免混淆，令

$$
B_\mu=2\mu^2+7\mu+7,\qquad Y_\mu=2\mu+3,\qquad
n=\mu^3-9\mu-14,\qquad c_J=2-\xi,\qquad C_\kappa=n-\xi B_\mu.
$$

已刊 Bv0 原理想给 μ、Bμ、Yμ、cJ 为单位，且

$$
\kappa=\frac{C_\kappa}{2\mu^3},\qquad
u=\frac{C_\kappa Y_\mu}{\mu^2c_JB_\mu},\qquad
\ell=\kappa(\xi+2).
\tag{1}
$$

取 e=u−1、s=2u−1，并定义

$$
B_w=s-\xi,\qquad C_w=u\xi-s,\qquad N_w=(2-\xi)B_w+C_w,
\qquad k=\frac{2B_w}{C_w},\qquad Q=ek,\qquad V_b=uk+2.
\tag{2}
$$

当前原权图中 Bw、Cw 均为旧单位，因为原双向图有

$$
B_w=\frac{Q(2u-1)}{V_b},\qquad
C_w=\frac{2e(2u-1)}{V_b}.
$$

注意 (1) 的 ell 是独立定义的 κ(ξ+2)；不能在裸有理函数域内擅自改成 uNw/Bw。两者的差正由下面唯一新三次控制。令

$$
\mathcal W=(\ell/u-2+\xi)B_w-C_w.
$$

定义完整普通多项式

$$
\begin{aligned}
W_3={}&2Y_\mu C_\kappa[(\xi+2)B_\mu-\mu Y_\mu]\\
&-\mu^2(\xi+1)(4-\xi^2)B_\mu^2
-2\mu^3B_\mu Y_\mu(\xi^2-\xi-1).
\end{aligned}
\tag{3}
$$

源码逐式返回

$$
W_3=2\mu^3B_\mu Y_\mu\mathcal W,\qquad
[\xi^3]W_3=\mu^2B_\mu^2.
\tag{4}
$$

因此

$$
q_\xi=W_3/(\mu^2B_\mu^2)
$$

在只反演 μ、Bμ、Yμ 的纯 μ 基环上首一三次。它的全部 ξ 根及全部重数都保留。

所有完整原权量使用

$$
\delta=1-Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$

$$
V_2=2u-\ell Q,\quad T_0=V_2-2u^2,\quad
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,
$$

$$
\Phi=T_0+4u-4+Q,\qquad
P_{02}=(2-3u)V_2-Qu+2u^3,\qquad \theta=u-\ell Q.
\tag{5}
$$

必要的普通误差是

$$
\frac{J}{uQ}-c_J=\frac{\mathcal W}{B_w},\qquad
\frac{A_*}{uQ}-(\xi+2)=-\frac{\mathcal W}{B_w}.
\tag{6}
$$

故 A*κ=uQell 以及旧 W 权式在此新坐标中只 **模 W3** 成立。源码为每个使用它们的误差生成完整 W3 乘子并回乘。实现可以先约掉误差分子与 W3 的实际 gcd，再构造候选乘子；但该乘子的全部剩余分母随后必须通过旧单位支持检查。任何未付 W3 因子若残留在分母，检查即失败，不能把 W3 当单位。首一 qξ 的普通商项一直运输到最终回返。

## 3. 同一点的真实 Gram、七个原分子与五个新行

置

$$
\lambda=(\mu+3)/2,\quad T=\kappa\mu,\quad
\sigma=\frac{\kappa\xi\mu}{2m},\quad
A=2\lambda^2-2\lambda+1,\quad B=4\lambda^3-6\lambda^2+3\lambda-1,
$$

$$
D=\ell A-T^2,\qquad K_3=\ell^2B-3\ell TA+2T^3,\qquad
H=K_3-2mD\sigma.
$$

参数 (1) 已解原 F3、RH，两者在源中作为普通有理式完整返零；H 亦按完整 E2/E3 恒等式返零。它仍保留在七原来源列表中，不把其标签隐去。

f=0 时令

$$
S=\frac{(1-u)T_0-\lambda P_{02}}Q,\qquad
H_0=T_0-2\kappa Q,\qquad
L_0=P_{02}\ell+\kappa[2(1-u)T_0-3P_{02}],
$$

$$
t=-\frac{H_0S+L_0}{bc\Phi},\qquad
V=S+bct,\qquad W_1=T_0/2,
$$

$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad A_1=-2S.
\tag{7}
$$

这是原 b0/N0/P1 的同点恢复；准确常数为 (1−u)T0，不是 (1−ell)T0。

源码在完整二次代数 ρ²=δ 上取

$$
b=(\ell+m/\rho)/2,\quad c=(\ell-m/\rho)/2,\quad
p=1+\rho,\quad q=1-\rho,\quad X=x+\rho y,\quad Y=x-\rho y,
$$

并重建原四行

$$
(0,0,p,q),\quad(0,A_1,r_B,r_C),\quad(p,r_B,0,t),\quad(q,r_C,t,0),
$$

其中 rB=X−(1−ell)p−ct、rC=Y−(1−ell)q−bt。乘法的第一个 jet 为 v0w1+v1w0，绝不用错误的单分量平方。真均值为

$$
E_j=\tau(g_j^2)-2\tau(dg_j)-2d_j^2+2F_2d_j.
$$

完整原 N4 保留两个 F2 项：

$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)
-4\tau(v)\tau(dv)+2F_2\tau(v)^2+\tau(vKv).
\tag{8}
$$

原值向量取

$$
v=(1,\lambda-1-T,\,
1+(T+m\sigma)/\ell-\rho\sigma,\,
1+(T+m\sigma)/\ell+\rho\sigma).
$$

实际原返回含 F2=0、E0=0、两 singleton 共轭、τ(v)=λ，以及完整 E2/E3/H/NV 关系。

七原有理式按固定顺序为

$$
(q_2,\ E_2,\ H,\ N_4(v),\ E_1,\ E_{B,e},\ E_{B,o}).
\tag{9}
$$

其中

$$
E_2=(M\sigma^2-D)/\ell,\qquad
H=\ell(2m\sigma+3T)E_2-\ell^2E_{3,c},
$$

$$
\begin{aligned}
C_*&=A_*m^2+J\delta\ell^2,\\
a_d&=M\ell^2Q(3-4\lambda)+MA_*T^2
       +2MuQ(3-2\lambda)\ell T+DC_*,\\
q_2&=2a_d/\ell.
\end{aligned}
\tag{10}
$$

本源始终用完整 ad；不能把依赖 W3 的 κA*=uQell 当成裸恒等式来替换它。

新五行固定为

$$
(E_*,\ \widehat N,\ E_1,\ E_{B,e},\ E_{B,o}),
\tag{11}
$$

其中

$$
E_*=\kappa^2\mu^2(4m^2+M\xi^2)-4m^2\ell A=4m^2\ell E_2,
$$

$$
R_v=(T^2+2mT\sigma-M\sigma^2)/\ell^2,\quad
G_v=(-uT-(u^2-\ell^2Q)\sigma)/\ell,\quad w=\lambda-1-T,
$$

$$
N_4(v)=2(-R_vS+wG_v),\qquad
\widehat N=Y_\mu S+u c_JwG_v.
$$

令 QB=−q2/(uQM)−8m²E2/M。已刊原接口给出

$$
\widehat N=\frac{u c_J}{2}N_4(v)
+\frac{uS}{2\ell}QB-\frac{u c_JS}{\ell}E_2
\pmod{W_3}.
\tag{12}
$$

源码不省略这个模号，而是为 (12) 及全部五行实际保留普通 W3 乘子。对每个七原有理式写 Fj=Nj/Dj，Dj 的全部支持均旧付。对五行分别同时清其值、七个真实乘子及 W3 乘子的分母，得到普通多项式 Pi、Bij、Wi 与旧单位 ci，实际返回

$$
P_i=c_i\,(\text{第 }i\text{ 个新行})
=\sum_{j=0}^6B_{ij}N_j+W_iW_3.
\tag{13}
$$

五行只是充分用于排除的必要原条件；本文不称它们单独等价整个 I6/I11。

## 4. 全部旧支持与不反演范数

源码逐项列出并支付下列权原子及其真实有理分母：

u,e,2u−1,Bw,Cw,ξ,ξ+2,u−ξ,Nw,cJ,μ,Bμ,Yμ,Cκ,k,Vbar,Q,δ,ell,M,m,k+2,Q−2,Φ,k+4,T0,A*,J−Q,P02。

这里 ξ、ξ+2、u−ξ、Nw 的单位性来自原双向图和已付 m/ell/u/κ/σ/T；Cκ=2μ³κ；Bw,Cw 来自 (2) 的双向公式。支付发生在原命名图中，不称裸 R0[ξ] 中这些元素都是单位。

此外 D、σ、K3、λ、t 仅加入旧单位 **正目标支持**，不把它们作为公式分母。将所有非零非恒定分子按固定顺序归一并去重，记其乘积为 Sold。源码不计算它的范数，不把任何 ξ 依赖分子或该范数加入纯 μ 的可逆集合。

为避免展开巨大乘积，Sold 通过首一 qξ 逐因子短除得到 Sred。每一步都实际返回

$$
S_{\rm old}^{(j)}=q_\xi Q_j+S_{\rm red}^{(j)}.
$$

因此在原局部化商上 Sred 是单位。其三次幂只是预定的正目标；是否属于原列像必须实际检查，不凭维数假设它成功。

## 5. 新完整 3×15，固定顺序及泛参数目标

在

$$
R_0=\mathbb F_{1009}[\mu,\mu^{-1},B_\mu^{-1},Y_\mu^{-1}],
\qquad \mathcal E=R_0[\xi]/(q_\xi)
$$

中，1,ξ,ξ² 是真正自由三元基。五个普通 Pi 分别乘 1,ξ,ξ²；列顺序严格为先 ξ⁰ 的五行，再 ξ¹ 的五行，再 ξ² 的五行。每列的普通商、余式和三个坐标均回乘，得到完整 3×15 矩阵。

泛参数阶段仅在 Fp1009(μ) 上对这十五个固定列做完整 Gaussian 约化，保留每个基行对原十五列的全部系数，并返回所有三个坐标。不得在结果后挑别的列或投影。

目标顺序事前固定：

1. 1；
2. 只有 1 未返回时，计算 Sred 并测试 Sred³。

若两者都未返回，记录完整泛参数支仍保留、无纯 μ 覆盖，结束该唯一输入。没有继续猜幂、追加新式或更换算法的尾。

若一个目标 T 返回，先合并十五列为五个普通 ξ 乘子，再通过 (13) 运输到七原分子。全部首一短除的普通商显式并入 W3 标签，得到完整普通身份

$$
T=\sum_{j=0}^6 a_j(\mu,\xi)N_j+a_W(\mu,\xi)W_3.
\tag{14}
$$

这里的所有系数都在 Fp(μ)，而不是只给三维余类等式。

## 6. 实际终端清分母、共同内容与新 μ 覆盖

只对 (14) **已经合并的七个原乘子、W3 乘子及目标** 的全部实际系数取纯 μ 分母最小公倍数 d。不得把过程中的全部主元乘积当作终端分母，也不能忽略某个原乘子。

清分母后，取 d 与全部七原乘子、W3 乘子及目标系数的共同纯 μ 因子 g，一起精除，完整回返两侧。记约后的 d 为 d0，得到

$$
d_0T=\sum_{j=0}^6 A_jN_j+A_WW_3.
\tag{15}
$$

再把每个 Dj 乘回对应原乘子，实际返回

$$
d_0T=\sum_{j=0}^6(A_jD_j)F_j+A_WW_3.
\tag{16}
$$

这一步不是只记录原分子的理想包含。七个实际有理式的全部原分母都被运输回原值。

从 d0 只剥 μ、Bμ、Yμ 的真实 gcd 层，每层完整精除回乘。其余全部纯 μ 因子组成新 cover Cμ，零面全部保留。如果 Cμ 为非零常数，则固定目标是原图单位，足以排当前命名剩余图；只有实际出现这一返回时才报告该结论。

不从泛参数域的 target=1 直接宣全图空；新 μ 零面必须进入下一节。

## 7. 全部 μ 因子、整个 ξ³与 ordinary 原返回

仅对这个新 Cμ 做一次完整 Fp1009 因式分解。源逐因子乘回核 Cμ，记录所有重数，并按固定的次数/系数次序处理全部不可约因子 φ。

每个

$$
K_\phi=\mathbb F_{1009}[\mu]/(\phi)
$$

都保留整个域，不选某个根或嵌入。所有非零系数逆都通过完整 Fp[μ] Bézout 和乘回 1 支付。

若某个旧支持分子在普通 Kφ[ξ] 中恒为零，记录该整个 μ 域被原旧单位排除。不是只挑一个 ξ 根；非恒零旧支持的零分量继续保留在自由三元环境中。

否则保持整条首一三次

$$
K_\phi[\xi]/(q_\xi)
$$

及它的所有 ξ 重数。不能分解后只保一个 ξ 根，不能在未知 ξ 依赖原子处直接做域逆。重新构造全部十五个原列和完整三坐标返回，然后仍按固定 1、Sred³ 顺序测试。

成功时先在普通 Kφ[ξ] 中返回七原分子与 W3 的完整身份，再把每个 K 系数提升为次数小于 degφ 的 μ 多项式。实际差多项式必须被 φ 整除，并最后返回

$$
T_\phi=\sum_{j=0}^6 A_{j,\phi}N_j+A_{W,\phi}W_3+A_\phi\phi
\quad\text{in }\mathbb F_{1009}[\mu,\xi].
\tag{17}
$$

还要乘回全部 Dj，返回普通七原 **有理值** 加 W3、φ 的同一个身份。所有新首项下降与 qξ 的非约化根都在这一步内保留。

若该域两个目标都未返回，记录 retainedEntireField 并完整保留该域；不推测是缺哪个根，不改变排序、目标、预算或源码。

若返回的是 Sred³，逐 old-atom/qξ 的完整 DAG 给出 Sred≡Sold 模 (φ,qξ)，从而 Sred³≡Sold³；Sold 是当前原局部化环中各旧单位分子的乘积。因此 (17) 严格给出

$$
(I,W_3,\phi)=A_{\rm old},
\tag{18}
$$

而不只是某个约化纤维的点集为空。返回 1 或旧单位在整 Kφ[ξ] 中恒零时同样得到 (18)。这里 I 由七个真实原式生成；无需反演 Sold 的范数。

Cμ 的原重数通过正确的 CRT 分量恢复：先由已返 Cμ∈(I,W3) 分成各 φ^a 主分量，在该分量中才有 φ 幂零。由 (18) 写 1=i+bφ，其中 i∈(I,W3)，于是

$$
1=\left(\sum_{j=0}^{a-1}(b\phi)^j\right)i+(b\phi)^a
$$

使整个 φ^a 分量为零，最后把全部互素主分量合成。不能把一个 φ 的幂在未作 CRT 的整个商中直接称幂零，也不能只凭 reduced fibers 空就跳过厚度。被旧单位恒零排除的域同理。此论证始终发生在特征 1009 的当前原剩余代数中，不从模返回外推 QQ 空性。

## 8. 输出、失败边界与允许的结论

源仅输出可审计的小 profile、次数、项数、规范 SHA、列/普通乘子回返计数与阶段时刻，不打印可重算的大系数缓存。

预定阶段依次为：

1. 新 W3、五个真行及完整七原普通桥；
2. 泛参数完整十五列和实际秩；
3. 固定目标的完整七原/W3 返回及实际纯 μ cover；
4. 新 cover 完整因式分解；
5. 每个完整 Kφ 的旧单位排除，或十五列/固定目标/普通原+φ+W3 返回，或完整 retained；
6. 只有全部域实际处理完才给最终 absent/closed/retained 汇总。

到绝对预算、内存、断言或库错误时，只已实际输出的完整 checkpoint 可登记；其余整域和原尾全部冻结。不会在失败后改顺序重开某个域或提高资源。

允许的最终数学范围至多是：当前 W/b0/f=0/Bv=0 的 p=1009 原剩余图被这些必要原条件排除，或得到新的必要纯 μ 覆盖及准确保留域。本文没有预记任何秩、cover 次数、因子数、单位返回或排空。即使该图排空，也不推出整个 W、未附加 Bv0 的 f0、一般 μ 图或 invariant-subspace 问题已经排空。
