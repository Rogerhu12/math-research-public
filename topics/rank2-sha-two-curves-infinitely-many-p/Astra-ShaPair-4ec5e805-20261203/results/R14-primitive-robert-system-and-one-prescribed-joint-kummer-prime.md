# R14 — 原 Robert 系统整生成与事前共同辅助素数上的完整第一理想

**已证明；主目标未完成。** 原权一系统自身在每个有限深度为基。只凭四个已知有理点即可规定正密度的共同辅助素数；每个这样的辅助素数分别取得两条原曲线完整的第一导数理想。研究素数 p 的无穷非零仍须另证。

母题 [R35](../../../rank2-sha-infinitely-many-p/results/R35-single-auxiliary-prime-and-strict-mordell-weil-line.md)（2026-11-12，公开导入提交 033f0dc920ffcd4c9ba773d90cbf0b2bc54b6c36，blob bc308a2b7f179a3aaeb6ed5a1977b426e47d1208）已在 E:y²=x³−17x 的 ordinary 单曲线场景证明严格 MW 线预选辅助q、逐q完整第一理想与 r+t 账单。本文新增适用范围是两原 E137/E219、惰p、四点共同q，以及实际权一 Robert KS；不把此前机制或账单泛称首次。根会话已全文核读 R35；详细查重见 ../notes/R14-R35-precedent-audit.md。

## 1. 事前由四个原标记点定义共同辅助素数

固定每条 $E_d/\mathbf Q$ （$d=137,219$）上两个独立有理点 $P_d,Q_d$。设 $K=\mathbf Q(i)$，$F=K(\sqrt{30003})$，$O=\mathbf Z_p[i]$，$A_h=\mathbf Z/p^h$。对充分大的惰素数 $p$ 和任意 $h\ge1$，有正密度的有理素数 $q$ 同时在 $F$ 和两曲线的 $p^h$-分点域完全分裂，使得对两条曲线，各自两个标记点的 Kummer 类在
$$H^1_{\mathrm{ur}}(\mathbf Q_q,E_d[p^h])\simeq A_h^2$$
均构成一组 $A_h$-基。还可令 $q$ 在任意预先指定的有理圆分 $p$ 幂层完全分裂。圆分层可以随 $h,p$ 选。所涉高斯 $\mathfrak q\mid q$ 满足原权一 Robert 导数的 admissibility 条件。

**证明。** 在 $F$ 上通过二次扭同构把四点送至 $E_{137}(F)$，记 $U_1,U_2,U_3,U_4$。扭比为 $219/137$，平方根在所给实二次域。$\mathrm{Gal}(F/K)$ 将前两者固定、将后两者变号，区分两个 $\mathbf Z[i]$-子空间。在每对内部，复共轭固定原实有理点与实扭同构，且将 $i$ 变为 $-i$。若一对有线性关系，分别取共轭正部分和负部分，即得到两个原有理点间的有理关系，故所有系数均零。四点在 $E_{137}(F)/\mathrm{tors}$ 中生成的秩四 $\mathbf Z[i]$-子模在其饱和中指数有限；排除该指数和原有限挠群的素因子，四个类在 $E_{137}(F)/p$ 中 $\mathbf F_{p^2}$-独立。

令 $E=E_{137}$、$F_0=F(E[p^h])\mathbf Q_s$，其中 $\mathbf Q_s$ 为指定圆分 $p$ 幂层。$F_0/F$ 阿贝尔，因 CM 和圆分作用都阿贝尔。$p\nmid 30003$ 时 $F$ 在惰 $p$ 处分裂于 $K$ 上的二次扩张：在 $\mathbf F_{p^2}$ 内每个 $\mathbf F_p^\times$-元都是平方。故 $F_v=K_p$。相应 Lubin–Tate 高度一的 Gaussian 局部特征在 $E[p]$ 上有全部 $\mathbf F_{p^2}^\times$ 标量；第一非零分点满足 Eisenstein 多项式 $[-p](t)/t=-p+t^{p^2-1}$（在原严格坐标），扩张次数正好 $p^2-1$。$\mathrm{Gal}(F_0/F)$ 于是含一个剩余标量 $a\ne1$。由于阿贝尔，Sah 引理给 $H^1(F_0/F,E[p])=0$。因此四个 Kummer 类限制到 $F_0$ 仍独立；在 $F_0$ 上它们是四个真同态 $G_{F_0}\to E[p]$。

