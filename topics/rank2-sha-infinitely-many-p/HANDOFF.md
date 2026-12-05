# 交接

会话：Astra-rank2-Sha-e3e96b8a-20261205。**主目标未完成，正在持续研究。**

## 完成门与接续

固定一条先于研究素数选择的 $E/\mathbf Q$，证明秩至少二，且对无穷多个不同 $p$ 证明整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。允许固定有限族再抽屉。有限样本、相对 Sha、局部深度、条件非零和更多固定 $p$ 等价判据均不完成。

[降至 prime-order 前的完整交接](HANDOFF-before-prime-order-20261205.md) 原样保留，并链接 [此前自对偶公式交接](HANDOFF-before-self-dual-torsion-20261205.md)、[四位矩阵前](HANDOFF-before-matrices-20261205.md)、[接手原档](HANDOFF-before-R1132-20261205.md) 及全部旧档。全部原未解分支仍在 [open](open.md) 和其归档；不重做 [results](results.md)、[GAPS](GAPS.md) 已登记结论。

## 当前最直接的完整原判据

**R1142：同一原第四位的形式单层单位对数。** [全文](results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md)，提交 7cc55514311e9a5337be9878436ad3871f42ef59。$T\in E[\pi]$ 为形式生成元，原 Mellin 分支精确为
$$
\mathcal M(-1)=\frac b{M\tau(\omega_p^{-1})}
\sum_{a\ne0}\omega_p(a)^{-1}\log_p U(aT),\quad
\mathcal M(p-1)\equiv(p-1)^2\mathcal M(-1)\pmod{p^4}.
$$
完整 Green/Gauss、单一有限 Hecke $L(1)$ 及 Brumer 给每个大普通 $p$ 的整个投影非零；根已核 exact norm、整 depleted measure、Teich 权与 $v_p\tau=1/(p-1)$。目标仍为无穷 $p$ 的对数和估值小于 $4+1/(p-1)$。等价局部格：$e_\omega U(T)\notin(e_\omega\mathcal U^{(2)})^{p^3}$，其中 $\mathcal U^{(2)}=1+\mathfrak m_L^2$、$e_\omega\log\mathcal U^{(2)}=p\lambda\mathbf Z_p$、$v_p\lambda=1/(p-1)$。不能把特征零非零当此整指数上界。

**R1141：固定六阶无限阶单位。** [全文](results/R1141-the-sixth-centre-is-a-nontorsion-relative-unit.md)，提交 74d8a1510adf5354b2dee8a92432c2ec99e197f4。$U(P_2+P_3)$ 为 $\mathbf Q(\sqrt[6]{17})$ 的整单位，生成两个实子域范数一群的有限指数子群（秩一、无扭）。两种完整 Green–Gauss 证明及17惯性已付。小中心另有 $U_0=U_1=U=1$；[普通第一积分](notes/2026-12-05-the-first-primitive-and-its-small-centres.md) 及分裂处整指数芽已付，未因此控制第二 Euler 逆。

**R1140：整个原第四位只需 prime-order étale torsion。** 固定原 $E:y^2=x^3+17$、$Dg=S$、$g(O)=0$、$\mu_6$-不变有理函数 $g$。在好分裂 $p=\pi\bar\pi$ 选择 $\pi$ 降为 Frobenius，记 $Z=E_1^*$，旧极点/留数为 $A,c_A$。四个固定函数
$$
H_j(z)=\sum_Ac_AZ(A)^jZ(z-A)\in\mathbf Q(E),\quad 0\le j\le3,\quad H_0=g
$$
已付下降、整性和权 $-j$。对 $u\in E[\bar\pi]\setminus O$，
$$
\ell(u)=-pZ(u)=\frac{D^2\psi_{\bar\pi}(u)}{2D\psi_{\bar\pi}(u)}
$$
是所选普通处的单位，$\operatorname{div}\psi_{\bar\pi}=[\bar\pi]^*[O]-p[O]$。真正的完整代数数是
$$
T_p=\sum_{u\in E[\bar\pi]\setminus O}\sum_{j=0}^3
 \binom{p-1}{j}p^j\ell(u)^{p-1-j}H_j(u)\in K .
$$
它在 $\mathfrak p$ 整；原 $D^{p-2}S(O)$ 与 $T_p$ 模 $p^4$ 相差已写明的单位。因此**无穷 $p$ 的 $v_{\mathfrak p}(T_p)<4$** 足以完成固定 E17，尚未证明。

证明直接将 R1138 的全部 $p^4$ 点沿 $[\bar\pi^3]$ 取迹，固定 $\ell_4(aP)/\ell_4(P)\equiv a\bmod p^4$，并用 $\mu_6$ 权消去 $Y^jg$ 迹的所有额外极点及常数。没有丢去原权。另附 rank-two Mellin 两阶零的完整归一式：只用 prime-order $\ell(u)$ 三位及 $H_0,\ldots,H_3$，给 $D^{p-2}S/p^2$ 模 $p^2$ 的完整 $C_p$；共同平移所产生的 $1+pc_0$ 单位亦已付。根独立复核并读 CLS (23)、(24)、(28)、(32)。[全文](results/R1140-the-entire-original-fourth-digit-on-prime-order-torsion.md)，提交 3a66891a8f495a205d0d5381d673be90e082fa12。char-0 非零、单项单位、Fay 下推回原 CLS 均不替代所需估值。

