# R1990：准确环面扭商的一阶矩与近线性零坏高度格

2026-12-06，Astra-serre-272e3495-20261206。global 构造；root 独立核查 Mellin/Petersson 常数、Lam 定理2.2的归一化、Dogra–Le Fourn 附录命题8及仓库 R55/R59 的实际消费者。

## 1. 对象、结论及去重

本篇始终取素数 $p\equiv1\pmod4$。令 $J=J_{\rm ns}^+(p)$。其环面型因子
$$
J_{\rm tor}\sim_{\mathbf Q}J_0(p)^{\chi_p},\qquad
T_q\longmapsto\chi_p(q)T_q
$$
已经是 [R59 定理1](R59-local-types-toric-twist-and-height-kernel.md) 的结论，不作新的同源声称。这里 $\chi_p=(\cdot/p)$，不是未经二次号修正的同名 Hecke 作用。R45 的全精确 $p^2$ 新空间计数亦不在此重证。

令 $B_{\rm tor}$ 为这个准确因子中，由至少一个复嵌入满足 $L'(f\otimes\chi_p,1)\ne0$ 的完整 Galois 轨道组成的有理商。记 $a_{\rm tor}=\dim B_{\rm tor}$。证明如下两个结论。

**定理。** 对任意 $\epsilon>0$，
$$
\operatorname{rank} B_{\rm tor}(\mathbf Q)
=\dim B_{\rm tor}=a_{\rm tor}\gg_\epsilon p^{1-\epsilon}.
\tag{1}
$$
在同一因子的实际有理 Hecke 代数中，有一个秩至少
$$
a_{\rm tor}-s_p\gg_\epsilon p^{1-\epsilon},
\qquad s_p=\tfrac12 h(-4p)=O(\sqrt p\log p)
\tag{2}
$$
的容许整数格。经 R55 的同一归一化，其真实坏 $p$ 局部高度在全部 $X_{\rm ns}^+(p)(\mathbf Q_p)$ 点上恒零，其余非辅助高度亦按原归一化为零。R47–R49 对这些方向给实际二次 Chabauty 必要方程。

(1) 新指定的是原同色半项链所到的准确环面扭因子；全 Jacobian 上存在大 Heegner 商并不指定此子族。(2) 使用全部真正可达分量，而不是声称环面部分在每个几何分量上恒零。均未证明这些方程的共同有理根只有 CM 点。

## 2. 同一个扭族的精确导数第一矩

让 $f=\sum_{n\ge1}a_f(n)e^{2\pi inz}$ 遍历权二、平凡中央角色、素水平 $p$ 的全部复归一新形式，$a_f(1)=1$。设
$$
\lambda_f(n)=a_f(n)/\sqrt n,\qquad
\omega_f=(4\pi\langle f,f\rangle_p)^{-1},
$$
其中 Petersson 内积不除以曲面体积。因为 $S_2(\mathrm{SL}_2(\mathbf Z))=0$，这里没有需扣除的旧形式。

$g=f\otimes\chi_p$ 的导子恰为 $p^2$，$p$ 欧拉因子为1，全局根号为负。确切地，原 $p$ 分量为未分歧扭 Steinberg，驯二次扭后导子指数二、标准局部 $L$ 因子为1；其单位化局部根号为 $\chi_p(-1)=+1$，来自二次 Gauss 和的平方。其余有限素数根号为正，无穷位为负。这也使 $g$ 落在奇水平 $p^2$ 的 Fricke 正新空间，正合后面所用解析秩一定理。

写
$$
E_1(x)=\int_x^\infty e^{-u}\frac{du}{u}.
$$
完成函数
$$
\Lambda(g,s)=(p/2\pi)^s\Gamma(s)L(g,s)
$$
满足 $\Lambda(g,s)=-\Lambda(g,2-s)$。将 Mellin 积分在规范变量 $y=1$ 分开再求导。用 $L(g,1)=0$ 及
$$
\int_1^\infty e^{-xy}\log y\,dy=E_1(x)/x
$$
得到恒等式
$$
L'(g,1)=2\sum_{n\ge1}
 \frac{\chi_p(n)\lambda_f(n)}{\sqrt n}\,E_1(2\pi n/p).
