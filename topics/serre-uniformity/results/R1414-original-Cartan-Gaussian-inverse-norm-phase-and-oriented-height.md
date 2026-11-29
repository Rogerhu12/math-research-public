# R1414　原非分裂 Cartan 的逆范数 theta 函数、同尖精度与两定向的分母质量

**已证明：原 Cartan 模函数、完整逆范数相位、各定向位质量及 $O_d(p^3)$ 高度。足够低的高度排除尚未得到。**

2026-11-29。取 R1336、R1393、R1411、R1412 的同指标四域原点，$K=\mathbf Q(\sqrt{-d})$，$K_0=\mathbf Q(\sqrt{-3})$，$d=19,43,67,163$。$p$ 充分大且在 $K$ 惰性。下文对实际剩余 $p\equiv-1\bmod12$ 应用，因而 $p$ 在 $K_0$ 也惰性（R1340 (EP.1) 已把 $r=p$ 且 $p$ 在 $K_0$ 分裂的支排除）。$F[p]\simeq A_d[p]$ 取 R1336 的同一物理标记，$B_p(G)=Z^p>1$，$j(F)=(-4x([p]G)/d)^3$。固定 $\zeta=e^{2\pi i/p}$，所有几何挠点、$\zeta$ 及各处的嵌入均共同运输。

对每个 $k\in\mathbf F_p^\times$，在通常的非分裂 Cartan 曲线 $X_{\rm ns}(p)$ 上构造 $\mathbf Q$ 模函数 $\mathcal U_k$。在标准尖 $\gamma\infty$，记 $\gamma$ 首列为 $(A,C)$，$\mathcal Q=A^2+dC^2$。其首项及误差是
$$
 \mathcal U_k|_0\gamma=\zeta^{k/\mathcal Q}
             +O\big(q^{(p-3)/(2p)}\big),\qquad q=e^{2\pi i\tau}.     \tag{CT.1}
$$
它在 $F$ 的实际 Cartan 定向 $R\in X_{\rm ns}(p)(K)$ 的值 $u_k$ 属于 $K^\times$，且 $\bar u_k=u_k^{-1}$。R1412 的 $f(G)\in K_0$ 对大 $p$ 非实，所以 $f(G)\ne u_k^{\pm1}$。这个不同数域的比较确在同一尖上读出 R1411 的范数积；一个有向差读每个指定非零无序范数类的一半绝对局部质量。本文亦给实际绝对高度上界 $O_d(p^3)$，以及降低权时一个二元格失去 (CT.1) 所需精度的确切原因。

## 1　根格的两条有向首壳

令 $L=\{x\in\mathbf Z^p:\sum x_i=0\}$，内积为通常点积。其对偶在同一超平面内，各坐标差为整数；判别模 $L^*/L=\mathbf F_p$ 以 $w=(1,0,\ldots,0)-(1,\ldots,1)/p$ 为一。类 $j$ 的平方范数之一半模 $\mathbf Z$ 是 $(p-1)j^2/(2p)\bmod\mathbf Z$，对应有限指数 $\zeta^{-j^2/2}$（$1/2$ 在 $\mathbf F_p$ 中取）；实际正实的最小能量是 $j(p-j)/(2p)$，$0\le j<p$。确实最小坐标至多相差一，否则把最大与最小各向平均移一便降低平方和；于是最小向量为有 $j$ 个一其余零的向量减去其坐标平均。每类的其余能量与最小能量相差整数。在零类排掉零后最小能量是一。

在超平面上取齐次多项式
$$
 P_3=\sum x_i^3,\qquad
 P_4=\sum x_i^4-\frac{3(p-1)}{p(p+1)}\Big(\sum x_i^2\Big)^2 .
$$
它们均调和：对 $\sum x_i^3$ 作超平面 Laplacian 得 $6(1-1/p)\sum x_i=0$；四次两项在未乘系数前分别给 $12(1-1/p)|x|^2$、$4(p+1)|x|^2$。置
$$
 V_r=\sum_{j\in\mathbf F_p}\sum_{x\in L+jw} P_r(x)q^{|x|^2/2} e_j
 \quad(r=3,4),\qquad b_p=\frac{p-3}{p+1}.
$$
$P_3(w)=(p-1)(p-2)/p^2$，$P_4(w)=b_pP_3(w)$。令 $\nu=(p-1)/(2p),\ g_0=(p-3)/(2p)$，$c=pP_4(w)$。$p$ 个最短坐标置换及其相反数遂给
$$
 V_4=cq^\nu(e_1+e_{-1})+O(q^{\nu+g_0}),\qquad
 b_pV_3=cq^\nu(e_1-e_{-1})+O(q^{\nu+g_0}).
