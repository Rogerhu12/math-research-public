# R1708　原权二同余深度的整 Lubin–Tate 读数、第二个 Hurwitz 零槽及绝对上界

取 R1705 同一 $K=\mathbf Q(\sqrt{-3})$、$p\equiv11\bmod12$、$p>37$，保留固定权四的有限 Weston 例外。$v\mid p$，$e=p^2-1$，$m=(p-1)/2$，$M=(p-1)m$，$s=(p+1)/2$，$h=p^2-2p+3$，$j_*=h-2=(p-1)^2$，$W$ 是含 $\mathcal O_{K_v}$ 的原未分歧系数环。用 R1269 的权二 $\eta=\mathscr B(g,g)$ 和 $t=v_p(\eta)$；本篇取 $t\ge1$。沿 R1698 原 $E_\circ:y^2=x^3+1,\ \omega_E=dx/(2y)$，严格 Honda 同构 $\phi$，$U^e=p$，$P=\phi(U)$。$[\gamma]$ 在点上指 $\mathcal O_{K_v}$ 对形式群的作用，在 $p$ 阶点上只需其剩余。定义
$$
 A_p=\sum_{\gamma\in\mu_e}\gamma^{2(p-1)}x([\gamma]P),\qquad
 S_p=\frac{A_p}{eU^{j_*}}.
 \tag{1}
$$
下证 $S_p\in\mathcal O_{K_v}\setminus\{0\}$ 且 $t\le v_p(S_p)$。特别与 R1705 的 $[z^{p^2-3p}]\wp=0\bmod p$ 同时有 $[z^{(p-1)^2}]\wp=0\bmod p$。还有一个只依赖固定曲线的绝对常数 $C$ 使
$$
 t\le \frac{\varphi(s)}2\log_p(Cp^2\log(2p))-1+\frac1s.             \tag{2}
$$
$A_p$ 的特征零非零与 $S_p$ 的剩余值是两种不同的断言。本文不假 $\eta$ 在某一个特征零邻点处实现它的全同余深度。

## 1. 原 good-Hecke 格给模 $p^t$ 的权二真切向

用 $q=Q_{\mathcal H}$、$g=ae_{\rm pr}$、$w=w_{e_{\rm pr}}$ 表示 R1269.(1–4) 中的同一元素和原生成格（即取该文 $h=e_{\rm pr}$ 的前驱），$qg=0,\ qw=g-\eta e_{\rm pr}$，$\chi(a)=\eta$。局部于 $\bar\chi$。对任一偶元 $T$，$T-\chi(T)\in q^2\mathbb A_{\rm ev}$，奇元属 $q\mathbb A_{\rm ev}$。故在 $W_t=W/p^tW$ 上 $W_t g+W_t w$ 是实际稳定格；$q$ 把 $w$ 送 $g$、把 $g$ 送零。$g$ 本原且应用 $q$ 后可先读 $w$ 系数，这两基在 $W_t$ 上自由。作用给
$$
       T\longmapsto \chi(T)+\epsilon b(T),\qquad
       \epsilon^2=0,\quad b(q)=1,\quad b(\mathbb A_{\rm ev})=0 .    \tag{3}
$$
至少一个实际惰素好迹的一阶系数模 $p$ 非零，否则生成整 order 的全部好算子都没有一阶项，违背 $b(q)=1$。

