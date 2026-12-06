# 全部二、三角的原六层中心根号表

本稿给前两稿的变动立方类分支一个无需剔除 $2,3$ 的正号筛。原 $K=\mathbf Q(\sqrt{-3})$，$p\equiv11\bmod12$，$p>37$，$J=a u^3$（$a>0$ 无立方整数，$u\in\mathbf Q^\times$），既约正分母为平方。第一种范围是 $p\nmid a$，置 $b=a$。第二种范围是 $p\mid a$ 且 $p\equiv-1\bmod9$，置 $b=a/p^{v_p a}$。不限制 $v_2(b),v_3(b)$。令
$$ R=\prod_{\ell\mid b,\ \ell\ge5}\ell . $$
以下给只用原 $J$ 的有限符号 $\mathcal W$。若 $\mathcal W=+1,\ R\le p^{1-\varepsilon}$，则当 $p$ 充分大（只依固定 $\varepsilon>0$）时，不存在这种原曲线。$\mathcal W=-1$ 的判值是该真实中央值负号，本稿不使用它做排除。

## 原二惯性的四种真实可能

$J$ 在 $2,3,p$ 整（R2/R15 的分母素 $q\equiv\pm1\bmod p$）。$\delta=\chi_{J-1728}|_K$，$\lambda$ 为本原旋转，$N=p+1,M=N/3$。R294 的惯性表在所列两种范围都给 $I_p=C_N$。如[变立方稿](2026-12-07-varying-cubic-twists-in-the-same-original-supersingular-discs.md)的逐个有限素论证，$\delta\lambda^3=\chi_d|_K\cdot\chi$，$\chi$ 为 $M$ 阶原始仅在 $p$ 分歧环类号，$d\in\{1,-1,2,-2\}$。对奇势好素 $\ell$（含 $3$），在 $G_K$ 上原有限投射惯性循环，其阶二提升的四阶自同构在二挠上恰换位，其余项在立方并乘 $\delta$ 后为一。这一步不假 $3\nmid a$。平方分母的奇势乘法素给平凡惯性及未歧 $\delta$。只剩的二角色平方处处未歧，$h_K=1$，其双二次下降用 $K$ 自身判别式号清除 $3$，得到这四种 $d$。

若 $3\mid v_2J$，所有二进单位为立方，取 $t_2^3=J$。前立方稿 §1 的实际三标记筛给 $t_2\equiv0$ 或 $20\bmod32$，前者 $d=1$、后者 $d=-1$。若 $3\nmid v_2 J$，则 $v_2 J>0$，二处潜好曲线。任意好化扩张的分歧指数 $e$ 满足 $12\mid e v_2(\Delta_{\min})$；$v_2(\Delta_{\min})=3v_2(c_4)-v_2J$ 不被三整除，故 $3\mid e$。由 Néron–Ogg–Shafarevich，严未歧基上的最小好化域由真 $p$-进 Tate 模的有限惯性作用切出；故其群阶含三。这个有限群作用在势好特殊纤维上，其在 $E[p]$ 的表示忠实（$p>37$，$1+pM_2(\mathbf Z_p)$ 无 $p'$-挠；该有限群阶整除 $24$）。射影化只除中心 $\{\pm1\}$：自同构行列式一，若在模 $p$ 上标量其值只能 $\pm1$，由相同的约化忠实性即得。$K_2/\mathbf Q_2$ 未歧，射影惯性同时属于原循环 Cartan 及特征二超奇自同构除中心 $A_4$。其阶因而恰三，$\lambda^3$ 在惯性上平凡。所以此时 $\eta$ 在惯性上就是 $\delta$。令 $h=v_2(J-1728)$，$v=2^{-h}(J-1728)$ 为奇二进单位，则
$$ d=2^{h\bmod2}\begin{cases}1,&v\equiv1\bmod4,\\-1,&v\equiv3\bmod4.\end{cases} $$
理由是其与 $J-1728$ 相除为平方或未歧平方类 $5$。在 $K_2$ 上 $5$ 已为平方；四个允许的 $d$ 在惯性上仍逐个不同（有理 $-1$ 在未歧二次域依然分歧；奇赋值单位类不可能是未歧类）。这一分支未经有理二进立方标记。

## 直接收用局部根号

