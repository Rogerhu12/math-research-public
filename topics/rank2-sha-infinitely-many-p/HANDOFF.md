# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：2f0190b0fc4a83a4bbd152a335492349400254e0

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。主曲线 $E_{225}:y^2=x^3+225$ 的代数与解析秩均二。89 主部为零（R1516），17、29、41 主部有限（R1568）；有限检验不代替无穷命题。[open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)保留全部入口。

## 原中央标量与固定源

R3301–3313 对所有辅助良素数 $q$、$p^a\mid q-1$ 给
$$
H_q=c_p\mathcal D_{q,p^a}\pmod{p^a},\qquad
v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty].
$$
$\mathcal D$ 来自固定半阿贝尔一动机，原两点恒等 Frobenius 支可取单位。须证无穷多个 $c_p\ne0$；全深分布、一致速度、MW 高度仍未限制额外通常可除类。

R3337 补全旧极的固定核为 $-G(Q)d\log w/(6(1-w/w(Q)))$，$w=y^2/225$。其第 $p-1$ 正式时间系数是真多项式，一次幂迹读 $-g_{p-1}/6$。相对 Gauss–Manin 模一维，但保留移动索引和 $p^2$ 归一。

R4011–4055 的双重积分、Mellin beta、Witt 首迹与固定旧乘子已登记；第二迹仍可抵消。R4059/4063 在固定仿射完成中两次整除给
$g_{p-1}=-p^2\sum_Ur_UK_p(U)$ 与 $\bar W_p=\bar K_p$，$W_p=(\log L)^2Z/(2p^2)$。
R4067–4083 的全精度自相关与 Cartier 原像将原量写为
$$
h^2(p-1)^2M_2/p^2=\operatorname{Res}_O A_p\,\delta_pG\,\omega\pmod p.
$$
R4087 使用固定级数
$$
L(V)=\sum_{j\ge0}\frac{(2/3)_j}{j!(6j+1)}V^j,\qquad
J(V)=L(V)\log(\sigma(z)/z),\quad z=225^{-1/6}uL(u^6).
$$
设 $r=(p-1)/6,\ C=225^r,\ E=(2/3)_r/r!$，$Y=\sum_{j<r}L_jw^{r-j}$、$K=\sum_{j<r}J_jw^{r-j}$，原测试可换成 $A_p^0=C(K+Y^2/(2E))$，$CE$ 为 Hasse 单位。仍须完整原尾段留数非零，不能孤立顶极。

## 真 BF、点迹与实际通常 Sha

R4232–4240 的固定 Heegner 源给 actual strict cup，65源有归一读数比超越。R4244 真实 BF 满足
$$
d_XU_M=-u_MF(X)(b_M\cup z_M(X)).
$$
其不可去极阶等于 cup 的 $X$-湮灭长度，尚无 $F$ 零阶上界。R4248–4260 用 $q^2$ 整平移、Gauss 和旧 trace 给完整 BF–Kato 比较；加 $[p]_\Delta=1$ 保原 commutator，无 $q-1$ 分母。原 $AX^2+BXT+CT^2$ 逐共链对应真正 Rankin 三次读数：
$$
D^3(1-\alpha^{-1})^2H_q=D^2c_{12}-De\,c_{21}+e^2c_{30},\quad
Dc_{21}-ec_{30}=D^2B,\quad D=-2L'_p(E^d)\ne0 .
$$
须保完整变形微分中的低阶共链贡献。R4264 无 Sha 前件给纯反圆 BF 为单位乘 BDP 与真 Heegner 点列，阶 $2k_M+j_M\ge2$，故 $U_M\in XC^1$、$(F/X)t_M=0$。原导子非平方自由，使用允许全分裂素数幂的 Castella–Hsieh，不能套 squarefree 版本。

