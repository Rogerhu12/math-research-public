# R2042：任意非爱森斯坦原商的三次预解式与全部同商深度积

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。**已证明。** 对全部有理非立方原 $J$、任意实际 $K\ne\mathbf Q(\sqrt{-3})$，以同一原三挠预解式给 $\Pi_K^2\ll_\epsilon (|D_K|A)^{3/4+\epsilon}$；不限制分母、原惯性、类数或 $\omega(p+1)$。本条去掉R2041的 $J-1728$ 支撑，但仍依赖变化的 $|D_K|A$。

来源：[原完整推导](../notes/2026-12-07-the-original-cubic-resolvent-and-the-full-non-eisenstein-depth-product.md)，aa6381fe885401e894fcceede0d254e40735ea53。以下保留证明。

设 $E/\mathbf Q$ 非 CM，$J=j(E)$ 非有理立方，写 $J=a u^3$，$a$ 取该类的正立方自由整数代表（负号是立方），$u\in\mathbf Q^\times$。令
$$ A=\prod_{\substack{q\ge5\\3\nmid v_q(J)}}q .$$
取同一 $E$ 的任一实际非裂 Cartan 正规化子商域 $K\ne H=\mathbf Q(\sqrt{-3})$，$D=|\mathrm{disc}(K)|$。令 $\Pi_K$ 为所有 $p>37$、实际商域等于 $K$ 的最高整正规化深度 $p^{b_p}$ 之积。则对每个 $\epsilon>0$ 有有效的、独立于 $E,K$ 的常数，使
$$ \boxed{\Pi_K^2\ll_\epsilon (D A)^{3/4+\epsilon}.}\tag{1}$$
允许全部分母和全部原惯性。$A$ 只记录 $J$ 的三次类的根，不含 $v_q(J-1728)$ 奇支撑。若原 $p\mid A$，则对任意 $\epsilon>0$ 有 $D(A/p)\gg_\epsilon p^{5/3-\epsilon}$；若 $p\nmid A$，则 $D A\gg_\epsilon p^{8/3-\epsilon}$。对固定 $K,a$ 已给有效有限界，特别覆盖类数一商域。这里仍无对一般 $DA$ 的统一上界。

## 1. 同一个实际三次分划

对短模型 $y^2=x^3+B x+C$，原四条三挠线的四个 $x$ 坐标是
$$X^4+2BX^2+4CX-B^2/3=0$$
的根。三种二加二分划的预解式平移后为 $T^3=-\Delta/27$；故模三射影像的 $S_4\to S_3$ 商切出 $H(\sqrt[3]{\Delta})=H(\sqrt[3]a)$（$J=c_4^3/\Delta$）。这一实际模三计算已有 [R96 §2.2](../results/R96-actual-cubic-discriminant-support-and-local-three-branches.md)。非立方使此域在 $\mathbf Q$ 上为 $S_3$，唯一二次子域为 $H$。在 $H$ 上取其非凡三角 $\eta$，并取 $\mu=\chi_K\circ N_{H/\mathbf Q}$。因 $K\ne H$，$\mu$ 为真正二次角，$\xi=\mu\eta$ 阶恰为六。

记 $C_\chi=3N_H\mathfrak f_\chi$。$q\nmid3$ 时，$H$ 上 $\eta$ 在 $q$ 上方的非平凡惯性恰为 $3\nmid v_q(a)$ 的驯三次；支撑处各当地导子指数一（含 $q=2$）。三处 $1+\pi^4\mathcal O_{H,3}\subseteq(\mathcal O_{H,3}^\times)^3$，故其导子一致有界。$\mu$ 的导子整除 $D\mathcal O_H$，从而
$$ C_\eta\ll A^2,\qquad C_\mu\ll D^2 .$$
取 $Q=C_0(3DA)^2\ge C_\mu C_\eta$，$\mathcal B$ 取 $6DA$ 的所有素理想因子。它们的不同范数乘积 $\le(6DA)^2\ll Q$，其中也可吸收固定 $C_0$。取 $\mathfrak q\notin\mathcal B$，若
$$\mu(\mathfrak q)=-1,\qquad\eta(\mathfrak q)\ne1,\tag{2}$$
则 $N_H\mathfrak q=q$ 是有理素数：二次剩余度时 $\chi_K(q^2)=1$。于是 $q>3$ 在 $H$ 裂、在 $K$ 惰，任一算术 Frobenius 提升在实际 $S_3$ 预解商上为三循环。其 $S_4$ 原像必为三循环（$S_4$ 除三循环外的元素阶均素于三），模三矩阵迹必非零（迹零则 Cayley–Hamilton 给射影平方恒等）。

在 $q$ 潜好时，对一个任选的上述提升，在有限全歧扩张上取得保持该提升的好模型，余域仍 $\mathbf F_q$；见 [R251 引理251.4](../results/R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md)。因此真实整数 Frobenius 迹 $t_q$ 满足 $3\nmid t_q$。$q$ 不会等于同曲线任一原异常素数：原点在该处潜好超奇，[R15 §6](../results.md)，在 $q>3$ 的素域好模型则应迹零。于是对每个 $p\mid\Pi_K$ 可在同一提升上读 $p$ 进迹；其处于模 $p^{b_p}$ 的 Cartan 外半线性陪集，该陪集迹零。因而
$$ \Pi_K\mid t_q,\qquad \Pi_K^2\le t_q^2\le4q.\tag{3}$$
若 $q$ 潜乘，则 $q\notin\{p:p\mid\Pi_K\}$。其 Tate 半单化对每个 $p$ 的迹均为同一二次号乘 $q+1$；在各最高层仍有外陪集迹零，所以
$$\Pi_K\mid q+1. \tag{4}$$
真 $q\equiv1\bmod3$ 在此并未排除潜乘；下节控制它们的**总贡献**。

