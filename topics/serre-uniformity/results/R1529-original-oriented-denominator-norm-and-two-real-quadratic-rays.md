# R1529　原四个完幂分母的带定向主理想、两条实二次射线与同尖符号

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

沿 R1336、R1411、R1437 的同指标四分支，$d=19,43,67,163$，$p$ 为充分大的素数，$p\equiv11\bmod12$、$(-d/p)=-1$、$B_p(G_d)=Z^p>1$。记 $K=\mathbf Q(\sqrt{-d}),K_0=\mathbf Q(\sqrt{-3}),L_-=\mathbf Q(\sqrt{dp}),L_+=\mathbf Q(\sqrt{3p})$，$m=(p-1)/2,e=p^2-1$。横线在每个实二次域各指其非平凡共轭。固定 R1510 的真半点 $2R=P$ 和 $g_0=Y/(X+1)$，以及 R1452 的原模六有向三线 $\sigma_b$、同一 Weil 根、高连通标记 $v_0$、$\nu=N(v_0)$。两套高点（Mordell 和 Frey）各用自己原来的 $\mathbf F_{p^2}$ 标记和范数 $N$。记 $\lambda_2(x)=(x/p)\in\{1,-1\}$，本篇的指数是这两个**实际整数**。

## 1　原 Mordell 因子的真定向与二元范数表示

置
$$
 U_M=\prod_{v\ne0}g_0(R+V_v)^{\lambda_2(N(v))}.
$$
范数满射而 $\sum_v\lambda_2(N(v))=0$ 于整数中。R1510 §1 的真实函数平移 $g_0(T+S)=k_Sg_0(T)^{\epsilon_{0,S}}$ 在 $S=O,(-1,0)$ 给正号，在另两二点给负号；$g_0(-T)=-g_0(T)$。所以平移和反转的常数全部精确消去。低标记变号 $\epsilon_0\epsilon_K$。高标记为 $v\mapsto bv$ 或 $bv^p$；范数乘数与 Weil 行列式在后者差 $-1$，$\lambda_2(-1)=-1$，故高标记变号 $\epsilon_0\omega^m$。于是 $U_M$ 作为代数数落在 $\epsilon_K\omega^m$ 的实二次域 $L_-$，共轭恰是其倒数。这里 $\omega$ 是模 $p$ 分圆角色，$\omega^m$ 对应 $\mathbf Q(\sqrt{-p})$。

取每个 $\ell\mid Z$ 的共同标记域中任意一位 $w$。R1510 (RA.4) 在这一位恰有一个 $v_*\ne0$ 和一个二挠点 $S$，使 $R+V_{v_*}$ 约为 $S$。在另外三个二挠盘也不会有另一个高标记：否则两个高标记的差同时约到二挠及 $p$ 挠，故为零。$[2p]$ 在这些好位 étale，形式参数测得的深度在 $v_\ell(\ell)=1$ 归一下正是 $p v_\ell Z$；$g_0$ 在 $O,(-1,0)$ 单极，在其他两点单零。故
$$
 s_M(w)=-\epsilon_{0,S}\lambda_2(N(v_*)),\qquad
               v_\ell(U_M)=s_M(w)\,p v_\ell Z .                       \tag{1}
$$
$\ell\nmid6dp$。R1510 §1 的其余全部局部计算可原值使用：$2$ 处各项为单位，$3$ 处各有共同赋值 $1/4$（仍取 $v_3(3)=1$），在 $d$ 处阶四约化加非零 $p$ 挠避支撑，在 $p$ 处各项为单位，其余好位没有碰撞。整数指数和为零，故没有遗留 $3$ 的理想因子。若 $\ell$ 在 $L_-$ 不分裂，范数一便迫该位赋值为零，与 (1) 矛盾。对每个 $\ell\mid Z$ 令 $\mathfrak l_M$ 为给正号的唯一 $L_-$ 位，令
$$
 \mathfrak z_M=\prod_{\ell\mid Z}\mathfrak l_M^{v_\ell Z},\qquad
        N\mathfrak z_M=Z,\qquad
               (U_M)=(\mathfrak z_M/\bar{\mathfrak z}_M)^p .          \tag{2}
$$
所用两个实二次域在这些位未分歧，故其整数素理想赋值恰是上述有理尺度；更高的几何位无需乘剩余次数。