R4268 的真实点范数格满足 $YS_R\subset W_R\subset S_R\simeq R$，$R=\Lambda_{(Y)}$。第一支 $W_R=S_R$ 给原正号 universal norm 点线和有限 capitulation；第二支 $W_R=YS_R$ 给原 usual Sha 的可除子线，实际点迹均落入 $p^{n-C}$ 倍底格。

R4272–4284 把此缺口变成真通常群。设 $A=E^M$ 解析秩一、$F_n=M_n^{\langle c\rangle}$，$J_n(B)=\ker(\operatorname{Tr}\operatorname{Res}_{F_n/\mathbf Q}B\to B)$。所有局部点迹满射；真纤维的 marked 双边界是 $-b_n\cup\kappa(T)$。奇阶整格上 $D=\gamma-\gamma^{-1}$ 给 $J_n(A)^\vee\simeq J_n(E)$，两个真纤维的 CT 配对恢复原 strict 读数。充分大 $p$ 使 $\Sha(A/\mathbf Q)[p^\infty]=0$，则
$$
\Sha(A/M_n)[p^\infty]^{\Delta_n}\simeq
\ker\left(h_n(T,-):
\frac{E(\mathbf Q)\otimes\mathbf Z_p}{\operatorname{Tr}E(F_n)\otimes\mathbf Z_p}
\longrightarrow p^{-n}\mathbf Z/\mathbf Z\right).
$$
正交像的 divisible 误差用真实回程 $\phi s=[p^n]$ 无损去掉，不平均不变提升。第一范数支该群一致有界，第二支有阶 $p^{n+O(1)}$、相容 true torsors 和固定 Prüfer 线。下降仍受 $H^2(G_n,A(M_n))$ 点迹商阻碍；底域伴有限和 $cd_p\Gamma=1$ 均不消此障碍。

## 原 Fermat 两曲线的全局比与惯性盘

固定 $x^3+y^3=19,37$。R3590/3594 的同导子原/秩零反扭中央值比，经固定归一为正有理数，阶乘权在每个保留普通 $p$ 读原 Katz 阶，细权进度有大量实有界项。R3598 的完整权一表给固定代数–超几何级数。R3602 的模 $p^3$ 检验虽为 $O(p^{3/2})$，真净分母在正下密度 $p$ 可同时大于任意 $\exp(Bp)$；不能再假设固定指数分母界。R3606 的惯性高低权 binomial 消去保留整个比值和实际 CM 邻居。

R3610 用完整超奇异变形盘上有界 Hodge 卷积及所有偶导子 CM 轨道，证明原行
$P_\Delta f_\xi=\mathcal R_\ell*P_\Delta f_\eta$，$\mathcal R_\ell$ 为真正 Rubin 比、分母为单位。首 CM 原函数整迹严格零，二阶
$$
d_2=D_\eta(0)\log(1+z_\ell)^2[T^2]\mathcal R_\ell,\qquad
d_2/\ell^2\equiv D_\xi((\ell+1)/3)/(\ell w_\ell)\pmod\ell .
$$
整个通常 Selmer corank 不超过原阶，秩二使其至少2；上述首权估值恰1即通常有限。同一阶乘有理比在所有充分大惯性处也读原阶。

R3614 将 $\mathcal R_\ell(\rho^{-1})$ 接到首圈 Frobenius 反标记的真实 tame Hecke 中央比；reference 估值恰 $1/(\ell+1)$。完整 primitive Galois 轨道、每条有理射线的 $\chi_{-3}$ 消求及 Brun–Titchmarsh 给两曲线同时密度一非零。原阶为偶，选定处估值 $\le3$ 足够；共轭可移动该处，当前非零只保证有限估值。

R4119 在同一权、固定 $B_{3,\infty}$ 上给 $A_\nu(m)A_{\bar\nu}(m)=(9/q)t_q(m)^2$，$t_q(m)\in\mathbf Q^\times$。原/伴比在固定权归一后为一个真有理平方，全部有限处赋值与高度同时减半；尚无跨处统一符号或无穷半阶1。

## 完整原角的有限层判据

