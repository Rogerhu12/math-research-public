# unit211 原 R=0,∞ 两端的真实尺度、一般迹及完整五均值二元模型

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；零数学程序执行。** 本篇把已成的两端四位置必要式接回同一点的真实活动代数、一般 Frobenius 迹和全部五个 mean 来源。关键新增是：单位点的真实 value 与 A 一阶 germ 同时恢复所有活动 L 尺度；零点活动值在两端均是具有常数单位三次头的固定多项式。因此无须反演新的 U 值差、Vandermonde 或 norm，三个一般迹坐标可换成两个 ordinary 矩和零点 mean。真正第二矩给首一二次，全部活动 mean 给其整个二元环境中的四个一次值。

同一恢复还可承载全部原 P/N 系数。本文给出完整普通回返和固定有限列呈示，但没有执行这些列，没有证明四位置式或最终临界商有限、非零或为空。R 是外部单位值点，本文没有在 R 上施加 mean。

## 1. 来源与同一原图

采用：

- [原 R=0,∞ 两端四位置式](R150-appendix-unit211-exact-double-ruling-original-R-zero-infinity-four-low-position-equations.md)，原 blob c5377b9fe8c3bc73dcf775f5686e08b6e712c022；
- [完整六 mean 与五个真实误差](R150-appendix-unit211-physical-complete-mean-gradient-and-seventeen-Hermite-quotient-ideal.md)，当前规范 blob e335e14741b31331dc08085f895b28ba92943d6b；
- [完整物理 P/N 与 Hermite 普通来源](R150-appendix-unit211-physical-curve-Hermite-remainders-and-seventeen-complete-gradient-quotient-coefficients.md)，原 blob e0aecf8e987eebcf2de25d7df242d0685a0ce2c7；
- [精确二重的同根及全 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，原 blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6。

始终保真实光滑 (1,4) 嵌入、Q(E)=0、单位点 E 在曲线上、其唯一外部原像 R 的精确二重接触，以及实际标记活动支撑 2A+B+C。四次 g 真为
$$
g(t)=(t-A)^2(t-B)(t-C);
$$
它不是任意四次；三个活动位置互异，均与 R、Z 不同。所有原非零尺度、真实 first germ、无基点条件及其已付单位继续保留。一般 trace 的 a_tr 不设零，也不借旧 W 或 a=h=0 图。

原 R=∞ 采用原参数；原 R=0 采用前篇已明确的反序参数 t=1/t_old，同时把固定 K 换为 P_rev K P_rev。后者不是复制前者的数值。两端活动点都在适配参数的有限部分；原 R=0 时原活动无穷远成为 t=0，仍完整保留。

两端的整个相位仍是
$$
\eta^2-3\eta+3=0.
\tag{1}
$$
前篇的四位置式及所有头条件照原样保留，不选择一个共轭根。

## 2. 单位点 value 与真 germ 恢复 L，而非只恢复三个值

在真实活动代数中，物理行是
$$
w_0=v(A)/L_A,\qquad
w_1=\frac1{r_A}\left.\frac d{dt}\frac{v(t)}{L(t)}\right|_A,
\qquad w_B=v(B)/L_B,\quad w_C=v(C)/L_C.
$$
单位点关联给同一完整行
$$
q(R)=\kappa\mathbf1,\qquad \mathbf1=(1,0,1,1).
\tag{2}
$$
真实四截面无基点，故 q(R) 的坐标共同为单位；由 (2) 直接知 κ 为单位。

令
$$
\ell(t)=v(t)^{\mathsf T}K^\sharp v(R),
$$
其中 v(R) 和 K^\sharp 都用本端实际列规范。由 (2) 的三个值及 A 的一次系数，
$$
\boxed{L_A=\ell(A)/\kappa,\quad
L'_A=\ell'(A)/\kappa,\quad
L_B=\ell(B)/\kappa,\quad L_C=\ell(C)/\kappa.}
\tag{3}
$$
这里 A 导数没有被省掉。若记关联误差为 e_0=q_0(R)-κ、e_1=q_1(R)，直接有普通式
$$
\kappa L_A-\ell(A)=-L_Ae_0,
$$
$$
\kappa L'_A-\ell'(A)=-L'_Ae_0-r_AL_Ae_1.
\tag{4}
$$
B、C 的式同第一条。将 (4) 代回值与一阶商的有限差商，便回到完整原尺度；所除的 L、κ、r_A 都是原单位。

因此在整个四元活动代数中准确有
$$
\boxed{w(t)=\kappa\,v(t)/\ell(t).}
\tag{5}
$$
这保留双点 value 的加项以及 derivative，不是将 w_1 当一个简单点。Z 的 L 值也一致为零，因为真实 h(Z,R)=0 已给 \ell(Z)=0。

## 3. 两端真正的线性尺度和固定三次零点值

下表全取前篇同一原核和零点列；K_Z(t)=v(Z)^{\mathsf T}K^\sharp v(t) 保原 Z 列的尺度：

| 原端 | 适配零点 | \ell(t) | K_Z(t) | \mathfrak a(t)=K_Z(t)/\ell(t) |
|---|---:|---|---|---|
| R=∞ | −1 | −(t+1) | 5t⁴+36t³+63t²+38t+6 | −5t³−31t²−32t−6 |
| R=0 | 1/5 | 5t−1 | −4000t⁴+3975t³−1260t²+155t−6 | −800t³+635t²−125t+6 |

第二行的 K_Z 仍对应原 Z=5 的原列，包含反序后应有的常数尺度；没有另把它换成未经补偿的 v(1/5)。

每行的除法都是完整多项式恒等式
$$
\boxed{K_Z=\ell\,\mathfrak a.}
\tag{6}
$$
特别 \mathfrak a 的三次系数分别是 −5、−800，均为有理常数单位。后面只用这两个已显示的头，不反任何新位置多项式。

写
$$
g=t^4+g_3t^3+g_2t^2+g_1t+g_0,\qquad
\mathcal A=\mathcal B[t]/(g).
\tag{7}
$$
这里 \mathcal B 是前篇相应端点的完整位置环，再带实际标记因子和原开放条件。原 R=0 时 (7) 是前篇原四次的反序，不能将其 g_j 与原端系数同名混用。

\ell 是 \mathcal A 中的旧单位。具体若 \ell=a_\ell(t-z_\ell)，则
$$
Q_\ell(t)=\frac{g(t)-g(z_\ell)}{t-z_\ell},\qquad
\boxed{\ell^{-1}=-\frac{Q_\ell(t)}{a_\ell g(z_\ell)}\pmod g.}
\tag{8}
$$
因为右侧乘 \ell 等于 1-g/g(z_\ell)。g(z_\ell) 为真实活动支撑避 Z 的旧单位；无未知 norm 逆。两端分别有 a_\ell=−1、5，z_\ell=−1、1/5。

## 4. 一般 trace 的三个完整坐标与显式反向

保原一般 Frobenius 泛函
$$
\tau(f)=a_{\rm tr}f(A)+\epsilon_A f'(A)+b f(B)+c f(C),
\qquad \epsilon_A=1/r_A,\quad a_{\rm tr}+b+c=1.
\tag{9}
$$
其中 \epsilon_A,b,c 为原单位；a_tr 可以为零。定义
$$
\mu_1=\tau(t),\qquad \mu_2=\tau(t^2),\qquad
\Lambda=\tau(\mathfrak a).
\tag{10}
$$
本篇 Λ 不是先前 U0 规范中的 λ；真实零点 mean 为
$$
m_Z=\gamma_Z\kappa\Lambda.
\tag{11}
$$

写 \mathfrak a=a_3t^3+a_2t^2+a_1t+a_0。由 §3 的常数单位 a3，
$$
\boxed{\mu_3:=\tau(t^3)=
\frac{\Lambda-a_0-a_1\mu_1-a_2\mu_2}{a_3}.}
\tag{12}
$$
所以 (10) 是完整三个 trace 坐标，不需假定 \mathfrak a 生成 \mathcal A，也不需 U 值彼此不同。

任意 r=r_0+r_1t+r_2t²+r_3t³ 的迹准确是
$$
\boxed{\tau(r)=
r_0-\frac{r_3a_0}{a_3}
+\left(r_1-\frac{r_3a_1}{a_3}\right)\mu_1
+\left(r_2-\frac{r_3a_2}{a_3}\right)\mu_2
+\frac{r_3}{a_3}\Lambda.}
\tag{13}
$$
所有高次只按首一 g 普通规约。

还有一个无新分母的反向公式。令
$$
\lambda_g(f)=[t^3]\operatorname{rem}_g(f)
$$
及
$$
\boxed{\mathfrak h_\tau(t)=t^3+(\mu_1+g_3)t^2
+(\mu_2+g_3\mu_1+g_2)t
+(\mu_3+g_3\mu_2+g_2\mu_1+g_1).}
\tag{14}
$$
直接在 1,t,t²,t³ 上普通短除可得
$$
\boxed{\tau(f)=\lambda_g(\mathfrak h_\tau f).}
\tag{15}
$$
这不是某个选择的简单根 trace。设 p_A=(t-B)(t-C)，(15) 的真实分量就是
$$
\epsilon_A=\frac{\mathfrak h_\tau(A)}{p_A(A)},\qquad
a_{\rm tr}=\frac{\mathfrak h'_\tau(A)p_A(A)
-\mathfrak h_\tau(A)p'_A(A)}{p_A(A)^2},
$$
$$
b=\frac{\mathfrak h_\tau(B)}{(B-A)^2(B-C)},\qquad
c=\frac{\mathfrak h_\tau(C)}{(C-A)^2(C-B)}.
\tag{16}
$$
这由 h_tau/g 的完整部分分式，或四个 Hermite 基直接验证。只除原支撑差。

原 trace 非退化准确对应 h_tau 在 \mathcal A 中为单位。其乘法行列式有原付款
$$
\boxed{\operatorname{Norm}_g(\mathfrak h_\tau)
=-\epsilon_A^2bc(A-B)^4(A-C)^4(B-C)^2.}
\tag{17}
$$
所以保留这个开放条件不会引入未知 norm；(17) 已给它的实际旧单位来源。不得因此把别的 trace 矩阵或 U 值 Vandermonde 也取逆。

## 5. 真第二矩给首一二次，真第三矩给一个保头一次式

先定义两个明确 ordinary 余式
$$
r^{(2)}=\operatorname{rem}_g(\mathfrak a^2),\qquad
r^{(3)}=\operatorname{rem}_g(\mathfrak a^3).
$$
按 (13) 写成
$$
\tau(\mathfrak a^2)=B(\mu_1,\mu_2)+c_2\Lambda,\qquad
\tau(\mathfrak a^3)=D(\mu_1,\mu_2)+c_3\Lambda.
\tag{18}
$$
B,D 各对 \mu_1,\mu_2 仿射，c2,c3 仅含原位置。其全部系数由 (13) 和两个首一余式确定；这里 c2,c3 不是权重 c。

真实零点第二矩于是准确给
$$
\boxed{q_\Lambda=\Lambda^2-\frac{c_2}{2}\Lambda-\frac B2.}
\tag{19}
$$
若使用原 U0 规范的 E2，则 U0=γ_Zκ a(A)，所以
$$
\boxed{q_\Lambda=-\frac{\mathfrak a(A)^2}{2}E_2.}
\tag{20}
$$
a(A) 为原 U0/(γ_Zκ) 单位。这是真 mean 的普通倍数，不是裸 norm 条件。

故在加入依赖 Λ 的物理单位像之前，
$$
\mathcal B[\mu_1,\mu_2,\Lambda]/(q_\Lambda)
\tag{21}
$$
是基 1,Λ 的自由二元环境。最终条件商不称自由；后续开放局部化也不自动保对未局部化基环的全局有限性。准确固定纤维界是：固定全部位置与 \mu_1,\mu_2 后，(21) 及其商、局部化的长度至多2。

原完整 P 在真实 Z 值给 P_tau(a)=0。定义
$$
L_3=(c_3-c_2^2-2B)\Lambda+D-c_2B.
$$
直接代 (18) 的中心三次，得到完整普通身份
$$
\boxed{2P_\tau(\mathfrak a)
=L_3+2(\Lambda-c_2)q_\Lambda.}
\tag{22}
$$
因此 L3 是一个系数对两个余 trace 矩仿射的真实一次式。两个系数均未被付单位，全部同零头保留；没有把 qΛ 和 L3 的 resultant 当成充分物理模型。

## 6. 固定 K 的完整 mean 现在只有四个一次值

在 \mathcal A\otimes\mathcal A 中定义真正的归一化核
$$
\Gamma(s,t)=
\operatorname{rem}_{g(s),g(t)}
\frac{k^\sharp(s,t)}{\ell(s)\ell(t)}.
\tag{23}
$$
两个逆仅用 (8)。这是实际原 Gram 除去 κ²，不是自由对称矩阵。令
$$
(\mathcal Dv)(s)=\tau_t(\Gamma(s,t)v(t)),\quad
\delta=\mathcal D1,\quad \varphi=\tau(\delta)/2,
$$
$$
\boxed{\mathcal E=
\tau_t\Gamma(s,t)^2-2\mathcal D\delta-2\delta^2+4\varphi\delta
\in\mathcal A.}
\tag{24}
$$
它保全部 true dual 交叉项。实际四个活动 mean 是 κ⁴E 的值和一阶 germ：
$$
E_0=\kappa^4\mathcal E(A),\quad
E_1=\kappa^4\epsilon_A\mathcal E'(A),\quad
E_B=\kappa^4\mathcal E(B),\quad E_C=\kappa^4\mathcal E(C).
\tag{25}
$$

令 H_A0,H_A1,H_B,H_C 为首一 g 的四个 Hermite 基，满足指定 value/derivative 的 Kronecker 条件。于是
$$
\boxed{\mathcal E=
\kappa^{-4}\big(E_0H_{A0}
+r_AE_1H_{A1}+E_BH_B+E_CH_C\big).}
\tag{26}
$$
反向是评价及 A 导数。因此 E 的四个普通 t 系数与四个活动 mean 的理想准确相同，分母只含原差、κ、r_A。

(13) 表明 δ 对三个 trace 坐标一次、φ 至多二次，所以 E 的各系数总次至多3。对 (19) 作真正首一短除：
$$
\boxed{[\mathcal E]_{t^i}
=Q_iq_\Lambda+A_i(\mu_1,\mu_2)+B_i(\mu_1,\mu_2)\Lambda,
\quad0\le i\le3.}
\tag{27}
$$
所有 Q_i 同时保留。A_i 总次至多3，B_i 至多2；这只是严格上界，不声称实测次数。结合 (20)、(26) 得精确原理想
$$
\boxed{
(E_0,E_1,E_B,E_C,E_2)
=(q_\Lambda,A_0+B_0\Lambda,\ldots,A_3+B_3\Lambda).
}
\tag{28}
$$
这是五个实际 mean 的两方向 ordinary 返回。再用已刊完整六 mean 向量恒等式，(28) 就是全部原六均值梯度，不遗漏第六方向。它也没有向外部 R 添加 mean。

若只做 mean 与真实 Z 最高值，固定五个一次种子可取上述四个以及 L3。其完整理想模是两行十列：每种子及其 Λ 倍都必须保留。这里不是选两行子式代替原理想。

## 7. 全部原最高、第二梯度的同一归一化

定义实际参数行
$$
\mathfrak q(z;t)=
\operatorname{rem}_{g(t)}
\frac{k^\sharp(z,t)}{\ell(t)}\in\mathcal A[z].
\tag{29}
$$
由 ell 的定义，其 z⁵ 系数准确为1。因此
$$
\mathfrak q(z)=z^5\mathbf1+\widehat q(z),\qquad
\deg_z\widehat q\le4.
\tag{30}
$$
原物理行是 κq，零列是 γ_Z K_Z(z)。保完整
$$
P_\tau(v)=\frac12\tau((v-\tau(v)1)^3),
$$
$$
N_\Gamma(v)=\frac12\tau((\delta-\varphi)v^2)
-\tau(v)\tau(\delta v)+\varphi\tau(v)^2
+\frac14\tau(v\mathcal Dv).
\tag{31}
$$
这是既刊完整 N，没有删任何 f 项。

令 σ=γ_Z/κ 为原单位，ρ=σ³。原物理梯度多项式准确为
$$
\boxed{\mathscr P/\kappa^3
=P_\tau(\mathfrak q)+\rho K_Z^3,}
$$
$$
\boxed{\mathscr N/\kappa^4
=N_\Gamma(\mathfrak q)+\rho\Lambda K_Z^2.}
\tag{32}
$$
第二式的比例来自 m_Z=γ_ZκΛ，故零点项为
γ_Z³κΛK_Z²，不能漏一个 κ 或将 Λ换成旧 U0 规范 λ。

P_tau 沿 1 平移不变；由完整 (31) 也直接得
$$
N_\Gamma(1)=0,\qquad
N_\Gamma(v+a1)=N_\Gamma(v)+\frac a2\tau((\delta-2\varphi)v).
\tag{33}
$$
故 (32) 的 P 次数至多12、N 至多9。高于这些的原16/11系数确由 (30)、(33) 恒等为零，不是略过未经返回字段。

令 q4=[z⁴]q，v4=[z⁴]K_Z；两端 v4=5、−4000 都是常数单位。真正最高系数给
$$
\rho_*=-P_\tau(q_4)/v_4^3,\qquad
F_\rho=\rho-\rho_*=[z^{12}](\mathscr P/\kappa^3)/v_4^3.
\tag{34}
$$
于是定义
$$
\mathscr P_*=P_\tau(\mathfrak q)+\rho_*K_Z^3,\qquad
\mathscr N_*=N_\Gamma(\mathfrak q)+\rho_*\Lambda K_Z^2.
$$
完整差式为
$$
\mathscr P/\kappa^3=\mathscr P_*+F_\rho K_Z^3,\quad
\mathscr N/\kappa^4=\mathscr N_*+F_\rho\Lambda K_Z^2.
\tag{35}
$$
P* 次数至多11，N* 次数至多9。原 scale 仍由整个
$$
\boxed{\sigma^3=\rho_*}
\tag{36}
$$
恢复，ρ* 必须保原单位条件。整个首一三次代数都保留，不选一个立方根；因特征零且 ρ* unit，它是 étale。κ 仍保为同一原单位尺度。

## 8. 完整二元模与真正原源，而非 Fitting 替代

按 (19) 对 P* 的12个系数和 N* 的10个系数全部普通短除。连同 (27) 的四个活动 mean，共有固定26个一次余式
$$
F_j=A_j+B_j\Lambda,\qquad0\le j<26.
\tag{37}
$$
顺序可取四 mean、P* 按 z⁰至z¹¹、N* 按 z⁰至z⁹；所有源先定义，不因某一值已经足够而删除余源。P/mean 的迹次数至多3，N 的迹次数至多4；相应短除商全部属于同一个原 qΛ 标签。

在基 (1,Λ) 下，Λ 的真实乘法为
$$
T_\Lambda=
\begin{pmatrix}0&B/2\\1&c_2/2\end{pmatrix}.
$$
故完整理想模是以下固定52列的像：
$$
\boxed{
\big((A_j,B_j)^{\mathsf T},
\ (BB_j/2,\ A_j+c_2B_j/2)^{\mathsf T}\big)_{0\le j<26}.
}
\tag{38}
$$
由于 TΛ²=(c2/2)TΛ+(B/2)I，这些列对整个二元代数的乘法闭合，正是全部 F_j 生成的理想，不是只给必要 Fitting 理想。本文没有实际展开或消元 (38)。

在保留全部原位置、真实 A²BC、(17)、(36)及原开放条件的同一点环中，(20)、(26)–(28)、(34)–(38)给原完整六 mean、十一第二、十六最高梯度与此规范模型的精确理想运输。原梯度系数的 4 和 −6 常数比例按来源第三篇保留。

两个方向的普通标签是确定的有限 DAG：

1. (4) 先返 q(R)=κ1 的真实 value/germ关联误差；
2. (8)、(12)–(16) 只用已显示旧单位及首一 g；
3. (20)、(26) 将五 mean 返原六均值；
4. (34)–(35) 将 scale 消去返真实最高系数；
5. 所有 Λ 短除的商回 qΛ，并以 (20) 回真 E2；
6. (38) 的任意实际成员式必须再乘回全部26原值及短除商，不能把一个 maximal minor 或 generic rank 冒称原1。

这里没有数学程序、试算、因式、gcd或字段运行，也没有宣称原模块有目标成员。

## 9. 原支撑、无穷远与准确结论

(16) 恢复所有一般权重和一阶尺度；(3) 恢复 L；(36) 保三个零列尺度根。活动四次必须继续等于 A²BC，保全部差与旧权单位，真正 quartic pencil 的无基点也继续保留。R=0 端的反序允许原 B/C 在无穷远；没有因此把本端 g 的常数项误付为单位。

本篇给的是一个全尺度、全 trace、全 mean 的新增低次模型：位置只用前篇真实两参数，trace 使用两个普通矩加一个首一二次；全部原 P/N 也能在同一二元环境中完整表示。它没有证明该最终环对位置和两个 trace 矩有限，更没有给临界概形的总长度或空性。

不能以 q(R)=κ1 推出外部 mean 为零。事实上把常数行 κ1 代入 mean 的形式函数通常得到 −κ²；它不是原六 mean 的第七个合法节点。本文的 mean 来源始终只有 (25) 的实际活动支撑和真实零点第二矩。

后继若作新的唯一有限运行，须另行完整登记具体基环、所有原标签、单位正目标和终端回收；任何已有 K16、Hcal、4×5 或其它冻结目标都不因本篇而重启。
