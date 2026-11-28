# R1222：原实际纯 Lie 格的整交替形式与本原法向

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；root / global_route / o2_high_coefficient。

**已证明。** 在 R1218 构造的同一个实际模型上，R1220 的真实 Hodge 图与主拟极化给一个整交替形式。原 new 格上的全部 $2n$ 个非零 Smith 因子为单位，其饱和根恰为 R1221 识别的实际 CM Lie 线。因此商格是整 symplectic 格。任何自然正 deck 分量本原的原格向量，经此交替形式得到本原余切法向；R1196 的完整整 log 与 R1210 的同源负返回单位证明原点确实满足这个条件。

下述“法向”首先指一个显示的整线性泛函。对某一向量的消失不等于对整个 Mordell–Weil 群消失；后者须另核实际全部 MW 和原 Hecke 来源，本篇不以循环轨道代替全群。

## 1. 同一个实际格和四个算子

沿用原
$$
p=12g-1=6n+5>37,\quad
m=(p-1)/2,\quad a=m^2,\quad
e_0=m(p+1),\quad R=W[\pi_0],\quad \pi_0^{e_0}=p.
$$
在 R1220 的同一第二 PD 评价中，写
$$
K=M_{\mathcal H,-a,\mathrm{new}},\qquad
L=M_{\mathcal H,a,\mathrm{new}},
$$
$$
\operatorname{Fil}_{\mathcal H,R,\mathrm{new}}
=\{y+\pi_0^{2m}Ty:y\in RK\}.
\tag{1222.1}
$$
真实主拟极化给同一完美交错杯积 $P=P_{\mathcal H}$。
两单角色各自与自身的配对为零，$K$ 与 $L$ 完美配对。
R1220 的 canonical quotient/主拟极化将实际
$\operatorname{Lie}(\mathcal H)_{\rm new}$ 整地识别为 $RL$。

完整晶体上的
$$
\Pi=\Pi_{\mathcal H}=F_{\mathcal H}\alpha_{\mathcal H}^{-1}
$$
在 $L\to K$ 为 $W$-单位同构，且
$$
\Pi^2=-p,\qquad \Pi^\dagger=-\Pi.
$$
它并不作为保持 Hodge 商的端同态来使用。只在完整晶体中先作用 $\Pi$，再用 $T:K\to L$，得到真正的 $W$-线性自同态
$$
Q=T\Pi:L\longrightarrow L.
\tag{1222.2}
$$
原整完美对称型为
$$
\mathscr B(x,y)=P(\Pi x,y)\quad(x,y\in L).
\tag{1222.3}
$$
最后令自然 cohomology deck 为 $\delta$，并置
$$
D_\delta=\delta-\delta^{-1}.
\tag{1222.4}
$$
这里的 $D_\delta$ 与 R1219 的余切比较 $\mathcal D$、原 PS 微分算子 $\mathscr D$ 各有不同含义。new 部分只含 $\zeta,\zeta^2$，故 $D_\delta$ 为整单位自同态。

## 2. Hodge 的 isotropy 给 Q 的自伴性

实际 Hodge 子格对真实极化为 isotropic。对任意 $y,z\in K$，将 (1222.1) 代入，并用同角色自配对为零，得
$$
0=\pi_0^{2m}\{P(y,Tz)+P(Ty,z)\}.
$$
原格无挠，故
$$
S(y,z):=P(y,Tz)=P(z,Ty)=S(z,y).
\tag{1222.5}
$$
这证明 $S$ 为真实整对称型；没有从模 $p$ 的对称性提升一个任选矩阵。

再令 $y=\Pi x$、$z=\Pi w$，得到
$$
\mathscr B(x,Qw)
=P(\Pi x,T\Pi w)
=S(\Pi x,\Pi w)
=S(\Pi w,\Pi x)
=\mathscr B(Qx,w).
\tag{1222.6}
$$
所以 $Q$ 对 $\mathscr B$ 自伴。

R1220 的真实 deck 关系为
$$
T\delta=\delta T,\qquad
\Pi\delta=\delta^{-1}\Pi,\qquad
\mathscr B(\delta x,y)=\mathscr B(x,\delta y).
$$
因此
$$
Q\delta=\delta^{-1}Q,\qquad
QD_\delta=-D_\delta Q,
\tag{1222.7}
$$
且 $D_\delta$ 对 $\mathscr B$ 自伴。特别
$$
(QD_\delta)^{\dagger_{\mathscr B}}
=D_\delta Q=-QD_\delta.
\tag{1222.8}
$$
两个自伴算子相乘时的次序不可省略；交替性来自准确的反交换关系。

## 3. 整交替形式和其准确饱和根

定义
$$
\boxed{\quad
\Omega_{\mathcal H}(x,y)
=\mathscr B(x,QD_\delta y).
\quad}
\tag{1222.9}
$$
由 (1222.8) 和 $2\in W^\times$，此型整且交替。

