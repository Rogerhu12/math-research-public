# R1772　六角坏素、实际射线范数的两个高槽及同一类群的单辅助素检测

令 $K=\mathbf Q(\sqrt{-3})$，$A_D:y^2=x^3+D$，$D$ 按 R1769 取有符号无立方整数，$R=\operatorname{rad}|D|$。本篇取 $p>37,\ p\equiv2\bmod3,\ r=v_p(D)\in\{1,2\}$。记 $L=K(A_D[p])=\mathbf Q(A_D[p])$，$M$ 为原射影域，$C=\operatorname{Gal}(L/K)\subset k^\times$，$k=\mathbf F_{p^2}$，$e=p^2-1$。令 $\gamma_D$ 是原 $A_D[p]$ 的切向 CM 角色，$\chi$ 是 $C$ 上由 $[\gamma_D]^2,[\gamma_D]^{2p}$ 给出的 $\mathbf Z_p$ 共轭角色对。若 $p\nmid g_D$（仍为 R1769 同一有理整数），则
$$
 \mathrm{Cl}(L)[p^\infty]^\chi=0,\qquad
 \operatorname{Hom}_{\mathrm{Gal}(M/\mathbf Q)}
 (\mathrm{Cl}(M)/p,\mathrm{ad}^0 A_D[p])=0.                      \tag{1772.1}
$$
原 $V=W^\vee(1)$ 的全局单位分量在全部 $p$ 位的 Kummer 局部化单射。对任意给定的 $F[p]\simeq A_D[p]$，相容整标记的最高层恰为
$$ \min\biggl\{\min_{v_qj(F)<0}v_p(-v_qj(F)),\
                         \lfloor v_p(j(F))/3\rfloor\biggr\}.      \tag{1772.2}$$
空集和 $v_p(0)$ 均取无穷。合并 R1769，若以好素处原结论失败、坏素处 (1)、单位注入或 (2) 失败为例外，则**全部好坏惰素例外之积**整除同一个 $g_D$，保留 $D_1^{4/3}D_2^{5/3}\log(2R)$ 上界。坏素处 $\lfloor v_pj(F)/3\rfloor$ 可以有限；这里不把整数 $j$ 非 CM 候选本身当作坏素失败。

## 1　完整射线与实际局部指数

写 $\mathfrak f_D=(pf)$，其中 $(f,p)=1$，见 R1769.(2)：$p$ 处为非平凡驯六次或三次扭，有限导子指数一。允许 $(f)=\mathcal O_K$。以 $A_1$ 为辅助好曲线，选 $\Omega\mathcal O_K$ 为其短式周期格，$t^6=D$，以 $\Omega/t$ 为原 $A_D$ 周期。置 $h=re/6$。若 $\varpi$ 是 $A_1$ 的任一非零 $p$ 点在整 Teich 参数下之值，则 $v_p(\varpi)=1/e$，且 $t/\varpi^h$ 为单位。惯性对剩余域恒等，所以
$$       \overline{\sigma(t)/t}=\bar\gamma_1(\sigma)^h
                    \qquad (\sigma\in I_{K_p}).                   \tag{1772.3}$$
六次根单位的约化单射。故原 $\gamma_D=\bar\gamma_1^{\,1-h}$ 于惯性；像指标为 $\gcd(1-h,e)\le 3$。证明：$h=r(e/6)$，$e/6$ 偶，$r\le2$，$1-h$ 为奇且与 $e/6$ 互素，故公因子至多三。$C$ 本身介于此像与 $k^\times$ 间，可能有若干 $p$ 位。

