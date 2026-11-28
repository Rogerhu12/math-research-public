# R1220：原 one-p 纯模型的主拟极化、实际 Lie 格与 Frobenius 双线性型

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明。** 在 R1218 构造的同一个实际 one-$p$ 纯模型 $\mathcal H$ 上，原极化除以准确的一个 $p$ 后得到真实的整主拟极化。两个合法 PD 厚化随后将 $\operatorname{Lie}(\mathcal H)$ 整地识别为其特殊晶体的 $+a$ 角色格。原算术 Frobenius 在这个 Lie 格上给一个整、完美、与原 Hecke 平衡的**对称**双线性型。

这里的 $F\alpha^{-1}$ 先作用于完整晶体，再插入配对的一个槽；它没有被误称为保持 Lie 商的端同态。本文不将这个对称型直接改称已有的全 MW 交错测试，也不将给定简单商 $C$ 的同源尺度自动删除。

## 1. 同一实际模型和两条矩阵

保持 R1218 的
$$
p=12g-1=6n+5>37,\quad m=(p-1)/2,\quad
e_0=m(p+1),\quad a=m^2,\quad R=W[\pi_0],\quad \pi_0^{e_0}=p,
$$
以及原实际 BT 图
$$
\mathcal G\xrightarrow{f}\mathcal H\xrightarrow{i}\mathcal G,
\qquad fi=p,\qquad if=pq.
\tag{1220.1}
$$
$\mathcal G=E_m\mathcal J[p^\infty]$ 带原 Jacobian 主极化的整直和因子极化 $\lambda_{\mathcal G}$。$q=e_{V_m}e_N$ 在这个有理 BT 上自伴：群元素的 Rosati 为逆，$V_m$ 自对偶，$e_N$ 亦自伴。这个结论来自同一个实际有限对应。

采用自然曲线拉回的一阶 crystalline cohomology，记
$$
A=f_k^*:M_{\mathcal H}\to M_g,\qquad
B=i_k^*|_{M_g}:M_g\to M_{\mathcal H}.
$$
R1218 已证明
$$
AB=BA=p,\quad
B(M_g)=VM_{\mathcal H},\quad
j=V^{-1}B:M_g\xrightarrow{\sim}M_{\mathcal H},
\tag{1220.2}
$$
其中 $j$ 为整 $\sigma_W$-半线性 $F,V$ 同构。并且
$$
\operatorname{Fil}_{g,k}=M_{g,a}/p,\qquad
\operatorname{Fil}_{\mathcal H,k}=M_{\mathcal H,-a}/p.
\tag{1220.3}
$$
记 $d=m-1$；每个显示的单角色格秩为 $d$。

因 $\ker\bar A=\operatorname{Fil}_{\mathcal H,k}$ 且 $A$ 的 Smith 指数只有 $0,1$，角色分块准确为
$$
A_a:M_{\mathcal H,a}\xrightarrow{\sim}M_{g,a},
\qquad
A_{-a}=pA'_{-a},\quad
A'_{-a}:M_{\mathcal H,-a}\xrightarrow{\sim}M_{g,-a}.
\tag{1220.4}
$$
这两条是实际 $W$-格上的单位同构，不是有理秩的陈述。

## 2. 特殊主拟极化的完整尺度

令 $\langle\, ,\,\rangle_g$ 为 R1212、R1216 沿用的原杯积。它在 $M_g$ 上完美，只配对 $a$ 与 $-a$；不同于 $0$ 的 $2a$ 排除了同角色自配对。定义
$$
P_{\mathcal H}(x,y)=
 \frac1p\langle Ax,Ay\rangle_g.
\tag{1220.5}
$$
由 (1220.4)，两条交叉槽恰有一个 $p$，除去后仍为单位矩阵。因此 $P_{\mathcal H}$ 整、交错且完美。它还满足
$$
P_{\mathcal H}(Fx,Fy)
 =p\,\sigma_W P_{\mathcal H}(x,y).
