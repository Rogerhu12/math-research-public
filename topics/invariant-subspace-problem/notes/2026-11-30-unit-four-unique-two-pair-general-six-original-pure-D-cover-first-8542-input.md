# FIRST 输入：唯一 2+2 全图的固定 ε+ 六个完整原标量及纯 D 必要覆盖

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
状态：源码已冻结，数学执行 0 次；未 import、未 AST、未作 pilot。由 root 真实登记后统一执行。

## 1. 唯一新范围、源码与预算

源码 Git blob：

eeec94dc2cb826ae3f061416e986f70babd530cc

准确 35,389 字节，922 行，SHA256：

b9a3273a3ac825f386fa808a860e6d80b3ef136f082614a3edff1cacdd2a53f3

建议路径：

notes/2026-11-30-unit-four-unique-two-pair-general-six-original-pure-D-cover-first-8542.py

这次输入针对原四约化活动点、孤立零点四邻、m 非零、唯一 2+2 半权的整个剩余原图。新增来源是一般图中完整六个同点标量；既有 D³=4、U0、T0、S0、h0 的源码或运算结果系数均不被再生。

固定资源为 Python 3.12.14 / python-flint 0.9.0，内时钟 120 秒、地址空间 1 GiB，外层 135 秒。第一条 import time 后立即设 START/DEADLINE；随后 resource、signal 和其余标准库的导入、全部定义及 flint 导入均计入同一时钟。signal 按 DEADLINE 的实际剩余时间设置，不重置 120 秒；地址限额在 resource 导入后立即设置。确切解释器、PYTHONPATH、源字节核对、UTC、退出码、资源和 stderr 由真实驱动记录；不把注册或 workflow 绿色冒作数学成功。

此次目标严格止于完整 QQ(D)[s] 六源 ordinary 返回及其实际纯 D 必要覆盖。它不包含纯 D 因式分解、任何常数域、任何参数纤维或二次执行。若一般域 gcd 非恒或某步骤未返回，准确保留其全部未知范围。

## 2. 完整原条件与固定六源

取

$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\quad B=cd_{\rm wt},
\quad h=b-a,\quad k=d_{\rm wt}-c.
$$

源使用真正归一 Gram、完整四 mean，以及

$$
P(Z)=\frac{\tau Z^3}{2}-\frac{3\tau Z\,\tau Z^2}{2}+(\tau Z)^3,
$$

$$
N(Z)=\frac{\tau[(\boldsymbol d-f)Z^2]}2
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2+\frac{\tau(Z\widehat DZ)}4,
$$

$$
\widehat D=\widehat G\operatorname{diag}(a_i),\quad
\boldsymbol d=\widehat D1,\quad f=\tau\boldsymbol d/2.
\tag{1}
$$

逐行计算

$$
p_i=P(\widehat G_{i\bullet}),\quad n_i=N(\widehat G_{i\bullet}),
\quad T_N=\tau n_i,\quad S_i=2n_i^3-T_Np_i^2.
$$

最终固定源次序为

$$
\begin{aligned}
F_1&=(S_A+S_B)/2,&F_2&=h(S_A-S_B)/2,\\
F_3&=(S_C+S_D)/2,&F_4&=k(S_C-S_D)/2,\\
F_5&=\tau v-\tfrac12,&F_6&=N(v),\qquad
v_i=\frac{p_i}{2n_i}.
\end{aligned}
\tag{2}
$$

全部六源必须先形成；不得根据部分输出选择另一对、换序或只算三源。

这里已按执行前确认采用 (2) 的后两项归一。若

$$
\Lambda=\prod_i(2n_i),\quad
R_i=\prod_{j\ne i}(2n_j),\quad V_i=p_iR_i,
$$

则精确普通桥是

$$
\Lambda F_5=\tau V-\Lambda/2,\qquad
\Lambda^2F_6=N(V).
\tag{3}
$$

源实际回乘全部四个 $\Lambda v_i=V_i$ 及第一桥。第二桥按完整 N 的十个二次单项给普通齐次 DAG，保存每个实际系数和两个向量来源；不先展开巨大的 N(V) 再约消它。

## 3. 准确十五原标签与定义误差

十五个真实生成元顺序是：

- 四个完整 mean：$E_A,E_B,E_C,E_D$；
- 四个原三次节点：$C_i=p_i+u_i^3$；
- 四个原二次节点：$H_i=n_i+Mu_i^2$；
- 零点第二矩 $E_w=\tau u^2-2M^2$；
- 原零点三次型 $P_w=\tau u^3/2-3M\tau u^2/2+M^3$；
- 原完整零点型 $N_w=N(u)$。

$u_i=U_i/g$、$M=m/g$；$J_0=\tau u-M$ 只记录原定义，不被称为第十六个新必要条件。回不添 M 的原式时，

