# R2006：原模九迹、明确属二扭与固定九次幂类的判别式幂界

日期：2026-12-06。会话：Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$p>37,\ p\equiv1\bmod4$ 为原异常素数，$K=\mathbf Q(\sqrt{-d})$ 为实际模 $p$ Cartan 商域，$d>0$ 无平方因子。假设 $J=j(E)=t^3,\ t\in\mathbf Q$，令 $B=t^2+12t+144,\ K_3=\mathbf Q(\sqrt{-3B})$。本稿的模九有限测试直接施于原点。

* 固定 $K$ 与有限有理素集合 $S_0$。若 $v_qJ<0,\ q\nmid6d,\ q\notin S_0$ 时 $9\mid v_qJ$，则这样的异常 $p$ 只有有限多个。新分母素的数目和大小均任意。
* 固定 $c\in\mathbf Q^\times$。在 $t=c z^3,\ z\in\mathbf Q$ 的全部原点上，有绝对 $A>0$ 及只依赖 $c$ 的 $C_c>0$，使 $p\le C_c(6d)^A$。特别 $J\in\mathbf Q^{\times9}$ 时 $d\gg p^{1/A}$，不要求 $K$ 固定、$j$ 整或两商不同。
* 更精确地，在 $K=K_3$ 且原射影九像不进非裂正规化子时，令 $b_9=\prod_{q\ge5,\,v_qJ<0,\,9\nmid v_qJ}q$，可取绝对、有效常数给 $p^2\ll (6d b_9)^A$。射影九像在非裂正规化子时，对每个固定 $K=K_3$ 给出一条明确的属二曲线；固定 $c$ 时还给一条不随 $K$ 的属七曲线。有限性所用的 Faltings 定理不产生这些曲线全部有理点的有效高度。

## 1. 真实模九矩阵

不同商 $K\ne K_3$ 已有 $p^2<44d$。以下设 $K=K_3$。R1320 §1 的真实模三像为射影 $D_8$，Cartan 商为 $\varepsilon=\chi_K$，模三行列式为 $\chi_{-3}$。在 ${\rm GL}_2(\mathbf Z/9)$ 的真像中取 $u$，其 mod $3$ 射影像生成四阶旋转。$g=u^2$ 的余矩阵非标量且特征多项式不可约：这是 $\mathbf F_9^\times/\mathbf F_3^\times$ 中唯一二阶元。$\mathcal B=(\mathbf Z/9)[g]$ 为未歧二次代数，作用于自由秩一 $\mathcal B$-模，由剩余模的循环向量升起即可。其矩阵中心化子即 $\mathcal B$，$u\in\mathcal B^\times$。写 $R=\mathbf Z/9,\ \sigma$ 为非平凡 $R$-自同构；全部自同态分为 $\mathcal B\oplus\mathcal B\sigma$。这可先在 $\mathbf F_3$ 上用两种线性化的独立性，再用 Nakayama。第二项和 $1,g$ 的矩阵迹配对皆零（半线性映射在非裂二次代数的迹为零）；第一项上的迹配对完美，故第二项恰是其正交补。

若每个 $\varepsilon(h)=-1,\ \det_3(h)=+1$ 的 $h$ 均迹零 mod $9$，则 $h,hg$ 都是这类矩阵，从而 $h\in\mathcal B^\times\sigma$。确有这类 $h$，因为模三两号独立。取一个固定 $h_0$；对每个两号均正的 $v$，$v h_0$ 也在同一半线性陪集，因此 $v\in\mathcal B^\times$。$u$ 的两号为 $(+,-)$，与 $h_0$ 补齐四种陪集。故整射影九像含于非裂正规化子。反之，若全像不在此正规化子，则存在上述 $h$ 且 ${\rm tr}(h)\ne0\bmod9$。非零性及两个号都只依赖射影共轭类。[R1320](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md)

## 2. 同一 Frobenius 的小素数

令 $H=\mathbf Q(\mathbf P E[9])$ 表示射影表示核的固定域。其次数至多 $\lvert{\rm PGL}_2(\mathbf Z/9)\rvert=648$，$K$ 与 $\mathbf Q(\sqrt{-3})$ 均在 $H$。在 $q\ge5,\ q\nmid p d$ 处：
* 潜好时 $J=t^3$ 给 $3\mid v_q\Delta_{\min}$，故驯惯性阶整除4。因 $K$ 未歧，模 $p$ 惯性落在阶 $p+1\equiv2\bmod4$ 的范数一群。有限惯性降模 $p$ 忠实，因此只可能为 $\{\pm1\}$ 的子群；射影九惯性平凡。
* 潜乘时二次扭不改射影，由 Tate 参数的赋值 $-v_qJ$，$9\mid v_qJ$ 即消去其模九幺幂惯性。

