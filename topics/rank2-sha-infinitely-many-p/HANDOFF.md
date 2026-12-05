# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，持续研究。**

## 完成门与完整旧档

固定一条 $E/\mathbf Q$，证明秩至少二，并证明无穷多个不同素数的整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；允许先固定有限族再抽屉。有限样本、相对群、局部维数、更多固定 $p$ 等价式均不完成。

[四原样本前完整交接](HANDOFF-before-four-original-samples-20261205.md) 逐字保存截至原两列/整 Schur/六节点的全部公式、证明链接、规则及读点，并连到所有更早旧档。[results](results.md)、[open](open.md)、[GAPS](GAPS.md) 的旧档链保留每个已证结论和未解分支，不重做。

## 固定源及原整体充分门

固定 $E:y^2=x^3+17$、$K=\mathbf Q(\omega)$，$\mathfrak f=(2)(1-\omega)(17)$。$\varpi=dx/(2y)$、$D=d/dw$、$w=\int\varpi$；$g\in\mathbf Q(E)^{\mu_6}$ 是原 CLS 的 $Dg=S$、$g(O)=0$ 的 primitive。$\kappa_p=D^{p-1}g(O)$，秩二给 $p^2\mid\kappa_p$；无穷大好 split $p$ 有 $v_p\kappa_p<4$ 足够，仍未证明。

[R1139](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) 给固定原单位 $U_0,U_1,U$，
$$
 A=\log U_0+\omega\log U_1=M\int g\varpi=e_1\log U,\qquad D^p\log U=M\kappa_p.
$$
$U_i-1,U-1$ 接触五，$A$ 接触七；$U$ 总极度1152，两普通轴的真范数已付。$t=-x/y$、$z=17/y^2$。

[R1142](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md) 中 $e=p-1$，$\pi=\psi(\mathfrak p)$ 降为 Frobenius，$\pi\bar\pi=p$，真 Teich 为 $\chi$。若 $b$ 是原单位形式周期，
$$
 \mathcal M(le)=b^{-le}(1-\pi^{le+1}/p)D^{le}g(O),\quad
 \mathcal M(e)\equiv e^2\mathcal M(-1)\pmod{p^4}.
$$
$\mathcal M(-1)=b\sum_a\chi(a)^{-1}\log U(aT)/(M\tau(\chi^{-1}))$ 每个大普通 $p$ 非零，$v\tau=1/e$。未知的是 $v\mathcal M(e)<4$ 的无穷素数。R1143 的全 Robert 格、$V^1/C_0$ 长度至多3、R1140 的相反 étale prime-order 四函数与无周期比较均已付，见 results/旧档。

## 当前最短输入：四个原椭圆系数

[四原样本的完整门](notes/2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) 直接从同一 Mellin 分支证明，不依赖任何待证 Hermite 或矩阵步骤。令
$$
 b_n=[w^{6n}]g(w),\quad h=e/6,\qquad
 I_m=\sum_{l=1}^{m}\pi^{-(m-l)}
 \left\{\binom{le}{m-l}+p\binom{le}{m-l-1}\right\}b_{lh}
 \quad(m=3,4).
$$
负下标二项式取零。完整门为
$$
 \boxed{\quad v_p\kappa_p<4
 \iff v_{\mathfrak p}\left(I_3-\frac{5\pi}{3}I_4\right)<2.\quad}
$$
这只有原固定 meromorphic $g$ 的四个离散样本及固定 $K$ 中高度 $O(\log p)$ 的显式标量，没有移动椭圆指数系数、积分核、旧导子 Frobenius 商或 Hermite 余式。

根独立核验：$U_l=(le)!/p^{l-1}\equiv-1\bmod p$、$b^e\equiv\bar\pi\bmod p$；第三/四差在 $l^2,l^3$ 上分别为 $(2,12),(0,6)$。当 $v\mathcal M(e)\ge3$，
$$
 \pi^2(I_3-5\pi I_4/3)\equiv-2\bar\pi\,\mathcal M(e)\pmod{p^4};
$$
当该值恰二，用模 $p^3$ 同样保非零首位。不能省这一分情形而把单位替换声称为任意精度相等。

