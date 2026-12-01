# R1799　原负 Hecke 格与三 CM 总行的同时整左逆，以及 whole 上的伴随首位

可信度：已证明（所列原格、固定窗及充分大条件内）；主问题尚未解决。

2026-12-01，Astra-serre-24b8836b-20261126。沿用 R1673、1678、1699、1787、1794、1796、1798 的同一实际模型与盘。令 $p=6k-1\equiv11\bmod12,\ n=k-1,\ m=3k-1,\ a=2k,\ B=b^3,\ r=1-B,\ A=bP(B),\ O=W/p^2,\ \kappa=W/p$。允许作有限未歧系数扩张；涉及固定窗分离处取充分大 $p$。$y_0=-3A_1^6w_0\in\mathbf F_p^\times,\ \widehat y=[y_0]$。本篇同时保持原 $q=Q_{\mathcal H}$ 与宽六 Tate 参数 $R_6$。原 $G_\star$、导数 $D$ 及两臂均使用同一盘。

## 1　负节点余项中的原反向 Cartier

取 $T=b^2R(B),\deg R\le n-1,\ S=\mathscr DT,\ \mathscr D=r\partial_b^2-4b^2\partial_b-9b/4$。R1798.(7–9) 的 $\kappa_T\,db=C_b^{\rm lin}(T\,db/(r^{a+1}A^3))$ 是相对 Cartier，目标坐标仍写作 $b$。写 $R=\sum_{j=0}^{n-1}r_jB^j$。R1233.(10) 中 $B_C$ 的输入编号 $0\le j<n$，输出编号 $0\le l\le n$。若 $U_T=\sum_{l=0}^n B^l[B^{pl}](r^{2a-2}P^{p-3}R)$，则 $U_T=B_C R$，因为 $2a-2=4n+2$。在基底 $B$ 上有
$$
 K(T)=\frac{R(B)dB}{3B r^{a+1}P^3},\qquad
 (BrP)^p\,3K(T)=B^{p-1}r^{2a-2}P^{p-3}R\,dB .
$$
取相对 Cartier 的 $p-1\bmod p$ 槽，最后的 $3$ 与 $dB=3b^2db$ 抵消。也可以直接在 $b$ 线上乘 $(rA)^p$，得到 $b^{p-1}r^{2a-2}P^{p-3}R$。故同一个原反向块给
$$
                    \kappa_T(b)=\frac{U_T(b^3)}{rA(b)}.                 \tag{1}
$$
对任何 $s$ 满足 $A(s)=0$，置 $d=A'(s),\ t=s^p$。若 $s^3=\beta\ne0$，则 $r_s d=3\beta(1-\beta)P'(\beta)=3K_\beta\in\mathbf F_p^\times$；R1641 的内点式援引 R1478、1549，且反射下 $P'(1-\beta)=P'(\beta)$。$s=0$ 时 $r_sd=P(0)\in\mathbf F_p^\times$。所以 $r_t A'(t)=r_sd$。记 (1) 的分子为 $U_T$。由 R1798.(7) 的原留数与相对 Cartier 保留数，
$$
 S(s)=2r_s^{a+1}d^2 U_T(t^3),\qquad
 [\kappa_T]_{0,t}=
 \frac{\partial_b U_T(b^3)|_{b=t}+t^2U_T(t^3)/r_t}{r_s d}.
                                                               \tag{2}
$$
后式按 $rA$ 在 $t$ 的一次、二次项作除法，用
$rA''(t)/A'(t)=4t^2$。故 R1798.(9) 两测试乘 $S$ 作交叉差后，末项严格是
$-4r_s^{a+2}d^3/d^p$ 倍的
$ (U_V\partial_b U_T-U_T\partial_b U_V)(t)$，这里各 $U$ 作为 $b^3$ 的多项式。所有外系数 $r_j$ 沿相对算子线性保留；只把节点运往 $s^p$。

## 2　同时保持负 pure 输入和原三 CM 行的左逆

令 $\mathcal R_O=\mathcal R/p^2\mathcal R$ 为 R1268 的整偶商，$\Phi(r,s)=q^2re+qse$。定义有限自由数组 $E_O$ 的坐标有两部分：R1699 全部奇 $N\le9m-4,\ N\equiv2\bmod3$（保 $p\mid N$），以及 R1268 所用全部 $N\le12p,\ (N,6p)=1,\ N\equiv2\bmod3$；重合坐标只取一次。令 $\mathcal U(s)\in E_O$ 为同一个 $H_1^{2p}\Theta_{\rm phys}(\iota qse)$ 的这些奇 Fourier 系数。$\mathfrak J^q_y(H)=\sum_{N\le9m-4,\ {\rm odd},\,N\equiv2(3)}\rho^-_N(\widehat y) H_N$，为 R1699.(11–13) 的整行，其余坐标给零权。权内已有 $1/(12d_T^{\mathsf K})$、三 CM、$\widehat P$、原 $\widehat\Psi$ 和 ram，$\mathsf K=2p^2+2$。没有单独以 $a_{\ell_0}=1$ 重归一般 $s$；R1699.(5) 的深支只是其一组规范化输入。

