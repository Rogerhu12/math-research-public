# R1901：原移动商域在导子 $p^{2h}$ 的环类分裂与理想幂检验

2026-12-05，Astra-serre-c19f8e22-20261205。完整纸面证明；仅处理下列原整 $j$、$p\equiv1\pmod{12}$ 分支。

设 $E/\mathbf Q$ 非 CM，$j(E)\in\mathbf Z$，$p>37,\ p\equiv1\bmod12$，实际剩余像为非分裂 Cartan 正规化子。$K$ 为实际虚二次商域，$w\mid p$ 为惟一素位，$F=K_w=\mathbf Q_{p^2}$。$h\ge1$ 为原 $p$-进像可放入某整 Cartan 正规化子的最高模 $p^h$ 层。$H_n$ 表示 $K$ 的导子 $p^n$ 的整个环类域；$T_n=(\mathcal O_F/p^n)^\times/(\mathbf Z/p^n)^\times$。R1898 §5 的 $a$ 由反圆分 $\Gamma=\mathrm{Gal}(K^-_\infty/K)\simeq\mathbf Z_p$ 中本位分解群 $p^a\Gamma$ 定义。

**命题。** 下述环类正合列在交换群范畴分裂：
$$
        1\longrightarrow T_{2h}\longrightarrow
        \mathrm{Gal}(H_{2h}/K)\longrightarrow\mathrm{Cl}(K)\longrightarrow1.
$$
分裂的循环商来自原 $E$ 的一个射影矩阵坐标，准确阶为 $(p+1)p^{2h-1}$。若 $\mathfrak a$ 素于 $p$，$\mathfrak a^{p^r}=(\alpha)$，则
$$
 v_w\!\left((\alpha/\overline\alpha)^{p+1}-1\right)
            \ge 1+\min(r,2h-1),\qquad v_w(p)=1.
$$
若 $a>0$，$\mathrm{Cl}(K)_p$ 有阶 $p^{a+2h-1}$ 的循环商，特别其指数被此数整除。给每个这样的 $p$，下面显式构造无限多个 $p$ 惰性的不同虚二次域使 $r=1$ 检验失败。这是对移动域的必要条件；每个 $p$ 还有其他域未排。

## 1. 真实局部轴上的双深乘法坐标

按 R1740 (1740.1)、(1740.7) 及 R1898 的已付局部类型，取实际本位 Lubin–Tate Cartan $O=\mathcal O_F\subset M_2(\mathbf Z_p)$。其模 $p^h$ 与真实全局最优轴相同。$T_pE$ 作为 $O$ 模自由秩一。令 $\tau$ 表示 $F/\mathbf Q_p$ 的非平凡共轭作用，故 $\tau^2=1,\ \tau u=\bar u\tau$，有 $M_2(\mathbf Z_p)=O\oplus O\tau$（模 $p$ 是有限域上的线性化多项式分解，按 Nakayama 提升）。每个 $g=\rho_{E,p^\infty}(\gamma)$，$\gamma\in G_K$，唯一写成
$$
             g=u+p^h v\tau,\qquad u\in O^\times,\quad v\in O.
$$
确因其 $p^h$ 级在正规化子，其模 $p$ 在 Cartan，故 $p^h$ 级在 Cartan 的单位群。于是
$$
           \Psi(\gamma)=[u\bmod p^{2h}]\in T_{2h}
$$
不受乘标量影响。两矩阵乘积在 $O$ 分量为 $uu'+p^{2h}v\bar v'$，证明 $\Psi$ 是实际同态。在 $p$ 的整个分解群，这正是原 LT 射影本位角色模 $p^{2h}$；可能的二次扭仅乘标量。其像满 $T_{2h}$，且互反范数核为 $\mathbf Q_p^\times(1+p^{2h}O)$。在 $K$ 的其余有限位整个射影惯性平凡，包含 $2,3$ 处；这是 R1898 所用的整 $j$、$(24,p+1)=2$ 结论。故 $\Psi$ 按全局类域论经 $H_{2h}$ 分解。它限制到环类正合列的局部子群 $T_{2h}$ 是自同构。与其逆合成即得回缩，从而全正合列分裂。这里取的是射影表示的乘法坐标，原完整 $p^{2h}$ 分点域无需交换。

## 2. 主理想和普通类群的两个结果

若 $\mathfrak a^{p^r}=(\alpha)$ 且 $\mathfrak a$ 素于 $p$，则 $\alpha\in O^\times$。把理想的环类取 $\Psi$ 并利用上述回缩，得到 $[\alpha]$ 或其逆属于 $T_{2h}^{p^r}$，互反约定不影响此判据。$x\mapsto x/\bar x$ 识别 $O^\times/\mathbf Z_p^\times$ 与范数一单位（Hilbert 90，惰性一致化元 $p$ 在 $\mathbf Q_p^\times$）；主单位上由对数投到反变方向，乘 $2$ 可逆。对范数一单位取 $p+1$ 次幂正好消掉驯部分，在主部分为自同构。故所称估值条件成立。

记 $\mathcal G_p$ 为 $\mathrm{Gal}(H_\infty/K)$ 的 pro-$p$ 部分，$T_p\simeq\mathbf Z_p$ 为本位野子群。按 R1898 §5 有
$$
   \mathcal G_p/T_p=\mathrm{Cl}(K)_p,\qquad
   \pi:\mathcal G_p\twoheadrightarrow\Gamma=\mathbf Z_p,\qquad
   \pi(t)=p^a u,\quad u\in\mathbf Z_p^\times ,
$$
其中 $t$ 是 $T_p$ 的生成元。令 $k=2h-1$。第一节的回缩给 $\psi:\mathcal G_p\to\mathbf Z/p^k$，可规范化使 $\psi(t)=1$。定义
$$
   \Phi(g)=u^{-1}\pi(g)-p^a\psi(g)\pmod{p^{a+k}} .