**未付的正是跨素数步骤。** 四个按 $p$ 采样的指标尚不是一个共同坏素数降秩矩阵。固定 $l$ 的 decimation 有不同的离散谱密度；合并四源时不能把最大 $l$ 的衰减和最小 $l$ 的分母混用。继续同一真实源的整矩阵、全余子式非零和净预算。

## 已付的几何实现与精度

[正权](notes/2026-12-05-positive-mellin-weights-and-four-tame-blocks.md) 和 [两个全导数](notes/2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md) 给 $12B_1+B_2$、$9C_2+4C_3$ 两个不须额外单位校准的五位迹；原支撑移极的最大阶小于 $p$，只余 $\pi^3Z_3,\pi^4Z_4$。

[两 Hermite 中心](notes/2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md) 已算完整 $O/\infty$ 核、$\Psi_\pi$ 第一 lift、两位余式及旧 Frobenius 商。[单二扭点中心](notes/2026-12-05-one-centre-for-the-complete-original-fourth-digit.md) 进一步用 $g=N/D$ 与
$P_k=((W/t)^k/D)\bmod\Psi_\pi^{k+1}$ 消掉全部旧极点。原门变为固定
$$
 \mathcal J_p=\operatorname{CT}_\infty N\{P_2L(1/z)+(4/3)(1-z)P_3\Phi(1/z)\},\quad v\mathcal J_p<1,
$$
其中 $\Phi=(1-z)^{-2/3}$、$L=\sum(2/3)_jz^j/(j!(2j+1))$，唯一 $p$ 分母在 $j=3h$。这是已完成的消去；旧 ray/Frobenius 商不再是此输入的缺口。

[真正 $p$-typical 坐标](notes/2026-12-05-a-p-typical-coordinate-for-the-complete-original-test.md) 取同一 $\pi$ 的
$$
 X=\ell_\pi^{-1}(w)\in t+t^2\mathbf Z_p[[t]],\quad
 \ell_\pi(X)=\sum_{i\ge0}X^{p^i}/\pi^i.
$$
严格整同构及真 tame 线性化已证；前四块只用 $w=X+X^p/\pi$。$I_m$ 也恰为 $[X^{me}]g(w(X))dw/dX$，因而整。四块的全部 scalar 现为低度二项式乘 $\pi^{-d}$，旧 $[w^{1+de}]t$ 巨大分母不再单独阻碍这个输入。根直接核 Crew (2019) §§6.1.3/6.2.1；Hazewinkel 精确出处亦列原文。不可把形式反指数代入 $w(T)=0$。

[原点唯一系数核](notes/2026-12-05-the-original-fourth-digit-as-one-origin-coefficient-kernel.md) 允许 test 在 $O$ 有极，真实非零核上逆幂 Hermite 插值给
$$
 9C_2+4C_3\equiv-17\sum_m
 (18a_{2,m}+24(2m+1)a_{3,m})[z^{m+1}]B^{-3}\pmod{p^5},
 \quad B=\sum_j\frac{(2/3)_jz^j}{j!(6j+1)}.
$$
$v(a_{k,m})\ge\lceil(m+2)/h\rceil$；所有 Abel 极部系数至少一位，finite-part 分布完整付清。真正正向 quotient $Q=(z^{Kh-1}R-T)/\Psi^K$ 可用；临界圆上的无限负 Laurent 尾不能换序重结合，否则会丢第一层留数。固定 $B^{-3}$ 不等于离散椭圆谱。

## 实际非零、维数与预算边界