用 R1705 §1 的 canonical 全组件权二 adelic 实现、$r_0$ 及 $\sqrt[3]4\in\mathbf Q_p$ 运输。实际各特征的好迹不乘高权的 $N^{m+1}$。在这有限平坦且泛纤维可分的完整局部因子，特征零各 Deligne 表示的迹给整连续二维伪表示：在所有好 Frobenius 迹属于原 order，连续性、稠密性与有限阶的闭性推广到整个群。各表示行列式均为圆分乘有限 nebentype；full $6p$ 的 tame 中心使其有限因子阶素于 $p$（经过 $6$、$p$ 单位群）。这些行列式模 $p$ 相同，故整地相同，等于 CM 特征的行列式。绝对不可约的共同剩余为 $\operatorname{Ind}_K^{\mathbf Q}\bar\Psi_m$，于是 Rouquier Th.5.1、Cor.5.2 给同一整迹的真表示，严格同构的选择不改下述类。其在 $\mathbf Q_p$ 也剩余绝对不可约：R1705 的惯性两特征 $\omega_0^{1+M},\omega_1^{1+M}$ 相异，由 Frobenius 互换。[Rouquier，§5](https://www.math.ucla.edu/~rouquier/papers/carcar.pdf)。

令 $\lambda_g=\Psi_m/\Psi_m^c$ 为这条权二真比值，未歧主理想的值是 $(\alpha/\alpha^c)[\operatorname{red}_p(\alpha/\alpha^c)]^2$。在 $K$ 将 (3) 所得变形写作 CM 表示的一阶 cocycle。在剩余两特征不同的元上选谱基；$K$ 上所有 trace 的一阶项为零（分裂 Frobenius 稠密于该陪集，偶 good 迹的一阶项零）。分别用 $j$ 和 $hj$ 的迹及分离元 $h$ 两根之差为单位，可把对角一阶项全消去。两非对角分量由复共轭互换。上右类是 $H^1(G_{K,S},W_t(\lambda_g))$ 的本原元，若其剩余为 coboundary，则两分量同时为 coboundary；指数二素于 $p$ 给全域变形平凡，和 (3) 的原惰素单位矛盾。这里 $S$ 只允许 $2,3,p,\infty$。R1689 §2 的 Weston 消失和 Shapiro 在剩余给 $H^2=0,\dim H^1=1,\ H^0=0$。逐层短正合列给 $H^2(W_n(\lambda_g))=0$、各 $H^1$ 归约满、每层长度增一。取相容本原元，Nakayama 给全 $H^1(W(\lambda_g))$ 自由秩一且模 $p^n$ 恰为有限层。$\lambda_g\bmod p^2$ 是 R1689 的同一高权**比值**，不改变权二基本表示的 Hodge 型。若 $t\ge2$，本原元至模 $p^2$ 与原 $c_{\rm phys}$ 只差一个共同单位，由原 $\ell_0$ 的整比值消去。$t=1$ 只使用其剩余和 (3)。

## 2. 整局部有限线

此处采用校正本 [Savitt，Props.3.2、6.21，Cors.4.7、4.12，Th.6.23(2)](https://math.jhu.edu/~savitt/papers/pdfs/cdt_corrected.pdf)。R1705 §2 已从权二物理良约化格及 $V_m$ 锁住每个泛纤维点的潜在 BT type
$\tau=\widetilde\omega_0^M\oplus\widetilde\omega_1^M$；$p+1\nmid M$，且剩余正好是 Th.6.23(2) 的第二种 $\omega_2^{1+M}\oplus\omega_2^{p(1+M)}$。按上节固定行列式（若需先作共同未歧扭以归一 Frobenius，扭不改变两角比），可作忠实未分歧扩标量。原局部表示的真整映射由 $R(2,\tau,\bar\rho)_W=W[[B]]$ 因子化：定义该 type 商的理想在每个泛纤维点为零，$\mathbb A$ 嵌入这些点的积。于是 (3) 在该环上给 $B\mapsto B_\chi+\epsilon b$。

采用 Savitt Prop.6.21 的通用强可除模，先沿满射 $B\mapsto B_\chi+\epsilon$ 到 $W[\epsilon]/(\epsilon^2)$；Cor.4.7 的系数基变和 Cor.4.12 的 $T_{\rm st,2}$ 基变给该特殊化的真格。遗忘 $\epsilon$ 后是同一 tame 域上带下降的秩四强可除模：模及 $\mathrm{Fil}^1$ 对系数理想的相交公式特别适用于每个 $p^n$，Frobenius 生成性与单值/下降随原基变保留。Savitt Def.4.1(8) 的晶体条件随遗忘 $\epsilon$ 保持，故倒 $p$ 后是同一 tame 域上的晶体表示，Hodge 权为两套 $\{0,1\}$。限制到 $K_v$，CM 基点分成两条特征；对秩四扩张先 pullback 后 pushout 得到上右的 de Rham 扩张。将切向乘任意 $\tilde b\in W$ 提升 (3) 的 $b$，即得 (3) 的局部上右类是某个**整** de Rham 类的模 $p^t$。单用环的平滑性还不足说明这个 Hodge 条件。

记 $L_f=H^1(K_v,W(\lambda_g))\cap H^1_f(K_v,\operatorname{Frac}(W)(\lambda_g))$。$\lambda_g$ 的标权为一正一负，有限 tame 扭使对偶 $(1)$ 的晶体不变量为零，故 Bloch–Kato 的 $H_g=H_f$、维一。局部 Euler 公式及残余两 $H^0$ 皆零给全 $H^1$ 自由秩二、合有限层归约；$L_f$ 饱和。该线的约化确杀 R1698 的 $U_s$：取任一整有限类，扭回原 CM 商特征，成为指定两 CM 角间的扩张；过同一 tame 域潜在晶体，Hodge 型 $\{0,1\}$，半单惯性 $\tau$（惯性有限，故特征零半单）。若变为剩余扩张，即可用 Diamond–Savitt Def.2.3、Th.4.7 及 R1705.(4–5) 的 $J=\{1\}$。由饱和、维一，此零化子恰为全剩余有限线。对原本原全局类 $c_\infty$ 遂有
$$        \mathrm{loc}_v c_\infty\in L_f+p^tH^1(K_v,W(\lambda_g)).       \tag{4}
$$
系数环的非平凡 Frobenius 嵌入 $\sigma$ 将 $\lambda_g$ 换为 $\lambda_g^\sigma=\lambda_g^{-1}$，得到 $L_f^\sigma$ 及同样的 (4)；它杀共轭浅轴 $\sigma U_s=\varepsilon_0 U^{3(p-1)}$。这是对**系数**的互换，算术的 $\mathfrak a=(2+\sqrt{-3})$ 始终固定。

## 3. 同一七平滑在局部的全层扭与一个本原商基准

为把 (4) 的整格读成一个有尺度的数，取 R1701 的 $\alpha=2+\sqrt{-3}$、$\mathfrak a=(\alpha)$、$a_7=(8+4\zeta)/(1-4\zeta)$，
$$D_n=K((p^n)),\qquad V(P_n)=\frac1{x(P_n)^3-a_7},\qquad
 u_n=\delta_\alpha V(P_n).$$
Robert 的逐层范数给 $N_{D_{n+1}/D_n}u_{n+1}=u_n$；固定非实平滑在 R1701.(1) 是单位，$u_1$ 的原反向角色投影本原。这些与 $p^2$ 层所用完全一致。$\vartheta=\omega_{\rm cyc}/\lambda_g$ 的模 $p^n$ 特征经过 $\Delta_n=\mathrm{Gal}(D_n/K)$：主理想正比值式消去 $3$ 角色，在 $\alpha_0\equiv1\bmod p^n$ 上为一，亦与六个单位相容。参考 R1701.(4)，对所有 $n$ 取
$$
 c_n=|\Delta_1|^{-1}\operatorname{cor}_{D_n/K}
              \bigl(\operatorname{Kum}(u_n)\otimes e_n\bigr),
 \qquad e_n\text{ 是 }W_n(\vartheta^{-1})\text{ 的相容基}.          \tag{5}
$$
在 $D_n$ 上扭平凡；限制回原域的公式是 $|\Delta_1|^{-1}\sum_{\tau\in\Delta_n}\vartheta(\tau)^{-1}\tau u_n$ 的 Kummer，限制核由 tame 中心特征非平凡消去。相容性由投影公式、范数及基的归约给出。$n=1$ 本原，故 (5) 定义 §1 的 $c_\infty$，无野次数分母。以下将系数 $\sigma$ 施于 (5)；群元作用于 $u_n$ 的算术方向仍是原来的方向。

记 $T=T_p E_\circ$ 为按既定微分嵌入的秩一 $\mathcal O_{K_v}$-LT 模，$\ell$ 为其算术角色，$L_n=K_v(E_\circ[p^n])$。在 $v$，$\omega_{\rm cyc}=\ell\ell^\sigma$，并有
$$
   \vartheta^\sigma=\ell^2\delta,\qquad
   \delta=[\operatorname{red}\ell]^{-2(p-1)},\qquad
   \vartheta^\sigma(\gamma)=\gamma^h\quad(\gamma\in\mu_e).         \tag{6}
$$
在惯性这由原 CM 比值 $\lambda_g=(\ell/\ell^\sigma)[\operatorname{red}(\ell/\ell^\sigma)]^2$ 直接给出。LT 均匀元 $-p$ 的互反在 LT 塔平凡，圆分亦平凡；CM 比值的未歧部分在此元为一（$p$ 惰，理想 $(p)$ 在该比值取一，$-1$ 相对部分亦一）。故没有未歧标量。$2-2(p-1)\equiv h\bmod e$。$P_n$ 取相容的 $[-p]$ 塔基；射线用 $p$ 塔基时的逐层 $\pm$ 对 $V$ 无影响。满 $L_n$ 和原射线完备化相差同一 $\mu_6$，因为 $\mathcal O_K$ 类数一、$p$ 本位全分歧、局部 LT 满，而 $V$ 与 $\vartheta^\sigma$ 在 $\mu_6$ 不变。用满群写 (5) 每层重新以 $1/e$ 平均，六个相同代表抵掉 $|\Delta_1|=e/6$ 的区别。

用 $Z$ 表示严格 Honda 坐标，$\phi$ 将它送到物理形式群，$\partial_\omega$ 表示原不变微分对应导数。记
$$
 f_7=\frac1e\sum_{\gamma\in\mu_e}\gamma^{-h}
      \left[\frac{V(\phi(\gamma Z))}{V(\phi(Z))}\right].           \tag{7}
$$
中括号指乘法单位群的 $W$ 张量，和为加法记号。各比是整可逆形式幂级数：$V(\phi(Z))=Z^6$ 乘一个整单位。$\delta_\alpha$ 消去。各层实际比由 (5) 范数相容，因此这些幂级数就是该单位系统的 Coleman 级数。可直接验范数恒等：原分布律使两边相同（比值消去常数）；亦可用 Coleman 唯一性及在所有 $P_n$ 的评价，由有界整幂级数的 Weierstrass 分解得相同。平均中的分母项权和零，故 (7) 的第 $n$ 层正是原 $u_n$ 的 tame 投影。

局部基于 $\pi=-p$。取 (7) 所给的范数相容单位，作 Kummer、与 $T^{-2}$ 扭后投影到 $H^1(L_1,T^{-2}(1))$，正是 $\mathrm{res}_{L_1} c_\infty^\sigma$，以 $L_1$ 上平凡的 $\delta^{-1}$ 基作比较。具体在模 $p^n$ 由 $L_n$ 对 $L_1$ 作 transfer，先 tame 求和 $\gamma^{-h}/e$，再作 wild 和；在 $L_n$ 的 Kummer 基中，每个 wild $a$ 的搬运因子是 $\ell(a)^{-2}=\vartheta^\sigma(a)^{-1}$，正给 (5) 的局部 Mackey 式（本位唯一）。反过来该 tame 预投影的 $T^{-2}(1)$ 类在 tame 作用下按 $\delta$ 变换，再扭 $\delta^{-1}$ 即下降，因 $[L_1:K_v]=e$ 是单位而唯一。这里在每个有限层用 transfer 的定义比较，未从无限层限制后相等擅推基域相等。

另在 $\mathcal O_{K_v}[[Z]]^\times$ 中取
$$             f_0=\lim_{n\to\infty}\mathcal N^n(1+Z^h).
$$
$\mathcal N$ 是同一 LT 的 Coleman 范数。$[\pi]Z\equiv Z^{p^2}\bmod p$，其有限平坦范数约化为纯不可分扩张的 $p^2$ 次幂，故 $\mathcal N f\equiv f\bmod p$（此步系数域为 $\mathbf F_{p^2}$）。对 $g\in1+p^j\mathcal O_{K_v}[[Z]],j\ge1$，范数行列式的线性项是迹，纯不可分剩余迹为零，其余项为 $p^{2j}$ 倍，故 $\mathcal N g\equiv1\bmod p^{j+1}$。迭代收敛，$\mathcal Nf_0=f_0,\ f_0\equiv1+Z^h\bmod p$。对它作与 (7) 同一 tame 投影，即 $\frac1e\sum\gamma^{-h}[f_0(\gamma Z)]$，同样扭、投影、下降得 $b_{\rm ref}\in H^1(K_v,W(\lambda_g^\sigma))$。

此基准在 $H^1/L_f^\sigma$ 本原。在模 $p$ 层，Soulé 扭按上面的相容范数确为第一层单位的 Kummer。在 $L_1$，$p=U^e$、$h<e$，实际 $W$ 张量投影的最低项是 $\varepsilon_0 U^h$（先在 $\varepsilon_0$ 分量，另一分量的首项由共轭投影消去；第二嵌入可能有**更高**项，但本式配对只读 $\varepsilon_0$）。同 $\sigma U_s=\varepsilon_0 U^{3(p-1)}$ 在临界深度 $h+3(p-1)=p(p+1)$ 配对；R1701 §4 的 Steinberg 计算给 $-h/\sigma_0(d_p)^p$，其中 $d_p=\overline{(\zeta_p-1)/U^{p+1}}$。从 $K_v(U)$ 到 R1698 的实际角色子域的尺度还差 $\nu=3(p-1)$，亦为单位。本比较只用非零。由 §2 的一维有限线，此本原基准确生成自由商。选择同一基和嵌入后，Bloch–Kato 对偶指数的核为 $H_g=H_f$，其限制到 tame 域可交换（源限制、靶标量扩张，$e$ 素于 $p$）。故
$$
 v_p\!\left(\frac{\exp^*\,\mathrm{res}_{L_1}c_\infty^\sigma}
                 {\exp^*\,\mathrm{res}_{L_1}b_{\rm ref}}\right)\ge t .
 \tag{8}
$$
比取同一个一维 de Rham 分量。两者的标权和 tame 作用完全相同，因而这也是基域上一维商相对于本原基的标量；没有将对偶指数的自然像默认是整个整微分格。

## 4. 原 $p$ 点的二阶对数导数

[Tsuji，*Explicit reciprocity law for Lubin–Tate groups*，§2 和 Th.4.1，印 pp.5、7](https://swc-math.github.io/dls/DLSTsuji1.pdf#page=7) 给出上述 Coleman、Kummer、$\eta_{\rm LT}^{-k}\bar\eta_{\rm LT}^{\,j}$ 扭及有限层投影的 $\exp^*$。取 $k=2,j=0,n=1,H=K_v$，未歧系数自同构 $\sigma_H$ 为恒等。对每个整单位级数和其唯一范数相容通用提升，定理在 CM 纤维的读数是
$$        \pi^{-2}\,(\partial_\omega^2\log f)(P)\,\omega_E^{\otimes2}.
$$
$j=0$ 不取模空间基导数，原提升限制回同一个 Coleman 级数。文中的 $\eta_{\rm LT}$ 是相容 Tate 基，不是权二同余数 $\eta$。两套单位在同一 $P=\phi(U)$、同一 $\pi$ 和同一微分下求值，故可逐项延拓 $W$ 张量，$\pi^{-2}$ 及微分基在 (8) 严格相消。

严格 $Z$ 坐标有 $\partial_\omega Z=1+O(Z)$ 整，$\partial^2\log f_0$ 是整幂级数。模 $p$ 的最低项为 $h(h-1)Z^{h-2}$。tame 投影后链式法则给额外 $\gamma^2$，因此 $P$ 的该首项正是 $h(h-1)U^{h-2}$。$h\equiv3\bmod p$，二系数均单位。所有 $p$ 倍整系数项的赋值至少一，严格大于 $(h-2)/e$。故基准实际二阶读数的赋值恰 $(h-2)/e$。

R1701.(2),(9) 的同一复 sigma 商在所有特征零标记上满足
$$       \partial_\omega^2\log V(Q)=\alpha^2 x([\alpha]Q)-7x(Q).
$$
这是椭圆有理恒等式，在 $Q\notin E_\circ[\alpha]$、$Q\ne O$ 可求值。在 (7) 乘链导的 $\gamma^2$，去掉权和为零的第二项。$\gamma^{2-h}=\gamma^{2(p-1)}$；在 $p$ 阶点上 $[\alpha]$ 等于 $[\operatorname{red}_p\alpha]$ 的 Teich 作用。重新编号得
$$       (\partial_\omega^2\log f_7)(P)
       =\bigl(\alpha^2[\operatorname{red}_p\alpha]^{-2(p-1)}-7\bigr)A_p/e .
 \tag{9}
$$
括号模 $p$ 是 $\bar\vartheta^\sigma(\mathfrak a)-7$，由 R1701.(1) 是单位。这一精确算术、微分和本原商尺度合 (8) 给 $v_p(S_p)\ge t$。

具体地，$x(\phi(Z))=\sum_{j\ge-2}a_j Z^j$ 是整 Laurent 级数，首项 $Z^{-2}$。角色筛取 $j\equiv-2(p-1)\bmod e$ 的项，首个为 $j_*$；级数在 $U$ 收敛，且
$$        S_p=\sum_{b\ge0}a_{j_*+be}p^b.                           \tag{10}
$$
$S_p$ 属于 $\mathcal O_{K_v}$。按 R1698.(2) 的严格整同构，$\log_{F_{\rm Honda}}Z=Z+O(Z^{p^2})$；事实上它同 $\mu_e$ 线性作用交换，非线性项第一次可能在 $1+e=p^2$。所以 $x(\phi(Z))=\wp(\log_F Z)$ 与 $\wp(Z)$ 在次数 $<p^2-3$ 完全相同。$j_*<p^2-3$，(10) 给第二个 Hurwitz 系数消失。高深时 (10) 保留全部 $+be$ 真进位，不能逐个把后续 $a_j$ 判为零。

### 两个高 Hurwitz 槽的精确比例

还可判定这两个必要零槽是否独立。以下比例只保同一 $p$、固定 Weston 例外及原正 CM 嵌入，**无需** $p\mid\eta$。说明量词：§1 的 $H^2=0$、剩余全局 $H^1$ 一维来自固定权四，七平滑模 $p$ 本原与局部单位两轴本身均不使用 (3)。具体在一层 $D_1$ 上，Dirichlet 给非平凡 $\bar\vartheta$ 单位分量秩一，逐处赋值被 $p$ 整除的该分量 Kummer 类在 $S$ 外未歧；单位已充满全局一维 $H^1$，故 Kummer 理想序列给相应 $\bar\vartheta$ 类群分量为零。R1689 §3 的实际 Gras 平滑和 R1701.(1) 遂给七平滑的本原性。在另一角色，R1692 §§1–2 首层未歧类若非零则给固定权四 torsion 有限类，与其消失矛盾。故该类群分量也零。R1692.(9) 在一层的类域论说明五平滑 $v_\lambda$ 的模 $p$ 局部像本原（全单位平面维二、一维全局商）。非零的七类 $c=\bar c_\infty$ 在 $2,3$ 的未歧及其它有限条件与 R1692 §1 相同，于是它在 $p$ 不属固定权四的有限线；R1698 §1 给 $c(U_d)\ne0$。这些仅需一层。由五平滑的互反和其本原性得到 $\bar G_s\ne0$。权二 CM 基点本身存在，§2 中其饱和有限线的剩余 $\operatorname{Ann}(U_s)$ 仍由同一潜在 BT 类型分类给出，无须有非 CM 邻点。

置 $s_0=4p-2,\ G_l=[z^{4p-4}]\wp(z)$，$G_{\rm new}=[z^{j_*}]\wp(z)$、$G_s=[z^{3p-5}]\wp(z)$、$G_d=[z^{p^2-3p}]\wp(z)$。四者都是原有理微分的有理 $p$ 整系数，以下取剩余。令 $D=\sigma_0(d_p)^p$；$d_p^{p-1}=-1$ 给 $D^\sigma=-D$。按相同有序两轴，以 $\nu=3(p-1)$ 计一层 norm–inclusion，R1701.(9–10)、R1698.(8) 及 §3 基准分别为
$$
 \nu c(U_d)=-\frac{s_0(\bar\vartheta(\mathfrak a)-7)}{6D}\bar G_l,
 \quad c(U_s)=-6\,\frac{\bar G_d}{\bar G_s}c(U_d),\quad
 \nu\bar b_{\rm ref}(\sigma U_s)=-h/D .
$$
第一等式和 (1) 的七平滑单位因子也给 $\bar G_l\ne0$。固定 $\zeta_p$ 的 Kummer 基，所以系数 $\sigma$ 作用于 $D$、角色值及有序张量分量，不另共轭算术根单位。对任意 $t$ 先令 $r$ 为 (8) 中未取赋值的比值：§2–3 的一维商与所选本原基准使 $r$ 整，其剩余由 $\sigma U_s$ 上的读数严格给出。故
$$
 \bar r=\frac{c^\sigma(\sigma U_s)}{\bar b_{\rm ref}(\sigma U_s)}
       =\frac{s_0}{h}(\bar\vartheta^\sigma(\mathfrak a)-7)
                    \frac{\bar G_l\bar G_d}{\bar G_s}.
$$
由 (9–10) 及基准二阶首项，另一端为
$\bar r=(\bar\vartheta^\sigma(\mathfrak a)-7)\bar G_{\rm new}/(h(h-1))$。
消去单位，$s_0(h-1)=-4$ 于剩余域，得到
$$
            \boxed{\ \bar G_s\bar G_{\rm new}=-4\bar G_l\bar G_d\ }. \tag{10a}
$$
因此两个高槽同时为零或同时为单位。额外的整约束在 (8–10) 的全 $p^t$ 尺度；首层 (10a) 明确辨认了同一局部泛函，并未给出第二个独立的非消输入。

## 5. 陪集和的特征零非零与深度上界

$\chi(a)=[\operatorname{red}_p a]^{2(p-1)}$ 作为 $(\mathcal O_K/p)^\times$ 上的特征恰阶 $s$；此节 $\chi$ 指这个有限特征。$3\mid s$，所以 $K\subset K_s=\mathbf Q(\mu_s)$。在 $K_s$ 上 Galois 通勤于 $E_\circ$ 的 CM，任一元将 $P$ 送 $[\delta]P$；(1) 的和乘 $\chi(\delta)^{-1}$，从而 $A_p^s\in K_s$。它在 $q\ne p$ 整：若某个 $x$ 的赋值负，点属该整 Weierstrass 模型在 $O$ 的形式子群，$[p]$ 在此可逆，不可能有非零 $p$ 挠；同理适于 $2,3$。在 $p$ 的每个共轭，每个非零 $p$ 点形式参数赋值 $1/e$，所以 $v_p(A_p^s)\ge-2s/e=-1/(p-1)>-1$。$K_s$ 在 $p$ 未歧，故整；在原选定的素位另有
$$       v_p(A_p^s)=s\,v_p(S_p)+\frac{s j_*}{e}
                    =s\,v_p(S_p)+s-1 .                              \tag{11}
$$

固定一个复嵌入与 $E_\circ(\mathbf C)=\mathbf C/(\Omega\mathcal O_K)$；$\Omega$ 随 $\omega_E$ 固定。$P$ 在此对应 $\Omega u/p$，其中 $u\not\equiv0\bmod p$。复数 $\chi$ 在六个单位 $\epsilon$ 上恰等 $\epsilon^2$，因此
$\mu((\beta))=\chi(\beta)\bar\beta/\beta$ 给素于 $p$ 的理想定义良好的 unitary Hecke 特征。取实 $x>1$，有
$$ \sum_{\beta\ne0,\ p\nmid\beta}\chi(\beta)\beta^{-2}|N\beta|^{1-x}
          =6L(\mu,x).$$
按 $\mathcal O_K/p$ 的有限陪集分组，在每组格和减去同一个远处基项；这些基项因 $\sum\chi=0$ 全消。每个平移差在 $1\le x\le 3/2$ 由 $O_p(|\beta|^{-3})$ 控制，允许 $x\downarrow1$。按 $\wp$ 的收敛减项定义及 $a\mapsto au$ 换元，得到
$$           A_p=6(p/\Omega)^2\chi(u)^{-1} L(\mu,1).               \tag{12}
$$
取与既定 $K\hookrightarrow\mathbf C$ 相容的根单位嵌入，故 $\chi(\epsilon)=\epsilon^2$ 如上；证明代数数非零只需这一个嵌入。

为免对边界上的非零另加假设，$\mu,\mu^2$ 在各非零剩余陪集上的角因子分别为 $e^{-2i\theta},e^{-4i\theta}$，整圆盘积分为零。逐格平行四边形作和积比较，边界有 $O_p(\sqrt X+1)$ 格，内部除原点附近的梯度为 $O(1/r)$，在半径 $\sqrt X$ 的盘上误差合为 $O_p(\sqrt X+1)$。因此这两种理想系数的偏和为 $O_p(\sqrt X+1)$，Abel 分部得其 $L$ 在 $\Re x>1/2$ 全纯。对实 $x>1$，逐素冪用 $3+4\cos u+\cos2u\ge0$ 给 $\zeta_K(x)^3|L(\mu,x)|^4|L(\mu^2,x)|\ge1$。缺去的 $p$ Euler 因子只留 $\zeta_K$ 的正项。$\zeta_K(x)=O((x-1)^{-1})$ 由同一格子计数立得。若 $L(\mu,1)=0$ 则该乘积趋零，矛盾。于是 $A_p\ne0$。

在所有复嵌入均有 $|A_p|\le Cp^2\log(2p)$，因为各系数模一，而 $|\wp(z)|\ll 1+\operatorname{dist}(z,\Omega\mathcal O_K)^{-2}$。全部 $p$ 挠格点在距离介于 $j|\Omega|/p,(j+1)|\Omega|/p$ 的环带至多 $O(j+1)$ 个；最短非零距离是固定常数乘 $1/p$，求和即得上述界，固定 $C$ 可以放大。不需其余复嵌入也给同一无穷型特征。由于 $p\equiv-1\bmod s$，在 $K_s$ 的剩余次数为二。非零代数整数 $A_p^s$ 的绝对范数同时满足
$$ p^{2(st+s-1)}\le |N_{K_s/\mathbf Q}(A_p^s)|
                   \le (Cp^2\log(2p))^{s\varphi(s)} .               \tag{13}
$$
这给 (2)，仅原选定一处用同余下界。

原 R1699、R1701、R1705 的分离支上，完整 $\mathfrak L(-D_-,D_+)$ 在野层实际除 $p$、取范数后仍需证明其指定 $u_d\ne0$；两导皆零时保留两条原行。本文的整同余深度及两个零槽给必要条件；(10a) 说明两个剩余零槽等价，尚未排除这一零支，也未判定全部原仿射组合是否相容。全文纸证。


## 独立核验

global全文独审，O2独审§§3–5；新增(10a)由两者分别按R1698/1701原轴、原ζ和系数σ逐相位复核。root全文终核，回读R1269 §§1–4，亲读Rouquier Th.5.1/Cor.5.2、Savitt修正本Def.4.1尤其(2)/(8)、Cors.4.7/4.12、Prop.6.21和Th.6.23(2)及通用族说明、Tsuji §§2、4的原公式。根审另核范数迭代的整收缩、实际Soulé/transfer同向、特征零角L(1)非消与A_p^s的所有素处整性、剩余次数二及范数指数。两个高槽关系不先假p|η；整深度界则使用实际模p^t切向，不给一个邻点擅定该深度。没有将exp*自然整像认作整微分格，或从A_p≠0推出其模p单位。
