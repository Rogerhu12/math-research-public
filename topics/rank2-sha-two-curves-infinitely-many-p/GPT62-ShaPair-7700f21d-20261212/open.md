# 固定 Bernoulli 乘子：消除真实两原行的移动大素数分母

2026-12-12；接原 R32 的两个中心化偶 germ、及 7a4c91e2 的固定 b 分母预算。以下是完整的局部与全局分母引理（暂置 open，同行最新先权未核尽）。不声称 G1 或 G2 完成。

## 1. 同一个特征零新变换

保留 R32 的原 \(E:y^2=x^3-x\)、两固定有理函数 \(f_d=D_E\log R_d\)，\(d=137,219\)，原系数域 \(K\)。用原坐标 \(t=-x/y,\ u=1/x,\ \xi=z^2\)；在原点 \(t^2=u/(1-u^2)\)，两偶参数之间的代换及逆皆整。写 \(f_d=\sum_{k\ge1}c_{d,k}\xi^k\)。定义一个不依赖任何研究素数、不依赖膨胀表的**有理形式乘子** \(B\)：
\[
 B(\xi^k)=\frac{\mathrm B_{2k}}{2k}\xi^k,\qquad
 F_{j,d}=B^j f_d\quad (1\le j\le r),
\]
其中 \(\mathrm B_n\) 由 \(x/(e^x-1)=\sum \mathrm B_n x^n/n!\) 定义。这里的 B 不是旧整数膨胀 b，也不是其不同局部逆的相等断言。以下证明对于这些实际 F，所有好素数大于 \(2H+1\) 的 H 次 native jet 都整；在各原 ordinary 位置，R32 的额外深度四整性可由一个统一的乘子保留，代价只有 \(O(\log_p H)\) 的 Euler 修正。这把固定 b 证书的移动大素数成本消除，但新 F 一般不是收敛复 germ。

## 2. 完整的整测度构造

固定奇 p，取正整数 \(g>1\)，\(g\equiv1\pmod N\)，在 \(\mathbf Z_p^\times\) 中拓扑生成；固定旧 N 与 p 互素时可由 CRT 选原根 mod \(p^2\)。这里 g 只用于局部证明，无需统一大小。令 \(M=p^m\)，对标准代表 \(0\le a<M\) 定义 Bernoulli 分布
\[
 E_1(a+M\mathbf Z_p)=a/M-1/2.
\]
把 a 的 p 个提升相加直接得到原值，故分布相容。取有界分布
\[
 \mu_g(U)=E_1(U)-g E_1(g^{-1}U).
\]
若 \(0\le b<M\) 是 \(g^{-1}a\) 的代表，\(a=gb-M\lfloor gb/M\rfloor\)，则
\[
 \mu_g(a+M\mathbf Z_p)=(g-1)/2-\lfloor gb/M\rfloor\in\mathbf Z_p.
\]
故这是整 p 进测度。限制到单位后乘连续整函数 \(x^{-1}\)，得整测度 \(\nu_g=x^{-1}\mu_g|_{\mathbf Z_p^\times}\)。

直接核对其全部正偶矩，而不调用外部 p 进 ζ 定理。对固定整数 \(n\ge2\)，置 \(q_b=\lfloor gb/M\rfloor\)。由于 \(a\equiv gb\bmod M\)、\(q_b\) 为整数，且 \(g\) 固定，
\[
 a^n-(gb)^n=-n M q_b(gb)^{n-1}+O_p(M^2)
\]
（此处 O 的含义为估值至少 \(2m\)，在 n 固定时除 n 后只损固定估值）。把 b 遍历所有单位代表，a 仍遍历同一集合。Riemann 和的误差趋零，因各项系数的估值有统一下界，非阿基米德三角不等式不损项数。于是
\[
 \lim_m\sum_{(b,p)=1}(-q_b)(gb)^{n-1}
 =\frac{1-g^n}{n}\lim_m\frac1M\sum_{(b,p)=1}b^n.
\]
Faulhaber 公式（可由 Bernoulli 多项式差分直接得到）给
\(\lim_m M^{-1}\sum_{b=0}^{M-1}b^n=\mathrm B_n\)；
扣除 p 倍数，单位和的相应极限是 \((1-p^{n-1})\mathrm B_n\)。同一公式给 \(\sum_{(b,p)=1}b^{n-1}\to0\)。由此
\[
 \int_{\mathbf Z_p^\times} x^n\,d\nu_g(x)
 =(1-g^n)(1-p^{n-1})\frac{\mathrm B_n}{n}.
\]
以上只需 n 固定，未作任何 n 与 p 共同增长时的误差外推。

## 3. 原 native jet 上的算子恒等式