\tag{1220.6}
$$
这给同一个特殊 BT 的主拟极化。

与原实际映射的关系也须锁住。置
$$
\mu=i^\vee\lambda_{\mathcal G}i:
 \mathcal H\longrightarrow\mathcal H^\vee.
\tag{1220.7}
$$
这是实际整态射。利用 $q^\dagger=q$、$fi=p$、$if=pq$，在有理 BT 上解逆矩阵，得到
$$
\left(\frac{\mu}{p}\right)^{-1}
 =\frac1p\,f\,\lambda_{\mathcal G}^{-1}f^\vee.
\tag{1220.8}
$$
所以 (1220.5) 正是 $\lambda'=\mu/p$ 在 cohomology 约定中的极化型，而非另选的一条完美型。特别 (1220.4)–(1220.6) 证明其特殊化 $\lambda'_k$ 为整主拟极化，并有
$$
\mu_k=p\lambda'_k.
\tag{1220.9}
$$

由 (1220.2) 更有准确等式
$$
Aj=A V^{-1}B=V_g^{-1}AB=F_g.
$$
故
$$
\boxed{\quad
P_{\mathcal H}(jx,jy)=
 \sigma_W\langle x,y\rangle_g.
\quad}
\tag{1220.10}
$$
这个式子保留原 cup 的全部尺度，包括原 gap 配对中的 $2$；没有留一个未确定的 principal-polarization 单位。

## 3. 将同一拟极化真正提升到 R

不能由特殊纤维上 (1220.5) 整，直接宣称 $\mu/p$ 在 $R$ 上整。这里使用本模型额外已付的常值厚化。

令
$$
S_0=R/(\pi_0^{2m}),\qquad I=(\pi_0^{2m})=(\pi_0^{p-1}).
$$
R1217 (1217.11) 对本篇的实际 $\mathcal H$ 给保持原特殊标记的同构
$$
\mathcal H_{S_0}\simeq\mathcal H_k\times_kS_0.
\tag{1220.11}
$$
实际 Hom 的 nilpotent-PD 唯一性遂使 $\mu_{S_0}$ 为常数态射 $p\lambda'_k$。这里 $S_0$ 的特征是 $p$，但 BT 态射 $[p]$ 并非零；没有将 (1220.9) 当作零映射。

在 $I$ 上取 usual divided powers $x^r/r!$。若 $x\in I$，则
$$
v_{\pi_0}(x^r/r!)
 \ge r(p-1)-e_0v_p(r!)
 \ge (p-1)+(r-1)\frac{p-3}{2}.
\tag{1220.12}
$$
所以这些 divided powers 整、保持 $I$ 且拓扑幂零，并与 $pW$ 上的 canonical PD 相容。可先在每个 $R/p^N$ 上用 nilpotent-PD 理论，再取相容极限。

