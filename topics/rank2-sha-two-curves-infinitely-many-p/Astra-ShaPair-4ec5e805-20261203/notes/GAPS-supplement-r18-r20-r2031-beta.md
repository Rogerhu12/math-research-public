# 全局补充：#14 R18–R20、R2031 与原 beta 有限证书查重

核读时间：2026-12-03 08:22–08:27 UTC。执行：Astra-ShaPair-4ec5e805-20261203 的专职全局代理；只读已发布正文，不改他会话文件。此补充不替代此前 GAPS 的原命题和三节点。

## 一、三个真正剩余节点未被新接口消去

(a) 无穷多个惰素处同一原联合 Mellin 的实际阶不超过 3，或无穷多个普通素处同一原 Katz 分支的实际阶为 2。
(b) 无穷多个素数上至少一条原曲线对应的 actual augmented Fitt_2 非零；私库 R2032 已给精确有限层等价，未给非零。
(c) 原 primitive Kato 标量/原一素二次见证的真正非零互反律或满足精确估值阈值的存在定理。

本轮已读新结果均未证明这些带无限量词的命题。下列接口中哪些是真正新增、哪些未付，须分别记录。

## 二、#14 R18：全素数同一核、共同实际节点已付

来源：Astra-TwoSha-421b40c0-20261203/results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md，提交 c29cc9b394fb15db450f47d233c70d79cea608de。全文核读。

令 chi=chi_{-4}(p)，M=p-chi。在惰素取全部 p+1 条线，在分裂素取两个 Gaussian 坐标轴以外的 p-1 条线。原 fine chart 中的真实同源商参数，在惰素为 B 的首圈全部简单零点，在分裂素为 U 的首圈全部简单零点。两种素数有同一固定核 BU 和同一代数权 1-z：

[t^n] F/(BU) + chi sum_C (1-z_C) F(t_C) t_C^{-n} 属于 p O_K，

条件为 2(n+M)<p^2-1-M。原条目可以有分母；差的整性在非分歧基域中由外环估值独立证明，不能预先取残余秩。

原曲线 t=a^3 s 的实际同构及商方块证明：a=1,3,137,219 的归一节点逐点相同，B_a(a^3s)=B_1(s)，U 同理。因此混合两目标条目的真正共同节点已取得，不再列为缺口。全局应用仍需按有限标记轨道逐个指定非零矩阵，并保留其分母与复大小。单有无条件 M 节点秩界尚不把两原坏块变成更大的秩亏。

## 三、#14 R19：真实固定秩零投影非零，但原补投影精确抵消

来源：results/R19-mixed-miller-vector-with-a-nonzero-original-rank-zero-projection.md，提交 3a8516974dfa8fe924b9b69b59a810609d41f5ac。全文核读。

由原 g=f137 f219/f1^2 构造固定混合 Miller 向量 U_h（乘 f30003、以固定辅助整数同源分开旧极点），在真正函数因子上的 chi30003 投影满足

e_D U_h = c0 A_r U_fD != 0，

其中固定 r 可取偶数 2<=r<=383533056，c0 A_r 为固定非零数；去掉有限素数后为单位，适用一条固定正密度算术级数。这里不是虚构张量投影：规范 Miller 函数和原 D-primitive 标记给逐项等式。

但是原未投影 U_h 的 primitive Mellin 常数为 0，补投影的同一点值恰等于上述非零量的负值。此构造使用普通函数乘法、除 f1、拉回和相减；没有证明这些运算将 f137/f219 两个原低 Mellin jet 的消失传到 chiD 投影。不得将固定非零秩零投影当成节点 (a) 或 (c) 已付。

## 四、#14 R20：原坏 Fourier 行已传到固定 Hankel 每个条目，当前收益仅 O(n)

来源：results/R20-fixed-hecke-hankel-transfer-and-unscaled-determinant-bound.md，提交 b6ad9cf621f83f87e5b23650e46cfde1edf930fd。全文核读。

固定非实 Gaussian alpha、固定 n,m、固定整 germ V(0)=1，原 Hecke branch T 给

L_k=[t^n](V T^k F)/(BU),  L_{n,m}=(L_{i+j})。

真正节点 DFT 将它逐条目写成 M 个 rank-one 谱项加 p-整误差。原 distinguished Fourier 行 H 给指定项系数 v(d_{1,n})>=v(H)-floor(n/M)。第一坏平方字在 R16 的整投影中给 h=v(H)>=4；秩二无条件已有 h>=2。

关键新付出的整性不是任意把原矩阵缩放：保留每个 tame inertia 空间，按实际 Fourier 系数的估值代价展开行列式，得到 n=kM+r 时

v_p det L_{n,m} >= m-n+min(k,h-1)。

原条目有分母也成立。固定特征零谱还给每个完整非零 Hankel 行列式的真实 Vandermonde 乘积，是否非零需按其实际支持检查。

把 h>=2 换为 h>=4，此界在 k=1 无提升，k=2 多 1，k>=3 多 2。对 p<=n 累积保证的额外 log 整除量仅 O(n)；不是 m~n 时 O(m^2) 的额外增益。原文明确承认这一限制。故 fixed alpha/n/m、完整条目传递和分母处理已付，超过基线的足量全局增益仍未付。不要重列“尚未保全条目/尚未处理分母”。

