# R1802　原 literal companion 在十二尖的积分、SS 节点重构与全部好 Hecke 真实第一位

**可信度：已证明（下文明确前提内）；Serre 一致性主问题尚未解决。**

2026-12-01。沿 R1268、1630、1666、1678、1699、1796、1799、1800 的同一原格与标记，纸证。写 $p=6k-1\equiv11\bmod12,\ n=k-1,\ m=3k-1,\ O=W/p^2,\ \kappa=W/p$，$b^3+v^3=1,\ B=b^3,\ r=v^3,\ h_F=vA,\ A=bP(B)$，$e_\eta=\eta^2,\ R_6=q^{1/6},\ d=d_{\rm T}$。以下在完整 $\Gamma(6)$ good 模型各真 Weil 组件运算；用完备图的 prime-to-$p$ étale 盖拉回 Fermat 函数。令 $V_O=O[B]_{\le n}\oplus b^2O[B]_{\le n-1}$，两分量仍用原 natural deck。

## 1　同一整格的线性规范与可分离的两种校正

对 $\widetilde T\in V_O$，R1796.(3–7) 给唯一 $\iota^\circ(\widetilde T)\in P_{\rm pure}/p^2$，其物理首中心为 $\mathscr D\bar T$ 且相对这个整参考的 $Z$ 可被 $A$ 整除。具体从任意给定提升扣掉 $p\Omega_{U_Z}$，$U_Z=\operatorname{rem}_A(-Z/(rA'))$。在 $pP_{\rm pure}$ 内，此唯一性就是 $A\mid\mathscr K(V)\Rightarrow V=0$，其中 $\mathscr K(V)=r(AV'-A'V)$，$A,rA'$ 互素且 $\deg_b V<\deg A$。物理式和整参考同时作线性组合仍满足这两个条件，故 $\iota^\circ$ 是 $O$-线性；它模 $p$ 为原纯格同构，故整地是同构。特别 $\iota^\circ(\widetilde T+pV)-\iota^\circ(\widetilde T)=p\Omega_V$ 模 $p^2$。记 $Z^\circ_T=P(B)(B J_+(B)+b^2J_-(B))$，各度 $\le n$，由 R1796 的全内 SS 与三 CM 端确定。$Z^\circ_T$ 只随剩余 $T$ 线性变化。

记 $\mathcal C_X=(d e_\eta)^{2p}\Theta_{R_6} X$，其中 $X$ 为全 fine 曲线的 weight-zero 函数，$\Theta_{R_6}=R_6\partial_{R_6}$。下式分别是 R1678.(12),(22) 的同一真实截面：
$$
 \Theta_{\rm phys}(\iota^\circ(\widetilde T))
   =\Theta_H(\widetilde T)+p\,\mathcal C_{vZ^\circ_T},\qquad
 \bar\Theta_{\rm phys}(\Omega_V)=\mathcal C_{v\mathscr K(V)}
       =12(d e_\eta)^{2p+2}rA\,\mathscr DV.                                      \tag{1}
$$
$\Theta_H$ 用 R1678.(4),(11) 的 literal $\mathcal A,\widetilde E$，包括 SS 上的 $p$ 倍极；它是 $O$-线性的有理截面。这里只在给定的 $p$-flat 格合并后取模 $p^2$。两个 $X$ 的极只在真尖且阶 $<p$，因为 R1678.(8) 的两臂界分别 $p-1,p-2$。

对任意这样的 $X$ 置 $H_X=(de_\eta)^{2p}X$。它是权 $2p$ 尖形式；$e_\eta^2$ 在每个宽六尖恰一阶零。约化后 $\Theta_{R_6} H_X=\mathcal C_X$。以权二微分的同一 Tate 字典相除，可逐字算得
$$
 12\,(H_X/\operatorname{Ha}^2)\,dR_6/R_6
       ={X\,db\over v^4 A^2},\qquad
 12\,(H_{vZ}/\operatorname{Ha}^2)\,dR_6/R_6
       ={Z\,db\over rA^2}.                                                  \tag{2}
$$
这记号在尖表示 weight-two 截面的对应微分；底曲线的常数由 $3db/v^2=36d^2e_\eta^2\,dR_6/R_6$、$\operatorname{Ha}=(de_\eta)^{p-1}vA$ 给出。对 $\mathscr K(V)$，第二式是 $d(V/A)$。对 $Z^\circ_T$，它在全部实际 $A=0$ 及 $r=0$ 至多简单极、无穷正则，见 R1796.(4)。在 $r=0$，以 $v$ 为参数、$db=-v^2dv/b^2$ 使用 (2)，第一式在 $v=0$ 有非零二极系数当且仅当 $X(c)\ne0$。因此一份至多简单极的 weight-two 微分所对应的 $X$，在每个这样的 $c$ 准确取零。

作为同一标记的核对，在原 $R_6$ 尖设 $U_p$ 为只取 $pj$ 槽的相对算子。对全部 $Z=\mathscr K(V)+Z^\circ$ 有 $U_p^2 H_{vZ}=H_{vZ^\circ}$ 于剩余展开。确实 $\operatorname{Ha}=1$ 于 Tate 展开；(2) 中的 exact 项第一次 Cartier 即消，简单极项由同一 $b$ 线上的各 $\alpha\in\mathbf F_{p^2}$ 的 $db/(b-\alpha)$ 按外系数线性合成，在无穷正则，共做两次 Cartier 即原值。三 CM 与 $b=0$ 均包含。$b(R_6)$ 与所选 tame 标记在 $\mathbf F_{p^2}$：可用 $j=6912B(1-B)$ 和原 $c_\infty^2=-6912,\ r_\infty^3=c_\infty^{-1}$ 逐项反演，$c_\infty^{p-1}=-1,\ (p+1)/3=2k$ 为偶，渡到立方根仍在该域。故上述相对运算未对 $W/p$ 的外测试系数施 Frobenius。这个核对不需要向源增加到 $p^3$ 的物理提升。

在 R1799 的负有限奇数组格 $E_O$ 上还有一个无 $y$ 的整读法。原纯负数组模 $p$ 的像为 (1) 的 $\mathcal C_{v\mathscr K(V_-)}$，和全部 $\mathcal C_{v b^2P J}$ 的数组的和为直和。R1699 的奇槽整左逆先恢复两者所属的 $C_-(B)$ 再恢复相应完整截面：这里 $\mathcal C$ 在原函数域的解只差常数，因为极阶界 $<p$ 且导数为零即 $p$ 次函数；两个被比较的 $vZ$ 都在 $v=0$ 为零。由 $A\mid \mathscr K(V_-)$ 的唯一性遂得直和。先选剩余左逆在第二空间为零，任意整升为 $P_{\rm raw}$，再置 $P^{\rm can}=(P_{\rm raw}\mathcal U)^{-1}P_{\rm raw}$。约化为同一左逆，$\mathcal U$ 仍是原 physical 奇数组。因此 R1799.(5) 的整个 $s^\circ=P^{\rm can}H^\natural\bmod p^2$，以及 $(\mathcal U(s^\circ)-H^\natural)/p={\boldsymbol c}(J_T)$；不同符合该条件的左逆给同一 $s^\circ$。下节直接绕过 $\mathcal U$ 未知整位，恢复实际 Hecke 矩阵本身。

## 2　从整 companion 差重构每个实际好 Hecke 矩阵

令 $(N,6p)=1,\ w=2p$，$C_{N,j}^{\rm ret}=\chi_N^{-1}r_0^{\epsilon_N}C_{N,j}$，在比较两个权时保持同一 $\chi_N$ 和原回程。定义 $M_N=(\iota^\circ)^{-1}\mathsf H_N\iota^\circ$ 于 $V_O$。其约化已由 R1257、1630 给出；也可将 $C_{N,w+2}^{\rm ret}\bar\Theta_H(T)$ 依 (1) 除去 $12(de_\eta)^{w+2}rA$，在原 pure 首中心同构中唯一反解 $\mathscr D$。给定任意整 $\widetilde T$，选任一正确角的 $\widetilde U$ 提升 $\bar M_N T$，定义
$$
 \Delta_N(\widetilde T,\widetilde U)=
 \overline{(C_{N,w+2}^{\rm ret}\Theta_H(\widetilde T)
                            -\Theta_H(\widetilde U))/p}.                   \tag{3}
$$
原截面是在 $p$-flat 亚纯格上整地作差；其可除性由刚列的约化恒等式。更强地，$\Delta_N$ 是权 $w+2$ 的全纯尖截面。证明并核其规范如下：暂记实际 $M_N\widetilde T=\widetilde U+p b_N$，将 (1) 用于源、靶，代 R1630.(6–8) 的完整 physical 等式，即 R1678.(23)，得到
$$
 \Delta_N=\mathcal C_{v\mathscr K(b_N)}
          +\mathcal C_{vZ^\circ_{\bar M_NT}}
          -C_{N,w+2}^{\rm ret}\mathcal C_{vZ^\circ_T}.                    \tag{4}
$$
(4) 的每项都是真全纯尖截面。这里的 $b_N$ 是要读取的首数字，并未用于 (3) 的计算。

对每个 Fine 尖的全展开，原通常 Hecke 的各除数分支逐系数给
$C_{N,w+2}^{\rm ret}\Theta_R H=N\Theta_R C_{N,w}^{\rm ret}H$ 作为展开等式。特别对素数 $\ell$ 的两个分支，左边给 $\ell j\,a_{\ell j}$ 及 $\ell^{w+1}(j/\ell)a_{j/\ell}$，与右边逐一相同；一般的原除数和或好素数幂递推保持此式。同步处理各真实六基/Weil 组件与 $R\mapsto\zeta_6^{j_0}R$。剩余权 $w\equiv0\bmod p$ 时 $\Theta_R$ 是相应权 $w+2$ 的模算子。整权要使用 Serre 导数 $D_w=\Theta_R-pE_2$，因为 $\Theta_R e_\eta/e_\eta=E_2/2$。在同一实际尖准确有
$$
 C_{N,w+2}^{\rm ret}D_w H-N D_w C_{N,w}^{\rm ret}H
 =p\{N E_2 C_{N,w}^{\rm ret}H-C_{N,w+2}^{\rm ret}(E_2 H)\}.             \tag{5}
$$
右边是整展开的合计；不将单独的 $E_2H$ 当成全纯模形式搬过其它尖。(3) 直接对完整 companion 施原 Hecke，因此包括一切这种首位返回。式 (4) 右边已经在模 $p$，此处才用权增二的 $\Theta_R$ 交换式。

若 $X=vZ^\circ_T$，置 $X_N'=(de_\eta)^{-w}\,N C_{N,w}^{\rm ret}H_X$ 于相应全 fine 组件，仍以同一 Hodge 平凡化作商。它有限开正则、各真尖极阶 $\le p-1$，且
$$
                 X'_N(x)=0\qquad(\operatorname{Ha}(x)=0).               \tag{6}
$$
这不要求模 $p$ 全纯尖形式在 supersingular 点消失。证明是将 $H_X$ 除以 $\operatorname{Ha}^2$ 后用 (2)。所得 weight-two 微分在全部标记 SS 及 CM 只有简单极。对好 $N$ 同源，Hasse 在指定微分框满足 $\lambda^{p-1}h_t/h_s=1$ 于普通稠密开，故作为有理截面，
$(C_{N,w}^{\rm ret}H_X)/\operatorname{Ha}^2=C_{N,2}^{\rm ret}(H_X/\operatorname{Ha}^2)$ 模 $p$。右边对应微分的 pull--trace，可能的整归一单位不改变极阶。有限内部两个投影在 full fine 层均 étale，因为 $N$ 与 $6p$ 的所需互素条件、巨细标记 rigid、核的阶素于 $p$；所有 SS 在好同源下仍 SS。故 pull--trace 不会使 simple 极变为 double。回到左侧，KS 在有限开是微分的无零平凡化，$\operatorname{Ha}$ 在 $vA=0$ 取得简单零，乘回 $\operatorname{Ha}^2$ 得 (6)。也可直接在 (2) 以 $b-\sigma$ 或 $v$ 作局参核该一阶消失。标记自同构 $r_0$ 同样运输全体 SS，未要求它固定每个点、或固定 $b,v$ 各自。

实际计算 (3) 后，在全 fine 曲线找有理函数 $X_N$ 满足
$$
 (de_\eta)^{2p}\Theta_R X_N=\Delta_N,\qquad
 (X_N)_\infty\le(p-1)\sum_{\rm fine\ cusps}[\mathfrak c],
 \qquad X_N(c)=0                                                        \tag{7}
$$
其中末项在每个 Weil 组件取一条原已标记的 $v=0$ 点及其一个 fine 点。存在性由 (4–6) 直接给：用
$$
          v\mathscr K(b_N)+vZ^\circ_{\bar M_N T}-X'_N
$$
即可，且末点三项均零。若两个解之差导数为零，它在几何光滑曲线上是 $p$ 次函数；每个极的阶于是是 $p$ 倍，而允许的阶小于 $p$，所以差为常数，再以 $c$ 定为零。若需一项有限构造，只取各组件十二个宽六尖的 $\Delta_N$ 系数 $1,\ldots,p-1$：在各同步尖除 $(de_\eta)^{2p}$，读全部负 Laurent 项，$R\partial_R$ 对次数 $-j,\ 1\le j<p$ 的逆为乘 $-1/j$。以这些主部在规定 Riemann–Roch 空间解线性方程，再用一个 $c$ 值锁定常数。给定这些有限数据能唯一恢复已存在的解，故不需要用 $b_N$ 或 $J_T$ 反过来构造它。此处同步搬运的不变微分与 $\Theta_R$ 的共同标度取 R1678.(9–14)，各标记的 $d$ 不能各自丢掉。

在实际 $A(\sigma)=0$ 点取任一已运输 $v_\sigma^3=1-\sigma^3$ 的 fine lift。由 (4–7)，$X_N$ 在该点的第二、三项都为零，而 $\mathscr K(b_N)(\sigma)=-r_\sigma A'(\sigma)b_N(\sigma)$。所以实际标记整算子是
$$
 \boxed{\quad
 M_N\widetilde T=\widetilde U+p\,b_N,\qquad
 b_N(\sigma)=-{X_N(\sigma,v_\sigma)\over v_\sigma^4 A'(\sigma)}
       \quad(A(\sigma)=0),\qquad \deg_b b_N<\deg A.\quad}               \tag{8}
$$
这里 $b_N$ 从给定单根的全 Lagrange 插值取得。端 $\sigma=0$ 仍读 $A'(0)=P(0)$ 与 $v_\sigma^3=1$，不能删去。其值不依在固定 $b$ 上所选的三支，因 (6) 完整消去了另外两项，而第一项与分母有同一 $v_\sigma$ 相位。没对测试外系数作 Frobenius。改变 $\widetilde U\mapsto\widetilde U+pV$ 则 $\Delta_N$ 减 $\mathcal C_{v\mathscr K(V)}$，(7) 的 $X_N$ 减 $v\mathscr K(V)$，故 $b_N$ 减 $V$；(8) 的整输出不变。式 (3),(7–8) 只用 literal Hasse 和真实 good level 对应及有限 Riemann–Roch 读取，不调用输入在拆分点的首位、未知整 Hecke 矩阵或一个需要先知道 $J_T$ 的成对方程。

## 3　原两列 $\Gamma$ 的完整第一位在 whole 上的实际替换

在 $\iota^\circ$ 坐标取整同质尖泛函 $\ell_H(\widetilde T)=a_1(\Theta_H(\widetilde T))$。由 (1)，它和 $a_1(\Theta_{\rm phys}(\iota^\circ(\widetilde T)))$ 模 $p$ 是同一个原尖泛函，包括 R1630.(14a–c) 的同一物理尺度。凡用原 $\ell_\ast$ 则一起乘 $c_{\rm cal}$，再同步运输 $G_\star$；此处两行均不乘。按 R1268.(7),(15–17)，任一这样的整同质提升与物理提升相差唯一的 $1+p a,\ a\in\mathbb A^{\rm ev}/p$ 的作用（在 $O$ 比较，可以先任作 $W$-线性提升）。准确地，R1268.(7–11) 在全秩 $2n+1$ 的 $X\oplus Y$ 上给 $\mathbb A\simeq\Lambda^*$。R1268 §4 由全检测行不可能共同杀 $\ker\bar Q$ 证明齐次 $a_1$ 在原 CM 线上非零；(15–17) 再给 $X=\mathbb A^{\rm ev}e,\ Y=\mathbb A^{\rm odd}e$，及任意另一个同质提升的 $e'=ue$。两提升已在同一 $\iota^\circ$ 标记中，必要时先用原 deck 投影作齐次 $W$ 提升。故先在包含 CM 的全格上取唯一 $u\in1+p\mathbb A^{\rm ev}$，再移动同一个 $u$ 过每个 good Hecke 行，适用于两个实际臂。对每一条 individual pure 输入的一条 Fourier 槽，不把这个单位置一。

记 $\rho_N^\pm(\widehat y)$ 为 R1699.(11–13) 的两列整权，各自只用已规定的奇下标。对 $(N,6p)=1$ 仍写 $\alpha_N=\chi_N\zeta_6^{-j_0\epsilon_N}$，故
$\alpha_Na_1(C_{N,w+2}^{\rm ret}H)=a_N(H)$ 于指定尖，使用 R1257、1630 的原组件。这只是 odd $N$ 的相应已匹配 deck；容易混淆的正负数组不得交替另选 $a_{\ell_0}=1$ 归一。在同一尖 $H_1^{2p}=1\bmod p^2$，清极升权没有额外 Fourier 槽。若 $p\mid N$，原 $\Theta_{\rm phys}$ 的该项属于 $p^2$ 由 R1666.(3)；(1) 的 $\mathcal C_{vZ^\circ_T}$ 是剩余 $\Theta_R H_{vZ^\circ_T}$，其 $pj$ 项全零，故 $\Theta_H$ 的同项也属于 $p^2$。因此下列需要 $M_N$ 的求和只取好 $N$，并未丢失一个未知坏位首数字。

对 (3) 置
$$
 o_N(T)=a_1\{\Delta_N-\mathcal C_{v\mathscr K(b_N)}\}
       =a_1\{\mathcal C_{vZ^\circ_{\bar M_NT}}
                           -C_{N,w+2}^{\rm ret}\mathcal C_{vZ^\circ_T}\}.
                                                                            \tag{9}
$$
第一式由 (3),(7–8) 确定，不需重构任何 $J$；$\widetilde U$ 改 $pV$ 时两项同减，故无歧义。参考 $\widetilde T$ 改 $pV$ 时，对应 $C_N^{\rm ret}\bar\Theta_{\rm phys}(\Omega_V)=\bar\Theta_{\rm phys}(\mathsf H_N\Omega_V)$，因此 (9) 仍同值。由 (1),(3),(8)，单位尺度准确是
$$
 \alpha_N\ell_H(M_N\widetilde T)
          = a_N(\Theta_H(\widetilde T))-p\alpha_N o_N(T)\quad\bmod p^2.
                                                                            \tag{10}
$$
左边是真实整 Hecke 在已换尖泛函上的首位。也可以用一次 $p^2$ 槽读 (9)：$o_N(T)=a_{p^2}(H_{X_N})$。事实上 (4),(7) 的分拆中 $U_p^2$ 杀掉 $H_{v\mathscr K(b_N)}$，固定其余两项。最后一项是 $N C_{N,w}^{\rm ret}H_{vZ^\circ_T}$；两次取 $p$ 槽与好 Hecke 交换，因为所有除数支的下标只乘除 $p$ 的单位，$p^2=1\bmod6$，常数和 $r_0$ 次方根同步保留。$a_1(\Theta_R H)=a_1(H)$。若不用 (7) 的常数规范，增加常数所给 $e_\eta^{2p}=(\eta^4)^p$ 的 $p^2$ 系数仍为零：权二 $\eta^4$ 的底曲线微分是原 $j=0$ supersingular Fermat 的不变微分之拉回，Cartier 杀之。这个较高 Fourier 槽是**剩余 primitive** 的系数，不是对 $\Theta_{\rm phys}$ 的模 $p^3$ 或 $p^4$ 读取；(8) 无须使用它。

令 $T$ 的约化位于 $\bar{\mathcal M}$，保持同一非零有理共同首根 $\widehat y=[y_0]$。$\iota^\circ(\widetilde T)$ 本身可以不在 whole。将 (10) 按原 $\rho_N^\pm$ 整求和，得到规范 pure 输入的真实总行
$$
 \mathfrak J_y(\iota^\circ(\widetilde T))
       =\mathfrak J^q_y(\operatorname{array}\Theta_H(\widetilde T))
        -p\,O_y(T),\qquad
 O_y(T)=\sum_{\pm,N}\bar\rho_N^\pm(y_0)\bar\alpha_N\,o_N(T_\pm).
                                                                            \tag{11}
$$
这里 $\mathfrak J_y^q$ 对混合输入表示按两原角和两套权合并。(11) 的理由需要这个 whole 量词：将 (10) 的左边换回真实物理尖泛函，完整权和只差 $p$ 倍的 $\bar{\mathfrak J}_y$ 施于同一个 $aT$，$a$ 是上面的 even 真 Hecke 元。由 $\bar T\in\bar{\mathcal M}$、even 稳定性及共同首根，此值准确为零。没有假设其中任一项 $\ell_H(M_N\widetilde T)$ 等于物理尖读数。合 R1799.(5–6) 另得 $\mathcal A_\star(Z_T^\circ)(y_0)=-O_y(T)$ 在这个真实约化子空间成立。

现在取实际整 $\Omega^\sharp=\iota^\circ(\widetilde T)+p\,\Omega_V\in\mathcal M\bmod p^2$，其中 $V$ 是由原 whole 提升确定的两臂首补。由 (11) 得
$$
 \boxed{\quad N_y(\bar\Omega^\sharp)=-\bar K_\diamond
       \{\overline{\mathfrak J_y^q(\Theta_H(\widetilde T))/p}
                               -O_y(T)+\bar{\mathfrak J}_y(\Omega_V)\}
                       +G_\star(\mathscr DT).\quad}                      \tag{12}
$$
原整和在 $I$ 范围内先合后除 $p$；(11) 说明所列 pure 参考和在当前指定输入也是 $p$ 倍。共同导数只许同一 $\delta\in\mathbf F_p$，一般输入仍比较 (12) 与 $-\delta D$，原 $u_\ell w_0D$ 随同一盘运输。非主 $I$ 时，(12) 使用已存在的实际提升，其 $V$ 不从 $\bar{\mathcal R}$ 自由选择。换 $\Omega^\sharp$ 加 $p\mathcal M$ 不改全行。

若满足 R1796.(13–15) 的可提升条件，包括全活跃 $I=\mathcal R$ 分支，则可取真实固定点行
$\lambda=\mathcal L_2\mathsf H_a+b_g\mathscr B(g,\iota^{-1}\,\cdot)$
使 $\bar\lambda=\bar{\mathfrak J}_y$ 且 $\lambda|_{\mathcal M}=0\bmod p^2$。这是另一用途的 $a$，取 R1796 的规定偶元及真实整提升。对 R1800 的纯负 whole 约化，CM 配对项在 $\iota^\circ(\widetilde T)$ 整为零。写 $M_a\widetilde T=\widetilde U+p b_a$，以该 $a$ 的有限实际 even Hecke 组合在 (8) 中计算（同一 $O$ 系数）。则 (12) 的最后一个括号项准确为
$$
 \bar{\mathfrak J}_y(\Omega_V)=-\overline{\lambda(\iota^\circ(\widetilde T))/p}
   =-\overline{\mathcal L_2(\iota^\circ(\widetilde U))/p}
       -\bar{\mathcal L}_2(\Omega_{b_a}).                              \tag{13}
$$
$\bar U=\bar M_a T$，第一项的整除由 $\bar T$ 是该共同根的真 whole 约化给出。原 $\mathcal L_2$ 是 R1608.(2),(7–10) 的 complete fixed-$P$ 读数，对这个确定的规范输入使用原 $F=\nu_{\rm ord}$、全部 SS/三 CM 等深静态、两个 normal 高位及 $1/2,1/6$ 真 trace。特别若 $\bar M_aT=0$，可取 $\widetilde U=0$，(13) 只留下 R1233 的首层 $-\bar{\mathcal L}_2(\Omega_{b_a})$；一般输入仍须原固定点的首位。此处没有用某个小秩算子推定 R1800 六列的分离组合就落在这个核。

R1800 的两条指定组合中，(12) 的第一项已是固定 $\sum e_j(y_0)\partial_u M_j(0,y_0)$，此次 (3),(7–11) 又计算了此前必须经真实两 $\Gamma_\pm$ 首位或 $J_T$ 才取得的普通修正。在 (13) 适用时正 $p$ 补可回到同一实际 fixed-$P$ 周期。$G_\star$ 始终是 R1794.(6–11) 的两个完整 GH 括号、临界和两次同号上尾。本文尚未证明在给定根两条 (12) 至少一条非零，也没有由求出有限 Hecke 矩阵推定未知的 period 理想本原。


## 4　整全纯原函数直接给出 (7) 的同一个输入

令 $w=2p$ 并保持 literal $\mathcal A$。对指定整参考定义
$$
 W_{\widetilde T}=r(\mathcal A\widetilde T'-\mathcal A'\widetilde T),
 \qquad H^0_{\widetilde T}=(de_\eta)^w vW_{\widetilde T}.
$$
$\deg_b\mathcal A=m-1$，两臂的 $\deg_b\widetilde T$ 分别至多 $m-2,m-3$。故 $vW_{\widetilde T}$ 在各真尖的极阶分别至多 $p-1,p-2$，有限开正则。乘 $(de_\eta)^w$ 后得到原 fine 层的整全纯尖形式。在剩余尖，(2) 给 $12(H^0_{\widetilde T}/\operatorname{Ha}^2)dR_6/R_6=d(T/A)$。

设 $H_1=(de_\eta)^{p-1}v\mathcal A$ 为原标记整 Hasse。R1678.(4),(9),(11) 给下列逐项整亚纯等式：
$$
 \Theta_H(\widetilde T)
    =D_{2p}H^0_{\widetilde T}
        -\frac p m\{\Theta_{R_6}\log(v\mathcal A)\}H^0_{\widetilde T}
    =\Theta_{R_6}H^0_{\widetilde T}
        -\frac p m\{\Theta_{R_6}\log H_1\}H^0_{\widetilde T}.             \tag{14}
$$
确实 $rW'_{\widetilde T}-b^2W_{\widetilde T}
=r(\mathcal A\mathscr D\widetilde T-\widetilde T\mathscr D\mathcal A)$，而
$\Theta_{R_6}\log(v\mathcal A)=12(de_\eta)^2(r\mathcal A'/\mathcal A-b^2)/v$。
第一式因而含完整 $\widetilde E=\mathscr D\mathcal A/p$ 和原二次 Hasse 项。第二式用 $p-1=2m,\ \Theta_{R_6}\log e_\eta=E_2/2$。这里 $d\log$ 的商按有理函数求导，不需要选择对数。各实际宽六 Tate 框中 $H_1\equiv1\bmod p$，其对数导数的全部展开系数都在 $pW$ 内。故 (14) 给
$\Theta_H(\widetilde T)\equiv\Theta_{R_6}H^0_{\widetilde T}\bmod p^2$ 于各同步尖。有限 SS 上的 $p$ 倍简单极仍由 (14) 的有理表达保留；这不是把整权通常导数单独当成模形式。

对 (3) 的同一 $\widetilde U$，定义整权 $2p$ 尖形式
$$
 {\cal W}_N=N C_{N,2p}^{\rm ret}H^0_{\widetilde T}-H^0_{\widetilde U}.
$$
各尖逐分支的 Hecke 系数恒等式和 (14) 给 $\Theta_{R_6}{\cal W}_N\equiv0\bmod p$。把 $\bar{\cal W}_N$ 除以 $(de_\eta)^{2p}$，因后者约化为 $p$ 次，所得函数的导数为零，极只在真尖、各阶 $<p$。故它在每个几何组件为常数。此常数本身为零：$\operatorname{Ha}$ 在各真尖约化为 1；(2) 的 $d(T/A)$ 是 exact，做一次 Cartier 为零。(6) 前使用的同一好对应在除去 $\operatorname{Ha}^2$ 后为 weight-two 微分的 pull--trace，pullback 和可分 trace 保持 exact，原标记回程也保持 exact。因而 $\bar{\cal W}_N/\operatorname{Ha}^2$ 所给微分的 Cartier 为零。相反每个同步尖的 $(de_\eta)^{2p}$ 约化为非零常数倍 $(\eta^4)^p$，取 $p$ 槽为非零常数倍 $\eta^4$，首系数为单位。以相对算子读取时外系数保持不动。这就在全部组件证明了 ${\cal W}_N\equiv0\bmod p$，故可先整除再约化；仅有首导数为零不足以作这一步。

现在于对应的各实际组件写
$$
  Y_N=(de_\eta)^{-2p}\overline{{\cal W}_N/p},
       \qquad X_N=Y_N-Y_N(c).                                           \tag{15}
$$
同权整尖格的 $p$-flat 性保证该商由原输入模 $p^2$ 唯一确定。其有限开正则，真尖极阶 $<p$。用 (14) 比较完整尖展开，得 $(de_\eta)^{2p}\Theta_{R_6}Y_N=\Delta_N$，两侧约化为同权的截面，故由 $q$-展开原理在整组件成立。(15) 准确满足 (7) 的三个条件。因此只需求同一整好权 $2p$ 对应作用于上面的显式 $H^0$，再于标记节点与 $c$ 相减，即在 (8) 得到实际 $b_N$。模 $p$ 消去的是整截面，故也可在任一相容的整点提升上将 ${\cal W}_N$ 评价后合计除 $p$；先对单条同源项除 $p$ 则没有根据。(9) 中的 $p^2$ Fourier 槽仍可从该 $Y_N$ 取，减去的常数已在 §3 校验。整 Serre 项 (5) 在 (14) 是由原 Hasse 导数补偿后才容许上述全展开替换。

(14) 也作用于任一真实 $\Omega\in P_{\rm pure}/p^2$。以 R1673.(13) 的任一相容整参考和实际 $Z_\Omega$ 定义整权 $2p$ 尖截面
$$
       {\boldsymbol H}_\Omega
           =H^0_{\widetilde T}+p(de_\eta)^{2p}v\widetilde Z_\Omega
               \pmod {p^2}.
$$
$\widetilde Z_\Omega$ 任取保原两臂度数的提升；若参考加 $pV$，则 $Z_\Omega$ 减 $\mathscr K(V)$。两项变化准确相消，故这是同一输入上的 $O$-线性截面。R1678.(12) 和 (14) 给 $\Theta_{\rm phys}(\Omega)\equiv\Theta_{R_6}{\boldsymbol H}_\Omega\bmod p^2$ 于全部真尖。它随同真实 whole 输入使用；(12) 的正 $p$ 补和 $G_\star$ 仍由原输入确定，单有原函数不推出指定值非零。