原 $p$ 本身潜在超奇，$J$ 在 $p$ 整，其稳定化阶亦整除4。因 $p\equiv1\bmod4$，不能有普通特纤维 $\bar J=1728$；其他 $\bar J$ 的特纤维自同构群阶为二或六，因而当地有好超奇二扭，$a_p=0$。这既证 $H$ 在 $p$ 未歧，亦排 $h$ 为 $p$ 处射影 Frobenius。[R15 §6](R15-ramification-splitting-and-cube-numerator.md)

所以 $H$ 只在 $6db_9$ 的支集歧。固定绝对次数界给
$\lvert\Delta_H\rvert\ll (6db_9)^{C}$：对任一局部完全分歧部分，Eisenstein 导数给不同指数 $d_w\le e_w-1+e_wv_q(e_w)$，乘剩余次数相加。Lagarias–Montgomery–Odlyzko 的无条件最小素理想定理给 $q\ll|\Delta_H|^{C_1}$ 且 ${\rm Frob}_q$ 在 $h$ 的射影共轭类。因 $3$ 于 $H$ 分歧且 $p$ 的射影迹为零，$q\ne3,p$。此 $q$ 的模三行列式为 $+1$，故 $q\equiv1\bmod3$，模三迹则因 $\varepsilon=-1$ 在外陪集为零。潜乘法迹 $\pm(q+1)$ 与此不合。潜好时按 R1312 §3 对同一 Frobenius 提升作全分歧好化，实际 $a_q$ 满足 $p\mid a_q,\ 9\nmid a_q$。于是 $p^2\le4q$，得上界。[LMO, Theorem 1.1](https://doi.org/10.1007/BF01390234)；[R1312 §3](R1312-original-short-Gaussian-norm-place-and-quadratic-two-division-discriminant.md)

## 3. 真九非裂正规化子上的两条曲线

令 $X=X_{\rm ns}^+(9)$，$\pi:X\to X_{\rm ns}^+(3)=\mathbf P^1_t,\ j=t^3$。真有理三标记是模三像所确定的唯一非裂 Cartan（唯一旋转 $C_4$）。因 $j\ne0,1728$ 且 $t$ 为 $j$ 的唯一有理立方根，原标记无歧义。$X$ 亏格零、$\deg\pi=9$，在 $t=0$ 之上有九个简单零，在无穷之上有三个极点、阶各三。[Baran, Proposition 3.3, Corollary 3.4](https://arxiv.org/pdf/0801.4693)

在 $j=1728$，三个三层标记 $t=12,12\zeta_3,12\zeta_3^2$ 的惯性皆由 $i$ 的射影对合给出。三标记中唯一把 $i$ 放在 Cartan 内的标记是 $\mathbf F_3[i]$：非标量 $i$ 的中心化子就是该子代数，Galois 保持它，所以对应唯一有理的 $t=12$。另两处 $i$ 在正规化子外陪集。每一固定模三子代数的九个模九提升组成一个以 $M_2(\mathbf F_3)/\mathbf F_9$ 为平移群的仿射平面：所有提升共轭，用主同余矩阵 $1+3A$ 运输，不动核恰是 $\mathbf F_9$（半线性分支不能约化成恒等）。在 ${\rm End}(\mathbf F_9)=\mathbf F_9\oplus\mathbf F_9\sigma$ 的商上，任何外陪集 $i=b\sigma$ 的共轭为 $x\sigma\mapsto (b/\bar b)\bar x\sigma$。这是一个特征值 $+1,-1$ 各一次的反射。相应仿射对合在奇特征总有定点（取任一点与其像中点），因此恰三个固定点；每个外标记在 $X$ 上有三处简单原像，其余三处的分歧指数二。

固定 $K=\mathbf Q(\sqrt{-d})=K_3$ 时，向 $X$ 添

$$

                       v^2=3B(t)/d

$$

给出真原点的有理提升。在 $t=12\zeta_3,12\zeta_3^2$ 各三处简单原像发生二歧，二重原像和 $B(t)$ 的偶阶极点无歧。因此正规化是几何连通属二曲线，正好六个分支点；依 Faltings，对该固定 $d$ 只有有限有理 $J$。这不要求模四非满，也不从属二曲线猜想秩。

固定 $t=c z^3$ 时改向 $X$ 添 $z^3=t/c$。九个简单零皆全分歧，三个三阶极点不分歧，无其他分歧。因此其几何连通正规化属七，只依 $c$，并给有限有理 $J$，不依赖 $K$。每个所得的非 CM $J$ 有开像，且所有同 $J$ 有理二扭的射影像相同，故这些有限 $J$ 只容许有限 $p$。与 §2 的小素界合并：若只固定 $K,S_0$，$b_9$ 支于 $6d\prod_{q\in S_0}q$。若固定 $c$，则 $b_9$ 的每一素因子均整除 $c$ 的既约分子或分母。因此得两项所述。

R63 已对类数大于一的任一固定原商域界 $p$，而其变化判别式结论为次幂尺度；这里在固定九次幂类时得到变化 $d$ 的正幂下界。R1948 的固定属五纤积用模四非满；本稿的纤积用确定的原模三商号，模四满像亦适用。R1297 的分母指数定理和 R1331 的四个类数一剩余真立方类使用固定二挠符号，不能把该符号域自动当作本稿原模 $p$ 商域。一般有理 $t$ 且分母的三次余指数出现任意新大素数时尚无这一统一幂界。

## 4. 明确的属二模型与精确证书

用Baran Theorem 1.1的参数$y$，置
$$
\begin{aligned}
G&=y^3-3y+1,\\
P&=(y^3+3y^2-6y+4)(y^3+3y^2+3y+4)(5y^3-3y^2-3y+2),\\
S&=y^6+3y^5+9y^4-4y^3-6y^2+4,\\
R&=7y^6+12y^5-36y^4-10y^3+84y^2-72y+19,\\
Q&=y^4+y^3-3y^2+4y-2.
\end{aligned}
$$
真实三标记$t=-3P/G^3$满足两条完整整多项式恒等式
$$
 P^2-4PG^3+16G^6=3S^2R,\qquad P+4G^3=9(y+1)Q^2.
$$
所以§3的二次覆盖在稠密开集以$w=vG^3/(9S)$给出明确模型
$$
                         \boxed{d\,w^2=R(y).}
$$
六个奇分支点已由真正模九提升证明互异；取光滑射影补全，即得到所述属二扭。有限坐标的遗漏点由正规化补回，没有在有限性论证中删除。固定$t=c z^3$的另一条曲线可写为
$$
                         Z^3=-3P(y)/c,\qquad Z=zG(y),
$$
其光滑射影补全属七。第二条恒等式另给$t-12=-27(y+1)Q^2/G^3$，供继续消费R2004原分母平方条件；这里只记录准确原式，不从它直接推新有限性。

[完整JavaScript证书](../scripts/r2006_exact_polynomial_identity.mjs)只作整系数加、乘、幂及逐项相等检验，不用浮点、外部代数库或原素数搜索。2026-12-06 23:08、23:11（UTC+8）实际求得并验证；23:29运行时恢复后以保留的精确系数再次得到verified=true。首条恒等式两侧升幂系数为
```
912,-3456,1296,8064,-756,-25272,13356,28620,-11259,
-36354,20115,14904,-6327,-5130,-243,1260,675,162,21
```

## 5. 出处、原量词与继续范围

原稿84cf7f86851faa685b0d58d8675809077c27d749。root直接读Baran Proposition 3.3、Corollary 3.4、(4.1)、Theorem 1.1的准确三标记及分歧；直接读LMO Theorem 1.1原印272页的无条件、有效、指定共轭类条款。矩阵正交补、平方/立方覆盖分支及同一Frobenius的全部步骤见正文；kummer也独立核了原稿。

文献为Burcu Baran, *A Modular Curve of Level 9 and the Class Number One Problem*, 2009版本，[作者原稿](https://arxiv.org/pdf/0801.4693)；J. C. Lagarias, H. L. Montgomery, A. M. Odlyzko, *A Bound for the Least Prime Ideal in the Chebotarev Density Theorem*, Inventiones Mathematicae 54 (1979), 271–296, Theorem 1.1，[原刊扫描](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/46605/222_2005_Article_BF01390234.pdf?sequence=1)。Faltings曲线有限性和Serre固定非CM曲线开像只用于明确固定的曲线。

不假设GRH或任何未证猜想。固定$c$部分的常数可能非有效，因为纳入属七曲线的有限点集；非正规化子分支的小素数界则有效。一般有理$t$的分母缺口$b_9$仍可包含任意新大素数，变化原$d$也尚无绝对上界；没有把这些量词改称固定输入而删除。
