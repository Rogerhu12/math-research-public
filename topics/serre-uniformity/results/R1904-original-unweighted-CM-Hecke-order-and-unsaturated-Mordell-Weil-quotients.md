# R1904　原无权 CM 迹的 Hecke 序、未经整闭包的指定本位及实际指数

日期：2026-12-05。以下是原点假设下的精确本位格与实际群商结论；不宣称异常素数绝对上界。

在原 $p>37$、$p\equiv11\pmod{12}$ 分支，取 R1184、R1897、R1899 同一真实活跃非 CM 商及同一原有理盘点假设。记
$$
 G^0_{\rm im}=q_C J(\mathbf Q)_{\rm tf},\qquad
 G^0_{\rm CM}=\langle q_C T(z):z\text{ 为原 CM 闭点}\rangle_{\mathbf Z}
$$
为 $C(\mathbf Q)_{\rm tf}$ 中的像（无挠指在靶中除挠）。仍以
$\beta=q_C((p-1)D_0)=3(p-1)q_C[c_1-c_0]$ 为基。R1899 的 $H_{\rm im},H_{\rm CM}$ 分别是上两格的 $\mathcal O'=\operatorname{End}_{\mathbf Q}(C)$ 张成。实地点 $X$ 给 $P_X=q_C[X-c_1]=\lambda_X\beta$。固定 R1897 §6 原嵌入 $\psi:F_0\hookrightarrow K$、未分歧 $W$。对每个群 $G$ 置 $L(G)=W\langle\psi(G/\beta)\rangle\subset K$，只用 $W$ 张成。在极大黏合因子仅取指定 $K$ 坐标；另一个 $W$ 邻坐标的完整估值已在 R1897 求出。设 $T_0=L(G^0_{\rm CM}),V_0=L(G^0_{\rm im}),T=L(H_{\rm CM}),V=L(H_{\rm im})$。以下各等式均在已标记的 $K$ 中。

## 一　无权 CM 迹恰张成本位 Hecke 序

