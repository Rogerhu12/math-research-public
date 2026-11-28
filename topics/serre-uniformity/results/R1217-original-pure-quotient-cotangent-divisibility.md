# R1217：原实际纯最高商的余切拉回阶与正权的 p 整除

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明，保持原 $p\equiv11\pmod{12}$ 行。** 对原 Jacobian 的一个已经存在的实际纯最高 BT 商，实际余切拉回在整个模 $\pi_0^{2m}$ 上为零。若取其真实惯性权 $+a$ 的余切向量，拉回到原最高新角色格后更准确地属于 $p\,q\Gamma_\pm$；权 $-a$ 的拉回仍具有 $\pi_0^{2m}$ 的原尺度。这里 $a=m^2$、$m=(p-1)/2$。

证明使用同一实际商映射的 crystalline functoriality 和 R1216 已付的混合 Hodge 首图。它不使用“一般 $p$-同源保持 tame Hodge jumps”这一错误断言，不由有理 $q$ 单独构造一个尚未存在的纯 BT 因子。

## 1. 实际商的量词与纯晶体的两个角色

沿用
$$
p=12g-1=6n+5>37,\quad m=3n+2,\quad
e_0=m(p+1),\quad R=W[\pi_0],\quad\pi_0^{e_0}=p,
$$
$$
a=m^2,\quad c=a-1,\quad
\mathcal G=E_m\mathcal J[p^\infty],\quad
\Lambda=H^0(\mathscr X,\omega_{\mathscr X/R}).
\tag{1217.1}
$$
$W=W(k)$ 包含原 tame 角色；$\sigma(\pi_0)=\xi\pi_0$、$\sigma|_W=1$。全部 Hodge / deck 记号先采用自然曲线拉回；协变翻译仍沿 R1035 的 Rosati 约定。

本篇从一个**实际存在**的同一原商开始，记其最高纯部分为 $\mathcal H$，以及对应的实际 BT 映射为
$$
f:\mathcal G\longrightarrow\mathcal H.
\tag{1217.2}
$$
例如先取原实际阿贝尔商，再在该商上用已经证明整的最高惯性型投影取 BT 因子；非 CM 的此步采用 R1191 的原整分型，CM 情形采用其完整 CM BT 来源。若原商同时含别的 primitive 型，本篇只应用于这样实际取出的最高部分。没有从 $q=U/p$ 在环境有理 cohomology 上存在，倒推 (1217.2) 已经整地存在。

所说“最高纯”指这个实际部分的泛纤维惯性型只有原 $\tau_m$，没有 $\mathrm{PS}_{m-1}$。因此其 rational special crystalline module 的 tame 角色准确属于
$$
\{\xi^a,\xi^{-a}\}.
\tag{1217.3}
$$
这个箭头来自实际商与同一个原型的 good-reduction comparison：原商在 $R$ 上有好约化，泛纤维的 potentially crystalline representation 在 $R$ 上的晶体，正是实际特殊 BT 的晶体，并保持 tame descent。原最高 WD 型的两个字符因而给 (1217.3)。这没有把一条虚拟有理 Hodge 线当作实际 BT。

令
$$
M_{\mathcal H}=\mathbb D(\mathcal H_k)(W)
$$
采用一阶 cohomology / 余切的约定。$M_{\mathcal H}$ 无挠，tame 阶 $e_0$ 为 $p$-单位；真实 character averages
$$
e_j=\frac1{e_0}\sum_{r=0}^{e_0-1}\xi^{-jr}\sigma^r
$$
整地作用。由 (1217.3)，其他 $e_jM_{\mathcal H}$ 有理化为零，故它们本身为零。因此
$$
\boxed{\quad M_{\mathcal H}=M_a\oplus M_{-a}.\quad}
\tag{1217.4}
$$
这一步保持实际格，而非只记录有理角色。**没有**由 (1217.4) 断言全部特殊 Hodge 都在其中某一边；其在两个角色内的维数仍可依实际同源格而变。

