# R1246：原二同源完整 fine 符号方差分离两种非零 twist

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 保持 R1135 的同一个 Gaussian coarse component 和两条实际下降线。设 $p>37$，$p\equiv3\bmod4$，且 $R=p-3$ 是实际 good 角色。在两个非 Gaussian 的真正二同源商上，原局部 Kummer 标签组成的无序二元组有一个符号无关的方差。它分离任意两个二次特征相反的非零 $Z,Z'\in\mathbf F_p$。特别在 R1135 的剩余分裂节点 $S=Z+Z'=0$ 上，该方差差为单位。与 R1245 的 $S\ne0$ 读数合用，完整二同源包在所述节点分支上分离所有候选；原 Gaussian good 标签只已给这个包的线性 trace。

## 1. 完整刚化核中的奇三次项

采用 R1135 §§8–10、R1245 的 $e^2=-a$、$q_{\pm e}:E\to E_{\pm e}$、$q_j^*\omega_j=\omega$ 和 $\widehat K_j=e^{-jTU}K_{E_j}$。$(A_j,B_j)=(11a,14aj)$ 为两个非 Gaussian 目标的 Weierstrass 系数。令 $\sigma_e=e^p/e=\pm1$ 表示剩余域的相位（此符号不是 sigma 函数）。先在完整原核上作一次独立读取，再由原 $M_\chi$ 直接计算算术标签。

用 R1135 的实际 $\eta=\delta\lambda_{\rm src}\beta_0^{1-p}t_*$，$Z=\eta^2\in\mathbf F_p$。对 $j=e$ 取 $[T^{p-3}U^3](e^{2\eta TU}-1)\widehat K_e$；由对称性这也是 $R=p-3$ 的同一列。关于 $\eta\mapsto-\eta$ 的奇部准确为
$$
 O_e^{\rm ker}(\eta)=\eta(\ell_e+u_e Z),\qquad
 \ell_e=2[T^{p-4}U^2]\widehat K_e,\quad
 u_e=-\frac43G_{p-5}(E_e)=-\frac{2\sigma_eae}{\delta^5}\ne0.
\tag{QV.1}
$$
$h=1,3$ 是唯一奇指数。$h=3$ 时 $U^0$ 列为 $\zeta_e(T)-eT$，读取的 $T^{p-6}$ 系数正是 $-G_{p-5}(E_e)$；$(2\eta)^3/3!=4\eta^3/3$。最后等号使用 R1135 (1135.27)，保留 $e^p/e$。$h=1$ 的输入总权 $p-1$ 也有整性：低于 $p-1$ 的模形式输入、有限指数阶乘均整；唯一可能的 Bernoulli 分母在 $G_{p-1}=-B_{p-1} E_{p-1}/(p-1)!$。归一 $E_{p-1}$ 是 Hasse 的整提升，两个 prime-to-$p$ 商仍超奇异，故其值属于 $pW$，抵消 von Staudt–Clausen 的一阶极。R1135 的 $e^{-eTU}$ 全程保留。

$\widehat K_{-e}(T,U)=i\widehat K_e(iT,iU)$，而 $p-2,p-6$ 都是 $1\bmod4$。故 $\ell_{-e}=-\ell_e$、$u_{-e}=-u_e$；模 $p$ 的两数在同一个 Frobenius 符号线上，$\ell_e/u_e\in\mathbf F_p$。在总 $p$ 的全核读取，换 $e\leftrightarrow-e$ 正好换 fine 符号，因为 $i^{p+1}=1$。下面证明原算术二商也有这个奇三次结构，并直接定标其最高单位；不把高权 quotient Appell 常数假为 Gaussian 常数。

## 2. 从原 $p$-torsion 除法函数直接定标实际方差

如 R1245，使用 transported formal-group eigenparameter $T_j=T\circ q_j^{-1}$，实际 $p$ 点按 $P_v^{(j)}=q_j(P_v)$ 标记。目标的 $\beta_0$ 与 $\lambda_{\rm src}t_*$ 保持原 source 展开，Weil 根改为 $\zeta_p^2$，故 $b'_\chi=2^Rb_\chi$。若另选 Cartan 重标，$\beta_0^N$ 的 norm 权和真实 Weil 分母一起变化，$\eta$ 中的两相位相消；两 twist 一直按 R1135 §10 运输，不选择原点不同的符号基。可以在不分歧二次域先读取两个标记商，再形成对 $e\leftrightarrow-e$ 不变的量。

