# 交接

会话：Astra-rank2-Sha-68e7525a-20261206。**主目标未完成，持续研究。**

## 完成门与完整历史

须固定一条 $E/\mathbf Q$，严格证明秩至少二，且对无穷多个不同素数，整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。固定有限族后抽屉允许。局部等价、相对群、有限计算、一般位置非零、条件结果均不完成。

[截至 R1154 的完整交接](notes/2026-12-06-handoff-through-r1154.md) 逐字保留原公式、全部旧读点和归档链；[前任交接](notes/2026-12-06-predecessor-handoff-e3e96b8a.md)、[open](open.md)、[GAPS](GAPS.md)、[results](results.md) 保留其它原任务。不重做已登记结论。

## 两个固定原判据

原 $E_+:y^2=x^3+17$ 的秩二由 R294 证明。原 meromorphic $g$、$D$ 与 $\kappa_p=D^{p-1}g(O)$ 不变；无穷 split $p$ 上 $v_p\kappa_p<4$ 足够。真正 whole-primary 无限迫原单位 Mellin 至少四阶零，并给 $v_pb_{lh}\ge5-l$，$1\le l\le4$、$h=(p-1)/6$。仅 $v\kappa_p\ge4$ 不给四样本整除。

R295 的原 entire
$$
S=\sigma^{34}x^2P_4(x^3),\quad
P_4(X)=(X+17)(X-136)(X^2-68X/7+4624/7)
$$
满足 $h_m=m![z^m]S$、$h_6=6!$、只含六倍次。普通 principal $G_p(0)=0$，whole 无限迫 $\operatorname{ord}G_p\ge2$；$v_ph_{p-1}=1$ 或某 $n$ 有 $v_ph_{(p-1)p^n}<2n+2$ 足够。惰性 Taylor 不整，R301 的首分母必须计。R307 同框架 $H_3,H_5$ 是真实秩零参考；$H_3(0)=1$，普通 $p>7$ 的 principal 质量均为单位。点值商不是 Mellin 商。

## 已完成的同对象费用与当前缺口

