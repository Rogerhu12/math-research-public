# R1218：原最高纯尖点的一 p 实际模型与特殊 BT 的 Frobenius 运输

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明，保持原 $p\equiv11\pmod{12}$ 行。** 同一个原最高有理尖点投影 $q$ 可以由一个指定的实际纯 BT 模型 $\mathcal H$ 和两条实际整映射实现：
$$
\mathcal G\xrightarrow{\,f\,}\mathcal H
 \xrightarrow{\,i\,}\mathcal G,\qquad
fi=[p]_{\mathcal H},\qquad if=U_m=pq.
\tag{1218.1}
$$
该模型由原有限对应的代数系数、真实阿贝尔像和良模型构造。其特殊 Dieudonné 格与原 generic-tail 最高格之间有一个明确的整 $\sigma_W$-半线性同构
$$
V_{\mathcal H}^{-1}i_k^*:M_g\xrightarrow{\;\sim\;}M_{\mathcal H}.
\tag{1218.2}
$$
原 first-PD 交叉图准确迫使这个指定模型的全部特殊 Hodge 位于惯性权 $-a$，其中 $a=m^2$。这不是“一般 $p$-同源不改变 Hodge jumps”的断言。

本篇先支付实际模型、两向映射及完整 $F,V$/Hodge 字典。原最高角色格的拉回等式由紧接本篇的格比较另付；不从环境饱和交直接认一个 Néron 格，也不将本模型自动替换为任意已固定的简单商 $C$。

## 1. 原对象、系数域与有限几何来源

置
$$
p=12g-1=6n+5>37,\quad m=(p-1)/2,\quad
e_0=m(p+1),\quad R=W[\pi_0],\quad \pi_0^{e_0}=p,
$$
$$
a=m^2,\quad c=a-1,\quad
E_m=(e_{V_m}+e_{P_{m-1}})e_N,\quad
U_m=p\,e_{V_m}e_N,\quad q=U_m/p.
\tag{1218.3}
$$
$W=W(k)$ 包含原 tame 角色，$\sigma(\pi_0)=\xi\pi_0$、$\sigma|_W=1$。$\sigma_W$ 始终表示 Witt Frobenius，与这条 tame $\sigma$ 区分。原 $J$、full-six/full-$p$ 来源、所有 Weil 配对分支和 $\kappa_4$ 下降不变。R1195、R1216 已给真实整 BT 因子
$$
\mathcal G=E_m\mathcal J[p^\infty].
$$

为把一个 $p$-进有限角真正代数化，先在数域
$$
E_0=\mathbf Q(\zeta_{p+1}+\zeta_{p+1}^{-1}),\qquad
\mathcal O_0=\mathcal O_{E_0}
$$
中写同一个 character projector。有限群为
$G=\operatorname{PGL}_2(\mathbf F_p)$，$|G|=p(p^2-1)$，
$|N|=2(p+1)$。令
$$
\phi_m(g)=\frac1{|N|}\sum_{n\in N}\chi_{V_m}(ng).
$$
完整 character 公式是
$$
q_{E_0}=e_{V_m}e_N
 =\frac{p-1}{p(p^2-1)}
       \sum_{g\in G}\phi_m(g^{-1})g,\qquad
q_{E_0}^2=q_{E_0}.
\tag{1218.4}
$$
$\chi_{V_m}$ 的全部值为代数整数，属于 $E_0$；因此
$\phi_m(g)\in |N|^{-1}\mathcal O_0$。在 (1218.4) 乘 $p$ 后，剩余有限分母只含 $p$-单位。

这里还必须消费 R1030 §3、R1195 §7 的**实际几何箭头**。full-$p$ 的群换基在所有配对分支并上为原曲线的有限代数对应；与 full-six 平均、deck 和原 $\kappa_4$ 下降交换。对 $N$ 商作 pull–push 只除 $|N|$，六层的有限平均只再除素于 $p$ 的数。将每条图的 pull–push 分子保留为实际 $\operatorname{End}(J)$ 元素，再同时清除这些有限分母，得到某个整数 $D>0$、$p\nmid D$，使
$$
p q_{E_0}\in
 \operatorname{End}(J)\otimes_{\mathbf Z}\mathcal O_0[1/D],
\qquad
D p q_{E_0}\in
 \operatorname{End}(J)\otimes_{\mathbf Z}\mathcal O_0.
\tag{1218.5}
$$
这一步使用有限、代数的 character 系数及原实际对应，不是从
$q\in\operatorname{End}(J)\otimes\mathbf Q_p$ 单独推断代数化。