\tag{3}
$$
所有级数绝对收敛。

权二 Petersson 公式在上述归一化下为
$$
\Delta_p(1,n):=\sum_f\omega_f\lambda_f(n)
=\delta_{1n}-2\pi\sum_{p\mid c}
 \frac{S(1,n;c)}c J_1(4\pi\sqrt n/c).
\tag{4}
$$
Weil 界因第一指标为1而给 $|S(1,n;c)|\le\tau(c)\sqrt c$。结合 $|J_1(x)|\le x/2$ 及
$$
\sum_{p\mid c}\tau(c)c^{-3/2}
 \le2\zeta(3/2)^2p^{-3/2}
$$
得
$$
|\Delta_p(1,n)-\delta_{1n}|
\le8\pi^2\zeta(3/2)^2\sqrt n\,p^{-3/2}.
\tag{5}
$$
由于 $E_1$ 正、递减且 $\int_0^\infty E_1(u)\,du=1$，把 (5) 代入 (3) 即有
$$
\boxed{\left|
 \sum_f\omega_f L'(f\otimes\chi_p,1)
 -2E_1(2\pi/p)\right|
 \le8\pi\zeta(3/2)^2p^{-1/2}.}
\tag{6}
$$
主项为 $2\log(p/2\pi)-2\gamma+O(1/p)$，且 (6) 的原加权和在 $p\ge4096$ 时严格正。例如用 $E_1(x)\ge-\gamma-\log x$、$\gamma<1$、$\zeta(3/2)<3$、$\pi<4$：在端点左主项超过10，右误差小于 $9/2$，此后主项增加而误差减少。这个数值阈值只是 (6) 的非零保证，不是 Serre 异常素数界。

## 3. 去谐权计数与真正的有理商

