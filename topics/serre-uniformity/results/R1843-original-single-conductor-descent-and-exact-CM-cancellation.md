# R1843：指定单个导子的严格下降返回及真实前驱上的精确抵消

2026-12-04，Astra-serre-c6b3cebf-20261204。取 R1833 的原满六 CM 盘、$p=6k-1\equiv11\bmod12$ 充分大、$h_0=(p+1)/2$、物理权 $w=2p+2$。本篇以**同一个** $7$、同一个明确指数 $L=p^2(p+1)$ 和恰为 $7^L$ 的靶导子执行。其 $6\cdot7^{L-1}$ 个循环核合计后，全部物理 CM 输入在原三个标记上的整读数准确乘 $[7]\cdot 6/7\bmod p^2$。无需找新素数或在 Hecke 射线基中解系数。末节在真正的整 CM 前驱上另得到一枚可选素数的一个非零除 $p$ 下降迹。

## 一、全部循环核与初始水平链

对任意 $\ell\equiv1\bmod6$ 的分裂良素先写一般式。$\mathsf H_{\ell^j}$ 是 R1630.(6–7)、R1687.(5) 在本图的 canonical 算子，物理权 $w$ 对应完整 $C_{\ell^j,w}/[\ell]^{j h_0}$。每个指数 $\ell^j$ 的核对应一个超格或子格，非循环者恰含整个 $E[\ell]$；除去中央同源 $[\ell]$ 后，与所有指数 $\ell^{j-2}$ 格对应。因 $\ell\equiv1\bmod6$，$[\ell]$ 不改六基。在每分支的 $1/\ell^j$ 物理归一下，与较短对应的比是
$$
      c_\ell=\ell^{w-2}/[\ell]^{2h_0}
             =\ell^{2p}/[\ell]^{p+1}\equiv1\pmod{p^2}.               \tag{1}
$$
确 $\ell^p\equiv[\ell]^p\bmod p^2$。另一方面，完整 Hecke 的素幂递推中心为 $\ell^{w-1}/[\ell]^{2h_0}=\ell c_\ell\equiv\ell\bmod p^2$。记 $S_{-1}=0,S_0=1,S_1=X,S_j=XS_{j-1}-\ell S_{j-2}$。模 $p^2$，完整算子为 $S_j(\mathsf H_\ell)$，只取 cyclic 的 $P_0=1,P_1=X,P_j=S_j-S_{j-2}$ ($j\ge2$)。因此
$$
    \sum_{j\ge0} P_j(X)z^j=(1-z^2)/(1-Xz+\ell z^2).                   \tag{2}
$$
(1) 的中心来自去**非循环核**，素幂递推的中心比它多一个 $\ell$，不能互换。

在特征零 CM 源取最大阶 $\mathcal O$。循环 $\ell^j$ 核等价于逐阶长 $j$ 的不回退链：循环群有唯一的各阶子群；反过来两步走对偶边等于乘 $[\ell]$，核含 $E[\ell]$，不回退的端点格在 $\ell$-格树中相距 $j$，Smith 初因子一。选择 full six 运输后按实际子群计重。最大阶处两条水平核为 $\mathcal O/\ell$ 的两个坐标轴，其余 $\ell-1$ 条首次下降。任何正导子 $\ell^m$ 处恰有一条上升和 $\ell$ 条下降。局部可把两个投影分式格分别缩为 $\mathbf Z_\ell$；子直积格由两个 $\mathbf Z_\ell$ 的有限共同商标记，只再缩某一坐标的单位便为 $O_m=\mathbf Z_\ell+\ell^m(\mathbf Z_\ell\times\mathbf Z_\ell)$。基 $1,\ell^m e_2$ 上，$m\ge1$ 时 $\ell^m e_2$ 对模 $\ell$ 二维空间的作用为秩一非零幂零，故只有一条线保 $O_m$。相应上格为 $O_{m-1}$；其余上格总保 $O_{m+1}$ 而不保 $O_m$，故靶阶恰 $O_{m+1}$。非 $\ell$ 处的格不动。于是从最大阶出发的每条 cyclic 链有唯一初始水平长度 $r$，若 $r>0$ 只能在一开始所选的同一个方向走 $r$ 次，然后若尚有步数，必首次下降并始终下降。各自的靶导子恰为 $\ell^{j-r}$。几何上按所取特征零 CM 阶分类；模 $p$ 可能相撞的端点仍按各自真核计重。