基域也保持原算术来源。full-$p$ 在这里指所有 Weil 配对分支的并：这个模问题在 $\mathbf Q$ 上定义，Galois 对扭点的作用与 $\mathbf F_p$ 矩阵换基交换。换基图及向原 $N$ 商的两条有限映射因此在同一个 $\mathbf Q$-模问题上定义；原 full-six 作用与这些映射交换，$\kappa_4$ 的下降资料也与之交换。故上述 pull–push 分子属于 $\operatorname{End}_{\mathbf Q}(J)$，随后 tensor/image 仍在原算术底上构造。本段不声称一个固定 Weil 配对分支上的每个换基各自在 $\mathbf Q$ 上定义；必须保留原全部分支及其下降。


对每个 $E_0$ 的嵌入，(1218.4) 都是对应有限尖点型的幂等恒等式。因此 (1218.5) 的元素在整个系数代数中满足
$$
(Dp q_{E_0})^2=Dp\,(Dp q_{E_0}).
\tag{1218.6}
$$
没有只在一个 $p$-进 realization 上验证后，跳到其它系数槽。

## 2. 真实阿贝尔像及其两条整延伸

作自由 $\mathbf Z$-模的 Serre tensor
$$
A=J\otimes_{\mathbf Z}\mathcal O_0.
$$
此处不需要一般 projective-module 表示定理：选 $\mathcal O_0$ 的一个整基就得到 $A=J^{[E_0:\mathbf Q]}$，$\mathcal O_0$ 通过整的正则乘法矩阵作用。基变换给同一对象的自然同构。于是 (1218.5) 给一个真正的 $\mathcal O_0$-线性自同态
$$
u=Dp q_{E_0}\in\operatorname{End}(A),\qquad u^2=Dp\,u.
\tag{1218.7}
$$

在泛纤维取 $u$ 的 scheme-theoretic image $B$。特征零中它是连通的阿贝尔子簇。记
$$
i_0:B\hookrightarrow A,\qquad v_0:A\twoheadrightarrow B,\qquad
i_0v_0=u.
$$
由 (1218.7) 及 $v_0$ 满射，准确有
$$
v_0i_0=[Dp]_B.
\tag{1218.8}
$$
例如先用 $i_0$ 的单射将
$i_0(v_0i_0-Dp)v_0=0$ 消去，再用 $v_0$ 的满射即可。这个论证没有除 $p$。

$A$ 在原 $R$ 上良约化。其商 $B$ 也良约化：对任一 $\ell\ne p$，$V_\ell(B)$ 是 $V_\ell(A)$ 的商，惯性平凡；Serre–Tate 的良约化判据给 $B$ 的阿贝尔良模型。原文 Theorem 1、Corollary 2 正是这个商的结论。

两条泛纤维映射由 Néron 映射性质唯一延伸为
$$
i_0:\mathcal B\longrightarrow\mathcal A,\qquad
v_0:\mathcal A\longrightarrow\mathcal B.
$$
(1218.8) 与 $i_0v_0=u$ 在良模型上仍成立，因为目标 separated、源平坦且泛纤维稠密。$\mathcal O_0$ 的作用因与 $u$ 交换而保持 $B$，并同样延伸；所有上述关系均 $\mathcal O_0$-线性。

**本证明不声称 $i_0$ 的整延伸是闭浸入，也不要求其特殊纤维核平坦。** 需要的是已经得到的两条实际映射和两个复合等式。

## 3. 取同一个实际 p 槽

$p$ 在 $E_0$ 完全分裂：它在 $\mathbf Q(\zeta_{p+1})$ 上的 Frobenius 是 $-1$，在实子域商上为一，且 $p\nmid p+1$。所以
$$
\mathcal O_0\otimes\mathbf Z_p
 \simeq\prod_{\iota:E_0\hookrightarrow\mathbf Q_p}\mathbf Z_p.
\tag{1218.9}
$$
这些是真正整的系数幂等元。固定原 $V_m$ 的同一个嵌入 $\iota$。其 $A$-BT 槽通过
$\mathcal O_0\otimes_{\mathcal O_0,\iota}\mathbf Z_p=\mathbf Z_p$
与原 $\mathcal J[p^\infty]$ 自然识别；没有为固定线另乘一个未知标量。

