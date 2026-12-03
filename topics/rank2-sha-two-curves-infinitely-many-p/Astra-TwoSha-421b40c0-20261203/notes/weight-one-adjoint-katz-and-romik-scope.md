# 同一权一 Gaussian θ 形式上的原中央配对与 adjoint 特例

2026-12-03。记 $K=\mathbb Q(i)$，$(d,b,\ell)=(137,1,137)$ 或 $(219,3,73)$。本笔记核对两个固定权一形式的文献接口。它没有新增通常 $\Sha$ 的无限素数结论。

## 两条不同的反圆分线

取 $\alpha:\mathbf F_\ell^\times\to\mu_4$ 四次，$\vartheta((z))=\alpha(x/y)$，其中 $(x,y)$ 为 $z$ 的两个 $\ell$ 分量。$\alpha(-1)=1$，故与高斯生成元无关；$\vartheta^c=\vartheta^{-1}$，且 $\vartheta^2=\chi_\ell\circ N$，$\chi_\ell$ 为 $\mathbb Q(\sqrt\ell)$ 特征。$\pi_\vartheta=\mathrm{AI}_{K/\mathbb Q}\vartheta$ 是固定权一尖点形式，$\mathrm{BC}_K\pi_\vartheta=\vartheta\boxplus\vartheta^{-1}$。

