# R11 的两个几何局部基、外部投影与整性输入

审阅 `research-cache/work-horizontal/normalized-family.md` 中跨对象的三个等同。固定一个充分大的原超奇异素数，记 \(q=p^2\)、\(\Phi=\mathbf Q_{p^2}\)。下面的辅助除子可随此素数变化。结论是该素数处整局部单位格上的比较，不能据此更换原全局标记或比较不同素数处的基。

## 有限 Taylor 行与原 Coleman 格

在原曲线 \(E/\mathbf F_q\) 的有理参数 \(t=-x/y\) 中，截断原 strict 参数 \(w(t)\)；用 \(1-w,1-w^m\) 的模 \(t^{m+1}\) 截断，\(m=(p+1)q-1\)。得到的 \(\mathbf F_q\) 有理函数在原点取一。有限域上所有几何点是扭点，超奇异性使其阶素于 \(p\)。取共同阶 \(N\)。良约化赋予 \(E[N]\) 与其特殊纤维几何点之间典范等变的群同构。因此提升后的除子整系数、次数和与椭圆群和仍为零，且不碰原点。椭圆曲线的 \(\operatorname{Pic}^0\simeq E\) 说明它是主除子。其定义线为 Galois 不变，可由在 \(\Phi\) 上的原除子一维截面空间与标量扩张相容下降到 \(\Phi\)。在原点把有理函数归一化为一。在光滑模型中剩下的垂直除子只能是不可约特殊纤维的整倍；其在原点截面的阶为零，故该整倍为零。约化和原特殊纤维函数有相同除子、相同基点值，因而严格相等。

原曲线从 \(\mathbf F_p\) 降下，原超奇异素数有 \(a_p=0\)，故此模型的 \(q\)-Frobenius 等于 \([-p]\)。提升的标记集按同一置换作用。于是 \([-p]_*\operatorname{div}R=\operatorname{div}R\)，函数范数与 \(R\) 的商为常数 \(c\)。约化后，在纯不可分次数 \(q\) 的函数域扩张上，\(\operatorname{Fr}_q^*\operatorname{Nm}g=g^q=\operatorname{Fr}_q^*g\)；归一化给出 \(c\equiv1\pmod p\)。乘 \(1+p\mathcal O\) 中唯一的 \(c^{-1/(q-1)}\) 使函数严格范数固定。Tsuji, *Explicit reciprocity law for Lubin–Tate groups*，Th. 2.1 给真 Coleman 单位，Prop. 2.2 处理变形上的范数固定单位。这里系数基域为 \(\Phi\)，尽管个别标记需无分歧扩域才有理。局部归一化常数不进入对数导数。[Tsuji 讲义](https://swc-math.github.io/dls/DLSTsuji1.pdf#page=5)

#17 R27 (2)–(4) 的两个模 \((p,I)\) 行只需上述 Taylor 喷射；计算先在几何原输入上施 Frobenius，再作外部标量扩张。取外部 \(e_\omega\) 投影、逆 CM 扭后，两个类的剩余行是原登记的基。由原整格自由秩二与 Nakayama，两个类构成真正的 \(\Lambda\)-基。其一的 \(f_0=(d\log R/dz)(0)\) 为单位，由另一个减去其 \(f_0\) 比值倍即可使第二个的 \(f_0\) 在特征零严格为零。

## 在几何输入上使用 Kings–Sprang

取 \(D=E[N]\)，令函数 \(r:D\to\mathbf Z\) 等于该主除子重数，在其余点上为零。\(\sum r=0\)，可取 \(\Gamma=\{1\}\)（Gaussian 单位群的有限指数子群），则该函数为 \(\Gamma\)-不变。其条件不含 \(r(-T)=-r(T)\)。在非零、阶 \(Q\) 素于 \(Np\) 的试验扭点取值，避开 \(D\)，\([Q]^\vee\) 为 étale；所需有限无分歧扩域允许全标记有理。Kings–Sprang, Defs. 2.24, 2.26, 2.28 与 Cor. 3.28 固定此输入并给对应除幂张量的整值。#14 R69 整性补 (3) 已对照其实际归一化与 Hodge 因子 \(h/A_\Lambda\)；它在固定有限例外外为单位。这里 \(N,Q\) 虽随 \(p\) 或试验点而变，但按构造都可逆。取遍这些试验点并取竖直加法纤维的无分歧整数平移，所得在特殊纤维 Zariski 稠密的点上均有整值，因有限平移多项式仅用低阶整读数。光滑模型上的竖直极点将使在稠密开集的约化上出现非整值，故它们在避开标记纤维的所用开集上整。[Kings–Sprang, Annals 2025](https://annals.math.princeton.edu/2025/202-1/p01) [作者稿](https://arxiv.org/pdf/1912.03657)

\(H_0=f_R\) 是精确等同。任选复格提升，\(P=\sum r_T T\in\Lambda_{\mathbf C}\)，Gauss 方格有 \(\eta(\lambda)=c\bar\lambda\)。\(e^{c\bar Pz}\prod_T\sigma(z-T)^{r_T}\) 的符号和 \(z\) 项由次数零消去，剩余倍数是 \(\exp(c(\bar P\lambda-\bar\lambda P))=1\)（Legendre 关系）。它下沉到椭圆曲线，除子是原除子，故与 \(R\) 差常数。取对数导数即得到已完成的 \(H_0\)；没有反称性假设。

## 投影、组合及结论的量词

每个几何原输入先独立使用整性及 Tsuji–Kato smoothing。取 \(u\equiv1\pmod N\)，素于 \(6p\)，且 \(u\not\equiv0,1\pmod p\)。标记由 \([-p]\) 置换，因而整套平移乘积服从所需范数分布，smoothing 因子模 \(p\) 为 \(u^2-u\ne0\)。R8 中 \(\mathcal T_{K,J}\) 的等变性给 \(\mathcal T_{pj+1,j}(\delta^*R)=\delta^{pj+1}\bar\delta^{-j}\mathcal T_{pj+1,j}(R)=\delta\mathcal T_{pj+1,j}(R)\)，因为 \(\delta\in\mu_{p^2-1}\)，\(\bar\delta=\delta^p\)。因此对每个正整数 \(j\)，外部投影保留实际算术读数；在 \(j=0\) 的 \(f_0\) 同理。有限个外部线性组合可在逐个几何输入完成比较后作。此后所用的 \(\Lambda\) 系数按其主特征专化，基变换中的局部常数按外部标量作用。无需赋予已投影或作基变换的类一个全局代数函数。原特殊化函数在无穷多个趋于零的 \(j=p^n\) 上一致，得到同一限制幂级数。它作用在原标记 Robert 类的真实整定位，辅助基只付整性分母。
