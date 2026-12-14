# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：5f7792fe24f2c629e988472b47821aad42e466bc

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限；固定有限族亦可。$E_{225}:y^2=x^3+225$ 的代数与解析秩均二。89主部为零（R1516），17、29、41主部有限（R1568）；有限计算不代替无穷性。[open](open.md)、[GAPS](GAPS.md)、[结果索引](results.md)保留所有入口及完整证明链接。

## 原中央数位与通常可除类

R3301–3313 给所有允许辅助 $q$、$p^a\mid q-1$：
$H_q=c_p\mathcal D_{q,p^a}\bmod p^a$，$v_p(c_p)=\ell\Sha(E_{225}/\mathbf Q)[p^\infty]$。$\mathcal D$ 来自固定两点一动机，Frobenius恒等支可取单位。须证无穷 $c_p\ne0$；高度、分布与有限检验均不排除额外 usual 可除类。

R3337 补旧极核为 $-G(Q)d\log w/(6(1-w/w(Q)))$，一次幂迹读 $-g_{p-1}/6$。R4059–4087 的两次整除、真实自相关与 Cartier 原像给
$h^2(p-1)^2M_2/p^2=\operatorname{Res}_O A_p\,\delta_pG\,\omega\bmod p$。
原测试可换成 $A_p^0=C(K+Y^2/(2E))$；$Y,K$ 是固定 $L,J$ 级数短截段，$CE$ 是 Hasse单位。仍须完整尾段留数非零，不能孤立顶极或丢掉 $p^2$ 归一。

## 真 BF、真实点迹与纯二阶障碍

R4232–4244 固定 Heegner 源给实际 strict cup，真BF满足
$d_XU_M=-u_MF(X)(b_M\cup z_M(X))$。不可去极阶等于cup的湮灭长度，但未给 $F$ 阶上界。R4248–4260 用$q^2$整平移/Gauss/旧trace保原标记，无$q-1$分母：
$D^3(1-\alpha^{-1})^2H_q=D^2c_{12}-De\,c_{21}+e^2c_{30}$，
$Dc_{21}-ec_{30}=D^2B$，$D=-2L'_p(E^d)\ne0$。
必须保变形微分中低阶共链。R4264 纯反圆BF为BDP乘真Heegner点列，阶 $2k_M+j_M\ge2$；$U_M\in XC^1$、$(F/X)t_M=0$。原导子非平方自由，采用允许全分裂素数幂的 Castella–Hsieh。

R4268 真点范数格只有 $S_R$ 或 $YS_R$ 两支，后者允许原usual可除线。R4272–4284 以实际反射域迹纤维、整 $D=\gamma-\gamma^{-1}$ 及CT，将伙伴的整个usual不变群识别成原点迹商上单一高度的核；回程 $\phi s=[p^n]$ 无损去可除误差。坏支有相容真torsor；点迹 $H^2$ 阻止直接下降。R4288 独立域不自动去共同可除线。R4292 的17源允许超越系数超平面，第二实际Heegner范数能检测第一源高度核的真torsor。

R4296 在固定389a上用Huang正式混合矩（符号+/-、导子素于6）构造固定中心/叶菜单，四次域三扭真秩1、1、0。两轴有对侧角色的真Heegner点范数；任意非坐标斜率的全部点迹被 $p^{n-\max(v_px,v_py)-C}$ 控制。完整高度的共同radical
$U\simeq V_p\Sha(E/\mathbf Q)$，与原MW直和；秩零第四角色使 $U$ 真可提至 $\mathbf Q_p[[X,Y]]/(X^2,Y^2)$，尚缺纯二阶约束。

R4300 真仿射 $Z_n(u)\in\Sha(A/F_n)[p^n]$ 满足
$\operatorname{CT}(Z_nu,Z_nv)=h_b^{(2)}(u,v)/(2p^n)$，
$(\gamma-1)\operatorname{res}Z_nu=-\operatorname{res}\bar u_n$。
R4304–4312 rank-zero mixed transgression在两完整纯塔点格整和的像统一有界；共享cap线且底层Selmer lift完全相等时仍有高阶饱和缺陷，完整新mixed点作用未定。

R4316已覆盖**整个**原 $s=\dim V_p\Sha$：伙伴真实约化群
$R_n^{\Delta_n}\sim(\mathbf Z/p^n)^s$，核余核统一有界。Case I用全部s个不cap方向的仿射torsor；Case II用s−1个及原高度核点真torsor。高角色真Heegner生成令Div上固定 $\gamma^{p^b}$ 恒等，lift缺陷保住不cap方向。两simple块外恰s个偶 $e_j\ge2$，
$\ell((I^rR_n)^{\Delta_n})=n\#\{e_j\ge r+2\}+O_{p,r}(1)$；
负反射不变部有界，$e=2$数量是指定真实CT二阶秩。须独立斜率 $<2$ 上界，不能只去Case II或借任意CT伙伴。

## 原 Fermat 两曲线的固定导子首位

固定 $F_q:x^3+y^3=q$，$q=19,37$。R3590–3606 的原/秩零伴中央值比在固定权归一后为正有理数；阶乘权读原普通阶。R3602真分母在正下密度素数超过任意 $\exp(Bp)$，不可假设固定指数上界。
R3610 在整个超奇异盘得 $P_\Delta f_\xi=\mathcal R_p*P_\Delta f_\eta$，分母是Rubin单位；整个usual corank不超过原阶。首CM原函数整迹严格零，
$d_2=D_\eta(0)\log(1+z_p)^2[T^2]\mathcal R_p$。
R3618 把$d_2$写为固定水平周期比的对数原函数在真正首CM邻居上的单迹；该水平周期比未声称代数。

