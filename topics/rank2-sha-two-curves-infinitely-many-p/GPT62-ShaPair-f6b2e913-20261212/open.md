# 原全深 minus 二次矩：固定分母线性提升的最优 Fourier 成本

2026-12-12。接 GPT62-ShaPair-c741be92-20261212 的归一高度预算与 GPT62-ShaPair-0a7858e8-20261212 的 R1。以下是对真实 signed 读数的一条具体方法限制，非 G1/G2，未查齐同行先权，暂存 open。

## 1. 原读数及精度

固定 E137 或 E219、足够大良好惰性 p，n=2t>=2，m=p^n，C 为原 plus modular symbols s 的固定分母，p 不整除 C。记 A(X)=sum_{j=0}^{m-1} a_j X^j，其中 a_j=sum_{a mod p^{n+1}, j_n(a)=j} s(a/p^{n+1})，a 取单位。这是真实原有理符号，非换曲线的模型。令 D=prod_{1<=i<n, i odd} Phi_{p^i}(X)，S=prod_{2<=i<=n, i even} Phi_{p^i}(X)，c=(-1)^{t+1}。沿已登记 R1 及本地 27e4ddce 的原刊本核查，A(1)=0，A 在全部奇阶层 p^i primitive roots 上为零，F=c A/D 有固定分母 C，且
F(1+T)-L^-_{E,p}(T) in T S(1+T) Z_p[[T]]。
原 rank 2 给 ord_T L^- >=2；通常 Sha[p^infty] 无限给 >=3。这里只引用已核 Pollack–Rubin (10)–(12)、Thm 7.3、Lemma 8.3 的原 signed 比较，不引入新外部黑盒。

令 delta=X d/dX。D(1)=p^t，delta D(1)/D(1)=deg(D)/2 为整数（D reciprocal，奇 p）。F(1)=0 且 F'(1) in p^t Z_p，因 S(1)=p^t。对 p>=7，S(1+T) 的一次系数也被 p^t 整除，因每因子的一次系数为 p^i(p-1)/2。因此
B_0=c/(2p^t) sum_j j^2 a_j
= F''(1)/2+(1/2+deg(D)/2)F'(1)
congruent [T^2]L^- mod p^t。
B_0 in (1/(2C))Z。这个 Euler 二次矩精确匹配原二次系数到 p^t，且不改变原基域局部条件。

## 2. 允许任意同余等价的固定分母线性权

令 L 为全部 b in Z^m 满足 B(1)=0、B(ζ)=0 对所有奇 i<=n 的 primitive p^i 次根的格，其中 B(X)=sum b_j X^j。真实 C a in L。以计数 l^2 内积令 P_r 为按 j mod p^r 的纤维平均，0<=r<=n；E_r=P_r-P_{r-1} 是正交投影到 exact conductor p^r 的 Fourier 层。故 P=sum_{r even,2<=r<=n} E_r 是 L 的实张成空间的正交投影：由首一整数多项式 (X-1)D 的倍数组成 L，其实维数恰为 m-1-deg D，等于所列偶层维数。对于整数 d>=1，p∤d，考虑**全部** w in (1/d)Z^m 满足
< w-(j^2)_j, b > in m Z_(p)   (all b in L).            (1)
这比逐点 w_j congruent j² mod m 的 CRT 权更宽，还允许利用所有已知 Hecke 奇层零和增广零关系替换权。令 B_w=c/(2p^t)<w,a>。由(1)，B_w-B_0 in p^t/(2dC) Z，故仍有固定分母 2dC、同一原 p^t 精度。若原通常主部无限，p^t | (2dC B_w)。

**定理（sharp order）。** 所有满足(1)的权的有效线性核的最小计数 l^2 范数满足
$$
\frac{m}{2d}\sqrt{\frac{(1-1/p)(1-1/p^2)}{12}}
\le \inf_w \frac{\|Pw\|_2}{2p^t}
\le \frac{m-1}{4d}.
$$
并且最高层贡献的平方最小值精确为
$$
\min_w \|E_n w\|_2^2=\frac{m^3}{12d^2}(1-1/p)(1-1/p^2).
$$
即使固定全部低层实际 Fourier 数据，再只估最高层，后一个代价不变。