R1221 已证明 $T_{\rm new}$ 的 $2n$ 个非零 Smith 因子全部是单位，另有一条饱和核
$$
K_{\rm CM}=\ker(T:K\to L).
\tag{1222.10}
$$
该核由实际 CM 商映射识别为真实 CM Hodge 饱和线。由于 $\Pi:L\to K$、$D_\delta:L\to L$ 和 $\mathscr B:L\to L^\vee$ 都为整同构，
$Q$ 与 $\Omega_{\mathcal H}$ 的全部非零 Smith 因子亦为单位。

由 (1222.7)，$D_\delta$ 保持 $\ker Q$，故左右根相同且准确为
$$
\boxed{\quad
\operatorname{rad}\Omega_{\mathcal H}
=\ker Q=\Pi^{-1}K_{\rm CM}.
\quad}
\tag{1222.11}
$$
$\Pi$ 保持同一个实际 CM 有理子晶体。该实际 CM 槽的 $+a$、$-a$ 晶体各秩一，而 $\Pi:L\to K$ 是单位同构，故 (1222.11) 正是其实际 Lie 饱和线，记为 $L_{\rm CM}$。它位于自然负 deck。

于是 $\Omega_{\mathcal H}$ 在 $L/L_{\rm CM}$ 上诱导整完美交替型：
$$
\boxed{\quad
(L/L_{\rm CM},\overline\Omega_{\mathcal H})
\text{ 是秩 }2n\text{ 的整 symplectic 格。}
\quad}
\tag{1222.12}
$$
具体地，$\Omega_{\mathcal H}:L\to L^\vee$ 的像是 $L_{\rm CM}$ 的整个整 annihilator。证明是：像包含在该 annihilator 中，两者有相同秩 $2n$；所有非零 Smith 因子为单位又使像饱和，故两者相等。这不要求先假设 $\mathscr B|_{L_{\rm CM}}$ 为单位，也不需要 CM 与 non-CM 有理正交分解在整格上分裂。

## 4. 指定自然 deck 上的本原法向

按 R1221 的秩，写
$$
L=L^{(+)}\oplus L^{(-)},\qquad
\operatorname{rank}L^{(+)}=n,\quad
\operatorname{rank}L^{(-)}=n+1.
$$
相应 $K^{(+)}$ 秩为 $n+1$，$K^{(-)}$ 秩为 $n$。
$\Pi$ 交换 deck 角色，而 $T$ 保持它们。R1221 的两个矩形单位块因此准确给
$$
Q:L^{(+)}\hookrightarrow L^{(-)}
\text{ 为饱和单射},\qquad
Q:L^{(-)}\twoheadrightarrow L^{(+)}
\text{ 为整满射}.
\tag{1222.13}
$$
第二块的核就是 $L_{\rm CM}$。

设 $v=v_++v_-\in L$，并假设 $v_+\notin pL^{(+)}$。
第一块模 $p$ 单射，故 $Qv_+$ 本原。$Qv_+$ 与 $Qv_-$ 位于不同 deck 直和因子，不能相消，所以 $Qv$ 本原。

由自伴性和次序，显示的泛函为
$$
\lambda_v(y)
:=\Omega_{\mathcal H}(v,y)
=\mathscr B(v,QD_\delta y)
=\mathscr B(D_\delta Qv,y).
\tag{1222.14}
$$
$D_\delta$ 为单位，$\mathscr B$ 完美，遂得
$$
\boxed{\quad
v_+\notin pL^{(+)}
\ \Longrightarrow\
\lambda_v\in L^\vee\setminus pL^\vee.
\quad}
\tag{1222.15}
$$
另一个常见次序必须带号：
$\lambda_v(y)=-\mathscr B(QD_\delta v,y)$。
本文使用 (1222.14)，不将 $DQ$ 与 $QD$ 混写。

## 5. 原完整 log 的整性、本原性及准确尺度

原点仍为
$$
P=(p-1)D_0,\qquad
D_0=2[c_1]-[c_\zeta]-[c_{\zeta^2}].
$$
R1196 (1196.6)–(1196.9) 在整个实际 $E_m$ 形式因子给
$E_mP\in F^{a-1}$，并用全部次数的形式对数分母界证明
$$
E_m\log P\in\pi_0^{a-1}\operatorname{Lie}\mathcal G.
\tag{1222.16}
$$
这不仅是首层的数值公式。原 $P$ 在未分歧底定义，$E_m$ 与 tame 下降相容。
对任意 $x\in P_{\rm all}=q\Gamma_{\rm all}\subset E_m\Lambda$，
其 tame 权准确为 $a$。故 (1222.16) 与该精确角色共同给
$$
\pi_0^{-a}\langle x,\log_{\mathcal G}(E_mP)\rangle\in W.
\tag{1222.17}
$$
理由是角色 $a$ 的标量只能在 $\pi_0^aW$ 中；下界 $a-1$ 排除任何更低的同余代表。这对全部实际最高特征基成立，正侧并不删除中心方向。