取整数 $\alpha=d^3 b^4$。$E_\alpha:y^2=x^3+\alpha$ 与 $E_{b^{-2}}$ 的 $d$ 二扭有理同构；比为 $b^6$。定义
$$ \mathcal W=-w_2(\alpha)\,w_3(-\alpha)\prod_{\ell\mid R}(-3/\ell).       \tag{1} $$
这里 $w_q(x)$ 是椭圆曲线 $Y^2=X^3+x$ 的局部根号。它仅是普通整数同余的函数。令 $h=v_q(x)\bmod6,\ x_q=x/q^{v_q(x)}$。下列条件给 $-1$，其他均给 $+1$：

| 函数 | 取负的条件 |
|---|---|
| $w_2(x)$ | $h=0,2$，或者 $x_2=3\bmod4$ |
| $w_3(x)$ | $h=1,2$ 且 $x_3=1\bmod3$，或 $h=4,5$ 且 $x_3=2\bmod3$，或 $h=0$ 且 $x_3=5,7\bmod9$，或 $h=3$ 且 $x_3=2,4\bmod9$ |

两表来自 Várilly-Alvarado，*Density of rational points on isotrivial rational elliptic surfaces*, Algebra Number Theory **5** (2011), Lemma 4.1；同文 Proposition 4.3 给 $\ell\ge5$ 的势好公式。[作者原文，pp. 668–670](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11)。

实际母模形式是 $\mathrm{AI}(\psi_{b,d}\xi)$。$p\nmid a$ 时 $\xi=\chi^{\pm r},\ r=1,3,9$。$p\mid a,\ p\equiv-1\bmod9$ 时，依[深立方标架稿](2026-12-07-the-deep-ramified-cubic-frame-and-two-true-rotation-orders.md)，$\xi=\varkappa_p^{v_pa}\chi^{\pm r}$，$r=1,3$，$\varkappa_p$ 是真三阶 $p$-only 环类号。不论哪种，$\xi$ 在 $p$ 上导子恰一，$\xi_p(\sqrt{-3})=-1$。$p$ 处的Gauss计算使相对于球面母式的新局部号为 $+1$。无穷位给 $-1$。在 $\ell\mid R$，$v_\ell(\alpha)=4v_\ell(b)\equiv2,4\bmod6$，好化指数三，局部号为 $(-3/\ell)$；$\xi$ 的未歧修正不变（球面外的CM导子在每个这样的 $\ell$ 生成有理理想 $(\ell)$，而 $\xi$ 对有理 idèle 平凡）。$2$ 惰，未歧 $\xi_2$ 在有理统一化元 $2$ 取一，故 $\xi_2=1$。在 $3$，写 $s=\sqrt{-3}$。由全局主元 $s$、$\xi_p(s)=-1$ 得 $\xi_3(s)=-1$，其余素位皆为单位且未歧。$K_3/\mathbf Q_3$ 分歧且 $N(s)=3$，这一未歧二次号恰等于 $\mathbf Q_3(\sqrt{-1})$ 的未歧二次号经范数拉回。故 $\mathrm{AI}(\psi_{b,d}\xi)_3$ 正是 $E_\alpha$ 在 $3$ 的 $-1$ 二扭，局部根号要算 $w_3(-\alpha)$。各项合并就是 (1)。

例如在 $(a,6p)=1$ 时写 $s_R=\prod_{\ell\mid R}(-3/\ell)$。$a\equiv\pm1\bmod9$ 时两个 $d$ 的符号均是 $s_R$。$a\equiv\pm2\bmod9$ 时 $d=1,-1$ 依次给 $s_R,-s_R$；$a\equiv\pm4\bmod9$ 时依次给 $-s_R,s_R$。这后四种是较前稿缺少的固定正号窗口。上式还包括 $2\mid a$ 与 $3\mid a$，只在 (1) 取正时使用。

## 同一份均值对全部固定局部型一致