评价使用 PD objects 的同一箭头
$$
(S_0,R,I)\longrightarrow(k,W,(p)).
$$
底映射 $k\to S_0$ 与 $W\to R$ 相容且 $pW\to I$；这里没有把 $R\to k$ 的整个理想 $(\pi_0)$ 宣为合法 PD 理想。因此 (1220.11) 给
$$
\mathbb D(\mathcal H_{S_0})(R)=M_{\mathcal H}\otimes_WR,
\qquad
\mathbb D(\mu_{S_0})(R)=p\,\mathbb D(\lambda'_k)\otimes_WR.
\tag{1220.13}
$$

实际 $\mu_R$ 保持实际 Hodge 子格。该子格是直和因子，商为 $R$-自由；$R$ 无 $p$ 挠。故从 (1220.13) 可在 Hodge 保持条件中消去 $p$，得到 $\mathbb D(\lambda'_k)$ 本身保持实际 Hodge。Grothendieck–Messing 给唯一整 BT 提升
$$
\boxed{\quad
\lambda'_R:\mathcal H\xrightarrow{\sim}\mathcal H^\vee,
\qquad p\lambda'_R=\mu.
\quad}
\tag{1220.14}
$$
其逆也提升：矩阵本来完美，模 $\pi_0$ 在 Hodge 上为同构，故实际 Hodge 上也是同构，逆保持 Hodge。交错性和对偶关系由同一原 $\mu$、Hom 无 $p$ 挠及唯一性保持。因此它是本模型的真实主拟极化。

这段证明依赖 (1220.11)。它不声称任意良约化 BT 的特殊 Hom 都在任意高度分歧底上饱和，也不把一个特殊纤维同构自动延伸到 $R$。

## 4. 实际 Hodge 图与 canonical Lie 商

沿 (1220.13) 的**同一个**晶体评价写
$$
M_{\mathcal H}=M_-\oplus M_+,\qquad
M_-=M_{\mathcal H,-a},\quad M_+=M_{\mathcal H,a}.
$$
实际 Hodge 投影到 $R M_-$ 模 $\pi_0$ 为同构，故整地为同构。原 tame 作用迫其图系数的角色是
$-2a\equiv2m\pmod{e_0}$。由
$R=\bigoplus_{h=0}^{e_0-1}W\pi_0^h$，准确有唯一
$$
T:M_-\longrightarrow M_+\quad\text{的 }W\text{-线性矩阵，使}
$$
$$
\operatorname{Fil}_{\mathcal H,R}
=\{\,y+\pi_0^{2m}Ty:y\in R M_-\,\}.
\tag{1220.15}
$$
$T$ 是实际模型的 Hodge 矩阵；没有将它设为零。

原商据此有明确整同构
$$
Q_{\mathcal H}
=(M_{\mathcal H}\otimes_WR)/\operatorname{Fil}_{\mathcal H,R}
 \xrightarrow{\ \sim\ }R M_+,\qquad
[x+y]\longmapsto x-\pi_0^{2m}Ty.
\tag{1220.16}
$$
其定义使用已固定的两角色直和，因此没有任选 Hecke 不稳定的补空间。

一阶 cohomology 的 $Q_{\mathcal H}$ 是 $\operatorname{Lie}(\mathcal H^\vee)$。用真实主拟极化 (1220.14) 识别后，得到
$$
\boxed{\quad
\operatorname{Lie}(\mathcal H)
 \xrightarrow{\ \sim\ }R\otimes_W M_{\mathcal H,a}.
\quad}
\tag{1220.17}
$$
这是实际良模型的 Lie 格，非原曲线 Hodge 的环境饱和交。

对原实际 Hecke 态射，(1220.11) 的常值标记使其在 (1220.13) 的矩阵等于特殊 crystalline 矩阵，且按 $\pm a$ 分块。Hodge 保持性迫两块与 $T$ 互 intertwine，所以 (1220.16) 逐态射相容。实际 Lie 上的协变作用在右边准确为 $(u^\dagger)^*$，沿 R1035 的同一 Rosati 约定；特别不能把 $\delta_*$ 和自然 $\delta^*$ 的标签混用。

## 5. 实际算术下降和完整晶体上的 Pi

R1218 的 finite-character / Serre-tensor 构造在原算术底上定义；chosen $p$ 槽的系数位于 $\mathbf Z_p$。原算术下降 $\alpha$ 因而作用于 $\mathcal H$，保持 (1220.1)，在 $W$ 上为 $\sigma_W$ 且固定 $\pi_0$。它与同一 crystalline $F,V$ 相容。

记原 generic-tail 的算术下降为 $\alpha_g$，本模型上为 $\alpha_{\mathcal H}$。实际 $B=i_k^*$ 给
$$
B\alpha_g=\alpha_{\mathcal H}B,\qquad
j\alpha_g=\alpha_{\mathcal H}j.
\tag{1220.18}
$$
定义完整晶体上的 $W$-线性算子
$$
\Pi_{\mathcal H}=F_{\mathcal H}\alpha_{\mathcal H}^{-1}.
$$
由 (1220.2)、(1220.18) 和 R1212 的原 generic 尾恒等式，
$$
\boxed{\quad
\Pi_{\mathcal H}j=j\Pi_g,\qquad
\Pi_{\mathcal H}^2=-p,\qquad
\Pi_{\mathcal H}^{\dagger}=-\Pi_{\mathcal H}.
\quad}
\tag{1220.19}
$$
最后两式在**完整** $M_{\mathcal H}$ 上成立。等价的半线性式仍为
$F_{\mathcal H}^2=-p\alpha_{\mathcal H}^2$，不删除 $\alpha_{\mathcal H}^2$。

$\Pi_{\mathcal H}$ 将 $M_+$ 送入 $M_-$；它一般不保持 (1220.16) 的 Lie 商。因此下面只通过完整晶体上的配对定义 Lie 型，不将 $\Pi_{\mathcal H}$ 本身冒称一个 Lie 端同态。

## 6. 实际 Lie 上的整完美对称型

在 (1220.17) 的 $W$-格 $M_+$ 上置
$$
\mathscr B_{\mathcal H}(x,y)
=P_{\mathcal H}(\Pi_{\mathcal H}x,y).
\tag{1220.20}
$$
原 $F_g$ 将 gap $M_{g,-a}$ 整地同构到 $M_{g,a}$；经 $j$ 运输，$F_{\mathcal H}$ 将 $M_+$ 整地同构到 $M_-$。再用 (1220.5) 的完美交叉，得 $\mathscr B_{\mathcal H}$ 整且完美。由 $P_{\mathcal H}$ 交错及 $\Pi^\dagger=-\Pi$，它为**对称**双线性型。

对 $x,y\in M_{g,-a}$，所有尺度可写成
$$
\boxed{\quad
\mathscr B_{\mathcal H}(jx,jy)
=\sigma_W\mathscr B_g(x,y).
\quad}
\tag{1220.21}
$$
这是半线性 $j$ 下的准确运输。若沿 R1212 的原基
$\widetilde f_s=\tau_s[z_s^{-1}]$ 取 $e_s=j\widetilde f_s$，则
$$
\overline{\mathscr B}_{\mathcal H}(e_s,e_t)
=\frac{3\gamma^2B_s^2}{2}\,\mathbf1_{t=s^p}.
\tag{1220.22}
$$
这里 $B_s=2(1-s^3)h_p'(s)$ 是原 canonical Igusa 系数。R1212 (1212.20)、(1212.23)–(1212.24) 在同一基中已证明 $A_s,C_s^2,\gamma^2\in\mathbf F_p$、$B_s^2\in\mathbf F_p$ 及 $q_{h,s}=q_{h,s^p}$；此处 $B_s$ 是 canonical Igusa 系数，不是多项式变量 $B=b^3$。因此 (1220.21) 的 $\sigma_W$ 在该显示 Gram 系数上确可删去，没有多出的 Frobenius 或未知单位。任意外部系数按两槽 $k$-线性代入；不能因某些算术向量满足 $x_{s^p}=x_s^p$ 就改称此型半线性。

原自然 deck 满足
$$
F\delta=\delta F,\qquad
\alpha\delta\alpha^{-1}=\delta^p=\delta^{-1}.
$$
因此
$$
\Pi_{\mathcal H}\delta=\delta^{-1}\Pi_{\mathcal H},
\qquad
\mathscr B_{\mathcal H}(\delta x,y)
=\mathscr B_{\mathcal H}(x,\delta y).
\tag{1220.23}
$$
不同自然 deck 角色对 $\mathscr B_{\mathcal H}$ 正交；这不是同时作用两槽的 $\delta$ 不变型。$j$ 将自然 eigenvalue $\zeta$ 送到 $\zeta^p$；若回实际 Lie 协变 deck，还须按 (1220.17) 同时换成 $(\delta^{-1})^*$。

对于原已付、与 $q$ 及算术下降相容的实际 Hecke 对应，$\lambda'_R$ 的 Rosati 正是原 $\lambda_{\mathcal G}$ 的限制，$F,\alpha$ 又保持该实际对应。于是 (1220.20) 保留原 adjoint 平衡；特别对原自伴 split-Hecke 算子 $T$，明确有
$$
\mathscr B_{\mathcal H}(Tx,y)
=\mathscr B_{\mathcal H}(x,Ty).
\tag{1220.24}
$$
对一般对应则在右槽用其原 Rosati adjoint。

## 7. 原列运输的范围

R1219 对同一个 $f$ 证明了
$$
f^*(H_{-a}^{\rm cot})=\pi_0^{2m}P_{\rm all},
\qquad
P_{\rm all}=q\Gamma_{\rm all},
$$
其中 $H_{-a}^{\rm cot}$ 是 R1218 的实际 $W$-特征余切格。记准确单位同构
$\mathcal D=\pi_0^{-2m}f^*:H_{-a}^{\rm cot}\xrightarrow{\sim}P_{\rm all}$。
对任意在原范围内定义了 formal log 的同一个原点 $P$，函子性准确给
$$
\langle h,\log_{\mathcal H}(fP)\rangle
=\pi_0^{2m}\langle\mathcal D h,\log_{\mathcal G}(P)\rangle.
\tag{1220.25}
$$
这里 $f=D_{\rm den}^{-1}v_0$ 中素于 $p$ 的整数分母（R1218 记为 $D$）作为 BT 自同构读取；$\mathcal D$ 则是实际余切比较，不将它当作这个整数。若需要全局实际点，可先保留 $v_0$，最后只约这个已知 $p$-单位。

因此原形式列和首 jet 可以在这个实际纯模型上按同一个准确 $\pi_0^{2m}$ 比较，而不是仅在环境 Hodge 格上比较。本式不先断言 $P$ 的 pure 分量等于一个已固定简单商的 $\beta$，也不把对单个 $\log P$ 的 annihilator 当作完整 Mordell–Weil 的 annihilator。

后续仍须在这一实际 Lie 格上使用原全 MW、split-Hecke / $F_0$ 来源和给定 $C$ 的实际映射。本文的完美型没有把 $\ker\mathfrak c$ 中某个任选子空间的限制自动变成完美，也没有证明原盘已由一个有限条件排除。Serre 主目标仍 OPEN。

## 来源与核验

- R1218：同一个实际 Serre-tensor image、两向 BT 映射、$AB=BA=p$、$j=V^{-1}B$ 和全部负权 Hodge。
- R1217 §§2–3：同一 marked $S_0$ 常值 BT；本篇另给 $R\to S_0$ 的全部 PD 估值与特殊到整态射的提升。
- Messing, *The Crystals Associated to Barsotti–Tate Groups*, LNM 264 (1972)，[原文](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/messing72.pdf)，Chapter V §1 Theorems 1.6、1.10，§2 Theorem 2.1：同一 nilpotent-PD deformation / morphism 比较；原准确入口已在 R1198 实读。本篇通过 $R/p^N$ 逐层使用并取相容极限。
- R1035 §§1–3：自然 cohomology 与协变 Lie 的 Rosati 约定、两 PD 厚化方法；本篇重新支付实际 pure 模型的常值性与主拟极化，未将最低型零图直接搬到 mixed packet。
- R1212 §§5–6：原 gap / cup 的 $2$、actual $\alpha$、完整 $F^2=-p\alpha^2$、canonical $B_s,\tau_s,\gamma$ 及自然 deck 字典。
- R1216 §1：原实际 $E_m$ 主极化因子及其全角色；R1219：同一个实际余切拉回的准确格等式。

全文为纸面证明，未执行数学程序。o2_high_coefficient 窄核 (1220.4)–(1220.14) 的格、两条 PD 来源、Fil 消 $p$、整逆提升及准确尺度；o2另窄核 actual Lie 图/商、协变 $(u^\dagger)^*$、$j$ 的半线性、$\Pi$ 与自然 $\delta$ 的槽及同一基的 Frobenius 运输，未见新范畴号错误；不外推指定 $C$/whole-MW。