这里 $\mathfrak z_M$ 本身主。先由普通 Minkowski 界及每范数至多 $\tau(n)$ 个理想知 $h(dp)\ll_d\sqrt p\log(2p)<p$。再自证普通类数为奇。一般取 $D_0=dp$ 或 $3p$，它是两个异素数的乘积，皆为 $3\bmod4$，且为正基本判别式。$-1$ 非 $\mathbf Q(\sqrt{D_0})$ 中有理范数，因为整本原解 $x^2+z^2=D_0 y^2$ 在 $p$ 先迫 $p\mid x,z$ 再迫 $p\mid y$。若理想类被共轭固定，取生成 $\mathfrak b/\bar{\mathfrak b}$ 的元素，范数为 $+1$；Hilbert 90（或用 $1+\alpha$，$\alpha=-1$ 时用 $\sqrt{D_0}$）使该类有共轭不变理想代表。此类理想模有理整理想的分式群只由两个分歧素理想生成，乘积是 $(\sqrt{D_0})$。取实际基本单位 $u>1$，其范数 $+1$，$(1+u)$ 是共轭不变理想。若其在两个分歧素理想上的赋值奇偶相同，则 $1+u$ 是有理数或有理数乘 $\sqrt{D_0}$ 再乘单位；取与共轭之比便有 $u=\pm u^{2j}$，矛盾。因此至少一个分歧素理想是主，另一个亦主。共轭对普通类作反演，故普通二挠为零。此处不改用窄类数。由 (2) 得 $[\mathfrak z_M/\bar{\mathfrak z}_M]=1$ 和 $[\mathfrak z_M]^2=1$，结论成立。

从而可取 $\mathfrak z_M=(\alpha)$，有下列原整数等式与原单位分解
$$
 \alpha=(b+c\sqrt{dp})/2,\quad b\equiv c\bmod2,\qquad
             b^2-dpc^2=4\,\iota_Z Z,\qquad
 U_M=\pm u_{dp}^{\,j}(\alpha/\bar\alpha)^p,\quad N\alpha=\iota_Z Z.   \tag{3}
$$
不存在奇素数共同除 $b,c$，否则 $\mathfrak z_M,\bar{\mathfrak z}_M$ 不互素。每个 $\ell\mid Z$ 满足 $\ell\equiv\pm1\bmod p$：R1336 §2 在 Tate 好标记下与 $A_d[p]$ 比较，分裂于 $K$ 时双本征线迫 $\ell=1\bmod p$，惰性时迹零迫 $\ell=-1\bmod p$（亦见 R2 的原分母正规化子判据）。因 $-1$ 在 $\mathbf F_p$ 非平方，$\iota_Z$ 恰是 $Z\bmod p$ 所给的整数符号，故 $b\equiv\pm2\bmod p$。改 $\alpha$ 的单位只将 $j$ 改 $p$ 的倍数。所谓表示是带 (1) 全部指定的素理想定向；没有只从各 $\ell$ 在二次域分裂推出 (3)。

## 2　同一实域中原射影 Frey 标记的射线

R1429 (DR.2) 给射影域 $D=\mathbf Q(A_d[p])^{\mathbf F_p^\times}$ 的原逐线数 $\Xi_C$；此处按原文等价的射影核固定域理解此记号。$C_z$ 为以 $z\in\mathbf F_{p^2}^\times$ 代表的高线，$\lambda_C=\lambda_2(N(z))$ 不随 $\mathbf F_p^\times$ 代表改变。一半线正、一半负。$S=1,J$ 的射影重标在整个二面体群中居中，各 $\Xi_C$ 按线置换，故
$$
                X_F=\prod_C\Xi_C^{\lambda_C}\ \in L_-^\times,\qquad
                   N_{L_-/\mathbf Q}X_F=1 .
$$
确实 $\lambda_C$ 的输运号为 $\epsilon_K\omega^m$：这次高表示是 $A_d[p]$，非线性作用反转的是 $K$。固定 $w\mid\ell\mid Z$，$s_F^0(w)=\lambda_2(\nu)$，取其正号的 $L_-$ 素理想构成 $\mathfrak z_F$，幂次仍为 $v_\ell Z$。由 (DR.2) 的 $m_\ell=6v_\ell Z$、全射影域在 $\ell$ 未分歧，得
$$
       (X_F)=(\mathfrak z_F/\bar{\mathfrak z}_F)^{6e},\qquad
       [\mathfrak z_F/\bar{\mathfrak z}_F]=0
                  \quad\text{于 }\operatorname{Cl}_{\mathfrak p_-^2}(L_-)/p. \tag{4}