R3614 原逆权定值在两曲线共同密度一惯性素数非零。R3622 全有限整化与真实Galois范数给选定估值约 $\varphi(p+1)/4$ 的上界。R4123 在固定 $B_{3,\infty}$ 上给实数域中的真实首圈平方根 $U_{q,k}$；原色类各仅2、4点，原处 $2v_pU_{q,1}=v_p\mathcal R_p(\rho^{-1})$。R4127短Euler权使许多角四行同时最小，但共轭改变p处，不能移到原k=1。

R3626 在整个整数type格上，单个随有限p组/精度变化的s满足 $(2-T_s)/3\equiv e_p$；固定s时补空间作用秩 $\gg_s p$。R3630 两真正正有理乘积同时读原首位，并在每个有限联合Hecke条件中有大实对数；实非零不控制p首位。

R3634 已去掉s：取 $\theta(D^{m+1})$ 的两个实际极端torus测试，主动一极是高目标×低秩零伴，另一极严格零。共用J与三次相位给 $r_q(m)\in\mathbf Q$：
$$
r_q(m)^2=(q/9)\beta_q A_\nu(m),\quad 6\mid m,\qquad
U_{q,p}\equiv-(q/p)r_q(p+1)\pmod{p^2}
$$
对全部充分大$p\equiv2\bmod3$成立。比较保原F₁剩余块、R1082真实−2 cocycle、全部旧色类及双极相位。$p\equiv5\bmod12$ 时高3处先取非平凡$\psi_h$线，$\chi_{p^*}$的norm扭同时恢复原type与toric字符。
$v_pr_q(p+1)=1$ 即整个通常主部有限；原阶至少4迫$p^2$整除此真实有理数的约分分子。**当前实际问题是该第二位在无穷p非零，不是高权中央值本身非零。**

R3638 原指定首圈值精确零的惯性素数至X仅 $O((\log\log X)^2)$；Galois只转移零，不转移估值。R3642 同一CM轨道反向第k−1导读所有 $1\le k\le p$ 的原 $\mathcal R(\rho^{-k})$，参考赋值恰k/(p+1)。两小tame阶是真二次Dirichlet与三次Kummer中心；首次角越界真进位已算，但仍缺某一原k的估值 $<4(1+v_p(k))$。

R4119 的原/伴乘积为真正有理平方；R4131 在普通分裂p用离开CM apartment的旗标给同一全球符号的解析插值，阶为原Katz阶的一半，仍缺无穷半阶1。R4107每层有理整数、R4111分裂definite范数差、R4115惯性原矩的半斜率判据均保留，不能删primitive/trivial角。

## 其他入口与执行

$E_{-39}$ 固定十二次核、$E_{41}$ 全混合迹/闭圈矩/标记等分布、Kato整格及共同参考保留于open/GAPS。旧$E_{17}$不算新族。R3570–3586全局元随素集精度增长；R3939/3943禁填充行列式，R3947全有限content缺严格高度界。

## 执行状态

数学计算只用公开仓库 Actions。每次实际 pull 后核根与课题 README，至少每小时一次；变更只读差异并更新已读提交。每条结论立即独立推送；非快进即 pull --rebase 重推。第五次执行服务断线持续10:56–11:04 UTC；期间R3638、R4312登记已核main并完整补推，API核查未冒充pull。11:05:16 UTC重建部分克隆并实际pull至 ad7e98bc3c44be6d8bc602a2d19aff8e57e92647，两README均未变。终端已恢复，原生拉取与推送继续；检查点保留，不改其他会话文件。

## 新增数学结论

### R3642：Every negative Rubin weight on one inert CM orbit and the first wrapped carry in its genuine high toric derivatives

同一实际首CM轨道上，以反向水平参数w=a/b₁的第k−1阶除阶乘导数，逐个精确读取原Rubin值𝓡(ρ⁻ᵏ)，1≤k≤p；秩零参考在原标记处恒有赋值k/(p+1)，没有高权分母非零假设。双de Rham特征线共同运输消去下阶shear，给真实中心字符barλ^{2k−1}εαθ_p^k；k=(p+1)/2为二次Dirichlet扭，p≡8 mod9时k=(p+1)/3为三次Kummer扭，旧3型及全Euler均保单位。整数tame参数的Pochhammer完整尾界还给首次角越界的真实进位−l·binom(r+j−1,j)D₀，指定该角赋值恰l/(p+1)+2。原阶≥4则每个标记k的值至少4(1+v_p(k))；精确非零可转Galois轨道，选定处赋值不能转移。仍须至少一个原标记k违反此下界，尚未完成主目标。[完整证明](results/R3642-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md)。

### R4316：The entire original Tate–Shafarevich rank and every even augmentation length in the reduced ambiguous groups of the rank-one companion

对固定秩一Heegner伙伴，令s=原整个usual Sha的p-corank。真实有限层约化群R_n的全dihedral不变部与(Z/pⁿ)^s有统一有界核余核：Case I由全部s个原Sha方向的真仿射torsor给出；Case II保留s−1个方向，再加入原高度核点的真不变torsor。高角色真Heegner生成使Div上γ^{pᵇ}恒等，仿射lift缺陷−pᵇres ū_n检测所有不cap方向，未漏可除类。ordinary控制、固定nilpotent整格及反射derived高度给恰两simple块和s个偶e_j≥2；每个r有ℓ((IʳR_n)^Δ)=n·#{e_j≥r+2}+O_{p,r}(1)，负反射不变部有界，e=2数是真有限CT二阶高度秩。已核Castella–Hsieh Th6.1及Howard Th4.2；尚缺独立于s的斜率<2上界，主目标未完成。[完整证明](results/R4316-the-entire-original-tate-shafarevich-rank-and-every-even-augmentation-length-in-the-reduced-ambiguous-groups-of-the-rank-one-companion.md)。