取 $K(\mathfrak m)$ 为 $\mathfrak m=(pf)$ 的全部射线域，$U_f=(\mathcal O/(f))^\times$（$(f)=1$ 时为单元群）。按类数一及 $\mu_6$ 在模 $p$ 注入，射线群为 $(k^\times\times U_f)/\mu_6$，作用取算术 Artin。对任一与 $pf$ 互素的主元 $a$，$\psi_D((a))/a$ 为在 $(pf)$ 上的 $\mu_6$ 值有限特征；以 $y=a\bmod p,\ v=a\bmod f$ 表之。其 $p$ 坐标是 $[y]^{-h}$，因为用一惯性提升时好曲线的剩余主元作用为 $y$，扭的逆因子由 (3) 给出。更字面地，可先在加入 $A_1$ 的非 $p$ 导子后取另端主元为一的代表，再投回 Mod $pf$，于是两边 Artin/乘点方向相同。记另端有限因子为 $\epsilon(v)\in\mu_6$，则 $L\subset K(\mathfrak m)$，其商映射为
$$
        \rho(y,v)=y^{1-h}\epsilon(v)\ \in C.                       \tag{1772.4}
$$
$\epsilon(u)u^{1-h}=1$ 对对角全局单位 $u\in\mu_6$ 成立。无须假设 $1-h$ 在 $k^\times$ 上可逆。

取 $S_0=[p^{-1}\bmod f]\xi_1(\Omega/f)$（$f=1$ 取 $O$），$P_0=[f^{-1}\bmod p]\xi_1(\Omega/p)$。$H_D$ 的完整射线轨来自同一规范乘子 $\psi_D((a))/a$ 同时作用在 CRT 两分量。$\mu_6$ 中 $u$ 对 $x$ 的作用为 $u^{-2}$。因此 R1769.(4) 的原迹精确满足
$$
 \frac{6B_D}{t^2}=\sum_{v\in U_f}\epsilon(v)^{-2}
      \sum_{y\in k^\times}[y]^{2h}\,x_1(vS_0+[y]P_0).              \tag{1772.5}
$$
式中每个射线类按对角六元组计一次。$f=1$ 时同样因子六，左右均只用确切 $p$ 阶点。

以切向与 $\omega_1=dx/(2y)$ 相同的整 Teich 参数 $T$ 表 $A_1$ 的形式点，并令 $\varpi=T(P_0)$。在 $vS_0$ 处写 $x_v(T)=x_1(vS_0+T)$。若 $S_0\ne O$，这些幂级数系数属某未歧局部扩域的整数环（$f$ 阶在 $p$ 处素于 $p$），若 $S_0=O$ 则为整 Laurent 级数，首项为 $T^{-2}$。置
$$
 d=e-2h,\quad a=d+2,\quad
 c_d=[T^d]\sum_{v\in U_f}\epsilon(v)^{-2}x_v(T).
$$
$x_v(T)$ 的唯一可能负次 $-2$ 不符合 $j\equiv d\bmod e$，因 $0<d<e-2$。有限 Teich 正交给
$$
             \frac{6B_D}{p}\equiv
         \frac{e\,t^2\varpi^d}{p}\,c_d\pmod p,\qquad
                    p\nmid g_D\ \Longleftrightarrow\ \bar c_d\ne0. \tag{1772.6}
$$
因 $v(t^2)=r/3$、$d/e=1-r/3$，标度是单位，下一项在除 $p$ 后估值至少一。最后一步用 R1769 的 $C'B_D/R$ 及 $p\nmid 6C'R/p$。

## 2　完全射线范数的实际单位与两个首度

选择主平滑理想 $(b)$，使 $b\equiv1\bmod6f$ 且模 $p$ 是 $k^\times$ 的生成元。取 Rubin §7 的 $\Theta_{1,(b)}$，定义
$$
 U=\mathrm{N}_{K(\mathfrak m)/L}
       \Theta_{1,(b)}\bigl(\xi_1(\Omega/(pf))\bigr).
                                                                    \tag{1772.7}
$$
Rubin Th.7.4(i–iii) 给射线共轭为真实倍点，若 $\mathfrak m$ 含至少两不同素因子，每项是全局单位。$\mathfrak m=(p)$ 时只可能在 $p$ 有赋值，而 $p$ 在整个 $K((p))$ 全歧。取 $\delta\in C$ 使 $\rho_D(\delta)^2\ne1$，总使用 $u=U^{\delta-1}$，因而在两种情形均为实际全局单位，$\delta-1$ 在所用 $\chi$ 上是单位。该构造不用把 $\Theta$ 在坏模型的展式误当好模型整式。