$$
$\mathfrak p_-\mid p$ 唯一。射线断言不需 $\tau_P=0$。在 (DR.3) 真局部比中加带号和，公共 $Z$ 项消失，$\sum_C\lambda_C z^{p-1}=0$，因为 $z^{p-1}$ 跑过 $\mu_{p+1}$、$\lambda_C=(z^{p-1})^{(p+1)/2}$，所得幂和为零。于是 $X_F$ 在 $D_{\mathfrak p}$ 是 $p$ 次幂，范数及素于 $p$ 的局部次数使其在 $(L_-)_{\mathfrak p_-}$ 也是。主单位的 $p$ 次幂在该实二次完成域至少属于 $1+\mathfrak p_-^3$；一般单位另有阶素于 $p$ 的 Teichmüller 部分，在模 $\mathfrak p_-^2$ 的射线群除 $p$ 后也不见。$p\nmid6e$，由主理想定义即得 (4)。此处未把 $e$ 与普通类数说成互素。

两套 $L_-$ 定向在每个**有理** $\ell$ 的相对号可实算。在同一位取 R1448 的实际 $Q_c\equiv V_u$，$\pi Q_c=P$，$\pi=\sqrt{-3}$。由 $R+V_{v_*}\equiv S$ 得 $2v_*=-\pi u$ 于 $E_0[p]$；故 $N(v_*)=3N(u)/4$。R1452 §4 的原尖标签恰为 $h_w=3N(u)\nu$。于是
$$
  k_\ell=s_M(w)s_F^0(w)
          =-\epsilon_{0,S}\lambda_2(h_w) .                            \tag{5}
$$
$w$ 改换时两因子 $s_M,s_F^0$ 按同一个 $\epsilon_K\omega^m$ 运输，所以此相对号与 $w$ 无关。若 $\mathfrak z_M^{(-)}=\prod_{k_\ell=-1}\mathfrak l_M^{v_\ell Z}$，则
$\mathfrak z_F/\bar{\mathfrak z}_F=(\mathfrak z_M/\bar{\mathfrak z}_M)(\mathfrak z_M^{(-)}/\bar{\mathfrak z}_M^{(-)})^{-2}$ 为准确理想恒等。因此 (3–4) 还给原二次尖号所分的那一部分素因子的射线式；未设各 $\ell$ 同号。

## 3　有向三线的第二实二次理想

取原三线低点 $S_b^J$，其两号横坐标相同。置整数幂乘积
$$
        Y_J=\prod_b\prod_{v\ne0}
              \{X_J(S_b^J)-X_J(V_v)\}^{\sigma_b\lambda_2(N(v))},
                       \qquad J=\mathsf A,\mathsf F .
$$
R1452 §1 的低号按 $\epsilon_0\epsilon_K$ 变，高二次权按 $\epsilon_K\omega^m$ 变，所以 $Y_J\in L_+^\times$、范数一。整数和 $\sum\sigma_b=0$ 消共同横坐标尺度；$\sum_v\lambda_2(N(v))=0$，故固定低三点在潜在好模型约到 $O$ 所给的公共极阶也准确消失。低三挠其余各处与非零 $p$ 挠约化互斥，包括二及三；在 $p$ 低三挠有限、高标记约 $O$，再用 $\sum\sigma_b=0$。因此 $Y_A$ 处处单位；$Y_F$ 只有 $\ell\mid Z$ 可能非单位。