$$
[\tau u^2-2(\tau u)^2]-E_w=-2J_0(\tau u+M),
$$

$$
P(u)-P_w=J_0[(\tau u)^2+M\tau u+M^2-\tfrac32\tau u^2],
$$

$$
[n_i+(\tau u)u_i^2]-H_i=J_0u_i^2.
\tag{4}
$$

完整 ordinary 组合为

$$
T_N+2M^3=\tau H-ME_w,\qquad
\tau p-2T_N=\tau C-2\tau H-2P_w-ME_w.
\tag{5}
$$

特别，后者不是一条随意加入的参数条件。

每个 S 的普通来源固定为

$$
\begin{aligned}
S_i={}&2H_i(n_i^2-Mu_i^2n_i+M^2u_i^4)\\
&+2M^3C_i(p_i-u_i^3)-p_i^2(\tau H-ME_w).
\end{aligned}
\tag{6}
$$

它共享同一个 M、$T_N$ 与真实 p/n 节点。

令 $\Delta_i=2Mv_i-u_i$，则

$$
\Delta_i=\frac{MC_i-u_iH_i}{n_i},\qquad
2MF_5=J_0+\tau\Delta.
\tag{7}
$$

若 $B_N$ 是 (1) 真 N 的对称极化、约定 $B_N(Z,Z)=N(Z)$，则

$$
4M^2F_6=N_w+B_N(\Delta,2Mv+u).
\tag{8}
$$

源保存 (6)–(8) 的全部十五系数 DAG，加准确 J0 定义乘子。它以固定的小普通多项式检查返回同点节点恒等式、两 trace 恒等式、二次型对角／非对角极化以及一至三次有限幂差。这是普遍恒等式的返回，不是数值样本。

大规模的原物理坐标乘子不展开；其有限 DAG 由上述实际系数、16 个权基普通乘法、完整原 mean/conic 逆运输组成。每层被除因子均为明确的实际原旧单位。

## 4. 为什么这次只需六源，而没有删掉零点矩

在未取商的正乘环中，

$$
R_i^2S_i=\Lambda^2 n_i/2-T_NV_i^2.
$$

因此

$$
T_N(\tau V^2-\Lambda^2/2)+\tau(R_i^2S_i)=0,
$$

$$
T_N(\tau V^3-\Lambda^3/2)+\tau(R_i^2V_iS_i)
=\frac{\Lambda^3}{4}(\tau p-2T_N).
\tag{9}
$$

(5) 的 weighted trace 已进入真实参数模型，$T_N$ 是旧单位，故第二、第三矩由四个 S 普通生成，保全部厚度。

反向加全部首一尺度

$$
q_M=M^3+T_N/2
$$

并取 $u_i=2Mv_i$，有

$$
H_i=S_i/(2n_i^2)+4q_Mv_i^2,\qquad C_i=2v_iH_i.
\tag{10}
$$

(7)–(10) 与 J0 给完整节点／零矩／Nzero 的双向来源。本 FIRST 本身不需要为 M 选择根，也不把完整 H 的十一系数、最高 P 的全部系数或真实物理位置附加方程删除。

## 5. 固定 ε+ 的真实两参数恢复

以下是整个新源唯一使用的参数图：

$$
F_c=D^3-4,\qquad
C(D,s)=Ds^2-2s+D^2/4,\qquad
B(D,s)=2s^2-D^2s+D/2,
$$

$$
t=B/C,\qquad
\rho=D/2-\frac{F_cs^2}{DC},\qquad
\eta=t^2-D,\quad L=t^2-1,\quad \sigma=t-D\rho.
\tag{11}
$$

原 conic 身份完整返回

$$
D\rho^2-2t\rho+1+\eta D^2/4=0,\qquad
4\sigma^2=-\eta F_c.
$$

$F_c$ 的全图单位来源是唯一实际 run46328849655/job141553767935；该实际普通 1 已完成，本源不再生成其常数域、sigma² 模型或八 norm。

恢复

$$
d=\frac{4D^2}{L\rho},\quad
r=\frac{16t}{L\rho}-\frac{8(3t^2+\eta)}L,\quad
H=\frac{t^2+\eta}{2L\rho}-\frac{t(t^2+3\eta)}{2L},
$$

$$
X=(r+32-d)/2,\qquad Y=(r+32+d)/2.
\tag{12}
$$

在全部权根环境

$$
q_h=h^2-\left(\frac14-\frac4X\right),\qquad
q_k=k^2-\left(\frac14-\frac4Y\right)
\tag{13}
$$

中保全部真四基 $1,h,k,hk$。记两括号为 $a_h,a_k$，则

$$
z=\frac{Hhk}{a_ha_k},\qquad hkz=H,\qquad z^2=\eta XY/4.
$$