由 R1787.(4–5)、1796.(16) 在 **全部** $\mathcal R_O$ 有
$$
 F_-(s):=\mathfrak J_y^q(\mathcal U(s))=
     \vartheta(\upsilon_{\mathcal R}\Gamma_-(\widehat y)s).
                                                               \tag{3}
$$
好指标的数组是 $\alpha_N\vartheta(\upsilon_{\mathcal R}t_N s)$，$qt_N=\mathsf T_N,\ \alpha_N=\chi_N\zeta_6^{-j_0\epsilon_N}$，真 $p$ 倍槽模 $p^2$ 为零（R1666.(3)）。在同尖 $H_1^{2p}=1\bmod p^2$。R1268.(11),(17–22) 的好奇 $t_N$ 整张成 $\mathcal R$，选其中约化成基的 $n$ 个；$\vartheta$ 完美且 $\upsilon_{\mathcal R},\alpha_N$ 均为单位，故这些数组槽的逆给 $P_0:E_O\to\mathcal R_O,\ P_0\mathcal U=1$。

对固定的非零 $y_0$，(3) 作为 **$O$-模** 泛函满射到 $O$。确实 R1768.(1–4) 在全负剩余 pure 空间的 $\ker L_-$ 上已经给非零 $\mathfrak A_-(y_0)$，而 $q\mathcal R e$ 与该全负 pure 块同维 $n$、本原并由 R1233 的首中心字典同构。R1796.(13) 把此实际归一识别成 $\bar F_-$，所以可取 $e_y\in\mathcal R_O,\ F_-(e_y)=1$。不要求 $\Gamma_-(\widehat y)$ 在整环可逆，也不要求该泛函在 whole 的像满（共同首根上其限制恰可零）。置
$$
 P_y H=P_0H+e_y\,(\mathfrak J_y^q(H)-F_-(P_0H)).
 \quad P_y\mathcal U=1,\qquad F_-P_y=\mathfrak J_y^q.                \tag{4}
$$
两条等式由 (3) 和 $F_-(e_y)=1$ 逐项成立。对数组中 $p$ 倍槽不为零的任意表，(4) 仍定义一张线性表；该表未被宣称来自物理输入。

同样，对于任何固定长度 $d_0$，取剩余避开零的单首多项式 $Q(y)\in O[y]$，次数 $d_0$。R1699 的三 CM 权是盘变量的整多项式，故可模 $Q$ 同时取值。R1768 §3 对 $\ker L_-$ 的满评价与 Nakayama 给 $\mathcal R_O\to O[y]/Q$ 满。目标 $O$-自由，选其 $O$-线性右逆替代 $e_y$ 即得同一个 (4) 保整个有限 jet。特别取 $Q=(y-[y_0])^2$ 时，$[y_0]+p\delta$ 的所有 $\delta$ 可以用同一左逆；若盘原变量为 $w$，沿 R1682 的有理单位线性换元同步。充分大界依 $d_0$；不在任一新增的共同根假设上使用此满射。

## 3　字面 Hasse companion 与整个三 CM 校正属于同一数组