令
$$
\mathcal H=e_\iota\mathcal B[p^\infty].
$$
在 BT 范畴中 $[D]$ 是整自同构。定义 $f=D^{-1}v_0$，并记 $i=i_0$ 的同一槽。式 (1218.7)–(1218.8) 遂给
$$
fi=p,\qquad if=U_m.
\tag{1218.10}
$$
其泛纤维的像为原纯 $V_m$ 部分。由于 $E_mU_m=U_m$，泛纤维上
$E_m i=i$、$fE_m=f$。在每个有限平坦 $p^r$ 层，两个映射若在泛纤维相等则整地相等；故 (1218.10) 实际限制为 (1218.1)。

这一模型来自原对应，不是凭有理 isocrystal 另选一个格。它也只规定本篇的这个 one-$p$ 模型：任意其它同源模型的 Hodge 权和余切指数仍须由实际比较决定。

## 4. 同一特殊纤维上的真实 generic-tail 子晶体

记
$$
M_{\mathcal G}=\mathbb D(\mathcal G_k)(W),\qquad
M_{\mathcal H}=\mathbb D(\mathcal H_k)(W)
$$
采用 R1216 的一阶 cohomology / 余切约定。于是
$\operatorname{Fil}_k=VM/pM$，$F$ 为 $\sigma_W$-半线性，
$V$ 为 $\sigma_W^{-1}$-半线性，$FV=VF=p$。

原曲线为 compact type。R1216 §1 的全部特殊 tame 权为
$\pm a,\pm c$。因为 $pa\equiv-a$、$pc\equiv c\pmod{e_0}$，
两个角色对分别由 $F,V$ 保持，后者更是逐角色保持；tame averaging 给整的直和
$$
M_{\mathcal G}=M_g\oplus M_z,\qquad
M_g=M_{\mathcal G,a}\oplus M_{\mathcal G,-a},\qquad
M_z=M_{\mathcal G,c}\oplus M_{\mathcal G,-c}.
\tag{1218.11}
$$
$M_g$ 是实际特殊 BT 的直接因子，而非只取 Hodge 的两个子空间：角色对的投影与 $F,V$ 交换，完美域上的 Dieudonné 等价给该直接因子。原 compact-type 分量分解又将它准确识别为全部 generic SS 尾的最高两角色 BT。

置 $d=m-1$。同一原尾来源给
$$
\operatorname{rank}_W M_g=2d,\qquad
\operatorname{Fil}_{g,k}=M_{g,a}/pM_{g,a},\qquad
\operatorname{rank}_W M_{g,a}
=\operatorname{rank}_W M_{g,-a}=d.
\tag{1218.12}
$$
这里的 Hodge 是 R1216 的整个 $H_g$。R1212 (1212.18) 还直接计算了原 gap 到该 Hodge 的单位 Frobenius；没有用一个有限表示同构替换此特殊几何来源。

$\mathcal H$ 的泛纤维只有原 $\tau_m$ 型，故其实际特殊晶体的全部 tame 权为 $\pm a$。由无挠性及整 character averaging，R1217 §1 的论证准确给
$$
M_{\mathcal H}=M_{\mathcal H,a}\oplus M_{\mathcal H,-a},
\qquad\operatorname{rank}_W M_{\mathcal H}=2d.
\tag{1218.13}
$$
此时还不能单从 (1218.13) 决定 Hodge 在两边的分布。

## 5. 两个实际 crystalline 映射与 Smith 等式

为避免把态射与其反变实现混淆，记
$$
A=f_k^*:M_{\mathcal H}\longrightarrow M_g,\qquad
B=i_k^*|_{M_g}:M_g\longrightarrow M_{\mathcal H}.
\tag{1218.14}
$$
$f_k^*$ 的像在 $M_g$、$i_k^*$ 在 $M_z$ 为零，都由 (1218.11)–(1218.13) 的互异 tame 角色逐格成立。

在整个 $M_{\mathcal G}$ 上，$f_k^*i_k^*=U_m^*$。但限制到 (1218.11) 的 $M_g$ 后，原 pure projector 的有理作用为一；因为格无挠，$U_m^*$ 在该整格上准确为 $p$。另一个复合来自 $fi=p$。所以
$$
\boxed{\quad AB=p\,1_{M_g},\qquad BA=p\,1_{M_{\mathcal H}}.\quad}
\tag{1218.15}
$$
这是两条实际映射给的等式，不是在整个 mixed crystal 上将 $U$ 错写为 $p$。

两个矩阵有相同秩 $2d$。Smith normal form 将 $A$ 的指数全部限制为 $0$ 或 $1$；在相应基中 $B=pA^{-1}$。因此
$$
\boxed{\quad\ker\bar A=\operatorname{im}\bar B.\quad}
\tag{1218.16}
$$
并且 $pM_{\mathcal H}\subset B(M_g)$。这些结论不需要假定任一特殊映射单射或满射。