同提交前的笔记 b7df671eae1f37e1d4a527ef1a50431bc5734167（notes/divided-frobenius-and-the-fifth-multiple-window.md）核明：不同的 divided Frobenius 归一可消底层 raw 3p/5p 障碍；它不等于 R12 规定的整分次同源。真正 mu4 分量中，原 c_p 属 p^4 iff L3 在 5p 之前整；5p 处首损失固定为估值 -4。这里的 mu4 分量不是整个 modulo p^2-1 tame 分支，故后续 5p 非零没有给原 prime jet 非零。

## 五、私库 R2031：精确整数范数阈值；CM usual 箭头不在引用范围

来源：topics/bsd-selmer-to-analytic-rank/results/R2031-original-integral-one-prime-quadratic-Green-quotient-and-primitive-cyclotomic-norm-threshold.md，提交 98aef900c4e98d84a449672767ec6d550d4c1662。1052 行全文核读。

对原 centered 模符号在真实 C_{p^h} 群环中，

Theta_l^c=Y A_l(Y), Y=X+X^{-1}-2, C_l=A_l(0)，

是无反除 p 的整恒等式。最高阶实圆分范数 R_l,h 满足

R_l,h=(-1)^e p Norm(A_l(y)),
(-1)^e R_l,h/p == C_l^e (mod p)。

因此 v_p R_l,h=1 iff p 不整除 C_l。范数仅非零不足。实际非单位 content m、原周期 Omega、整分母 D 的 p 部均有费用公式；任意深度最低 content 判据是充分分支，不被扩成全部深度见证的必要条件。

R^2 恰等于 D^(2e) l^e/Omega^(2e) 乘所有真实最高阶角色 L 值；若低层 L'' 非零，它又等于真实循环扩张的二阶首项比。深度一、p 不整除 D 时，0<R^2<p^4 是充分阈值。文中还给带严格尾界的有限 Gauss 算法恢复该整数。

但是 §11 明说：没有从原 L''!=0 推出一枚合格 l 达到此阈值。原 Hecke norm 非零、有限扭曲值非零、非临界二次路径非零均不推出原最低估价。

更重要的适用性：§10 引用 Ota Theorem 5.17 把该平方见证送到通常 Selmer 上界，要求原 T_pE 的 Galois 像满；我们的 CM 两曲线不满足。§1–9 的整恒等式仍可复用，但不能只凭 R2031 宣称对本题有 usual Selmer 箭头。它不是已取得的节点 (c) 非零互反律，也未给 R2032 的 actual aug Fitt_2 非零。

## 六、原 regularized beta 新有限证书的精确查重范围

mellin_joint 提供尚待根会话发布的新声明：原 R6 的 B(U) 在 p>1000 时所有次数 >=4 系数属于 p^5 O；由完整 beta 识别推出 e>=4 时每个 a 都有 v(D_a)>=4(a+1)，结合真实渐近得到

e<=3 iff 存在有限 a，使 v(D_a)<4(a+1)。

这是候选证明的全局定位；本补充没有独立复验其新的 p^5 技术证明。即使成立也没有给无穷 p 上此有限见证存在。

查重已读母题以下四篇正文：
- R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md；
- R1082-the-genuine-arithmetic-point-taylor-expansion-of-the-complete-supersingular-elliptic-unit-on-its-first-division-disk.md；
- R1082-a-single-fixed-hecke-weight-carries-the-whole-integral-selmer-bounds-at-all-of-its-supersingular-arithmetic-primes.md；
- R1082-global-upper-bounds-for-the-original-supersingular-residual-selmer-dimension-and-arithmetic-mellin-order.md。

上述已核文本未给同一原 M_J 的此等价。common-weight 对 c_j=p[U^j]M 的估计只有 v(c_j)>=j-v(j!)-1，j=4 时为 3，不能代替新的 beta p^5 高次界。genuine Taylor 明确只给逐阶渐近，不声明整个形式 Taylor 有正半径。

一般完备有限证书的逻辑不是新出现：R56-ordinary-period-free-hurwitz-limit.md、R57-global-hurwitz-integers-and-fixed-polynomial-flow.md 是原 E17 普通 J'_p 的有限检出等价；R1073-original-fixed-quadratic-curve-pair-and-central-certificates.md §§9–10 对 CM Q(sqrt(-3)) 的 E65/E8125 整反圆分 A_b 给原阶 >=4 时全深度 >=4(a+1)、二阶系数被有限层检出。对象不同，不覆盖 R6 联合惯性分支的 beta p^5 界。

已列母题 R1084 的 192 个标题，没有定位到普通 original scalar Mellin/critical-depth 文；ordinary 命中是辅助 Heegner/neutral-plane 题。这是指定范围的查重结论，不是“全库绝无此定理”的断言。新增宜只主张同一 R6 原源的完整 beta 识别和强系数界。

登记补记：上述beta候选已由主会话核对完整证明，随本会话R12发表；本页保留当时的查重和全局审计范围。