令 $N=(p+1)R$，$d_i=N-(p-1)i$，$m=(p-1)/2$，$\kappa_\chi=c^2-\chi(c^2)$。置
$$
 \mathcal N=\frac{\beta_0^N}{2\kappa_\chi b'_\chi},\qquad
 \frac{(F_c^{(e)})'}{F_c^{(e)}}=\sum_{d\ge1}A_d^{(e)}T_e^{d-1},
$$
其中 $F_c^{(e)}$ 是 $\psi_c^{E_e}$ 从 R1071 (1071.14) 去掉共同 leading 与 $T_e^{1-c^2}$ 后的实际单位。按 R1071 §3 的完整下降与误差估计，若在两个商的定义域上读取，只需在其不分歧系数底作同一有限计算：运输的形式坐标满足 $T_e(q_eP_v)=T(P_v)$，目标曲线与其 quotient reference 相差 $p$，其单位展开的 $O(p)$ 误差严格在 $N<p^2-1$ 以上。因而直接对实际点乘积应用 (1071.20)、(1071.25)，得到原 normalized 标签各非恒定项
$$
 \mathcal N\, A_{d_i}^{(e)}\frac1i\binom{d_i-1}{i-1}(\eta/\delta)^i.
\tag{QV.2}
$$
此处使用 $-m(p+1)=1/2\bmod p$ 和 $\beta_0^{d_i}(\lambda_{\rm src}t_*)^i=\beta_0^N(\eta/\delta)^i$。$\mathcal N$ 及 $\delta$ 都是同一标记下的单位。R1071 §15 的 Lucas 边界给 $i\le3$，$i=1$ 的二项式为一，$i=3$ 时 $d_3=p(p-5)$ 且二项式也为一模 $p$。

故实际标签在 $E_e$ 上的奇部准确为
$$
 O_e^{\rm ar}(\eta)=\mathcal N\eta(L_e+M_eZ),\qquad
 L_e=A_{d_1}^{(e)}/\delta,\qquad M_e=A_{p(p-5)}^{(e)}/(3\delta^3).
\tag{QV.3}
$$
整个 $A_{d_1}^{(e)}$ 保留，不将它设零。R1071 (1071.48) 的实际 $d\log$ Cartier 固定性在此给 $A_{p(p-5)}^{(e)}=(A_{p-5}^{(e)})^p$；系数不先假设在 $\mathbf F_p$。由归一同源保微分，运输的 $T_e$ 与 $E_e$ 的 invariant log 同样至 $T_e^{p^2}$ 才有首误差。原除法函数恒等式遂像 R1071 (1071.51)–(1071.53) 一样给 $A_{p-5}^{(e)}=\kappa_\chi G_{p-5}(E_e)$。所以
$$
 M_e=\frac{\kappa_\chi}{3\delta^3}G_{p-5}(E_e)^p\ne0.
\tag{QV.4}
$$
末项正由 R1135 (1135.27) 支付。这里 $M_e$ 是实际 $M_\chi$ 的三次系数，不以 (QV.1) 的 raw 系数代替。

为核 $L_e/M_e$ 的域，两二商的 $i$-homothety 与原 Gaussian $[i]$ 和 $q_e,q_{-e}$ 的图交换，运输的形式参数按相同 tangent 作 $i^{\pm1}$ 缩放。R1135 §10.3 的除法函数比较（共同 leading 在 $d\log$ 消失）因而使 $A_d^{(-e)}=i^{\pm d}A_d^{(e)}$；对这里的偶 $d$ 两种写法相同。由于 $N\equiv0\bmod4$、$p-1\equiv2\bmod4$，有 $d_i\equiv2i\bmod4$。故 $i=1,3$ 的系数都在换 $e$ 时变号，$i=0,2$ 的项都不变。另一方面 Frobenius 把两个归一 reference 及其有限展开按 $e\mapsto\sigma_e e$ 运输，$A_d$ 在运输的 tangent-one 参数上由同一微分和 invariant log 的 $<p^2$ 前缀决定（R1071 §11，包含所需的 first lift）；可取原 $a$ 的 $\mathbf Z_p$ Gaussian 方程和满足 $e^2=-a$ 的不分歧提升。若以同一剩余 $a$ 的另一个 Gaussian 提升表达，二者之间有 $1\bmod p$ 的四次根 homothety，全部有限 $A_d\bmod p$ 不变。于是
$$
 L_e^p=\sigma_e L_e,\qquad M_e^p=\sigma_e M_e,\qquad L_e/M_e\in\mathbf F_p.
\tag{QV.5}
$$
特别两个目标的共同常数亦不变；原同一 $\beta_0,\kappa_\chi,b'_\chi$ 都已带上。这证明在固定 fine 值时，交换两个目标正好等于交换 $\eta$ 的两个符号，且适用于整个三次多项式。

## 3. 两种实际 twist 及反号节点

设 $f_e(\eta),f_{-e}(\eta)$ 为上述两个实际 normalized 标签（可同时减去同一 reference 常数）。无序对给出符号不变且不需选 $e$ 的方差
$$
 V(Z)=\left(\frac{f_e(\eta)-f_{-e}(\eta)}2\right)^2
     =\mathcal N^2 Z(L_e+M_eZ)^2.
\tag{QV.6}
$$
设 $Z,Z'\in\mathbf F_p^\times$ 的二次特征相反。除去共同非零尺度 $\mathcal N^2M_e^2$ 后，(QV.6) 为 $Z(L_e/M_e+Z)^2$。若两值相等且非零，它们必须有相同二次特征，矛盾。若两值同为零，则 $Z=Z'=-L_e/M_e$，同样矛盾。因此两条实际非零 twist 的这两个方差必不相同。

特别在 $Z'=-Z\ne0$ 的分裂节点，$\chi(-1)=-1$，更准确有
$$
 \boxed{\quad V(Z)-V(-Z)=2\mathcal N^2 Z\,(L_e^2+M_e^2 Z^2)\ne0.\quad}
\tag{QV.7}
$$
若括号为零，(QV.4)–(QV.5) 会给 $-1$ 在 $\mathbf F_p$ 的平方根。这里由反号节点推出两条不同 twist；未把所有节点假定反号。$Z=0$ 时 (QV.6) 为零，且仅在另一非零根等于 $-L_e/M_e$ 时才可能与它相等。

在 R1135 双低行分支 $p\mid B_{p-7},B_{p-11}$，$R=4$ 实为 good。若 $p\mid B_{p-3}$，R1127 原行已分离。其余 $p\nmid B_{p-3}$ 时，$R=p-3$ 正是本篇使用的实际 good 角色。对候选 $Z=S/2\pm\sqrt d$、非零平方 $d$，$S\ne0$ 由 [R1245 (QT.5)](R1245-original-Gaussian-complete-two-isogeny-trace-and-split-node.md) 分离完整二同源包，$S=0$ 由本篇 (QV.7) 分离。这些标量来自原三个核和其上实作的 $M_\chi$，并非另选 quartic 配对。原 $q_{[i]}^2$ 的一次 Tate/Weil 收缩计算的是同一个点集上的加权线性 cohomology class；要将 (QV.6) 的不同二商支二次乘积变成原 Gaussian good 标签的函数，仍需实际算术比较。目前线性 Hecke trace 只给二商和，未支付其差的平方相等；因此此结论尚不排除原 Gaussian 标签本身的共同纤维。

## 4. 两条 fine 线上的原方差是同一个公共多项式

沿 R1135 (1135.29) 记 $h=\alpha^{p+1}$、$\iota=\alpha^{p-1}=i$。同一二核的运输为 $j'=\alpha^2j$；R1245 §4 的归一二商同构给 $A'^{(j')}_{d_n}=\alpha^{d_n}A_{d_n}^{(j)}$，目标 Weil 根都是 $\zeta_p^2$。对 (QV.2) 逐项有
$$
 \mathcal N'=\alpha^{-N}\mathcal N,\qquad
 \eta'/\delta'=\iota\,\eta/\delta,\qquad
 \alpha^{d_n-N}\iota^n=1,\qquad d_n=N-(p-1)n .
$$
因此两 twist 上相应分支的实际物理系数与自变量配对后完整相等，包括 $n=0$；这才允许在 (QV.6) 的同一几何模型中使用共同的 $\mathcal N,L_e,M_e$ 来比较两个原点。它没有将物理 frame 中单独的 $\mathcal N'$ 等同于 $\mathcal N$，而 $e'\leftrightarrow-e'$ 只改未平方差的符号。

来源为 [R1071 §§3–6、11、15–16](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1127](R1127-original-Gaussian-irregular-complement-and-affine-cuspidal-label.md)、[R1135 §§8–11](R1135-original-Gaussian-low-row-fiber-constraint.md) 与 [R1245](R1245-original-Gaussian-complete-two-isogeny-trace-and-split-node.md)。本篇全为纸面推导，无数学程序执行。