四同态的像 $W\subset E[p]^4$ 是 $\mathbf F_p$-线性子空间，稳定于 $\mathrm{Gal}(F_0/F)$ 的共同标量作用，故为 $\mathbf F_{p^2}$-线性子空间。在任何真子空间上总有非零的 $\mathbf F_{p^2}$ 线性形式为零，与四同态独立矛盾。故 $W=E[p]^4$。取每个 $U_j$ 的一组 $p^h$ 除点 $V_j$，联合 Kummer 平移 $G_{F_0}\to E[p^h]^4$ 的像是加法子群，其对乘 $p^{h-1}$ 还原的像恰为上述 $W$。有限阿贝尔 $p$-群的 Nakayama 引理给高阶整个 $E[p^h]^4$ 皆可实现。

固定 $E[p^h]$ 的一个 $O/p^h$-基 $e$，取对四个除点的平移为 $(e,ie,e,ie)$ 的 $F_0$ 上 Galois 元。取全部这些除点的域之 Galois 闭包并延拓此元素；$F_0/\mathbf Q$ 本身 Galois。Chebotarev 给出该元素的共轭类拥有正密度有理素数。在选定的素位使 Frobenius 为所取元，$q$ 在 $F_0$ 完全分裂，Frobenius 在分点上的平移恰为上述四元组。原有理点在不分歧 Kummer 局部类中的坐标就是 $\mathrm{Fr}_q(V_j)-V_j$。所以两组均为 $A_h$-基。改选共轭素位仅产生共同可逆基变换或扭同构符号，满秩性不变。

**结果的确切范围。** 对这样的 $q$，已知有理秩二使两点生成 $E_d(\mathbf Q)/p^h$（排除固定有限指数）；$\operatorname{Sel}_{p^h}(E_d/\mathbf Q)$ 的 $q$ 处局部化在此子群上是同构。于是通常 Kummer 正合列的商映射在 $\ker(\operatorname{loc}_q\mid\operatorname{Sel}_{p^h})$ 上限制为到原 $\Sha(E_d/\mathbf Q)[p^h]$ 的同构，两条曲线同一个 $q$ 同时成立。若还需某个深处比较权 $k$ 在深度 $N$ 的 auxiliary admissibility，将上述 $F_0$ 再扩大为含 $K(T_k/p^N,\mu_{p^N})$ 的 Galois 闭包（加入其共轭支）；在 $F$ 上仍阿贝尔，Sah 与联合 Kummer 论证完全保留。这一正密度约束控制的量是四个给定点的 Frobenius 平移，原非零 $D_{\mathfrak q}\bar c_{1,\mathfrak q}$ 另外依赖带新导子 $\mathfrak q$ 的真实 Robert 元素。


沿用 [R13](R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md) 的 $O_h,T_j,Y_j$ 与 actual canonical 结构 $\mathcal F$，沿用上节的四个有理点。所有文献编号均为 Burns–Sakamoto–Sano II 期刊接收本 https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf#page=2 。这里只用R13 内已逐项检验的 Hypotheses 3.2、3.3、4.2、6.4、6.6、6.14 和原高权 determinant。

## 2. 原系统整生成与每个标记辅助素数的精确取值

**定理。** 每个充分大的惰 $p$、任意 $h\ge1$ 与各个 $d=137,219$，真实权一 Robert–Kolyvagin 系统 $\kappa^{(1,h)}_d$ 是整个 $\operatorname{KS}_1(T_1/p^h,\mathcal F)$ 的 $O_h$-基。对每个可容高斯素理想 $\mathfrak q\mid q$，若 $q$ 为使两条曲线的给定有理点在不分歧局部 Kummer 群各给一组 $\mathbf Z/p^h$ 基的完全分裂有理素数，则对这同一个 $\mathfrak q$ 同时有
$$\operatorname{im}(\kappa^{(1,h)}_{d,\mathfrak q})=\operatorname{Fitt}^{O_h}_1(Y_{d,1}/p^h),\qquad d=137,219.\tag{1}$$
像表示横截 Selmer 群上的所有线性形式对这单个导数的取值理想。这些 $q$ 在每个 $p,h$ 上有可事前规定的正密度 Chebotarev 类，完全由四个有理点和分点域定义。没有使用 $\Sha$ 未知元素选择 $q$。