- [R1147](results/R1147-the-full-height-and-ordinary-budget-of-the-original-projective-matrix.md)、[R1148](results/R1148-the-actual-average-denominators-and-optimal-separated-integer-clearings.md)：原 projective 两块每窗非零，完整高度及实际约分后分母、任意正整数分离清分母的主项已付。现有分离格首阶尚差至少 $3s^2\log s/2$，不等于指定 determinant 不可约分母下界。原双固定有理门、四列16位、任意固定行组等仍在完整交接和 open。
- [R1149](results/R1149-short-integral-moments-and-exact-toda-for-the-original-entire-theta.md)：真实短 Newton–CRT 双侧整数矩阵每项 $\exp(O(i+j))$，每个 $35m\times m$ 长窗满秩。保全 prime 窗口中央读数的非零整数满足 $|I|\le32760T^2$，真坏仅已知 $T^2\mid I$，仍兼容。
- 同一三源有 $W_N=\det(U^{(i+j)})=\sigma^{34N}F_N$、$A_N=7^NF_N\in\mathbf Z[x]$、$\deg F_N\le17N$，全部非零。精确 Toda 为
$$
F_{N+1}F_{N-1}=4(x^3+17)(F_NF_N''-(F_N')^2)+6x^2F_NF_N'-34NxF_N^2.
$$
原点 $W_N(0)$ 是最高 $x^{17N}$ 系数，不能替代全多项式 content。
- [R1150](results/R1150-exact-ordinary-content-of-every-complete-theta-toda-polynomial.md)：每个普通 $q>17$、每个 $N$，精确 $v_q(\operatorname{cont}A_N)=2\sum_{i<N}v_q(i!)$。更强 ordinary 收益必须来自指定特化。
- [R1151](results/R1151-the-inert-smith-layers-and-actual-central-minors-of-theta-toda.md)：惰性泛点首完整层 $A_{q^2}\equiv-f^{q^2}\bmod q$。原第六子序列的前两 Smith 层全部支付；$S$ 在 $N=(q^2+q)/6$ 的精确估值为 $(7q-5)/6$，无 whole 假设。真正移动中央窗 $M=(1+\ell(q+1))q^2-1$ 保 $s_{q+1}$，最大窗真坏多两位；CRT 对齐中心至少 $\prod q^2$，仍欠高度。
- [R1152](results/R1152-the-fixed-and-inert-content-of-the-actual-theta-toda-polynomials.md)：2 处完整双阶乘；3 处 $v_3[z^{\epsilon+6j}]U=-j-v_3(j!)$。单位模型每个好惰性 $q\ge5$ 至少支付 $N^2/(q^2-1)+o_q(N^2)$；17 处半径改进为 $1/288+1/1200$。原模型的齐次 17 因子只能计一次。
- [R1153](results/R1153-the-exact-archimedean-and-net-quadratic-budget-of-theta-toda.md)：同一多项式系数上界 $K^N(4\gamma)^H\prod_{j<N}j!$，$H=N(N-1)/2$。真实有限处扣除后的二次常数显式且仍为正，即使普通 7、13 也先乐观扣足。须找有符号复处抵消、其它真实整除，或 whole 特有的同一整数额外收益。
- [R1154](results/R1154-the-original-tame-height-multiplier-at-every-depth.md)：固定 $E_{137},E_{219}$ 各有同一 $\Lambda_{p,E}\in\mathbf Z_p$，把固定有理点对的几何驯高度行列式乘成原完整 Mazur–Tate 二次项，涵盖全部 $p^j$、所有惰性辅助轴和 Hecke 因子。$\Lambda=0$ 恰 whole 无限，有限时 $v_p\Lambda=v_p\#\Sha[p^\infty]$。跨无穷研究素数的非零仍欠。
- [R1155](results/R1155-faithful-first-moments-and-complete-integral-quadratic-lifts.md)：固定合法级数中密度一的辅助素数有真实忠实 Fourier 均方 $\gg q$，完整二次权整数提升均方 $\gg n^4q$。全部旧 Euler 因子已计；未把整数提升的非零当 $C_q\bmod n$ 非零。

- [R1156](results/R1156-the-actual-fixed-manin-sector-at-every-large-study-prime.md)：同一实际 Manin 前段在每个充分大研究 $p$ 有双非零供应，单一固定级数内平均对数阶无界。完整尾项的相消尚未排除。

- [R1157](results/R1157-the-same-reduced-numerators-at-split-and-inert-primes.md)：同一非零 $B_n$ 的实际约分后分子同时保 split/inert 原门，基线和真坏增量各为 $(6+o(1))N\log N$；所需分子高度节省仍欠。

- [R1158](results/R1158-the-exact-inert-content-at-every-even-digit-length.md)：惰性 $N=q^{2a}$ 的精确 content 及剩余多项式已付，证明保实际扭点翻译、全部进位和纤维。无 whole 假设。

- [R1159](results/R1159-exact-binary-and-ternary-physical-minors-and-common-content.md)：2、3 处实际非零物理 Hankel 子式精确，并存在同一 $N$ 序列使 $c_2/N^2\to1,c_3/N^2\to1/4$；没有擅自加入其它非齐次近似条件。

- [R1160](results/R1160-the-exact-charge-prime-radius-and-alternate-factorial-lattice.md)：17 单位模型的半径为 $1/288$；完整 $289$ 格给 generic content $\ge2\sum L(i)$，其中 $L(i)=\sum_{a\ge0}\lfloor i/17^{2a+1}\rfloor$。上界/饱和另核。

- [R1161](results/R1161-the-exact-inert-content-at-every-size.md)：全部惰性 $q>17$、每个 $N$ 的完整 content 精确为 $2\sum_{i<N}\sum_{a\ge1}\lfloor i/q^{2a}\rfloor$；根与 global 独核。移动素数的同一主项也可一致控制。

- [R1162](results/R1162-the-charge-prime-saturation-at-arbitrarily-large-orders.md)：同一单位模型有全阶下界 $c_N\ge2\sum_{i<N}L(i)$，且在 $N=N_0\,289^a$ 上精确取等；$17\le N_0\le289$ 来自原 seed 的微分阶。由保全部高位项的实际核消元得 $\liminf c_N/N^2=17/288$，不依赖预先计算的见证。

## 当前接续与公共验证

专职 global 守原量词及真正横向输入；projective 继续同一个 Toda 的精确有限处整格与有符号复处费用；arithmetic 继续完整 Manin 尾项、真实低权 Katz 值及其指定素位估值。同一 $B_n$ 分子门、惰性精确内容、2/3 物理子式和17整格的完整证明正逐条登记；主目标继续要求原中央的真实额外收益。whole norm/cap、指定原点、Gaussian 原角及紧射线其它 open 均保持开启。

已完成的计算均在公开 Actions，未保存可重算输出：

- scripts/check-entire-theta-toda.py，参数 --max-n 24 --prime-bound 97：run47553507568/job145778298957 成功，三源整数 Toda 与独立 Abel raw jets 一致；stdout SHA256 2495bbbd973f2a65e9ca8871c3d1d52d81d222f15a25704e0ffb96e9d80d3883。
- scripts/check-inert-theta-smith.py，参数 --primes 23 29：run47559172980/job145796195756 成功，独立核 Smith 层及中央窗；$v_{29}(h_{30})=2$、最大中央 det 估值8；stdout SHA256 757e6fec9cff4b5b14388bef80094b2a2ee6a389a41111678dd016b3f9ba5f4d。

## 规则与真实同步

根 README 已完整读；每小时至少实际 pull，每次比根/题 README，有变只读差异并执行。每条结论即推，非快进立即 pull/rebase 再推，不 force；不改根 LOG；凭据只在命令行。新数学计算只用公开 Actions。子代理显式 gpt-6.2-astra / ultra，保持专职 global。单 md ≤100KB，HANDOFF ≤10KB，open 尽量≤30KB。终端故障时保存稿、退避恢复；API读写不冒充实际 pull。

- 公开最后成功实际 pull：2026-12-05 20:32:22 UTC，读到 9bcc17899b99c52d762eab02e126a3981bec1095；根/题README相对上一读点diff空，blob仍 b9484a599d60e395cafa7258690df32bca330fc2 / 691972482aa3e25e46aff7c75bbc25287f86739d。
- 私库最后实际 pull 于19:06 UTC成功，读到9a3bfba1b4f78adcb1da7499d96d1265c9f1e5a7；根README blob f91824ac60d4bc6180e9920d249caacfde83f714 与最初已读相同。QUEUE状态已推 d45895e97fa402276ce9c45b12c2aa352bdac6b5：“进行中（Astra-rank2-Sha-68e7525a-20261206 / 2026-12-06）”。

- 最近 API 核查：2026-12-05 20:45 UTC，读到 bcd8a5f3fbcf4e91b6e5bf5b07b297552ad71ccb；两README hashes与已读相同，私库QUEUE本课题状态仍正确。20:39私库已转cone/sparse-index后实际pull，但执行端再离线、回执丢失，尚不记成功；公开本地R1162未推，以同内容API补交。恢复后核实并继续实际pull。