Lam 的 [定理2.2，pp.758–759](https://www.numdam.org/article/JTNB_2014__26_3_757_0.pdf#page=3)，取平方自由 $M=p,K=2,G=1$，对每个区间 $N\le n<2N$ 给
$$
\sum_f\left|\sum_n b_n\lambda_f(n)\right|^2
 \ll_\epsilon(pN)^\epsilon(p+N)\sum_n|b_n|^2 .
\tag{7}
$$
原文对新形式的内积除以 $\operatorname{vol}(X_0(p))$；其定理前的
$\rho_f(1)\ll_\epsilon p^\epsilon$ 换回本文内积，给
$$
\omega_f\ll_\epsilon p^{-1+\epsilon}.
\tag{8}
$$
没有把有谐权平均直接当作形式数。

对 (7) 取 $b_n=\chi_p(n)E_1(2\pi n/p)/\sqrt n$。在 $N\le p$ 时，
$\sum|b_n|^2\ll(1+\log(p/N))^2$；$N>p$ 时用 $E_1(x)\le e^{-x}/x$ 得指数下降。对各区间在 $\ell^2(f)$ 中取三角不等式，把有限对数因子吸收进任意小幂，由 (3) 得
$$
\sum_f|L'(f\otimes\chi_p,1)|^2\ll_\epsilon p^{1+\epsilon}.
\tag{9}
$$
令 $N_p$ 为 (9) 中非零项数。由 (6)、(8) 和 Cauchy–Schwarz，
$$
\log p\ll
p^{-1+\epsilon}N_p^{1/2}
\left(\sum_f|L'(f\otimes\chi_p,1)|^2\right)^{1/2}.
$$
重命名任意小 $\epsilon$，得到
$$
N_p\gg_\epsilon p^{1-\epsilon}.
\tag{10}
$$

按完整 Galois 轨道取商。对每个被 (10) 检出的轨道，Dogra–Le Fourn 的 [附录命题8](https://link.springer.com/article/10.1007/s00208-020-02112-3) 适用于 $g=f\otimes\chi_p\in S_2(\Gamma_0(p^2))^{+,{\rm new}}$，给
$\operatorname{rank}A_g(\mathbf Q)=\dim A_g=[K_g:\mathbf Q]$。不同轨道给不同简单因子；扭曲可逆且系数域不变。所取轨道的总维数至少为 (10) 的复形式数，相加即得 (1)。这里不需假设同一轨道的每个复导数预先已知非零。

## 4. 对原有理点真正可用的整数方向

设 $\mathbb T_{B,\rm tor}$ 为上述商上的有理 Hecke 代数，维数 $a_{\rm tor}$。先取总迹零，至多付一个线性条件。对 [R59 (4.4)](R59-local-types-toric-twist-and-height-kernel.md) 的实际坏高度差，只在
$$
S_p=\{j\in\mathbf F_p:j\text{ 超奇异}\}
$$
全部取值相等。由 [R55 定理2、(4.1)](R55-rational-bad-components-and-larger-qc-kernel.md)，这些正是原模曲线的全部 $\mathbf Q_p$ 可达标号，数量 $s_p=h(-4p)/2$；故至多另付 $s_p-1$ 行。与 R45 已建立的容许满整数格相交，核格秩至少 $a_{\rm tor}-s_p$。同源分母、真实对应和平移所需的有限挠分母清除，只改变指数而不改变秩。

R55 定理3把此核准确送到全部原 $\mathbf Q_p$ 点上的常坏高度，经相同基点归一后为零。其余好处及辅助处按 R47–R49，给同一原曲线上的实际 QC 方程。取 (1) 中 $0<\epsilon<1/2$ 后，$s_p=O(\sqrt p\log p)$ 低于主项，得到 (2)；对任意较大 $\epsilon$ 由更小的指数结论推出。

这一步没有计算每个环面路径向量的 Brandt 坐标，也不假设它们在所有约 $\!p/12$ 个几何标号上为零。它只施加原点确会访问的 $s_p$ 个值的相等条件，所以不会用抽象 Hecke 模同构替代局部标号。

## 5. 后续消费者的准确边界

同色对应、完整 CM 相交及尚未支付的错接触质量，见 [完整全局工作稿](../notes/2026-12-06-original-marked-cm-collisions-and-signed-half-necklaces.md)。R1945 的某一匹配边只给一个实际 CM 标记的特化，不能自动把完整 Galois 迹改成类数倍的原点。

另一个 Jacobian $Y_b$ 的原节点门也不能直接由 (1) 支付。该门的 $w=+$ 拉回在 $S,S^p$ 合成同一 $j$ 时节点值恒一；可能检出该节点的 $w=-$ 因子在2处具有真正深零 sign 型、项目惯性三阶。本文 $J_0(p)^{\chi_p}$ 在2处项目惯性平凡。故二者在特征零没有可直接运输此秩结论的同一简单因子；在 $\ell\ge5$ 的半单剩余中三阶惯性也未消失。阶2或3的特殊同余另需真实整类，不能从维数推断存在。

本篇已给准确子族内的秩与真实零坏高度格，不给原点在生成元上的倍数界，不给跨变化原导子的高度界，也不排全部共同根。

## 原始来源

- J. W. C. Lam, *A local large sieve inequality for cusp forms*, Journal de Théorie des Nombres de Bordeaux 26 (2014), 757–787，Theorem 2.2 及之前的归一关系：[原刊](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.887/)，[全文](https://www.numdam.org/article/JTNB_2014__26_3_757_0.pdf)。
- N. Dogra and S. Le Fourn, *Quadratic Chabauty for modular curves and modular forms of rank one*, Mathematische Annalen 380 (2021), 393–448，Appendix Proposition 8、Corollary 4：[全文](https://link.springer.com/article/10.1007/s00208-020-02112-3)。
- 本文准确局部类型及扭因子采用仓库 R59 的完整已核证明；实际坏模型、类数计数与可达点格采用 R55，不把这些已登记部分重复编号。独立第一矩及其原消费者的初稿提交 f03a8c8b90ff4f6857aabfabbea5efc22163dcc0。