## 2. 同一 first-PD 晶体中的常数映射

置 $S_1=R/(\pi_0^2)$。按 R1216 §2 的合法平方零 PD 结构，
$$
\mathbb D(\mathcal H_k)(S_1)
=(M_{\mathcal H}/p)\otimes_kS_1,\qquad
\mathbb D(\mathcal G_k)(S_1)
=(M_{\mathcal G}/p)\otimes_kS_1.
$$
这两条是同一个 nilpotent-PD 晶体评价，不是任选的 de Rham 平凡化。

写 $H_{\mathcal H}=\operatorname{Fil}_{\mathcal H,k}$。实际 Hodge 变形的 tangent 只能取 source/quotient 的角色差 $0,2a,-2a$。但
$$
2a\equiv-2m,\qquad -2a\equiv2m\pmod{e_0},
$$
其中没有 $\pi_0$ 的角色 $1$。实际特殊纤维的 Hodge 标记给
$$
\boxed{\quad
\operatorname{Fil}_{\mathcal H,S_1}
=H_{\mathcal H}\otimes_kS_1.
\quad}
\tag{1217.5}
$$
若同一角色内部的 Hodge 与 quotient 都非零，可能出现的角色差是 $0$；因图在 $\pi_0=0$ 为零且 $S_1$ 只有次数 $0,1$，这个差也不给一次项。这解释为何本论证不需要把 $H_{\mathcal H}$ 假定为整个 $M_a/p$ 或整个 $M_{-a}/p$。

crystalline functoriality 把实际映射 $f$ 在上述两个评价中的矩阵准确写成
$$
F=f_k^*\otimes_k S_1.
\tag{1217.6}
$$
它是原特殊纤维 crystalline morphism 的常数基变换；不能换成一个另选基下“看似常数”的矩阵。

实际映射保持 Hodge。对 $h\in H_{\mathcal H}$，(1217.5)–(1217.6) 给出常向量 $f_k^*h$，它必须落在 R1216 的实际混合图
$$
\operatorname{Fil}_{\mathcal G,S_1}
=\operatorname{graph}(\pi_0\phi_1).
$$
因此
$$
f_k^*h\in\operatorname{Fil}_{\mathcal G,k},
\qquad \phi_1(f_k^*h)=0.
\tag{1217.7}
$$
R1216 (1216.16) 的完整核准确为 centre 的 $k\,db/u$，惯性权是 $c=a-1$。另一方面，(1217.4) 及实际 $f$ 的 tame 相容性使 $f_k^*h$ 只有权 $\pm a$。这两个条件交集为零，所以
$$
\boxed{\quad
f_k^*H_{\mathcal H}=0.
\quad}
\tag{1217.8}
$$
再代回 (1217.5)–(1217.6)，得到更强的实际一阶结论
$$
f^*\omega_{\mathcal H}\equiv0\pmod{\pi_0^2\omega_{\mathcal G}}.
\tag{1217.9}
$$
这里只知道特殊纤维 pullback 为零还不够；(1217.5) 的 source Hodge 常值性与同一常数晶体矩阵，准确支付了多出来的一阶。

## 3. 同一个合法小 PD 环给全部 $\pi_0^{2m}$ 消失

实际上可取
$$
S_0=R/(\pi_0^{2m})=k[\pi_0]/(\pi_0^{p-1}).
$$
如 R1035 (1035.5)，在 $(\pi_0)$ 上取
$$
\gamma_j(x)=x^j/j!\quad(j<p),\qquad
\gamma_j(x)=0\quad(j\ge p).
$$
这是 nilpotent PD 结构，所有需要的次数小于 $p$；越界项因 $(\pi_0)^{p-1}=0$ 消失。它由原 tame descent 保持。