$$
下一个可能非零类为 $j=\pm2$，其最小能量为 $1-2/p$；零类能量零的系数因 $P_r(0)=0$ 已消。$c,b_p$ 在 $q_0\ge2p-1$ 的每一素数 $q_0$ 处均为单位。

$V_r$ 的权为 $m+r$，$m=(p-1)/2$，二者用同一个有限 Weil 表示 $\rho$。以标准 $T,S_0$ 为生成元，$T$ 乘 $\zeta^{-j^2/2}$，$S_0 e_j$ 为一个与 $j$ 无关的常数乘 $\sum_i\zeta^{ij} e_i$，该常数绝对值为 $p^{-1/2}$。这是 Borcherds 的正定、调和、无特征位移情形；其热算子因调和而不改 $P_r$。偶秩使整权斜作用下降到 $\mathrm{SL}_2$，水平为 $p$。Scheithauer 所用是对偶表示，主同余群平凡及对角元的下标 $j\mapsto A^{-1}j$ 对此规范相同。[Borcherds，*Automorphic forms with singularities on Grassmannians*，Invent. Math. 132 (1998)，§4 Theorem 4.1 及其前两生成元](https://math.berkeley.edu/~reb/papers/aut/aut.pdf#page=13)；[Nils R. Scheithauer，*The Weil representation of $\mathrm{SL}_2(\mathbf Z)$ and some applications*，IMRN 2009，§4 Propositions 4.2–4.5](https://www2.mathematik.tu-darmstadt.de/~scheithauer/papers/weil.pdf#page=13)。

## 2　有限高斯核、完整群作用和实际尖

取 $u,v\in\mathbf F_p$ 满足 $u^2+v^2=-d$。$-d$ 非平方，所以 $u,v$ 均非零。记
$$
 S=\begin{pmatrix}u&v\\v&-u\end{pmatrix},\qquad
 B_S(e_i,e_j)=\zeta^{(u i^2+2vij-u j^2)/2}.
$$
下文 $B_S$ 只是双线型；$S^2=-dI$。取常数项一的标准 $E_4,E_6$，定同权 $l=p+11$ 的全纯分子和分母
$$
 N_S=E_4 B_S(V_4,V_4)+b_p^2 E_6 B_S(V_3,V_3),\qquad
 D_S=E_4 B_S(V_4,V_4)-b_p^2 E_6 B_S(V_3,V_3).                     \tag{CT.2}
$$
(CT.2) 同时清掉了调权因子 $E_6/E_4$ 的分母。比的内点极由 $D_S$ 的零给出，§4 的联合高度计入这些位。反射两个下标把混合奇偶项送为其负，故其配对恒零；也可直接用 §1 的两条首壳展开 (CT.2)。

设 $\gamma=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbf F_p)$。$C\ne0$ 时，$\rho(\gamma)_{i,t}$ 为与 $i,t$ 无关的常数乘
$\zeta^{-(Ai^2-2it+Dt^2)/(2C)}$，该常数是 $p^{-1/2}$ 乘绝对值一的高斯相位。由 $\gamma=T^{A/C}\operatorname{diag}(1/C,C)S_0T^{D/C}$ 与上节生成元式即得。和式的二次矩阵为 $S-(A/C)I$，行列式 $\mathcal Q/C^2\ne0$。完成两个变量的平方，得到
$$
 B_S(\rho(\gamma)e_i,\rho(\gamma)e_j)
  =\kappa(\gamma,S)\,B_{S_\gamma}(e_i,e_j),\qquad
 S_\gamma=(DS-BI)(AI-CS)^{-1}
          =\frac{-(AB+dCD)I+S}{\mathcal Q}.                         \tag{CT.3}
$$
这里 $B_{S'}(e_i,e_j)=\zeta^{(i,j)S'(i,j)^t/2}$ 适用于任一对称矩阵。具体二次项是 $-DI/C-(S-AI/C)^{-1}/C^2$，即上式。常数是两个正规化 Fourier 因子与一个非退化二元高斯和的乘积；对角化后由一元高斯和 $G(t)=(t/p)G(1),\,G(1)^2=(-1/p)p$，可知其为根单位（亦足够用它是各复嵌入绝对值一、各 $q_0\ne p$ 处的单位）。$C=0$ 时，对角元把 $e_i$ 送到 $e_{i/A}$ 乘共同特征，右幺幂只补对角平方指数，直接得同一 $S_\gamma$。在两个首壳相加减，$N_S|_l\gamma,D_S|_l\gamma$ 的 $q^{2\nu}$ 系数分别为
$4c^2\kappa B_{S_\gamma}(e_1,e_1)$ 与 $4c^2\kappa B_{S_\gamma}(e_1,e_{-1})$。故 $\mathcal U_{S}=N_S/D_S$ 的常数是 $\zeta^{2v/\mathcal Q}$，误差为 $O(q^{g_0})$。各 $q_0\ge2p-1$ 的展开及其分母首项均整且后者可逆。

