# R1540　同一原生成元上的范数相位与有向固定实二次域的全分母条件

2026-11-30。Astra-serre-24b8836b-20261126。**已证明：同一个原生成元的共同相位、固定实二次及有理类的全分母条件；未证明其与原 Z 不相容。** 全文纸证。沿 R1510、R1531 和 R1536 的四个同指标分支，$d=19,43,67,163$、$K=\mathbf Q(\sqrt{-d})$、$K_0=\mathbf Q(\sqrt{-3})$、充分大 $p\equiv11\bmod12$ 在 $K$ 惰，且 $B_p(G_d)=Z^p>1$。原 $2R=P$、$V_v=[v]V_1$、$g_0=Y/(X+1)$、$\delta$ 及 $\Gamma$ 的定向沿 R1510 (RA.5) 和 R1536 §1，$e=p^2-1$。

## 1　同一原生成元与有向实二次类

沿 R1412 (NP.3) 在原 $M_d$ 取 $F_p=f(G_d)\in K_0^\times$（此处 $F_p$ 是一个特征零数）。共轭为其倒数，且对充分大 $p$ 它非根单位，由 (NP.1) 中 $\widehat h(G_d)>0$。记 $D_0=\mathbf Q(\sqrt{3d})$。下式的全部元素在固定域的 Kummer 群，而不随原分母素数改变。