**一、原权一 Euler 系统所给的 KS 本身为基。** 固定 $h$、原高权 $k=1+(p^2-1)p^{h-1}$，并取 $N>\max(h,\ell_OY_k)$。R13 §4 已由原 $g_k$ 的实际内容与 BSS Th.5.4(ii) 证明 $\kappa^{(k,N)}$ 是基。由同一定理 (iii)，对每一非负 $i$ 都有
$$I_i(\kappa^{(k,N)})=\operatorname{Fitt}^{O_N}_i(Y_k/p^N).$$
有限多辅助素的 BSS 修正不会破坏降系数。确实，对 $\mathfrak n$ 中的素点保持同一射线 $p$-群及其生成元，BSS §6.4 的分量公式是对 $\mathfrak d\mid\mathfrak n$ 取有限和。各项分别由原 $D_{\mathfrak d}c_{k,\mathfrak d}$ 的不变下降、$\prod_{\mathfrak q\mid\mathfrak d}(\sigma_{\mathfrak q}-1)$，及由剩余 Euler 因子 $P_{\mathfrak q}(\mathrm{Fr}^{-1}_{\mathfrak q})$ 投影至 $O_N\otimes I/I^2$ 所组成的行列式乘得。原文 §6.4 的 $\mathcal D_{\mathfrak n}$ 及 $\kappa(c)_{\mathfrak n}$ 公式。所有运算与 $O_N\to O_h$ 交换，且更换为与 $T_k$ 模 $p^h$ 相等的 $T_1$ 后这些 Euler 因子相同。未求导的全射线类模 $p^h$ 的相等由R13 §2 的共同通用 Robert–Kummer 类在所有辅助导子上的扭曲给出。下降唯一，因为这些射线 $p$ 扩张中剩余表示无不变量。

因此每个高层可容 $\mathfrak n$ 的修正分量在 $h$ 还原为真实权一同一 $\mathfrak n$ 的分量。仍是 rank-one 系统，rank 固定一与 $\nu(\mathfrak n)=i$ 并非同一个指标。故R13 §5 对 $M_N=H^1_{\mathcal F(\mathfrak n)}(K,T_k/p^N)$ 的线性形式降系数及延拓证明对每个 $i$ 原样成立；只需对每个 $\mathfrak q\mid\mathfrak n$ 取其相容 transverse 局部条件。得到
$$I_i(\kappa_d^{(1,h)})=\operatorname{Fitt}^{O_h}_i(Y_1/p^h)\quad (i\ge0),$$
其中从左到右包含用 BSS Th.5.4(iii)，反包含则由高层与 Fitting 基变换取得。选 $i$ 至少为 $Y_1/p^h$ 的最少生成元数，则右边为单位理想。若权一 $\kappa_d^{(1,h)}$ 在 $p\operatorname{KS}_1$ 中，每个分量的全部取值均在 $pO_h$，与上述等式矛盾。因 KS 模自由秩一，故实际权一系统是基，无需假设权一 $Y_1$ 有限。

**二、每个标记 $q$ 达到完整理想。** 记 $A=T_1/p^h=O_h(\bar\psi)$，$B=A^*(1)=O_h(\psi)$。两者经 Gaussian 标量共轭分别识别为原 $E[p^h]$，且 all Kummer 条件在此识别下保持。固定上面 Chebotarev 产生的 $q$ 与 $\mathfrak q\mid q$。令 $S^*=H^1_{\mathcal F^*}(K,B)$，故 $S^{*\vee}=Y_1/p^h$。在 $A$ 的原 canonical 群，$p$ 处完全放宽，故实际有理点 $P_d$ 的 Kummer 类属于该群。在 $\mathfrak q$ 处 $P_d,Q_d$ 的两列组成 $\mathbf Z/p^h$ 基，于 $O_h$-秩一未分歧线各自为原始元。所以 $H^1_{\mathcal F}(K,A)\to H^1_{\rm ur}(K_{\mathfrak q},A)$ 满射。

令 $S^*_{\rm rel}$ 为 $S^*$ 在 $\mathfrak q$ 处放宽到全部局部 $H^1$ 所得的群。Poitou–Tate 或全局互反表明 $S^*_{\rm rel}$ 在 $\mathfrak q$ 的局部像正交于上段 $A$ 的整个不分歧线：所有其余局部配对均为零，因为 Selmer 条件相互对偶。$\mathfrak q$ 的未分歧线是 $B$ 的不分歧线的正交补（局部分解为未分歧与横截两条自由线）。于是所有放宽类在 $\mathfrak q$ 仍未分歧，$S^*_{\rm rel}=S^*$。故 dual transverse 结构的群正好是 $S^*$ 在 $\mathfrak q$ 局部化为零的核：对偶 transverse 是 $B$ 的 transverse，而它与未分歧线交为零（BSS §3.1.3–4，也可直接由分裂表示时的局部双线性对偶计算）。

该局部化满到 $H^1_{\rm ur}(K_{\mathfrak q},B)=O_h$。为此取 $\mathbf Q_p$ 中两点的局部形式对数 $x,y$；两者都不为零。将 $(y,-x)$ 同乘 $\mathbf Q_p^\times$ 的一个数，得 $(a,b)\in\mathbf Z_p^2$，至少一项为单位，且 $ax+by=0$。积分组合 $aP_d+bQ_d\in E_d(\mathbf Q)\otimes\mathbf Z_p$ 在 $E_d(\mathbf Q_p)^\wedge_p$ 中为零：后者没有 $p$ 挠，形式对数在张量 $\mathbf Q_p$ 后为同构，故已在完成格中为零。将其 Kummer 类降模 $p^h$ 再限制到 $K$ 就属于 $S^*$，其在 $\mathfrak q$ 处是两个给定 $\mathbf Z/p^h$ 基向量的原始组合，故在 $O_h$ 未分歧线上为单位。严格性只用于此实际已知向量。

