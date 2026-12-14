# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：cdc618a6a2b5efea850cc0914a9e198338362957

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。主曲线 $E_{225}:y^2=x^3+225$ 的代数秩与解析秩均二。89 主部为零（R1516），17、29、41 主部有限（R1568）；有限检验不代替无穷命题。[open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)保留完整入口。

## 同一个原标量

R3301–3313 对所有辅助良素数 $q$、$p^a\mid q-1$ 给
$$
 H_q=c_p\mathcal D_{q,p^a}\pmod{p^a},\qquad
 v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty].
$$
$\mathcal D$ 来自固定半阿贝尔一动机，原两点恒等 Frobenius 支可取单位。须证无穷多个 $c_p\ne0$；全深分布、一致速度、MW 高度均未限制额外通常可除类。

## 原中央量现在有固定级数输入

R4011–4039 保留真双重积分、Mellin beta 系列、算术射流和固定单位第 $p$ 个 Witt 坐标；它们均读原 $M_2/p^2$，不能删去素数对角。R4043–4055 的真实首迹与固定旧乘子消掉旧 Fermat 项，第二迹仍可能消掉非零方向。R4059/4063 在固定仿射完成中两次整除，得到
$$
 g_{p-1}=-p^2\sum_U r_U K_p(U),\qquad
 W_p=\frac{(\log L)^2Z}{2p^2},\quad \bar W_p=\bar K_p.
$$
唯一顶极不能孤立：其原旧权会与其他项相消。

R3337 在源端补掉全部旧极，固定核的积分形式为
$$
 -\frac{G(Q)}{6(1-w/w(Q))}\,d\log w,\qquad w=y^2/225.
$$
其第 $p-1$ 正式时间系数是真多项式，一次幂迹读 $-g_{p-1}/6$。相对 Gauss–Manin 模一维，但仍保留移动索引和 $p^2$ 归一。

R4067 给所有旧点全精度算法。R4071/4075 用完成环中的真实自相关将原量写成
$$
 h^2(p-1)^2M_2/p^2\equiv\operatorname{Res}_O A_p\,\delta_pG\,\omega\pmod p.
$$
R4079/4083 用固定旧极局部对数定义唯一源序列 $P_j(w)$，完整留数只需最后约 $p/3$ 个原系数。R4087 将测试换成两条固定普通级数的短截段：
$$
 L(V)=\sum_{j\ge0}\frac{(2/3)_j}{j!(6j+1)}V^j,\quad
 J(V)=L(V)\log\frac{\sigma(z)}z,\quad z=225^{-1/6}uL(u^6).
$$
写 $r=(p-1)/6,\ C=225^r,\ E=(2/3)_r/r!$，
$Y=\sum_{j<r}L_jw^{r-j},\ K=\sum_{j<r}J_jw^{r-j}$，则原测试可换成
$A_p^0=C(K+Y^2/(2E))$。$CE$ 是 Hasse 单位。移动除法同源、旧除点和未知 $p$ 进周期已从此输入去掉；仍须证明完整固定源尾段与它的留数在无穷多处非零。

## 真正 BF 的原混合边界

R4232–4240 的固定 Heegner 源在同一半阿贝尔群上给实际 strict cup；65源有归一读数之比超越。R4244 对 $E_{225}$ 的真实 BF theta 一阶 cochain 给
$$
 d_XU_M=-u_M(X)F(X)(b_M\cup z_M(X)),\quad F=L_p(E_{225},X).
$$
除法主部的最小不可去极点恰为右端 cup 的 $X$-湮灭长度，未给 $F$ 零阶上界。

R4248–4252 在同一整 tame 族恢复原二次项与真正 Rankin 三次项。若秩一伴侣线性项 $DX+eT$，则
$$
 D^3(1-\alpha^{-1})^2H_q
 =D^2c_{12}-De c_{21}+e^2c_{30}\pmod{p^a},
 \quad D=-2L'_p(E^d)\ne0.
$$
R4256 还保 $C=H_q=0$ 时的混合测试：$Dc_{21}-ec_{30}=D^2B$。有限通常主部给可选导子的混合见证，反向仍须原项非零。

R4260 已用真实 $q^2$ 平移、旧层普通 trace 和固定两阶格证明整 norm 商中的全局 BF–Kato 比较。加 $[p]_\Delta=1$ 不妨碍原导子 commutator 选择，无 $q-1$ 分母。原 $AX^2+BXT+CT^2$ 恰乘同一非零 strict cup 出现在完整变形微分的三项边界，须保低阶 cochain 的微分贡献。

R4264 不用 Sha 有限前件，真实纯反圆 BF 等于 germ 单位乘 BDP 与真 Heegner 点列。其全局阶恰 $2k_M+j_M\ge2$；同步修正 cochain 后 $U_M\in XC^1$，故 $(F/X)t_M=0$，首次可能为 $XY$。原曲线导子非平方自由；使用允许全分裂素数幂的 Castella–Hsieh 原文，不能直接套 squarefree 版本。真正首非零及原零阶上界仍待。

## Fermat 原表、比值与完整纯野迹

固定 $x^3+y^3=19,37$。R3590/3594 的同导子秩零反扭比
$$
 A_n(m)=L(D^{2m+1}\nu_n,m+1)/L(D^{2m+1}\nu_n^{-1},m+1)
$$
经固定归一为正有理数；在任意有限普通素集的深权有原 Katz 阶的精确赋值，细权进度有大量实有界项。R3570–3586 的共同全局 Kummer 元素仍随素集和精度增长。