R4091/4095 的有号径向均值及完整包误差、R4099 的固定权二 Hecke resolvent 已登记。深度变量不读原角零阶。R4103 保原平凡驯及全部纯野平移，同一数域、固定 $Dp^2$ 清任意深度分母，复大小 $O(p^b\log p^b)$；共同局部 CM period 单位不当全局数。R4107 用权三 CM 递推得到原二阶的每层有理整数，整除 $p^n$ 当且仅当相应原二阶数位为零。

R4111 的完整分裂表是实际 definite 范数之差，全部较低角均保留；原二阶零迫 raw 一阶矩在两 CM 处都被 $p^n$ 整除。真生成元共同选择给大小 $O(pL^{3/2}\log L)$，范数界仍高于 $L^2$。
R4115 在惯性 $n=2h-1$ 层，真实 $T_n$ 整除偶层 cyclotomic 因子，得 bounded $B_q$：
$$
\operatorname{ord}_0\mathscr L_q=2\operatorname{ord}_0B_q,\qquad
D_{q,2h-1}\equiv(-1)^{h-1}\ell^{h-1}B'_q(0)\pmod{\ell^{2h-1}}.
$$
导非零最终估值为 $h-1+v_\ell B'_q(0)$；导零则各层增强整除。一次不整除即整个 usual primary 有限，仍需无穷研究素数。局部 signed parity 及 primitive/trivial 角不可删。

## 其他入口与执行

原 $E_{-39}$ 的固定十二次核、$E_{41}$ 的全混合迹/闭圈矩/标记等分布、Kato 整格和共同参考仍保留在 open/GAPS。旧 $E_{17}$ 不算新族。R3570–3586 全局元随素集精度增长；R3939/3943 禁止填充行列式，R3947 的全有限 content 尚缺严格高度界。

## 执行状态

数学计算只用公开仓库 Actions。每次实际 pull 后核根与课题 README，至少每小时一次；变更只读差异并更新已读提交。每条结论立即独立推送；非快进即 pull --rebase 重推。最后成功恢复后已于09:08 UTC浅部分克隆并实际 pull，规则未变；到09:33 UTC第四次断线前每次原生登记均先拉取。10:08 UTC按小时再次尝试，执行服务仍报502，无法运行 git；不能把 API 核查当作实际 pull。离线继续逐父提交核两份 README、完整推送已审核证明；恢复后立即补实际 pull。R3606、R4268、R4107 的原生推送均已在断线前成功。检查点保留，不动其他会话文件。

## 新增数学结论

### R3622：The integral Galois norm of the first CM orbit bounds the marked inverse Rubin valuation by one quarter of the totient asymptotically

对首圈真实 Hecke 角值 B_{α,k}=(ℓ/Ω0)L_{Nℓ}(Ψ_{α,ℓ}^{(k)},1)，以 actual quotient differential 和固定整权一 section 证明一个固定 D 清掉全体 ℓ、角及全部有限处分母。CM Galois 只在原旧权乘根单位并平移完整 primitive k≡1 mod3 轨道，故 (∏_k B_{α,k})^{6(ℓ+1)}∈K。原处每项的强迫分数估值为 k/(ℓ+1)+t_k，t_k∈Z≥0，t_1正是原逆 Rubin 比估值；不声称 t_k 共轭不变。全范数整性、每条有理射线消求与全 Fourier Parseval 给 Σt_k≤φ(ℓ+1)/4+O(φ(ℓ+1)loglogℓ/logℓ)，从而原 usual Selmer corank≤原阶≤t_1 也有此界。在同一密度一惯性集合至少半数 primitive 槽达到最低赋值，但原 k=1 不能任意换槽；仍需 t_1≤3。真实平方根同减半上界和目标阈值，未自动闭门。[完整证明](results/R3622-the-integral-galois-norm-of-the-first-cm-orbit-bounds-the-marked-inverse-rubin-valuation-by-one-quarter-of-the-totient.md)。