令 $E_\chi$ 是 $\mathbf Z_p[C]$ 中上述两角色的整幂等元。其在 $U$ 上的整指数可用归一迹
$$ \frac{1}{6|C|}\sum_{v,y}
 \bigl([\rho(y,v)]^{-2}+[\rho(y,v)]^{-2p}\bigr)
                          [(y,v)]                                    \tag{1772.8}$$
作用于 (7) 中范数**以前**的 $\Theta$ 评价。两项之和在 $\mathbf Z_p$，$(6|C|)^{-1}$ 是单位，且这里不除 $[K(\mathfrak m):L]$。每个 $v$ 的 $y$ 权和为零。可在 $K_p(A_1[f],A_1[p])$ 中计算：前一层未歧，后一层分歧指数 $e$。对每个 $v$ 将 $\Theta(vS_0+T)$ 除以它的非零常数项得到整形式单位；这是因平滑核的阶与 $pf$ 互素，水平零极与 $vS_0$ 不遇，且在好整模型上比较常项归一。若 $S_0=O$，则先除真首项 $cT^{12(Nb-1)}$；$c$ 为 $p$ 单位，整余式由 Rubin §7.1 的除法函数给出。$y$ 替代时这些纯常数由零权和消去，$[y]$ 的首项根单位在模 $p$ 乘法群中亦消。故 (8) 可以真正对整形式单位作 $\mathbf Z_p$ 二项幂积。

取形式对数后，(4) 使第一项只读 $j\equiv a$，第二项只读 $j\equiv a'\equiv pa\bmod e$。这里
$$
\begin{array}{c|cc}
 r&a&a'\\ \hline
 1&2e/3+2&e/3+2p\\
 2&e/3+2&2e/3+2p
\end{array}                                                         \tag{1772.9}
$$
由于 $p\equiv2\bmod3$，第二行有 $2a<a'$（逆序的第一行则 $2a'>a$）。只需检测指定的 $a$：在第一行，较小的 $a'$ 首槽若非零即已成功，否则其系数为 $p$ 倍数，径向升深 $e$，而且 $2a'>a$，故不影响 $a$。第二行 $a$ 本就是两者的最小。两行用到的 $a,a'$ 都不被 $p$ 整除。

令 $z=\int\omega_1$。Teich 协变给 $z(T)=T+O(T^{e+1})$。非零 $vS_0$ 处 $z$ 的高窗首系数可用特征零 $d^2\log\Theta/dz^2$ 取；$S_0=O$ 处的对数首项给 $-12(Nb-1)/z^2$，而把 $\log(T/z)=O(z^e)$ 加回时在所取 $a<e$ 完全无影响，且 $x(T)$ 的负极更换 $z$ 仅自 $e-2$ 项起修改。$b\equiv1\bmod f$。逐 $v$ 用
$$
 (\log\Theta(vS_0+z))''=12\{b^2 x_1(vS_0+bz)-Nb\,x_1(vS_0+z)\}
$$
并取 (8) 的 $y$ 和，得第一次数 $a$ 的**对数**系数恰为
$$
                  \frac{12e}{6|C|}\,
             \frac{b^a-Nb}{a(a-1)}\,c_d .                           \tag{1772.10}
$$
$e/3+2$、$2e/3+2$ 均不等于 $p+1\bmod e$，故 $(b^a-Nb)\bmod p\ne0$，$a(a-1)$ 是单位。全局使用 $u$ 只再乘该轴的 $(\delta^2-1)$ 单位。在 $p\nmid g_D$ 时，(6)、(9)、(10) 证明真实完备单位的最浅非零深度为 $a$ 或 $a'$，其中使用后者仅在第一行且它小于 $a$。这些深度均小于 $e$ 且非 $p$ 倍数，故即使在上述大完备域中也不是 $p$ 次幂（R1771 §3 的二项深度）。由此在原 $L$ 的某个 $p$ 位确非 $p$ 次幂。局部读数仅用于检测，全部全局单位、理想与剩余类仍在原 $L$。

