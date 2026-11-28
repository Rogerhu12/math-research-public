# R1224：原实际最高纯模型的完整 Mordell–Weil 消灭

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；root / o2_high_coefficient。

**已证明。** 在 R1218 的同一个实际 one-$p$ 最高纯模型上，R1222 由原完整对数构造的本原整余切泛函，消去原 Jacobian 的**全部**有理 Mordell–Weil 对数。证明逐项保留真实 split-Hecke 作用、原中心 $F_0$、原 paired block 的一次重数，以及实际 Serre tensor/image 的有理点来源。其归一化拉回是 R1219 的准确 $\mathcal D(\lambda_{\mathcal H})$，不把未缩的 $df$ 称为单位，也不由本原性宣称某个 Abel 首 jet 为单位。

## 1. 固定同一个实际纯模型与完整原点

沿用
$$
p=12g-1=6n+5>37,\qquad
m=(p-1)/2,\qquad a=m^2,\qquad
e_0=m(p+1)=2a+2m,
$$
$$
R=W[\pi_0],\qquad \pi_0^{e_0}=p,\qquad K_R=\operatorname{Frac}(R).
$$
R1218 的实际图为
$$
\mathcal G=E_m\mathcal J[p^\infty]
\xrightarrow{f}\mathcal H
\xrightarrow{i}\mathcal G,
\qquad fi=p,\qquad if=pq.
\tag{1224.1}
$$
它来自原算术有限对应的 Serre tensor 和泛纤维 image，随后取同一个整 $p$-系数槽；并非另选一个与 $q$ 有相同有理特征的 BT 模型。

在 R1220 的实际主拟极化和第二 PD 标记内，令
$$
K=M_{\mathcal H,-a,\mathrm{new}},\qquad
L=M_{\mathcal H,a,\mathrm{new}},\qquad
\operatorname{Lie}(\mathcal H)_{\mathrm{new}}=RL.
$$
实际 Hodge 子格、完整晶体算子和 Lie 双线性型为
$$
\operatorname{Fil}_{\mathcal H,R,\mathrm{new}}
=\{y+\pi_0^{2m}Ty:y\in RK\},
\qquad Q=T\Pi:L\longrightarrow L,
$$
$$
\mathscr B(x,y)=P_{\mathcal H}(\Pi x,y),\qquad
D_\delta=\delta-\delta^{-1},\qquad
\Omega_{\mathcal H}(x,y)=\mathscr B(x,QD_\delta y).
\tag{1224.2}
$$
$\Pi$ 先在完整晶体中作用，随后才与 $T$ 复合；没有把 $\Pi$ 单独称为 Lie 端同态。R1220–R1222 已证明 $\mathscr B$ 整、对称且完美，$Q$ 和 $D_\delta$ 都对它自伴，并且
$QD_\delta=-D_\delta Q$。因此 $\Omega_{\mathcal H}$ 是整交替型。它在 new 部分的准确饱和根为实际 CM Lie 线；其余 $2n$ 个 Smith 因子全部为单位。在 old 部分将它延拓为零，这与 $D_\delta=0$ 一致。

原点与完整归一化对数始终为
$$
P=(p-1)D_0,\qquad
D_0=2[c_1]-[c_\zeta]-[c_{\zeta^2}],
$$
$$
v_{\mathcal H}
=\pi_0^{-(a+2m)}e_{\rm new}
\log_{\mathcal H}(f(E_mP))\in L.
\tag{1224.3}
$$
R1222 (1222.16)–(1222.22) 已用 R1196 的完整 log 分母界、精确 tame 角色和 R1210 的同源负返回单位支付 (1224.3) 的整性，以及
$(v_{\mathcal H})_+\notin pL^{(+)}$。这里使用的是全部对数，不是其首 residue 列。

记
$$
\boxed{\quad
\lambda_{\mathcal H}(y)
=\Omega_{\mathcal H}(v_{\mathcal H},y)
=\mathscr B(D_\delta Qv_{\mathcal H},y).
\quad}
\tag{1224.4}
$$
按上面的 old 零延拓，它亦定义在完整实际纯 Lie 格上。R1222 已证明
$$
\lambda_{\mathcal H}\in L^\vee\setminus pL^\vee.
\tag{1224.5}
$$
本篇增加的是对**整个实际 MW** 的消失证明，而不是再由交替性证明它只消去 $v_{\mathcal H}$。

## 2. 原 split-Hecke 与实际 Hodge 图、极化均相容

取原素数 $\ell\nmid6p$、$\ell\equiv1\pmod3$ 的 Hecke 对应 $T_\ell$。R1218 的有限对应构造使它与 $E_m,q$ 及构造 image 的 $u$ 交换。因此它保持同一个泛纤维 image，与两条实际映射 $i_0,v_0$ 相容，并由 Néron 映射性质延伸到同一良模型。取原系数槽后，这些相容性仍给 (1224.1) 上的实际算子。