实际纯 Hodge 图的系数仍只可能有角色 $0,\pm2a$，而 $S_0$ 的正次数为 $1,\ldots,2m-1$。最小允许正角色是 $2m$，故
$$
\operatorname{Fil}_{\mathcal H,S_0}
=H_{\mathcal H}\otimes_kS_0.
\tag{1217.10}
$$
Grothendieck–Messing 因而也给保持原特殊标记的实际 BT 同构
$$
\mathcal H\otimes_RS_0
\simeq\mathcal H_k\times_kS_0.
\tag{1217.11}
$$
此处只涉及这个已存在的纯 source；R1216 说明 mixed $\mathcal G/S_0$ 本来就不能同样宣为常数。

映射 $f$ 在 $S_0$ 的晶体评价仍为 $f_k^*$ 的常数基变换。由 (1217.8)、(1217.10)，实际余切全部映为零，于是
$$
\boxed{\quad
f^*\omega_{\mathcal H}
\subset \pi_0^{2m}\omega_{\mathcal G}
\subset \pi_0^{2m}\Lambda.
\quad}
\tag{1217.12}
$$
这是一条真实 pullback 的整包含。它没有选取一个未经证明 Hecke 稳定的 $W$-Hodge 补空间，也没有把 (1217.11) 外推成整个 $R$ 上的常数群。

## 4. 正惯性权的实际 p 整除

令 $P_\pm=q\Gamma_\pm$，沿 R1215 的同一纯空间与实际基。对正自然 deck，
$$
P_+=\bigoplus_{j=1}^{n}W\Omega_j\oplus W\Omega_A,
$$
$$
L_{\mathrm{sat},+}
=\bigoplus_{j=1}^{n}R\Omega_j\oplus R H,
\qquad H=\Omega_A/\pi_0,
\tag{1217.13}
$$
其中 $\Omega_j$ 的惯性权为 $a$，$H$ 的权为 $c=a-1$，且这些向量的特殊约化实际独立。负 deck 有 $L_{\mathrm{sat},-}=R P_-$，一组 $W$-基全部具有权 $a$ 且特殊 generic 底独立。

若 $\omega\in\omega_{\mathcal H}$ 的真实惯性权是 $+a$，将 $f^*\omega$ 投到任一原新 deck 部分。其有理像在同一最高纯空间，因而整像位于 $L_{\mathrm{sat},\pm}$。正部分按原角色准确写为
$$
(f^*\omega)_+
=\sum_jd_j\Omega_j+d_A\Omega_A,\qquad d_j,d_A\in W.
\tag{1217.14}
$$
这里 $H$ 的系数必须为 $\pi_0d_A$，不允许将它当作一个普通 $W$ 系数。由 (1217.9) 及 (1217.13) 的真实 $R$-独立性，所有 $d_j$ 的单位约化先被杀；随后 $\pi_0d_AH$ 的一次项也被杀。因为
$$
W\cap\pi_0R=pW,\qquad
W\cap\pi_0^2R=pW,
$$
得到所有 $d_j,d_A\in pW$。负部分以其饱和基同理。因此
$$
\boxed{\quad
(f^*\omega)_\pm\in pP_\pm
\qquad\bigl(\sigma^*\omega=\xi^a\omega\bigr).
\quad}
\tag{1217.15}
$$
这不是只说 pullback 没有单位 generic 项；原额外 $\Omega_A=\pi_0H$ 方向也含一个真正的 $p$。

若商和映射本来保持自然 deck，可直接对其两个余切角色使用 (1217.15)。一般先在原目标 $\Lambda$ 上作阶三的单位投影；该表述不额外假设给定商已选好 deck eigenbasis。

## 5. 负惯性权保持的准确尺度