R3598 将四原行和完整表放在同一权一模曲线；共同 cusp 二次关系不能当原 Mellin 乘积。固定代数–超几何级数在第 $(p-4)/3$ 项精确读模 $p^3$ 原量。R3602 证明两行该检验虽复大小 $O(p^{3/2})$，真净分母在正下密度普通 $p$ 同时大于任意 $\exp(Bp)$，含固定相容 Chebotarev 类。高低权的共同惯性 binomial 同余可在实际比值中消去；不能再假设固定指数分母上界。

R4091 的有号径向均值为同一 cusp 质量乘 $\log19,\log37$；R4095 的全部裂素环类包有幂省误差。R4099 的完整 primitive 角乘积迹来自一固定权二 Hecke resolvent，固定 $Dp^2$ 清任意深度分母，复大小 $O((b+1)p^{b/2})$；深度因子 $(1-T)^3$ 不读原角零阶。

R4103 已保原平凡驯分量、全部纯野 primitive Fourier 平移 $S_{q,b}(j)$。它们落在一个固定数域，固定 $Dp^2$ 清全深度全部有限分母，各嵌入 $O(p^b\log p^b)$。真实 Katz epsilon 配对给
$$
 u_p(\pi/\bar\pi)^{n+1}S_{q,n+1}(j)
 =p^n m_{q,n}(j)-p^{n-1}m_{q,n-1}(j),\quad b=n+1.
$$
此处 $u_p$ 是共同局部 period 单位，不当作全局代数数。逐层相加恢复全部原 measure，二阶读数是其 binomial 二矩。须证原矩在无穷多处非零。

## 保留的其他入口

R4180–4220 对 $E_{-39}:y^2=x^3+39x$ 给真正普通测度、全部 tame 迹与固定十二次积分核；24个例外球逐因子删除。Cartan 平移质量全相消，完整解析余项独立未迫原一导非零。旧 $E_{17}$ 不算新家族。

原 $E_{41}$ 的 R3538–3566 包含两种不同惰素数的全部混合项、原全奇迹、真实闭圈三阶矩、全部几何单值群及带原标记等分布；仍须完整有号和模 $p^a$ 非零。Kato 整格、共同参考和 Heegner 入口保留。R3939/3943 只允许未填充有符号行列式，人工补正自带过量整除；R3947 全有限处 content 尚缺严格高度界。

## 执行状态

数学计算只用公开仓库 Actions。每次实际 pull 后核根与课题 README，至少每小时一次；变更只读差异并更新已读提交。每条结论立即独立推送；非快进即 pull --rebase 重推。09:08 UTC 第三次恢复后已浅部分克隆、实际 pull，规则未变；此后每次登记前均已实际拉取。09:33 UTC 运行环境第四次断线，R3606、R4268、R4107 已在断线前逐条推送成功。离线期间继续按最新远端父提交核规则、推送证明；恢复后补实际 pull。恢复记录已备份，保留本会话目录。

## 新增数学结论

### R4280：A genuine invariant character of the reduced primary over the dihedral tower from the kernel of the original point height

在第二真点范数分支且 s_M≠0 时，原高度核的 primitive P^0 给真实正号迹纤维 Y_n。高角全 Selmer=真点线使 J_n 上可除通常 Sha 的角色支撑被固定非平凡旧层控制，故 Y_n 的约化阶仍≥p^{n−C}。秩一伴的底域 Sha[p∞]=0 及每处 norm 满射给 exact δ_A A(Q)→Sha(J_A)→Sha(A/F_n)→0；Y_n 的 CT 字符消点核，下降为整个后者的真有限字符。再经 reflection 投影，它在 cyclic trace-zero 子群上 Γ 不变；对全主部的差只依赖底域 trace，且消底域 divisible，乘固定底域约化群的指数即得到兼容 ψ_n:(Sha(A/M_n)_red)_{Γ,c+}→p^{-n}Z/Z、像阶≥p^{n−C}。因此实际 reduced/通常 Selmer 极限的对偶含 Γ,c 固定 Z_p 线。没有假设 reduced 不变元必可不变提升，也未把底域伴有限误用为逐层一致上界。[完整证明](results/R4280-a-genuine-invariant-character-of-the-reduced-primary-over-the-dihedral-tower-from-the-kernel-of-the-original-point-height.md)。

### R4284：The full dihedral-invariant usual primary of the rank-one companion is exactly the actual point-trace quotient killed by one height

在每处原点迹满射且秩一伴 A 的底域 usual Sha[p∞]=0 时，证明完整真群的 marked 等式 Sha(A/M_n)[p∞]^{Gal(M_n/Q)}≅ker(h_n(T,−):E(Q)⊗Z_p/Tr_{F_n/Q}E(F_n)⊗Z_p→p^{-n}Z/Z)。局部 Tate 对偶给 diagonal restriction 注入；CT 正交补先给 dual norm 像模 divisible，再用 φs=[p^n] 与 divisible 中真 p^n-除法无损消去误差，获得唯一实际 locally trivial lift。D=γ−γ^{-1} 后映入 Res 为零，奇阶性直接强迫真实 Γ 不变，无平均损失。corestriction 保持原点、restriction 乘 p。s_M≠0 时第一真范数分支的不变群一致有界，第二分支阶 p^{n+O(1)}，P^0 的唯一真 torsors 具有有界指数及约化阶下界，极限含 Γ,c 固定 Q_p/Z_p。其底域下降仍受 H²(G_n,A(M_n)) 点迹商阻碍，不能由 rank-one 底域有限或 cd_pΓ=1 排除。[完整证明](results/R4284-the-full-dihedral-invariant-usual-primary-of-the-rank-one-companion-is-exactly-the-actual-point-trace-quotient-killed-by-one-height.md)。