在好奇 p 的完成整系数环 \(\mathcal O\)，令 \(V_H=u\mathcal O[u]/u^{H+1}\)。任何 \(x\in\mathbf Z_p\) 的 formal group pullback \([x]^*\) 整：对整数 x 由整形式群律，有限阶系数由 char0 formal log/exponential 是 x 的多项式，故取整数逼近后仍整。又在偶子空间中保持 u 正阶且与所有 dilation 交换。在 \(V_H\) 上定义整算子
\[
 M_g=\int_{\mathbf Z_p^\times}[x]^*\,d\nu_g(x).
\]
积分逐有限阶系数定义，连续且整。写 \(\Delta_g=[g]^*-1,\ P=[p]^*,\ C=1-P/p\)。§2 的矩恒等式在 char0 invariant eigenbasis \(\xi^k\) 给出
\[
 \boxed{\Delta_g C B=-M_g.}
\]
这是同一特征零有限 jet 的算子恒等式，不声称 invariant basis 在 p 处整。C 在特征零可逆（本征值 \(1-p^{2k-1}\)）。\(\Delta_g\) 同样可逆（本征值 \(g^{2k}-1\)）。所有算子交换。

若原行在此处具有 R32 的整深度 s，即 \(\Delta_g^{-s}f_d\in V_H\)，则
\[
 (CB)^j f_d=(-M_g)^j\Delta_g^{-j} f_d
 \in \Delta_g^{-\max(0,j-s)}V_H.
\]
s=0 对任意源整的位置成立；对原普通位置 R32 的测度及 Robert norm 全文给 s=2，无条件；原通常主部无限时给 s=4。R32 的实际证明只要求 g≡1 mod N、拓扑生成，无需该 g 是小素数。不同 p 选的 g 不改变 F。没有把非平凡 tame 分支的非零移到原中央分支。

## 4. Euler 修正的 native 精度：只付一个 prime-power lcm

设 \(e_H=\lfloor\log_p(2H)\rfloor\)（H=0 时约定0）。证明对任意固定 j≥1，
\[
 \boxed{p^{e_H} C^{-j}V_H\subset V_H.}
\]
用 t 坐标证明。整形式群的 \([p](t)\bmod p\) 只有 p 倍指数：由 \([p]^*\omega=p\omega\) 及整 unit 不变微分，导数模 p 为零。因此次数 \(k<p\) 的非零次系数皆 p 整除。归纳得
\[
 v_p([t^n][p^\ell](t))\ge
 \max(0,\ell-\lfloor\log_p n\rfloor)\quad(n\ge1).
\]
归纳从 \(\ell=0\) 开始；在 \([p]([p^{\ell-1}](t))\) 的外次数 k<p 时至少再付一 p；k≥p 时，内乘积中某指数≤n/k≤n/p，给出所需增加的一层估值。其余系数整。零系数赋值无穷，归纳对所有 n 成立。

任一 \(V_H\) 向量用 t 展开只含次数≥2；于是通过 t 的 2H 阶，其 \([p^\ell]^*\) 像估值至少 \(2\max(0,\ell-e_H)\)。坐标 \(t^2\leftrightarrow u\) 整可逆，不损此界。因此
\[
 C^{-j}=\sum_{\ell\ge0}\binom{j+\ell-1}{\ell}p^{-\ell}[p^\ell]^*
\]
每项对 V_H 的最低估值≥\(\max(-\ell,\ell-2e_H)\ge-e_H\)，且 \(\ell\to\infty\) 时趋正无穷。故该级数在 finite native jet 收敛并给整数倍 \(p^{e_H}\) 清分母；恒等式也可在 char0 对角基中逐项核对。关键是正偶子空间的最低 t 次数是2；不能在含常数的整个环上写这一逆级数。

与 §3 交换后得到实际源的包含：
\[
 \boxed{p^{e_H}F_{j,d}\in
 \Delta_g^{-\max(0,j-s)}V_H.}
\]
尤其在原 ordinary 双失败反设、1≤j≤4 时，每一条实际 F 只剩 Euler 修正的 \(p^{e_H}\) 分母。此界不限 p 非 Wieferich、固定原根，也不限 \(H<p\)。

## 5. 真正共同的全素数分母预算

对任何 H，\(\Delta_g\) 整，且其行列式估值为
\[
 D_p(H)=m_p+v_p(m_p!),\qquad m_p=\lfloor2H/(p-1)\rfloor
\]
（g 是拓扑生成元，LTE）；p>2H+1 时 \(D_p(H)=e_H=0\)，故所有这些好素数处 F 的 H 次 native jet 整，无论 ordinary/inert。注意这消除了原单固定 b 所有 \(p>2H+1\) 且 \(p\mid b^{2k}-1\) 的巨大移动因子，因 B 本来就不是该 b 的逆。

更精确地，对 r 固定，取真正由 F 组成的多项式移位列 \(u^a,u^aF_{j,d}\)，0≤a≤L，1≤j≤r，任意相同数目的 native coefficient rows ≤J，行列式 A。令 \(H_a=J-a\ge0\)。对某个好 p 上的系数位，取两原行共同深度 \(s\le r\)。每个 shift 的全部 \(2r\) 非多项式列在缩放 \(p^{e_{H_a}}\) 后属于同一个超格 \(\Delta_g^{-(r-s)} V_{H_a}\)。该超格包含整格，商长度（按 v(p)=1 的未分歧归一）为 \((r-s)D_p(H_a)\)。任意外幂分母指数不大于全商长度，见 Smith 对角化。乘 \(u^a\) 与行投影皆整，分组取 wedge 后再相乘。因此
\[
 \boxed{ v_p(A)\ge-\sum_{a=0}^L
       \bigl((r-s)D_p(H_a)+2r e_{H_a}\bigr).}
\]
这里一般只在实际原指定 ordinary 完成位取 s=2 或4；其他位可保守用 s=0，不把指定一位乘以域次数。