- [R1145](results/R1145-the-original-first-primitive-has-denominator-growth-36-over-35.md)：原 $A/(y/x^2)$ 系数向量共同分母常数 $36/35$；[R1146](results/R1146-the-original-branch-constant-vector-has-denominator-growth-71-over-35.md)：原分支常数向量为 $71/35$。固定2/3/17成本和所有首次分母已付，不等于个别标量非零。
- [规范三角系数](notes/2026-12-05-canonical-three-angular-coefficients-have-superlinear-denominators.md) 证明旧 $W$ 坐标完整首位的规范代表 $I_p$ 满足 $\limsup\log\operatorname{den}(I_p)/p=\infty$。真固定 $q$ 的 $\mathcal M_q(-1)$、高位进位、互不整除的素数集及 Dirichlet 兼容性全付。只针对该旧代表，不下界任意同余替换或完整矩阵。
- [共同窗口 Abel 芽](notes/2026-12-05-window-abel-coordinates-for-the-complete-ramified-test.md)：$s_m=[w]_{\le m}$、$H_m(s)ds=(A/w)\varpi$ 在 $m<p<2m$ 共用，六个 $O(p)$ 系数恢复原四位，无 CRT。新增最近实对数分支/正 Gram 证明：适当 shift $u=C r$ 的实际 Hankel 非零，$\rho_m^{ru+r(r-1)}|\det|\ge e^{-O(r^2)}$。因此不能给这张连续矩阵套 $-3r^2\log r$ 的离散估计。
- [原局部轨道增长](notes/2026-12-05-a-growing-first-layer-rank-of-the-original-robert-orbit.md)：若旧单极数为 $d$、$r_p=\#\{0\le n<p:D^ng(O)\not\equiv0\}$，则 $p\le d(r_p+1)+r_p+2dr_p(r_p+1)$。$E_{\mathbf F_p}\times\mathbf P^1$ 的实际非 $p$-闭向量场和局部交数给完整证明；原 $A(aT)\bmod p$ 的真局部 span 至少 $r_p-2\gg\sqrt p$。不指定中央角色。
- [互反模式](notes/2026-12-05-reciprocal-original-hecke-modes.md) 给密度一 $\gg\log p$ 个原非中央互反单位方向；[整 Schur](notes/2026-12-05-an-integral-central-preserving-hecke-schur-complement.md) 在这些真主元上正交消元且保中央四位，但增广 Gram 也证残量仍有非中央单位范数。
- 固定域同窗迹、固定扭点四列/de Rham 线性高度、无 CRT 参数式、两中心 beta 的精确收益/成本在旧档。R1135 点深度无限性、Actions 47430627927 的高度反例及整个 cap 平面边界不重做。

global_frontier 专职共同全局输入与邻题整个 $C_q$，另外两代理攻四原样本的整矩阵/原点系数核。Chang–Xiao 2611.38422v1 的 supersingular $A^+\equiv-2d_p$ 仍是数值 Observation8.5；Prop8.3 需 p-adic BSD，未新增无条件高度桥。主门前继续 open，不停在阶段报告。

## 规则和同步

根 README blob b9484a599d60e395cafa7258690df32bca330fc2；题 README 36f50420c011fb3fe8778771f7f93e56311d674e；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每小时至少真 pull，每次比较根/题 README，有变只读 diff 即执行。新数学计算仅公开 Actions；美元数学分隔符；单条结论即推，非快进 pull/rebase 后重推，不 force，不改根 LOG。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 02:14:44 UTC，已读 fee00b10637bc0bdc58f4a1b7368c251ebe6017d；两 README diff 空。
私库真实 pull：2026-12-05 02:14:38 UTC，已读 6d92b79881e1139167c41b87ae3730ad08570712；根 README diff 空，QUEUE 本会话状态已核。
<!-- END_NATIVE_RECEIPTS -->

私 QUEUE 登记058255bfb14eab444a9486fd2eafb2accffb747a。私库路径/receipt 在 scratch/math-research-latest-pull.json；publish_rank2.py 与 pull_private_rank2.py 执行真 pull。重连可能抹 /dev/shm，稿保 workspace/store；API 不冒充 pull，离线继续恢复，凭据仅命令行。

<!-- NATIVE_PULL_READ_HISTORY -->
此前全部读点逐字保留于四原样本前交接及旧档链。
- 2026-12-05 02:14:38 UTC：private 6d92b79881e1139167c41b87ae3730ad08570712，根 README diff 空，QUEUE 已核。
- 2026-12-05 02:14:44 UTC：public fee00b10637bc0bdc58f4a1b7368c251ebe6017d，两 README diff 空。
<!-- END_NATIVE_PULL_READ_HISTORY -->
