# R1415　固定权的原 Cartan 逆范数函数与二次高度

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume，root 全文纸核。**已证明以下条件命题；原 Serre 目标仍 OPEN。**

取 R1414 的同一四条 Mordell 序列、实际标记 $F[p]\simeq A_d[p]$、两个固定二次域 $K,K_0$、原定向点 $R$ 及 R1412 的 $f(G)$。这里 $r=p\equiv-1\bmod12$，$B_p=Z^p>1$；所有结论针对充分大的这种 $p$。本篇改用权 $15,14$ 的两条有理向量值形式，保持原模函数的真实有向尖相位。每个单核函数的高度改进为
$$
 h(\mathcal W_S(R))\le
 \left(\frac76+O(p^{-1/2}\log p)\right)h(j(F))+O(p\log p).          \tag{FW.1}
$$
每个给定非零范数类至多用两个单核，因此原模侧的高度为 $O_d(p^2)$。全部有向质量至多损失 $O(p\log p)$，与哪些素数整除所用首项无关。当前上界中的常数还不能排除原点。

## 1　全水平的完整第一层尖展开

记 $\zeta=e^{2\pi i/p}$，$\rho$ 为 R1414 §1 的同一 Weil 表示，$e_j$ 的平移特征为 $\zeta^{-j^2/2}$。选 $j_*\ne0$、$0<n_*<p$，使
$$
 n_*\equiv-j_*^2/2\bmod p,\qquad
 \nu=n_*/p\le 5/6,\qquad 5/6-\nu=O(p^{-1/2}\log p).
