# Source58：实际同步与新增文献范围

状态：两条原曲线的两个目标均未完成。本文件记录新的原文核对及所需比较，未将辅助非消失当作原通常Sha结论。

## 实际同步

source57已成功：公开库 e95494f2592ee7ede7a18ef6ce2466f2621389b9，2026-12-09 03:35:39 UTC；私库 2c5e79a1d47bb4cfff924f19d19d14f16d43b0fd，03:38:42 UTC。两库都为真实partial clone及literal pull，clean，三个README规则blob不变。

source58请求草稿准备于04:19:26 UTC；fresh-main读取即遇共享GitHub API配额耗尽，没有分派写入。04:24:25、04:28:22重试仍拒。native于04:28:35重试仍不可用，pwd未执行。请求提交、API fresh-head均不计实际pull。04:30:57 API恢复；请求提交49be8edfed3193043f46ae97f2e452ab4a1a7a77已触发并成功。run48229105808，job148048109079；root于2026-12-09 04:37:04 UTC全文读取成功日志。

source58实际回执：

| 仓库 | 实际pull后提交 | UTC时间 | 工作树/规则 |
|---|---|---|---|
| math-research-public | f174903507723c20b70d6e3f3f9ddef14c7757ec | 2026-12-09 04:32:41 UTC | clean；公根与题面blob均不变 |
| math-research | 0413f1df815776f25878972b0c13a34f3bc21afe | 2026-12-09 04:35:27 UTC | clean；私根blob不变 |

下次actual pull截止05:32:41/05:35:27 UTC；拟在05:10之前发source59请求，以避开共享配额临界。已读三规则blob仍为b9484a599d60e395cafa7258690df32bca330fc2、4efd0d91f756df1546b584bfcb5a0b57dd2a821b、f91824ac60d4bc6180e9920d249caacfde83f714。本次没有规则差异，故不重读旧全文。

## 新的超越性原文

- S. Krisman，[Hexagon 2611.00170v3](https://hexagonmath.org/pdf/2611.00170v3)，§1.1–1.2、§2、§14。复数上的Waldschmidt带period项版本，其Lean endpoint `LSG.W88.theorem41Abelian` 有额外条件 $2N\ge d_1+2d_0+\kappa$，且限定列出的椭圆因子群。论文报告标准三公理检查；本会尚未独立build，故未把新形式化当已验输入。它不是任意p进高度的非退化定理。
- 同作者，[Hexagon 2610.00398v2](https://hexagonmath.org/pdf/2610.00398v2)，Th1.3–1.4、Cor1.5及§5.4。真正p进版本使用 (mathcal L_p=\overline{\mathbb Q}+\overline{\mathbb Q}\log_p\overline{\mathbb Q}^{\times})；2×3矩阵全部项属于此空间且行、列分别在Qbar上线性独立时，可排秩一。代码 [telaviv/p-adic-log-products](https://github.com/telaviv/p-adic-log-products)；论文报告endpoint无新增公理，尚未独立build。
- 同作者，[Hexagon 2611.01239v1](https://hexagonmath.org/pdf/2611.01239v1)，Th1.1、1.2及black-box说明。Th1.1允许相同CM域，但使用复周期比与复指数；Th1.2另要求三CM域互异。具体群与lift比较没有整套形式化。原R160/R162的两个指定cusp泛函尚未化成其输入。
- 经典范围直接参 [Takahashi, Kyushu J. Math. 73 (2019), §4.2](https://www.jstage.jst.go.jp/article/kyushujm/73/1/73_145/_pdf) Th4.7/Cor4.8：普通p进六指数处理代数数的对数矩阵。有限层角色和的非零不提供完整极限指定导数的非零。

本题所缺的具体箭头仍是：用原两cusp周期构成同一矩阵，证明各项属于所需对数空间、所需独立性，以及双原消失迫该矩阵秩不足。三个条件均不能由形式化定理本身替代。R162的四阶Hankel秩与逐列product-character重排秩不同，已有明确计算，不重复作小维数假设。

## 新的跨素数整数行列式

[H. Bachmann, arXiv:2612.09531v1](https://arxiv.org/pdf/2612.09531)全文已读。它分别证明非Wolstenholme素数与base2非Wieferich素数无穷；使用固定有理矩阵、原区间和、辅助素数给非零及精确整分母预算。该文的两个具体序列尚未与本题原Mellin系数比较；不把其结论换成原两个指定序列。

[M. Jaswal, Hexagon 2612.00638v1](https://hexagonmath.org/pdf/2612.00638v1)，§4及§5全读。固定乘法指数族的深Fermat同余使一个近方形整数矩阵的全部最大子式受同一组p整除；实际全秩由Casorati行列式，整性和高度由Matveev多项式证明。本文尚未作为外部未公认黑盒使用。

与已登记1d6e/9c7e/f8和a7 R1逐条对照：原坏p给固定阶的原Mellin整除；jet长度可任大不等于固定代数平移族有任意精度的逐行匹配。旧九块native greedy minor已有真非零、全分母记录及arch界；仍缺在同一子式上足以超过全部有限处成本的原分子估值。新的指数行同余不能从独立Wieferich事件直接假设给本题。任何移植都须把这一步完整证明。

## 高度及广义Kato范围

[Burungale–Disegni, AIF 70 (2020), intro](https://www.numdam.org/item/10.5802/aif.3381.pdf)明确区分高度在非挠点的非零与高秩regulator非退化。即使在同E1的两个二次character块联合考虑，交叉项因伽罗瓦对称性为零；实际点逐个非零不排两个块都秩一。更早还缺通常Sha无限到已知MW高度行列式消失的箭头。

[Castella, Kato–Schoen author PDF](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)，ThB/C及Rem1.3.1已核。原广义Kato类非零仍是实质输入；带Sha有限前件的basis公式不作逆用。Hsu [arXiv:2002.00324](https://arxiv.org/pdf/2002.00324)的adjoint限制条件控制critical广义特征空间，不直接控制两个指定二次扭cusp读数。继续研究同一真实三重积的两种ordinary refinement与原Kummer局部条件。