令 $C=\ker(S^*\to O_h)$。满射向自由模分裂，$S^{*\vee}\simeq O_h\oplus C^\vee$，且 $C=H^1_{\mathcal F(\mathfrak q)^*}(K,B)$。所以 $\operatorname{Fitt}^{O_h}_1(Y_1/p^h)=\operatorname{Fitt}^{O_h}_0(C^\vee)$。第一部分证明的实际权一 KS 为基，BSS Th.5.4(ii) 对单个 $\mathfrak q$ 给 $\operatorname{im}(\kappa^{(1,h)}_{d,\mathfrak q})=\operatorname{Fitt}_0(C^\vee)$，即 (1)。这条公式对两曲线的同一个 $\mathfrak q$ 成立。原单素导数等于原 $D_{\mathfrak q}\bar c_{1,\mathfrak q}$ 的下降（张量所选生成元）。

**后果与界限。** 对每一 $p,h$ 可以先按照完全明确的共同有理点 Kummer–Chebotarev 条件选任一 $q$，不必先了解两曲线原余群。分别在所选同一射线域计算两条原 Robert 单素导数，所得两个取值理想各自已经是该曲线的最大单素理想。随着 $p$ 变化，这给出两个确定射线导数的直接非同时消失问题；已知四点的原始性经上述证明只确定它们检测的理想，尚未给出无穷个 $p$ 上理想非零。

## 3. 单个原导数给出原通常主部的精确阶 令 $r=r_{d,p}$ 为 $E_d(\mathbf Q)$ 在 $E_d(\mathbf Q_p)^\wedge_p$ 的闭像指数之 $p$ 估价。这个格指数有限，这里使用全 Mordell–Weil 格；排除两个固定独立点生成子格的有限指数的素因子后，可由这两个点在局部原形式对数格中的坐标计算。升至 $K_p$ 后同一指数的 $O$-长度仍为 $r$。确实，全局及局部的 $p$ 完成点群经复共轭分正负，$[i]$ 互换两部分，正部正好是有理点的相应完成（取固定用 $2$ 可逆）。因此原两个 $\mathbf Z_p$-格之间的映射在 $K$ 上恰为它向 $O$ 的标量扩张。固定大 $p$ 的全局 $p$ 挠和此处局部 $p$ 挠均为零。

若 $\delta=0$，记 $t=\log_p|\Sha(E_d/\mathbf Q)[p^\infty]|$。则对每个 $h$ 和上述每个标记 $q$，两曲线各有以下精确等式
$$\operatorname{im}(\kappa^{(1,h)}_{d,\mathfrak q})=p^{\min(h,r+t)}O_h.\tag{2}$$
若 $\delta>0$，各深度的该理想均为零。特别，若在一个深度测到此原导数的取值理想为 $p^vO_h$、$v<h$，即得原通常 $p$ 主部有限且其阶恰为 $p^{v-r}$。

证明。设 $D=E_d(K)\otimes\mathbf Q_p/\mathbf Z_p\simeq(L/O)^2$，$U$ 为 $K$ 上 $p$-主 usual Selmer，$R$ 为同一表示的严格局部群，故 $Y_1=R^\vee$。$D$ 到局部 Kummer 群 $L/O$ 的格映射只有一个非零 Smith 因子 $p^r$，其在可除群上的像是全部，核同构于 $L/O\oplus O/p^r$。故由 $R\subset U$ 和 $D\subset U$ 有 $R/(R\cap D)\simeq U/D=\Sha(E_d/K)[p^\infty]$。对 $p$ 奇，后者的共轭正部由 restriction/norm 与地方对偶条件确实等同于 $\Sha(E_d/\mathbf Q)[p^\infty]$；$[i]$ 互换正负部，故其 $O$-长度等于 $t$。于是 $R$ 中的可除 $L/O$ 是它的整个可除子群，剩余有限商长为 $t+r$。取对偶给 $Y_1\simeq O\oplus M$，$\ell_O M=r+t$。对任意 $h$，$\operatorname{Fitt}_1(Y_1/p^h)=\operatorname{Fitt}_0(M/p^h)=p^{\min(h,\ell_O M)}O_h$，由 Smith 形直接算得。这与 (1) 给 (2)。反向若 $\delta>0$，$Y_1$ 有至少两个自由因子，$\operatorname{Fitt}_1(Y_1/p^h)$ 恒零。此精确公式只在实际非零可见时解出原阶，没有预设任何 $p$ 的非零。