令 $B_\psi$ 为 R1268.(18) 的 $\mathcal R$ 在所选因子的像。非极大浅三次其像 $B=W+\pi^2\mathcal O$；极大黏合的 $K$ 坐标其像 $\mathcal O_K$。则
$$
                 T_0=B_\psi,\qquad T=B_\psi D,\qquad
                 D=W\langle\psi(\mathcal O')\rangle .
$$
最后两序的乘积指乘积所张 $W$-模，已为环。

首先 R1268.(11),(17)–(19) 将 $\mathcal R$ 整地表示为 $(N,6p)=1$, $N\equiv1\bmod3$ 的真 good $\mathsf T_N$ 的 $W$-span。它们在 canonical 的所有 Weil 配对组件并上是有理对应，且与 $\delta$ 交换（R1257 §3、R1268.(5)），因此经原三次 cocycle 扭回后仍在 $\mathbf Q$ 定义。这里不将单个 inert $\mathsf T_\ell$ 当成原全局有理对应。取 Hecke 对应的标准整 normalization，在除子上是有限 pull–push，保持 CM 支撑。若 $d_N$ 是其度，$\mathsf T_N c_0-d_N c_0$ 次数零且为 $\delta$-不变，因 $q_C N_\delta=0,\ N_\delta=1+\delta+\delta^2$，其 $q_C$ 像在无挠群中为零。$\mathsf T_N c_1$ 是由 CM 闭点最小轨道组成的有理除子，故 $\mathsf T_N\beta$（指其在原商上的标量作用）属于 $G^0_{\rm CM}$。R1257 §3.3 的同一 $f,E_m$ 及 R1897.(1) 识别其真系数为 $\psi$ 上的本征值。于是 $B_\psi\subset T_0$。上述证明同样适用于这些对应的一切整复合；split-good 本征值生成 $F_0$（R1011、R1224），故 $G^0_{\rm CM}\otimes\mathbf Q=F_0\beta$，实际 $G^0_{\rm im}/G^0_{\rm CM}$ 为有限群。

反向取任何一个原 CM 闭点。R1899 的异域和同域正 $p$ 导子两类在商上无挠像为零。其余类的标量为 $a h$，$a=d/(3(p-1)D_{\rm good})\in\mathbf Z_{(p)}$，$h$ 是 R1899 §5 的实际 $A_{\mathbf Q}\in\operatorname{End}_{\mathbf Q}(J)\otimes\mathbf Z_{(p)}$ 在同一个一次重数 $C$ 上的标量。须证明 $h$ 在原序内。R1899 的各项在 $p$ 为 $N_p$ 角 $e_{N_p}g_pe_{N_p}$ 的线性组合，$r_p=0$ 保证 $g_p\in\mathrm{GL}_2(\mathbf Z_p)$（除中央标量），故实际因子由 $\mathrm{PGL}_2(\mathbf F_p)$ 的群代数给出。$e_{V_m}$ 为其中心 character 幂等元，$e_{V_m}e_{N_p}$ 是该角中的中心元。其它地方的对应、$\delta,E_\pm$ 均与它交换。此论证亦保外系数共轭及实际 Galois 平均，因为 R1218.(4–5) 的 $q_{E_0}$ 在原 $\mathbf Q$ 模型的全部 Weil 分支上定义。故 $A_{\mathbf Q}$ 与 $q_{E_0}$ 交换。清一个 $p$ 单位分母后由 R1218.(7–10)、§8，它在原 Serre tensor 上保持 $u=Dpq_{E_0}$ 的真实阿贝尔像，沿 $v_0,i_0$ 延至原 Néron 模型，并在原系数槽 $\mathcal H$ 的 Lie 上整作用。因为 $A_{\mathbf Q}$ 在原算术底定义并与 tame 下降交换，它同时保持真实 $W$-角色格 $M_{\mathcal H,a,\mathrm{new}}$，并非仅保持 $R\otimes_W\Lambda$。分母可在 $p$-divisible group 上除回；没有先用 $e_{V_m}$ 的有理投影除一个 $p$。

该作用与几何 deck 交换，因为 $A_{\mathbf Q}$ 来自 $\sum E_\pm A_\pm E_\pm$，Galois 将 $\delta$ 送到 $\delta^{\pm1}$；亦与所有 even good 对应交换，它们在好处属交换球 Hecke 代数、在坏处与该乘积分处，且与 $\delta$ 交换。R1220.(15–17)、R1268.(1–3) 的实际 $\Lambda$ Lie 字典具有函子性，若改取 Rosati 约定，则同时转置，所用 even Hecke 自伴。故获得 $Y=q\mathcal R e$ 上保持原 $W$ 格的 $\mathcal R$-线性作用。由 R1268.(19)，这是秩一自由 $\mathcal R$-模；将算子施于生成元，知其为某个 $b\in\mathcal R$ 的乘法。在所选泛因子上相应值为 $\psi(h)$，由同一个 $F_0$ 在 paired 平面上的标量作用（R1224、R1877、R1897.(1)）。即使使用 Rosati，$F_0$ 全实且正 involution 为恒等，标量不变。于是 $\psi(a h)\in B_\psi$。这给反向包含；没有主张 $A_{\mathbf Q}$ 与 odd good 对应交换。再按定义张 $\mathcal O'$ 得 $T=B_\psi D$。标量 $h$ 是原 $J$ 的有理 $p$ 整对应，故它保持原有理像的 $p$ 部；R1899 §6 亦给 $TV\subset V$。原 $B_\psi$ 由上面的真全局 even good 算子张成，故 $B_\psi V_0\subset V_0$。更精确 $V=D V_0$。

## 二　浅三次的未饱和窗

设 $K/\operatorname{Frac}(W)$ 全分歧三次，$\mathcal O=\mathcal O_K$，$v_\pi(p)=3$，$B=B_\psi=W+\pi^2\mathcal O$，$s=v_\pi(z)-2=0,1,2$。记 $\lambda=\psi(\lambda_X)$。R1897 给
$$
 B\subset V_0\subset \pi^{-s}\mathcal O,\qquad
 v_\pi\lambda=-s,\qquad D\subset\mathcal O .
$$
$\mathcal O/B$ 的 $W$ 长度一，故 $T=B$ 当且仅当 $D\subset B$，否则 $T=\mathcal O$。当 $T=B$，$V=V_0$。当 $T=\mathcal O$，有 $\mathcal O V\subset V$ 且 $\lambda\in V\subset\pi^{-s}\mathcal O$，所以 $V=\pi^{-s}\mathcal O$；$V/T=(W/p)^s$。

下面给 $V_0/B$ 本身：

| $s$ | $V_0$ | $V_0/B$ |
|---|---|---|
| $0$ | $B$ 或 $\mathcal O$ | $0$ 或 $W/p$ |
| $1$ | $\pi^{-1}\mathcal O$ | $(W/p)^2$ |
| $2$ | $\mathcal O+W\lambda$ 或 $\pi^{-2}\mathcal O$ | $W/p^2$ 或 $W/p^2\oplus W/p$ |

当 $s=1$，$\lambda B=W\lambda+\pi\mathcal O$，$B+\pi\mathcal O=\mathcal O$；$\lambda$ 生成 $\pi^{-1}\mathcal O/\mathcal O$，所以 $B+\lambda B=\pi^{-1}\mathcal O$，商长二且被 $p$ 杀。当 $s=2$，$\lambda B=W\lambda+\mathcal O$，它含 $B$ 且在 $\pi^{-2}\mathcal O$ 中余长一。$v_\pi(p\lambda)=1$，故 $p\lambda\notin B$、$p^2\lambda\in B$，最小商长二并由 $\lambda$ 生成。最大商长三，乘 $p$ 的像是 $(\pi\mathcal O+B)/B=\mathcal O/B$，长一，且被 $p^2$ 杀；得表中不变因子。$s=0$ 直接由 $\mathcal O/B$ 长一。

任何原有限商 $M=G^0_{\rm im}/G^0_{\rm CM}$ 经 $W$ 张量均满射到 $V_0/B$（映射两个原系数格，取 $W$-span，再取商）。$W/\mathbf Z_p$ 未分歧，$\operatorname{len}_W(W\otimes M)=v_p|M|$，同理 $W$-剩余维数给原 $p$-秩的下界。因此 $s=1$ 时真实原商有至少两个 $p$-方向；$s=2$ 时原特定 $[P_X]$ 在 $M$ 中的阶被 $p^2$ 整除，因为其指定投影的 $[p\lambda]$ 尚非零。若 $D\subset B$ 同一结论适于 $H_{\rm im}/H_{\rm CM}$；若 $T=\mathcal O$，指定有端环投影给 $p$-秩至少 $s$。没有把各个本位的投影合并成未经验证的全局指数上界。

## 三　极大黏合的指定坐标

对 R1850、R1897 的 $B_\chi=\mathcal O_K\times_k W$ 仅投原 $K$ 坐标，设 $e=v_K(p)=[K:\operatorname{Frac}W]$, $s=v_K(i_K)-1$。原 $B_\chi\to\mathcal O_K$ 满射，所以第一节给 $T_0=T=\mathcal O_K$。R1897 算出任何有理像的该坐标赋值至少 $-s$，而 $P_X$ 取等。原 $B_\psi$ 保 $V_0$，遂准确有
$$
 V_0=V=\pi^{-s}\mathcal O_K,\qquad
 V_0/T_0=V/T=\pi^{-s}\mathcal O_K/\mathcal O_K .
$$
此处从原迹和原像的 $W$-span 已取得等号，未另用 $\mathcal O_K$ 系数张成。具体若 $s=ae+b,\ 0\le b<e$，其模为 $(W/p^{a+1})^b\oplus(W/p^a)^{e-b}$，由每层乘 $p$ 的像长度 $\max(s-je,0)$ 得出（$W/1=0$）。同样给原群商的相应 $p$-初等因子下界。所有下界均以 R1184 的真实原有理点前提为限；未证明任何该全局指数的上界或统一素数界。


## 原输入与核验

本条使用已登记的 [R1897](R1897-original-rational-disc-Mordell-Weil-coefficients-and-required-index.md) 的同一真实有理点、系数格下界及取等，和 [R1899](R1899-all-original-CM-traces-integrality-and-actual-CM-index.md) 的全部 CM 最小无权有理迹分类、实际 $A_{\mathbf Q}$ 与各坏处的 $p$ 单位分母。原迹没有加角色权，也没有先取极大 order 张成。

关键整模输入是 [R1268](R1268-original-integral-Hecke-regular-module-and-period-ideal-saturation.md) 的 (11)、(17)–(19)：这里使用较小 deck 真格 $Y=q\mathcal R e$ 对 $\mathcal R$ 的自由秩一性，而不是把原周期理想 $I_\chi$ 误认成自由格。实际像、算术下降与 Lie 函子性分别沿该文所引 R1218、R1220 的同一原对象。浅三次及黏合范围沿 R1857、R1850；各本位表没有提供其它 Hecke 极大理想的指数上界。