## 6. 原首阶交叉恰好锁住这个像

记 $H_{\mathcal H}=\operatorname{Fil}_{\mathcal H,k}$。R1217 (1217.8) 对同一个实际 $f$ 给
$$
H_{\mathcal H}\subset\ker\bar A.
\tag{1218.17}
$$
为完整说明反向包含，回到 R1216 的真实平方零 PD 环
$S_1=R/(\pi_0^2)$。$\mathcal H$ 只有 $\pm a$ 两晶体权，Hodge 图的角色差 $0,\pm2a$ 都不能给一次项，故其实际 Hodge 在这个同一晶体评价中为常数
$H_{\mathcal H}\otimes S_1$。实际 $i$ 的 crystalline 矩阵也恰为 $i_k^*\otimes S_1$。

首先，特殊 Hodge 保持性给
$\bar B(H_g)\subset H_{\mathcal H}$。
另一方面，对任意 $h\in H_b$，R1216 (1216.16) 给实际 Hodge 向量
$$
h+\pi_0\,\mathcal K^{\mathsf t}h.
$$
这里 $\mathcal K^{\mathsf t}:H_b\to M_{g,-a}/p$ 是同源的完美交叉块；可用唯一的 gap 角色作为补空间。$i_k^*$ 杀 centre，故这个向量的像是
$\pi_0\,\bar B(\mathcal K^{\mathsf t}h)$。它必须落入常数目标 Hodge，因此
$$
\bar B(\mathcal K^{\mathsf t}h)\in H_{\mathcal H}.
$$
交叉块满射到整个 $M_{g,-a}/p$，与第一项合起来给
$$
\operatorname{im}\bar B\subset H_{\mathcal H}.
\tag{1218.18}
$$
这一步正使用完整的原 SS 评价矩阵，而非从某个单一非零节点项推秩。

结合 (1218.16)–(1218.18)，得到
$$
\boxed{\quad
\ker\bar A=\operatorname{im}\bar B=H_{\mathcal H}.
\quad}
\tag{1218.19}
$$
由于 $B(M_g)$ 已含 $pM_{\mathcal H}$，其模 $p$ 像等于 Hodge 的结论提升为准确整格等式
$$
\boxed{\quad B(M_g)=VM_{\mathcal H}.\quad}
\tag{1218.20}
$$

## 7. 整 Frobenius 扭转及本模型的全部负权 Hodge

定义
$$
j=V_{\mathcal H}^{-1}B:M_g\longrightarrow M_{\mathcal H}.
\tag{1218.21}
$$
(1218.20) 说明它整且双射；其半线性为 $\sigma_W$。因为 $B$ 是实际 Dieudonné morphism，$F,V$ 交换且 $FV=p$，在有理格上计算再用无挠性得到
$$
jF_g=F_{\mathcal H}j,\qquad
jV_g=V_{\mathcal H}j.
\tag{1218.22}
$$
等价地，(1218.21) 是 $\sigma_W$-twist 后的整 $F,V$-模同构。特别它将 $V_gM_g/pM_g$ 送到
$V_{\mathcal H}M_{\mathcal H}/pM_{\mathcal H}$。

原 tame 作用与 $B,V$ 作为实际态射交换，但 $V^{-1}$ 为 $\sigma_W$-半线性；因此对权 $w$ 的向量，$j$ 的像具有权 $pw$。由
$$
pa\equiv-a\pmod{e_0}
$$
和 (1218.12)，准确推出
$$
\boxed{\quad
H_{\mathcal H}=M_{\mathcal H,-a}/pM_{\mathcal H,-a}.
\quad}
\tag{1218.23}
$$
全部 Hodge 均在 $-a$；没有剩余的 $+a$ Hodge 维数。原高度为 $2d$，故两个 crystalline 角色各秩 $d$。

在实际良模型余切上，将特殊 $-a$ 基任意整提升后作原 tame 单位平均，得到精确权 $-a$ 的整向量；Nakayama 给一组 $R$-基。因此可定义同一实际 $W$-特征格
$$
H_{-a}^{\rm cot}
=\{\omega\in\omega_{\mathcal H}:\sigma^*\omega=\xi^{-a}\omega\},
\qquad
\omega_{\mathcal H}=R\otimes_W H_{-a}^{\rm cot},
\qquad
\operatorname{rank}_W H_{-a}^{\rm cot}=d.
\tag{1218.24}
$$
这个格是本篇所构造模型的真实不变微分格，尚未由命名将它识别为原环境的 $q\Gamma$。