R1219–R1220 对同一个实际 $f:\mathcal G\to\mathcal H$ 给
$$
\langle h,\log_{\mathcal H}(f(E_mP))\rangle
=\pi_0^{2m}\langle\mathcal D h,\log_{\mathcal G}(E_mP)\rangle.
\tag{1222.18}
$$
因此在真实主拟极化和 canonical Lie 识别内，置
$$
v_{\mathcal H}
=\pi_0^{-(a+2m)}
 e_{\rm new}\log_{\mathcal H}(f(E_mP)),\qquad
e_{\rm new}=1-\frac{1+\delta+\delta^2}{3}.
\tag{1222.19}
$$
$\mathcal D$ 是实际 $W$-特征余切格的整同构，(1222.17) 对其全部基成立；实际杯积在 $K$ 与 $L$ 之间为完美 $W$-配对。因此 (1222.18) 准确证明
$$
v_{\mathcal H}\in L.
\tag{1222.20}
$$
这里的 $\pi_0^{2m}$ 没有被误删为一个未知同源单位。$f=D_{\rm den}^{-1}v_0$ 的 $D_{\rm den}$ 是已知 $p$-单位；formal 点及其 log 依同一 BT 自同构解释。

再取 R1210 的同一个负 deck 实际纯返回 $\Omega_0$，其输入为
$T_0=b^2r^{n-1}$。该文完整首值为
$$
\overline{\pi_0^{-a}\langle\Omega_0,\log_{\mathcal G}(E_mP)\rangle}
=\frac{\gamma^2 2^m\nu\,45343}{35840Q(0)^2}\in k^\times.
\tag{1222.21}
$$
它包含全部 SS、三个 CM analytic 列、static node 和原返回的 $-3\gamma^2$。
分子 $45343=166^2+3\cdot77^2$ 的全支单位性已经支付，不需新扫描。

令 $h_0=\mathcal D^{-1}\Omega_0$。它是同一实际负自然 deck 余切向量，(1222.18)–(1222.21) 给其对 $v_{\mathcal H}$ 的单位评价。负余切仅配对自然正 deck 的 $L$，故
$$
(v_{\mathcal H})_+\notin pL^{(+)}.
\tag{1222.22}
$$
由 (1222.15)，原实际完整 log 因而给本原法向
$$
\boxed{\quad
\lambda_{\mathcal H}(y)
=\Omega_{\mathcal H}(v_{\mathcal H},y)
=\mathscr B(D_\delta Qv_{\mathcal H},y)
\in L^\vee\setminus pL^\vee.
\quad}
\tag{1222.23}
$$
这个单位来自原负返回、同一个完整 log 和显示的实际格运输，不来自任选向量。

(1222.23) 本身尚不消去 whole MW：交替性只直接给
$\lambda_{\mathcal H}(v_{\mathcal H})=0$。对全部 MW 的消失仍须原
R1036 的 paired-block 重数、真实中心 $F_0$、split-Hecke 分离与同一实际映射。
CM profile 或指定首 jet 的单位也没有从本原性自动得到。

## 来源与核验

- [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md)：同一个实际纯模型与原算术有限对应。
- [R1219](R1219-original-actual-pure-cotangent-lattice-and-Lie-Smith.md)：真实 $\mathcal D$、全 $\pi_0^{2m}$ 格等式和 Smith 指数。
- [R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md)：实际主拟极化、canonical Lie、$P$、$\Pi$、完美对称型与自然 deck 自伴关系。
- [R1221](R1221-original-pure-Hodge-graph-and-saturated-CM-centre.md)：两个矩形块的全部单位 Smith 因子、实际 CM 商与饱和核。
- [R1196](R1196-original-highest-packet-Picard-log-and-finite-Cech-source.md) §§1–2、6：原未分歧点、实际深度、全部 log 分母和精确 tame 角色。
- [R1210](R1210-original-pure-cuspidal-return-log-unit.md) §§1、5：[R1209](R1209-original-complete-RC-CM-contraction-and-endpoint-readout.md) 的同源 complete-log 输入及原负返回的准确全支单位。

root 给出 (1222.5)–(1222.15) 的完整整线性证明；global_route 与 o2_high_coefficient 独核 $Q$ 的次序、自伴/反交换、CM 根、单位 Smith 与自然正分量的本原法向。root 另实读 R1196 §§1–2、6、R1209 §1 和 R1210 §§1–5，核完整 log 的整性、精确 tame 角色、同一负返回与两层尺度；未运行数学程序。Serre 主目标仍 OPEN。
