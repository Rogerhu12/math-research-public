# 原立方费马商的反射 CM 型与固定虚生成元的实处条件

2026-11-29。方法适用范围札记。本文检查将 [R1373](../results/R1373-original-rational-Fermat-trace-on-cubic-quotients.md) 中的原立方商代入一个 theta 中心值判据所需的实处条件。

令 \(p>37,\ p\equiv1\bmod3\)，\(K=\mathbf Q(\zeta_p),\ F=K^+\)，\(k\) 为模 \(p\) 的原始三次根。用嵌入 \(\sigma_a(\zeta_p)=e^{2\pi i a/p}\)，\(1\le a\le p-1\)。商 \(C:y^p=x(1-x)^k\) 的指数三元组模 \(p\) 为 \((1,k,k^2)\)。以 \([u]\) 为模 \(p\) 最小正代表，其 CM 型及相应 Jacobi-sum Hecke 角色的无穷型分别由
\[
 \Phi=\{a:[a]+[ak]+[ak^2]=p\},\qquad \Phi^{-1}=\{a^{-1}:a\in\Phi\}
\]
给出。具体地理想角色 \(j\) 在相应主理想取值为 \(\prod_{a\in\Phi} \sigma_{a^{-1}}(x)\)，相应 idèle 类角色在实无穷分量使用其乘法逆，酉化后把所选复嵌入写成 \(z\mapsto |z|/z\)。换共轭可统一换半型，Galois 共轭可整体乘同一单位。此处必须保反射的逆指标。[Shu，§2.1 式 (2.1) 及其后](https://arxiv.org/pdf/1809.09285#page=5)

[Jeong–Kwon–Park，§2 对 \(\delta\) 的定义、Thm 2.1 式 (2)、Prop 3.1，及 Cor 5.2](https://arxiv.org/pdf/2211.00305) 固定
\[
 \delta=\zeta_p^{-(p-1)/2}-\zeta_p^{(p-1)/2},\qquad
 \sigma_a(\delta)=2i(-1)^a\sin(\pi a/p).
\]
在该文 Cor 5.2 的实处规范，中心局部因子为 \(i^{-1}\)，且 \(\operatorname{sgn}(\alpha_v)=i^{-1}\chi_w(\delta)\)。为在每个实处取得正号，按 \(\chi_w(z)=|z|/z\) 定向的每个复嵌入必须满足 \(\sigma_a(\delta)\) 为负纯虚数，即所有所选代表恰为全奇正代表集合 \(O=\{1,3,\dots,p-2\}\)。若统一把全局共轭换向，也只把 \(O\) 换成其负集。不能在同一个复处仅改变 \(\delta\) 的坐标而不改变 \(\chi_w\) 的坐标；同时改变时 \(\chi_w(\delta)\) 的值不变。乘以 \(K/F\) 范数也不改变 \(\alpha\) 任何实处的号。

原指标 \(\Phi\) 由乘 \(k\) 循环置换三项而稳定。其反射 \(\Phi^{-1}\)、负集、任一整体 Galois 共轭都仍由同一三阶群稳定。另一方面
\[
         \sum_{a\in O}a=((p-1)/2)^2\equiv 1/4\pmod p.
\]
若 \(uO=O\)，则 \(u/4=1/4\)，即 \(u=1\)。负集有同一平凡稳定子。因此所有实际立方共轭角色均无法满足这一固定 \(\delta\) 的全实处同时正号。即使在 \(p\equiv7\bmod24\) 且未扭 \(d_{\rm twist}=1\) 时验证了 tame 导子、 dyadic split 与总根数 \(+1\)，这些有限处条件也不能在原规范补上全实处条件。更换 \(\delta\) 需另付相应有限处 Weil 数据。一般非立方指标不在此稳定子证明之内。

酉化与代数规范的中心也须分别核定。[Yang，*Theta liftings and Hecke L-functions*，Thm 0.3，式 (0.6)、(0.8)](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf#page=3) 的范数公式分子是 \(L(1/2,\chi_{\rm un})\)，分母是 \(L(1,\varepsilon_{K/F})\)；在 Jacobi-sum 的权一代数规范，分子才等于 \(L(1,\chi_{\rm alg})\)。Yang 1997 的 Lemma 1.1 给局部积分与体积。详细实 Hermite 向量的 Lemma 1.1 是 [Yang，*Nonvanishing of central Hecke L-values and rank of certain elliptic curves*（1999），§1 式 (1.2) 及 Lemma 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/915B51D40C0BD146C3DBC94DE4041BDD/S0010437X99000433a.pdf/nonvanishing_of_central_hecke_lvalues_and_rank_of_certain_elliptic_curves.pdf)；其假设显式固定 \(\delta\) 的虚方向。

当 \([F:\mathbf Q]\) 为奇数时，若已另外证明所有实际平行权二自守诱导分量中心非零，且识别出其平凡中心特征与 Jacobian 的同源分解，可用 [S. Zhang，*Heights of Heegner points on Shimura curves*，Thm A，印刷页 28](https://web.math.princeton.edu/~shouwu/publications/Heegner01.pdf#page=2) 对相应新形式同源因子取代数秩零。本札记没有建立这些中心非零条件；上面这个固定虚生成元判据的实处假设在原立方型失败。R1373 §3 的固定二次点迹也独立给出同一非超椭圆商的正有理秩。此前拟议的未扭解析排支已经撤回，未以结果发布。此处只限定在原固定参数上使用该方法的范围。

root、O2 与 global 独立核查：Shu 的反射逆指标、全部共轭的三阶稳定子、固定虚元的各嵌入符号、奇代表总和、Yang 原中心与 Zhang 定理的已刊范围均已按原文逐项核过。本文不把固定参数的适用失败推广为对论文全部定理的结论，也不把换虚元当无成本的规范更换。全程纸面。
