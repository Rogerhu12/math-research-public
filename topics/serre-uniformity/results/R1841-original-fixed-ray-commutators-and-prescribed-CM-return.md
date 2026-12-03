# R1841：固定原射线内的真实交换子与可指定的 CM 返回

2026-12-04，Astra-serre-c6b3cebf-20261204。沿[指定前驱的完整下降差](../notes/2026-12-04-CM-predecessor-complete-prime-descending-difference.md)及 R1714 的原 $R=\mathbb T$。在同一模 $6p^2$ 生成元射线中，所有附加同源的两条水平读数在权 $2p+2$ 完全同余到 $p^2$。本篇用实际 Galois 迹选择这些分裂素度，使其在整个原 CM 负块模 $p$ 的作用差首项逐个恰为 $M^j$。因而可以令完整 Hecke 余迹真正返回指定 $w_*$，也可以从整个 CM 剩余块消掉返回以直接求出全部下降分支之和。

## 1. 真变形模 $q^2$ 的剩余核有两个不共线的非对角向量

置 $K_0=\mathbf Q(\sqrt{-3})$。用 R1714 §§2–5 的原 canonical（未经 Teich 或 cubic 再扭）整变形表示，在完整 $\mathbb A_\chi/p=\kappa[q]/q^{2h+1}$ 上记为 $\rho$，$h=h_\chi\ge1$ 是原 CM 负链长度。剩余为 $\bar\rho=\operatorname{Ind}_{K_0}^{\mathbf Q}\bar\psi$，$G_{K_0}$ 上为 $\operatorname{diag}(\bar\psi,\bar\psi^c)$，两角比记 $\lambda$。行列式为固定的圆分特征，在这个等特征商里取常数。原每个 split 好素 $\ell$ 的 $\operatorname{tr}\rho(\operatorname{Fr}_\ell)$ 就是 $\mathsf H_\ell$ 在该直因子的像；它属于偶子环 $\kappa[q^2]$，inert 迹属奇部。$\kappa$ 取原有限剩余域，必要时作有限扩张。

在模 $q^2$ 写 $\rho(g)=(1+q C(g))\bar\rho(g)$，其中 $C$ 为迹零 cocycle。对 $g\in G_{K_0}$，$C(g)$ 的对角为 $l(g),-l(g)$，$l$ 为加法函数。上述 split 迹没有 $q$ 项，经 Chebotarev 对任意 $g\in G_{K_0}$ 给 $(\bar\psi(g)-\bar\psi^c(g))l(g)=0$：在联合有限表示像取某次数一的素理想，或在 $G_{\mathbf Q}$ 取该元素的共轭类，其有理素度分裂。在两角相等的 $g$ 上，乘以一枚两角不同的 $\tau$，对 $g\tau$ 和 $\tau$ 用上式，仍得 $l(g)=0$。

令 $H=\ker(\bar\rho|_{G_{K_0}})$。$H$ 正规于 $G_{\mathbf Q}$，且 $G_{\mathbf Q}/H$ 是有限素于 $p$ 的二面型群（对角子群的阶整除 $(|\kappa|-1)^2$，余指数二）。$C|_H$ 不全零。否则 $C$ 从有限素于 $p$ 商导出，平均使其全为 coboundary，故全部好素迹模 $q^2$ 均为常数。R1714 §3 的真素度迹在 $W$ 上生成原整代数，约化后这些常数不能生成 $\kappa[q]/q^2$，矛盾。$C|_H$ 是落在 $\kappa E_{12}\oplus\kappa E_{21}$ 的加法同态，在 $H$ 上换代表不会改变它。

