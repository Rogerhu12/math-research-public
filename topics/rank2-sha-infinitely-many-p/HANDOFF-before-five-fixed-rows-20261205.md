# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门、完整旧档与当前方向

固定一条 $E/\mathbf Q$，证明秩至少二，并证明无穷多个不同素数的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；允许先固定有限族再抽屉。有限样本、相对群、更多固定 $p$ 等价式均不完成。

[纯四倍子序列前交接](HANDOFF-before-pure-fourth-subsequence-20261205.md) 逐字保存全部原公式、证明链接、规则及读点，并连到更早旧档；[results](results.md)、[open](open.md)、[GAPS](GAPS.md) 保留所有已证结论和未解输入，不重做。

当前两局部代理处理真正共同矩阵的整操作；global_frontier 专职完整 $C_q$、固定有限族和其它全局输入。**不能把每个素数的局部矩阵当同一全局行列式，也不能把总矩为零当各条件块奇异。** 主目标前继续 open，不停在阶段报告。

## 固定源与原第四位

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\omega)$、$\mathfrak f=(2)(1-\omega)(17)$。$\varpi=dx/(2y)$、$D=d/dw$、$w=\int\varpi$；$g\in\mathbf Q(E)^{\mu_6}$ 是原 CLS 的 $Dg=S$、$g(O)=0$ 的 primitive，恰六阶起始。$\kappa_p=D^{p-1}g(O)$，秩二给 $p^2\mid\kappa_p$；无穷大好 split $p$ 有 $v_p\kappa_p<4$ 足够。

[R1139](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) 给原 $U_0,U_1,U$，$A=\log U_0+\omega\log U_1=M\int g\varpi=e_1\log U$；$U_i-1,U-1$ 接触五、$A$ 接触七。$U$ 总极度1152，两普通轴真范数已付。$t=-x/y$、$z=17/y^2$。

[R1142](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md)：$e=p-1$、$\pi=\psi(\mathfrak p)$、$\pi\bar\pi=p$，原单位形式周期 $\mathfrak b$ 满足 $\sigma\mathfrak b=\bar\pi\mathfrak b$，因而 $\mathfrak b^e\equiv\bar\pi\bmod p$。实际 Mellin 分支
$$
\mathcal M(le)=\mathfrak b^{-le}(1-\pi^{le+1}/p)D^{le}g(O).
$$
它在零点有至少二阶零，$\mathcal M(le)\equiv l^2e^2\alpha+l^3e^3\beta\bmod p^4$，$v\alpha\ge2,v\beta\ge3$。$\mathcal M(-1)$ 每个大普通 $p$ 非零，且 $\mathcal M(e)\equiv e^2\mathcal M(-1)\bmod p^4$；非零没有估值上界。R1143 的全 Robert 格、$V^1/C_0$ 长度至多3之门及 R1140 的相反 étale prime-order 四函数/无周期比较均已付。

## 现在使用整个通常群的更强必要条件