这些不是同谱的任选矩阵。原 Hecke 的 Rosati 自伴性也沿实际极化保留。确实 R1220 的整拟极化由
$$
\mu=i^\vee\lambda_{\mathcal G}i,
\qquad \lambda'_{\mathcal H}=\mu/p
$$
给出。原 $T_\ell$ 与 $i$ 相容、在 $\lambda_{\mathcal G}$ 下自伴，故
$\mu T_\ell=T_\ell^\vee\mu$；在无挠的实际 Hom 中消去 $p$，得到同一 $\lambda'_{\mathcal H}$ 的自伴性。它与算术下降及 $F$ 相容，所以在 (1224.2) 的 Lie 识别中对 $\mathscr B$ 自伴。

第二 PD 标记下的实际 Hecke 矩阵按 tame 的 $\pm a$ 分块。记两块为 $T_{\ell,+},T_{\ell,-}$；实际 Hodge 保持性给
$$
T_{\ell,+}T=TT_{\ell,-}.
$$
与完整晶体上 $\Pi$ 的相容性一起，这正给 $[T_\ell,Q]=0$。split 条件则给 $[T_\ell,D_\delta]=0$。综上，
$$
T_\ell^{\dagger_{\mathscr B}}=T_\ell,\qquad
[T_\ell,Q]=[T_\ell,D_\delta]=0,
$$
$$
\boxed{\quad
\Omega_{\mathcal H}(T_\ell x,y)
=\Omega_{\mathcal H}(x,T_\ell y).
\quad}
\tag{1224.6}
$$
实际 Lie 上的协变作用仍是 R1220 的 $(u^\dagger)^*$；因这里的 split-Hecke 自伴，上述显示式无额外转置或逆。自然 $\delta$ 的作用则始终按 (1224.2) 保持，不将它与 covariant deck 标签混用。

彼此交换的 $T_\ell$ 的有限多项式和有限线性组合仍满足 (1224.6)。随后在特征零的相关块上扩张到中心域，只使用有理线性代数，不假定某个整 Hecke order 已饱和。

## 3. 原中心与一次重数的准确来源

这里直接消费 [R1036](R1036-original-integral-alternating-test-and-complete-MW-annihilation.md) §§5–6 与 [R1063](R1063-original-Hecke-and-Hodge-graph-annihilator-family.md) §§2–4 的原谱结论，范围是原 $D_0$ 投影非挠的 non-CM paired block。对这样一个块，有同一个实际简单簇 $C$ 和中心 $F_0$，使
$$
\dim C=2[F_0:\mathbb Q],\qquad
C(\mathbb Q)\otimes\mathbb Q=F_0\beta,
\qquad
F_0=\mathbb Q(a_\ell:\ell\nmid6p,\ \ell\equiv1\bmod3).
\tag{1224.7}
$$
这里 $\beta$ 为原非挠点像。R1011 中较大的 $p$ 下界只用于保证这类块存在；在已给非挠块后，(1224.7) 的条件证明不再使用该下界。

中心等式的具体理由也保持原三次角色。R1036 §5 将原表示写成
$$
\operatorname{Ind}_{G_{\mathbb Q(\zeta_3)}}^{G_{\mathbb Q}}
 (V_\tau|_{G_{\mathbb Q(\zeta_3)}}\otimes\kappa).
$$
限制后的 $\kappa$、$\kappa^{-1}$ 两组成部分因其行列式不同不能交叉配对。split-Hecke 相等遂恰分类同一个 $F_0$ 嵌入，而不是较小的系数域。因此 (1224.6) 在该块上确实扩张为 $F_0\otimes K_R$-平衡性。

原 Jacobian 中相应 paired block **只是一份 $C$**。R1036 §6 的证明先使用原 $2,3,H_6$ 局部重数各一，再使用非分裂正规化子固定方向至多一维。该有限群上界对所有允许的 $p$-局部不可约型成立，并不限于最低 $\tau_1$；当前实际出现的最高 $V_m$ 方向同样恰一维。原 $S_2(H_6)=0$ 排除了额外的 $p$-旧球面复制。因此同一维数比较仍给一次 $C$，不能把辅助限制标量簇中可能出现的 $C^2$ 当作原 paired block。

同一 split-Hecke 区分不同 non-CM paired blocks，也将它们与 CM 块区分。故 (1224.6) 使不同块的交叉项为零：在一个区分它们的算子上比较两个本征值，再在特征零中除其非零差即可。这一步没有构造整简单投影，也没有在整格上反除本征值差。

对原点投影挠性的块，不需要、也不作半秩假设。

## 4. 实际 Serre tensor/image 不增加 MW 复制