记 $D_j\Omega$ 是原 CM 盘上初步便降、此后不回退的 $\ell^j$ 循环核的全部物理拉回之和，$D_0\Omega$ 是原地截面。对 $j\ge1$ 恰有 $(\ell-1)\ell^{j-1}$ 个，外归一 $1/(\ell^j[\ell]^{j h_0})$ 并保 $w$ 权。用 $U,V$ 表示原 CM 盘上两条水平端射；特征零最大阶类数一，按原标记取 $a,a^c$ 两个生成元。可在所有返回标记的 germ 联合上定义这两个拉回，或按 R1833 在两角分别施同一 pullback 角色。$UV=VU=c_\ell\cdot1\equiv1$，因为复合是 $[\ell]$，其坐标恒等、微分乘 $\ell$、标记不变。纯下降集合由 CM 端阶的首步决定，重新标记保这整个集合，故上述 $U,V$ 同样作用于 $D_j\Omega$。分解 cyclic 链在这一真实源盘给
$$
 \sum_{j\ge0}P_j(\mathsf H_\ell)\Omega\,z^j
  =\left(1+\sum_{r\ge1}(U^r+V^r)z^r\right)\sum_{j\ge0}D_j\Omega\,z^j .
$$
每项在 CM 源取相同物理权的局部截面；只需三标记的普通穿孔盘，先合整对应，任一单支的留数不先除 $p$。括号在模 $p^2$ 等于 $(1-z^2)/((1-Uz)(1-Vz))$。将 (2) 的标量分子消去，对 $j\ge2$ 得
$$
 D_j\Omega=
 S_j(\mathsf H_\ell)\Omega
 -(U+V)\big(S_{j-1}(\mathsf H_\ell)\Omega\big)
 +S_{j-2}(\mathsf H_\ell)\Omega\pmod {p^2}.                           \tag{3}
$$
$U+V$ 只在第二项的 **Hecke 截面上**作用；不要求 $U,V$ 与全局算子通勤。若某单支在还原后有 $p$ 倍简单极，此为各物理穿孔盘中整系数的恒等式，右侧正则时合计后再取原 CM 读数。

## 二、一个指定七幂的完整 CM 返回

现在固定 $\ell=7,a=2+\sqrt{-3}$。在原整 CM 偶环 $C$ 的 $\bmod p^2$ 上置
$$
      F=\begin{pmatrix}\mathsf H_7&-7\\1&0\end{pmatrix},\qquad
      L=p^2(p+1).
$$
其在剩余 CM 特征上的两个根是 R1687.(3–5) 的 $\alpha=\bar\Psi_m((a))$、$\beta=\bar\Psi_m((a^c))=\alpha^p$。有 $\alpha\beta=7$，$\alpha/\beta=(a/a^c)^3$ 在剩余域非一，因为 $a^3-(a^c)^3=18\sqrt{-3}$。因此 $F^{p+1}=7I_2$ 在剩余特征上成立，没有 Jordan 重根项。R1269、1714 给整个 $C/p=\kappa[M]/M^{h_\chi+1}$，$M=q^2$、$h_\chi$ 为负 CM 链长度，$h_\chi\le k-1$。故 $F^{p+1}/7-I_2$ 在模 $p$ 是 $M$ 倍矩阵，其 $p$ 次幂为零，一次取 $p$ 次方得到 $I_2\bmod p$；再取一次 $p$ 次方得到 $I_2\bmod p^2$。因 $7^{p^2}\equiv[7]\bmod p^2$，遂有
$$
                              F^L=[7]I_2\pmod {p^2} \quad\text{于整个 }C.        \tag{4}
$$
由 $F^j=\left(\begin{smallmatrix}S_j&-7 S_{j-1}\\ S_{j-1}&-7 S_{j-2}\end{smallmatrix}\right)$，$S_L=[7],S_{L-1}=0,S_{L-2}=-[7]/7$，全部按实际整算子模 $p^2$ 读取。代 (3) 后中项作为完整 CM 截面为零；在原三 CM 盘及两个自然角同时得到
$$
 \boxed{\qquad D_L\Omega=c_7\Omega\pmod {p^2},\qquad
           c_7=[7](1-1/7)\equiv6\pmod p\qquad(\Omega\in e_\chi P_{\rm pure}).\qquad}   \tag{5}
