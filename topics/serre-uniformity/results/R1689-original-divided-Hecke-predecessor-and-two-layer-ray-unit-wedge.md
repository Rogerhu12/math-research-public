# R1689　原 CM 前驱的二阶除 Hecke 读数、完整射线椭圆单位与指定楔积

2026-12-01；全文纸证。取 R1268/69、1672/74、1678、1687 的实际输入。以下 $p=6k-1\equiv11\bmod12$ 足够大，除去 R1580 对**固定**权四形式给出的有限 Weston 例外。令 $K=\mathbf Q(\sqrt{-3})$，$W$ 为原未分歧系数环（需要时作忠实平坦的有限未分歧扩张），$O=W/p^2W$，$\kappa=W/pW$。以下的 $L=2p^2+2$ 是模形式权，$d=L-1$。固定 $\mathscr I j=-d_\zeta\iota j$、$u_g=a_1\Theta_{\rm phys}(\mathscr I g)\in W^\times$、$qw=g-\eta e$。只在 $t=v_p(\eta)\ge2$ 作下述二阶切向计算。原算术 Frobenius 使 $\psi(\operatorname{Fr}_{\mathfrak l})=\Phi_d(\mathfrak l)$；不另行倒转 reciprocity。$\psi$ 以下指该特征的模 $p^2$ 实现。

## 1. 实际负前驱在同一个二阶 Hecke 模上

设 $A_i=H_1^{2p}\Theta_{\rm phys}(\mathscr I i)/u_g$，$i=g,w$。R1687 给 $A_g=F_L$、$\Theta_g/u_g$ 与 $F_L$ 相同的所有尖 Fourier 系数。对 $w$ 也逐原 SS 以 $H_1^{2p}$ 清 $p$ 倍简单极，三 CM 处用 good frame，所有 fine 尖保持尖性。所以 $A_w$ 在同一整 $\Gamma(6)$、权 $L$ 的完整 graph 上全纯，属于另一自然 $\mu_3$ 角色。原尖的 $H_1^{2p}$ 全展开模 $p^2$ 为一，$U_pA_g=U_pA_w=0$，后者使用 R1666 对整个实际纯格的结论。