$\psi_{b,d}$ 的 $2,3$ 局部型只有有限多种，因为 $b\bmod(\mathbf Q_q^\times)^3$ 与 $d$ 的选择有限。母式实际水平为 $C_{2,3}R^2$，其中有限集合中的 $C_{2,3}$ 与 $p,R$ 无关。对两边的**每个**精确环类阶 $M/g,\ g\mid9$ 所需的原始系数轨，$p$ 阶导子一给热核长度 $\asymp pR$，其中有限的 $2,3$ 常数可统一。$3$ 必为 $E_\alpha$ 的加性势好位：任意判别式 $v_3\Delta\equiv3+2v_3\alpha\bmod12$ 为奇数；其 $\mathrm{AI}$ 导子指数至少二，故 $\psi_{b,d}$ 的 $s$ 导子指数至少一。$2$ 则可能是好位。在这一情形 $(2)$ 为有理惰素理想，所有含它的幂只进入原射线的有理标量 $n$，不产生新的可见射线。主项与前稿只差是否剔除 $n$ 的偶数项：剔除时固定常数为 $\pi/\sqrt3$，保留时为 $2\pi/(3\sqrt3)$，均乘原有 $\prod_{\ell\mid pR}(1-\chi_{-3}(\ell)/\ell)$。误差、权模一及全部本原轨的相同界继续成立。当 (1) 为正，全部需要的精确旋转分量消失。$p\nmid a$ 收用 R2027 同一真 $3,9,27$ 图，$p\mid a$ 的指定进程收用两阶延拓和三个不同真标记；两种都排原点。未以算术根号负的真实中央零推导非零。


## 4. 全部原素数，以及 $p$ 在 $a$ 中的叠加分歧

现在去掉 $p\equiv11\bmod12$ 与 $p\mid a$ 时的 $p\equiv-1\bmod9$：仍固定原 $K=\mathbf Q(\sqrt{-3})$、平方分母、$p$ 充分大。始终取
$$ R=\prod_{\ell\mid a,\ \ell\ge5,\ \ell\ne p}\ell,\qquad
       \alpha=d^3 a^4 . $$
在 (1) 中用这个完整 $\alpha$ 求二、三局部根号。对 $R\le p^{1-\varepsilon}$，凡 (1) 为正即排，允许 $v_pa=0,1,2$。原 $K$ 的 Frobenius 作用反演阶大于二的 $p$ 惯性（R294 的 $\omega_2^{B_\delta}$），故 $p$ 在 $K$ 惰，等价于 $p\equiv2\bmod3$；所以此扩充还加入所有 $p\equiv5\bmod12$。当 $v_p a=0$，原满惯性在 $p\equiv5\bmod12$ 时与前文相同，R294 还排去 $1728$ 剩余纤维，故 $\delta_p$ 未歧。即使 $M$ 仅有一个二因子，$\chi_p$ 的本原性也已付。$A_0$ 仍超奇，六层输运仍有 $e=-1$，R2027 的三个固定槽的证明逐字同用；其代数几何及固定结果式只需 $p\equiv2\bmod3$、相应原阶的全部消失。以下处理 $p\mid a$。

令 $a=p^i b,\ i=1,2$。R294 给 $v_pJ\ge3+i$。一个本原旋转 $\lambda$ 限 $p$ 惯性之像为 $C_N$ 或 $C_N^3$；后一情形只在 $3\nmid M$。故 $\lambda_p^3$ 在单位上在两种情形均有阶 $M$。这里 $\delta_p$ 未歧，因为 $p\mid J$ 且 $p>3$。故原 $\delta\lambda^3=\chi_d|_K\cdot\chi$ 中 $\chi$ 仍为满阶 $M$ 的仅在 $p$ 分歧环类字符。实际正负因子为 $\mathrm{AI}(\psi_{a,d}\chi^{\pm1})$。在 $p$，$\psi_{a,d}$ 是良好 $\psi_{b,d}$ 乘 $\varkappa_p^i$，$\varkappa_p$ 为 $K(\sqrt[3]p)$ 的三次角（可取对偶）；在 $p\not\equiv-1\bmod9$ 时它也在 $3$ 分歧，此处没有将之当 $p$-only 角色。作为 $\psi_{a,d}$ 的固定因子，它取值于 $K$，在全部 $\chi$ 的固定 $K$ 系数共轭轨上不变。新 $p$ 惯性角为 $\varkappa_p^i\chi^{\pm1}$，其中一个有界阶三、另一个有阶 $M$，故当 $M>3$ 时导子仍恰一；三次角在有理 $p$-元及迹零线 $s\mathbf F_p^\times$ 都为一。该 $p$ 因子根号仍为 $-\chi(s)=+1$。$3$ 处现在正是含 $\varkappa_p^i$ 的**完整母式** $E_\alpha$ 的未歧二扭，所以 (1) 的 $w_3(-\alpha)$ 无须假 $p$ 为三进立方。其他处仍按完整 $\alpha$ 评价，且乘积剔除 $p$。真实水平在 $p$ 的指数是二；因此热核仍长 $pR$。在可见 primary 射线中 $\varkappa_p^i$ 作为绝对值一的固定相位存在，主单位射线的有理标量之范数为平方，三次反圆分母角有理标量值一。完全相同的整个精确 $M$ 原始轨均值及临界值共轭给 $A_{J,p}$ 所有阶 $M$ 的旋转部分为零。