源完整返回 16 个普通基乘法，不把这个环境当成域，不选择权根。

以 $e_A=(b,-a)$、$e_B=(d_{\rm wt},-c)$，

$$
\ell=(t^2+\eta)/D,\quad j=2t/D,\quad p=1-j,\quad q=1+j,
$$

$$
\mathcal Q=-4\ell hX-8pkz,\quad
\mathcal R=4\ell kY-8qhz,\quad \mathcal S=16z,
$$

$$
\mathcal P=\frac{4[t(t+2)+\eta]}{t+1}
+\frac{\ell(r-d)}2+8pH.
\tag{14}
$$

cross 块取 $\mathcal P+\mathcal Qe_A+\mathcal Re_B+\mathcal Se_Ae_B$；内部边为 $(t+1)X,(t-1)Y$。整个真实 G 的四 mean、(5) weighted trace 和完整 $T_N$ 公式先回乘，再构造六源。

## 6. 每一个可倒因子的真实原来源

源顺次登记实际旧单位的分子，而不是未知范数：

| 原实际像 | 付款来源 |
|---|---|
| D | $K/(64g^2)$ 的既刊完整 mean 单位 |
| s、C | 原 conic 两图的普通身份及 $F_c$ 单位 |
| $F_c=D^3-4$ | 新完整原首次返回 1 |
| t | 完整 T0 原排除 |
| $L=t^2-1$ | 原 $\alpha,\beta$ 单位 |
| rho | 原权差 d 的真实倒数 |
| eta | 完整 S0 原排除 |
| $D-2$ | 完整 N trace 与原 M 单位 |
| sigma | $4\sigma^2=-\eta F_c$ |
| X、Y、d | 原 ab、cd 及七半权分离 |
| H、$h^2$、$k^2$ | 完整 h0/k0 与 S0 原排除 |
| $n_An_B,n_Cn_D$ | 真 $H_i$、M、全部 $U_i$ 单位 |
| $p_Ap_B,p_Cp_D$ | 真 $C_i$、全部 $U_i$ 单位 |
| $T_N$ | (5) 的同一零点第二矩 |

全部分母只能由这些实际原单位组成。M 的原变量逆只用于 (6)–(8) 的原乘子，来自真实 $m/g$；它不是一个被隐瞒的参数头。

特别，$n_A,n_B$ 是同一个真实块标签下的节点。源码仅作

$$
n_A^{-1}=n_B/(n_An_B),\qquad
n_B^{-1}=n_A/(n_An_B),
\tag{15}
$$

并对两个块的全部四逆逐项回乘 1。这里使用的产品在原商中已经是单位；绝非任取一个未知权范数将其反演。

SUPPORT 由这些实际分子顺次取普通 lcm。每一步保存

$$
g\,S_{\rm new}=S_{\rm old}N_{\rm atom},\qquad
g=\gcd(S_{\rm old},N_{\rm atom}),
$$

的准确乘回。因右端为已付单位，$S_{\rm new}$ 也是原单位。该 lcm 仅压缩重复支持，不改变任何原零面。

物理 F、未知 cross 边、任意一般域首项和未知 norm 都不在支持中。

## 7. 六标量纯性与全部实际分母

真实 A/B 交换使 h、z 同时变负，并置换对应权、行；C/D 同理。因此 (2) 全部在两个交换下不变。源仍逐项检验四基展开的三个非常数坐标确实为零，不凭变量名称假定纯性。

写实际归约结果

$$
F_i=N_i(D,s)/D_i(D,s).
$$

脚本对每一项返回

$$
D_iF_i=N_i
\tag{16}
$$

以及 $D_i$ 的全部实际旧支持。所有六项及完整原 DAG 在任何源 gcd 前先成。

随后只剥除 $N_i$ 与实际 SUPPORT 的共同因子及其幂，得到

$$
N_i=U_iG_i,\qquad U_i\text{ 为已付原单位}.
\tag{17}
$$

每次除法均普通乘回，保完整重数。未知纯 D 内容不在 SUPPORT 时绝不被提前剥除。

## 8. 唯一固定一般域目标

在整个 QQ(D)[s] 内，以 (2) 的固定顺序对全部六个 $G_i$ 作 extended Euclid：

$$
g=\sum_{i=1}^6 b_i(D,s)G_i.
\tag{18}
$$

每个局部 Euclid 除法及每个两式 Bézout 都准确乘回。g 已为 1 时仍处理余下固定输入，其乘子可为零；不改源次序，不另挑组合。

内部有理函数算术可倒一个非零 D 多项式，但绝不把它宣称为原单位。最终实际系数分母为

$$
E(D)=\operatorname{lcm}\{\operatorname{den}(b_i),
                              \operatorname{den}(g)\}.
\tag{19}
$$

它只按最终实际普通返回取值；中途随后准确相消的头不用伪装成额外例外，也不能省略未相消的头。