置 $R=e^{2\pi i \tau/6}$，$\mathsf O F=(F(R)-F(-R))/2$。改变量 $\tau=6z$ 后这些是通常 $\Gamma_0(36)$ 的平凡 nebentype 尖形式：若 $36\mid c$，$\left(\begin{smallmatrix}a&6b\\c/6&d'\end{smallmatrix}\right)\bmod6=\pm I$，且权偶。$\tau\mapsto \tau+3$ 在 $\Gamma(6)$ 上整地作用。$\mathsf OA_g$ 仅有 $j\equiv1\bmod6$，首系数一，$\mathsf OA_w$ 仅有 $j\equiv5\bmod6$。记 $a_\ell=\mathrm{tr}(\operatorname{Ind}_K^\mathbf Q\psi)(\operatorname{Fr}_\ell)$。对 $\ell\nmid6p$，通常无返回的 $T_\ell$ 在这两列上满足
$$
T_\ell U=a_\ell U,\qquad T_\ell V=a_\ell V+d_\ell U,\qquad
(U,V)=(\mathsf OA_g,\mathsf OA_w),\qquad
d_\ell=\begin{cases}0,&\ell\ {\rm split},\\
[\ell]^{m+1}\zeta_6^{-j_0}\chi(s_\ell),&\ell\ {\rm inert},\quad \mathsf H_\ell=q s_\ell .
\end{cases}                                                       \tag{1}
$$
这里 $a_\ell=0$ 在惰性支。对偶好的算子 $c$ 由 R1269 写成 $c=\chi(c)+q^2s$，故 $cw=\chi(c)w-\eta qse$。奇好的 $c=q s_\ell$ 给 $cw=\chi(s_\ell)g-\eta s_\ell e$，$\chi(s_\ell)$ 的提升歧义为 $\eta W$。现在才在 $O$ 消去两处 $\eta$ 项。由 R1630.(7)，普通惰性 $T_\ell$ 输出到正偶轨；在奇投影后 $j\equiv1\bmod6$，返回 $r_0$ 每一槽的因子恰 $\zeta_6^{j_0}$。分裂时无返回，中心特征如 R1687.(5–8)。这一升权在全域逐支合法：同一源靶的 $R_h=\lambda_h^{p-1}(H_1)_t/(H_1)_s$ 在 ordinary 上约化为一，故 $R_h^{2p}=1\bmod p^2$。于是 $C_{\ell,L}(H_1^{2p}\Theta)=H_1^{2p}C_{\ell,2p+2}\Theta$ 在完整 trace 上成立；R1687.(15) 保回返时的 $H_1^{2p}$，由两边已付清极界延伸到全图。两权的素幂中心因子相同，因为 $\ell^{L-1}\equiv\ell^{2p+1}\bmod p^2$。这逐槽证明 (1)，并有 $d_\ell=a_\ell(A_w)$；后一个 $a_\ell(\ )$ 是 Fourier 读取。

$w\bmod p$ 非零，因为 $qw=g\bmod p$。R1630.(10) 的实际好指标检测给某个 $(N,6p)=1$ 的负系数为单位。若所有素数 $d_\ell$ 模 $p$ 为零，由 (1) 及通常好素幂/互素积递推，$T_N V$ 皆在 $\kappa V$，首系数皆零。矛盾。因此某个惰性 $\ell_0$ 上 $d_{\ell_0}$ 为单位，可以在 $\ell_0\le12p$ 选取（从一个检测 $N\le12p$ 的素因子取）。以 $1,\ell_0$ 两槽可见 $\langle U,V\rangle$ 为本原 $O$ 自由秩二，(1) 给好 Hecke 作用到 $O[\epsilon]/(\epsilon^2)$，$\epsilon V=U,\ \epsilon U=0$。这也给一个独立校准首位的有限指数。

## 2. 这个 Hecke 变形的 Galois 类

取通常层 36 权 $L$ 整尖格中由好 $T_\ell$ 生成的代数，在该真实格上定义，不预设它的特殊纤维饱和。以上截面在这个整格模 $p^2$ 内：fine 曲线上高权尖线丛 $H^1=0$，再取阶素于 $p$ 的所需 tame 不变子并作变量变换。对全部特征零本征系统用 Deligne 表示；好 Hecke 代数在它们的乘积中闭，Chebotarev 将 Frobenius 迹延为该代数中的连续二维伪迹（R1580 §2 同一整像论证）。行列式为 $\chi_{\rm cyc}^d$，已在特征零固定。在 (1) 的实际商上剩余表示 $\bar\rho=\operatorname{Ind}\bar\psi$ 绝对不可约，因为 $\bar\lambda=\bar\psi/\bar\psi^c$ 非平凡，且 $p>37$。Rouquier 定理5.1在这个完备局部 Artin 环上把伪迹给成表示；模 $\epsilon$ 后按剩余绝不可约的唯一性与实际 $\rho=\operatorname{Ind}\psi$ 共轭。可写成 $(1+\epsilon C(h))\rho(h)$，$C$ 为 $\operatorname{ad}^0\rho$ 的连续 1-cocycle，仅容 $S=\{2,3,p,\infty\}$ 分歧。

在 $G_K$ 上对角坐标为 $u,-u$，$u:G_K\to O$ 可加。所有 split 迹的一阶改变量为零，Chebotarev（取落在 $G_K$ 的共轭类）给 $(\psi(h)-\psi^c(h))u(h)=0$ 对全部 $h$。取 $\tau\in G_K$ 使 $\bar\lambda(\tau)\ne1$。若 $\lambda(h)-1$ 非单位，$\lambda(h\tau)-1$ 为单位，由 $u(\tau)=u(h\tau)=0$ 仍知 $u(h)=0$。$\operatorname{ad}^0\rho=O(\epsilon_K)\oplus\operatorname{Ind}O(\lambda)$，其中 $\lambda=\psi/\psi^c$；二次扩张的阶二可逆，故对角类全零。经 Shapiro，实际类唯一对应于
$$
     c_{\rm phys}\in H^1(G_{K,S},O(\lambda)),                 \tag{2}
$$
上右坐标为 $\lambda$。其约化非零，因为 coboundary 不改任何迹而 $d_{\ell_0}$ 为单位。

保留 R1580 固定 $g_3=\eta(3z)^8$ 的全部例外。由 R1687.(7–9)，$\bar\rho$ 与该固定权四形式的同一剩余表示等价；Weston 对固定 $\{2,3,\infty\}$ 的无阻性给 $H^2(G_{\mathbf Q,S},\operatorname{ad}\bar\rho)=0$。取直和项 $\operatorname{Ind}\bar\lambda$ 和 Shapiro 即得 $H^2(G_{K,S},\kappa(\bar\lambda))=0$。又 $\bar\lambda\ne1$ 故 $H^0=0$；全局 Euler 公式（$K$ 唯一复位）给 $h^1=1$。短正合列
$$
0\to\kappa(\bar\lambda)\stackrel p\longrightarrow O(\lambda)
       \longrightarrow\kappa(\bar\lambda)\to0
$$
在 $H^1$ 上两端仍短正合，且乘 $p$ 为先约化再嵌入。Nakayama 与长度二给 $H^1(G_{K,S},O(\lambda))$ 是自由秩一 $O$ 模。因此 (2) 是该整二阶模的生成元。这里在 $p$ 保全部局部类，未加 ordinary、finite 或固定 Hodge–Tate 的 Selmer 条件。

## 3. 两层完整射线上的可选 Robert 生成元

令 $D_j=K((p)^j)$ 为**整个**射线类域，$\Delta_j=\mathrm{Gal}(D_j/K)$。$h_K=1$、$p$ 惰，故 $\Delta_1=(O_K/p)^\times/\mu_6$，$\Delta_2=\Delta_1\times P_1$，$P_1\simeq O_K/p$；$\Delta_1$ 在第二层取唯一素于 $p$ 的因子。$D_j$ 包含 $\mu_{p^j}$，因为范数模 $p^j$ 在主射线单位上平凡。两层在 $p$ 全分歧。令 $\omega$ 为模 $p^2$ 圆分特征，$\vartheta=\omega/\lambda$。两特征都经 $\Delta_2$：$\lambda((a))=(a/a^c)^d$，两侧的 $\epsilon_3$ 相消，$6\mid2d$ 使此式不依主元。$\bar\vartheta\ne\bar\omega$ 由 $\bar\lambda\ne1$。在 $2,(\sqrt{-3})$ 的分解群，$\bar\vartheta$ 的相应值各为 $4,-3$；在 $p$ 可取有理剩余标量 $x$ 使 $\bar\vartheta(x)=x^2\ne1$。因此三个 $S$ 位的置换除子模在该特征全零，且 $\bar\vartheta\ne1$。

在 $D_1$ 上作有固定 $\mu_p$ 基的 Kummer 识别，$\bar\lambda$-系数不变子对应到幂类在通常数域作用下的 $\bar\vartheta$ 投影；这是因为要再张量 $\bar\lambda/\bar\omega$。取 $S$-单位 Kummer 正合列并作 $\Delta_1$ 平均。Shapiro/限制和上节维数给中项维一；$D_1/K$ 在唯一复位的无穷嵌入对为正则 $\Delta_1$ 作用，Dirichlet 给非平凡 $\bar\vartheta$ 的无挠单位格秩一（素于 $p$ 的幂等元可整提升）。$\mu_{p^\infty}$ 在此投影为零。加 $S$ 不增加该分量的单位或改变类群分量，因为上述置换除子投影皆零。于是
$$
  e_{\bar\vartheta}\big(\mathrm{Cl}(D_1)[p]\otimes\kappa\big)=0,\qquad
  \dim_\kappa e_{\bar\vartheta}(\mathcal O_{D_1}^\times/p\otimes\kappa)=1. \tag{3}
$$

实际平滑取法如下。对 $(\mathfrak a,6p)=1$ 的整理想，令
$$
 u_j(\mathfrak a)=\psi_{\rm Robert}
             (1;(p^j),\mathfrak a^{-1}(p^j))\in D_j^\times .
$$
该量可为 $p$-单位；其非平凡 tame 分量的 $p$ 赋值零。原始文献的满椭圆单位群记 $C_{D_1}$。用有限 Gras **等号**（Rubin，*The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Th.3.3；作者 AWS 讲义 Rem.9.7 亦明列满群的等号）。此处 $K$ 等于 Hilbert 类域，$p\nmid6[D_1:K]$。等号先对 $\mathbf Z_p$ 不可约角色的轨道成立，再非分歧张量 $W$；同轨各特征的长度相同。(3) 给满群在该分量的约化等于全部单位线。

特别可选某个 $\mathfrak a$ 使 $e_{\bar\vartheta}u_1(\mathfrak a)\ne0\bmod p$。为说明这真在所用 conductor，回忆全群由根单位及从各射线域取至交域的平滑 Robert 值（再取全域单位的部分）生成。若模数不含 $(p)$，交域非分歧于 $p$，只能为 $K$，该投影零。含 $(p)$ 则交域为 $D_1$；沿平滑值的分布等式逐素去掉多余层及多余素数，所得范数是同平滑的 $u_1(\mathfrak a)$ 的群环倍数。即已在模数中的素数去层给下层原值，新素数给 $1-\mathrm{Fr}^{-1}$；各 $w_{\mathfrak m}$ 比只含 $2,3$。Oukhaba–Viguié Remark 4.3 对此处两种满椭圆单位群的有限指数作了比较；在 $p\nmid6[D_1:K]$ 后给相同所需分量。根单位的 $p$ 部已排。故若所有这些实际一层值的投影都为零，就与满群等号矛盾。只选其中一个非零的平滑，不声称任给 $\mathfrak a$ 都本原。可遍历平滑并逐个在有限幂类中检验，对每个 $p$ 此选择可终止。相同范数式在 $u_2\to u_1$ 精确给 $N_{D_2/D_1}u_2=u_1$，因为模 $(p)$、$(p^2)$ 的 $w_\mathfrak m$ 均一。具体定义/范数见 Viguié arXiv:1103.1125 §3，尤其 (3.1)；此处只用一般有限射线分布，不用那篇在 split 素数的 Iwasawa 结论。

固定这样的平滑及 $\zeta_{p^2}$，以加法记幂类和系数张量，取
$$
 Y=|\Delta_1|^{-1}\sum_{\gamma\in\Delta_2}
      \vartheta(\gamma)^{-1}\gamma u_2(\mathfrak a)
       \quad\in (D_2^\times/D_2^{\times p^2})\otimes O .              \tag{4}
$$
只除 tame 次数。它有准确的 $\vartheta$ 作用；模 $p$ 在 $P_1$ 上的加和是实际范数，故为 (3) 的本原值之限制。此限制仍非零：在 $D_1$ 已含 $\mu_p$，限制到 $D_2$ 的 Kummer 核来自 $\operatorname{Hom}(P_1,\mu_p)$，其中 $\Delta_1$ 仅按 $\bar\omega$ 作用，因 $\Delta_2$ 交换。$\bar\vartheta\ne\bar\omega$ 排去此核。$Y$ 在 $S$ 外是单位，Kummer 扩张在那里未分歧。在 $(4)$ 的 Kummer 同态上以 $\lambda/\omega$ 扭回，给 $H^1(G_{D_2,S},O(\lambda))^{\Delta_2}$ 的元素。$\Delta_1$ 内有一特征值 $\lambda(\tau)-1$ 为单位的中心元，故 $H^i(\Delta_2,O(\lambda))=0$（先对 $\Delta_1$ 作素于 $p$ 的平均，其不变子为零）。inflation–restriction 给唯一下降 $\mathfrak u\in H^1(G_{K,S},O(\lambda))$，其约化非零。由 (2)，$\mathfrak u$ 与实际 $c_{\rm phys}$ 差**一个共同** $O^\times$，对全体 primes、两个 Jacobi 标记及末端各槽均不得另选比例。

## 4. 惰 Frobenius 的有向 Kummer 读数及有限全尖恢复

在诱导基固定真正复共轭 $c^2=1$ 交换两基，首基角色 $\psi$。对每个 $\ell\nmid6p$ 惰素，选 $s=\operatorname{Fr}_\ell$ 的提升，写
$\rho(s)=\left(\begin{smallmatrix}0&A_s\\B_s&0\end{smallmatrix}\right)$；
若 $s=h c$，则 $B_s=\psi^c(h)$。$\lambda(s^2)=1$，因为 $s$ 交换角色而与 $s^2$ 交换。取 $\tau\in G_K$ 使 $1-\lambda(\tau)$ 为单位，令
$$
 b_\ell=\frac{B_s}{1-\lambda(\tau)}
       \,\operatorname{Kum}_{Y}\!\left(
            s^2\tau s^{-2}\tau^{-1}\right)\in O,\qquad
 b_\ell=0\quad(\ell\ {\rm split}).                                   \tag{5}
$$
Kummer 值以固定 $\zeta_{p^2}$ 及 $\lambda/\omega$ 的基读为系数。交换子在 $G_{D_2}$，式子只需同一有限射线根式扩张（若需 Frobenius 的所有共轭，取其正规闭包以及 $\psi,\psi^c$ 的有限域）。因为 $\mathfrak u$ 是 cocycle、$\lambda(s^2)=1$，有 $\mathfrak u([s^2,\tau])=(1-\lambda(\tau))\mathfrak u(s^2)$。所以无需除惰素剩余度，包括该度被 $p$ 整除的情形。

核对迹及号：去掉对角 coboundary 后 $C(s)_{12}=v,\ C(s)_{21}=v'$。$\operatorname{tr}(C(s)\rho(s))=B_s v+A_s v'$，而 $C(s^2)_{12}=v+(A_s/B_s)v'$，故实际 $d_\ell=B_s c_{\rm phys}(s^2)$。这既付清 (5) 的单一比例，也证明改变 Frobenius 代表不影响同一个 trace。没有 $1/2$，也无外系数 Frobenius。

记 $\mathbf b_1=0$，以 $(a_\ell+\epsilon b_\ell)$ 的二维 Euler 多项式、常数行列式 $\ell^d$ 生成 $\mathbf a_N+\epsilon\mathbf b_N$：素幂用二阶递推 $\mathbf h_{\ell^r}=(a_\ell+\epsilon b_\ell)\mathbf h_{\ell^{r-1}}-\ell^d\mathbf h_{\ell^{r-2}}$，互素指标相乘。则所有 $(N,6p)=1$ 有
$$
                            a_N(A_w)=c_*\,\mathbf b_N,\qquad c_*\in O^\times.      \tag{6}
$$
整奇投影还在所有 $3,p$ 倍槽为零。$c_*$ 有同一个可校准的剩余：取 (1) 的 $\ell_0$，$\bar c_*=\bar a_{\ell_0}(A_w)/\bar{\mathbf b}_{\ell_0}$，分子由 R1674.(4–5)、R1630.(9) 的原 $-\!D_*(1-b^3)$ 与 $u_g$ 标度给出。

(6) 也给所有偶槽，包括 $1\le j\le p-1$ 内的坏二槽。具体在权 $L$ 的完整 H₆ 负 graph cusp 模中取未知 $F^{\rm ray}$，让其奇系数等于 $\mathbf b_N$，$3,p$ 倍的奇次数指定为零。存在性来自 (6) 的整个 $c_*^{-1}A_w$。唯一性及有限窗口如下：变量 $z$ 下 $\mathsf O F$ 是同级 36 尖形式；级指数 72，模 $p$ Sturm 界 $6L$。若该界之内奇槽全零，则模 $p$ 有 $\mathsf O F=0$。原 $T^3$ 固定与非平凡 graph 自然三角色矛盾（R1687 §5），故 $F=0\bmod p$。整格本原，除 $p$ 再作一次同论证得模 $p^2$ 唯一。同样可在任一整基的这些行中取一个模 $p$ 满秩方阵，作单位主元线性求解，连同所有副 cusp 的相位由原 graph 固定。原整模换基不影响答案。于是有新的全局式
$$
 H_1^{2p}\Theta_{\rm phys}(\mathscr I w)=u_g\,c_* F^{\rm ray}
                       \pmod {p^2},                                   \tag{7}
$$
其中 $F^{\rm ray}$ 已可由原固定权四的比角色和两层平滑射线单位、有限 Sturm 窗逐项构成。不假定负向量为 CM 特征向量，也没有把 $\chi(s_\ell)$ 当作可从 $\chi(q)=0$ 相除的数。

## 5. 在指定有理盘读两端及公分子

在 R1687 §8 的深分支另假设 $l\ge2,\ t\ge l+2,\ v_p(c_h)\ge2$ 且 R1674 的两行 $(b_1/p^l,-b_0/p^l),(b_3,-b_2)$ 行列式为 $W$ 单位。则 $g,w$ 各自有 $\mathcal M+p^2P$ 的代表。这只在该精度、该深支成立。可把两条完整物理输入分别以单位 $u_g^{-1},(u_gc_*)^{-1}$ 归一；记其指标为 $i=1,2$，对应已明确的
$$
 F_1=F_L,\qquad F_2=F^{\rm ray}.
$$
若换平滑或更换 $\mu_{p^2}$ 的基，第二整行整体乘单位。原两行回代时仍应乘回 $\operatorname{diag}(u_g,u_gc_*)$。但在两行都于原剩余 $w_0$ 消失的前提下，不必另求 $c_*$ 的未知 $1+pW$ 部：若一个实际输入乘 $1+pa$，其低层 Hensel 常数只新增 $\bar a\,R_0(w_0)=0$。这里先在整向量上同时缩放首层和下一层，不能只在 $\chi(s_\ell)$ 或某个 SS 项上删除一个 $p$ 位。

具体取 R1678 的原 cusp 和 CM 核。在 $i$ 行用其已定约化标度取 $T_i=\mathscr D^{-1}S_i$（有实际 $3\bar d_\zeta\epsilon\gamma^2$ 及 $\ell_A$），任选一整提升 $\widetilde T_i$，使用原 literal companion $\Theta_H(\widetilde T_i)$。R1673/78 的完整变参考抵消保证可用此选择。用 $[R^j]H_1^{2p}$ 的全尖恒等后设
$$
 h_{ij}=\overline{\frac{[R^j](F_i-\Theta_H(\widetilde T_i))}{p}},
 \qquad
 N_i=-\bar K_\diamond
 \left\{\overline{\frac{\tau(\mathscr D\widetilde T_i)}p}-B_\star(T_i)
                       +\sum_{j=1}^{p-1}\omega_j h_{ij}\right\}
       +G_{\star,i}.                                                  \tag{8}
$$
每个 $h_{ij}$ 的分子由 (7) 或 R1687.(17) 的真实首中心逐项可除。$\tau/p$ 依 R1673 在给定共同根处对每个**完整** whole 代表取值，两个原输入属于 $\mathcal M+p^2P$ 正够此窗，不能逐项在 SS 内或先在 $\mathcal R/p$ 内除 $p$。$\omega_j$ 包含原两臂、三个 CM 及全部 fine cusp 收缩。$G_{\star,i}$ 是 R1651.(18)/1683 的整个 $v_2/h^{p+1}$、两个 GH 周期、临界/上尾与共同坐标改变量。这里它作用到 $i$ 的原归一输入；没有将之换成裸 CM 端值。

令 $D_i$ 是同一归一的 R1674 §3 原 Abel 多项式在原 $w_0$ 的导数（用 R1676 的 $y=-3A_1^6w$ 及同一坐标标度）。这两个实际测试的完整首位条件就是
$$
    hD_1+N_1=hD_2+N_2=0\quad\text{对同一个 }h\in\mathbf F_p .       \tag{9}
$$
若所选 $W$ 单位使单行数值移入剩余扩域，(9) 仍只允许同一个有理 $h$。R1685 的实际算术下降用于原饱和格而不是任意坐标；有非零导数时须 $D_1N_2-D_2N_1=0$ 且从任一非零导数所得 $-N_i/D_i$ 属 $\mathbf F_p$，两导数皆零时须两 $N_i$ 皆零。现在 (8) 的**两列** Fourier 数据分别来自明确的理想 theta 及明确的射线 Kummer 符号，而非待定的除 Hecke 系数；其他各项仍须按同一物理参考合计。在 P3 分支代入 $S_w\propto-\chi^{-1}D(r)(1-b^3)$ 时 $r=[H^{-3}]_{<k}+\rho_1X^k+\rho_2X^{k+1}$ 及 P2 的完整尾仍保留。这里没有算出一般指定根处 (9) 必不相容。浅支 $t=l$、$t=l+1$、$l=1$ 或 $v_p(c_h)=1$ 时不能先作这种独立除法；R1674.(2),(8–9) 里的 $e,L\jmath v,L^3\jmath v,g_2,w_2$ 与相应整 $b_i$ 仍按原式处理。若仅 $t=1$ 连 (1) 的惰性 $\eta$ 项也保留。

文献：[Weston，Theorem 1、5.4](https://arxiv.org/pdf/math/0212091)，[Rouquier，Théorème 5.1](https://www.math.ucla.edu/~rouquier/papers/carcar.pdf)，[Rubin，AWS Remark 9.7 及其明引的原定理](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47)，[Oukhaba–Viguié，Rubin 有限 Gras 定理的适用域与忠实有理角色指数，§1–3](https://arxiv.org/pdf/1102.0903)，[Viguié，有限射线平滑值定义及范数，§3](https://arxiv.org/pdf/1103.1125)。实际整格、角色、Hasse 清极与 Abel 读数的全部规范见 R1268、1269、1580、1630、1666、1672–74、1678、1683、1685、1687。


## 独立审计

global 对 §§1–2、4–5 独核，并补要求的真实逐支升权交换；O2 专核 §3 的满椭圆单位群、两层范数与 §4 的 Kummer 方向。root 全文核验最终冻结稿，并亲读 Weston 的无阻性定义、Proposition 2.2 和 Theorem 5.4，Rouquier Theorem 5.1 及 Corollary 5.2，Rubin AWS Remark 9.7，Oukhaba–Viguié 引言中的有限 Gras 适用域及 Remark 4.3，Viguié §3 的完整定义和 (3.1)。原 Rubin 1991 DOI 此次直开不可用；未声称此次重读原刊，所用定理的角色、次数条件和满群等号由上述已读文本逐项核对。

$H^2=0$ 的量词始终是固定权四新形式及固定 $S_0$ 的所有充分大 $p$；R1607 的全素数真线结论不能单独删掉此处的 $H^2$ 例外。手核从模 $p$ 短正合到自由秩一 $W/p^2$ 模、$\vartheta=\omega/\lambda$ 的反投影、只除 tame 次数的全层求和、限制核仅具 $\bar\omega$ 角色、唯一整下降以及交换子中的正号 $1-\lambda(\tau)$。从 Kummer 到 trace 没有漏因子二，也没有反除带 $p$ 的剩余度。

两列的单位规范同时作用于完整物理输入和 companion；只有在给定共同首根处，未知 $1+pW$ 比例的贡献才消失。全部全尖恢复、原两臂/CM/SS/临界高尾和零导数条件保留。全局自由秩一以及有限可恢复性均不代替指定根处的楔积非零。全文纸证，无数学程序；O0–O6 仍 OPEN。
