# R2066：原 p 线判别式比、旋转三次域单位与调节子高度界

**状态：已证明。** 任意原 Cartan 域及整 j；不要求二挠匹配，调节子依赖保留。

2026-12-07，Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Z$，$p>37$ 是非裂 Cartan 正规化子异常素数，$p\equiv2\bmod3$。记 $H=\mathbf Q(\mathbf P E[p])$，$K$ 为正规化子商虚二次域。由 [Furio–Lombardo，Theorem 1.5](https://arxiv.org/html/2305.17780v2)，射影 Cartan $C=\operatorname{Gal}(H/K)$ 阶 $p+1$，在真 $p$ 线上单传递。用 $C^3$ 的三个轨为线分色。$H^{C^3}/\mathbf Q$ 是 $S_3$ 扩张。任选一色，其稳定子固定的非正规复三次数域记作 $F$；三个选择同构。$R_F$ 表示通常的 Dirichlet 调节子。

有绝对有效界
$$
                   h(J)\ll p(1+R_F)\log(2p).                         \tag{1}
$$
当 $h_K=1$ 时，[R2061 的二维周期下界](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) 给 $1+R_F\gg p/\log(2p)$。这里不要求 $\mathbf Q(E[2])$ 的符号或其三次扩张与 $H$ 有任何关系；所用单位只来自原 $p$ 线。证明也计算所有非整原 $J$ 在其分母处的确切赋值。

## 1. 带微分的判别式

任取有理非零不变微分 $\omega$。对每条线 $\ell$，取商同源 $\phi_\ell:E\to E_\ell$ 和唯一满足 $\phi_\ell^*\omega_\ell=\omega$ 的微分，置
$$
               d_\ell=\frac{\Delta(E_\ell,\omega_\ell)}{\Delta(E,\omega)}.
$$
这里 $\Delta(E,a\omega)=a^{-12}\Delta(E,\omega)$，故 $d_\ell$ 与 $\omega$ 的选择无关，并随 Galois 严格输运。在复均匀化 $\mathbf C/(\mathbf Z\tau+\mathbf Z)$ 上记 $q=e^{2\pi i\tau}$，乘法线记为 $\infty$。其商映射是 $z\mapsto pz$ 到参数 $p\tau$，故目标微分为 $dz/p$。其余各商是恒等线性映射到格 $\mathbf Z+\mathbf Z(\tau+s)/p$，其中 $s\in\mathbf F_p$，目标微分为 $dz$。超越常数相消，得
$$
 d_\infty=p^{12}\frac{\Delta(p\tau)}{\Delta(\tau)},\qquad
 d_s=\frac{\Delta((\tau+s)/p)}{\Delta(\tau)},\qquad
                 \prod_\ell d_\ell=p^{12}.                         \tag{2}
$$
末式由 $\Delta(\tau)=q\prod_{n\ge1}(1-q^n)^{24}$ 逐项求积：对 $s$ 乘时，$p\nmid n$ 给 $1-q^n$，$p\mid n$ 给 $(1-q^{n/p})^p$，而 $\prod_s\zeta_p^s=1$。乘法线的 $p^{12}$ 正好保留。

对 $q_0\ne p$ 且 $J$ 局部整，所有曲线可同时在有限扩张上取得好约化，以最小微分计算时拉回因子是单位（核有限 étale，或用对偶复合 $[p]$），且两最小判别式皆单位。这包含 $2,3$。

固定 $p$ 上一处。$K_p/\mathbf Q_p$ 未歧二次。原曲线潜在好超奇约化，[R21，§§2–3](R21-twelfth-power-signature-and-cm-twists.md) 具体给出含 $K_p$ 的好约化底 $L$，其绝对分歧指数 $e\in\{1,2,3,4,6\}$，允许先取足够大未歧扩张或严格 Hensel 化。$G_L\subset G_{K_p}$，故 $\mathbf F_{p^2}^\times$ 的全部标量都与一般纤维 $E[p]$ 的 Galois 作用交换。$e<p-1$，先由 [Raynaud, Corollaire 3.3.6](https://www.numdam.org/item/10.24033/bsmf.1779.pdf#page=29) 将每个标量连同其逆延拓为 $\mathcal E[p]$ 的有限平坦群概形自同构。随后基变到同时定义所有直线的扩张；后一个扩张不需满足低分歧条件。

任意两条 $\ell$ 由一个标量互送，其有限平坦闭包也被该自同构互送，所以核的余切模同构。更明确地，若 $\phi_\ell^*\omega_\ell^{\min}=c_\ell\omega^{\min}$，好椭圆概形间的有限平坦商在单位截面给 $\omega_{\ker\phi_\ell}\simeq\mathcal O/(c_\ell)$。所有 $v_p(c_\ell)$ 因而相等。目标微分应除 $c_\ell$，两最小判别式是单位，故 $v_p(d_\ell)=12v_p(c_\ell)$。联合 (2) 即在全部 $p$ 上方素处得到
$$
 v_p(d_\ell)=12/(p+1),\qquad v_p(p)=1.                             \tag{3}
$$
这一步不要求 $p$ 在 $F$ 只有一个素、更不要求原 $p$ 惯性满射三次商。

每个颜色 $\mathscr C_i$ 有 $m=(p+1)/3$ 条线。置 $V_i=\prod_{\ell\in\mathscr C_i}d_\ell$，$W_i=V_i^3/p^{12}$。则 $W_i$ 属相应的 $F_i$，且 $\prod_i W_i=1$。当 $J$ 整时，由上述全部有限位估值得 $W_i\in\mathcal O_{F_i}^{\times}$。

更一般，若 $q_0\mid\operatorname{den}J$，置 $b=v_{q_0}(\operatorname{den}J)/p\in\mathbf Z_{>0}$（R2，还有 $q_0\ne p$）。选定 $q_0$ 上一处并使用同一原 Tate 曲线；二次扭曲不影响这些微分比值。公式 (2) 的 Tate 展开给乘法线 $v_{q_0}(d_\infty)=(p-1)pb$、其余每线 $v_{q_0}(d_s)=-(p-1)b$。所以包含该地方乘法线之色有 $v_{q_0}(W_i)=2(p^2-1)b$，另两色各有 $-(p^2-1)b$（$v_{q_0}(q_0)=1$）。因此对任意有理原 $J$，$(W_i)$ 在相应三次域的分式理想群中是 $(p^2-1)$ 次幂；(1) 使用的普通单位则要求 $J$ 整。

## 2. 两个非实共轭在同一个复尖

取标准基本域，$L=-\log|q|$。只需 $L\ge100p\log(2p)$，否则 (1) 直接成立。在这个近尖区域，有理 $J$ 使实部 $\operatorname{Re}\tau=0$ 或 $\pm1/2$，所以实 Tate 表示的复共轭保持乘法线；可能的实二扭只改变符号。由于 $K$ 是虚域，复共轭在三色上是换位。故唯一实色 $0$ 包含 $\infty$，$W_0$ 取唯一实嵌入，另外两个 $W_+,W_-$ 是其非实嵌入（此处称嵌入类型；下文同时证其数值非实）。

(2) 的真乘积展开给
$$
 d_s=q^{-1}q^{1/p}\zeta_p^s(1+O(e^{-L/p})),\qquad
 d_\infty=p^{12}q^{p-1}(1+O(e^{-L})).
$$
$q^{1/p}=e^{2\pi i\tau/p}$ 的选择固定，误差绝对一致。两个非实色各自包含 $m$ 条非乘法线；其首项只差一个 $p$ 次根。实色包含 $m-1$ 条非乘法线。于是
$$
 |(W_+/W_-)^p-1|\ll p^2 e^{-L/p},\qquad
 \log |W_0|=24\log p-\frac{2(p^2-1)}pL+O(p e^{-L/p}).             \tag{4}
$$
特别，$W_0$ 非挠。取实嵌入 $>1$ 的基本单位 $\epsilon$，则 $W_0=\pm\epsilon^n$，$n\ne0$，$|n|R_F\ll pL$。复比 $\beta=\epsilon'/\overline{\epsilon'}$ 模为一，$h(\beta)\le2R_F/3$，次数至多六。若它为根单位，$\epsilon$ 某正幂有两共轭相同，只能为有理数（三次域无真中间域）；有理代数单位只能为 $\pm1$，矛盾。故 (4) 中左端是非零的 $|\beta^{pn}-1|$。

对 $\log\beta,\log(-1)$ 取主值，并选 $|k|\ll p|n|$ 令 $pn\log\beta-2k\log(-1)$ 距零最近。Baker–Wüstholz 的两对数界给
$$
 -\log|\beta^{pn}-1|\ll(1+R_F)\log(2+p|n|).
$$
次数、对数虚部和场中根单位均由绝对常数控制。[Baker–Wüstholz, Logarithmic forms and group varieties](https://doi.org/10.1515/crll.1993.442.19)。调节子有绝对有效正下界：若 $R_F\le1$，所有 $\epsilon$ 的全部共轭有界，只需有限枚举三次首一整式。因而 $|n|\ll pL/(1+R_F)$。将两侧 (4) 合并，置 $t=L/[p(1+R_F)]$，得 $t\ll\log(2p)+\log(2+p^3t)$，从而 $t\ll\log(2p)$。以 $h(J)=L+O(1)$ 完成 (1)。

(1) 作用于原旋转三次域，任意 $K$ 均可使用。对全部变化的 $F$ 尚无与 $R_F\gg p/\log p$ 矛盾的调节子上界。

## 3. 与变化原二次域的周期界配合

令 $D=|\operatorname{disc}K|$。由 [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)，当 $D\le p^2$ 且 $p$ 充分大时，上界 (1) 强迫
$$
  1+R_F\gg\frac{p\sqrt D}{h_K^2\log(2p)}
      \gg\frac{p}{\sqrt D\,\log^2(2D)\log(2p)}.
$$
在九个 $h_K=1$ 域取统一常数，就得开头的 $1+R_F\gg p/\log(2p)$。在整个论证中，$F$ 一直是同一原 $p$ 旋转的真三次子域；它不同于 R2061 的二挠/旋转匹配字段，不能任意换成一个调节子较小的辅助三次域。有限位公式对非整 $J$ 继续成立，但不能在那里把 $W_i$ 称为普通单位后沿用秩一单位群。

## 来源与根审

冻结来源 [原 p 线的微分判别式](../notes/2026-12-07-discriminant-ratios-of-original-p-lines-and-the-rotation-cubic-regulator.md)，9e0b83be3d5075e9cd171a4bcca9bb6871a23734。root 逐式核查 $\omega_\ell=\omega_\ell^{\min}/c_\ell$ 的十二次缩放、全部 $p+1$ 线的乘积恰为 $p^{12}$，以及先在绝对 $e\le6$ 域用全部线性 $\mathbf F_{p^2}^\times$ 延拓、再到完整核线定义域的顺序。

[Raynaud 1974，Corollaire 3.3.6，印刷页268](https://www.numdam.org/item/10.24033/bsmf.1779.pdf#page=29)已亲读：$e<p-1$ 时任意泛纤维有限 $p$ 群映射唯一延拓且核/余核平坦。用它将互逆标量同时延拓后，实际核闭包的余切长度相等；不假定整个核线定义域低分歧，也不假定原 $p$ 三商惯性满。这正给 $v_p(d_\ell)=12/(p+1)$，其余有限素包括二、三均由好模型与 prime-to-residue isogeny 支付。

两个非实色的首项及同一个 $p$ 次根相位、实色 $\log|W_0|$、$\beta$ 不是根单位和 $|n|R_F\ll pL$ 也已独算。两对数输入沿 R2061 已核的 Baker–Wüstholz 作者来源：[Wüstholz，§5](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5)。保留指数与调节子的乘积使最后没有额外 $\log R_F$；这并不供应变化 $F$ 的统一调节子上界。未运行原素数探针，全部剩余输入继续处理。