还须检查 R1218 新模型的实际来源，不能只在旧 Jacobian 中引用一次重数后忽略 tensor。沿该文记
$$
E_0=\mathbb Q(\zeta_{p+1}+\zeta_{p+1}^{-1}),\qquad
\mathcal O_0=\mathcal O_{E_0},\qquad
A=J\otimes_{\mathbb Z}\mathcal O_0.
$$
为避免与 $D_\delta$ 混淆，将该文的素于 $p$ 的整数分母写成 $D_{\rm den}$。实际 $u$、泛纤维 image $B_{\rm im}$ 及映射满足
$$
u=D_{\rm den}p q,\quad
i_0:B_{\rm im}\hookrightarrow A,\quad
v_0:A\twoheadrightarrow B_{\rm im},\quad
i_0v_0=u,\quad
v_0i_0=[D_{\rm den}p].
\tag{1224.8}
$$
两映射在原算术底 $\mathbb Q$ 上定义；这使用原全 Weil 分支、full-six 作用及同一下降资料。它们的 Néron 延伸不被称为闭浸入。

对任意 $b\in B_{\rm im}(\mathbb Q)$，在有理 MW 空间中有
$$
b=\frac1{D_{\rm den}p}v_0(i_0b).
$$
因此准确地
$$
\boxed{\quad
B_{\rm im}(\mathbb Q)\otimes\mathbb Q
=v_0\bigl(A(\mathbb Q)\otimes\mathbb Q\bigr).
\quad}
\tag{1224.9}
$$
右边到左边的包含由实际映射直接给出；另一包含就是显示的两向复合等式，而不是一个抽象的 isogeny-rank 判断。

选 $\mathcal O_0$ 的整基便有 $A=J^{[E_0:\mathbb Q]}$，所以
$$
A(\mathbb Q)\otimes\mathbb Q
=(J(\mathbb Q)\otimes\mathbb Q)\otimes_{\mathbb Q}E_0.
$$
又因 $p$ 在 $E_0$ 完全分裂，
$$
\mathcal O_0\otimes\mathbb Z_p
=\prod_{\iota:E_0\hookrightarrow\mathbb Q_p}\mathbb Z_p.
\tag{1224.10}
$$
R1218 的 $\mathcal H$ 取的是其中**固定的一槽**。在有理 MW 对数上取同一个 $e_\iota$ 后，(1224.10) 将 tensor 恢复为一份 $J(\mathbb Q)\otimes\mathbb Q_p$，再施原 $v_0$ 的该槽；没有留下另一个独立的 MW 向量。

BT 上的 $f=D_{\rm den}^{-1}v_0$ 只除一个已知 $p$-单位。用于全局点时先保留 $v_0$，用于有理 MW 对数时再约去这个标量。因此 (1224.9) 也支付同一 $\mathcal H$ 槽中全部实际 MW 来源，而不是只支付 $f(P)$ 的循环子群。

特别，在 (1224.7) 的任一相关块上，实际投影、固定系数槽及同一个标量归一化之后，所有 MW 对数都仍在
$$
(F_0\otimes K_R)\,(v_{\mathcal H})_{\rm block}
\tag{1224.11}
$$
中。若该槽投影为零，则该整条 MW 线一并为零。这里没有声称归一化因子 $\pi_0^{-(a+2m)}$ 本身来自全局点，也没有把 $Qv_{\mathcal H}$ 称为某个有理点的对数。

## 5. 三类原块上的完整 MW 消失

设 $w$ 为同一实际模型中任意原有理 MW 对数的像。先在特征零作原 paired block 分解，再逐类检查 $\Omega_{\mathcal H}(v_{\mathcal H},w)$。

**原点投影挠性的块。** 原完整 $\log P$ 在该块为零，故 (1224.3) 的第一槽也为零。该块可以有其它 MW 向量；不需要对它们的秩作任何限制。

**原点非挠的 non-CM 块。** 由 §§3–4，实际全部 MW 来源是一份 $F_0$ 线，故 $w=t v_{\mathcal H}$，其中 $t\in F_0\otimes K_R$，在该块内理解。平衡性和交替性给
$$
\Omega_{\mathcal H}(v_{\mathcal H},t v_{\mathcal H})
=\Omega_{\mathcal H}(t v_{\mathcal H},v_{\mathcal H})
=-\Omega_{\mathcal H}(v_{\mathcal H},t v_{\mathcal H})=0.
\tag{1224.12}
$$
最后使用 $2\ne0$。此处消去的是完整 $F_0\beta$，并非仅一个原点。

**old 与 CM 块。** old 部分由 $D_\delta$ 杀掉。当前实际最高 new 模型的 CM 部分由 R1221 的真实 CM 商和 R1222 的准确饱和根识别，被 $Q$ 杀掉；不从旧模型的 $T_5=0$ 换一个未经比较的矩阵。不同 non-CM 块及其与 CM 块的交叉项由 §3 的 split-Hecke 分离消失。