取 $U=\operatorname{lcm}(U_i)$，普通多项式返回为

$$
\sum_i \left[E(D)b_i\,\frac U{U_i}\right]N_i
=U\,E(D)\,g.
\tag{20}
$$

各 $U/U_i$、(19) 的全部系数短除、(20) 都逐项回乘。这里没有继续取任何 D 因式或参数域。

## 9. 全六乘子 common 与原分母终端

只有在 (20) 的全部六个真实分子乘子和目标已经合并后，才取其共同多项式内容 J。逐项普通精除并返回

$$
\sum_i A_iN_i=T(D,s).
\tag{21}
$$

这一步不反演 J；(21) 是除后再次验证的普通多项式恒等式，所以保 J 零面及全部厚度。

实际原有理式终端为

$$
\boxed{\sum_i A_iD_iF_i=T(D,s).}
\tag{22}
$$

源完整回乘 (22)。它的六个实际乘子再通过保存的十五原标签 DAG、原定义 J0、16 个权商普通乘法和既刊 mean/conic 逆运输回原坐标。所有出现的原变量分母与参数分母都有第 6 节的普通付款。

最后仅从 T 中剥除字面 SUPPORT 支持的因子及其幂：

$$
T=U_{\rm end}\,C_{\rm end}(D,s),
\qquad U_{\rm end}\text{ 为真实原单位}.
\tag{23}
$$

每一步完整精除与付款都保存。

- 若 g=1，源码必须检验 $C_{\rm end}$ 的 s 次数为零，给准确纯 D 必要覆盖。
- 若该纯 D 值为非零常数，才可结合两图运输宣布整个命名唯一 2+2 图被这次完整原返回排除。
- 若 g 非恒，则保完整普通必要多项式 $C_{\rm end}(D,s)$、g 的所有 s 根和其重数，不宣一般域或整图空。
- 若全部六源恒零，则保整个原参数图；不另换目标。

没有任取采样点，也没有将模素数结果提升为 QQ 空性。本输入从始至终使用原有理数算术。

## 10. ε− 图的全原运输与未知纤维

严格块交换给

$$
(t,\rho,d,H,z,g,M)\mapsto(-t,-\rho,-d,-H,-z,-g,-M),
\quad X\leftrightarrow Y,\quad h\leftrightarrow k.
$$

D、s 不变，而实际归一 G 变为负的标签置换。于是

$$
(F_1,F_2,F_3,F_4,F_5,F_6)_-
=(-F_3,-F_4,-F_1,-F_2,F_5,-F_6)_+.
\tag{24}
$$

这给原理想及全部真实单位像的同构，不是删一个 conic 根。一个已实际返回的正图证书按 (24) 运输到负图。

如果 (23) 仅给非常数纯 D 覆盖，则整个 $C_{\rm end}=0$、全部根、原重数和一切未知分母／首项零面仍保留。本 FIRST 不包含它们的因式、字段或后续矩阵。后继若另有新输入，须基于真实已返回结果重新完整登记，不能把本次未返步骤冒称已成。

两个原图由 $(t-2/D,t+2/D)=1$ 覆盖。只有两个完整图都已实际返原单位时，才能用有限二项式正幂把局部证书普通拼回全图。完整最高 P、十一 H 系数和物理位置附加方程保留；即便六源已足以返 1，也只宣布该命名分支关闭，不宣布一般 ISP 完成。

## 11. 实际输出、失败与修复记录

只输出小 metadata：精确阶段时间、六源/分母/乘子的次数、项数与 SHA，原单位付款和普通返回统计，以及最终未付覆盖。大系数、raw stdout 与可再生的展开乘子不作为新的仓库交付。

任何资源截止、异常或非零余式都按真实 prefix 记录；没有 checkpoint 的部分不推测内部完成度。源码及预算登记后不临时调整顺序、增加源、增加目标或接一段域尾。

已知实现错误若出现，严格按根 README12 与既刊修复规则保留首次真实失败，并另登记修复次数；本输入不自设禁止修复的额外规则。任何修复都不得伪装首次成功或抹去先前实际范围。

执行前仅有一次标准库计时位置修订：原 cff916/23f999 草稿未执行，只将时钟移至第一条 import time 后并用剩余时限设置 signal；数学主体、六源次序和全部目标逐字不变。所有 emit 只含 profile/hash/count、标签和短来源说明，不输出多项式系数 payload。

本源码仅静态采用已读 916b597eba7c9b3b4be65001c26c761be4a31dcb 的 CTX/Rat/exact/to_dict 与 QQ(r)[t] 算术接口写法，没有导入其程序，没有使用其任何原理想输入、旧覆盖或冻结尾。整个新数学目标仍为零次执行状态，等待 root 统一首次登记。