$\chi$ 在 $C$ 的一个整块为二次未歧系数环，$\mathcal O_L^\times\otimes\mathbf F_p$ 在该块的秩为一，因为 $L/K$ 是一个虚二次底域上的循环扩张，Dirichlet 的无穷位置换为正则表示。根单位的 $p$ 型是圆分行列式，异于 (9) 两轴。故 $E_\chi u$ 的整个 $C$ 轨是完整单位 $\chi$ 块，至所有 $p$ 位之直和的局部化单射。

## 3　一次真正的辅助素迫原 $L$ 的类群分量为零

为覆盖 (4) 中指数三以及可能 $p$ 有多处的原线性域，直接为 (7) 的实际范数单位给一次导数证明。只需 Rubin Th.7.4 的射线作用和 Cor.7.7 的原始范数公式。以下 $\mathcal A=\mathrm{Cl}(L)/p$；假设 $\mathcal A^\chi\ne0$。令 $V_u$ 为 $E_\chi u$ 的 $C$ 轨在全局 Kummer 商中的张成，取 $\mathcal H/L$ 为最大初等 $p$ 未歧阿贝尔扩张，$J=L(\sqrt[p]{V_u})$。在 $C$ 下 $\mu_p$ 为 $\gamma_D^{p+1}$，故 $\mathrm{Gal}(J/L)=V_u^\vee(1)$ 的两轴为 $\gamma_D^{p-1},\gamma_D^{1-p}$，是非平凡不可约二维模 $W$；所选类群的 $\chi$ 则为 $\gamma_D^2,\gamma_D^{2p}$。因 $|C|\ge(p^2-1)/3>3p+1$，它们并非同一对，且 $W$ 不含平凡角色。即使整个 Hilbert 群中另有 $W$ 副本，下文也由本位分歧排除它们与这个实际 $J$ 的交域。$W$ 在每个 $p$ 分解群的惯性稳定子下没有不变向量：原 $\gamma_D^{p-1}$ 在惯性上的阶至少 $(p+1)/3>2$。

$J$ 在某个 $p$ 位分歧。否则在各 $p$ 处，未歧扩张的 Frobenius 在上述 $W$ 中被该位整个稳定子固定，故为零；则这些地方全分裂，与 §2 的实测矛盾。等价地，(9) 的局部计算在继续作任意未歧基变时仍不成为 $p$ 次幂。不可约性因此给 $J\cap\mathcal H=L$。$L$ 由 Weil 配对含 $\mu_p$，且 $[L:K]\mid p^2-1$；所以 $L(\mu_{p^2})/L$ 是次数 $p$、在上面每个 $p$ 位全歧的扩张，$C$ 在这条群上平凡。它与 $\mathcal H$ 不交。$\mathcal H L(\mu_{p^2})/L$ 为两个初等阿贝尔群的直积；$C$ 模半单，$W$ 非平凡，所以若 $J$ 在此合成域中，就已包含在 $\mathcal H$，矛盾。由此三者在 $L$ 上确是直积。

取 $0\ne h_0\in\mathcal A^\chi$、$w\in\mathrm{Gal}(J/L)$ 对 $E_\chi u$ 的 Kummer 值非零、$0\ne z_0\in\mathrm{Gal}(L(\mu_{p^2})/L)$。三个扩张都在 $K$ 上 Galois。Chebotarev 给实际 $\mathfrak q$ 在 $L/K$ 全裂及其上某个 $\mathfrak Q$ 实现 $(h_0,w,z_0)$；可避所有上述导子、$6bp$ 及 $A_1$ 的坏位。可取有理剩余次数一。特别
$$ [\mathfrak Q]\bmod p=h_0,\qquad
    v_p(N\mathfrak q-1)=1,\qquad
    (E_\chi u)^{(N\mathfrak q-1)/p}\bmod\mathfrak Q\ne1.          \tag{1772.11}$$
最后记号在单位模 $p$ 意义取幂等元，结果是有定义的 $p$ 次根单位。没有用全局类群不存在来选择 $\mathfrak q$。