固定一个真实 pure 负约化，普通输入为 $\mathscr DT$；取同角整参考 $\widetilde T$。R1796 给唯一去 SS 留数的 pure 模 $p^2$ 提升 $\Omega^\circ=\iota qs^\circ e,\ Z^\circ=b^2P(B)J_T(B),\ \deg J_T\le n$。其真实 CM 端 $J_T(1)=3v_{-1,1}$ 保持在这个等式。对任意剩余测试多项式 $V(B)$ 度 $\le n$，记 $Z_V=b^2P V$，它贡献的 ordinary 修正是
$$
 \Delta\nu_V=\frac{rZ_V'-b^2Z_V}{r A}
       =\frac{(2-3B)PV+3Br\,\partial_B(PV)}{rP}.
$$
在 good 两类微分的真实相对框中相应高权修正为 $12(rZ_V'-b^2Z_V)$；Tate 框则如 R1678.(9–12) 为
$$
 C_V=(d_T e_\eta)^{2p} R_6\partial_{R_6}(\mathfrak s Z_V),
 \qquad \mathfrak s^3=r,\ e_\eta=\eta^2 .
$$
$C_V$ 在各有限点正则，在各 fine 尖 $\mathfrak s Z_V$ 的极至多 $3+6n=p-2$，而 $e_\eta^{2p}$ 有 $p$ 阶零。其相对 $U_p$ 在每个原尖为零，因为这个因子是 $p$ 次方，导数的 $pj$ 系数为零。在这里取槽不对测试系数作 Frobenius。对实际 $V=J_T$，R1678 的 $p$-flat 格等式连同升权给
$$
 \mathcal U(s^\circ)=H^\natural+p\,{\boldsymbol c}(J_T)
                       \quad\bmod p^2,\qquad
 H^\natural=\operatorname{array}\{H_1^{2p}\Theta_H(\widetilde T)\},
 \quad {\boldsymbol c}(V)=\operatorname{array}\{C_V\}.                  \tag{5}
$$
其中 $\Theta_H=12(d_Te_\eta)^{2p+2}r\mathcal A
(\mathscr D\widetilde T+p\widetilde B_H)$ 全含字面 Hasse/首位。$p|\!N$ 时真实 $\mathcal U_N=0\bmod p^2$ 且 ${\boldsymbol c}_N=0$，故 $H^\natural_N=0\bmod p^2$；未在 $p^3$ 或整特征零精度宣称此事。

R1693 的负分子规则 $C_-=(12d_T^{\mathsf K})r\widehat P^2\nu_-$ 在 (5) 的变化除 $p$ 后给
$$
       \delta C_-=12\bar d_T^{\,\mathsf K}P\{(2-3B)PV+3Br(PV)'\},
           \qquad\deg\delta C_-\le 3n+1=m-1 .
$$
撇号在此括号指 $B$ 导数。在 R1699 的全部奇槽逆和同一三 CM 常数项中，逐字代入即有
$$
   \bar{\mathfrak J}^q_y({\boldsymbol c}(V))
    =-\sum_{\xi^3=1}\operatorname{Res}_{b=\xi}
           \Delta\nu_V\,W_-\,db
    =\mathcal A_\star(Z_V)(y_0).                                        \tag{6}
$$
末式是 R1673 的整轨分部，因
$\Delta\nu_V\,db=dZ_V/A-b^2Z_V\,db/(rA)$。在留数中分部后恰得 $Z_V\{d(W_-/A)+b^2W_-db/(rA)\}$ 的正号；$dB=3b^2db$ 与三个 CM 的迹只抵一次。此计算没有要求 $V(1)=0$，故 (6) 也保含 $J_T(1)$ 的那一项。全点 $G_\star$ 仍另读，不能因这条积分恒等式删除其 CM 数据。

置 $s_H=P_yH^\natural,\ v_T=\bar P_y{\boldsymbol c}(J_T)$。由 (4–6)
$$
 s^\circ=s_H+p v_T,\quad \bar s_H=\bar s^\circ,\quad
 F_-(s_H)=\mathfrak J_y^q(H^\natural),\quad
 \bar F_-(\bar P_y{\boldsymbol c}(V))=\mathcal A_\star(Z_V)(y_0).
                                                                        \tag{7}
$$
因此 $\delta\Theta$ 的贡献与 $\mathcal A_\star$ 在同一真实尺度上，包括改变 $J_T(1)$ 的情形。在线性式中拆掉这项不表示任意 $J_T$ 是物理 lift；原 (5) 的左端仅取真实 $\Omega^\circ$。

## 4　原 $I$ 中的合并、除 $p$ 与固定高带

先在 R1796 §4 全活跃局部主支 $I_j=d_j R_j,\ x_{0,j}=d_jX_j,\ y_{P,j}=d_jY_j$。$d_j$ 可能非单位，仍用原 periods 的整商。原饱和格是 $\prod_jR_j(Y_j,-X_j)$，其在 $\iota\Phi$ 下取像（共同整单位 $-d_\zeta$ 只重参数化）。记
$F_+(v)=\vartheta(\upsilon_{\mathcal R}\Gamma_+(\widehat y)v)$，$f(v,w)=\bar F_+(v)+\bar F_-(w)$。在整个格的首根有
$$
  \gamma_+\bar Y_j=\gamma_-\bar X_j\quad\text{于 }R_j/p,\qquad
                         \gamma_\pm=\bar\Gamma_\pm(y_0),
$$
因为可用整图 $(Y_jt,-X_jt)$ 的所有 $t$ 检验，然后用完美 $\vartheta$ 及 $\upsilon_{\mathcal R}$ 单位。若 $\bar\Omega$ 为真纯负 whole 输入，其剩余坐标为 $(0,\bar s_H)$。在 $X_j$ 单位处定义 $u^H_{+,j}=-\overline{(Y_j/X_j)s_{H,j}/p},\ u^H_{-,j}=0$；在 $X_j$ 非单位处 $Y_j$ 单位，剩余输入在该因子必零，定义 $u^H_{+,j}=0,\ u^H_{-,j}=-\overline{s_{H,j}/p}$。每个除法由原图给出。以 $s^\circ$ 作相同计算得到 $u^\circ$。依 (7)，
$$
        f(u^\circ)-f(u^H)=-\bar F_-(v_T)
                              =-\mathcal A_\star(Z^\circ)(y_0).
$$
证明在单位因子使用 $\bar\Gamma_+\overline{Y_j/X_j}=\bar\Gamma_-$，在其余因子直接取负号。故 (5–7) 与 R1796.(17) 合成
$$
 \boxed{\quad
 N_y(\bar\Omega)=-\bar K_\diamond\left\{
      \overline{\mathfrak J_y^q(H^\natural)/p}+f(u^H)\right\}
          +G_\star(\mathscr DT).\quad}                                 \tag{8}
$$
$\mathfrak J_y^q(H^\natural)$ 之约化为 $f(0,\bar s_H)=0$。其除 $p$ 源是 R1673 的 $\overline{\tau_\star(\mathscr D\widetilde T)/p}-\mathcal B_\star(T)$，$\tau_\star$ 在同盘保原整 CM 权、全 Weil 尖返回。实际 $C_\star/p+D_{\rm SS}$ 原先只在整 $\mathcal M$ 的对偶 $I$ 内合计除 $p$；(8) 是先以该式作出，再减去 (5) 的真实 pure 差。$H^\natural$ 的给定数组本身不必属于 pure 像。在 R1798.(13) 取此校准 $P_y$ 后，所有 $V$ 上 $\ell_y(V)=0$，无须加 $(n-1)/2$ 个镜像方程。由 (3–4) 知换 $e_y$ 所引的变化属于 $F_-$ 的核，合计不改 (8)。在 (7) 里 $F_-$ 的 **整首位** 仍是真 $\Gamma_-(\widehat y)$ 的首位。

若 $I$ 非主或有 inactive 因子，也可从一个**已经给定的真饱和提升** $\Omega^\dagger=\iota\Phi(r^\dagger,s^\dagger)$ 出发，$\bar r^\dagger=0,\bar s^\dagger=\bar s_H$。由 (3),(4) 和 R1787.(5) 在整格先合并，得
$$
 N_y(\bar\Omega)=-\bar K_\diamond\left\{
      \overline{\mathfrak J_y^q(H^\natural)/p}
         +f\big(\overline{r^\dagger/p},
                      \overline{(s^\dagger-s_H)/p}\big)\right\}
        +G_\star(\mathscr DT).                                         \tag{9}
$$
这是同一真实 lift 的两坐标恒等式；另一真 lift 相差 $p\mathcal M$，因此给相同值。此时 (9) 要保 $(r^\dagger,s^\dagger)$ 的实际整分式格约束。无须除一个不是本原生成元的 $x_0$，也未假定 $I/pI\to\mathcal R/p$ 单射或在 $I$ 中可取任意 $u^H$。

在 $r_M=n,d_+=2$ 的真实高带上，R1794.(5) 已在负 whole 核中给 $L=\mathfrak A(y_0)=D=0,\ U_{y_0}\ne0$ 的输入，界外只差固定有限素数。对每个这样的测试，若指定共同根可续到下一位，(8) 必须满足
$$
 -\bar K_\diamond\{\overline{\mathfrak J_y^q(H^\natural)/p}
                     +f(u^H)\}
 +G_{\le d}+\tfrac94\bar K_\diamond\bar c_H\mathcal P_d
     =2\bar K_\diamond C_{\rm high}w_0^{2k}U_{y_0},
 \quad C_{\rm high}=3^{2k+1}A_1^2/4.                                  \tag{10}
$$
非主时替以 (9) 的真补。这里无需把固定有限 jet 的满射应用到增长的反射方程。两个原有极 GH 括号、$i=k$ 临界、两次同号的 upper 返回及同 $G_\star$ 一并保留；其它测试用同一个 $\delta\in\mathbf F_p$，字面盘修正 $u_\ell w_0 D$ 仍按 R1682。R1787 已给 (8) 的整图乘子描述；本篇新增的是把具体的 $H^\natural$ 作为唯一所需的物理数组，省去每个 $T$ 的 $J_T(\beta),J_T(1)$ 重构并可同时保有限盘 jet，因而 (10) 可用原非零 $U$ 的输入。原 $\Gamma_-$ 的首位与真实 period 图校正仍可能补偿 (10) 的右侧。其是否补偿尚未判定。