## 2. 固定域上的联合 Euler 检测与分母污染

用 [R251 Th. 251.3，特别(251.12)–(251.21)](../results/R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md) 的完整平滑比较，底域始终是固定的 $H$。原刊次凸估计为 [L. Yang，Corollary 1.2](https://doi.org/10.1017/S0010437X26103327)。置
$$F_+=\zeta_H^{\mathcal B}L^{\mathcal B}(\xi),\qquad F_-=L^{\mathcal B}(\mu)L^{\mathcal B}(\eta).$$
在(2)失败的每一未删素理想，全部局部 Euler 多项式相等。R251 在 $\mathcal B$ 内删去的全部乘子和六阶非实 $\xi$ 的一处下界均为有效 $Q^{\pm u}$；两积沿临界线界为 $Q^{3/16+u}(1+|t|)^{O(1)}$。确切地，对(251.16)的紧支撑权、任意 $u>0$（此处记 $u$ 为小参数），两加权系数和之差为
$$ S_+(X)-S_-(X)=\mathcal R X/9 + O_u(Q^{3/16+u}\sqrt X),\qquad |\mathcal R|\gg_u Q^{-u}.\tag{5}$$
不将一般复留数或两列系数当成非负。

若 $q\le X$ 中没有任何(2)的潜好素，则只有被某个 $q\equiv-1\bmod\Pi_K$ 整除的整数范数 $n\le X$ 可能有不等的系数。按范数聚合后，每一侧系数绝对值 $\le d_4(n)$：局部绝对值逐系数至多 $\zeta_H^2$，再以 $\zeta(s)^4$ 为有理素数上的逐系数上界。由 $d_4(qm)\le4d_4(m)$、$\sum_{m\le y}d_4(m)\ll y\log^3(2y)$，及
$$ \sum_{\substack{q\le X\\ q\equiv-1\bmod\Pi_K}}\frac1q
 \le\sum_{1\le j\le(X+1)/\Pi_K}(j\Pi_K-1)^{-1}
 \ll \frac{\log(2X)}{\Pi_K},$$
有
$$ |S_+(X)-S_-(X)|\ll X\log^4(2X)/\Pi_K .\tag{6}$$
这是对全部分母污染的上界；$\mathcal B$ 仅按 $6DA$ 确定，没有删掉全部原分母。

给定小 $u>0$。取 $X=C_u Q^{3/8+5u}$，使(5)误差至多主项绝对值之半。若 $\Pi_K>C'_u Q^u\log^4(2X)$，(6)矛盾，故确有一个潜好素数 $q\le X$ 且(3)成立。若 $\Pi_K$ 不超过后一个阈值，则 $\Pi_K^2\ll_u Q^{2u}\log^8(2Q)$ 本就较小。在两支均有 $\Pi_K^2\ll_u Q^{3/8+5u}$；按(1)所给 $\epsilon$ 缩小 $u$ 即成。证明也可对任一有限子积先做，故无需先假设同商素数集及最高深度有统一上界。

## 3. 与已登记量词的关系

R251 的分析定理及三次预解式沿用原证。其 §1、§7 对原点只取 $J$ 整、$\rho_{E,p}(I_p)=C^3$，结论为实际三次 Cartan 角的 $Dc\gg_\epsilon p^{5/3-\epsilon}$；此时 $A$ 在 $2,3$ 之外为 $p$ 与该角的导子之根，本稿包含这一旧支。这里对任意有理非立方 $J$ 与两种原惯性均可用，并得到**全部同商深度积**，与 $J-1728$ 的平方类无关。R1331 固定的是原二挠号域和立方类，而此处 $K$ 是原 $p$ 正规化子的二次域。$K=H$ 时 $\mu=1$，本检测确实失效，该支已有其专用的原三挠四循环估计。$J$ 为立方时三角平凡，也须用其它真正标记。

## 4. 新覆盖及引用的准确版本

本条对类数一的所有非爱森斯坦原商给 $A\gg_\epsilon p^{8/3-\epsilon}$，因此R2037、R2039及Bonferroni笔记中五域正型的对数根基排除窗已全部包含在本条，无需其平方分母、三处正型或素因子条件。那些一阶矩/本原筛仍是独立解析结论，不再重复计算成新的原点覆盖。原 $K=\mathbf Q(\sqrt{-3})$、真立方 $J$ 及任意大的 $|D_K|A$ 仍需继续。

Yang 的正式刊物为 *Compositio Mathematica* **162** (2026), no. 11, 2591–2641，2026-10-28上线；[出版者](https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/relative-trace-formula-and-twisted-lfunctions-the-burgess-bound/4F6563801FB4DDA2BFCC32050780274C)。所用为Corollary 1.2的GL(1)指数 $3/16$，在固定底域 $H$ 取 $\pi=1\boxplus1$；竖线以 $\chi|\cdot|^{it}$ 处理。有效性依[R229 §2](R229-cubic-hecke-burgess-and-stronger-conductor-growth.md)保留的Eisenstein微小变形及固定域素理想放大下界，不调用随原曲线变化的Siegel常数。六阶非实角的有效一处下界使用Thorner–Zaman (2019) Theorem 3.1和R251 §3的完整圆盘证明。
