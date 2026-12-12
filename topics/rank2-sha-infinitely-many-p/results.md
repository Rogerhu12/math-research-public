# 结论与未闭门记录

[截至 R2237 的完整索引](results-through-r2237-20261212.md) 保存全部先前条目和更早归档链。主目标尚未完成。

## 新增结论（Astra-rank2-Sha-405cb21f-20261207）

- **R2407（Two independent optimal auxiliaries lift every original residual Selmer class as an actual first difference）**。合成域 $I^2$ 湮灭的残余 Selmer 模去原群后为 $\ker(\sum D_i:S^b\to S^*)$。两最优方向上任意原类 $x$ 都能同时实现 $\tau_1 y=x,\ \tau_2y=-D_2^{-1}D_1x$，另给各有限高度及离散极限的全体一阶差分张量。[完整证明](results/R2407-two-independent-optimal-auxiliaries-lift-every-original-residual-selmer-class-as-an-actual-first-difference.md)。

- **R2406（The height cost of complete splitting at every study prime for one point on a mixed Selmer covering）**。混合通常 lift 的同一 $S_d$ 点域可在全部 $p\mid n$ 全分裂。令 $W=\sum \log p/(\#E(\mathbf F_p)(1-1/p))$，$H=\hat h(Q)/\deg\pi$，则最小 $H$ 在 $W/2$ 与 $W$ 间，误差 $O((t+1)\log d/d)$。所造原域另有 $\log\mathrm{rd}(D)\le dH+O((t+1)\log d)$。[完整证明](results/R2406-the-height-cost-of-complete-splitting-at-every-study-prime-for-one-point-on-a-mixed-selmer-covering.md)。

- **R2405（The joint prime distribution of the actual minimal toric orders on one auxiliary conductor）**。任取有限批符合密度一假设的原素数 $r$，在同一正则辅助素数 $t$ 满足每个 $r^2\mid t-1$ 的条件下，实际环类周期达到最小赋值 $s_r$ 的事件彼此独立，概率各为 $\prod_{i\le s_r/2}(1-r^{1-2i})$。可再固定任意相容线性 CM、同余及旧处分裂数据。每个 $r$ 的单素实际最低赋值有相对密度至少 $1-r/(r^2-1)$。[完整证明](results/R2405-the-joint-prime-distribution-of-the-actual-minimal-toric-orders-on-one-auxiliary-conductor.md)。

- **R2404（The minimum common point field of all permanent CM paths and an exact horizontal root-discriminant ratio）**。同一 $p$ 全部永久最小判别式节点的最小非正规公域次数为 $p^{m(1+s_p)}$。固定基变换后混合所有大分裂 $p\le X$，永久公域与旧公域根判别式比的对数为 $\tfrac12\sum\frac{p-2}{p-1}(p^{-1}-p^{-1-s_p})\log p$，任一无界子序列比为 $o(X^{1/4})$ 即足够。[完整证明](results/R2404-the-minimum-common-point-field-of-all-permanent-cm-paths-and-an-exact-horizontal-root-discriminant-ratio.md)。

- **R2403（Every finite-height elliptic Selmer obstruction is the orthogonal of an actual finite tame difference image）**。$(\tau S_m[r^n])^\perp=S_m[r^m]\cap r^n S_m$，$n\ge m$ 时对应原群 $r^{n-m}$ 可提升部分。$B_m(\tau y,\mathrm{res}\,z)=\operatorname{CT}_E(\mathrm{cor}\, y,z)$，深度一用 $D_u$ 的逆读通常 Cassels 障碍矩阵的像。[完整证明](results/R2403-every-finite-height-elliptic-selmer-obstruction-is-the-orthogonal-of-an-actual-finite-tame-difference-image.md)。

- **R2402（The optimal simultaneous unramified local degree of one small point representing classes at many study primes）**。同一实际小点表示混合 $n$ 全部通常 lift，所有研究处的正规闭包同时无分歧。对窄区间中 $t$ 个不同素数之积及 $d=n^j$，每个研究处的正规剩余次数同时达 $jt$，多地差异下界迫使此值最优，保留全对称群、高度及判别式界。[完整证明](results/R2402-the-optimal-simultaneous-unramified-local-degree-of-one-small-point-representing-classes-at-many-study-primes.md)。

- **R2401（The genuine initial toric polynomial is the Selmer obstruction determinant on all deep split supports）**。密度一原素数，正则支撑中所有辅助满足 $r^2\mid t-1$ 时，实际归一环类元的 $s$ 次初形恰为通常 Selmer 一阶交替障碍矩阵的行列式乘同一非零常数，$s=\dim\operatorname{Sel}_r(E/\mathbf Q)$。任意正则支撑上均有一次 Pfaffian 因子。非零方向的精确比例和初形的全部平移不变量由此确定。[完整证明](results/R2401-the-genuine-initial-toric-polynomial-is-the-selmer-obstruction-determinant-on-all-deep-split-supports.md)。

- **R2400（Minimum-discriminant CM fields attain the sharp universal splitting distance and the usual corank is its Hausdorff dimension doubled）**。最小判别式域共祖 $b$、深 $m$ 的分解型差异密度 $2p^{1-2b}(1-p^{-3(m-b)})/(p^3-1)$。同父值 $2/p^{2m}$ 达到同次数域的严格普适最小值。永久路径的分解差异超距空间的 Hausdorff 维数恰为原通常余秩的一半。[完整证明](results/R2400-minimum-discriminant-cm-fields-attain-the-sharp-universal-splitting-distance-and-the-usual-corank-is-its-hausdorff-dimension-doubled.md)。

- **R2399（What the cyclic subfields see inside the composite of independent optimal tame extensions）**。全部非零线均最优的 $b$ 维合成域，原曲线离散 Selmer 相对长度恰为 $s(r^b-1)/(r-1)-bc$，循环子域像为 $\operatorname{span}(\ell\otimes U^{\perp D_\ell})$。$k=s/2$ 维有限域迹铅笔可达可见维数 $ks-c$（$s>c$）或零（$s=c$）。[完整证明](results/R2399-what-the-cyclic-subfields-see-inside-the-composite-of-independent-optimal-tame-extensions.md)。

- **R2398（Sharp cubic inertia at five for small point fields on the actual Selmer coverings）**。覆盖点度 $d$ 的三类小点域均须 $v_5\mathrm{Disc}\ge2d/3-O(\sqrt{d\log d})$。在原底强制 $(1)(3)^{(d-1)/3}$ 并保持小高度、满 $S_d$，可达 $2(d-1)/3$，联合线性无交列表的惯性仍恰三阶。[完整证明](results/R2398-sharp-cubic-inertia-at-five-for-small-point-fields-on-the-actual-selmer-coverings.md)。

- **R2397（Sharp Pfaffian rigidity for functions supported on the singular alternating locus）**。在 $\mathbf F_r$ 的 $2k$ 阶交替矩阵上，支撑于奇异集的非零函数最低约化总次数恰为 $k(r-1)$，临界次只有奇异集示性函数的倍数，允许额外自由变量。由此当 $2k<r$ 时，每个与 Pfaffian 非零集相同的 $2k$ 次齐次式必为行列式的固定倍数。[完整证明](results/R2397-sharp-pfaffian-rigidity-for-functions-supported-on-the-singular-alternating-locus.md)。

- **R2396（An unconditional Linnik bound at the optimal support and an exact minimum abelian base for the strict CM tests）**。最少检测素数及最小点数成本下，无条件有 $\log\ell_j\ll_E n_j\sum_p(a_{jp}m_p+2)\log p$。$n_j=\prod(p-1)^{a_{jp}}$ 是目标 Frobenius 类相交的交换子群最低指数，未知严格类只加未分歧字符。[完整证明](results/R2396-an-unconditional-linnik-bound-at-the-optimal-support-and-an-exact-minimum-abelian-base-for-the-strict-cm-tests.md)。

- **R2395（The orthogonal of the discrete tame image is the original divisible Selmer subgroup at every optimal depth）**。完整循环范数核给 $S_m[r^m]$ 完美交替配对，$(\tau S_m)^\perp$ 恰为原可除 Selmer 的 $r^m$ 截断。深度一配对与 $D_u$ 成比例。一非零旧点落在实际像的最优素条件频率为 $(r^{s-c}-1)/(r^{s-1}-1)$，精确读出原余秩。[完整证明](results/R2395-the-orthogonal-of-the-discrete-tame-image-is-the-original-divisible-selmer-subgroup-at-every-optimal-depth.md)。

- **R2394（Squarefree relative discriminants for small symmetric fields splitting the actual isogeny class）**。固定处处良底域上，单同源 $d=n$ 或全 $[n]$ 取 $d=n^2$，每个通常升均有满 $S_d$ 点域实现 Kummer，点高与对数根判别式之和 $O(\log d)$，相对判别式无平方因子且与 $2n$ 互素。交错正规闭包在变动二次域上处处未分歧。[完整证明](results/R2394-squarefree-relative-discriminants-for-small-symmetric-fields-splitting-the-actual-isogeny-class.md)。

- **R2393（A converse to the first obstruction test and simultaneous central nonvanishing at all liftable tame orders）**。对密度一研究素数，任意正则导子上可升至 $r^2$ 阶的方向，第一提升障碍可逆当且仅当真实周期赋值为 $s=\dim\operatorname{Sel}_r(E/\mathbf Q)$。此时其全部任意深度正则提升的各单值同时非零，所有周期赋值均为 $s$。每个给定深度有正密度单素导子同时通过，并可指定任意可逆交替矩阵至标量。[完整证明](results/R2393-a-converse-to-the-first-obstruction-test-and-simultaneous-central-nonvanishing-at-all-liftable-tame-orders.md)。

- **R2392（Exact rational prime support and reduction-order cost for detecting every strict CM class）**。检测各深度单侧严格群的最少有理素数为 $\max\lceil d_p/2\rceil$，约化点数乘积各 $p$ 赋值同时最小为 $m_p d_p$，$d_p=1+s_p+h_p$。单侧线性域的 Minkowski 界内的全裂地方已足够。[完整证明](results/R2392-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md)。

- **R2391（A rank-zero converse produces single-prime toric periods of exact Selmer order without a prior successful direction）**。对所有充分大 $r$ 及任意正则原始方向，$D$ 可逆当且仅当真周期赋值为 $s_r$。用 Burungale–Tian 秩零逆定理，无需先验非零。正密度单素导子取到最小值。$s_r<r-1$ 时任意正则支撑均有 $H=c_r\det D$。[完整证明](results/R2391-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md)。

- **R2390（Full symmetric point fields of prescribed degree and polynomial root discriminant for every usual Selmer lift）**。固定原 $\mathbf Q/K$ 上每个通常升或单同源类均有全 $S_d$ 非挠点代表，恰度 $d=n$ 或 $n^2$，$\log\mathrm{rd}(D)\le(5/2)\log d+O_E(1)$。多标记可共取线性无交正规闭包。继续取全除点后中心与两份通常类群对偶。[完整证明](results/R2390-full-symmetric-point-fields-of-prescribed-degree-and-polynomial-root-discriminant-for-every-usual-selmer-lift.md)。

- **R2389（The minimum degree of the genuine joint toric period equals the full original Selmer dimension）**。密度一研究素数处，全部正则辅助的真环类元最小增广次数 $\kappa$ 恰等于固定原曲线的通常 Selmer 维数 $s_r$。对任一短辅助加至多 $s_r/2$ 个正则分裂素，在保留原周期非零的同时使整个一阶提升障碍可逆。所得顶层点和通常 Selmer 均无残余新增，整个有限范数核主群恰为原 Selmer 群。[完整证明](results/R2389-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md)。

- **R2388（Smallest simply connected centers realizing the original CM strict groups by congruence points）**。原 CM 槽进入单连通半单中心的最小维数为各 $\varphi(p^b)(p^{2b}-1)/2$ 之和。原严格群是算术同余点群的商，容许任意加深同余。最小环面的自同源以原槽为整个主核，严格类由有理点实现并给环面类群真下界。[完整证明](results/R2388-smallest-simply-connected-centers-realizing-the-original-cm-strict-groups-by-congruence-points.md)。

- **R2387（A countably atomic genuine toric measure on a quotient of unbounded exponent with arbitrarily precise integral Selmer tails）**。$s_r<r-1$ 时构造无界指数辅助商，归一化真周期测度在有限支撑坐标子群上可数原子，系数 $r$ 进趋零。任给递增精度 $P_n,m_n$ 实现全群环逐次同余模 $r^{P_n}$，第 $N$ 项起的尾塔到精度 $m_N$ 为整 Selmer 诱导。[完整证明](results/R2387-a-countably-atomic-genuine-toric-measure-on-a-quotient-of-unbounded-exponent-with-arbitrarily-precise-integral-selmer-tails.md)。

- **R2386（Small point representatives over the original ground field from the Arakelov slopes of the actual Selmer coverings）**。每个通常 $n$-Selmer 升由自身域上的实际非挠点代表全 $[n]$-Kummer，域度至多 $n^2$，高度 $O_E(\log n)$。原类恰阶 $n$ 时可取度 $n$、高度 $O_E(n\log n)$。单 CM 同源在 $K$ 上可取度至多 $n$ 与对数高度。加权 Minkowski 给虚根高度 $n\log(\mathrm{rd}\,L)/2+O(n)$。[完整证明](results/R2386-small-point-representatives-over-the-original-ground-field-from-the-arakelov-slopes-of-the-actual-selmer-coverings.md)。

- **R2385（Exact division of the full usual primary Selmer group across every successful tame step）**。成功循环层上通常 $r^\infty$ Selmer 与整个 $r$ 主 Sha 的限制均单射，像恰为上层的 $r$ 倍，核限制满射。上层有限商将下层每个非零初等因子长度加一，再补一阶因子，总数恰为 $d-c$，$c$ 为下层 Selmer 余秩。密度一原素数处可从任一短辅助域的约化有限商的 $r$ 秩精确读原余秩。[完整证明](results/R2385-exact-division-of-the-full-usual-primary-selmer-group-across-every-successful-tame-step.md)。

- **R2384（The exact dimension of a torus carrying original CM torsion at many primes and arbitrary depths）**。同倍区间多素数、多独立不同深度的原 CM 扭点整子商所需环面最小维数，$K$ 上单侧恰 $D=\sum_p\varphi(p-1)\sum_i p^{b_{pi}-1}$，$\mathbf Q$ 上全曲线恰 $2D$。覆盖任意非交换有限像，并有逐野惯性区间的 Artin 导子下界。[完整证明](results/R2384-the-exact-dimension-of-a-torus-carrying-original-cm-torsion-at-many-primes-and-arbitrary-depths.md)。

- **R2383（Ring class Selmer lifts and a fixed nonzero toric slice at arbitrarily large cyclic character orders）**。任给 $h,m$，可取无限独立的 $r^h$ 阶方向，所有混合 $av+w$ 的真周期 $r$ 赋值恰为 $\kappa/(r-1)$。各子域上 $\operatorname{Sel}_{r^j}$（$j\le m$）及固定范数核主部均为群环诱导。纯方向有随原 Selmer 长度增长的整除。[完整证明](results/R2383-ring-class-selmer-lifts-and-a-fixed-nonzero-toric-slice-at-arbitrarily-large-cyclic-character-orders.md)。

- **R2382（Everywhere unramified alternating extensions carrying the small points and local splitting over the fixed old-division field）**。小除点联合正规闭包在有限二次符号底上处处未分歧，群恰 $Z^*\times\prod A_{n_i}$，指定有限处全分裂。正余秩时用严格提升在有限 $K$-阿贝尔底上得到至少 $r_p$ 个 $p^m$ 阶中心因子。[完整证明](results/R2382-everywhere-unramified-alternating-extensions-carrying-the-small-points-and-local-splitting-over-the-fixed-old-division-field.md)。

- **R2381（One finite primary group calculates the entire Selmer filtration of a dihedral tame extension）**。R2377 的每个成功顶层 $L_m$ 都有 $\operatorname{Sel}_r(E/L_m)\simeq\Sha(B/\mathbf Q)[r^\infty]$，维数恰 $d$。一个有理自伴算子有成双的 Jordan 块，全部下层 $L_j$ 的通常 Selmer 群同时为其 $r^j$ 次幂的核。原维数恰为块数。特别地 R2359 在密度一研究素数给出许多已知维数 $w$ 的真顶层 Selmer 群。[完整证明](results/R2381-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md)。

- **R2380（One mixed ray unit and one mixed class group for all study primes, with a sharp obstruction to linear transfer）**。单一全导子 Robert 单位范数的新增 Euler 因子全可逆。混合二次域对至少半数对数权的 $p$ 整个通常 $p$ 类群为零。整 Artin 表示承载所有原 $\psi_p$ 的最低秩为 $\sum\varphi(p-1)$。[完整证明](results/R2380-one-mixed-ray-unit-and-one-mixed-class-group-for-all-study-primes-with-a-sharp-obstruction-to-linear-transfer.md)。

- **R2379（Arbitrarily deep integral vanishing on an infinite angular subspace alongside a fixed nonzero toric slice）**。任给 $m$ 的整提升塔上，每条纯角线真周期满足 $d(w)\ge(r-1)\log_r|\operatorname{Sel}_{r^m}(E/\mathbf Q)|+\operatorname{rank}E(\mathbf Q)$，相邻 $av+w$ 仍恰 $\kappa$。由整联合投影逐项赋值公式给全部真矩与整数余类的整除。[完整证明](results/R2379-arbitrarily-deep-integral-vanishing-on-an-infinite-angular-subspace-alongside-a-fixed-nonzero-toric-slice.md)。

- **R2378（The two ordinary branch radii and an everywhere unramified extension generated by small divided points）**。精确阶 $n$ 标记 Weil 函数的几何群恰 $S_n$，两简分歧值在对侧 $p$ 的赋值为 $\pm n v_p(n)$。有限旧底上小纤维点域 $D$ 的实际除点扩张处处未分歧且在所有指定好处完全分裂，群与原通常类生成子群对偶。[完整证明](results/R2378-the-two-ordinary-branch-radii-and-an-everywhere-unramified-extension-generated-by-small-divided-points.md)。

- **R2377（Uniform primitive nonvanishing above arbitrary regular tame layers and their exact primary orders）**。对密度一的 $r$ 各取一枚 R2359 辅助 $q$ 和阶 $w<r-1$。任意互素正则平方自由导子的 $r^m$ 阶环类角色 $\psi$，乘 $q$ 上 $r$ 阶角色的非零次幂后，至多 $w$ 个指数例外。其余所有原始共轭的两个单值皆非零，顶层范数核的整个通常 Sha 有限，$r$ 主部初等，维数同为偶数 $d\le r^{m-1}w$，不要求下层非零。[完整证明](results/R2377-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md)。

- **R2376（A uniform half-length bound for every rational character block in the ordinary CM division class group）**。充分大分裂 $p$、每个 $d\mid p-1,d>1$，恰 $d$ 阶全部角色的通常类群总 $p$ 长度至多 $\varphi(d)[1/2+(\log(\varphi(d)/d)+O(\log\log p))/\log p]$。渐近至少半数分量全零，尚须压到指定分量。[完整证明](results/R2376-a-uniform-half-length-bound-for-every-rational-character-block-in-the-ordinary-cm-division-class-group.md)。

- **R2375（Integral corestriction lifts of the full elliptic Selmer group to every prescribed finite precision in a ring class tower）**。任给精度 $m$，可选无限初等环类塔使全体 $a\le m$ 的通常 $\operatorname{Sel}_{r^a}$ 在各层为底层整系数诱导，保留全部有限因子、反射有理部分和固定范数核精确长度。群环过滤及有限平移差分给齐次选取。[完整证明](results/R2375-integral-corestriction-lifts-of-the-full-elliptic-selmer-group-to-every-prescribed-finite-precision-in-a-ring-class-tower.md)。

- **R2374（The center and the degree of the normal closure of small divided points recover the subgroup of usual classes）**。固定底域 $F_0=K^{ab}$ 添加全部旧点的全部除点。实际独立小纤维点再取除点的合成域相对次数恰为 $(\prod n_i)|\langle z_i\rangle|$，正规闭包的中心与所选通常类子群对偶。全层次数除去纤维次数读出整个 $\Sha[p^m]$ 的阶。[完整证明](results/R2374-the-center-and-the-degree-of-the-normal-closure-of-small-divided-points-recover-the-subgroup-of-usual-classes.md)。

- **R2373（Critical Hankel rigidity and a boundary energy obstruction for the compatible rotation equation）**。代数坐标有固定公分母的源若满足 $\sum_{j\le m}j|[z^{6j}]A|^2=o(m)$，则 $A/U$ 有理。相容旋转方程仍可令各源分别仅一个代数系数有分母，且除有限源外首项整。将有限回缩推广至亚纯截面，证明这些解的总加权边界能量不为 $o(m)$，尤其不可能在单位圆上总平方可和。[完整证明](results/R2373-critical-hankel-rigidity-and-a-boundary-energy-obstruction-for-the-compatible-rotation-equation.md)。

- **R2372（The minimum-discriminant affine CM field tree has exactly $p$ to the usual corank infinitely prolongable children）**。固定单侧线性商的满仿射域有精确判别式下界。所有取等者组成域树，旧点父节点的无穷续枝数为 $p^s$，$s$ 为原通常余秩。某一有限深度可续子枝数低于 $p^2$ 即证明主部有限。[完整证明](results/R2372-the-minimum-discriminant-affine-cm-field-tree-has-exactly-p-to-the-usual-corank-infinitely-prolongable-children.md)。

- **R2371（Free primary Tate–Shafarevich modules and simultaneous corestriction of the original Selmer group in a selected ring class tower）**。以截断指数和齐次 $H^2$ 障碍选取真无限初等塔。范数核的整个主群及原曲线通常 $\operatorname{Sel}_r$ 分别为底层模张量正则群环，控制所有子域核限制和 $\pi$ 初等因子。反射域 $F^+$ 上两维数为 $\kappa[F^+:\mathbf Q]$ 和 $s_r[F^+:\mathbf Q]$。[完整证明](results/R2371-free-primary-tate-shafarevich-modules-and-simultaneous-corestriction-of-the-original-selmer-group-in-a-selected-ring-class-tower.md)。

- **R2370（Small Weil fibers for every usual class and the minimum degree needed to put several of their points in a solvable extension）**。每个有限通常 Selmer 类有真实小高度 Weil 纤维，点域消去对侧分量。经单位根幂移动可在 $K^{ab}$ 上实现含独立 $\prod A_{n_i}$ 的分解域。使每纤维有点落入最大可解扩张的底域度至少 $\prod n_i$，在标量底上取等。[完整证明](results/R2370-small-weil-fibers-for-every-usual-class-and-the-minimum-degree-needed-to-put-several-of-their-points-in-a-solvable-extension.md)。

- **R2369（One compatible unit disk solution of all two-type rotation equations and the exact cost at every prefix）**。选定每个分裂素的同一取向，单位方向要求一次整差分像，收缩方向要求二次，另一嵌入只要求整系数。对两型同时在单位圆盘有一组逐阶相容、紧子盘绝对收敛的旋转差分解，当且仅当所保留的通常主部全部无限。任一前缀最小倍数恰为惯性阶乘与普通二次逆公分母之积，闭单位盘额外复代价为 $\exp(o(N))$。[完整证明](results/R2369-one-compatible-unit-disk-solution-of-all-two-type-rotation-equations-and-the-exact-cost-at-every-prefix.md)。

- **R2368（One small-height division point marks every study prime and the affine fields have an exact common discriminant）**。全体 $p\mid N$ 一起只需一枚高度 $O(p_{\min}^{-1/2})$ 的真除点作标记。仿射域给处处未分歧的循环 $N$ 次覆盖及相同判别式，$E_{225}$ 同倍区间在全部相关分歧处有同局部代数。若所有原余秩均至少二，同一判别式的域数大于 $N^2$。[完整证明](results/R2368-one-small-height-division-point-marks-every-study-prime-and-the-affine-fields-have-an-exact-common-discriminant.md)。

- **R2367（An infinite elementary ring class tower with one fixed rank-zero norm kernel, exact primary lengths and cohomologically trivial descent）**。对密度一 $r$，以真联合初形最小次数 $\kappa$ 选一固定循环范数核 $A/K$ 和无限初等反圆分塔。每层 $D$ 上点群及整个通常 Sha 有限且 $v_r\#\Sha(A/D)=2\kappa[D:K]$。限制得所有子群不变量，核限制满射，主群上同调平凡。[完整证明](results/R2367-an-infinite-elementary-ring-class-tower-with-one-fixed-rank-zero-norm-kernel-exact-primary-lengths-and-cohomologically-trivial-descent.md)。

- **R2366（Small arithmetic representatives for every virtual radical and a quadratic height cost for replacing them by points）**。混合单侧标量域每个 $N$ 次虚单位类有高度 $\ll N\sqrt d\log(2N)$ 的实整代表。归一 Weil 函数在所有扭点给一致高度误差，非零原类的阿贝尔点代表与小算术代表相差的 $N$ 次幂因子高度至少 $\beta(1-1/e)N^2/2-O(\sqrt d\log N)$。[完整证明](results/R2366-small-arithmetic-representatives-for-every-virtual-radical-and-a-quadratic-height-cost-for-replacing-them-by-points.md)。

- **R2365（The exact complex cost of solving the two-type integral rotation equation below the leading coefficient radius）**。在 $R\le\exp(-\sum_{p\notin S,\ {\rm split}}\log p/(p-1)^2)$ 的复圆盘，以多项式大小的旋转、至多对数幂个未知整射流解真截面的旋转方程。最小整倍数恰是两型主分母，最小复范数的对数除以 $N$ 极限精确等于通过素数的正权和。逐阶同时满足所有局部格，且在严格内盘只有对数幂损失。[完整证明](results/R2365-the-exact-complex-cost-of-solving-the-two-type-integral-rotation-equation-below-the-leading-coefficient-radius.md)。

- **R2364（A controlled local period at the study prime removes one moving point mark and the entire ray modulus）**。容许在研究素数处有可控补偿周期，移动旧点标记由 $r$ 个降至 $r-1$ 个，成功密度为 $p^{-e(s+1)+\min(e,(a-u)_+)}$。普通标量理想类最终主化等价于可造只坏两处的真扭子且补偿周期有统一上界。[完整证明](results/R2364-a-controlled-local-period-at-the-study-prime-removes-one-moving-point-mark-and-the-entire-ray-modulus.md)。

- **R2363（The coherent quadratic toric form on all regular split auxiliaries and its exact two-prime test for the original Selmer group）**。所有充分大 $r$，任意正则分裂辅助的实际多元环类元模 $r$ 属于 $I^{\min(\dim\mathrm{Sel}_r,r-1)}$。实际分布关系给协调二次型，任意二次非零都能压至至多两素并推出原 $r$ 主部为零，不预设混合中心非零。[完整证明](results/R2363-the-coherent-quadratic-toric-form-on-all-regular-split-auxiliaries-and-its-exact-two-prime-test-for-the-original-selmer-group.md)。

- **R2362（Ordinary capitulation in all abelian overfields and the mixed unit heights of one fixed point at arbitrarily many primes）**。绝对 $K$-阿贝尔超域的 $p$-Sylow 为 $P$ 时，真根群普通主化核长至多 $c(P)-m$，$c$ 计循环子群。共同整单位对数若至多混合 $d$ 个辅助素数，则 $h(v)\gg_K N\sqrt{\sum(1-1/e_p)^2}/d^2$。一条有理点可同时有任意多个 $e_p\ge p$。[完整证明](results/R2362-ordinary-capitulation-in-all-abelian-overfields-and-the-mixed-unit-heights-of-one-fixed-point-at-arbitrarily-many-primes.md)。

- **R2361（Subexponential last minima for the relations on a fixed square of CM rotations）**。两枚不同分裂素的 CM 旋转 $g,h$，任给 $\epsilon>0$ 可取固定方阵 $0\le i,j\le D$，使全部大权 $n$ 的行 $1-g^{in}h^{jn}$ 零关系由长度至多 $e^{\epsilon n}$ 的 Eisenstein 整向量张成。用短方程的有限零概形、各重数的外积高度与移动公因子定理控制最后一个逐次极小。[完整证明](results/R2361-subexponential-last-minima-for-the-relations-on-a-fixed-square-of-cm-rotations.md)。

- **R2360（One rational place simultaneously tests distinct study primes and fixed CM twists without a degree loss）**。真单处标记在各研究素数和固定 CM 扭间独立。非空相位上可非正规辅助域若保证乘积有局部周期 $N$ 的扭子，$p>d$ 时必含每个 $p$ 的某一固定曲线稳定求值域，次数至少 $\prod p^{e\min_i s_{i,p}}$，无 $d^{\omega(N)}$ 损耗。无穷多互素 $N$ 上严格低于 $N^2$ 即足够。[完整证明](results/R2360-one-rational-place-simultaneously-tests-distinct-study-primes-and-fixed-cm-twists-without-a-degree-loss.md)。

- **R2359（The actual toric augmentation order gives the cardinality of the entire auxiliary primary group）**。密度一 $r$ 的众多辅助 $p$ 上，定四元函数下推 $A$ 给 $w=\mathrm{ord}_{X=1}(A\bmod r)=v_r\#\Sha(B/\mathbf Q)$。整个辅助 $r$ 主部为维 $w$ 的初等群。$\dim\mathrm{Sel}_r\le w\le r-2-(1-o(1))\sqrt r$。实际二阶二项式和非零即原通常 $r$ 主部为零。[完整证明](results/R2359-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md)。

- **R2358（The full original prime Selmer group as the polarization kernel on a finite usual Tate–Shafarevich group at density-one primes）**。密度一的原研究素数 $r$ 有众多普通辅助 $p$，反射域范数核 $B$ 解析秩零且整个通常 Sha 有限。原 $\mathrm{Sel}_r(E_{225}/\mathbf Q)$ 恰为 $\Sha(B)\to\Sha(B^\vee)$ 自然极化的核。若核仅 $r^2$ 即原通常 $r$ 主部为零。另得全普通反圆分野塔点群等式。[完整证明](results/R2358-the-full-original-prime-selmer-group-as-the-polarization-kernel-on-a-finite-usual-tate-shafarevich-group-at-density-one-primes.md)。

- **R2357（Polynomial rotations with exact native gcd and pairwise disjoint quadratic exterior denominators）**。用 $O(\log N\log\log N)$ 个多项式大小的旋转，所有前缀同时保留第一格两型精确公分母、普通二次逆与惯性一次逆。各方向在 $N^8$ 以上的分母两两互素，且几乎达到全部圆分因子的总高度 $\sim B N^2\log N/(2\pi^2)$。显示单个巨大分母可完全落在互不相交的外素数上。[完整证明](results/R2357-polynomial-rotations-with-exact-native-gcd-and-pairwise-disjoint-quadratic-exterior-denominators.md)。

- **R2356（One-place torsors of unbounded period are exactly eventual principal relations in the single CM ray tower）**。精确导子上塔恰乘 $p$，理想延伸满足 $jN=p$。标记单侧分裂素的周期 $p^e$ 可由全局周期至多 $p^{e+c}$ 的单处 torsor 实现，等价于延伸理想在第 $e+c$ 层满足显式射线主关系，不需标记继续分裂。完全松弛的相对主化率为 $p^{-es}$，相邻等待深度比例恢复有限 Sha 初等因子重数。[完整证明](results/R2356-one-place-torsors-of-unbounded-period-are-exactly-eventual-principal-relations-in-the-single-cm-ray-tower.md)。

- **R2355（A three-row Smith lattice for the actual native slopes with every exterior common divisor removed）**。三个真实比的既约行给精确格 $R\times G_hR$，$G_h$ 是所选各素数的有限阶段斜率积。两个实际子式的公因子排完全部外素数，任意阶段目标素因子恰一次即可判通常有限。六个权的实极端可选。[完整证明](results/R2355-a-three-row-smith-lattice-for-the-actual-native-slopes-with-every-exterior-common-divisor-removed.md)。

- **R2354（Large-order tame nonvanishing at almost every study prime and unmasked descent of the native numerator order）**。密度一普通 $p$ 两条真曲线除 $p^{1/2+o(1)}$ 枚外全部驯角色临界值非零，含所有有限野扭。惯性给同范围正偶导子值。每型至少 $1/2-o(1)$ 比例可去掉 $M$ 的大素因子 $r$，全深公分子商无损保留 $\nu_{p,k+1}$，其外素 $t\ne r$ 必有 $6r\mid e_t$。[完整证明](results/R2354-large-order-tame-nonvanishing-at-almost-every-study-prime-and-unmasked-descent-of-the-native-numerator-order.md)。

- **R2353（A uniform jet bound for every exterior prime via products of the vector extension）**。对原真截面，只要 $6m\mid j,\ 0<j<\ell$ 的导数全消，就有 $\log\ell\ll\varphi(6m)\log(2m)$，含惯性外素数，无同余限制。用通用向量扩张的幂、归一化交数及短复乘关系作正特征零估计。两型各有无穷多 $p$ 使原公分子的每个素因子均满足 $\log\ell\ll p\log p/\log\log p$。[完整证明](results/R2353-a-uniform-jet-bound-for-every-exterior-prime-via-products-of-the-vector-extension.md)。

- **R2352（Exact local conductors at every CM division depth and a single-jump test on ordinary ideal class groups）**。单侧 CM 除点域 $F_e$ 中阶 $p^j$ 的局部 Kummer 类 Artin 导子恰为 $2p^{j-1}$，扩底不降。严格类群与通常 Selmer 间真实射线过滤只在这些点跳，每步至多 $p$，另给旧普通增长判据的单步推论。[完整证明](results/R2352-exact-local-conductors-at-every-cm-division-depth-and-a-single-jump-test-on-ordinary-ideal-class-groups.md)。

- **R2351（Growing native precision, uniform confluent Wronskians, and the exact ordinary limit of the minimum-weight samples）**。$J\le c(\log P/\log\log P)^{1/4}$ 时几乎所有 $p$ 的全部乘子类在 $X=P^{C(J+1)^4}$ 保留真极值。对每个 $p$、任意 $J$ 取 $X=\exp(C((J+1)\log p)^2)$。普通未校正最小权逼近的精确 Euler 上限为 $b_p+e_p+v_p(\beta_C-\beta_V)$。[完整证明](results/R2351-growing-native-precision-uniform-confluent-wronskians-and-the-exact-ordinary-limit-of-the-minimum-weight-samples.md)。

- **R2350（Isolating the native prime power in the true numerator gcd with small Eisenstein rotations and the exact cost of the filter）**。以范数至多 $\exp(C\log P\log\log\log P/\log\log P)$ 的 Eisenstein 小角整数列，在每型 $\gg P/\log^2P$ 个主素处，真分子联合公因子的原始部分恰为 $p^{\min(B,\nu_{p,1})}$。模 $p^2$ 格点无碰撞给出筛列本身恰贡献 $p^B$，外素与真因数层全消。[完整证明](results/R2350-isolating-the-native-prime-power-in-the-true-numerator-gcd-with-small-eisenstein-rotations-and-the-exact-cost-of-the-filter.md)。

- **R2349（A characteristic-ell jet bound for saturated split primes of the original numerator gcd）**。若分裂 $\ell\equiv1\bmod 6m$ 整除原真比整条步长 $6m$ 的约分子公因子，则 $\log\ell\ll\varphi(6m)\log(2m)$。用短 CM 提升和关于一个准周期变量的 Wronskian，直接排除特征前整段零。两型各有无穷实际主权使每个饱和分裂外素的对数至多 $O(p\log p/\log\log p)$。[完整证明](results/R2349-a-characteristic-ell-jet-bound-for-saturated-split-primes-of-the-original-numerator-gcd.md)。

- **R2348（One-sided CM division, a square ray modulus, and the exact torsor test at one moving prime）**。非异常分裂 $p$，单侧标记素的单处有理扭存在等价于 $e_\chi[w]=0$ 于 $\mathrm{Cl}_{\mathfrak P^2}(F)/p$。首权射线域就是完整单侧 Selmer 评价域。正号秩二的通常 $\Sha[p]$ 维数恰为 $2\lfloor(h-1)/2\rfloor$，$h$ 是完整普通类群首权维数。[完整证明](results/R2348-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md)。

- **R2347（Every multiplier class at fixed native precision for almost every moving prime and approximation to the minimum-weight rational value）**。固定 $j$ 在几乎所有移动 $p$ 上同时遍历模 $p^j$ 的每个乘子剩余类，保留有理样本两向对数幂极值。$k\equiv1$ 给到最小主权 $q_{e_p}$ 的 $j+1$ 位近似，$k\equiv p^{j-1}u$ 给真实深度 $j$。[完整证明](results/R2347-every-multiplier-class-at-fixed-native-precision-for-almost-every-moving-prime-and-approximation-to-the-minimum-weight-rational-value.md)。

- **R2346（A power saving for the proper tame overlap of the original numerator gcd and a logarithmic gap before its saturated exterior primes）**。两型各有 $\gg P/\log^2P$ 个实际素数使整条主权分子公因子的真部分重合项对数 $\ll P^{1-\delta+o(1)}$。其余外部饱和素数均大于 $cP\log P$，且前 $c_1\log P$ 个主权均在该特征之前。[完整证明](results/R2346-a-power-saving-for-the-proper-tame-overlap-of-the-original-numerator-gcd-and-a-logarithmic-gap-before-its-saturated-exterior-primes.md)。

- **R2345（The least genus of an everywhere locally soluble curve in a product of two usual torsors）**。两条奇阶处处局部可解挠子的乘积中，光滑几何整嵌入曲线的最小亏格在生成群循环时为一，否则恰为一加群阶。要求曲线处处局部可解、两投影非常数不改变答案。通常余秩为偶数时只须在某层对每一对将 $n^2+1$ 降到 $n^2$，并给出达到临界亏格的精确比例。[完整证明](results/R2345-the-least-genus-of-an-everywhere-locally-soluble-curve-in-a-product-of-two-usual-torsors.md)。

- **R2344（Unbounded global period removes every finite Selmer error from the one-place torsor density）**。固定局部周期而放宽全局周期至 $p^{e+c}$，精确障碍改为 $p^c\Sha[p^{e+c}]$，不限时只剩可除部。局部群有唯一长方向或指定本原方向时相对密度恰 $p^{-es}$，$s$ 为通常余秩，单方向首层阈值 $p^{-2}$。[完整证明](results/R2344-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md)。

- **R2343（Extreme rational quotients in more than a subpower fraction of the genuine first-layer directions at almost every moving study prime）**。两型密度一的移动 $p$ 在真主权 $n=k e_p$、$p\nmid k$、$k\le p^{3+\varepsilon}$ 上，真比两端任意对数幂极值各占 $>p^{1-\eta}$ 个乘子余类，允许三个同时粗数条件。一导非单位时小值的外分母须超过 $p^2\log^A p$。[完整证明](results/R2343-extreme-rational-quotients-in-more-than-a-subpower-fraction-of-the-genuine-first-layer-directions-at-almost-every-moving-study-prime.md)。

- **R2342（A single residual unramified detector for every nonzero usual primary and the exact wild class-group cost of delaying it）**。对完整有限 Selmer，转移模旧点长度至少 $\ell(\Sha[p^k])-k$。任一非零通常主部可用一个未分歧的 $p$ 次标记检出。若在指定 $F_m$ 仍未检出，$s=\dim\Sha[p]>0$ 迫使至少 $s-1$ 个 Jordan 块长于 $p^{m-1}$，给 $d_{m+1}\ge1+s+(s-1)p^{m-1}$ 及 $m\ge2$ 时 $d_m-d_{m-1}\ge(s-1)(p-1)p^{m-2}$。[完整证明](results/R2342-a-single-residual-unramified-detector-for-every-nonzero-usual-primary-and-the-exact-wild-class-group-cost-of-delaying-it.md)。

- **R2341（One new prime divides a prescribed usual class and realizes the largest index defect on its own base）**。指定任意通常类 $\xi$ 可构造 $p^e\eta=\xi$，仅在一枚新标记素局部阶 $p^e$，算出素数相对密度及除根障碍像。取 $\operatorname{ord}\xi=p^e$，则在 $k(T_\xi)$ 上新曲线周期 $p^e$、指标 $p^{2e}$，尽管只一处局部不解。指定各槽可用不同新素或在同素给两个方向。[完整证明](results/R2341-one-new-prime-divides-a-prescribed-usual-class-and-realizes-the-largest-index-defect-on-its-own-base.md)。

- **R2340（The exact density of one-place genus-one torsors gives a sharp finite-level test for usual primary finiteness）**。标记分裂素中有单处局部全周期扭子的密度等于通常 $\Sha[n]$ 对偶随机两元生成循环群的概率。通常主部有限等价于某层超过 $C_p/n+(1-C_p)/n^4$，首层阈值 $1/p+1/p^2-1/p^3$。若度小于 $n^2$ 的辅助域使每个一次标记素均有单处扭也足够。[完整证明](results/R2340-the-exact-density-of-one-place-genus-one-torsors-gives-a-sharp-finite-level-test-for-usual-primary-finiteness.md)。

- **R2339（A quarter-level progression estimate for the physical theta tests and two almost-prime neighbours of the extreme rational weights）**。原能量乘 CM 小频率测试在任意 $\theta<1/4$ 有 $\tau(d)^2$ 加权的全剩余类平均误差 $O(X\exp(-\gamma\sqrt{\log X}))$。双维正筛使每个大二进窗内真有理比仍有两向极值，且两邻数均仅有有界多个大素因子。[完整证明](results/R2339-a-quarter-level-progression-estimate-for-the-physical-theta-tests-and-two-almost-prime-neighbours-of-the-extreme-rational-weights.md)。

- **R2338（Two everywhere unramified marked towers with the same old point layers detect positive usual corank beyond both old points）**。一侧射线经整坐标和转移保有精确标记读数。连接分解群单权为循环，未分歧标记至多漏一线。若通常余秩正，则两条在任意指定深度前同旧点的处处未分歧标记塔联合转移模两旧点仍有阶至少 $p^{k-O(1)}$ 的新类。[完整证明](results/R2338-two-everywhere-unramified-marked-towers-with-the-same-old-point-layers-detect-positive-usual-corank-beyond-both-old-points.md)。

- **R2337（An exact index formula on two locally soluble genus-one curves and counting the maximal defects）**。两条处处局部可解的属一曲线 $T_\xi,T_\eta$，令 $d=\operatorname{ord}\xi$，$m=\operatorname{ord}(\eta\bmod\xi)$，$m\eta=a\xi$。在 $k(T_\xi)$ 上第二条的周期为 $m$，指标恰 $m\gcd(m,d)/\gcd(m,d,a)$。最大 $p$ 进缺口为原指数赋值的一半下整，分层计数精确恢复通常可除余秩。[完整证明](results/R2337-an-exact-index-formula-on-two-locally-soluble-genus-one-curves-and-counting-the-maximal-defects.md)。

- **R2336（The same exceptional primes and local periods realize every detection thickness including zero）**。同样的 $d+1$ 个外素、局部全周期、全局周期指标 $n$ 和全部局部零常数群，可用 $e+1$ 条属一盖把整个通常 $\Sha[n]$ 的拉回逐档乘 $p^h$，从指定自由槽全忠实到全零。[完整证明](results/R2336-the-same-exceptional-primes-and-local-periods-realize-every-detection-thickness-including-zero.md)。

- **R2335（The physical split-prime eigencharacters and two-sided growth of the original rational weight quotient on each fixed native row）**。实际 $C,V$ 的分裂本征值是 $1/\phi_c((\pi))$。真有理比每个固定六倍进度和有限赋值单元、每个大二进窗均有大于 $\log^A X$ 和小于 $\log^{-A}X$ 的绝对值，混合矩 $\ll(\log X)^{-s(1-s)}$。[完整证明](results/R2335-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md)。

- **R2334（One of two specified genuine Selmer ray classes survives full-order marking at every split study prime）**。严格旧方向和固定点的两条反向射线在满阶标记塔由整除字符保留评价。两个 Bockstein 读出的单素分量之差处处非零，故每个研究素数有一型保留 $p^{m-O_p(1)}$ 阶的真实 Selmer 点射线，同型在无穷多处成立。[完整证明](results/R2334-one-of-two-specified-genuine-selmer-ray-classes-survives-full-order-marking-at-every-split-study-prime.md)。

- **R2333（A birational hyperelliptic pencil with exact visible kernel and no index drop for any higher root）**。秩一极部加一个固定数域给 $n-1$ 参数超椭圆族，总函数域正是 Abel 泛纤维的分裂函数域。常数 WC 的奇主核恰为指定循环子群。高一层根剩周期 $p$ 而指标仍为 $pn$。同时对通常群整层取积，每个新增槽均有这个精确周期指标差。[完整证明](results/R2333-a-birational-hyperelliptic-pencil-with-exact-visible-kernel-and-no-index-drop-for-any-higher-root.md)。

- **R2332（One genus-one cover identifies independent usual classes with all everywhere locally zero Brauer constants）**。通常群中自由 $d$ 槽可用一条周期和指标均 $n$ 的属一 $n$-cover 忠实辨认成全部处处局部为零的常数 Brauer 类，恰有 $d+1$ 个移动处局部不解，达下界。要检测 $d$ 个独立模 $p$ 类必有至少 $d+1$ 个全周期处。[完整证明](results/R2332-one-genus-one-cover-identifies-independent-usual-classes-with-all-everywhere-locally-zero-brauer-constants.md)。

- **R2331（Finite-order split-prime phases and logarithmic moment bounds for the original theta energy）**。原能量固定射线 Hecke 角色和全部有限处相位范数。每个固定主权及有限赋值进度，$0<s<1$ 分数矩上界 $(\log X)^{-s(1-s)/2}$，有理 $q>1$ 矩下界 $(\log X)^{q(q-1)/2}$。[完整证明](results/R2331-finite-order-split-prime-phases-and-logarithmic-moment-bounds-for-the-original-theta-energy.md)。

- **R2330（An integral conductor bound for ray capitulation in high-order marked fields and descent to the pure root field）**。阶 $p^m$ 标记首权射线主化核前 $h$ 个 Smith 指数和至多 $\sum_k\min(h,b_{m,k})$。$h$ 条自由原类至少留 $\sum_k(h-b_{m,k})_+$ 射线长度。除末端有界层外亏格整格已固定，主化等价于纯度标记域的一次根在指定野标量扩张射线主化。[完整证明](results/R2330-an-integral-conductor-bound-for-ray-capitulation-in-high-order-marked-fields-and-descent-to-the-pure-root-field.md)。

- **R2329（Minimum-degree hyperelliptic splitting of a usual class with prescribed fiber and visibility in the Jacobian）**。阶 $n=p^e$ 的通常类可在次数恰 $n$ 的几何连通超椭圆盖 $C\to E$ 消去，属至多 $2n-2$。可指定任一非分支二次纤维有原剩余域的提升，或指定原点上有两个有理点。特征方程由扭秩 $n$ 丛的秩二极部给出。$E[p]$ 不可约时 $E$ 真嵌入 $J_C$，原类在该 Jacobian 中可见。[完整证明](results/R2329-minimum-degree-hyperelliptic-splitting-of-a-usual-class-with-prescribed-fiber-and-visibility-in-the-jacobian.md)。

- **R2328（Abelian and nonlinear covers of the four boundary curves and an exact two-prime detection of every residue）**。四边界在开集上 étale 的几何阿贝尔覆盖中，一边惯性含 $n$ 即 $n^3$ 整除次数，四边同时取等且消整类。非阿贝尔有 $1296n$ 次例，次数 $n$ 不可能。每个原类可用仅在两个移动素数分歧的扭使单变量分量的 Brauer 剩余具 $\pm1/n$ 两个不变量。[完整证明](results/R2328-abelian-and-nonlinear-covers-of-the-four-boundary-curves-and-an-exact-two-prime-detection-of-every-residue.md)。

- **R2327（The exact second moment of the original theta energy and separation of its weighted and unweighted distributions）**。原能量 $\sum_{n\le X} b_n^2\sim (D_C/2)X\log X$，显式尖点常数。无权分布与能量加权质量在对数幂精度相互分离。[完整证明](results/R2327-the-exact-second-moment-of-the-original-theta-energy-and-separation-of-its-weighted-and-unweighted-distributions.md)。

- **R2326（Exact ray capitulation of the reflected Selmer classes and its stabilization through the wild tower）**。射线主化核正是上域单侧调节子亏格模 $p$ 的 $C$ 不变量，一次局部虚单位能在同一 $J$ 全精度提升当且仅当射线类主化。野层主化核最终由固定旧层扩张且范数为零，原整 Selmer 的相容射线类无非零方向在无界层反复主化。[完整证明](results/R2326-exact-ray-capitulation-of-the-reflected-selmer-classes-and-its-stabilization-through-the-wild-tower.md)。

- **R2325（The full reduced norm group of a genus-one Brauer class and the exact local order in quadratic fibers）**。扭 Fourier–Mukai 与局部化给出属一 Brauer 类的约化范数模常数恰由逐点指标整除刻画。数域上通常 Sha 等价于函数域全部元素都是约化范数。模常数的范数商指数恰为通常 Sha 外的阶，非平凡时一族互异二次纤维各给一个满阶独立直和因子。[完整证明](results/R2325-the-full-reduced-norm-group-of-a-genus-one-brauer-class-and-the-exact-local-order-in-quadratic-fibers.md)。

- **R2324（All linear isogeny pullbacks on the elliptic square have exactly the order of their visible residues）**。一切整非退化同源令 $\ell_i=|\det M|/\gcd(\mathrm{row}_i)$，则 $\operatorname{ord}M^*z=p^{e-\min(e,v_p\ell_1,v_p\ell_2)}$，恰为剩余所见阶，最小消类次数 $n^2$。双标记半阿贝尔群中通常类在 WC 群内任意深可除，固定有限支撑的相容根链恰检测通常可除部。[完整证明](results/R2324-all-linear-isogeny-pullbacks-on-the-elliptic-square-have-exactly-the-order-of-their-visible-residues.md)。

- **R2323（Square-root discrepancy for the original theta energy at moving split-prime cusps and in fixed angular progressions）**。真 $C$ 的 $b_n=|u_n|^2/(n!a^n)$ 满足强裂射线 $N\pi\le cX$ 上 $\sum_{n\le X} b_n(\pi/\bar\pi)^n=(\lfloor X\rfloor+1)\mu/\pi+O_C(\sqrt X\log^3 X)$，固定六倍进度的前缀误差为 $O_{M,\varepsilon}(X^{1/2+\varepsilon})$。[完整证明](results/R2323-square-root-discrepancy-for-the-original-theta-energy-at-moving-split-prime-cusps-and-in-fixed-angular-progressions.md)。

- **R2322（A square-root range of independent unit logarithms in the single ramified completion of a strict marked field）**。度 $p$ 标记域任一 $h$ 个独立真单位在唯一分歧完备化的对数秩至少 $\lceil nh/(n+h)\rceil$，$n=p-1$，两侧至少 $\lceil2nh/(2n+h)\rceil$。$h(h-1)<p-1$ 时每组在单处完整独立。[完整证明](results/R2322-a-square-root-range-of-independent-unit-logarithms-in-the-single-ramified-completion-of-a-strict-marked-field.md)。

- **R2321（Determinants of evaluation and pairwise descent give actual reduced norms at every odd depth）**。任意奇数 $n$ 的挠子除子给显式约化范数。限制截面的行列式在 $x+ny=R$ 恰一重，余项按除子上有序点对交换后作为分裂域的范数消去。故 R2317 标记循环本身整系数为零，R2320 全部中心斜率的首项归一函数在所有深度均为实际约化范数。[完整证明](results/R2321-determinants-of-evaluation-and-pairwise-descent-give-actual-reduced-norms-at-every-odd-depth.md)。

- **R2320（Every centered rank-one isogeny test on the fixed elliptic square vanishes by a semiabelian norm identity）**。K3 类在中心秩一同源下的拉回恰为 $\pm\beta(x)\cup h$。借半阿贝尔扩张 $G_P$ 上的真上同调类，$(g,h)\mapsto g+nh$ 与第一投影拉回相同。故所有中心斜率和全部精度的杯积皆零，素数层函数确为约化范数。[完整证明](results/R2320-every-centered-rank-one-isogeny-test-on-the-fixed-elliptic-square-vanishes-by-a-semiabelian-norm-identity.md)。

- **R2319（The norm-one torus factorial, all inert reference factors, and the exact Gaussian types in every weight progression）**。范数一环面阶乘结合惯性修正给出两个二阶整函数，权 $n$ 约分分母恰为 $\prod_{e_p\mid n}p^{(1+v_p n-t_p)_+}$。前缀公分母的幂增长指数等于通过的素数总数，算出各固定进度的精确型。[完整证明](results/R2319-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md)。

- **R2318（Low translation degrees recover the residual Selmer group up to one scalar in a strict marked field）**。严格标记度 $p$ 域的一次平移分量为完整剩余 Selmer 对一个局部单位标量的核，维 $2+\dim\Sha[p]-\operatorname{rk}\lambda$，维至多二则整个通常主部为零。到 $B=\sqrt p/(\log p)^a$ 的中间次数无新分量，各次真单位商由范数亏损及主化核计数。[完整证明](results/R2318-low-translation-degrees-recover-the-residual-selmer-group-up-to-one-scalar-in-a-strict-marked-field.md)。

- **R2317（The integral relative zero-cycle of a Sha torsor, its norm kernel and universal incidence）**。周期 $p^e$ 的通常类在对称幂 Abel 泛纤维上给相对零循环。对任意带点光滑射影曲线，首项归一的范数商嵌入描述实循环，至 Rost 杯的核被 $p^{e-1}$ 杀死。标记循环在挠子万有除子对应下整系数恒零，未假定高指数约化范数猜想。[完整证明](results/R2317-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md)。

- **R2316（Dividing the generic K3 cycle on curve covers forces a Prym congruence with an explicit height bound）**。任意常数不变盖 $C\to T$ 上若实际 K3 循环可 $p^{e+s}$ 除，$f^*$ 与整个有理 Hom 格的 Rosati 配对可 $p^s$ 除。格内容不足时强迫 $E[p^{s-t}]$ 嵌入同源部与正交余因子之交，联合受同一 Jacobian 显式高度约束。属一盖必有 $p^{2s}\mid\deg f$。[完整证明](results/R2316-dividing-the-generic-k3-cycle-on-curve-covers-forces-a-prym-congruence-with-an-explicit-height-bound.md)。

- **R2315（A factorial correction below the Gaussian threshold and an order-two entire test with only genuine first-digit denominator primes）**。固定 Euler 原函数乘 $\lfloor(n+1)/5\rfloor!^2$ 得十阶双 Laplace 整函数。用二分中央二项递推则保留二阶、型 $2^{16/5}\kappa$。两者约分分母精确给 $n\pm1$ 中原一导为单位的素数乘积，消去全部非主背景，无固定素数转嫁。[完整证明](results/R2315-a-factorial-correction-below-the-gaussian-threshold-and-an-order-two-entire-test-with-only-genuine-first-digit-denominator-primes.md)。

- **R2314（A degree-p one-sided ray bound for the original corank and the stable and transient unit norm groups）**。一侧完整 pro-$p$ 群在 $F_\infty$ 上自由。两旧点严格方向的度 $p$ 标记域 $J$ 满足 $2+r\le d_\pi(J)=1+\dim V_\pi(J)$，仅须在选定 $\pi$ 位检验虚单位。单线循环上各权真单位范数指数最终恒定，向下范数像恰为旧 Iwasawa 歧义商。[完整证明](results/R2314-a-degree-p-one-sided-ray-bound-for-the-original-corank-and-the-stable-and-transient-unit-norm-groups.md)。

- **R2313（One binomial normalizes both types and linear forms in the target alone read all depths）**。用 $\binom{(a-1)/2}{e_a/6}$ 同时归一两型，真线性组合只用原 $C$ 导数，无参考导数输入。普通最大权至多 $(2X+1)(1+O(1/X))M$，惯性改为 $5/4+O(1/X)$，整段分母恰为 $\prod_{X<p\le2X}p^{(M-t_p)_+}$。每项高度 $O(XM\log(2XM))$，精度任意。[完整证明](results/R2313-one-binomial-normalizes-both-types-and-linear-forms-in-the-target-alone-read-all-depths.md)。

- **R2312（The integral zero-cycle obstruction after principalizing the K3 residue and its exact generic division cost）**。常数域分裂原通常类后，K3 单剩余类的 Bloch–Ogus 二次微分为 $\pm\nu_*([Y]-[O])$ 模 $p^e$。泛点用 Poincaré 交数送至 $-6p^eP$，除深度至多 $e$。提升至 $e+s$ 须常数域次数被 $p^{2s}$ 整除，同时分裂仿射类的最小次数精确为 $p^{2(e+s)}$。[完整证明](results/R2312-the-integral-zero-cycle-obstruction-after-principalizing-the-k3-residue-and-its-exact-generic-division-cost.md)。

- **R2311（An exact dyadic denominator from positive original theta derivatives at the minimum two-type weights）**。一个正的平方和仅用 $O(X)$ 个原截面真导数，最大权至多 $(2X+1)(2X)^j$，每个主角素数恰用最小权。整个约分分母的平方根恰为 $\prod_{X<p\le2X}p^{(j+1-t_p)_+}$，无外因子或筛分数操作。预筛后的共同乘子对数高度 $O(X/\log X)$。[完整证明](results/R2311-an-exact-dyadic-denominator-from-positive-original-theta-derivatives-at-the-minimum-two-type-weights.md)。

- **R2310（A uniform bound for unit norm indices in all bounded-degree unramified extensions of the CM tower）**。固定 $p$ 的所有野层及所有度至多 $D$ 的未分歧 Galois $p$ 扩张，整个单位范数指数统一有界，深层域均从有限批旧域基变。正常权的单位范数性可由同一固定旧层的范数判定。标记初等扩张中，每个权的普通有理 Iwasawa 模新增 $\Gamma$ 初等因子相同。[完整证明](results/R2310-a-uniform-bound-for-unit-norm-indices-in-all-bounded-degree-unramified-extensions-of-the-cm-tower.md)。

- **R2309（Linear weight precision for the entire two-type band and a sharp sampling bound）**。用两个固定截面的真整导数组成非负平方和，整个约分分母的平方根恰为 $\prod_{X<p\le2X}p^{(M-t_p)_+}$。任意深度 $M$，最大权从单权的指数规模降至 $(2X+1)M(1+O(1/X))$，每项仅用连续窗口。任意整级数样本模型下，最大权相对最优至 $O(1/X)$，$M+1<X$ 时精确最优。[完整证明](results/R2309-linear-weight-precision-for-the-entire-two-type-band-and-a-sharp-sampling-bound.md)。

- **R2308（Minimal simultaneous removal of the K3 residue and two-dimensional coefficients in the top Hasse principle）**。唯一剩余见证在每个闭点的 hensel 局部函数域为零。任意有限多剩余同时主化的最小泛有限度恰为各阶最小公倍数，固定函数开根达到。单类另有次数为周期的常数域，大周期时点域与两点的 adelic 除点域无交。Kato–Jannsen 和循环范数剩余给二维模 $p$ 系数顶次 Hasse 注入，故原残余与所有这类一阶元素的杯积恒零。[完整证明](results/R2308-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md)。

- **R2307（The common translation ideal of the genuine Bernoulli table and its exact local periods）**。普通 Bernoulli 表的平移消去理想恰为所有普通简单素数的 $(X^{(p-1)\operatorname{ord}_p(a_p)/6}-1)$ 之交。双 Bernoulli 迹的两型标记全表则取 $(X^{e_p/\gcd(e_p,H)}-1)$ 之交。两型全表无非零共同整系数平移关系等价于原曲线有无穷多个不同通常有限素数。[完整证明](results/R2307-the-common-translation-ideal-of-the-genuine-bernoulli-table-and-its-exact-local-periods.md)。

- **R2306（Unbounded derived length at one fixed prime from three integral strict classes）**。R2132 已证有理塔和有限层导长判据。此处将 R2302 的逐次 Witt 下界用于分裂处全权，另给 Han 替代证明，借秩至少八的 Mordell 曲线在固定至多三次基变后无条件实现导长无界。[完整证明](results/R2306-unbounded-derived-length-at-one-fixed-prime-from-three-integral-strict-classes.md)。

- **R2305（A short integral polynomial for the complete two-type denominator at all depths）**。用一个次数 $O(n\log\log(3n))$、平均线性的整系数多项式及双 Bernoulli 评价给两型全深度标尺。除以 $n$ 后分母去根基恰为 $\prod_{e_p\mid n}p^{1+v_p n}$，连非主角的 $p\mid n$ 也至多一次极点。将原两型真导数及平移表所用巨大指标降至近线性，首层必要次数至少 $2n-4$。[完整证明](results/R2305-a-short-integral-polynomial-for-the-complete-two-type-denominator-at-all-depths.md)。

- **R2304（Every usual primary class is the sole residue of a degree-three class on one explicit K3 double plane）**。固定 $389\mathrm a1$ 的显式 K3 双平面有无穷单节点除子，正规化是原曲线。充分大且无局部 $p$ 挠时，每个通常类的归一 Brauer 像恰为一个三次函数域类的唯一素除子剩余，核迹为零，除固定坏处和 $p$ 外竖直不分歧，整 Tate 塔兼容。所有数域闭点都漏掉这些剩余。[完整证明](results/R2304-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md)。

- **R2303（A Bernoulli difference for all ordinary centers and the separated dilations of the original theta section）**。三进剥离 $B_n-B_{n_0}$ 在全部惯性处逐位消去，得到所有普通处原导分母的精确阶、完整前缀跳点和有限主部素数计数极限。复变换完整热型为 $\kappa/l^2$、修正项阶至多 $6/7$。另有双 Bernoulli 单矩的平方分母层同时标出两型主角。[完整证明](results/R2303-a-bernoulli-difference-for-all-ordinary-centers-and-the-separated-dilations-of-the-original-theta-section.md)。

- **R2302（Three integral strict marks force exponentially many central ideal classes in each small weight）**。若有三条独立整严格类，在相对密度一的普通研究处，所有 $m$ 在原 $F[m]$ 上构造处处未分歧、连通处全裂的相容整 Lie 商。直到 $\sqrt p/(\log p)^a$，第 $j-1$ 层普通类群在 $j$ 权的真商含至少 $2\,\mathrm{Witt}_j(2)$ 条满阶线，原底层同权类群为零。[完整证明](results/R2302-three-integral-strict-marks-force-exponentially-many-central-ideal-classes-in-each-small-weight.md)。

- **R2301（A compatible regulator scalar and exact horizontal Fourier tests for the whole usual primary group）**。局部有限—奇异映射与 Weil 配对给出 $c_p\in\mathbf Z_p$，$v_pc_p=h_p$，各深度同一原根对归一真矩取回其投影。得到所有 $p^e$ 相位的共同截点精确乘积 Fourier 公式和两点行列式分布。用两有理点模 $q$ 的轨道频率决定的可终止 $X(B)$，将任意稀疏、长度无界的通常有限素数无穷性化为各尾段真相位偏离一。[完整证明](results/R2301-a-compatible-regulator-scalar-and-exact-horizontal-fourier-tests-for-the-whole-usual-primary-group.md)。

- **R2300（A raw two-denominator upper bound for the genuine moving central orders）**。单方向 $a\le m^2$ 的整塔未经截断斜率总低读亏损至多 $(1/2+o(1))\theta(S)$，$T$ 层用两个真整数 $D$ 的商，任一固定下分位数可检验。$r$ 条真比的有理最小公倍数将预算压至 $(2^{-r}+o(1))\theta(S)$，$r+3$ 条短方向的普通最大公因数在全部深度的实际 Gauss 价值上两侧合计误差至多 $(2^{-r-1}+o(1))\theta(S)$。[完整证明](results/R2300-a-raw-two-denominator-upper-bound-for-the-genuine-moving-central-orders.md)。

- **R2299（A growing range of vanishing ordinary and one-prime class groups in every CM division layer）**。相对密度一的分裂研究 $p$，两定向所有野层和 $2\le j\le\sqrt p/(\log p)^a$，$a>1/2$，普通类群和单个连通 $p$ 位分歧的最大阿贝尔 pro-$p$ 群在 $e_j$ 消失，真 Robert 单位生成整主单位格。固定 $j\ge2$ 只去有限个 $p$。并界更长区间的异常权比例和真三维联合域对齐层。[完整证明](results/R2299-a-growing-range-of-vanishing-ordinary-and-one-prime-class-groups-in-every-cm-division-layer.md)。

- **R2298（The negative fixed subgroup of the reduced primary at every cyclic depth and every study prime）**。任意大 $p$、任意次数 $p^m$ 分裂导子循环域，约化主部负号不动群 $J$ 等于原正号紧格上一条混合行的核模紧范数。各本原重数一时 $\delta m\le\ell J\le(\delta+2)m$，次数 $p$ 的最小维数恰 $\delta$，不要求有新点。若新角色全为点，未约化不动群改用有理点格及点范数，并给两群差及全部层间映射。[完整证明](results/R2298-the-negative-fixed-subgroup-of-the-reduced-primary-at-every-cyclic-depth-and-every-study-prime.md)。

- **R2297（Changing the auxiliary pivot gives all quadratic modular-symbol moments one common point-regulator scalar）**。换单位枢轴后所有真矩由同一交替矩阵主 Pfaffian 平方给出。每个二槽 $M(ij)=c_{p,e}\gamma_i\gamma_j\det(U_{ij})^2$，不再限制两实际 Kummer 行的剩余秩，$v_e(c)$ 为原通常长度截到 $e$。任意四槽得整多项式，固定端点在补图唯一单位匹配或唯一最低权低于 $e$ 等情形由高阶强制二槽非零。[完整证明](results/R2297-changing-the-auxiliary-pivot-gives-all-quadratic-modular-symbol-moments-one-common-point-regulator-scalar.md)。

- **R2296（All but one independent bracket of the ordinary square classes survive in an unramified extension）**。对任一 $d\ge3$ 严格子空间的真平方类 $W$，在 $Y$ 上同时给两步未分歧群，$\bigwedge^2 W$ 到四次中心至多损失一维。每个平方循环域 $N_\varphi/Y$ 产生至少 $w-2$ 条独立一次差分四次特征，普通类数比至少 $p^{w-3}$。[完整证明](results/R2296-all-but-one-independent-bracket-of-the-ordinary-square-classes-survive-in-an-unramified-extension.md)。

- **R2295（The two reflection groups at every small-content prime-order trace and their entire upper layers）**。负十一的所有整除阶 $b<(p-1)/2$ 的次数 $p$ 真分裂迹上，负扭整个主部为初等群，维数 $r\le b+1$。正号约化部分 $P$ 的维数为 $r-\delta-2\epsilon$，$\epsilon$ 由负扭有理点范数或 $b$ 的奇偶给出。高层 $pP\simeq U^\perp/U$，$U$ 是原约化限制核。适用于无穷多大素因子的所有保留导子，不要求研究素数分裂或原始迹。[完整证明](results/R2295-the-two-reflection-groups-at-every-small-content-prime-order-trace-and-their-entire-upper-layers.md)。

- **R2294（Short simultaneous directions for genuine adjacent denominators on an infinite depth tower）**。每个非中心 Weierstrass 根全深度至多破坏一个单位剩余类。存在一条方向 $a\le P$ 或 $(1+\epsilon)\log_2 m+2$ 条至多 $m^2$ 的方向在全塔同时精确。取固定 $r+1$ 条短方向时全部未达 Gauss 最低的 $(p,j)$ 累计 $\log p$ 质量至多 $(2^{-r}+o(1))\theta(S)$，故 $T$ 层平均假阳性至多该量除以 $T$。[完整证明](results/R2294-short-simultaneous-directions-for-genuine-adjacent-denominators-on-an-infinite-depth-tower.md)。

- **R2293（Prescribed alternating matrices multiply the genuine modular-symbol moments on every face of an old auxiliary conductor）**。对有限批 $p^e$ 的任意交替矩阵 $B$ 同时实现全部旧新子集的 $S(c\ell_J)=S(c)\oplus\ker B_J$，真整矩 $M(c\ell_J)=M(c)(\prod w_i)\det(-B_J)$。还得四槽消元式和混合网格的二阶子式关系。高阶非消失且原群局部行张成至多二维可证通常有限。[完整证明](results/R2293-prescribed-alternating-matrices-multiply-the-genuine-modular-symbol-moments-on-every-face-of-an-old-auxiliary-conductor.md)。

- **R2292（A quartic dichotomy inside the derived group of the actual unramified tower）**。光滑锥上四次关系若为零，全部 $p+1$ 原轴各有真四阶差分四次类域。若非零，实际类四未分歧域度 $p^{15}$，第二导群恰一条四次标记，原平方二维类域在 $Y$ 上有非交换 Heisenberg 提升。另给低次关系反例说明仅亚交换上界不足。[完整证明](results/R2292-a-quartic-dichotomy-inside-the-derived-group-of-the-actual-unramified-tower.md)。

- **R2291（Both reflection groups and the sharp minima at every coefficient precision in all full cyclic fields）**。三对角循环反射域中，正号通常群约化部分各对长度恰 $a_i+\min(m,s_{i-1})$，负扭为 $\min(m,s_i)$ 再加 $\delta$ 个 $m$。在所有全谱循环域和任意系数精度上，这两组同时取截断长度最小值。给出正号约化部分的限制及余限制映射。[完整证明](results/R2291-both-reflection-groups-and-the-sharp-minima-at-every-coefficient-precision-in-all-full-cyclic-fields.md)。

- **R2290（An iterated-logarithmic height gain on fixed windows of the genuine theta ratios）**。原正权相邻比除 $O_\varepsilon(X^\varepsilon)$ 个外有高度至少 $c_\varepsilon 2^{\log^*X/8}\log X$。用普通去 Euler 的批次回复给满秩有理见证，固定惯性扩盘给一致零点界。即使删去固定有限好素集，分子与分母分别在比例区间贡献 $\gg X\log X\cdot 2^{\log^*X/8}$。[完整证明](results/R2290-an-iterated-logarithmic-height-gain-on-fixed-windows-of-the-genuine-theta-ratios.md)。

- **R2289（Integral transverse Selmer transitions and simultaneous optimal Kurihara components on one conductor）**。单 Jordan 处按全部 $\operatorname{Hom}_R(M,R)$ 均匀评估，横截 Selmer 的整 Smith 型逐步推进。奇偶匹配时给定有限批 $p^e$ 的 $t$ 阶最优 Fitting 指数在同一条实际 $t$ 素因子导子达到。首个能使全体原多线性矩为单位的 $t$ 恰是最大模 $p$ Selmer 维数。高阶非消失概率有正极限，仍须控制最初秩。[完整证明](results/R2289-integral-transverse-selmer-transitions-and-simultaneous-optimal-kurihara-components-on-one-conductor.md)。

- **R2288（A degree-five divisor from the quartic unit and ordinary class number growth on a smooth conic）**。真四次单位的二阶关系在光滑锥上是次数五线丛截面，非零即高层及 $p^4$ 倍整平方商最多五个循环方向。无须假设非零，每个顶层普通类数比至少 $p^4$，至多十条外至少 $p^5$。最小等号迫全联合四次单位指数恰 $p$，并给整个 $p^2$ 次中间域的真整单位范数。[完整证明](results/R2288-a-degree-five-divisor-from-the-quartic-unit-and-ordinary-class-number-growth-on-a-smooth-conic.md)。

- **R2287（The universal half-order bound for capitulation of the rank-one twist and its exact defect）**。任意全谱循环塔及 $1\le m<j$，负扭有限主部 $Z_m$ 的长度减去向上限制核长度的两倍至少为 $\delta m$，固定 $m$ 的全体塔上最小值恰为 $\delta m$。另有 $(\mathbf Z/p^m)^\delta$ 子商。无须指定三对角域，某层限制核阶平方等于全群阶，或某层指数小于 $p^m$，均等价于原主部有限。[完整证明](results/R2287-the-universal-half-order-bound-for-capitulation-of-the-rank-one-twist-and-its-exact-defect.md)。

- **R2286（All elementary divisors and capitulation maps of the finite twist in the minimal cyclic towers）**。三对角域内每座循环塔的负扭整个有限主部为 $(\mathbf Z/p^m)^\delta\oplus\bigoplus_i(\mathbf Z/p^{\min(m,s_i)})^2$。在同一组坐标上给出所有限制与余限制。首层到顶层恰杀 $\#\{i:s_i<B\}$ 维，故有一座这种塔杀掉首层恰一半维数，当且仅当原通常主部有限。[完整证明](results/R2286-all-elementary-divisors-and-capitulation-maps-of-the-finite-twist-in-the-minimal-cyclic-towers.md)。

- **R2285（Saturated adjacent denominators, strong exterior congruences and an optimal-depth filter on original weights）**。饱和真邻分母的外项由有限个真实 $D_d$ 控制，混合增量落到同符号强射线。$\log L\sim m\log m$ 可排除直至 $\exp((\log m)^2)$ 的外部好素数。用渐近最小正权的真三点比可完全滤出目标最大公因数，截断光滑分母的对数极限为二减去单零处权重。[完整证明](results/R2285-saturated-adjacent-denominators-strong-exterior-congruences-and-an-optimal-depth-filter-on-original-weights.md)。

- **R2284（The cubic norm conic bounds every aligned ordinary class layer and controls a fixed power of the square quotient）**。非零锥给出 $e_{2+n}(I^nP/I^{n+1}P)$ 的 $2(n+1)$ 上界，$n\ge2p$ 时压到锥的有理点数（根基矩阵零时加一）。纯平方顶的整类群商 $M$ 的 $p^4M$ 由锥上循环域普通类群控制，仅根基点有理时 $p^3M$ 已由单一 $\mathrm{Cl}(M_a)$ 控制。[完整证明](results/R2284-the-cubic-norm-conic-bounds-every-aligned-ordinary-class-layer-and-controls-a-fixed-power-of-the-square-quotient.md)。

- **R2283（The regulator index at nonprimitive auxiliary pairs and a circle limit for the usual primary group）**。双 Jordan 位的松弛局部像给出横截群精确长度。真实点矩阵残余秩至少一时，原混合矩截断赋值 $\min(e,h_p+2v_p\det U)$，无须假定通常群有限。删去全部真点筛、固定已知 $5$ 锚后，随深度增大，真角在有限时趋圆周均匀分布，在无限时恒为四个本原五次根。[完整证明](results/R2283-the-regulator-index-at-nonprimitive-auxiliary-pairs-and-a-circle-limit-for-the-usual-primary-group.md)。

- **R2282（A square index formula and sharp growth for the finite twist primary in every full reflection field）**。任一全谱反射域上，负扭整个通常主部有限，阶恰是旧点和一条实际 Heegner 轨道负投影生成格的指数平方。循环最小长度 $\delta B+2\sum_i\min(B,s_i)$，双循环最小斜率 $\delta(\delta+4)/2$。分别在无穷多个不同 $p$ 各找一层低于 $2B$ 或 $6B$ 即足够。[完整证明](results/R2282-a-square-index-formula-and-sharp-growth-for-the-finite-twist-primary-in-every-full-reflection-field.md)。

- **R2281（The actual integral Heegner orbit at exact depth and the minimal periodic moment order）**。R2277 的整个有限层以原次数由实际 Heegner 轨道的整数线性组合表示，连饱和也无需。每个指定循环方向的最小周期矩次数精确等于删列 Pfaffian 模 $p^k$ 的 Laurent 逆的极阶。剩余最小 Smith 长为 $a$ 时是 $d-1+2k/a+O(1)$，无剩余对时恒 $d-1$。[完整证明](results/R2281-the-actual-integral-heegner-orbit-at-exact-depth-and-the-minimal-periodic-moment-order.md)。

- **R2280（Genuine adjacent denominators, their exact primewise slopes and a common two-window test）**。真实相邻比的分母 $D_k$ 在每个充分大 $p$ 上满足 $v_pD_{e_pp^j a}=d_pj+c_p$，对单位 $a$ 一致。两真分母最大公因数之比同时读 $\nu_{r+1}-\nu_r\ge d_p$，差一即可证通常有限。低高邻比仅 $O_\varepsilon(X^\varepsilon)$，分子和分母的几何平均分别超过任意固定幂。[完整证明](results/R2280-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md)。

- **R2279（Ordinary class number growth in all but two top cyclic directions and a line of true unit norms at equality）**。任意 $d\ge3$ 的严格子空间，$w=\binom d2-\mathbf1_{\kappa\ne0}$，全部顶层循环普通 $p$ 类数比至少为 $p^{w-2}$，除至多两条外至少为 $p^{w-1}$。最小等号使归一化椭圆单位成为整个 $p^{d-1}$ 次中间域的真实普通单位范数，全联合障碍精确为 $p$。[完整证明](results/R2279-ordinary-class-number-growth-in-all-but-two-top-cyclic-directions-and-a-line-of-true-unit-norms-at-equality.md)。

- **R2278（One mixed modular-symbol integer reads the usual primary lengths at several primes on the same conductor）**。固定 $389\mathrm a1$，两点在两单 Jordan 位局部化可逆时，横截 Selmer 恰为通常 $\Sha[p^e]$。同一整混合模符号 $M(q,r)$ 对给定有限多普通 $p^e$ 同时读出 $\min(e,v_pM)=\min(e,\ell\Sha[p^\infty])$。可固定已知 $5$ 非零并使 $\gcd(q-1,r-1)=20m$。两个算术均值极限均等于通常主部有限的合格普通素数个数。[完整证明](results/R2278-one-mixed-modular-symbol-integer-reads-the-usual-primary-lengths-at-several-primes-on-the-same-conductor.md)。

- **R2277（Every positive layer at exact bicyclic depth with the full restriction kernel and both point norms）**。所有充分大双分裂 $p$ 及每个 $m$，同一个 $C_{p^m}^2$ 全谱域的一条饱和 Heegner 轨道表示整个正号有限层。完整 Weil–Châtelet 限制核恰为原 $\Sha[p^m]$，两符号点范数依次为 $p^m M^+,p^{2m}M^-$。所给 Smith 基逐一在自身阶数的不同混合循环商实现，各层同时成立。[完整证明](results/R2277-every-positive-layer-at-exact-bicyclic-depth-with-the-full-restriction-kernel-and-both-point-norms.md)。

- **R2276（A sharp multiplier-degree transition along prime-power scales of the actual theta ratios）**。固定 $m$、外部普通或惯性 $\ell$、$v_\ell A=1$、$N=N_0\ell^k$。任 $s\le m-2$ 的原正权整数向量高度 $h\le Bk$ 可行的 $k$ 每个二倍区间仅 $O_B(1)$，倒数和收敛。即使任意稀疏也有 $h\ge(t_{m-s}-d)k\log\ell-O(1)$。在次数 $m-1$ 可在整条等差数列实现同一固定正本原向量。[完整证明](results/R2276-a-sharp-multiplier-degree-transition-along-prime-power-scales-of-the-actual-theta-ratios.md)。

- **R2275（Simultaneous free lines and all positive marks in one full bicyclic field without the finite length loss）**。若 $\delta+2\le p+1$，同一全谱双循环域的不同轴可逐一实现任给的整紧基。充分深时，整个正号有限层由同一饱和 Heegner 轨道表示，域次精确为 $p^{2b}$。任意维数改用非分歧系数上的形式方向，也可删除原约化半长 $w$ 的深度损失。[完整证明](results/R2275-simultaneous-free-lines-and-all-positive-marks-in-one-full-bicyclic-field-without-the-finite-length-loss.md)。

- **R2274（A smooth cubic norm conic forces a Bogomolov multiplier in the ordinary Hilbert class field）**。全联合真单位范数三次商等于有限普通 Hilbert $p$ 类域 $B$ 的相对 Schur 乘子三次部。光滑锥迫使 $B$ 有三次对偶非零 Bogomolov 类且交换概率至多 $(2p^2+p-2)/p^5$。若该分量零又有非零锥，则根基轴为真整单位范数或整条 $p+1$ 轴线均为真范数。[完整证明](results/R2274-a-smooth-cubic-norm-conic-forces-a-bogomolov-multiplier-in-the-ordinary-hilbert-class-field.md)。

- **R2273（Two rank-two twists cover every primary divisor of the auxiliary conductor and their two moments come from level 24）**。Ota 定理给 $p^e\parallel q-1$ 的整二次矩充分判据。Yoshida 两条确秩二扭 $E(39),E(-14)$ 在 $\mathbf Q(\sqrt{-546})$ 的每个惰性 $q$，覆盖 $q-1$ 的每个充分大 $p$ 的全部指数。两行来自同一层 $24$ 形式的实、虚周期。原题反设强制某一整条素数同余类上 $(q-1)/2$ 同时整除两行保护矩。[完整证明](results/R2273-two-rank-two-twists-cover-every-primary-divisor-of-the-auxiliary-conductor-and-their-two-moments-come-from-level-24.md)。

- **R2272（Saturation at low multiplier degree and one projective saving in the original integer window）**。仅对 $m$ 个正权做 $m-1$ 次插值，在质量处除以同一有理单位释放一整份径向模数，把 R2250 上界的 $m\sum k\log p$ 换成 $(m-1)\sum k\log p$，仍保 R2264 宽段近最小估值。低次饱和空间的四节点 Plücker 比恰 $U/(1+U)^2$，整个原 theta 对角因子抵消，饱和高度至少 $\log(1+A^N)$。若 $k(m-s-1)\ge m$，$k$ 列同时低次且每组 $k$ 行独立时，其 Reed–Solomon 对偶恒等行列式迫使整数 $A^N$ 整除相邻真实整数子式积。[完整证明](results/R2272-saturation-at-low-multiplier-degree-and-one-projective-saving-in-the-original-integer-window.md)。

- **R2271（One rational prime carries the cubic norm conics at any finite set of study primes）**。任意有限批完全分裂研究素数和各自两个共轭槽的 $Y$ 的完整 $p$ 主理想类可由一个有理素数两侧独立同时指定。联合整范数方程保持原单位，全部分母仅用 $\lceil\max d/2\rceil$ 个相同有理素数。三维配对秩二时所有实际锥的尖锐 $0/1/2$ 个有效项尽落同一辅助有理素数，其同时分裂强制 $1200\prod p^2\mid\#E(\mathbf F_q)$。[完整证明](results/R2271-one-rational-prime-carries-the-cubic-norm-conics-at-any-finite-set-of-study-primes.md)。

- **R2270（Both usual primary groups in the reflection field of an exact cyclic splitting）**。任意指定周期的循环主化域，在每一反射层算出两条曲线的整个通常主部。负扭恰为 $(\mathbf Z/p^m)^{d-2}$，正号有限约化部分由原交替格沿给定类扩大后将各对指数加 $m$ 得到。两群的 $p^m$ 层完全相同。[完整证明](results/R2270-both-usual-primary-groups-in-the-reflection-field-of-an-exact-cyclic-splitting.md)。

- **R2269（A determinant formula for the full reduced primary and its minimal growth over abelian fields）**。在任意全谱驯交换域，以增广理想、同一实际点的 Pfaffian 理想及原有限约化限制核像算出整个通常约化主部长度。循环最小长度逐层显式，双循环最小斜率为 $\delta(\delta+3)$，$\delta$ 是原余秩。[完整证明](results/R2269-a-determinant-formula-for-the-full-reduced-primary-and-its-minimal-growth-over-abelian-fields.md)。

- **R2268（The exact minimum number of split primes in the joint norm conic）**。严格维数三、交替秩二时，联合范数解最少有效完全分裂素位数由同一二次式确定。零式为零，分裂二次式为一，其余为二。有效位为零尚不足以成为全局单位范数。[完整证明](results/R2268-the-exact-minimum-number-of-split-primes-in-the-joint-norm-conic.md)。

- **R2267（Every usual class has a cyclic splitting field of its period and an exact Weil–Châtelet kernel）**。任意原通常类包括有限约化部分，都能在次数恰等于周期的驯循环域中消失，整个 Weil–Châtelet 核正是给定循环群。由一条实际 Heegner 迹的饱和轨道可指定任一本原正号有限 Selmer 向量，两独立类同时达到两阶乘积的下界。[完整证明](results/R2267-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md)。

- **R2266（Large admissible study primes and the exact average required of the tame quaternion moment）**。独立核实 $E_{34}$ 秩至少二及大可用素因子的对数总量 $X/4+o(X)$。在尚未独立证明的 Jaswal 检验与密度命题下，写出精确计数好素数的加权平均。未把该预印本的非消失检验作为已证输入。[完整证明](results/R2266-large-admissible-study-primes-and-the-exact-average-required-of-the-tame-quaternion-moment.md)。

- **R2265（A full cyclic Heegner field of the exact order for every divisible usual class）**。任意原可除群的阶 $p^B$ 类都可在一个次数恰 $p^B$ 的全谱驯循环域上消失，整个 Weil–Châtelet 限制核就是它生成的线，无须约化部分为零。任两条独立可除类由同一真实轨道在次数恰为两阶之积的域上同时消去。[完整证明](results/R2265-a-full-cyclic-heegner-field-of-the-exact-order-for-every-divisible-usual-class.md)。

- **R2264（Simultaneous near-minimum valuations at every Taylor order in a small primitive window）**。同一质量一有理乘子保留原一导，在各保留素数及所有 $d_p\le t\le T$ 同时把可达最小估值误差压到 $\lceil\log_p(2T)\rceil$。与小整数窗合用只多 $O(m+\pi(m)\log T)$ 高度，仍缺主常数节省。[完整证明](results/R2264-simultaneous-near-minimum-valuations-at-every-taylor-order-in-a-small-primitive-window.md)。

- **R2263（One simultaneous norm and the split-prime formula for the cubic class conic）**。全部严格线的联合域上 Hasse 范数障碍只有平方特征。一个三次椭圆单位是联合范数，解可移至至多 $d$ 个完全分裂素位，除子第一矩与平方 Artin 类给出 R2260 的二次式。[完整证明](results/R2263-one-simultaneous-norm-and-the-split-prime-formula-for-the-cubic-class-conic.md)。

- **R2262（The entire saturated Kummer lattice on close cyclic directions and unequal orders）**。从一组循环方向逐层分开的数目读其饱和迹零点格中全部原可除 Selmer 标记。约化部分为零时第 $i$ 条的长度恰为 $B-c_i$，$c_i+1$ 是首次能区别 $i$ 条方向的层数。两条不同阶的可除类可用同一轨道同时达到阶数乘积的次数下界。[完整证明](results/R2262-the-entire-saturated-kummer-lattice-on-close-cyclic-directions-and-unequal-orders.md)。

- **R2261（The field of one original mark and the height on the high-conductor characters detected by its binary derivatives）**。单点代表的稳定子受一阶催化矩阵控制，避开有理正规曲线即迫使域次至少 $p^{2b-O_p(1)}$。各阶混合收缩强制真实高层角色同时检测指定惯性，并在这些角色上承载导子高度下界。[完整证明](results/R2261-the-field-of-one-original-mark-and-the-height-on-the-high-conductor-characters-detected-by-its-binary-derivatives.md)。

- **R2260（One plane conic counts cubic class fields and simultaneous elliptic-unit norm failures）**。以三阶提升识别新三次普通类。在严格维数三的临界情形，一条射影二次曲线同时控制所有轴。非零 $\Sha[p]$ 迫使每条线都有新三次类，或同一椭圆单位在至少 $p^2-p$ 个域都不是单位范数。[完整证明](results/R2260-one-plane-conic-counts-cubic-class-fields-and-simultaneous-elliptic-unit-norm-failures.md)。

- **R2259（Almost periodic support of the original Taylor moments and an effective upper bound on a missing interval）**。真主测度矩的正支撑是模 $p-1$ 的非空余类并，截至 $X$ 只遗漏 $O_p(1+\log^*X)$ 项。倒数 Hankel 每单位大小的深度斜率趋于 $d_p-1$。用首样本及分层整值多项式给出无未知局部常数的后继矩界。[完整证明](results/R2259-almost-periodic-support-of-the-original-taylor-moments-and-an-effective-upper-bound-on-a-missing-interval.md)。

- **R2258（The sharp cubic bound for how many cyclic fields kill one usual class）**。任一原可除群的阶 $p^b$ 类，在轴深 $b+w$ 的三对角双循环族中，至多被 $p^{b+w}\rho_3(b)$ 个满阶子域消去。精确上界由分裂三次式的根数给出，任意正余秩均能达到，全部命中域的补扩张可同时无分歧。[完整证明](results/R2258-the-sharp-cubic-bound-for-how-many-cyclic-fields-kill-one-usual-class.md)。

- **R2257（The orbit coefficients of every primitive original mark have full-sized support and large energy near the top conductor）**。在全谱双循环域，任一本原标记的有理轨道表达都须用正比例的共轭。限 $p$ 幂分母时最小 $\ell^1$ 和 $\ell^2$ 代价分别为 $|G|p^b$、$\sqrt{|G|}p^b$ 量级，近顶导子上已有大谱能量。[完整证明](results/R2257-the-orbit-coefficients-of-every-primitive-original-mark-have-full-sized-support-and-large-energy-near-the-top-conductor.md)。

- **R2256（A forced cubic class above a vanishing cubic block and its single elliptic unit）**。充分大且在 $K(E[20])$ 完全分裂的 $p$ 上，基域平方与立方特征消失。未分歧线上二次与三次理想层差至多一，由一条椭圆单位的歧义类决定。非零 $\Sha[p]$ 强迫某条线有新三次普通类。[完整证明](results/R2256-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md)。

- **R2255（A reciprocal Hankel determinant of the original weights and the exact contribution of a multiple center）**。以同一组 $2D-1$ 个原权 $h^D q_{N/h}$ 作整 Hankel 行列式。在素数带上检出互反初面的首次数，固定素数深处的二阶斜率为 $(d-1)(t_*-d)$，同一归一化有理数在简单处趋于一、多重处趋于零。[完整证明](results/R2255-a-reciprocal-hankel-determinant-of-the-original-weights-and-the-exact-contribution-of-a-multiple-center.md)。

- **R2254（A conductor-weighted height bound for actual original marks at every tame inertia group）**。真实 Kummer 代表的多重惯性差分除去完整模 $M$ 后在各相关导子处落形式群，给出 $M^2(\sum\log(q)/e_q-C_E)$ 型高度下界。本原惯性商的循环限制还迫使独立标记逐个导子支付代价。[完整证明](results/R2254-a-conductor-weighted-height-bound-for-actual-original-marks-at-every-tame-inertia-group.md)。

- **R2253（How many cyclic subfields are needed for the first two old point norms?）**。在一族全谱双循环域中，限定实际点的有理角色支撑在至多 $k$ 条循环方向上，允许整个饱和点格。原两条点范数相对平凡范数的最大长度斜率，在 $k\le\delta$、$k=\delta+1$、$k\ge\delta+2$ 时依次为零、一、二。[完整证明](results/R2253-how-many-cyclic-subfields-are-needed-for-the-first-two-old-point-norms.md)。

- **R2252（Integral prescription of the two first tame blocks with disjoint conductors）**。两个驯方向的导子可取为不交，在实际常数块取整基之后，精确指定整线性行和二次交替块（模与行的楔积）。所有混合轴的补扩张均无分歧。[完整证明](results/R2252-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md)。

- **R2251（One actual orbit at several study primes, and the height carried by genuinely mixed characters）**。共同导子的一个真实 Heegner 轨道装入多个研究素数的全部正号标记。完整迹之和可删除所有混合角色，但同一代表点高度为 $O(M^2)$ 时必有角色同时涉及正比例的研究素数，这里 $M$ 是各阶数模的积。[完整证明](results/R2251-one-actual-orbit-at-several-study-primes-and-the-height-carried-by-genuinely-mixed-characters.md)。

- **R2250（Prime rescaling of the actual windows and a critical height upper bound for mass-one tests）**。正比例素数重标同时控制整个窗口到真实零点的距离。以总质量一的有理权把本原高度压至阶乘窗 $m^2\log m+O(m^2)$、最小公倍数窗 $(2+o(1))m^2$，保留 $19$ 的真读数。仍缺主常数的严格节省。[完整证明](results/R2250-prime-rescaling-of-the-actual-windows-and-a-critical-height-upper-bound-for-mass-one-tests.md)。

- **R2249（A single wild character and the square-character class groups of unramified strict lines）**。单除点域上一条严格线的全分裂未分歧循环域中，平方特征二次平移差为零的普通类群角色由紧支撑交替形式的正交补及至多一个野特征控制。首层维数恰是 $d-1$ 或 $d-2$，跳跃方向就是根。[完整证明](results/R2249-a-single-wild-character-and-the-square-character-class-groups-of-unramified-strict-lines.md)。

- **R2248（Simultaneous optimal cyclic point norms and a permutation of all divisible directions）**。同一双循环域的所有循环子域同时达到真实 Heegner 轨道最小指数和原通常主化最大值。原余秩正时每条 $p^n$ 轴的点范数恰是 $p^n M_F$，原余秩为二时可使循环方向与原可除群的满阶循环子群在每层一一对应，原有限约化部分仅损失固定 $w$ 层。[完整证明](results/R2248-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md)。

- **R2247（Three conjugate values in one division-point field recover every truncated usual primary group）**。在真正度 $p^m$ 的单点除点域中，以局部共同单位和三个共轭的二阶差分取出整个严格 Selmer 群。奇数 Smith 位恢复通常 $\Sha[p^m]$，相容根理想的普通类在非正规塔中逐层范数相容。[完整证明](results/R2247-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md)。

- **R2246（Two genuine local Heegner logarithms and the precision of every strict Newton moment）**。同一实际点的两处半局部对数保留全部严格标记。互素初始式次数为 $e,f$ 且 $e+f-1\le p-1$ 时，双对数商为 $\mathbf Z_p\oplus(\mathbf Z/p^B)^{ef-1}$，并得逐坐标 Newton 矩整除式。[完整证明](results/R2246-two-genuine-local-heegner-logarithms-and-the-precision-of-every-strict-newton-moment.md)。

- **R2245（An exterior-denominator-free logarithmic projector and the projective height cost of multiple native zeros）**。以本原化的正权比和截断对数消去外分母。固定 $19$ 保证非零，余有限处有中心多重零将迫使阶乘窗的本原高度至少 $m^2\log m-O(m^2)$。算出真乘子格行列式及有理旗标代价。[完整证明](results/R2245-an-exterior-denominator-free-logarithmic-projector-and-the-projective-height-cost-of-multiple-native-zeros.md)。

- **R2244（A full bicyclic Heegner spectrum and the triangular growth of the actual point index）**。同一双循环域中可使 R2243 的点轨道同时有全部非平凡角色。各轴深 $B$ 时，轨道在全部迹零点格中的指数赋值为 $B((\delta+1)(\delta+2)/2-1)+O_p(1)$，该主项也是全谱域的普遍下界。原通常主部有限恰当最小指数赋值有界，正余秩时至少 $5B-O_p(1)$。[完整证明](results/R2244-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md)。

- **R2243（All positive finite marks in one bicyclic Heegner orbit by the Smith filtration）**。按原 Selmer 提升滤过同时取二元 Veronese 笔。给两个变量半整数之间的正权，逐层分离原有限 Smith 因子，证明一条真实双循环 Heegner 迹的饱和轨道表示整个 $\operatorname{Sel}_{p^b}(E/\mathbf Q)$，包括全部有限约化类。大 $b$ 时各轴深 $b+w+\lfloor\log_p(d-1)\rfloor$，读数为固定总次至多 $d-1$ 的矩除以 $p^w$。[完整证明](results/R2243-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md)。

- **R2242（The third Smith exponent of one actual semilocal Heegner logarithm, and the spectra of its cyclic projections）**。严格标记注入真实点格的半局部对数商，完整 Smith 剖面有逐层下界。单轨道第三非零 Smith 指数小于目标深度可证有限，但在全谱时该指数自动够大。循环投影可按实际角色层数计价。[完整证明](results/R2242-the-third-smith-exponent-of-one-actual-semilocal-heegner-logarithm-and-the-spectra-of-its-cyclic-projections.md)。

- **R2241（A fixed division-point field bounds the whole usual primary by its virtual units and true capitulation）**。取 $P=(-6,3)$，用其度 $N=p^m$ 的单槽除点域 $J$ 的类群及真主化核上界 $|\Sha[N]|$。用全除点域 $J_0$ 上的严格虚单位给无附加因子的上界。首层 $V_p^0(J)=0$ 或 $\dim V_p^0(J_0)\le1$ 即证整个通常主部为零。[完整证明](results/R2241-a-fixed-division-point-field-bounds-the-whole-usual-primary-by-its-virtual-units-and-true-capitulation.md)。

- **R2240（A positive Hölder quotient of original weights for both usual primary sets and two-weight recovery of the central order）**。用 $m$ 个真实正权比构造 $0<H_m<1$。窗口中的非简单中心满足 $v_p H_m\ge m!$，单位值只出现在简单中心且在那里 $H_m\to 1$。另以两个正权恢复中央阶。若通常有限素数有限，则约分分母的对数至少为 $(1-o(1))Em$，可预先避开任意给定外区间。[完整证明](results/R2240-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md)。

- **R2239（Two independent original classes from one abelian point orbit cost the product of their orders）**。在阿贝尔域中，一条实际点轨道及其饱和若表示两条独立阶 $p^a,p^b$ 的原通常类，则 $p^{a+b}$ 必整除域次数。几何角色重数至多 $k$ 时，任意 $s>k$ 条独立类的长度和至多为群阶赋值的 $s-1$ 倍。循环域中一轨道可表示的全部标记长度至多为群阶赋值。[完整证明](results/R2239-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md)。

- **R2238（Arbitrary simultaneous quadratic blocks and two actual tame generators for the whole divisible group）**。零首行方向上的二次障碍的每个非零标量投影都有任意大秩。由有限域二次和可同时实现任意多变量二次块，特别在所有剩余维数上实现全正号及可除子空间的同一 Veronese 笔。两生成元驯域上的一条真实 Heegner 迹，恰用 $\delta+1$ 次的二元矩除去固定 $p^w$ 后读整个可除群。所需轴深 $b+w+\lfloor\log_p(\delta+1)\rfloor$。[完整证明](results/R2238-arbitrary-simultaneous-quadratic-blocks-and-two-actual-tame-generators-for-the-whole-divisible-group.md)。