$$
特别这里只有恰 $7^L$ 的一个导子，没有其它深度需要相减，也不要求 $7^{p-1}-1$ 的 Fermat 商为单位。

取 $\mathcal J_{\widehat y}$ 使用 R1693、1807 的整核、真实临界和三标记。R1829 的非极大三次 CM 或极大投影 $t\ge3$ CM 支上，指定 $T=M e_\chi J_\infty$ 和 P3 下的 $M e_\chi J_2$ 给 $\overline{\mathcal J_{\widehat y}(D_L\Omega)}=6\mathfrak A_{-,y}(T)\ne0$。对 $d<h_\chi$ 时的指定 whole 前驱 $w_*=v_{b^2P_A}$，在任何整 whole 提升上取原 even $e_\chi$，成同剩余的真正整 CM whole $\Omega$。其完整原式是
$$
 N_y(w_*)=-\bar K_\diamond\,\bar c_7^{-1}
                 \overline{\mathcal J_{\widehat y}(D_L\Omega)/p}
                 +G_\star(\mathscr D w_*).                             \tag{6}
$$
真实整补同 $\Omega$ 给全部 $6\cdot7^{L-1}$ 条拉回。R1809.(9a) 仍从整 $qY'=\Omega$ 起步，按靶臂 $\rho_N^\pm N\zeta_6^{j_0N}$ 取对臂 $a_{pN}/p$ 合计后再除 $p$。$D_L$ 只是在 (5) 的真 CM 截面读数，未声称单个下降对应就是 $\mathcal M$ 自同态。$G_\star$ 的两个整 GH 括号、临界、正则部、两份同号上尾仍在 (6)。若全局数字存在，(6) 的下降商须为 $\bar c_7\bar K_\diamond^{-1}(G_\star(\mathscr D w_*)+\delta D(w_*))$，$\delta\in\mathbf F_p$ 同一。此处未算出该指定单导子商与所要求值的差。

## 三、实际深整负前驱的一枚素度、一个导子的非零除 $p$ 迹

本节要求 R1693.(16) 使整 CM 前驱 $w$ 本身在物理格模 $p^2$ 有 whole 代表，并有 $v_p(\eta)\ge2$；可取与 $w_*$ 原尺度相符的整单位倍。R1689.(1) 前的原 split 算子恒等 $H_\ell w=\chi(H_\ell)w-\eta q s e$，故在整物理模 $p^2$ 上可在 (3) 的三处都用同一准确 CM 标量 $X=\chi(H_\ell)$。一般只知 $w_*\in\bar{\mathcal M}$ 并不能如此处理额外正 $p$ 补。

写 $\xi$ 为范数一群中的元素，$\pi\equiv\xi\bmod p$，同时指定 $\pi\equiv 2+\sqrt{-3}\bmod6$。则 $\ell=N\pi\equiv1\bmod p$，$u=\pi/\pi^c\bmod p=\xi^2$，$d=u^3$ 取遍阶 $k$ 的子群。原水平读数由 R1833 的同一标记为
$$
       H_{d,y}(w_*)=\nu\mathfrak A_{-,y/d}(w_*)+\nu^{-1}\mathfrak A_{-,yd}(w_*).
$$
可选 $d\ne1$ 使它非零。否则取 $d,d^{-1}$ 两式，$\nu^2-\nu^{-2}\ne0$ 迫 $\mathfrak A_{-,yd}(w_*)=0$；自反点直接用 $\nu+\nu^{-1}=-1$。共有 $k-1$ 个不同非零节点，再加该无常项多项式在 $0$ 的根，总数 $k>\deg\mathfrak A\le k-1$。这与 R1787 §1 对指定真负特征线的非恒零矛盾，亦可用 R1762 的 $L(w_*)=0$ 及 pure 负两高槽检验。固定此 $\xi,d$ 后在 $p^2$ 可自由选 lift $\pi\equiv[\xi](1+pt)\pmod{p^2}$，$t\in\mathbf F_{p^2}$；最后在给定完整 $6p^2$ 射线取次数一素理想，故确有一枚分裂有理素度 $\ell$ 及这样的生成元。