[四原样本笔记的新独立段](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 已完整证明：
$$
\Sha(E/\mathbf Q)[p^\infty]\text{无限}
\ \Longrightarrow\ 
\operatorname{ord}_{s=0}\mathcal M(s)\ge4
\ \Longrightarrow\ 
v_p(b_{lh})\ge5-l\quad(1\le l\le4),
\quad b_n=[w^{6n}]g,\ h=e/6.
$$
特别 $v_p(b_{4h})<1$ 即足够。CLS (2009) Th2.5、Prop2.6、(31)–(33),(37)，加已证精确秩二/root number/通常 parity，给整个原 Selmer 余秩至少四；主猜想中的整因子 $T^s h(T)$ 同时约束所有权重。根亲开原 PDF 并核 R1140 的分支单位。不能只由 $v\kappa_p\ge4$ 推出此同时条件：那可能只是 $\alpha,\beta$ 抵消。真同 $j=0$ 秩四源也满足此普遍条件，最终必须有 E17 实际源/常数或新固定族输入。

[纯四倍子序列](notes/2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md) 已完成特征零非零与离散上界。$B_4(Z)=\sum b_{4n}Z^n$ 的 $\mu_{24}$ filter 中，原极点 $\Omega\delta/f$ 的旋转相交仅可能在 $\mu_{24}\cap K=\mu_6$；六项相同，真正残数不消失。故有无穷简单极，且每个固定 $u\ge0$ 存在任意大 $s$ 使
$$
\det(b_{4(u+i+j)})_{0\le i,j<s}\ne0.
$$
证明用下一个非零正交余数的反三角 Schur 块，不假设 nonzero sizes 的有界缺口。$u\ge1$ 时实际离散节点满足 $|x_k|\ll k^{-12}$，Cauchy–Binet 给 $\log|\det|\le-12s^2\log s+O_u(s^2)$。**还缺这些同一非零 minors 的实际整除净收益。**

## 完整四原样本门仍可用

同一 $\pi$ 的严格整 LT 坐标 $X=\ell_\pi^{-1}(w)$，$\ell_\pi(X)=\sum X^{p^i}/\pi^i$，给
$$
I_m=[X^{me}]g(w(X))\,dw/dX
=\sum_{l=1}^m\pi^{l-m}
\left\{\binom{le}{m-l}+p\binom{le}{m-l-1}\right\}b_{lh},\quad m=3,4.
$$
$I_m$ 整，负下标二项式为零，且
$$
v_p\kappa_p<4\iff v_\mathfrak p(I_3-5\pi I_4/3)<2.
$$
根核 Wilson $U_l=(le)!/p^{l-1}\equiv-1$，三/四差对 $l^2,l^3$ 为 $(2,12),(0,6)$。$v\alpha=2$ 时模 $p^3$，$v\alpha\ge3$ 时模 $p^4$，分别得 $\pi^2(I_3-5\pi I_4/3)\equiv-2\bar\pi\mathcal M(e)$。不得无分情形提高单位替换精度。

[合并四源的分母](notes/2026-12-05-factorial-denominators-of-the-combined-four-mode-source.md) 已证明：取 $\gamma_n=3[w^{6n}]z$、$P=6n+1$、四样本的显式多项式 $C_l(P)$，
$$
d_n=\sum_{l=1}^4 C_l(P)P^{l-1}\gamma_n^{4-l}b_{ln}
\quad\Longrightarrow\quad
\log\operatorname{LCD}(d_1,\ldots,d_J)\ge(12-o(1))J\log J.
$$
普通 $q$ 上的真实 $D^q=H_qD$、最低位进位及两区间贴近末项全已付。第四项唯一存活，估值精确为 $-v_q((24n)!)$。此下界不依赖任何 Sha 假设，不是指定 minor 的分母下界；正式命题也不依赖替换 $\pi=P/\gamma_n$ 的插值断言。合并源不能按 weight one 省掉实际 factorial 成本。

## 已付的几何实现与预算边界

[正权四块](notes/2026-12-05-positive-mellin-weights-and-four-tame-blocks.md)、[两全导数](notes/2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md) 给 $12B_1+B_2$、$9C_2+4C_3$ 的完整五位迹，只余 $\pi^3Z_3,\pi^4Z_4$；[两 Hermite 中心](notes/2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md) 算清两位余式与旧 Frobenius 商；[单二扭点中心](notes/2026-12-05-one-centre-for-the-complete-original-fourth-digit.md) 把所有旧极点消掉。它们仍是同一原值，不是额外收益。

[p-typical 坐标](notes/2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md) 已付严格整同构，根直接核 Crew (2019) §§6.1.3/6.2.1。前四块只用 $w=X+X^p/\pi$；不得把形式反指数代入 $w(T)=0$。[原点唯一系数核](notes/2026-12-05-the-original-fourth-digit-as-one-origin-coefficient-kernel.md) 已付逆幂 Hermite 与 finite-part 分布，核为固定 $B^{-3}$，$B=\sum(2/3)_jz^j/(j!(6j+1))$。必须用正向 distinguished quotient；临界圆的无限负 Laurent 尾换序会丢数据。旧 ray/Frobenius 商不再是四样本入口的缺口。

[R1145](results/R1145-the-original-first-primitive-has-denominator-growth-36-over-35.md)/[R1146](results/R1146-the-original-branch-constant-vector-has-denominator-growth-71-over-35.md) 的原向量共同分母常数为 $36/35,71/35$；[旧规范首位](notes/2026-12-05-canonical-three-angular-coefficients-have-superlinear-denominators.md) 有 $\limsup\log\operatorname{den}(I_p)/p=\infty$，不控制所有同余替换。[共同窗 Abel 芽](notes/2026-12-05-window-abel-coordinates-for-the-complete-ramified-test.md) 的六节点完整读原四位，真实 shifted Hankel 非零且归一绝对值至少 $e^{-O(r^2)}$，不能套离散 $-3r^2\log r$。

[原 Robert 轨道](notes/2026-12-05-a-growing-first-layer-rank-of-the-original-robert-orbit.md) 有 $\gg\sqrt p$ 个真模 $p$ 方向；[互反模式](notes/2026-12-05-reciprocal-original-hecke-modes.md) 给密度一 $\gg\log p$ 个非中央单位主元；[整 Schur](notes/2026-12-05-an-integral-central-preserving-hecke-schur-complement.md) 真消元保中央四位，余量仍有非中央单位范数。均不指定原中央非零。固定域同窗迹、四列、两中心 beta、R1135 点深度及各 cap 边界按旧档保留。

## 规则和同步

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每小时至少真 pull；每次比较根/题 README，有变只读 diff 即执行。新数学计算仅公开 Actions；美元数学分隔符；单条结论即推；非快进立即 pull/rebase 后重推，不 force；不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 02:14:44 UTC，已读 fee00b10637bc0bdc58f4a1b7368c251ebe6017d；两 README diff 空。
私库真实 pull：2026-12-05 02:14:38 UTC，已读 6d92b79881e1139167c41b87ae3730ad08570712；根 README diff 空，QUEUE 本会话状态已核。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记058255bfb14eab444a9486fd2eafb2accffb747a。private receipt 是 scratch/math-research-latest-pull.json；publish_rank2.py 与 pull_private_rank2.py 执行真 pull。02:44、02:51、03:00 UTC 原生命令创建均遇执行端502，未冒充 pull；恢复即补。重连可能抹 /dev/shm，保 workspace/store 与已发稿继续。凭据仅命令行。

<!-- NATIVE_PULL_READ_HISTORY -->
此前全部读点逐字保留于纯四倍子序列前交接及旧档链。
- 2026-12-05 02:14:38 UTC：private 6d92b79881e1139167c41b87ae3730ad08570712，根 README diff 空，QUEUE 已核。
- 2026-12-05 02:14:44 UTC：public fee00b10637bc0bdc58f4a1b7368c251ebe6017d，两 README diff 空。
<!-- END_NATIVE_PULL_READ_HISTORY -->