在 (IT.1) 的 Tate 基 $av_0+b'v_1$ 令 $\theta=v_1/v_0\notin\mathbf F_p$。高连通行 $b'=0$ 的残值 $\zeta_p^a/(1-\zeta_p^a)^2$ 与低连通的 $-1/3$ 不同（相等将迫 $\Phi_3(\zeta_p^a)=0$，而 $\ell\nmid3p$），也与非连通低点的零残值不同，故各赋值为零。对 $b'\ne0$，有整数等式
$$
 \sum_{a\in\mathbf F_p}\lambda_2(N(av_0+b'v_1))=-\lambda_2(\nu).
$$
配平方后归结为 $\sum_x(x^2-D\mid p)=-1$ 对 $D\ne0$，数方程 $(x-y)(x+y)=D$ 即得。连通低标记 $b_0$ 的深度零；另三个低标记的共深度 $1/3$、符号和 $-\sigma_{b_0}$。若 $j=\min(b',p-b')$，则 $j/p\ne1/3$，每个差的深度确为较浅者；以 $v_\ell(q_T)=6p v_\ell Z$ 归一化。写 $p=6h-1,\ m=3h-1$，两侧重复各一遍给
$$
 2\sum_{j=1}^m\min(j/p,1/3)
   =2\{h(2h-1)/p+h/3\}=2e/(9p).
$$
故 $s_F^3(w)=\sigma_{b_0}\lambda_2(\nu)$，在其正号的 $L_+$ 位取 $\mathfrak z_+$ 后
$$
            (Y_F)=(\mathfrak z_+/\bar{\mathfrak z}_+)^{4e/3},
                    \qquad N\mathfrak z_+=Z .                         \tag{6}
$$
两个域各自分裂是这两个正负赋值的必要条件。按照 [2026-11-30 原射影三挠线札记](../notes/2026-11-30-original-projective-three-torsion-line-and-six-marked-critical-trace.md) §2，每个 $\ell$ 可选真实共位 $[p]W\to O$，于是 $[p]R\to O$ 即 $S=O$，且 $b_0$ 是固定的 $(+++)$ 三线。设固定号 $\sigma_*=\sigma_{(+++)}$；对同一有理素数的全部上位同时运输 $\epsilon_{0,S}$ 与 $\sigma_b$，二者都变 $\epsilon_0\epsilon_K$，遂 $\sigma_{b_0}=\sigma_*\epsilon_{0,S}$。于是
$$
     s_M(w)s_F^3(w)=-\sigma_*\,\lambda_2(h_w),\qquad
     s_F^0(w)s_F^3(w)=\sigma_*\epsilon_{0,S}.                         \tag{7}
$$
在双二次实域 $L_-L_+$ 上，指定 $s_M=s_F^3=+1$ 唯一选择 $\ell$ 上四个位之一；前两域的正位由 (1)、(6) 给出，第三域 $\mathbf Q(\sqrt{3d})$ 的位以 (7) 第一式读取。若换作 $s_F^0,s_F^3$ 则第三域位读 (7) 第二式。此为同一组真尖标记的相容性，没有将各域下的定向独立挑选。

## 4　$L_+$ 的局部比较及射线确非零的支

取 $I=m(p+1)=e/2<e$。完整真窗见 R1526 §5：本篇 $\lambda_2(N(v))$ 本身是 Teichmüller 权 $[N(v)]^{-m}$，整提升相等。以 $\lambda=\zeta_p-1$ 为共同参，$Y_J$ 在 $\lambda^m$ 的首可能系数为
$$
 e\Gamma_J^{-m}\sum_b\sigma_b d_m^J(X_b^J),\qquad
 d_m^J(X(U))=-2(-1)^m(m!)^{-2}B_J^m\partial^{m-2}X(U)
                      \pmod{\text{共同常数}} .
$$
根单位归一为一，由低线成对差的整展开可见；即使保留剩余 Teichmüller 部分，在局部模 $p$ 次幂亦零。$I$ 前正次中被 $p$ 整除的项严格深于 $I$。当 $\tau_P=0$，R1441 §4 的 $\kappa=0$、R1452 §5 的原 $\delta_3$ 给出
$$
          Y_F/Y_A^\vartheta\in (L_+)_{\mathfrak p_+}^{\times p},
           \qquad \vartheta=\delta_3(\Gamma_A/\Gamma_F)^m\in\{1,-1\}. \tag{8}
$$
此处两条高标记的 $\Gamma$ 各满足 $\Gamma^p=-\Gamma$，故比在 $\mathbf F_p^\times$、$m$ 次幂是两真符号之一。两者归于同一 $\lambda^m$ 槽。从该系数相同到 (8) 需要使用实际二次域：$w$ 处 $v_p(\lambda^m)=1/2$，范数一单位去 Teichmüller 后的 log 是 $\sqrt{3p}\,\mathbf Z_p$ 中的反共轭数，下一可能深度至少 $3/2$。可先在原标记扩域读到严格大于 $1/2$，再在该二次域取 log、除 $p$ 和 exp；$\tfrac12>1/(p-1)$。未由高域单一首项消失直接断 $p$ 次幂。

若 $u_+=(x_p+y_p\sqrt{3p})/2$ 为实际基本单位，则 $Y_A$ 为 $\pm u_+^j$。故只要 $\tau_P=0$ 且 $p\mid y_p$，两者皆为本位 $p$ 次幂，由 (6) 及 $p\nmid4e/3$ 遂有
$$
 [\mathfrak z_+/\bar{\mathfrak z}_+]=0
                    \quad\text{于 }\operatorname{Cl}_{\mathfrak p_+^2}(L_+)/p. \tag{9}
$$
该支的右侧射线群恰有一维反共轭方向。事实上普通类数 $h(3p)<p$；在模 $\mathfrak p_+^2$ 的单位剩余群，$p$ 初等部分为 $(1+\mathfrak p_+)/(1+\mathfrak p_+^2)\simeq\mathbf F_p$，共轭取负。全局单位像在此层非零恰当 $p\nmid y_p$，因为 $u_+^2-1=u_+y_p\sqrt{3p}$。所以 (9) 在 $p\mid y_p$ 时是原整数全部有向素位的一条真实限制；在另支群除 $p$ 为零。同样的判别适用于 (4) 的 $u_{dp}$。这些射线式没有证明单个 $Z$ 位上的相应 Frobenius 非零，也未给出与 (3) 的代表大小相反的界。