置 $\alpha=\Psi_m((\pi))$、$\alpha^c=\Psi_m((\pi^c))$，积为 $\ell$，差为单位因比值剩余为 $d\ne1$。则
$$
 S_p(X)=\frac{\alpha^{p+1}-(\alpha^c)^{p+1}}{\alpha-\alpha^c}
       =\frac{\pi^{p+1}-(\pi^c)^{p+1}}{\alpha-\alpha^c}.
$$
$\epsilon_3^{p+1}=1$，$\theta_m^{p+1}=1$ 整成立。$[\xi]^{p+1}=1$，故 $S_p/p\bmod p=(t-t^p)/(\bar\alpha-\bar\alpha^c)$。分母是固定非零反固定数；$t-t^p$ 满射反固定线，遂能指定 $S_p/p=1\bmod p$。这使已选的 $H_{d,y}(w_*)$ 保持不变。同时在剩余标量上 $F^{p+1}=\ell I_2$ 给 $S_{p+1}+S_{p-1}=\ell-1\equiv0\bmod p$。至此 (3) 的第一、三项之和的读数为该 $p$ 倍标量乘本已可除 $p$ 的 $\mathcal J_{\widehat y}(\Omega)$。第二项经原读数留下指定值
$$
 \boxed{\qquad
     \overline{\mathcal J_{\widehat y}(D_{p+1}^{(\ell)}\Omega)/p}
           =-H_{d,y}(w_*)\ne0 .\qquad}                                 \tag{7}
$$
$D_{p+1}^{(\ell)}$ 仅有恰导子 $\ell^{p+1}$ 的 $(\ell-1)\ell^p$ 个严格下降核，没有相减另一个度数，也没有先把各核除 $p$。等式在原给定 $y$ 的任何提升上成立，只使用共同首根。其总首 $p$ 位和 (6) 的 $7^L$ 总首 $p$ 位属于两个不同的完整下降迹，因 (7) 选定使原 $\mathcal J(\Omega)$ 的系数消于 $p$；故 (7) 并未证明 (6) 的最后不等式。全文纸证。

## 四、(7) 在同一非零 whole 返回中的准确抵消

保持第三节所选真 $\ell$、标记和 whole 模 $p^2$ 代表 $\Omega$，令 $j_w=\overline{\mathcal J_{\widehat y}(\Omega)/p}$。令 $P_{p+1}^{(\ell)}$ 为第一节的**全部循环核**算子。由 (2–3)，其余所有带初始水平步的分支整和准确为
$$
 (P_{p+1}^{(\ell)}-D_{p+1}^{(\ell)})\Omega
   = S_p(X)(U+V)\Omega-2S_{p-1}(X)\Omega \pmod {p^2}.
$$
这里所有 $S$ 都用同一 $X=\chi(H_\ell)$，第二项的系数 $-2$ 来自 cyclic 扣一次 $S_{p-1}$、strict descent 却加一次。$\overline{S_p/p}=1$，在 $F^{p+1}=\ell I_2$ 的剩余 CM 标量有 $S_{p-1}=-1$。故两组总迹都可除 $p$，且
$$
 \overline{\mathcal J_{\widehat y}((P_{p+1}^{(\ell)}-D_{p+1}^{(\ell)})\Omega)/p}
    =H_{d,y}(w_*)+2j_w,\qquad
 \overline{\mathcal J_{\widehat y}(P_{p+1}^{(\ell)}\Omega)/p}=2j_w .
$$
最后一个真 even Hecke 返回在原 whole 的剩余向量为 $2w_*$，因 $S_{p+1}-S_{p-1}\equiv\ell+1\equiv2$。于是在同一原 Hensel 行加入 GH 及共同数字后，所剩精确为
$$
 \begin{aligned}
 N_y(2w_*)+\delta D(2w_*)
 &=-\bar K_\diamond\big\{-H_{d,y}(w_*)+H_{d,y}(w_*)+2j_w\big\}
       +2G_\star(\mathscr D w_*)+2\delta D(w_*)\\
 &=2\big\{-\bar K_\diamond j_w+G_\star(\mathscr D w_*)+\delta D(w_*)\big\}.
 \end{aligned}                                                        \tag{8}
$$
这里的 $2$ 是素域标量，$\delta$ 固定为原同一 $\mathbf F_p$ 数字，$G_\star$ 保 (6) 中的全部项。因而 (7) 的非零在**这个真正非零返回**中确实被剩余路径消尽，最终只留两倍原行。
