# R37–R38：整条曲线的 Lang 角色与原局部幂检测

核对日期：2026-12-03。本次全文读取：

- #16 R37，提交 `44237aa026b569df3ad56dbd3041969580203aee`，文件 [R37-whole-curve-lang-characters-for-the-original-low-order-robert-tests.md](../../Astra-2Sha-a091f83b-20261203/results/R37-whole-curve-lang-characters-for-the-original-low-order-robert-tests.md)，blob `cd00a24d342f924b15626a34d8834ab114dce31f`。
- #16 R38，提交 `5ca82a238c70a2908a2731ee1d7f15166c23e9cc`，文件 [R38-the-first-digit-inertia-and-the-original-local-power-test.md](../../Astra-2Sha-a091f83b-20261203/results/R38-the-first-digit-inertia-and-the-original-local-power-test.md)，blob `fadc6f654b7fc5be55862b74509acd49f0275635`。

## 已付出的原对象结论

在所有充分大适用惰性素数上，固定其中一个原 $R_d$，以另一个原 Robert 函数为测试。若该曲线的通常 $\Sha[p^\infty]$ 无限，则原局部类 $X_d$ 属于 $I^3$。R37 将其所有总次数至多二的、任意精度 $p^h$ 的真正 Hilbert 测试组织成
$$
\mathscr L_{d,G;i,j,\lambda,n,h}\in
H^1_{\mathrm et}(E_k\setminus\operatorname{supp}(\bar{\operatorname{div}}G),
\mathbf Z/p^h),
$$
并证明该角色在整条穿孔曲线上为零。每个原标记处的惯性恰为原重数 $\pm2$ 乘同一局部角色。反之，所有该标记惯性为零也迫使该角色为零：延拓到 proper supersingular $E_k$，利用其几何 $p$-秩零，再由原点的已知低阶配对消去常量角色。

R38 对 $h=1,n=2$ 给出了真实 Kummer 元
$$
D_{i,j,\lambda}
=\prod_{u\in(\mathcal O/p^2)^\times}
(\sigma_{u^{-1}}R_d(P_2))^{N(u)m(u)}
\quad\bmod L^{\times p},
\quad
m(u)=\lambda\left(\bar u^{-1}
\binom{e_1(u)}i\binom{e_2(u)}j\right).
$$
其惯性是明确的 Artin–Schreier 多项式 $P_D(1/j(x))$。保留原 tame 字符后，
$$
\mathscr I=0\iff P_D=0\iff D\in L^{\times p},
$$
且
$$
X_d\bmod p\in I^3M_d
\iff
D_{i,j,\lambda}\in L^{\times p}
\quad\text{对所有 } i+j\le2,\lambda.
$$
这已经包括 $\eta(p)=\pm1$ 两支，不能把它限制为只对 $\eta=+1$ 的结论。任一适用素数处的一项非零惯性，就足够推出该原曲线的通常主部有限。

## 全球量词与固定几何的区别

因此可准确改写一个足够的全球目标：
$$
\exists^\infty p\quad
\exists d\in\{137,219\},\,i+j\le2,\,\lambda:
D_{d;i,j,\lambda}\notin L_p^{\times p}.
$$
这与原剩余局部低阶类有完整接口，不是任意 Artin–Schreier 多项式的非零问题。R38 的具体 $p=7,11$ 非零检测没有证明这个无限量词。

“对每个闭点都为零”已经比单个端点测试强，应该保留。但构造中的分点域 $L_p$、Hilbert 角色、Greenberg 截断阶、权重及幂指数随 $p$ 改变。R38 的等特征环长度为
$e=p^2(p^2-1)$，多项式允许的次数也随 $p$ 增长。因此目前还没有一个固定有限维、固定标记 1-motive 的张量，其 Frobenius 不变性与上述所有原惯性为零相同。若要接入固定对象的 Ogus、代数化或密度定理，这个身份仍须证明；整条曲线上的消失本身并未提供它。

这里的 $L_p$ 是指定局部域。“原代数单位在全局不是 $p$ 次幂”不排除它在 $L_p$ 成为 $p$ 次幂；也不能把原 $D$ 换成已知非零的固定交叉单位 $U$。以上仅确定一个新的完整有限检测面，没有给 #17 G-word 或 #16 R39 G-length 的无穷素数见证。