其像的 **$\kappa$-线性张成**为整个上述平面。确实 $G_{K_0}$ 共轭按 $\lambda,\lambda^{-1}$ 作用，复共轭按剩余反对角矩阵交换两条轴。存在 $\tau\in G_{K_0}$ 使 $\lambda(\tau)^2\ne1$：由 R1687.(2–3) 对同一 tame 标记的理想生成元 $a$，两角比模 $p$ 是 $(a/a^c)^{1+(p-1)(p-1)/2}=(a/a^c)^3$；$\epsilon_3(a)=\epsilon_3(a^c)$，指数对范数一群阶 $p+1$ 同余三。取好素生成元的射线类可使此立方取阶 $(p+1)/3>2$。在该 $\tau$ 下，两特征值不同，非零稳定直线只能为一坐标轴，而复共轭交换它们。故有实际 $x_1,x_2\in H$ 的两上、下角系数对在 $\kappa$ 线性无关。此论证无需 $C(H)$ 作为加法群已等于 $\kappa^2$，亦无需任意预先指定的上、下三角幺元存在。

## 2. 保持任一射线的高次交换子

令 $D_0=\operatorname{diag}(1,-1)$。对 $1\le j\le h-1$，存在 $c_j\in[G_{K_0},G_{K_0}]$ 满足
$$
                 \rho(c_j)=1+t_j q^{2j}D_0+O(q^{2j+1}),\qquad t_j\ne0.       \tag{1}
$$
$j=1$ 对上述 $x_1,x_2$ 取交换子 $xyx^{-1}y^{-1}$，其首项系数为两上、下角系数对的行列式。归纳时，矩阵群滤过中 $[1+q^a A+O(q^{a+1}),1+q^b B+O(q^{b+1})]=1+q^{a+b}[A,B]+O(q^{a+b+1})$。任选 $x\in H$ 有 $C(x)\ne0$，$[D_0,C(x)]$ 在非对角平面非零，因 $2$ 可逆；再由上一节的真实张成取 $x'\in H$ 使 $[[D_0,C(x)],C(x')]$ 为非零对角差。因此 $[[c_j,x],x']$ 给 $c_{j+1}$。只在 $2(j+1)\le2h-2$ 时继续，系数总在原环可见。所有 $c_j$ 在任意 $K_0$ 上的阿贝尔扩张作用恒等，特别在**整个** $6p^2$ 射线类域恒等。第一节为证张成所用之 $\tau$ 不必在射线核；最终用来改变 Frobenius 的是 $c_j$，确在所有射线核。

在固定模 $6p^2$ 的生成元类 $[a]$，设 $d_a=(a/a^c)^3\bmod p\ne1$。取一枚该类的次数一素理想对应 $f\in G_{K_0}$，其 $\lambda(f)=d_a$。在 $\rho$ 及该射线类域的联合有限商，Chebotarev 给各个 $fc_j$ 的 $G_{K_0}$ 共轭类各有次数一素理想。取互异且避有限集的有理范数 $\ell_0,\ell_j$，其生成元在同一个 $a\bmod6p^2$。因 $\bar\rho(f)$ 两个对角值不同，
$$
 \mathsf H_{\ell_j}-\mathsf H_{\ell_0}
   =t_j(\bar\psi(f)-\bar\psi^c(f))M^j+O(M^{j+1})\quad\text{于 }Y_\chi,
 \qquad M=q^2,\quad 1\le j<h .                                       \tag{2}
$$
先在整个 $\rho$ 像求迹差；两枚真实 split 素度的差为偶幂，故余阶确从 $M^{j+1}$ 起。在 $Y_\chi$ 上 $M^h=0$。下三角首项全非零，给准确的 $\kappa$-线性张成：
$$
 \big\langle\mathsf H_{\ell}-\mathsf H_{\ell_0}:\ 
       \pi_\ell\equiv a\bmod 6p^2\big\rangle\big|_{Y_\chi}
             = (M)\ \subset\ \kappa[M]/M^h.                            \tag{3}
$$
反包含来自模 $6p$ 确定的同一 CM 特征。单独在 $j=1$ 也可用 $fc_1$ 而非 $f$ 改变某一跨射線的目標素度，使跨類的兩枚素度之差在 $Y_\chi$ 的 $M$ 係數非零：若原差已非零取原素，否則取此擾動。這一步不需要在 $\kappa$ 內指定任意係數。

## 3. 同一水平读数下可指定真正的 CM 返回

沿前驱下降稿令 $a=a_s,\ a'=a_s+6p$，$d_s\ne1$。每个给定 $0\ne T\in K_-\cap Y_\chi$ 可由该稿 (2) 先选 $s$ 使 $E_s(T)\ne0$。取两类的真基素度 $\ell,\ell'_0$，在第二类选 (2) 的 $h-1$ 枚素度 $\ell'_i$。记 $B_*=\mathsf H_{\ell'_0}-\mathsf H_\ell$，$D_i=\mathsf H_{\ell'_i}-\mathsf H_{\ell'_0}$。$\bar B_*|_{Y_\chi}\in(M)$，故给定任一 $Q\in(M)$，能取系数 $c_i(Q)\in W$ 使
$$
       B_Q=B_*+\sum_{i=1}^{h-1}c_i(Q)D_i,\qquad
       \bar B_Q|_{Y_\chi}=Q(M).                                      \tag{4}