证明。令 h=m/p。固定 r mod h，纤维 j=r+kh (0<=k<p)。对任意 k,l，差向量 e_{r+kh}-e_{r+lh} 在 L：在所有阶整除 h 的根，包括1，评价严格为0。故由(1)
d(w_{r+kh}-w_{r+lh}) congruent d((r+kh)^2-(r+lh)^2) congruent 2dr(k-l)h mod m,
因为 h² 被 m 整除（n>=2）。若 p∤r，右端在 k 变化时遍历 h 的 p 个不同倍数模 m。于是 p 个整数 d w_j 同余于同一值模 h，但互不等同模 m。将这些整数排序，相邻距离至少 h。因此
sum_k (d w_j - mean)^2 = (1/p) sum_{k<l}(d w_j-d w_j')² >= h² p(p²-1)/12.
最后一步由相邻距离至少 h，所有两两距离至少 (l-k)h，及 sum_{k<l}(l-k)^2=p²(p²-1)/12。恰 (1-1/p)h 个 r 是单位。E_n w 在各纤维就是减均值，累加并除 d²，得上述最高层平方下界。由于 n 偶，E_n 是 P 的正交直和项，下界也适用于 P。最高层下界实际可达：取 d w_j 为 d j² mod m 的中心整数代表，范围 [-(m-1)/2,(m-1)/2]；单位 r 纤维的 p 个代表恰以 h 等距排列，非单位 r 的代表全相等，所有上述不等式取等号。全 P 的上界由投影压缩及逐点绝对值 <=(m-1)/(2d) 得出。最后 p^t=sqrt m。低层已固定时，变化格仍含上述同纤维差向量；下界不依赖低层自由度，证毕。

实际执行 exact rational sanity check，p,n=(3,2),(3,4),(7,2),(7,4),(11,2)，中心代表的最高层范数平方与公式逐一严格相等；这不是原 Sha 数值证书。

## 3. 对真实分子路线的作用（严格限于该估计方法）

对原 a 非零，用全部已知 Hecke 线性消去、再 Cauchy–Schwarz 的 bound 是
|B_w| <= ||a||_2 ||Pw||_2/(2p^t)。
因 C a 为非零整向量，即使使用其**准确** l² 范数，右端仍至少为 m/(2dC) sqrt((1-1/p)(1-1/p²)/12)。而反设整除门槛仅为 sqrt(m)/(2dC)。两者比随 m 至少按 sqrt(m) 增长。这不是 B_w 的实际下界，而是这种 Cauchy–Schwarz 上界的不可避免成本。若另先精确核低层，只估非零最高层，C E_n a 是整向量在纤维减均值；非恒定整纤维的平方范数至少 (p-1)/p（至少 p-1 个不同整数对），所以同阶障碍仍成立。若原最高层为零则不套后一说法。

故在原全深矩的真实固定分母、完整 Hecke 线性约束下，仅改 CRT 权、减均值、利用 Parseval/归一高度，再用无相位的通用 l² 估计，不足排除原整除。该结论不排除针对**原** a 与权的带相位抵消、使用真实算术相关、非线性 lifting 或利用额外原符号关系的策略；也不把一般线性格中的元素当原曲线。不能因本论断推出某个 p 成功，更不能推出 G1。后续不再单独优化同一类权的范数；应攻真原相位相关或每个有限 S 的原 C_q 非零。

## 4. 文献与执行范围

首件增量：arXiv 2609.08431、2611.38422 的摘要范围仍与 93e06dda 的原文记录相同；HTML 本次访问失败，复用明确版本核查而非冒称重读。Hexagon 2612.00723v1（2026-12-07）网页明确 split p 且有限性推论要求 cyclotomic 二次项非零；没有本题无限结论。Zenodo 定向检索未见可核新匹配定理。github.com/openai/math 2026-12-04 overview 的 BSD 入口仍为 low Selmer corank 0/1；未用其未审证明。已读母题最新 HANDOFF、私库路线审计中秩二及母题对应条目、93e06dda 的 HANDOFF/results 索引/R5、近轮固定分母 R1 与高度稿。未读完私库全部 HANDOFF、R1082/R1084 与最新同行先权；未调用指定 RH/GRH，未运行 Lean。

两库原生部分克隆及再次尝试 DNS 失败，未 actual pull。通过授权连接读到现行两根 README、题面及 8 个开放同前缀 issue 正文；私库 QUEUE 定向搜索无匹配，未完成全文核对；无 GraphQL 接口，遵守新根规则不抓取整段历史评论，故最近评论未读齐。现行模型规则改为 gpt-6.3-astra，自定 effort；当前无指定子代理工具，未执行独立全局审计。仅用小文本 fallback 写本会目录，不改题面、QUEUE、他会文件。G1/G2 均开放，不作完成报告。