固定有限坏素数、系数域分歧素数、2 处也只需每个 shift \(O_r(H+1)\) 指数：先将 t 及 z 用同一固定整数尺度缩放，使 formal log 与其逆在该有限集合处皆整（不变微分整，积分第 n 项只除 n；把尺度取大，严格线性项仍1，形式逆整）；源 f 同样按固定尺度清除有理函数的系数分母。偶 z 坐标乘子 \(\mathrm B_{2k}/(2k)\) 的固定 p 估值≥\(-1-v_p(2k)\)，由经典 von Staudt–Clausen 定理（这里只用分母至多一层）。故截至 2H 次尺度恢复只花 O(H+1)，乘子额外 O_r(log(2H+1))；代回整缩放坐标，再恢复 t、u 后仍 O_r(H+1)。这部分无需任何 R32 算术输入。

总对数清分母理想范数（固定 K）因此是 \(O_{K,r}(\sum_a(H_a+1)\log(2H_a+2))\)。事实上
\[
 \sum_{p\ {\rm odd}} D_p(H)\log p
 =2H\log H+O(H)+o(H\log H),\qquad
 \sum_{p\ {\rm odd}} e_H\log p=O(H).
\]
第一式由固定素数定理 \(\sum_{p\le 2H+1}\log p/(p-1)=\log H+o(\log H)\)，取整误差 \(O(H)\)，以及
\(\sum_p v_p(m_p!)\log p\le 2H\sum_p\log p/(p-1)^2=O(H)\)。
第二式即 Chebyshev \(\psi(2H)=O(H)\)。在 ordinary p≡1 mod4 上，同样计算为 \(H\log H+o(H\log H)\)。若 r=4 且 G1 失败，则任意充分大普通 p 双原行 usual 主部无限，s 从2提升到4，故相对无条件证书再删
\[
 (2+o(1))\sum_a H_a\log H_a
\]
的对数范数预算（例如 J−L→∞；仅计每 p 的已证指定素位；固定例外总贡献 O(ΣH_a)）。这是同一个固定 B、同一真实新变换矩阵，不是每个 p 换一个逆的 gcd。原固定 b 的 O(Σ H_a² log b) 大素数成本已被消除。

## 6. 严格边界：尚不能给正净预算

B 的复权重增长是 factorial，而非旧 meromorphic dilation inverse 的指数衰减。由经典 Euler 偶 ζ 公式
\[
 |\mathrm B_{2k}|/(2k)=2(2k-1)!\,\zeta(2k)/(2\pi)^{2k}.
\]
对原非多项式、确有有限距离极的 f_d(z)（R33 原极构造），Cauchy–Hadamard 给 \(\limsup |c_{d,k}|^{1/k}>0\)（任何一个固定复嵌入下实际极存在者即可），故 \(F_{j,d}(\xi)\) 对 j≥1 的复收敛半径是0。这并非单纯换记号可以绕过；不能直接用 R34 清极或 R36 的 meromorphic 零估计。有限 jet 可逐项估计：固定小复 u 圆盘上 \(\xi(u)\) 解析，源的 c_{d,k} 指数有界；代入有限和，\(|[u^n]F_{j,d}|\le C^{n+1}((2n)!)^j\)，常数取所有固定嵌入及 j≤r 的最大值。由 Leibniz，矩阵 house 至多 \(\exp(O_r((L+1)(J+1)\log(2J+2)))\)，仍未给 product formula 所需的负上界，更未证明真正所需的同一高阶 minor 非零及其净预算。原 R33 关于 Y_{j,d,b} 的独立性也不能自动转移到 B^j f_d。

因此本篇推进的是**同一固定原输入的全素数分母控制**，而不是新逐素判据，也不是用不同辅助域替换原曲线。下一步若沿此路，必须对 factorially divergent jets 建立实际非零与适当的 Borel/Padé 算术估计，或者找保留 §3 整测度关系且具有较小复增长的全局乘子；在证明之前都不是结果。G1、G2 仍开放。

来源：93e06dda [R32](../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md)（单位测度、完整原 norm、深度2/4），[R33](../Astra-ShaPair-93e06dda-20261205/results/R33-algebraic-independence-of-the-two-original-difference-towers.md)（原极），[R37](../Astra-ShaPair-93e06dda-20261205/results/R37-common-scalar-dilation-factors-have-linear-logarithmic-lcm.md)（不同问题：多膨胀共同标量 gcd/lcm），[9c7e4b12 R1](../GPT62-ShaPair-9c7e4b12-20261208/results/R1-native-exterior-denominators-and-integral-one-shell-specialization.md)，[7a4c91e2](../GPT62-ShaPair-7a4c91e2-20261212/open.md)（固定 b 的 tame 分解）。测度矩与 Euler 修正已在正文直接证明，未调用未公认外论或 Lean。