类数一且 $p>6$，$K(\mathfrak q)/K$ 有唯一次数 $p$ 子域 $K'$，在 $\mathfrak q$ 全歧、离 $\mathfrak q$ 未歧。置 $L'=LK'$，$\pi$ 为 $\mathfrak q$ 的一个生成元，$P=\xi_1(\Omega/(pf))$，$P'=\xi_1(\Omega/(pf\pi))$。$\delta$ 以在 $K'$ 恒等的方式提升。取完整射线范数
$$ u'=\bigl(\operatorname N_{K(\mathfrak m\mathfrak q)/L'}
                     \Theta_{1,(b)}(P')\bigr)^{\delta-1}.
$$
它是全局单位；Rubin Cor.7.7 适用，因为 $\mu_6$ 注入 $(\mathcal O/\mathfrak m)^\times$，给 $\operatorname N_{L'/L}u'=u^{1-\mathrm{Fr}_{\mathfrak q}^{-1}}=1$。在任一 $\mathfrak Q_0\mid\mathfrak q$ 处还有效
$$ u'\equiv u^{(N\mathfrak q-1)/p}\pmod{\mathfrak Q'_0}.         \tag{1772.12}$$
说明这个幂次的来源。$[\pi]P'=P$，$\mathfrak q$ 挠分量在该位好模型的连通核内，故 $P'$ 约化为 $[\pi^{-1}\bmod\mathfrak m]P$。好位上平滑函数在这些点无零极；其值等于 $\mathrm{Fr}_{\mathfrak q}^{-1}\Theta(P)$ 的约化（Th.7.4）。$K(\mathfrak m\mathfrak q)/K(\mathfrak m)$ 的群为完整 $(\mathcal O/\mathfrak q)^\times$，该处全歧；$K'\cap K(\mathfrak m)=K$。所以在取到 $L'$ 的范数时，$\mathrm{Gal}(K(\mathfrak m)/L)$ 的每个元素之上有 $(N\mathfrak q-1)/p$ 个相同的剩余因子。$\mathrm{Fr}_{\mathfrak q}$ 在 $L$ 恒等，$\delta-1$ 与范数交换，得到 (12)。

取 $\sigma$ 为 $\mathrm{Gal}(L'/L)=\mathrm{Gal}(K'/K)$ 生成元，Hilbert 90 给 $u'=\beta^{\sigma-1}$。记 $c=\mathrm N_{L'/L}\beta$。在 $\mathfrak q$ 外，$\beta$ 的除子因 $u'$ 为单位而 Galois 不变；未歧处分裂或惰性均有 $p\mid v_\lambda c$。在 $\gamma\mathfrak Q$ 上全歧，$v_{\gamma\mathfrak Q}c=v_{\gamma\mathfrak Q'}\beta$。用 $K'$ 在 $\mathfrak q$ 处的同一个局部一致化元 $\pi'$，$\overline{\sigma(\pi')/\pi'}$ 是剩余域中本原 $p$ 次根（驯全歧）；可用它作离散对数的同一底。由 (12) 得
$$ t_\gamma:=v_{\gamma\mathfrak Q}c\bmod p
 =\log_{\overline{\sigma(\pi')/\pi'}}
   \bigl((\gamma^{-1}u)^{(N\mathfrak q-1)/p}\bmod\mathfrak Q\bigr).
                                                                    \tag{1772.13}$$
这里利用每个分裂素的剩余域都由 $K$ 的同一剩余域给定，不能把 $\mu_p$ 上的圆分作用再乘一次。记 $\Phi(u)=\sum_{\gamma\in C}t_\gamma\gamma\in\mathbf F_p[C]$。式 (13) 赋予它 $C$ 线性。由主理想 $(c)$ 有 $\Phi(u)[\mathfrak Q]=0$ 于 $\mathcal A$。但 $E_\chi\Phi(u)=\Phi(E_\chi u)$ 的单位元坐标由 (11) 非零，而 $E_\chi\mathbf F_p[C]$ 是域。投该块即以一个域单位乘 $h_0$ 得零，矛盾。这证明 (1) 第一项，有限的 $p$ 主群以模 $p$ 已检测。即使 $p\mid [K(\mathfrak m):L]$，以上全范数与 (8)、(12) 都没有反除这个次数。

## 4　各个 $p$ 位、原局部 CM 标记与结论

若 $M$ 有未歧 $W$ 商，则每个 $p$ 位在该商中的理想像为零，因为其稳定子的惯性在 $W$ 无固定向量（§3）；故全分裂，不需 $M$ 在 $p$ 只有一个位。拉到次数素于 $p$ 的 $L/M$ 后，所对应的 Kummer radical 是原 $V$，处处虚单位且在全部 $p$ 位为零。(1) 首项及虚单位正合列迫它来自 §2 的真单位，和本位全单射矛盾。$\epsilon_K$ 商的消失如 R1765 §4，由 $h(K)=1$ 及 $p'$ 范数。这证 (1) 全部。

$A_D$ 在 $p$ 实际驯缺陷为 $6$ 或 $3$，分别对应 $r=1,2$（$v_p\Delta=2r$）。$\gamma_D(I)$ 的射影阶至少 $(p+1)/3$，所以同模 $F$ 潜好。一个共同绝对分歧指数至多十二的好 Galois 扩域上，Raynaud 全忠实及有效特殊切向作用给相同缺陷和相同超奇异性，理由与 R1771 §4 相同。记 $\nu=\lfloor v_p(j(F))/3\rfloor$。R1743.(3),(13) 给 $\nu$ 层内实际同 tame 下降的 $j=0$ CM 零截面 $E_0$。两条局部六次扭 $E_0,A_D$ 在 $G_{K_p}$ 上的 CM 角色之比为 $\mu_6$ 值。它们残余同标记，若配到共轭轴，则好辅助的惯性角色之比阶 $p+1$ 会落入 $\mu_6$，故必须在同轴配准，$\mu_6$ 单射约化给整角色相等。调有理诱导表示、稳定格及指定标量如 R1771 §4。于是每一给定的局部标记可升至 $\nu$，有限时下一层确不行。其它潜好与潜乘法位、全局首差在 $G_M$ 上之未歧及 (1) 对全射影群的平均，逐层即得 (2)。

一个直接的整 $j$ 应用沿 R1771 §5 的同一 Sturm 比较，此处把实际的六角缺陷也计入。给定 $p\mid D$、$p\nmid g_D$、$j(F)$ 整且 $F$ 非 CM。异 $p$ 潜好位的惯性有限 $p'$，原同模在各高分歧群保持不变量维数而给相同 Artin 导子；$p$ 皆为同驯加性、指数二。所以 $N(F)=N(A_D)=|\Delta_K|N\mathfrak f_D\ll R^2$。在所有导子素处两端加性，局部 $a_q=0$，包含 $q=p$。权二新型的 Sturm 界 $B=\lfloor(N/6)\prod_{q\mid N}(1+1/q)\rfloor$ 保证有一个好 $q\le B$ 见到不同的原有理迹，否则各首 $B$ Fourier 系数由 Euler 递推相同，推出同源。原 $p^\nu$ 标记与 Hasse 界于是给
$$                       p^\nu\le4\sqrt B\ll R\sqrt{\log(2R)}.     \tag{1772.14}$$
若 $p^2>4\sqrt B$，则 $\nu=1$：Gaussian 由 R1743 迫 $v_p(j(F)-1728)=3$；六角在同缺陷下迫 $v_p(j(F))=4$ 或 $5$。这里使用同一原标记到高幂；只由模 $p$ 比较不能排除更深接触。一般 $p\mid g_D$ 仍保留。

原文来源为 [Rubin，AWS §§7.1–7.3，Th.7.4、7.6 与 Cor.7.7](https://swc-math.github.io/notes/files/99RubinCM.pdf)，以及 R1743、R1769、R1771 中已付的导子、局部有限 Honda 和整标记归纳。