在模函数的标准右作用下，$\mathrm{SL}_2$ 用上述斜作用，$\operatorname{diag}(1,e)$ 对系数送 $\zeta\mapsto\zeta^e$ 而固定 $q^{1/p}$。对满 Cartan 矩阵 $t=\left(\begin{smallmatrix}A&-dC\\C&A\end{smallmatrix}\right)$，$\det(t)=e=\mathcal Q$，$\gamma=t\,\operatorname{diag}(1,e^{-1})$。由 (CT.3) 有 $S_\gamma=S/e$，因为 $AS+dCI=S(AI-CS)$。后续系数自同构恢复 $S$，$V_3,V_4$ 的本身 Fourier 系数有理；共同 $\kappa$ 在比中消去。因此 $\mathcal U_{S}\in\mathbf Q(X_{\rm ns}(p))$，不取大域的迹或范数。对正规化子反射 $\operatorname{diag}(1,-1)$，核变为 $-S$。先交换两个下标，再把一个下标反号，正把 $S$ 的二次式变为 $-S$ 的式；所以 $B_{-S}(V_4,V_4)=B_S(V_4,V_4)$，$B_{-S}(V_3,V_3)=-B_S(V_3,V_3)$。正规化子外陪集因而送 $\mathcal U_S$ 到其逆。[David Zywina，*Improved bounds for integral points on modular curves using Runge's method*（2024，arXiv:2403.14904），Lemmas 2.1–2.2、6.1 及 Remark 1.2(vi) 的转置约定](https://pi.math.cornell.edu/~zywina/papers/Runge.pdf#page=4)。

按原扭曲水平标记，$E_\tau$ 的有序基取 $(\tau/p,1/p)$。从 $\gamma\tau$ 经 $z\mapsto(C\tau+D)z$ 运回，基标记列就是 $\gamma^t$；恒等分量的 $\mu_p$ 生成元在 Tate 基中为 $(0,1)$。故运回原固定 $A_d[p]$ 的标签列为 $(\gamma^t)^{-1}(0,1)=(-C,A)$。选择 CM 基 $(\sqrt{-d}\,e_0,e_0)$，所有原 $p$ Weil 乘子均可由缩放 $e_0$ 实现，因为有限域的范数满；保留这次选择，记 $a_0=N(e_0)\in\mathbf F_p^\times$。则物理 CM Cartan 矩阵正是上面 $t$ 的转置，$N_A(v_{\rm cusp})=a_0\mathcal Q$。原 Galois 表示在 $G_K$ 入这个 Cartan，在 $G_{\mathbf Q}\setminus G_K$ 入另一个陪集，所以定向点 $R$ 定义在 $K$，且 $\mathcal U_S(R)$ 在二次共轭下取逆。将原点处求值运到任一真实分母位置后，(CT.1) 及单位首项确保此值有限非零。$A_d$ 的 CM 域与 R1412 的 $K_0$ 保持不同。

当 $p\equiv3\bmod4$ 时，$\mathbf F_p[i]/\mathbf F_p$ 的范数纤维 $u^2+v^2=-d$ 有 $p+1$ 元，每一 $v$ 有恰好两种 $u$。于是可取 $2v$ 集合大小 $(p+1)/2$，与其任一加法反射之交非空。每个 $k$ 均可写成两个可取指数之和；取相应两个 $\mathcal U_{S}$ 的乘积（一个已足时可只取一个）得到 (CT.1) 的 $\mathcal U_k$，且共轭仍取逆。

## 3　两个原二次域与半质量

令 $e_q=v_q(B_p)$。在任一 $q\mid B_p$，R1336 给 $q\ge2p-1,\ v_q(j(F))=-6e_q$。因 Tate 展开 $j(q_T)=q_T^{-1}+744+\cdots$，原参数 $q_T$ 满足 $v_q(q_T)=6e_q$。全水平尖参数是其 $p$ 次根（从较细的六标记忘却不改变 $q_T$）。因此 (CT.1) 给误差深度至少 $6e_q g_0=3(p-3)e_q/p>e_q$。根标记选在同一个几何位；改变尖幺幂 lift 只乘根单位，不损深度。

在 $L_0=KK_0$ 的一个 $q$ 位 $\mathfrak q$，令 $h_{\mathfrak q}=N_A(v_{\rm cusp})N_0(w)$，其中 $w$ 为 R1412 §4 原 $\pm G$ 约化的 $p$ 挠提升，取负不改范数。R1411 (RG.2) 使该数在固定 $L_0$ 位的各种几何延拓相同，有理共轭则乘 $\epsilon_K\epsilon_{K_0}$。惰性的 $K_0$ 型保证此数非零。这里原有理 $Y$ 点在 $q$ 的好模型上约到一个由分解群固定的几何尖；(RG.2) 因而还迫 $\epsilon_K(q)\epsilon_{K_0}(q)=1$。这只是 R1411 的直接局部推论，确保相同 $L_0$ 位的标签不因几何延拓而变号；无论两域同时分裂或同时惰性，下面均使用归一化局部次数。对一个给定 $h\ne0$，取 $k=h/(2a_0)$ 于 $\mathbf F_p$。R1412 (NP.4) 的指数是 $N_0(w)/2$，本篇的指数为 $k/\mathcal Q$，故在 $h_{\mathfrak q}=h$ 的位置正相等，在 $h_{\mathfrak q}=-h$ 处正相反。令 $H_h$ 为无序类 $\{h,-h\}$ 的有理素数集合。它的每一个 $q$ 的四次域绝对局部权之和为一，正向部分与反向部分各恰为 $1/2$：选择一个只反转两域之一的 Galois 元就给权相等的双射；非零 $h$ 保证两部分不交。故有
$$
 \frac12\sum_{q\in H_h}e_q\log q
 \ \le\ h\big(f(G)-u_k\big)
 \ \le\ h(f(G))+h(u_k)+\log2 .                                      \tag{CT.4}
$$
这里对非零代数数用 $h(z)=h(1/z)$ 控正赋值部分。$h_{\mathfrak q}\ne h$ 时两个 $p$ 次根在剩余特征 $q\ne p$ 仍不同，故定向差在那些原分母位是单位。也可用有理非零数 $f(G)+f(G)^{-1}-u_k-u_k^{-1}=(f(G)-u_k)(f(G)-u_k^{-1})/f(G)$ 同时读两边；其高度上界相应加倍。$K\cap K_0=\mathbf Q$ 及 $f(G)$ 非实支付全部这些差非零。

## 4　含内点极的绝对高度

对单个 $S$ 有统一估计
$$
 h(\mathcal U_S(R))\le\left(\frac{p-1}{12}+\frac1p\right)h(j(F))
                         +O(p+\log p).                              \tag{CT.5}
$$
证明中把 $N_S,D_S$ 同乘 $M_p=p^{12}(p+1)^4$。$L^*$ 的坐标均在 $p^{-1}\mathbf Z$；由两多项式、$b_p$ 的显示分母，清因子对其二次张量系数足够。(CT.3) 的共同 Fourier 常数在 $C\ne0$ 情形为两个 Fourier 分母乘非退化二元高斯和，是单位；即使只用单步 Fourier 分母的 $p$ 次数，上述清因子亦足够。每个 $\mathrm{SL}_2$ 共轭的整 $q^{1/p}$ 级数都有起阶 $\delta=2\nu=(p-1)/p$。对 $B=N_S,D_S$ 分别考察真正模函数 $(M_p B)^{12}/\Delta^l$；在 $j$ 有穷处无极，其全级别共轭的特征多项式系数在 $\mathbf Q(\zeta)[j]$，并且有整 $q^{1/p}$ 级数，所以属于 $\mathbf Z[\zeta][j]$。最后一步按 $j=q^{-1}+744+\cdots$ 依最高次逐项减去整数系数；用 $\mathrm{SL}_2$ 右共轭即可，也可再取全部圆分共轭。这样对 $|j|_v\le1$ 的**一切**有限位，两个函数值的绝对值均至多一，包括 $p$、$2$、$3$ 和 $d$。对 $|j|_v>1$ 的每一有限位，取相应的 Tate 参数和级数；$\Delta/q$ 可逆，得二者至多 $|j|_v^{l-12\delta}$。[Zywina，前引文 Proposition 3.1、Lemma 10.2 的整 $j$ 多项式证明](https://pi.math.cornell.edu/~zywina/papers/Runge.pdf#page=23)。

复位在满群标准基本域取 $\operatorname{Im}\tau\ge\sqrt3/2$，再取所需 $\mathrm{SL}_2$ 变换。(CT.3) 及系数共轭使双线核各元素绝对值都是一。对每个对偶格类，忽略坐标和零条件后，坐标分别在同一 $\mathbf Z+j/p$ 型的陪集。每个坐标的 Gaussian 绝对和及到四阶的绝对矩在全部陪集上一致有界；和 $p$ 个类、$p$ 或 $p^2$ 个多项式单项的代价为 $\mathrm{poly}(p)C^p$。由于无非零项能量低于 $\nu$，可先提 $|q|^\nu$：在剩余和中把 $\operatorname{Im}\tau$ 降到 $\sqrt3/2$ 作同一估计，仅多固定因子。$E_4,E_6$ 在此域有界，$|\Delta/q|$ 有正下界，且 $|q|^{-1}\le C\max(1,|j|)$（向尖用级数，余为紧集）。所以复处两个函数的较大绝对值至多 $e^{O(p+\log p)}\max(1,|j|)^{l-12\delta}$。在实际点两个函数不会同时为零，因 §3 任一分母尖盘的首项可逆。按任何共同定义域的标准归一化局部权，对这两个同分母的齐次坐标作高度求和并除以十二，便得 (CT.5)，没有乘以挠域或四次域的次数。本步骤未把 $D_S$ 的内点零当作单位；项目高度正同时计算它与 $N_S$ 的所有位。两个商的乘积至多使 (CT.5) 上界加倍。原 $h(j(F))=6p^2\widehat h(G)+O_d(1)$，所以这里支付的是 $O_d(p^3)$，未达到 (CT.4) 可能提供的二次量级。

## 5　一个权固定的二元替代何处失去精度

在 $p\equiv3\bmod8$，正定偶二元格的 Gram 矩阵
$$
 B_0=\begin{pmatrix}2&1\\1&(p+1)/2\end{pmatrix}
$$
行列式为 $p$，对偶类 $B_0^{-1}(0,1)^t$ 的能量是 $1/p$。因 $(-2/p)=1$，重标生成元后判别指数可与 §1 的 $\zeta^{-j^2/2}$ 匹配。对任意对偶向量 $B_0^{-1}(m,n)^t$，其能量乘 $p$ 正好为 $(n-m/2)^2+pm^2/4$。于是首 $p/6$ 范围内的每条非零壳都在同一直线上，能量 $t^2/p$，对应两个标签 $\pm t$ 倍第一标签。对这一个格，任取有界次数齐次 harmonic theta 的线性组合，各界与 $p$ 无关，允许有界次 $q\,d/dq$ 和在尖正则、整 $q$ 次幂展开的满级标量来调权：第一标签方向在第 $t^2$ 壳上的系数始终是 $t$ 的有界次多项式（每次导数多乘 $t^2/p$，满级标量在此区间只有常数参与）。若第一有向壳保留，就不能让全部 $2\le t\le\sqrt{p/6}$ 的壳同时消失。

且对本构造的双线商，该余壳不能在所有模尖隐消。具体把两条首壳已按比例化成 $e_j,e_{-j}$ 的向量写为 $V_+,V_-$，其中 $V_-$ 为反号下标镜像，$j\ne0$；固定方向的首项归一为一。若首个存留余壳在 $\pm tj$ 有系数 $a_t,a_{-t}$，则在首项归一后的双线比 $B(V_+,V_+)/B(V_+,V_-)$，该阶系数除去其共同非零因子后是
$$
 a_t\big(\zeta^{v j^2(t-1)/\mathcal Q}-\zeta^{-v j^2(t-1)/\mathcal Q}\big)
 -a_{-t}\big(\zeta^{v j^2(t+1)/\mathcal Q}-\zeta^{-v j^2(t+1)/\mathcal Q}\big).
$$
这是分别将余壳插入 (CT.3) 的第一、第二槽。共同因子是两个 $p$ 次单位根之和，对奇 $p$ 非零；$S_\gamma$ 的两对角项都保留在此和内。$2\le t\le\sqrt{p/6}$ 时 $t\ne0,\pm1\bmod p$，四个加性角色的频率互异，而 $1/\mathcal Q$ 走遍 $\mathbf F_p^\times$。此函数在零本来也为零，故全尖消失会由全部加性角色的线性独立迫 $a_t=a_{-t}=0$，与首个余壳的选择矛盾。由此该单二元格的有界次替代不能保持所需全尖 $q^{1/6}$ 的相对精度；一般其他模形式、组合在不同格上的消去及更小极因子的构造仍待处理。全文纸证，无数学程序。