$$
只用 (2) 的三角线性方程逐层解于 $\kappa$ 再提升。若 $h=1$ 空和即给唯一的 $Q=0$。这是有系数和的明确真 Hecke 组合，不断言一次单素选择即可任意指定 $Q$。$D_i$ 两素度的所选有向生成元、共轭元、范数在 $6p^2$ 同余；按两度差.(1–2)，真水平 $\mathcal J_{\widehat y}$ 两臂的 germ 至所需槽逐项模 $p^2$ 相等，故每个 $D_i$ 的水平总读数均为零模 $p^2$。于是 (4) 的水平差除 $p$ 对一切 $Q$ 都是同一 $E_s(T)$，保全 $p$ 正补。

对任一真正整 whole 提升 $\Omega$，记 $R_Q(\Omega)$ 为 (4) 各素度的**全部下降**（排各自两条水平）在原物理权/标记/三 CM/临界槽中的同一系数和。由首根及 (1) 的水平整除有 $R_Q\in pW/p^2$。当 $Q=0$，$B_0\Omega\in p\mathcal M$、$\mathcal J_{\widehat y}(B_0\Omega)=0\bmod p^2$。不需要下一共同数字便得
$$
          \overline{R_0(\Omega)/p}=-E_s(T)\ne0
           \qquad(0\ne T\in K_-\cap Y_\chi).                          \tag{5}
$$
该结论不限于上篇的 $w_*$。

对任意 $Q\in(M)$，使用 R1807、1809 的**原完整**一阶行，照字面有
$$
  \overline{(R_Q(\Omega)-R_0(\Omega))/p}
   =\bar K_\diamond^{-1}\{G_\star(\mathscr D Q(M)T)-N_y(Q(M)T)\}.      \tag{6}
$$
(6) 内部两算子都先作用到同一整 whole 输入；其差的两条水平读数已经整个模 $p^2$ 为零。$G_\star$ 保持两个全 GH 括号、临界、原正则校正及两份同号上尾。用 R1809.(9a) 可分别给 $(B_Q-B_0)\Omega$ 取整个 $q$ 原像，以原 $\rho_N^\pm N\zeta_6^{j_0N}$ 在相反 deck 的 $a_{pN}/p$ 上合取再除 $p$。没有在 $\bar B_Q=Q(M)$ 的步骤删去其作用于 $\Omega$ 的真实正 $p$ 臂。

特别当 $h-d\ge2$，原 $K_-\cap Y_\chi=\ker M^{h-d}$ 含 $\ker M^2$，取真实负向量 $T\in\ker M^2$ 使 $MT=w_*$（保 $w_*$ 的原标度）。由 (4) 可取 $Q=M$，于是 (6) 的右侧是**指定原前驱 $w_*$ 本身**的完整 $G_\star-N_y$。更一般 $h-d\ge j+1$ 时可取 $M^jT=w_*$。若原共同数字存在，同一个 $\delta\in\mathbf F_p$ 必使 (6) 左侧等于 $\bar K_\diamond^{-1}\{G_\star(\mathscr D w_*)+\delta D(w_*)\}$。虽然零返回时的所有下降已算清，指定非零返回在 (6) 的整下降迹差还没有求值；故 (5) 不证明 $N_y(w_*)$ 离开此线。全文纸证。