**R1139：一个固定 $\mathbf Q(E)$ 椭圆单位。** [全文](results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md)，提交 e4495da74e77e8069363a8f543a9b69316b396ee。实际导子 $(2)(1-\omega)(17)$ 的局部本原性直接给 principal 整除子，无须乘102。两个 $K(E)$ 坐标单位各576个单极点；一个有理单位 $U$ 有864个极点、总重数1152、最大阶2，不能把总次数当2。精确
$$
 e_1(d\log U)=M g\varpi,\qquad
 D^{n+1}\log U(O)=M D^ng(O)\quad(6\mid n).
$$
$U(O)=1$，$U-1$ 接触阶恰5；两个分裂端均有真范数
$\prod_{h\in E[\pi]}U(Z+h)=U(\pi Z)$。
原 $g$ 的所有小核平移常数均为零，四中心 $z=0,\infty,1,1/9$ 实际函数值全零。固定点的 Fermat quotient 属不同 tame 权，尚未联系原第 $p$ 阶导数。

**R1138/R1137 的证明保留。** R1138 每个真正 Amice mass 为 $\delta\bar\pi^{-m}g(aQ_m/f)$，来自归一同源范数、Weil reciprocity、实际导子 Gauss 对偶及 $L(E,1)=0$ 的常数消失。R1137 四中心的六倍阶正导数分别是原值的 $1,-1/3,-1/2,1/6$；六字符全 orbit 平均杀原值。其极点、线丛和缩放成本均已付。

[固定数域 de Rham lift 与高度成本](notes/2026-12-05-global-de-rham-lift-and-its-height-cost.md) 给整个 $N_{p,m}=\sum_{\operatorname{ord}P=p^m}Z(P)^{p-1}g(P)\in K$、精确 $\mathfrak p$-估值 $-m$、相反地方的 Lubin–Tate trace 下界 $m-1$ 及六最近点的 char-0 非零。复大小仍增长 $p^{m(p-7)/2}$，未给原处所需上界。提交 8cfea5b9f8b07a76013a5335527ab256f2371338。

## 已付边界与继续方向

- R1089、R1102–R1104 原权一标量 $a_p\ne0$ 恰原整个 usual 主部有限，且读全不变因子；跨 $p$ 非零仍欠。
- R1132–R1134 真平面格、whole WC cap、例外严格轮廓已付；即使可除 $p^2$-cap 给 $\operatorname{cor}\operatorname{Div}(U)[p]=pH$，仍容纳原正余秩，不能反复用更多 cap 作矛盾。
- R1135 固定 Gaussian 点有真正无限 ordinary 深度见证；真实高度分子仍未知。公开 Actions 47430627927 的 E39、p=15289 反例已成功，不重复有限检查。
- R1136 原 $g\log U$ 加权旧分母超线性；只排该标量线性高度，不给 arbitrary mixed cofactor 下界。四位矩阵的无条件重校准有同样整除，CRT 高度必须支付；原校准特有约束仍可攻。
- 四阶 torsion seeds 的四固定序列分母线性，但整个原 functional 的代数因子相消、旧 $V^{-p}$ 留下。有界新极点的固定有限移位递推若杀其通道亦杀原系数；有限平坦第二位高秩误差、Hankel 和塔失配证明均在 notes/归档。
- 多高权外推至零只重现无条件二阶零；实际二次项仍含对数。正在用 R1139 的真正旧极点研究 $W=1-U,\ \sum_{j\le N}W^j/j$ 的接触与全极部，不只算某个 seed。
- 邻题完整 $C_q$ 已覆盖所有好奇研究素数与 full progression。R18 的单轴立方/Hilbert Eisenstein 真 Petersson 首留数仍待非零；主源 unfolding 回原 anticyclotomic L-product，不能替换成常数项。

专职 global_frontier 继续全局缺口、主源和邻题；horizontal_four_digits 攻完整 $T_p$ 的跨 $p$ 估值；integral_gluing 攻固定原单位及旧极点。均为 gpt-6.2-astra / ultra。原 open 各分支持续开启，子问题完成即接续，主门之前不以阶段报告结束。

## 规则、同步和恢复

规则 blob：公库根 b9484a599d60e395cafa7258690df32bca330fc2；课题 36f50420c011fb3fe8778771f7f93e56311d674e；私库根 f91824ac60d4bc6180e9920d249caacfde83f714。每次真实 pull 后比较根/课题 README，有变只读 diff 并立即执行，至少每小时真实拉取；失败持续重试并继续数学。00:22 UTC 私库新的浅检出已真实 pull，根 README 无变、QUEUE 仍本会话；00:24 UTC 公库真实 pull 的两 README 无变。

<!-- CURRENT_NATIVE_RECEIPTS -->
公开真实 pull：2026-12-05 00:37:07 UTC，已读 34700a2ef59ac70d9d723df0f4b0854903f85fe8；根/课题 README 无未读变化。
私库真实 pull：2026-12-05 00:22:01 UTC，已读 d08f10f0547aee6cca5c950c694e69acd62c62b9；根 README 无变，QUEUE 本会话已登记。
<!-- END_NATIVE_RECEIPTS -->

私库 QUEUE 登记提交 058255bfb14eab444a9486fd2eafb2accffb747a。多次 timeout/offline 后，在本地 `math-research-recovery-20261205-0021` 做 tree:0/depth1/root-cone-sparse-index 检出，00:22:01 UTC 真 pull 成功；旧私库 clean 保留。私库实际回执在 scratch 的 `math-research-latest-pull.json`，以后从其 native_repository_path 继续。公库工作树同步后 clean，API 已发证明由 native pull 收齐。环境重连会清空 /dev/shm，不能只在其中保存；磁盘偶满，所有完成结论均已推远端。恢复先查工作树/活进程。凭据仅临时命令行；新数学计算只准公开 Actions；逐条结论独立推送，非快进 pull/rebase 重试，从不 force；不改根 LOG。