## 8. 自然性与下一步的准确范围

整个构造保留原 deck：$\delta$ 与有限角交换，故保持实际像 $B$，两条映射及特殊 $F,V$ 比较都来自同一个原作用。按自然曲线拉回读 $j$ 时，半线性将 $\zeta$ 送到 $\zeta^p$；不能将它改写为保持所有标记 eigenvalue 的 $W$-线性同构。改用协变 Lie 必须仍按 R1035 的 Rosati 约定同时更换作用。

对与 $q_{E_0}$ 交换的原实际 Hecke 对应，它保持 $B$，与 $i_0,v_0$ 相容并延伸到良模型；chosen $p$ 槽后仍成立。因此特殊比较不是一个脱离原 Hecke 的抽象 supersingular BT 同构。但这里还没有把原给定简单商 $C$ 的整数尺度清掉。

本篇已经支付：

- 一个由原有限代数对应构造的实际 one-$p$ 纯模型，以及准确的 $fi=p$、$if=U_m$；
- 同一特殊 BT 的真实 generic-tail 子晶体，非单纯 Hodge 子空间；
- 首阶交叉迫出的 $i_k^*(M_g)=VM_{\mathcal H}$；
- 整 Frobenius 扭转及这个指定模型的全部 $-a$ Hodge。

下一步须将 (1218.24) 经同一个 $f^*$ 与 R1211 的原角色格精确比较，并将原极化、算术 $\alpha$ 和完整 $\log\beta$ 一并运输。R1210/R1214 的 pure 列单位不因本篇自动成为指定 $C$ 或 whole-MW 的单位法向。Serre 主目标仍 OPEN。

## 来源与核验

- [R1030](R1030-integral-finite-corner-projector-and-original-CM-affine-action.md)，§3；[R1195](R1195-original-full-integral-normalizer-corner-and-one-p-gluing.md)，§§4、7：原 full-level 双陪集的实际对应、有限代数 character 系数、$p$-单位 pull–push 与同一六层/下降。本篇另写 (1218.4)–(1218.7)，以免将“只在 $\mathbf Q_p$ 中存在”偷换成代数 image。
- Serre–Tate, *Good reduction of abelian varieties*, Annals of Mathematics **88** (1968), 492–517，[原文](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf)，p.493 Theorem 1、Corollary 2：良约化对实际阿贝尔商的传递。Néron extension 使用原良模型的映射性质；可并见 Milne, [*Abelian Varieties*](https://www.jmilne.org/math/CourseNotes/AV.pdf)，I §17, Theorem 17.1 / Remark 17.2。
- [R1216](R1216-original-highest-mixed-first-PD-Hodge-cross-matrix.md)，§§1–5：同一个实际 mixed BT、完整特殊角色、真实 Hodge 首图及完美交叉。
- [R1217](R1217-original-pure-quotient-cotangent-divisibility.md)，§§1–3：实际纯 source 的两晶体权、同一小 PD 晶体评价、$f_k^*\operatorname{Fil}_{\mathcal H}=0$。
- [R1212](R1212-original-arithmetic-quadratic-twist-and-highest-Frobenius.md)，§§5–6：同一个 generic SS 尾最高 gap 的直接 Frobenius 及原 $\alpha$ 的准确半线性来源。
- [R1211](R1211-original-whole-highest-character-projector-integrality.md)、[R1215](R1215-original-highest-cuspidal-ambient-Hodge-saturation.md)：后续格比较所用的角色整性及环境饱和边界，本篇未用它们替代实际模型。

全文为纸面证明，未执行数学程序。o2_high_coefficient 窄核实际 Serre tensor / chosen slot、两向 Néron 延伸、$AB=BA=p$ 的准确限制、Smith 等式、两 Hodge 包含与 $V^{-1}B$ 全链；root 另独立核同一 Smith / Hodge / tame 权运输。没有引用一般 $p$-同源下的 Hodge jumps 不变性。

root 全文审读更正并核定 $pc\equiv c$：$(p-1)c=(m-1)e_0$，故 centre 两角色各自由 $F,V$ 保持；generic 的 $\pm a$ 则交换，角色对整分解及后续证明不变。root 另亲读 Serre–Tate 原文 p.493 Theorem 1 / Corollary 2 和 Milne I §17 Theorem 17.1 / Remark 17.2，核定真实阿贝尔商的良约化与两个 Néron 延伸。实际 finite-character / tensor / image 和两图的完整链逐式复核通过。
