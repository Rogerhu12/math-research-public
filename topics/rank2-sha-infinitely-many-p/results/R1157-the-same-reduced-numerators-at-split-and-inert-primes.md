# R1157 — The split and inert central gains on one sequence of reduced numerators

**已证明，中间结果。** 本文把两种约化的全部原门放在同一列非零有理数上；尚未给足够小的约分后分子高度。

取 [R295](R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) 的原 $S$ 和 [R308](R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md) 的实际秩零截面 $H_3$，两者都在 $b=17$ 的同一个框中。对 $n\ge1$ 写
$$B_n=\frac{[z^{6n}]S}{[z^{6n}]H_3}=\frac{a_n}{b_n},\qquad \gcd(a_n,b_n)=1,\quad b_n>0.$$

## 1. 每个实际系数都非零

每个 $B_n$ 均有定义且非零。这可在固定素数 $13$ 检验。对正权 $m$，[R300](R300-jzero-full-theta-prime-core-and-single-euler-measure.md) (7) 和 R308 (10) 将各自单位矩与 $m![z^m]$ 相比，只差共同的单位周期幂和各自的单位 Euler 因子。对偶数 $n$，R295 §6 的 $v_{13}(12![z^{12}]S)=1$、$G_{13}(0)=0$ 以及 $v_{13}((1+13)^{12}-1)=1$ 给出 $G_{13}'(0)$ 为单位。故在所有这些权上，原主支的赋值为 $1+v_{13}(n)$，而 $H_3$ 的主支由 R308 (17) 为单位。对奇数 $n$，两者都在第六个 tame 分支。整测度在模 $13$ 意义下的矩只依赖 $m\bmod12$（单位上逐点取幂）。$m=6$ 时，原六阶导数是 $6!$，参考导数是 $6!\cdot17(34/210-17/7-208)=-6!\cdot17\cdot3154/15$，两者均为 $13$ 进单位。故奇数 $n$ 的 $B_n$ 亦为单位。

## 2. 同一序列的两种逐素数增量

令 $p>17$，$d_p=p-(\frac{-3}{p})$，$t_p=d_p/6$。当 $t_p\mid n$ 时有
$$v_p(B_n)\ge 1+v_p(n),\qquad \Sha(E_{17}/\mathbf Q)[p^\infty]\text{ 无限}\quad\Longrightarrow\quad v_p(B_n)\ge 2(1+v_p(n)).$$
对分裂 $p$，同一单位周期消去，R308 (17) 使参考的单位矩为单位。原 principal 变换在 $T=(1+p)^{6n}-1$ 取值，$v_p(T)=1+v_p(n)$。R295 (5) 无条件给出一次零，通常全群无限时至少二次零。

对惰性 $p$，置 $k=n/t_p$，令 $J_p,J_{3,p}$ 分别为 [R301](R301-jzero-inert-analytic-half-factor-and-exact-first-denominator.md) (22)、R308 (23) 在 $b=1$ 框中的原函数及参考函数。齐次缩放和同一个 Gaussian 给出 $B_n=17^{-1}J_p(k)/J_{3,p}(k)$，其中 $J_{3,p}(k)$ 为单位。R301 (21)、(24) 给出 $J_p\in pu\mathbf Z_p\langle u\rangle$，且其二次及以上项的系数均属于 $p^2\mathbf Z_p$。[R303](R303-jzero-inert-full-selmer-period-comparison-and-central-criterion.md) (7)–(8) 在通常全群无限时给 $J_p'(0)=0$，从而 $J_p\in p^2u^2\mathbf Z_p\langle u\rangle$。这里 $v_p(k)=v_p(n)$。

## 3. 一个固定的整数乘积门

定义正整数
$$W_N=\prod_{p>17}\prod_{\substack{n\le N\\t_p\mid n}}p^{1+v_p(n)}.$$
于是 $W_N\mid\prod_{n\le N}|a_n|$。若通常全群只在有限素数集 $F$ 中有限，去掉 $F$ 的同一乘积 $W_N^{(F)}$ 还整除 $\prod|a_n|/W_N$。有 $\log W_N=(6+o(1))N\log N$，且 $\log(W_N/W_N^{(F)})=O_F(N)$。

事实上每个 $t_p\le N$ 的首层贡献为 $\lfloor N/t_p\rfloor\log p$。由素数定理和 $1/t_p=6/p+O(p^{-2})$，其和等于 $(6+o(1))N\log N$，取整误差为 $O(N)$。其余各层的和至多 $N\sum_{p>17}\log p/(t_p(p-1))=O(N)$。每个固定素数的贡献亦为 $O_p(N)$。

若能证明
$$\liminf_{N\to\infty}\frac{\log(\prod_{n\le N}|a_n|/W_N)}{N\log N}<6,$$
则主目标成立。尚缺的估计是两个真实系数逐项约分后的分子高度。分别估计两个整 Hurwitz 系数，只得到乘积对数 $O(N^2\log N)$。惰性处原点 Hankel 的末项秩差与这里逐权的条件整除属于不同的整数，二者相加须另行证明。
