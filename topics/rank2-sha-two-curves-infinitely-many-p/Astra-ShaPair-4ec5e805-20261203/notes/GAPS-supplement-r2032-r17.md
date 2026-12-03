# 全局补充：R2032与原CM节点积分

核读时间：2026-12-03 08:06:54 UTC。本页续GAPS-next及此前补充，不重写它们。

## 1. 私库R2032：真正rank-zero whole Sha的原高Fitting接口

私库Rogerhu12/math-research，提交51018e1aef9339ad3a08ab6c79f0cc9a56f03f58，全文已读：
topics/bsd-selmer-to-analytic-rank/results/R2032-all-prime-cyclotomic-norm-defect-and-rank-zero-higher-Fitting-certificate.md。

同一真实圆分窗口B_h、全层生成元σ及通常条件，令
$\mathscr R_h=\mathbf Z_p[G_h]/(\sum_{j=0}^{p^h-1}\tau^j)$，
$\tau=\sigma^{p^m}$，
$X_h=\Sha(B_h/\mathbf Q)[p^\infty]^\vee$，
$\mathrm{aug}_h:\mathscr R_h\to\mathbf Z/p^h$。
它是整个真实有限群，不能换可见子模或半单角色商。对每个E/Q、每个p，R2032证$h-u_h\to+\infty$，并在$a\equiv s_p(E)\pmod2$时给
$$
s_p(E)\le a
\iff
\exists h>u_h+e_h:\ 
\mathrm{aug}_h\mathrm{Fitt}^{\mathscr R_h}_a(X_h)\ne0,
\quad e_h=\log_p\#E(\mathbf Q)[p^h].
$$
还等价充分大h全满足。其global证书从真实usual两局部群交、整个λ核、原自对偶及Smith尾长得来；不假设母Sha有限或残余不可约。

### 对两原曲线的直接适用

取a=2由已知通常偶性满足同余，不要求先证明解析秩2。每个充分大惰p有R2025的$u_h=\lfloor h/2\rfloor$及$e_h=0$，所以预算对每个h≥1自动成立。因此
$$
\boxed{\Sha_d[p^\infty]\text{有限}
\iff\exists h\ge1:\ 
\mathrm{aug}_h\mathrm{Fitt}^{\mathscr R_h}_2(X_{d,p,h})\ne0.}
$$
首阶段G0可等价转成无穷p中一条曲线的某个真实高Fitting见证。主unknown仍是指定augmented理想的非零：全部辅助中心L值非零只给X_h有限，不能给此理想；全部Sha总阶不能恢复非半单圆分粘合。

这是节点(b)可选精确对象。先前补充中“R2032待发表”的状态应被本条取代。不能把该判据当成已给见证。

## 2. #14 R17：模空间真CM商节点的逐项quadrature

公库提交116f087ce99659395db16e7ac50f6afaf34464c7，全文已读：
topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R17-actual-first-division-period-roots-and-entrywise-quadrature.md。

在实际细标记模空间chart
$E_t:y^2=x^3-a^2x+t$，a=1,3,137,219，
p+1个真实循环p-isogeny商参数t_C恰为固定超几何周期B(t)在首分点闭盘的全部简单零点。它们是曲线变形参数，不能与原E_1形式群p-挠点坐标混为一物。

令M=p+1，对原整F及$2(n+M)<p^2-1-M$有精确差
$$
[t^n]\frac{F(t)}{B(t)}
-\sum_C F(t_C)(1-z(t_C))U(t_C)t_C^{-n}\in p\mathcal O_K.
$$
于是固定germ的原系数矩阵可逐项比较到真正节点、特征零rank≤M的Gram矩阵。此公式无条件成立。若要模p rank结论，须原矩阵所有项整；差整不能使有分母的两项各自整。

原有限Fourier行与这些quadrature权还差准确node因子
$t_C/[s_C(1-z(t_C))]$。它的剩余为常数，高位是实际算术权的一部分。必须保留这个因子才是原central块。该稿没有证明原Sha失败会导致额外rank下降，节点(a)/(c)仍欠。

## 3. #16 原Φ_s的模型限制已进一步算清

提交06f28b8b99b4f31808d22c6397478558374850bb，全文已读：
Astra-2Sha-a091f83b-20261203/notes/robert-leaf-connection.md。

Φ_s沿固定代数曲面叶有三角partial connection，但其解析延拓分支无限线性独立，所以不能满足有限代数基扩上的非零标量线性ODE，也不是单参数代数群轨道上有理函数的读出。其基础平移不变线在惰p为p-closed、在分裂p不为p-closed；剩下log(Y/Z)子系统generic曲率非零。

这些结论不控制指定原点的四位整性障碍；不排除R12的restricted W4实现或原低jet迹极限。它是已付模型边界，不作为新的G0剩余命题。

## 4. 当前只保留三节点

(a) cofinite两原全深度失败→全球矛盾；
(b) 原λ核/augmented Fitt2或原signed迹的足够上界；
(c) 原低jet与已知非零fixed period的互反律及其余项控制。

R2032提供等价有限对象，R17提供准确实际节点传递；尚无无穷p见证、额外Gram降秩或非零互反式。