若 $\sigma^*\omega=\xi^{-a}\omega$，原角色计算在 (1217.13) 给
$$
-a-a\equiv2m,\qquad -a-c\equiv p\pmod{e_0}.
$$
故正部分准确形如
$$
(f^*\omega)_+
=\pi_0^{2m}\sum_jd_j\Omega_j+\pi_0^p d_AH
=\pi_0^{2m}\left(\sum_jd_j\Omega_j+d_A\Omega_A\right),
\quad d_j,d_A\in W,
\tag{1217.16}
$$
而负部分为 $\pi_0^{2m}\sum_jd_j\Omega_j^-$。因此
$$
\boxed{\quad
(f^*\omega)_\pm\in\pi_0^{2m}P_\pm
\qquad\bigl(\sigma^*\omega=\xi^{-a}\omega\bigr).
\quad}
\tag{1217.17}
$$
本篇不宣这些 $d$ 中有单位，也不将某一个实际 CM pullback 的首中心认作 $A$ 或 $S_+$。R1212 §8 的真实 CM 负权来源可消费 (1217.16)，其更细位置仍由原 CM 来源另行决定。

## 6. 实际所得与下一比较

两种真实 source Hodge 权的准确包含为
$$
\begin{array}{c|c}
\text{source 权}&\text{原新 pure 角色格中的 pullback}\\ \hline
+a&pP_\pm\\
-a&\pi_0^{2m}P_\pm
\end{array}
\tag{1217.18}
$$
它们均落在 (1217.12) 的真实 $\pi_0^{2m}$-深度内，但第一行多了不可省略的 $p$。

这里没有证明两行中哪一行在给定非 CM 同源格出现，也没有证明这些包含是等式。一般 $p$-同源可以改变 tame Hodge jumps；不能从 R1212 的有理二次 twist 直接删掉这一量词。后续仍须把同一实际商的余切 / Lie 格、极化与原 log 列一同运输。R1210–1214 的 packet 或 pure 形式单位，不因本篇自动成为指定 $C$ 或 whole-MW 的单位法向。Serre 主目标仍 OPEN。

## 来源与核验

- R1191：给定原实际非 CM 商中的整分型；R1193、R1195：原最高 mixed 型与实际 $E_m$-BT 因子。
- R1216 §§1–5：实际 first-PD 图、同一晶体平凡化、全部权、完美交叉与准确核 $k\,db/u$。
- R1035 §2、R1198 §3：已实读 Messing nilpotent-PD deformation / morphism 比较；本篇另写全部 PD 环、角色次数与常数映射的证明。
- R1215 §§2–4：正方向的 $\Omega_j,H=\Omega_A/\pi_0$ 实际饱和基、负方向的饱和性。
- R1212 §8：实际 CM 全 BT 的负权及其 pullback 尺度；本篇不将该 CM 个案推广成任意同源格的权不变性。
- Halle–Nicaise, *Jumps and Monodromy of Abelian Varieties*, Documenta Mathematica **16** (2011), 937–968, [正式全文](https://ems.press/content/serial-article-files/26137)，p.952, Corollary 4.5 / Remark 4.6：逐个 Hodge jump 仅对 prime-to-$p$ 同源自动不变，tame 情形的 $p$-同源亦可改变。这里用于明确排除该捷径，不作为 (1217.8) 的替代证明。

全文为纸面证明，未执行数学程序。o2_high_coefficient 独立窄核同一 first-PD 常数晶体映射、核与角色的交集、模 $\pi_0^2$ 消失及 (1217.15) 的两种真实基系数；一般同源边界另经 root 与 global_route 亲读正式原文。


补充独立核验（root / o2，2026-11-28）：§3 的 S₀ 在 (π₀)^(p−1)=0 下满足全部 PD 乘法、加法与迭代关系，并与 W 的标准 p-PD 相容。选取 tame 稳定特殊 Hodge 补空间后，实际图在正次数 1,…,2m−1 无角色 0、±2a，故确为常值；同一 crystalline morphism 是 f_k* 的常数基变换，合 §2 准确核即得全 π₀^(2m) 消失。root 与 o2 分别独核此加强及保持特殊标记的 Grothendieck–Messing 比较；没有将 mixed G 当作常数群。