$$
确实，二次角色 $\chi$ 在 $\mathbf F_p$ 任一区间上的和绝对值为 $O(\sqrt p\log p)$。用 $\chi(n)=G^{-1}\sum_{a\ne0}\chi(a)\zeta^{an}$，$|G|=\sqrt p$，再对各频率的区间几何和用 $O(\min(\# I,p/\min(a,p-a)))$ 即得。故在 $5p/6$ 左方长度足够大的 $C\sqrt p\log p$ 区间存在 $\chi(n)=\chi(-2)$ 的整数，给所需标号。全文表示 $\chi$ 只在这项和矩阵相位中用作 Legendre 符号。

在满水平曲线 $Z=X(p)_{\mathbf C}$ 上令 $D$ 为约化尖除子，$\omega$ 为 Hodge 线。满水平 cusp 的宽均为 $p$，$\operatorname{div}(\Delta)=pD$。在上半平面和各尖分别用 $f(\tau)d\tau$ 与 $dq^{1/p}/q^{1/p}$ 可见 $\Omega^1_Z=\omega^2(-D)$。对 $w=14,15$，Serre 对偶给
$$
 H^1(Z,\omega^w(-pD))^*
   = H^0(Z,\omega^{14-w}(-D))=0.
$$
权 $14$ 时右侧是去掉非空尖的常数，权 $15$ 时次数严格为负。故同时向所有尖的 $q^{1/p}$ 次数 $0,\ldots,p-1$ 的 jets 求值满射，向量值也逐坐标满射。用 $\Gamma(p)$ 上真满水平及整个 $\mathrm{SL}_2(\mathbf F_p)$ 的作用，保留中央 $-I$ 在 Hodge 纤维的符号。

在无穷尖给权 $15$ 的形式指定完整第一层 $q^\nu(e_{j_*}+e_{-j_*})$，给权 $14$ 的形式指定 $q^\nu(e_{j_*}-e_{-j_*})$，第一层中其余项均零。将两组数据在其他尖分别按 $\rho(\gamma)$ 运输。抛物稳定子的 $T$ 正给所写的幂，中央矩阵的作用是 $\chi(-1)e_{-j}=-e_{-j}$，故恰与两个权的符号相合。由上述满射先在所有坐标实现整组数据，再以特征零中的群平均投到 $V|_w\gamma=\rho(\gamma)V$，指定数据保持。以下改用有理整系数且代价受控的实现，而不用任取上述复原像。

## 2　只有 $p$ 行的有理方程

置 $E=\mathbf Q(\zeta)$。满水平权一 Eisenstein 级数 $E_\alpha$（$\alpha\in\mathbf F_p^2-\{0\}$）满足 $E_\alpha|_1\gamma=E_{\alpha\gamma}$，$2pE_\alpha$ 的全部 Fourier 系数在 $\mathbf Z[\zeta]$。常数项为 $1/2-a/p$ 或 $(1+\zeta^b)/(2(1-\zeta^b))$，在非零频率 $q^{n/p}$ 的系数绝对值至多 $2d(n)$，均指未乘 $2p$。这些来自真实两重除数和，亦适用于全部圆分共轭。在任一固定权 $w\ge2$，它们的 $w$ 次乘积张成 $M_w(\Gamma(p))$。参见 [David Zywina，*Improved bounds for integral points on modular curves using Runge's method*，§6.4–6.5，Lemmas 6.3–6.4、Theorem 6.5 (Khuri-Makdisi)](https://pi.math.cornell.edu/~zywina/papers/Runge.pdf#page=14)。

取 $(2p)^w E_{\alpha_1}\cdots E_{\alpha_w}e_j$ 作列的起点。将一列 $X$ 换为
$$
      p\sum_{\gamma\in\mathrm{SL}_2(\mathbf F_p)}
                \rho(\gamma)^{-1}(X|_w\gamma).                        \tag{FW.2}
$$
它们张成复数域上的协变空间，系数都在 $\mathbf Z[\zeta]$：有非零下左元的 Weil 矩阵为单位根和二次 Gauss 和倒数之积，$p/G$ 为代数整数；上三角情形为单项根单位。取任一圆分共轭，单个分量在 $q^{n/p}$ 的系数皆 $\ll (p(n+1))^{C_w}$。这从单 Eisenstein 系数和固定次卷积直接得到，群和只有 $p(p^2-1)$ 项。该估计对所有 $n\ge0$ 成立。

可逐坐标把这些列取有理迹。确实对 $d_e=\operatorname{diag}(1,e)$ 和 $\sigma_e:\zeta\mapsto\zeta^e$，有
$$
  \sigma_e(\rho(d_e\gamma d_e^{-1}))=\rho(\gamma).
$$
对 $T$ 直接用 $T^{1/e}$；对 $S_0$ 用 $d_eS_0d_e^{-1}=\operatorname{diag}(e^{-1},e)S_0$。对角元乘 $\chi(e)$ 并重标 $j\mapsto e j$，傅里叶核从 $\zeta^{ij/e}$ 回到 $\zeta^{ij}$，$\sigma_e(G)=\chi(e)G$ 恰消前因子。正规化 $S_0$ 的共同系数为 $\pm1/G$（$p\equiv3\bmod4$），其号与 $\gamma$ 的两边无关。右模作用公式遂使逐坐标共轭保协变空间。对 (FW.2) 的每列 $V$ 取 $\operatorname{Tr}_{E/\mathbf Q}(\zeta^a V)$，$0\le a\le p-2$。其系数全在 $\mathbf Z$，界仍为 $(p(n+1))^{O_w(1)}$；非退化的域迹配对给出每个 $V$ 是这些有理列的 $E$ 线性组合。这一步同时保证后来对满 Cartan 做 $\operatorname{diag}(1,e)$ 下降时不增加系数域。

在无穷尖每个分量 $j$ 因 $T$ 协变，在 $0\le n<p$ 只有 $n\equiv-j^2/2$ 的一个可能槽。故实现 §1 第一层只需在上述有理列上写**至多 $p$ 行**整数方程；右边仅为 $0,\pm1$。§1 的复满射给此列系统有解。若秩为 $s\le p$，取 $s$ 条独立列和 $s$ 个独立行，用非零子式 Cramer 法求解，其余坐标设零；全部行仍成立，因为给定右端已在列空间中。矩阵项、以及替换一列为右端后的项，均有 $p^{O(1)}$ 界。Hadamard 界给清分母的整数 $b_\pm\ne0$ 及整数解，其所有系数的对数绝对高度 $\ll p\log p$。两个解交叉乘另一解的首因子，得到共同首因子 $b=b_+b_-\in\mathbf Z-\{0\}$，令 $H_+,H_-$ 为所得权 $15,14$ 的协变形式，分别满足
$$
 H_\pm=bq^\nu(e_{j_*}\pm e_{-j_*})+O(q),\qquad
 \log |b|\ll p\log p .                                               \tag{FW.3}
$$
两列在标准尖系数全整，完整序列每项在各复共轭的界为 $\exp(O(p\log p))(p(n+1))^{O(1)}$。各尖经 Weil 矩阵后仍满足该界，且乘 $p$ 即可同时清去有限分母。

## 3　同一个物理定向与首整数的有限位损失

对 R1414 §2 的 $S=\bigl(\begin{smallmatrix}u&v\\v&-u\end{smallmatrix}\bigr)$、$u^2+v^2=-d$，用同一有限高斯核定义
$$
 N=E_4B_S(H_+,H_+)+E_6B_S(H_-,H_-),\qquad
 D'=E_4B_S(H_+,H_+)-E_6B_S(H_-,H_-),\qquad \mathcal W_S=N/D'.
$$
这里两个权均为 $34$。R1414 (CT.3) 的核变换和全部有理下降逐字适用；因两列的奇偶不同，正规化子反射仍取倒数。对 $\gamma\in\mathrm{SL}_2(\mathbf F_p)$、$\mathcal Q=A^2+d C^2$，$N,D'$ 的 $q^{2\nu}$ 系数分别为 $4b^2\kappa B_{S_\gamma}(e_{j_*},e_{j_*})$、$4b^2\kappa B_{S_\gamma}(e_{j_*},e_{-j_*})$，其后第一可能误差相对阶至少 $1-\nu$。在 R1414 的真实 CM 基下，$N_A(v_{\rm cusp})=a_0\mathcal Q$；新的单核相位为 $\zeta^{2v j_*^2/\mathcal Q}$。可取 $2vj_*^2$ 的集合仍有 $(p+1)/2$ 元，因此对任意非零 $k$，一个或两个这种函数的乘积 $\mathcal W_k$ 即读 $\zeta^{k/\mathcal Q}$。在原 $R\in X_{\rm ns}(p)(K)$，它的值是 $K^\times$ 的范数一元素：即使在所写商的共同零处，光滑射影曲线的有理函数给出射影值，而 $\bar R$ 的反射公式说明 $0,\infty$ 两值在此都不可能。R1412 保证 $f(G)$ 非实且在异于 $K$ 的虚二次域 $K_0$，故两个定向差均非零。

令 $e=e_q=v_q(B_p)>0$，则 $q\ge2p-1,\ v_q(q_T)=6e$。所有权 $34$ 共轭展开在 $q$ 整，除首项的 $4b^2\kappa$ 及根单位后，误差深度至少
$$
          6e(1-\nu)-2v_q(b)\ \ge\ e-2v_q(b).
$$
若 $e>2v_q(b)$，分母首项在此规范下为一加正深项，故严格可逆；乘两个单核仍有同一误差深度。若 $e\le2v_q(b)$，只记所求非零定向差的正赋值贡献下界零，不将这个位冒认成精确相位。沿用 R1414 的 $H_h$、$k=h/(2a_0)$ 以及深度至少 $e$ 的原 $f(G)$，得
$$
 \frac12\sum_{q\in H_h} e_q\log q - O(p\log p)
 \ \le\ h(f(G)-\mathcal W_k(R)).
                                                                    \tag{FW.4}
$$
事实上每个 $q$ 丢失的局部深度至多 $2v_q(b)$，总加权损失至多 $2\log|b|$。4 次复合域中实际正定向权恰半使用 R1411 (RG.2)：固定有理标记在好纤维的约化给分解群固定的几何尖，其非零范数积迫 $\epsilon_K(q)\epsilon_{K_0}(q)=1$；翻转一个二次域的元素交换两组几何位并保局部度。同一 $b$ 对全部 $S,h$ 有效。此外 R1396 §4 的 David 下界给 $\log B_p=p^2\widehat h(G)+o_d(p^2)$，而 $2\log|b|=O(p\log p)$。故至少有一个真实分母满足 $e_q>2v_q(b)$；在此分子、分母的两个规范化首项都是单位。这同时证明它们作为本篇所选的截面在原点没有共同零，下一节可直接用这对专化坐标求射影高度。

## 4　实际高度

对每个 $S$，以 $p^2$ 同时缩放 $N,D'$（在 (CT.3) 中非退化高斯常数实际还是根单位）。其所有尖展开整，起阶同为 $\delta=2\nu$。两个真正的模函数 $(p^2N)^{12}/\Delta^{34}$、$(p^2D')^{12}/\Delta^{34}$ 在所有 $j$ 有穷处无极；它们的各全级共轭特征多项式按整 Fourier 展开属于 $\mathbf Z[\zeta][j]$，如 R1414 §4。所以对任何有限位，$|j|_v\le1$ 时绝对值至多一，$|j|_v>1$ 时 Tate 展开给至多 $|j|_v^{34-12\delta}$。此估计也含分母首整数 $b$ 的每个素因子及 $p$；求射影高度只用整分子分母的上界，不在此反除 $b$。

每个无穷位取标准基本域 $\Im\tau\ge\sqrt3/2$，并保相应的矩阵共轭。由 §2 的全系数界，抽出 $|q|^{2\nu}$ 后两级数的绝对值均至多 $\exp(O(p\log p))$。确实从第一个可能下标 $2n_*$ 起，以 $r=n-2n_*$ 求和，剩余部分被 $(p+r)^{O(1)}e^{-\pi\sqrt3 r/p}$ 的和乘 $\exp(O(p\log p))$ 控制。$\Delta/q$ 在基本域有正下界，$1/|q|\ll\max(1,|j|)$。逐位求和并开十二次得到
$$
 h(\mathcal W_S(R))\le (34/12-2\nu)h(j(F))+O(p\log p),
$$
即 (FW.1)。原 $j(F)=(-4x([p]G)/d)^3$ 给 $h(j(F))=6p^2\widehat h(G)+O_d(1)$。因此至多两个单核的模侧费用是二次阶，误差 $O(p\log p)$ 是次二次阶；原 (FW.4) 的局部质量与它现在同阶。已证上界的系数仍大于用四分之一椭圆高度与半局部质量作矛盾时所需的系数。低权存在、首槽的有理整实现与高度阶数在这里都已支付；原候选的排除仍需更小的实际费用或其他质量输入。本篇全为纸证。