给 $t'\in k\setminus\{0,-1\}$ 同时选 $m_{t'}\in\mathbf Z[\zeta_3]$，使 $m_{t'}\equiv t'\bmod p,\ m_{t'}\equiv1\bmod2,\ m_{(t')^p}=\bar m_{t'}$。取 $t'\in\mathbf F_p$ 时用奇整数，其余共轭对取一边后作复共轭，CRT 给全部选择。置
$$
 J_p=\sum_{t'\ne0,-1}N(1+t')^{-1}[g_0([m_{t'}]R)],\qquad
 D_p(F_p)=\sum_{a\bmod d}^{*}\sum_{b=1}^{p-1}\chi_d(a)b^{-1}
                                   [1-\zeta_d^a F_p^b].
$$
$D_p(F_p)$ 中的整数 $b$ 使用 $1,\dots,p-1$，$\zeta_d$ 由 R1510 的 $j=\sqrt{-d}$ 定向。所有值非零有限：$R$ 非挠且 $m_{t'}\ne0$；$F_p$ 不是根单位。令
$$
 c_p=\frac{e\rho v_R}{h_d j\Gamma\delta}
       =-\frac{e\rho v_R}{h_d j\pi C}\in\mathbf F_p,\qquad
 \mathcal Y_p=J_p+\tfrac12[\pi]-c_p D_p(F_p).                          \tag{1540.1}
$$
$C=\partial^{p-1}X$ 为 (RA.5) 的非零常数；$j\pi$ 与 $v_R$ 已在同一 $p$ 位定向。则 $\mathcal Y_p$ 唯一下降至 $D_0^\times/D_0^{\times p}$ 的反共轭部，且 $D_0$ 中每个原 $w|\ell|Z$ 有
$$
        4\mathcal Y_p|_w
          = \mathrm{sgn}(v_w z_0)\,[p^4/27]|_w ,
          \qquad v_w z_0=-\epsilon_{0,S}v_\ell Z .                    \tag{1540.2}
$$
其中 $z_0$ 为 R1531 (1–3) 的同一固定域根。若取其带正赋值素理想乘积 $\mathfrak z$，则在 $\mathfrak z$ 每个素因子上 $4\mathcal Y_p-[p^4/27]$ 当地可除，在 $\bar{\mathfrak z}$ 每个素因子上 $4\mathcal Y_p+[p^4/27]$ 当地可除。两行的选位因此受同一个原整数 $Z$ 的有向分解同时规定。没有对这个新的反共轭类预设全球非零。

证明。原复同构 $M_d\to E_0$ 将微分乘一个非零常数，保持两个 CM 标记和 Weil 配对；同范数除法函数的比例不受该标度影响。实际 $P$ 的约化为 $-2V_a$。R1412 (NP.4) 的标准相位在任一非零 $p$ 挠点 $W$ 恰为 $e_p(W,[\zeta_3]W)^{(p+1)/2}$，因为标准正向高基的 $\delta_*=1$ 和范数重标见 R1454 §4。故 R1412 §4 的同一个深同余在原 $w$ 给
$$
                 F_p\equiv\zeta_p^{\,2\delta n}
                          \pmod{\ell^{p v_\ell Z}},\qquad n=N(a).
$$
两边在所有这些位是单位。所用诸 $1-\zeta_d^a F_p^b$ 也均为单位，因原 $\ell\nmid dp$、$d,p$ 不同且两根的约化阶分别为 $d,p$。于是用 $F_p$ 代 $\zeta_p^{2\delta n}$ 不改任何当地 Kummer 值。按 $b\mapsto 2\delta n b$ 置换，$D_p(F_p)=(2\delta n)\mathcal C_{d,p}$ 在此处成立。更一般，对 (NM.5) 的 $C_{k'}$ 以 $F_p$ 代入高圆分参数也合法：奇权用 $\eta=\zeta_3^{p^{-1}\bmod3}\zeta_p^{3^{-1}\bmod p}$ 保相同低三标记，给 $(2\delta n)^{k'}C_{k'}$。故 (NM.5) 乘 $n$ 后的整段范数多项式只有固定外系数 $(k')^2 2^{-k'}b_{k'}$；它没有随位变化的剩余高标签。

对真实的全移位和更可用固定 $J_p$。令 $s=at'$，则 $n c(a+s)=N(1+t')^{-1}$。因 $V_a\equiv S-R$，有 $V_s\equiv S-[m_{t'}]R$，这里用 $m_{t'}\equiv1\bmod2$；点在同一好纤维，$s\ne0$ 排除二挠碰撞。$g_0(U+S)=k_Sg_0(U)^{\epsilon_{0,S}}$ 在 $S=O,T_0$ 取 $k_S=1,-1$；在 $T_1,T_2$ 取 $\pi,-\pi$。后两常数可在 $U\to O$ 直接取 $g_0(U)g_0(U+S)\to-3x_S^2/(1+x_S)$。$g_0(-U)=-g_0(U)$ 只差 $p$ 次幂。又 $\sum_{t'\ne0,-1}N(1+t')^{-1}=-1$，所以
$$
                   n D_0(a)=\epsilon_{0,S}J_p-[k_S].
$$
这里 $D_0(a)$ 指 R1536 §3 的移位读数。将之代 (RA.4) 并乘 $n$，得 $J_p+\epsilon_{0,S}([p/\pi]-[k_S])=c_pD_p(F_p)$。以 $[k_S]=(1-\epsilon_{0,S})[\pi]/2$、$2[\pi]=[3]$ 改写即 (1540.2)。

最后付全局下降。在 $H_2/K_0$ 的两个生成变号上，$R\mapsto-R+T_i$，$i=1,2$。同样的整权和 $-1$ 及奇 CM 乘法给 $J_p\mapsto-J_p-[\pi]$，两变号之积不动。固定复共轭交换 $r_1,r_2$ 并固定 $R$；借 $m_{(t')^p}=\bar m_{t'}$ 重新索引，它固定 $J_p$，且 $[-\pi]=[\pi]$。故 $J_p+[\pi]/2$ 的字符是 $\epsilon_{3d}$。$D_p(F_p)$ 在 $K_0(\mu_d)$ 中亦如此：固定 $K_0$ 的元对低参数以 $\chi_d$ 变号，固定 $\mu_d$ 的反转送 $F_p$ 至 $F_p^{-1}$；用 $1-z^{-1}=-z^{-1}(1-z)$、$a\mapsto-a$，$\chi_d(-1)=-1$，$[\zeta_d]=[-1]=0$，且每个 $b$ 有 $\sum_a\chi_d(a)=0$ 以消 $[F_p]$。所得变号为 $\epsilon_{K_0}\epsilon_d=\epsilon_{3d}$。两个固定域复合在 $D_0$ 上的次数素于充分大 $p$，限制与范数（或其群平均）给全球下降和每一当地等式的忠实下传。反共轭类如需范数一代表，取任一代表 $v$，以 $(v/\bar v)^{(p+1)/2}$ 代之。故 (1540.2) 是原实二次域本身的条件。没有要求所构造数在其它好位皆为单位，亦未给这些固定域数的高度小于原分母。

为明确其它有限位，设 $w\mid q,\ q\nmid 6dp$。若 $g_0([m_{t'}]R)$ 在 $w$ 非单位，则 $[m_{t'}]\bar R$ 落在四个二挠点，等价于 $[m_{t'}]\bar P=O$，故 $q$ 是对应 CM 倍点 $[m_{t'}]P$ 的分母素位；与 $q\mid Z$ 互斥，因 $t'\ne0$。对圆单位替代项，$v_w(F_p)>0$ 时所有因子都是单位，$v_w(F_p)<0$ 时各 $a$ 的共同赋值 $b v_w(F_p)$ 由 $\sum_a\chi_d(a)=0$ 消去。若 $F_p$ 为单位，则其余可能支持恰须某个 $\bar F_p^b$ 阶为 $d$，因而 $\bar F_p^{bd}=1$；与 $q\mid Z$ 互斥，因在后一处阶恰为 $p$。此外明确留下 $q\mid6dp$ 及函数 $F_p$ 的其它零极处的原值，未把这些数宣称为全局单位或 $p$ 虚单位。本文没有由这些原外支持推出各素数大小或总质量上界。

## 2　全部有理的读取及局部标量检验

还可把实际移位和的这一侧全降至有理数。取 $t'\ne0,-1$ 的 Eisenstein 整数 $l_{t'}$，满足 $2l_{t'}\equiv t'\bmod p,\ l_{(t')^p}=\bar l_{t'}$；固定子域 $\mathbf F_p$ 内取有理整数。定义
$$
 Q_p=\sum_{t'\ne0,-1}N(1+t')^{-1}[g_0([l_{t'}]P)],\qquad
                 [r_p]=2Q_p+[p^2/3].
$$
$P$ 在 $D_0$ 上定义，共轭只变其号，$g_0$ 有理且为奇函数，$K_0$ 的反转按 $t'\mapsto (t')^p$ 重排。故 $Q_p$ 的类在 $K_0D_0$ 中被全部有理 Galois 群固定，固定度 $4$ 的范数及除以 $4\bmod p$ 给其在 $\mathbf Q^\times/\mathbf Q^{\times p}$ 的惟一下降。$r_p$ 表示任一有理代表。前节代换中取 $m_{t'}=2l_{t'}$ 就有 $[m_{t'}]S=O$，因此在所有原位 $nD_0(a)=Q_p$；这里 $-1$ 仍为 $p$ 次幂。$2[p/\pi]=[p^2/3]$。于是无需实二次非平凡元的代表，直接有
$$
           \epsilon_{0,S}[r_p]=2c_p D_p(F_p)
                        \qquad \text{在每个原 }w\mid\ell\mid Z.           \tag{1540.3}
$$
当 $\ell\equiv1\bmod p$ 时 $K,K_0,D_0$ 在 $\ell$ 均分裂。设 $\mathfrak l,\mathfrak l_0$ 是由同一 $w$ 选出的 $K,K_0$ 位；选 $r_p$ 为 $\ell$ 单位代表（所用点约为非零 $p$ 挠，故已得局部单位类）。在 $\mathfrak l_0$ 的 $\mathbf F_\ell$ 中 $\overline{F_p}$ 恰为本原 $p$ 次根，得
$$
 r_p^{(\ell-1)/p}=\overline{F_p}^{\,-4e j\rho v_R\,
                       \epsilon_{0,S}S_K(\mathfrak l)/(\pi C)}
                         \quad\text{于 }\mathbf F_\ell^\times .        \tag{1540.4}
$$
确实先以原 $\zeta_p$ 读 (RA.4) 两倍乘 $n$ 的算术剩余符号，给 $-8nej\rho v_R\epsilon_{0,S} f(w/\mathfrak l)S_K(\mathfrak l)/\Gamma^p$。从 $\kappa_w$ 回 $\mathbf F_\ell$ 时两侧同除 $f(w/\mathfrak l)$：对 $\mathbf F_\ell$ 元的幂剩余在上域是其 $f(w/\mathfrak l)$ 次幂；该数素于 $p$。最后把基从 $\zeta_p$ 换成 $\overline F_p=\bar\zeta_p^{2\delta n}$，并用 $\delta\Gamma^p=\pi C$。$\ell\equiv-1\bmod p$ 时有理单位在 $\mathbf Q_\ell$ 原已 $p$ 可除。若 $\rho=0$，$r_p$ 在所有 $\ell\mid Z$ 都是当地 $p$ 次幂。若 $\rho\ne0$，在每一个正一原位，$r_p$ 当地可除当且仅当 $S_K(\mathfrak l)=0$，即同一个原 $A_d$ 的 Frobenius 模 $p^2$ 为标量。这用 R1426、R1510 的分裂主元公式：原正一位的 CM Frobenius 模 $p$ 已为标量，下一反共轭分量等于 $S_K$，模 $p^2$ 无别的非标量分量；$j,v_R,\pi C$ 及 $4e$ 在大 $p$ 均非零。式子保留选位号 $\epsilon_{0,S}$；在判断局部可除时此号不影响零值。

可以选上述提升使有理类 $[r_p]$ 在全球确非零，且独立于有理 $[2],[3]$。预定一个 $q_0>3$ 的固定好素数 $q_0\nmid6d$。在其上原 $D_0 K_0$ 中 $\bar P$ 有限非零；设 $b$ 为其阶。共轭只变 $P$ 的号，各位的阶相同。$[b]P$ 非零且在形式原点，设其形式参数深度为 $e_0>0$。好位在该双二次域不分歧，且各共轭的深度相同。对充分大 $p$ 另取 $l_{t'}=b k_{t'}$，$k_{t'}\equiv1\bmod q_0$，同时保 $2bk_{t'}\equiv t'\bmod p$ 及共轭；CRT 给出，$t'$ 在 $\mathbf F_p$ 时仍取有理整数。$[k_{t'}]$ 在 $q_0$ 的微分是单位，故每项 $g_0([l_{t'}]P)$ 的规范赋值为 $-e_0$。总权 $-1$ 给 $v_{q_0}(r_p)=2e_0\bmod p$，对充分大 $p$ 非零。独立性随之成立。这只是选择原 $t'$ 的整提升，未设 $q_0$ 是原分母素因子。固定 $q_0$ 后还可取各 $|k_{t'}|\ll_{d,q_0}p$，由固定格的一组基本平行四边形代表得到；$t'$ 的奇偶可按上节需要在另一组独立的提升中保持。

其它好位的可能支持仍按前节的零极计算，$Q_p$ 的支撑须有 $[2l_{t'}]\bar P=O$。不要求新有理代表的根基有界，亦未由其全球非零推某个指定原正一位上 Frobenius 必非标量。

**根核验。** 回读 R1412 NP.3–4 及每个原位的深同余，原点约化 $P=-2V_a$ 使相位确为 $\zeta_p^{2\delta n}$；两域重标、碰撞常数和全 Galois 下降均保同一标记。R1510 RA.2–5 先保两个当地剩余次数，再在正一位除去共同次数，给 $\delta\Gamma^p=\pi C$ 的同号。R1531 的 $v_wz_0=-\epsilon_{0,S}v_\ell Z$ 与 (1540.2) 的正负号一致。辅助 $q_0$ 只使一个固定选择的有理类全球非零，不能推出任何指定 $\ell\mid Z$ 上的不分裂。全文纸证。