**原全部 $p+1$ 条线的统一首标。** 在真细邻点局部环
$$ \xi=X-Y^p,\quad\upsilon=X^p-Y,\quad \xi\upsilon=-p u(X,Y) $$
取源至靶的真通用 $p$-同源 $\phi$ 与对偶，分别以两侧光滑不变微分作基，微分因子为 $c_\phi,c_{\hat\phi}$，相乘为 $p$。环为正则局部整环，$\xi,\upsilon$ 是两素因子；$\upsilon=0$ 普通泛点上是 Frobenius，$\xi=0$ 泛点上是可分的 Verschiebung。故 $c_\phi$ 正是 $\upsilon$ 乘一个二元局部单位，没有其他因子。在 $X=px$、$Y_L=\pi V_L$ 的特化有
$$             \overline{c_{\phi_L}/\pi}=c\,\alpha_L,\quad c\ne0, $$
$c$ 只依固定剩余标记。对同一好源模型选整原点局参 $t'$ 及靶整局参。$\phi_L$ 的特殊纤维是同一个纯不可分度 $p$ 同源，形式幂级数首非零次为 $p$，故 Weierstrass 分解给
$$ c_{\phi_L}=u_L(0)\prod_{P\in L\setminus0}(-t'(P)) $$
（两个局参一次微分基变换乘入单位），$\overline{u_L(0)}$ 是公共特纤同源的 $T^p$ 首系数，与 $L$ 无关。取 $\varpi^{p-1}=\pi$。R294 (294.26)–(294.33) 给每个非零点 $v_p(t'(P))=1/(p^2-1)$；形式加法与差说明 $P\mapsto w(P)=\overline{t'(P)/\varpi}$ 为 $\mathbf F_p$ 线性单射，像是一条 $\mathbf F_{p^2}$ 线（非标量惯性作用的稳定域即 $\mathbf F_{p^2}$）。于是
$$             \alpha_L=c'\,w(P)^{p-1}\qquad (0\ne P\in L),\quad c'\ne0. $$
原 $C_N$ 在 $E[p]$ 上由乘法标量实现：它的线性原像中央化原惯性中的非 $\mathbf F_p$ 标量，后者的中央化代数恰 $\mathbf F_{p^2}$。因此在上式标号上**全局** $C_N$ 以忠实乘法作用，即使 $I_p$ 在 $C_N$ 内严格指数三，三条局部轨的相对常数亦已由同一 $w(P)$ 确定。固定源标记将 $A_{J,p}$ 解扭到 $A_0$ 是同一个映射，先取原 $A_{J,p}(H)$ 中角色投影、再以任一源标记解扭，不要求该标记自身在 $H$ 中。因此 $\alpha_L^{-3}$ 对全部原点取和就是已消的某个**全局**精确阶 $M$ 的投影，不需假其每一种从 $C_N^3$ 的延拓都已消。此首标亦适用于下述偶槽。

$W$ 可取足够大的未歧环包含所选剩余标记；$t_6^3=J$ 的三个根可在一至多三次的全歧域中取，$v_p(t_6/p)\ge i/3>0$。由 $A_0$ 的有效标记 étale 上提（$t_6=0$、$2s_0\ne0$），三根给同一闭盘上三个不同输入。前述全体线的同字符恒等使每一个输入都是真第三 Fourier 函数的零点。其模 $\pi$ 二次首项单位，不论系数扩域最多两个几何零点，矛盾。