这三类穷尽原来源，遂得
$$
\boxed{\quad
\lambda_{\mathcal H}\bigl(df\,E_m\log J(\mathbb Q)\bigr)=0.
\quad}
\tag{1224.13}
$$
这里 $\lambda_{\mathcal H}$ 已按 §1 在 old 部分延为零；也可在括号中显写 $e_{\rm new}$。由 (1224.9)，同一结论覆盖 $B_{\rm im}(\mathbb Q)$ 在固定 $\iota$ 槽内的全部实际 MW 对数。若点不在某个已选形式开集中，先乘使其进入该开集的整数定义对数，再在特征零除回；等式不依赖该整数。

## 6. 整饱和与原 Jacobian 端的准确归一化

令 $W_{\rm MW}$ 为上述完整实际 MW 像在 $RL\otimes_RK_R$ 中的 $K_R$-线性 span，置
$$
\mathscr L_{\rm MW}^{\rm sat}=W_{\rm MW}\cap RL.
$$
由线性和整性，(1224.13) 给
$$
\lambda_{\mathcal H}(W_{\rm MW})=0,
\qquad
\lambda_{\mathcal H}(\mathscr L_{\rm MW}^{\rm sat})=0.
\tag{1224.14}
$$
连续性亦给 $p$-进闭包上的消失。这里没有清除 MW 格的未知指数。另一方面本原性确由 (1224.5) 给出，所以结论为
$$
\boxed{\quad
\lambda_{\mathcal H}\text{ 是实际纯 Lie 格上的本原整 whole-MW 余切法向。}
\quad}
\tag{1224.15}
$$

返回原 Jacobian 时必须保留真实同源深度。R1219 对同一个 $f$ 给整同构
$$
\mathcal D=\pi_0^{-2m}f^*:
H_{-a}^{\rm cot}\xrightarrow{\sim}P_{\rm all}=q\Gamma_{\rm all}.
\tag{1224.16}
$$
因此原端泛函与归一化余切准确为
$$
\Lambda_J=\lambda_{\mathcal H}\circ df\circ E_m,
\qquad
f^*\lambda_{\mathcal H}=\pi_0^{2m}\mathcal D(\lambda_{\mathcal H}).
\tag{1224.17}
$$
式 (1224.13) 说明 $\Lambda_J$ 消去原完整 $\log J(\mathbb Q)$；在特征零消去显示的非零标量，又得 $\mathcal D(\lambda_{\mathcal H})$ 的同一消失。它在**准确的 $P_{\rm all}$ 格**中本原，因为 (1224.16) 是整同构。

不能将此改写为未缩 $df$ 是单位，或声称 $\mathcal D(\lambda_{\mathcal H})$ 已在环境饱和 Néron 余切中本原。R1215/R1219 的实际 Smith 跳跃仍保留。这里也不由 whole-MW 本原法向推出它在某个 CM Abel 首 jet 上为单位；那需要对同一个原 Abel 映射再作实际评价。

## 来源与核验

- [R1036](R1036-original-integral-alternating-test-and-complete-MW-annihilation.md) §§5–7：原 split-Hecke 中心 $F_0$、一次 $C$ 的实际重数、完整 MW 的三类块及有理分离。
- [R1063](R1063-original-Hecke-and-Hodge-graph-annihilator-family.md) §§2–4：原 Hecke/实际 Hodge 图的平衡方法，以及改变交替型而保持第一槽为原完整 log 的准确用法。
- [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md) §§1–3、7：实际算术有限对应、Serre tensor/image、两向映射、固定整 $p$ 槽及 Hecke 相容。
- [R1219](R1219-original-actual-pure-cotangent-lattice-and-Lie-Smith.md)：同一 $\mathcal D$ 的全 deck 整同构和真实 Smith 深度。
- [R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md) §§3–7：真实主拟极化、canonical Lie 商、同一 Hecke/deck 作用与完美对称型。
- [R1221](R1221-original-pure-Hodge-graph-and-saturated-CM-centre.md) §§3–4：当前实际 CM 商、饱和根和矩形单位块。
- [R1222](R1222-original-pure-integral-alternating-form-and-primitive-normal.md) §§1–5：原 $\Omega_{\mathcal H}$、完整 log 的整性、R1210 负返回单位和 $\lambda_{\mathcal H}$ 本原性。

全文为纸面证明，未执行数学程序。root 与 o2_high_coefficient 已独立核对实际 Hecke 搬运、$F_0$ 与一次重数的范围、Serre tensor/image 不增加 MW 复制、三类块以及整饱和。本文只把已付本原法向提升为完整 MW 消灭，不支付指定 Abel jet 的单位或 Serre 主目标的最终排除。