设 $\varphi_{u,m}$ 为 $E_u$ 的 $(2m+1)$ 次 Hecke 角色的酉化，统一选择与原中央值相应的共轭。固定 $m$ 时，以 $\varphi_{b,m}\vartheta^{-1}$ 扭转上述基变换，得到 $\varphi_{b,m}\boxplus\varphi_{d,m}$。由此产生的是原两中央值的乘积；[本会 R23](../results/R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) 已逐项保留 Waldspurger 局部试向量、完整 Euler、Gauss 相位和参考值，接通同一固定截面的原带符号根。另一种同一乘积的写法取 $\pi_{b,m}=\mathrm{AI}_{K/\mathbb Q}\varphi_{b,m}$。这种诱导对 $\chi_{-4}$ 自扭，$\pi_{b,m}\otimes\chi_\ell=\pi_{d,m}$。故 $K'_\ell=\mathbb Q(\sqrt{-\ell})$ 给
$$
L(s,\mathrm{BC}_{K'_\ell}\pi_{b,m})=L(s,\pi_{b,m})L(s,\pi_{d,m}).
$$
这是二次基变换的 Artin 形式主义，未断言固定局部试向量和目标 $p$ 进线已经在两实现间匹配。

Betina–Dimitrov 取的反圆分特征是 $\psi_-=\vartheta/\vartheta^c=\chi_\ell\circ N$，为有限二次 Artin 特征。其上 $H_\ell=\mathbb Q(i,\sqrt\ell)$。对每个在 $H_\ell$ 完全分裂且不除固定导子的 $p$，$\vartheta(\mathfrak p)=\vartheta(\bar{\mathfrak p})$，权一新形式在 $p$ 不规则。命题 1.11 的二次特例完全无条件。其显式公式为
$$
\operatorname{ord}_{v_0}(y_0)\,\mathscr L_-(\psi_-)
=2\log_p\!\bigl(g(y_0)/g\tau(y_0)\bigr).
$$
此比在 $v_0$ 为单位，在另一个 $g(v_0)$ 有非零赋值，所以不是单位根，其 $p$ 对数非零。定理 4.8 得到 $\mathcal C^0_\vartheta=(X)$，推论 4.13 给 $(L^-_{p}(\psi_-,X))=(X)$；引言末还明确同一个权一形式在 $K'_\ell$ 的两条 CM 分支中，该侧 adjoint Katz 因子同样有简单零。两个 $\ell$ 共同取 $p$ 完全分裂于 $\mathbb Q(i,\sqrt{73},\sqrt{137})$，平方类独立使密度恰为 $1/8$。[Betina–Dimitrov, Adv. Math. 384 (2021), Prop. 1.11, Th. 4.8, Cor. 4.13](https://arxiv.org/pdf/1907.09422)

这些理想位于特征零的完成局部环 $\overline{\mathbb Q}_p[[X]]$。简单零证明 $X$ 的一次系数非零，没有给其模 $p$ 为单位。更重要的是，$\varphi_{b,0}\vartheta^{-1}$ 仍含椭圆 Hecke 角色的非平凡无穷型，和上述二次 Artin 角色不同。该文 §4.3 式 (43) 的两变量 Rankin 商含 $L_1L_2/L^-_\vartheta$。其引用的 Hida–Tilouine 因子比较在倒置 $p$ 的 Iwasawa 环成立，并用一般辅助角色证明 $L_1,L_2,\Psi$ 与分母的高度一因子互素。沿一条特殊直线的一点消失，不能由此推出整个 CM congruence ideal 至少二阶。一个足够的实质新输入，是把反设下原椭圆配对的额外消失送到上述同一个 $X$ 方向的 $\mathcal C^0_\vartheta\subseteq(X)^2$。现有式 (43) 未给这个映射。[原文 §4.3，特别式 (43) 和推论 4.13](https://arxiv.org/pdf/1907.09422)

## CM 点的 Taylor 系数

- 对普通素数，Guerzhoy–Mertens–Rolen 命题 3.2 将整权、tame 级准模形式的 $q$ 同余传到 CM 值，周期取 $\omega_p^{p-1}=E_{p-1}(\tau_0)$。对 $D^nf$ 使用后，$n_1,n_2>A$、$n_1\equiv n_2\bmod (p-1)p^A$ 给模 $p^{A+1}$ 关系。严格下界排除将 $n=p-1$ 与 $n=0$ 直接比较。其定理 1.2 字面为半奇权；定理 1.3 固定复周期的选择引起 Krattenthaler–Müller 在 pp.2–3 的具体异议，在所讨论的常数解释下 $p=13$ 的周期预测与实际长度 18 冲突。此处只使用命题 3.2 的逐 $p$ 归一，不引用定理 1.3 为原规范的整周期。[Guerzhoy–Mertens–Rolen](https://arxiv.org/pdf/1904.09040) [Krattenthaler–Müller](https://arxiv.org/pdf/2304.11471)
- 罗密克的 $d(n)$ 取单一 $\theta_3$ 的 $2n$ 次导数。Wakhare 定理 2 限分裂素，移位 $n\mapsto n+(p-1)/2$ 要求 $n\ge(p+1)/2$；Krattenthaler–Müller 的素幂周期、最终消失陈述也都针对该固定 $\theta_3$。Kim–Lee 定理 1.3 允许 $2k\in\mathbb Z$，但只在 $\Gamma_1(4)$，惰素模 $p^a$ 的消失须 $a\ge2,\ n\ge(a-1)p^2$。Larson–Smith 定理 1.1 在 $\mathrm{SL}_2(\mathbb Z)$。这些结果均不提供带 $73,137$ 标记的一阶归一化根 $R^\theta_{p\pm1}/p$ 的非零。[Wakhare](https://arxiv.org/pdf/1909.01485) [Kim–Lee](https://arxiv.org/pdf/2109.08778) [Larson–Smith](https://arxiv.org/pdf/1406.2999)
- Rodriguez Villegas 的定理 4.1 对二元格及有限级给普通整值 $\theta$ 测度。定理 4.2、4.4 则只对判别式 $-11,-19,-43,-67,-163$ 的五条 Gross 曲线给乘积矩 $r_jr_k$。其注 4.4 为 $j\ge1$ 的 $r_{j+p-1}\equiv a_pr_j\bmod p$；其中 $K$、级、CM 点及起始指标均不能直接替换成本题输入。[Rodriguez Villegas, §§4.1–4.4](https://frvillegas.github.io/pdf/frv-cm-theta.pdf)