$$
第二项与 $\psi(g)$ 的提升无关，且 $\Phi(t)=0$。若 $a>0$，模 $p$ 的 $\Phi$ 满，故 $\Phi$ 满并降到 $\mathrm{Cl}(K)_p$。若 $a=0$ 不作这个满射结论。特别当 $\mathcal G_p$ 无挠而 $p\mid h_K$ 时，$\mathcal G_p=\Gamma$，$a>0$ 且 $\#\mathrm{Cl}(K)_p=p^a$，与新结论矛盾。一个熟悉的子范围是 $p$-有理的 $K$：其最大全局 $p$ 外未分歧 pro-$p$ 群为自由群，故其交换化无挠；取复共轭反变直因子（$2$ 可逆）仍无挠。这个直因子恰是 $\mathcal G_p$，因为反变互反在唯一 $p$ 位杀掉 $\mathbf Z_p^\times$，而全环类商已经反变。这不声称所有 $K$ 都有 $p$-类或 $a>0$。

## 3. 对每个 $p$ 构造无限个不满足第二层的虚二次域

固定 $p$。在 $O/p^2$ 的范数一单位群取 $z$：其剩余类生阶 $p+1$ 的驯群，主单位分量阶为 $p$。可取非零迹零元 $v\bmod p$ 并乘 $1+pv$。令 $1\le x<p^2$ 代表 $\mathrm{Tr}(z)$，其模 $p$ 非零（迹零且范数一的剩余元阶至多四）。任取充分大且 $\ell\equiv1\bmod p^2,\ \ell\nmid x$ 的素数，令
$$
    K_\ell=\mathbf Q(\sqrt{x^2-4\ell^p}),\qquad
    \alpha=(x+\sqrt{x^2-4\ell^p})/2 .
$$
这是虚二次域。多项式 $X^2-xX+\ell^p$ 模 $p$ 有两个互异并互为 Frobenius 的非有理根，故 $p$ 惰性；模 $p^2$ 的根为 $z,\bar z$。$\alpha$ 为代数整数，$(\alpha),(\bar\alpha)$ 互素，因为共同的素理想必须同时除 $\ell,x$。其积为 $(\ell)^p$，故 $(\alpha)=\mathfrak a^p$ 且 $\mathfrak a$ 素于 $p$。但
$$
      (\alpha/\bar\alpha)^{p+1}\equiv z^{\pm2(p+1)}\not\equiv1\pmod {p^2}.
$$
因此该域不可能是所述原曲线的商域，$\mathfrak a$ 的普通类也必非平凡（若为主则 $K_\ell$ 的单位为 $\{\pm1\}$，惰性与 $p\equiv1\bmod12$ 已排两额外单位域）。若固定 $K_\ell=\mathbf Q(\sqrt{-d})$，则这些 $\ell$ 给曲线 $dY^2=4X^p-x^2$ 不同有理点。其光滑完备模型属 $(p-1)/2>1$，由 Faltings 只有有限多点；Dirichlet 定理给无限多个 $\ell$，故 $K_\ell$ 无限互异。这些域未预设已经满足此前的驯 $p+1$ 层筛选。

## 4. 与旧结论的界线

R58 §4 是导子 $p$ 的环类正合列分裂，同时允许非整数 $j$；本篇的高层非 $p$ 处用到整性。R1724/R1740 的初次退出、完整逆像和实际本位轴为输入。R1778、R1789 在给定 CM 标记的类数一范围有分裂 Frobenius 迹/反圆分射线角色的双深公式；此处的乘法坐标重用同一整代数事实，无需固定 CM 曲线且目标是随 $K$ 变化的普通环类群分裂。R1824 在 Hilbert 类域选择全素 CM 参考，未将 $H_{2h}/K$ 的局部惯性抽成直因子。本条件排除原商域不合格的子范围，整 $j$ 与非整 $j$ 的素数投影均尚未证明有限。


## 来源与核对

- [R1740](R1740-original-all-local-Cartan-types-Tate-depths-and-maximal-unramified-division-quotient.md)，(1740.1)、(1740.7) 与 §§1–2：原全局完整逆像及实际 LT 轴逐层一致；[R1898](R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md)，§§1–2、5：本位全部角色、整 $j$ 下其余射影惯性、全环类与反圆分正合列。本篇不以完整分点域为交换域。
- [R58](R58-ring-class-splitting-and-small-split-primes.md)，§4：已登记的导子 $p$ 分裂；本篇新增野层至 $p^{2h}$。双深乘法代数亦见 [R1789](R1789-original-anticyclotomic-Tate-ray-and-exact-split-trace-depth.md)，本篇的变化 $K$ 普通类群结论另付。
- J. S. Milne, [*Class Field Theory*](https://www.jmilne.org/math/CourseNotes/CFT.pdf)，V §§1、5：射线/普通类群正合列与 idèle 互反、存在定理；VI §4 的 Dirichlet 定理用于所取素数无穷。
- G. Faltings, [*Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*](https://doi.org/10.1007/BF01388432), Invent. Math. 73 (1983), 349–366；[1984勘误](https://doi.org/10.1007/BF01388572)。这里只用固定属大于一曲线的有理点有限性证明所造二次域互异无穷；不需要有效界。

root 逐式核对实际 Cartan 轴、整惯性、局部回缩、类群循环商及范数一单位的构造。新的同余确实能排每个 $p$ 的无限多个候选域，但不排每个 $p$ 的全部候选域；$a=0$ 及普通类数素于 $p$ 的情形必须保留。全部异常素数投影仍开放，无数学程序或样本扫描。
