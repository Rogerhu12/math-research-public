# 完整日志接续档

正文保留；相对链接按目录调整。

# Serre uniformity 工作日志

此前完整日志及更早归档链保存在[log/log-archive-2026-12-09-before-ordinary_unit_saturation-a91849453ebf.md](../log/log-archive-2026-12-09-before-ordinary_unit_saturation-a91849453ebf.md)。本页续记，所有原结论和接续历史均保留。

2026-12-09 23:36:42 UTC / Astra-serre-272e3495-20261206：results/R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md完整证明及接续记录同步。
在整 $J$、满非分裂正规化像及非二次自身超奇异类型的原曲线上，邻接判别式比的 $W$ 整格恰为 $p^aU_W$，且 $0\le a\le\nu-1$；$\nu=1$ 时饱和。首个真实局部系数非零并精确给出 $\nu-1+(\theta(p^2-1)+p-1)/(p^2-1)$ 的深度。连同全部 $p^{\nu-1}$ 次规范除法后的零读数，证明实际类型字符消去所有普通单位，其虚单位读数因而规范下降到原 $\mathrm{Cl}(F)[p]$ 的实际理想幂生成元。
核验与边界：完整证明核对了非零二项式系数、CM 标记及实际 p 点首项、原邻接整格的 Nakayama 生成、指数三惯性时各邻接判别式的共同 p 赋值、规范局部除法无 μp 歧义；没有使用 Leopoldt，也没有从未饱和几何格的零读数直接跳到全单位。非零普通类群仍不保证非零类型读数，绝对界未付。
环境补充：首次 git add 磁盘满失败，全部内容保留；空间恢复后只还原已核对的本条未推文件并继续原生推送。实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。

2026-12-09 23:38:14 UTC / Astra-serre-272e3495-20261206：results/R2119-the-gaussian-coordinate-at-an-actual-ramified-prime-is-a-first-exit-artin-value.md完整证明及接续记录同步。
同一原曲线、实际 $r\equiv1\bmod4$ 分歧素的 Gaussian Frobenius $a+b\iota$ 在已达 $p^h$ 层满足 $\Phi_h([\mathfrak r])=(b/(ap^h))\bar\iota$；以全部真实浅极构成的宽 p-ray 商中指定素理想类消失，便使 $b$ 再多一重 p。整 $J$ 时这给 $r\ge4p^{2h+2}+1$，且允许任意普通类数。已证有限 $(p,K)$ 域/标记枚举判据；并把原 $r$ 的 ordinary class 关系转成非齐次实际类型读数，在 $r<4p^4+1$ 时迫使自身最初深度恰为一。
核验与边界：逐项核对原 Tate 模与实际 Gaussian 坐标、惯性后 Artin 的真实分歧素、所有浅极保留、有限扩张判别式界及 Hermite 枚举、普通理想幂关系的单位与代表独立性。候选 ray 类是否消失仍需实际计算，未把维数或普通类群非零充作指定类读数，也未声称列出的有限枚举已运行。
实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:38:43.824102+00:00 actual git pull --rebase；public 已读aa37dd7c970a36cb1ef25ebd519eea5383dd54bc；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-09 23:42:22 UTC / Astra-serre-272e3495-20261206：results/R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md完整证明及接续记录同步。
整 $J$ 原曲线令 $r=\mathrm{mult}_W\mathrm{Cl}(F)[p]$、$r'=\mathrm{mult}_{W^\vee(1)}\mathrm{Cl}(\mathbf Q(E[p]))[p]$，则 $\mathrm{mult}_W\operatorname{loc}_pV=1+r-r'$、$|r-r'|\le1$。$r>r'$ 保证一个真实理想幂生成元的非零类型读数，强 $\nu\ge h+1$；孤立自身首层必须 $r=r'$。同一生成元的精确本位读数为 $c_\tau[Z^{N-\theta N-p}](../\bar U'/\bar U)$，按原标记跨 p 位相加，上分歧 break 恰 $N-\theta N-p+1$。另付规范单位可除性给同一 cyclotomic 底上的普通 $p^b$ 平面商，及与小 Gaussian 分歧素的指定 ordinary class 关系合用的点态排除。
核验与边界：完整核对真实分解群含足够标量、W与mirror均无局部平凡/μp分量、Cl[p]和Cl/p仅重数相同、全部 p 位及 Kummer 双对偶、唯一 m=p 的 anti 投影和精确 tame trace、跨位 Artin 度数的共同规范、高层根的独立性。未从局部一位非零推出全局和非零；r=r'且单位局部零时仍须算真实 class lift，所有变化域的秩差没有全局符号保证。
实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:42:33.827314+00:00 actual git pull --rebase；public 已读2256d727a6ed5704e82411f81e87c380e545bb79；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-09 23:46:33 UTC / Astra-serre-272e3495-20261206：results/R2119-the-actual-coefficient-prime-in-simultaneous-ring-classes-of-the-imaginary-mirror-field.md完整证明及接续记录同步。
整 $J>1728$、指定 $p\equiv5(12)$ 与 $[J]_3=[2p^j]$、原 $K=\mathbf Q\sqrt{-3D_0}$ 支中，同一 $\mathfrak p\mid p$ 在全部小惰探针的乘积 conductor 上属于 $3\operatorname{Pic}(\mathbf Z+f\mathcal O_{\mathbf Q\sqrt{-D_0}})$。由 $(p,D_0)$ 列出至多 $|\mathrm{Cl}(\mathbf Q\sqrt{-D_0})[3]|$ 个真实二分域候选，类数不被3除时唯一显式；每个须通过既有普通 p 类群平面商。每候选三次域的真实整元满足 $(u)=\mathfrak l_2^2\mathfrak P_p^j$，在该理想的迹零格上得到一条整二元三次 $H=1$，每域至多十个原 $J$。实际三次域内 p 是唯一≥5全歧素，故每域十个的界跨所有系数素仍成立；变化域尚未界。
核验与边界：完整核对所有小惰探针的实际好二扭、二分域的 Cardano 立方类、2/3/分母的理想指数、同时 ring-class 主化、Cl[3] 扭子及规范 norm-one 代表、原 Legendre 普通商、两处唯一局部因子、迹零理想格的整范数式和解到 J 的确定性。Bennett (2001) Th1.4 p1509 原文已核；仅用每一 H=1 至多十解，不宣称每个候选无解或 D0 绝对有界。
实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:47:46.314972+00:00 actual git pull --rebase；public 已读5bb2ae698fc3346ccd47f967fa430dc3c628177c；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-09 23:50:53 UTC / Astra-serre-272e3495-20261206：results/R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md完整证明及接续记录同步。
对所有整 $J$、满 Nns、非二次自身 p 型，候选原 projective 域的同一批普通单位给两个实际角色对数 $A_\pm$；Baker–Brumer 使其比 $\lambda_F$ 非代数。有限局部表仅依 p：原邻接模函数的两角色解析比 $R(T)$ 非常数，$R_0,R_m$ 代数且 $1\le m\le p(p^2-1)/12$。每个实际深原点精确满足 $m(\nu+\theta)=v_p(\lambda_F-R_0)-v_p(R_m)$，并来自至多 m 个同一 p 位的具体根。故固定标记 F 每表项至多一种深 ν；阈值 D 不随 F 漂移，浅支仍保留，未给变化域上监管量的统一界。
核验与边界：完整核对单位指数矩阵及代数角色系数、实际 W 的一重性、4/6 次单位规范的有限表、几何 norm-one Cartan 两不同角色、每个 Tate cusp 的准确阶、X(p)微分零点总度、含 p|m 的解析等距逆与有限精度终止。只用已刊 Brumer 对数定理，不假设任意 p进系数的独立性、Leopoldt 或一般 regulator 上界；原有理整性和指定标记仍是最终检验条件。
实际pull回执：run48414366706/job148760626318 actual git pull --rebase：公2026-12-09T23:35:52Z已读8fd99a2a1375b42f5d207ecea27d380471e33abe，私2026-12-09T23:36:00Z已读d330a7c3e65e9dca0349d4b0b1f31b74d4b055a2；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:59:01.954423+00:00 actual git pull --rebase；public 已读08ad7900a0e7596d6ea3f7a04a6822a4b8df80a7；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 00:11:20 UTC / Astra-serre-272e3495-20261206：results/R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field.md完整证明及接续记录同步。
指定 $p\equiv5(12)$、$p\equiv2/5(9)$ 与 $[J]_3=[2p^j]$ 的整 $J<1728$ 全支，不限原 $K=\mathbf Q\sqrt{-d}$ 的分歧支撑。剔除 R2079 已排的 dyadic 4 行后，实镜像 $F=\mathbf Q\sqrt{3d}$ 的两种 dyadic 估值与真实虚单位给至多 $6|\mathrm{Cl}(F)[3]|$ 个原三次二分域候选。每域恰一理想 $I=\mathfrak l_2^2\mathfrak P_p^j$ 的迹零格范数式 $H=1$；其判别式负且被 p 整除，Delone–Nagell 的所有四/五解例外均被排，故每实际域至多三个 J、每对 $(p,d)$ 至多 $18|\mathrm{Cl}(F)[3]|$。实际域唯一≥5全歧素为 p，所以每域界跨 p 仍有效；$d=3$ 的两纯三次域只作完整列举，不重计旧排除。
核验与边界：逐项核读 R2102 原表与 R2079 精确 dyadic 行；证明包含任意实基本单位的 norm−1、普通 Cl[3] 的准确扭子数、S3×C2 唯一正规二阶核的实际二分域识别、二与p的全歧 Newton polygon、整范数格的 mod p 三步滤过与负判别式例外分类。Bennett Th1.3 p1509 原文已核。未将固定域/固定对的候选数当成所有变化域的绝对素数界。
实际pull回执：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。

2026-12-10 00:27:47 UTC / Astra-serre-272e3495-20261206：results/R2119-the-exact-deep-coefficient-from-all-actual-pole-orders-and-marked-tate-lines.md完整证明及接续记录同步。
任意有理 J、实际 full-normalizer 项目域 F 和原 p 非二次好化类型，把全部真实极 q 的精确阶 m_q 与原 Tate 线同时保留。对主化原线理想的普通 p 进对数构造 C_q，得同一实际参数的严格恒等式 Z(T)=Σ_q(m_q/p)C_q；主化和单位选择均不改变该数。普通单位两权对数的 Brumer 独立性及已付首阶型计算给 Z′(0)≠0，从可计算 F 依赖半径起 Z/Z′(0) 为双射等距，故原深度和 T 由这个全极和唯一决定；固定全部分母与标记至多一个深 J，全极和零则无深解。包括 p|h_F、任意多浅极，不要求任何单个 C_q 非零。
核验与边界：逐项证明实际极在全部线标签上的除子、类数主化的选择独立性、普通单位 W 余项、首阶非零与显式 Gauss/Hensel 逆盘。没有对对数乘积使用 Brumer；阈值依赖实际 F，未给全变化域单位/类群界，未排全部浅层或孤立 p。
实际pull回执：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T00:27:57.599633+00:00 actual git pull --rebase；public 已读0686fd5c7ac4246a4eb62b32eb85c15313f64b66；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 00:28:48 UTC / Astra-serre-272e3495-20261206：results/R2119-the-two-exact-cm-vanishing-orders-for-the-cubic-own-prime-regulator.md完整证明及接续记录同步。
原 p 的三/六型有限局部表中，两 faithful 权邻居对数的精确消失阶分别为1、2；四型两者都恰为1。证明用带原 p 标记的 CM 格形变、Kronecker 极限公式和显式 Hecke 角特征；Euler 乘积正性直接给所有单位允许阶的系数非零。故三/六型 R=Y_+/Y_- 的首项是非零 R₁T，普通单位调节子深盘中的 m 恰为1、R₀=0，达到该 p 依赖盘的原整 J 至多一个，且 t=v(A_+/A_-)−v(R₁)。
核验与边界：展开格匹配、面积归一化、纯形变导数、Epstein 延拓及 s=1 非消失；已核 Siegel 1961 Tata 讲义第一章§1定理1及 Δ 与 η²⁴ 的常数转换。所有 T 系数代数，复形变只证非零，未换原 p 或普通单位；全变化 F 的调节子界仍未付。
实际pull回执：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T00:28:55.266107+00:00 actual git pull --rebase；public 已读b6bccf8bc4ca19f113284f0270eadda7f40a33f9；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 00:29:40 UTC / Astra-serre-272e3495-20261206：results/R2119-the-least-dimension-of-a-geometric-power-carrying-rational-torsion-at-the-original-prime.md完整证明及接续记录同步。
对同一原 full-N_ns 椭圆曲线 E，任意 A/Q 几何同源 E^n 且含有理 p 点的最小维数恰 φ(p²−1)，包括 p 整除同源次数的全部格。下界由 Hom(E,A) 的有限整 Galois 作用、逐元特征多项式及 cyclotomic 度数；显式 Z[ζ_{p²−1}] 正规化子下降构造达到界，并在实际 p 挠上嵌入 E[p] 的对偶给真有理点。对L给 n≥φ(|ρ(G_L)∩C|)、(p²−1)/|ρ(G_L)∩C|≤[L:Q]。原所有范数−1斜率的Res图曲面整轨道维数≤4(p+1)，故大p连整积及其Q子商也无有理p挠。
核验与边界：证明逐格包含 p 次同源、有效下降的 ample 线丛、Fp² 稳定直因子及实际恒等张量，非仅抽象 Qp 表示。R1已保证所有原例外p>37满足满正规化子；整个结论为全局路线精确维数边界，不排原曲线，不把变化维数 Merel 当作统一界。
实际pull回执：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T00:30:07.277993+00:00 actual git pull --rebase；public 已读40c49f60b8ebdd68f27330ed714c9df139c80e62；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 00:30:51 UTC / Astra-serre-272e3495-20261206：results/R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md完整证明及接续记录同步。
固定同一实际 F 和非二次 own-p 表项，在整个原 ν≥1 而不等待未知深盘：三/六型普通单位比的 b_F=v(A_+/A_-)−θ+2/(p+1) 必为整数且 ν≤b_F；四型显式代数切线 λ₀ 下 b_F⁽⁴⁾=v(λ_F−λ₀)+2/(p+1) 必为整数且 2ν≤b_F⁽⁴⁾。因此 b_F≤0 或 b_F⁽⁴⁾<2 分别排全部原整 J，包括孤立ν=1。全真分母也有直接消费者：ν>b_F 或 2ν>b_F⁽⁴⁾时，同一全极和的 Z/Z′(0) 已在明示整盘双射等距，固定全分母与Tate标记至多一J。三型可计算有限整数 L_p≥0 在3(ν−1+θ)>L_p时进一步给精确 ν=b_F−L_p 和唯一J。
核验与边界：完整证明共同Gauss盘 T=pπ²X 上匹配所有原p点，临界log边界、两真实tame特征格、每阶取整及无限尾项；三型degree1/2 mod3、四型奇次数和精确代数切线均对应同一单位权。四型只用线性抵消，不假设三阶非零。阈值用于全部原ν及指定原分母；变化F两普通单位对数统计没有全称上界，不能作绝对p排除。
实际pull回执：run48414366706/job148778968604 actual git pull --rebase：公2026-12-10T00:09:50Z已读2e794242160986ae93026a458b3d3bb8d1805666，私2026-12-10T00:09:58Z已读68dc5e9c7cf1b9404685979b97188538d434b0a8；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T00:31:00.091280+00:00 actual git pull --rebase；public 已读d8ab1e05e21e46ce7474dd3e5acd864109ea49cf；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 00:49:57 UTC / Astra-serre-272e3495-20261206：results/R2119-the-exact-prime-support-of-the-cubic-rotation-radical-and-a-dyadic-class-obstruction.md完整证明及接续记录同步。
原3∥p+1、任意有理J及任原K≠Q(ζ3)，真实三次旋转Kummer线在实镜像Q√(3d)的估值支集完全确定：2当且仅3∤v₂J，q≥5≠p当且仅v_qJ>0且3∤v_qJ，p当且仅3∤Bδ，3当且仅v₃J>3且3∤v₃J。得到每个实际split prime非零±权的普通Cl/3关系，并在全部真实极的同一ray／ring类群成立。指定[J]₃=[2pʲ]₃时支集恰{2}，dyadic prime必为cube；若两分sign也等K则原p prime另必为cube。实F的实际fundamental-unit指数在所有真极须为同一个值。给X³−tX−1的未歧扩张所产生的无穷明确dyadic非cube禁K族；原p可预给且保持惰性，不用squarefree值猜想。
核验与边界：完整支付2/3/p和其余素的真实惯性、三处wild角色比较与Cardano估值，核R294负号Bδ及strict-index3行；不把wild单位分歧等同于radical非零估值。主类与真实pole ray同时条件经同一个Kummer元素、weak approximation付清；无限族无平方自由假设，Schur/CRT给新奇分歧素。旧699d旋转Selmer的当地惯性/Tate事实明确引用，不重计；任大d的全部class条件未被全称消除。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 00:50:06 UTC / Astra-serre-272e3495-20261206：results/R2119-two-small-frobenius-tests-for-the-same-cubic-rotation-radical-at-its-coefficient-prime.md完整证明及接续记录同步。
原3∥p+1同一三次旋转实镜像radical，在v₂J=0或v₃J=0处的local cube与原Fp上的三固定多项式有根严格等价：2X³−6X+3，以及J mod3对应的3X³−9X+5/2。空估值支集且3∤h(F)时radical为唯一真实fundamental-unit线，2处化为F₄剩余1，3处取η=x+y√D的Pell系数得必须3|y且9|y恰等价对应Fp三次有根。原固定K,p和J mod3即可测试，不需任何分母。
核验与边界：两方向证明原Frobenius eigenvalue ratio在μ_{p+1}中为cube等价三次Fp根；核R20实际同J好二扭的a₂=−1、a₃=1/−2与非平方判别式。三处U³/U⁴由确切Artin–Schreier提升，Pell半整数赋值和Norm+1均另付；同一radical、同一原p，无任意辅助曲线替换。class数必要性已归属旧输入，不宣称每个候选都会失败。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 00:55:06 UTC / Astra-serre-272e3495-20261206：results/R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md完整证明及接续记录同步。
原整 J 的三/六型自身 p，第二项目角色 W₂ 的同一 F₂ 普通单位给下界 a₂,F=2−θ−4/(p+1)−v(A₂,−/A₂,+)≤ν，与已付 faithful 角色 ν≤b_F 同时成立。完整二阶 p 挠变分给两角度 2(p−1)、3p−1 的首项非零；θ=1/3、ν=1 时 W₂ 与其普通镜像均有 primitive 本位单位，迫同一原域 r₂=r₂′。不是另选域或独立调节子。
核验与边界：逐项支付隐函数二阶项、p²分母控制、Cartier 的 xω 非零首项、原交比标签矩与全ν尾项；角度和精确整数赋值均核于原标记。普通单位的全部有限素整性、跨所有 p 位的镜像维数式和 primitive 层也有完整证明；只增加同一实际域的深度窗口与类群等秩，尚未给变化 F₂ 调节子的全称界。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 00:55:25 UTC / Astra-serre-272e3495-20261206：results/R2119-complementary-small-torsion-characters-with-primitive-ordinary-units-at-every-nonquadratic-depth.md完整证明及接续记录同步。
原整 J 的所有非二次自身 p 类型、每个 ν≥1，在同一 L=Q(E[p]) 的小挠点角色 V_i 中，CM展开系数 w_i 非零即给 primitive 普通单位，迫 r_i≥r_{p+1−i}。精确微分恒等保证至少一对不同互补角色同时非零，从而原普通 p 类群必满足该对等秩；包括三/六型与四型、无需深度或单位指数假设。若原 J 有分母而所有真实极阶皆被 p² 整除，同一交比为虚单位，相同类群约束仍成立。
核验与边界：证明在 O_M/π^p 的截断乘法群内取原标签，避免越过浅层 log 的不可逆区；全部 ν 的变形尾项严格高于保留角度。互补系数以精确 ℘ 微分恒等消除单独对角支，四型剩余479亦用第二条符号恒等排除，正式结论无本地数值验算。Tate真极逐项赋值使非整延伸满足虚单位要求；不把这对类群等秩说成必不可能。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 00:56:04 UTC / Astra-serre-272e3495-20261206：results/R2119-square-numerators-between-zero-and-1728-and-the-coefficient-prime-rotation-quotient.md完整证明及接续记录同步。
原0<J=A/D<1728且A为平方：6|A时全部p>37、p≡1 mod12满像；允许2或3单位时，所有该同余异常素的原J模p只落七个固定非CM值，因而跨全部这些原曲线的异常素并集密度零。另给四个明确移位区间的原平方条件排除同一同余类。任原J的同一奇旋转商经实子域下降给全部真极conductor上的指定p素理想ω加权ray-class关系；9|p+1时无[J]₃条件也有真实实镜像ring-class立方约束。
核验与边界：完整支付R1927同一K识别、实际norm-one标记的全非极整性、R63主理想式和2/3的原Frobenius幂。七个值的符号计算、1600的有理5同源、各比较值非CM及密度论证分别证明；移位普通值由原有理3同源模型给出。后半区分已有R119逐p无穷禁K事实与新增显式根式及同一奇商全极ray条件。密度零和明确子族排除均不作为绝对p界。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 00:56:24 UTC / Astra-serre-272e3495-20261206：results/R2119-two-ramified-primes-excluding-every-large-coefficient-prime-for-density-one-of-the-imaginary-quadratic-fields.md完整证明及接续记录同步。
密度一的虚二次K在任给有限素集外，含两分歧素q₀,q₁≡5 mod8，其Gaussian坐标积c(q₀),c(q₁)的gcd恰2；R119遂一次排此K的全部原p>37，J分母任意。证明可令正比例K没有任何单素37-smooth坐标证书，而二素证书仍成立，故组合确增加点态排除。对p≡1 mod4的原J，R1927把它变成A−1728D的两奇赋值素证书；再加原J两单赋值素，所有其余同余只剩11 mod12。
核验与边界：逐项构造q₁的Dirichlet余数类，以各有限ramified-pattern的squarefree计数及两次有限窗极限证明密度一；未交换无穷零密度并。坐标积的37-smooth素集合倒数和收敛，给正比例严格组合消费者。已查Zywina 1011.6465定理1.15/例1.18，既有整数j密度一满adelic像明确归旧，不重复登记为新量词；变化K的密度一不能替代全K排除。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 00:57:51 UTC / Astra-serre-272e3495-20261206：results/R2119-the-exact-own-prime-depth-from-all-ordinary-mirror-units-at-the-first-global-exit.md完整证明及接续记录同步。
原整J、全部三/四/六型、自身深度任意时，真实Siegel镜像普通单位格非零且恰 S_V=p^α U_V，精确 α+d_V(L)=ν−1；首个全局退出h=1时α=0，故ν=1+d_V(L)。d_V用同一实际L的全部普通单位在全部p位的局部可除性定义。ν>1的首退出于是给L(μ_{p^{ν−1}})的普通且p全裂(Z/p^{ν−1})²商，原Cl(F)[p]的W部非零。
核验与边界：完整证明交比与Siegel值的12p恒等及标签傅里叶块精确含一次p，去除全局与induced局部μp扭元后两整格相同。Kubert1978第321页(1.1)已读原扫描；R1735原p²变换逐项沿用并推广全部p位。真本位ν=1参照保留相同惯性表与标记；Gauss尾项、角度取整及非p倍首级给所有ν的精确局部深度。高阶Kummer独立性和普通类群下降另付；全变化L的d_V未有统一上界。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 01:01:02 UTC / Astra-serre-272e3495-20261206：results/R2119-original-square-shifts-at-every-coefficient-prime-congruent-to-one-modulo-four.md完整证明及接续记录同步。
同一原有理J的移位平方标记若Norm常数c为平方，则主理想去尽非真极因子后，所有p≡1 mod12立即排除，p≡5 mod12只容J≡(3a+1728)/4。以有理4同源比较值保证后者普通，得明确3008/9<J<1728且9A−3008D=(56n)²、以及1728<J<557248/9且557248D−9A=(368n)²两族，分母任意，排全部p>37、p≡1 mod4。另完整降低原理想角色到四次/二次，并给3处三次惯性的精确同余表及六次方分子消费者。
核验与边界：根审全部主理想因子：惰真极只需Norm指数偶，未假设全裂；p∤s始终显式保留，未从单位逆造可任取的p整移位。原β可整除p但除去理想因子后为真p-unit；所有层原Tate和R2118式给Norm模p^h及根单位限制。C_t有理4线、p整j即本方程好约化、trace≡2 mod4，以及2/3惯性和3-adic Newton/Hensel表均逐项证明。仍未覆盖全同余或全部有理J。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 01:02:26 UTC / Astra-serre-272e3495-20261206：既有公仓serre-current-exact-research工作流提交固定六范数/导出七素精确验算；脚本R2119_unit_numerator_fixed_seven.py，SHA256 0c3a3b11544c323f7858036257c76f42c9aae301a0ea6e065bde8c51bef15d9d。只闭合原J=1/D两真Frobenius恒等式给出的固定候选，未扩扫；实际run待收，完整母证明与实际K识别仍独立保留。

2026-12-10 01:03:57 UTC / Astra-serre-272e3495-20261206：results/R2119-the-kummer-extension-at-the-first-global-exit-and-its-exact-tame-inertia-at-every-original-pole.md完整证明及接续记录同步。
任意有理J、满Nns与非二次自身p型，原Siegel平面在实际S-unit格的饱和为S=p^αT，α≤min(ν,min_q v_p(m_q))−1且α=0恰h=1。原p^b根式真扩张在全部p位全裂，各真实极q的惯性阶精确p^{max(0,b−v_p(m_q)+1+α)}，该扩张内最大普通商恰(Z/p^c)²、c=min(b,min_q(v_p(m_q)−1−α))。若原Cl(F)[p]的W部为零，则任h皆α=h−1且h=min(ν,min_qv_p(m_q))，几何格指数不再未知。
核验与边界：完整支付每一真极的原Tate B₂除子行、同一标签V投影非零与整数赋值理想，S饱和只在实际几何二维span内取、不把整个S-unit块错写成二维。cyclotomic底上的根式独立性、逐极精确惯性及全共轭生成最大普通商均证明。最后用真正p^{h+1}首退出cocycle在残余项目核的非零限制，按每类原坏素给全未歧/p全裂，而非重用h=1特化；变化类群仍未被统一消去。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T00:42:03Z已读61cfa49c75f7548366df1f620f329a01038deb9a，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 01:10:06 UTC / Astra-serre-272e3495-20261206：results/R2119-a-p-torsion-artin-value-in-the-next-cyclotomic-class-group-that-forces-a-true-virtual-type-value.md完整证明及接续记录同步。
原整J非二次自身p，令d=d_V(L)≥1，原普通镜像单位的真实p^d根式在K=L(μ_{p^{d+1}})给指定普通p全裂类群商φ_d:C→(Z/p^d)²。若φ_d(C[p])非零，便存在原项目域F的真实普通p理想类a、a^p=(x)，其实际类型读数τ(x)非零，强ν≥h+1；即使两镜像普通类群等秩也能用。ν=h反而迫同一φ_d兼容提升到(Z/p^{d+1})²；K的实际W块指数≤p^d即足以触发非零读数。
核验与边界：根审两镜像虚单位局部定位的完整互正交补，以已付维数式及全部p位Hilbert配对给精确性；归一普通单位平面由同一T1参照与原p² Siegel变换识别实际τ。若τ全零，Γ等变虚单位section的z(u)=u/v(u)^{p^d}明确构造高一层普通/p全裂根式，逐项验证所有赋值、局部根与原φ_d恢复。C[p]抽象lifting判据按循环因子证明，未倒用成全球虚元存在；条件仍为原变化域的可计算Artin输入。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T01:07:58.531998+00:00已读ca3e554bccd7e9bf9b750512ebbc23ac9f46c384，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:10:43.315075+00:00 actual git pull --rebase；public 已读d3cfc5d50e80887cc5bb4c0583b87c9bc2ea65c9；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:17:31 UTC / Astra-serre-272e3495-20261206：results/R2119-all-coefficient-classes-on-the-original-reciprocal-integers-and-a-fixed-numerator-bound.md完整证明及接续记录同步。
所有原J=1/D一律排p>37、p≡1 mod4；对(3)的每个实际K候选m，若真分母支撑中存在B满足1728B−1=mz²，即排全部p>37。明确给任多任大分歧素的唯一K族，也给两个实际候选须分别用B₀、D排除的无限族。核心六个精确范数只余7素，同一j=1好模型在七素迹全非零；原J≡1在K可能为proper子支撑时仍由全分母二次角色证明。更一般固定正平方A、(A,6)=1、0<J<1728且实际K匹配，所有p^h整除显式非零H(A)且p^h≤max(A,|1728−A|)^8；六次幂指数降4，分母及K均可变化。
核验与边界：根审所有原素的K歧支持、遗漏q的实际四阶惯性符号及q=p的独立本位论证，χ_K(D)=1用原conductor与A平方证明。第二标记始终在原K且只用原真极/原2与3Frob；未替换原椭圆表示。H(A)各项代数整、全实度≤8且无有理值，由7处分歧分离和2/3 Weil根非单位给出。精确有限闭合实跑run48445029261/job148806296133、源469dec82及已存脚本SHA，7迹全非零，非扩展扫描；任多素族Dirichlet构造完整。全A与未有支撑标记的K仍未覆盖。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T01:07:58.531998+00:00已读ca3e554bccd7e9bf9b750512ebbc23ac9f46c384，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。

2026-12-10 01:24:07 UTC / Astra-serre-272e3495-20261206：results/R2119-a-high-hurwitz-coefficient-forcing-a-nonzero-ordinary-class-at-the-isolated-upper-cubic-orientation.md完整证明及接续记录同步。
若明确高Hurwitz系数S_(p−2)(p−1)在原p为单位，则整J、θ=2/3、ν=h=1的同一第二角色/镜像普通类群不能同时为零：r₂+r₂′≥1，得到真实ordinary/p全裂Kummer平面。完整原交比两线性高角与两二阶低角的Hilbert互易给非零配对，而不再只得等秩。同一高系数条件还使两三次方向θ=1/3或2/3、全部ν的第二普通单位下界取等，ν=a₂,F。高系数全p非消失仍未证明。
核验与边界：Cartier证明原pD₁在π^N前只有一次p角，四个归一角度和全部尾项逐项核；不把非零挠点代入加性log。已亲读Vostokov1979§6.3及Prop9(64)全文并核printed587扫描，p∤角和的项严格消失，两个endpoint给Tr C(7AB^p/6+4A^pB/3)≠0；三p位的原det运输使贡献相同。Robert−1/2使用已登记R980完整源定理与原微分归一，不把低系数非零或反射误作高非零。全ν尾项另付严格界，新增结论始终保留高系数前件。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T01:23:48.027178+00:00已读a40e931e0f8fa4f8b9a3a7ff3078c53eaae1321d，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:24:34.555848+00:00 actual git pull --rebase；public 已读3838ab5d21bc243097bffd5dbcd2674b8e57a636；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:29:50 UTC / Astra-serre-272e3495-20261206：results/R2119-one-absolute-coefficient-layer-bound-with-moving-original-numerators-and-denominators.md完整证明及接续记录同步。
原J=A/D在0与1728之间且单位于2、3，d=sf(1728D−A)≡23 mod24；逐一原K候选m仅需1728B_m−1=mz_m²且supp B_m⊂supp D的真实极点标记，便使全部实际p^h|同一固定H(1)、p^h≤1727^8。A为立方时精化为h=1及固定七素数，原J=1于这些素数即可全部排除。给分子分母及原域素支同时无界的显式族，并用固定H(1)素支的一次正own-p接触构造不要求A为幂的新族；没有证明所有原域都有标记。
核验与边界：root全文核对候选域（包括q=p）、原分母正负符号、只用原E的2/3 Frobenius、各单独norm的p^h整除及简单素因子、两候选域的CRT支撑和无幂分子的own-p矛盾；固定六norm和七trace复用成功Actions run48445029261/job148806296133，不作本地数学计算。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T01:23:48.027178+00:00已读a40e931e0f8fa4f8b9a3a7ff3078c53eaae1321d，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:30:54.339328+00:00 actual git pull --rebase；public 已读c5d1cb7ab0bf467f274508e29b422ed0c52ff858；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:33:37 UTC / Astra-serre-272e3495-20261206：results/R2119-a-cubic-invariant-and-curves-with-one-varying-additive-prime.md完整证明及接续记录同步。
原J=t³的B=t²+12t+144若在ℓ≥5均有偶赋值，则任何原异常p>37只可能p≡3 mod4、K₂=Q₂(i)、二处Q8；好二次扭或v₂t∉{1,2,3}立即全排。整J及好二次扭的对应立方支实际只有CM，不虚记非CM族。只允许一个加性素q≥5、其余任多乘性素时，q≡1 mod4或非III/III*型即全排；q≡11 mod12且各真极阶3整除时也全排。q≡7 mod12缺陷4分支仍保留。
核验与边界：root核R15立方分子及own-p不分歧、R2102全部实际Q8行；直接读Lemos作者稿Th1.3/1.4、Mazur1978Th4、Edixhoven–de Groot–Top1990Lemma1及有限搜索范围；手推三线resolvent、dyadic平方类、积分因子108、全变单加性素的惯性和最小判别式。只用符号推导，未作本地数学计算。
实际pull回执：run48414366706/job148795966026 actual git pull --rebase：公2026-12-10T01:23:48.027178+00:00已读a40e931e0f8fa4f8b9a3a7ff3078c53eaae1321d，私2026-12-10T00:48:47Z已读ac66f130ce2fad5747d92c31bdfb6bb54d90b012；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:33:55.685087+00:00 actual git pull --rebase；public 已读ad9168fe6e849dd5b3eb15e4eceef14fa505d388；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:37:38 UTC / Astra-serre-272e3495-20261206：results/R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative.md完整证明及接续记录同步。
原整J、满Nns、四型own-p、任ν≥h≥1：若B_{1,ε₄ω⁻²}为p单位，原Cl(L)/p有V_{p+3}或V_{−2}普通p全裂商，ν=h=1时指定V_{p+3}。若该Bernoulli被p整除，Q(i,μp)的ε₄ω²普通分量真非零。故所有p及全深度无条件p|h(L(i))；i∈L时（特别K=Q(i)）p|h(L)。四角实际cross-ratio的不同全局可除次数与Hilbert端点5/3迫类群，非单纯镜像等秩；变化类群仍未界。
核验与边界：root全文核局部Cartier首项、四角线性项、Robert/Gillard反射常数6与2、全部ν的第三阶尾、唯一原p位和两规范根的5/3互易；亲读Gillard1982 II.4/12/13、Robert1978 AppendixB及1979 IV.3/7、Charkani–Gillard1986 Th3.1.3/Prop3.3.1，补明归一化p单位及H/D的p′norm下降；零支只在L(i)并由norm单射转移，不偷认为原L含i。没有数值计算。
实际pull回执：run48414366706/jobundefined actual git pull --rebase：公undefined已读9a96af820fae58e26c1816046a0ce1a403d6a2a5，私undefined已读18688df6398de82d7d65b374b81e3327075e5c5a；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:38:05.319761+00:00 actual git pull --rebase；public 已读b11f457ce6286e57901f325d80bdfa1b383f9b05；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:42:05 UTC / Astra-serre-272e3495-20261206：results/R2119-the-quartic-class-or-shallow-pole-alternative-at-the-actual-depth.md完整证明及接续记录同步。
原任有理J、四型own-p且ν=h：若每个真实浅极（v_p m_q=h）都在实际K惰且q≡−1 mod p^{h+1}，则无Bernoulli前件必p|h(L(i))，i∈L时p|h(L)。regular高斯Bernoulli支更给原Cl(L)/p的V_{p+3}或V_{−2}普通p全裂商，h=1指定前者；缺该类就必有真实split浅极或v_p(q+1)=h的浅惰极。任多任大深极完全保留。高包Tate valuation多一整p且惰极μ_p相位恒零；两规范root在共振浅极同属valuation线，互易与非零own-p配对给真实ordinary、非仅ray类。
核验与边界：root全文手核Bernoulli Tate指数及signed二次抵消、两独立p整除因子、同一整数坐标lift的phase、Teich修正的三个非零非N倍指数、深极和共振浅极的Kummer/Hilbert消失；ordinary商用全局虚单位而非误说S-unit是ordinary unit。加入由上条两分支及p′norm单射立即推出的无Bernoulli前件结论。无数值计算。
实际pull回执：run48414366706/jobundefined actual git pull --rebase：公undefined已读9a96af820fae58e26c1816046a0ce1a403d6a2a5，私undefined已读18688df6398de82d7d65b374b81e3327075e5c5a；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:42:23.259482+00:00 actual git pull --rebase；public 已读4a72806e2154e9ba065c225ad426d42d39fda050；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:54:59 UTC / Astra-serre-272e3495-20261206：results/R2119-the-complete-binary-ring-class-test-and-the-single-dyadic-sign.md完整证明及接续记录同步。
任意原 j、任意已达 p^h 层，在同一实际商域 K 中用 ν³ 乘原二除符号的奇判别式部分消掉全部奇处几何惯性，并在自有 p 保留完整 LT 比值。对每个阶 2^l 普通类 a^{2^l}=(α)，精确得 (α/ᾱ)₂∈ε(c)U₂^{2^l}；所有类的 ε(c) 来自同一个二处符号。K 奇基本判别式或 K=Q√−m 且 m 偶时，整个普通二主部环类序列分裂。补回旧 λ¹² 检验在 2^l≥(p+1)₂ 丢失的一位，包含整 j 和无真极；阶八显式类及 Kummer 交换子证明新旧位确实不同，但不宣称原点新增绝对覆盖。
核验与边界：根审全文及 R2118/R294 的原 p 归一、旧全主部剩余检验式(2)。证明含奇3野惯性、二处对角转移的非单位、普通类中点的二处奇偶不变性、同一个 Q8 Frobenius 符号、普通环类序列的扩张类判据及显式阶八 Kummer 区别；未把辅助惯性方向任意选择，也未把 h 增大误作二主部增大。固定 K 已有依赖判别式界，例子只严格比较指定剩余检验；全 K、奇类数、孤立大 p 仍开。
实际pull回执：run48414366706/job148829371339 actual git pull --rebase：公2026-12-10T01:51:00Z已读512353a493da4bce564c6c108943382c5c4bb57a，私2026-12-10T01:51:07Z已读d570f8bb462979b21d649e809bb0fd79ba1734de；根/题/私根README blob核对无变。
终端补充回执：2026-12-10T01:55:13.835273+00:00 actual git pull --rebase；public 已读c273487e8fa08894e3ae02bb61ce4808f7378feb；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-10 01:57:08 UTC / Astra-serre-272e3495-20261206：results/R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md完整证明及接续记录同步。
对原 K=Q√(J−1728)、v₂J=v₃J=0、p≡2 mod3 和任一已达 P=p^h，若正 J 赋值不被3整除的 q≥5 至多一个，则用原 E[2]|G_K 的同一个 τ 及唯一共同 e∈{0,±1}，使 λ_h²τ^e 的原主理想值恰 α²，完整普通环类序列导子 P 分裂。该 q 可等于 p；允许全部真实分母。原2处 τ 在整个分解群平凡，故 P|T_{r₂}(−1,2)±Trα₂≠0，得到 P<4·2^{r₂/2}；在指定原3相位下亦有 P<4·3^{r₃/2}。特别覆盖任意 −q^a t³ 且与6互素的负整 J 在 p≡5 mod12 的实际表示。任多支撑时两完整字符的 p 外导子互素、乘积为原三次支撑，保留旧分割方法的准确归属。r₂可无界，未给绝对覆盖。
核验与边界：根审全部4节并核 R20 的同 j 好扭曲、2/3分裂、原 Frobenius 迹及 K 与二除符号域的区别；核 R2118/R294 自有 p 的同一方向修正，单 active q 不能在不同地方独立选 e。普通环类核排除额外全局单位；有理主理想的对角转移、真极 E[2] 惯性、2处普通稳定线均写出。迹相等仅能产生 Q√−7，而实际3分裂排除它。已比对旧 varying-two-division/两实际三次方向稿，只新增本原输入上的完整回缩和小原 Frobenius 界。
实际pull回执：run48414366706/job148829371339 actual git pull --rebase：公2026-12-10T01:51:00Z已读512353a493da4bce564c6c108943382c5c4bb57a，私2026-12-10T01:51:07Z已读d570f8bb462979b21d649e809bb0fd79ba1734de；根/题/私根README blob核对无变。

执行接续：2026-12-10 01:58:39 UTC 环境再次轮换，/tmp 工作区与原生脚本暂失；已完成的实际 pull 回执和全部待提交文本均保留。本条按根规则8经小文本接口推送，同时继续数学研究；不以环境故障停题。

2026-12-10 02:02:13 UTC / Astra-serre-272e3495-20261206：results/R2119-an-unconditional-ordinary-class-for-every-cartan-field-at-the-lower-cubic-isolated-depth.md完整证明及接续记录同步。
整 J、满剩余非分裂正规化子、原自身 p 为下三型 θ=1/3 且全局 h=1 时，对每个实际变 K 和全部 ν≥1，无条件有 p|h(Q(E[p]))。新增孤立 ν=h=1：若 B_{1,ω^{-3}} 单位，原普通类群有 p处全分裂的 V_{5p+1} 商；若其被p整除，则实际子域 Q(μp) 的 ω³ 普通类非零并 p′ 注入原 L。两原低角5p+1、p+5交换微分阶，高镜面N−4p、N−4；真正 Hilbert 端点比为5:14，非旧候选的恒等抵消。S_{3(p+1)} 是否为单位完全转成该原 cyclotomic Bernoulli，补因子 B_{1,ε₃ω²}≡2/9 恒单位，无未知高系数前件、不需辅助CM域包含于L。
核验与边界：根审全文：高二阶公式推进至N−4并给D2与二阶方向误差O(π^{N−1})；遗漏d=4,5除幂后同角跳N越过H，交叉低和为13/3非零。手核Robert反射120/−12、w系数2/48、端点1/3及14/3，得5:14。原3个p地方的det同搬而非任意加符号；普通单位、局部p根、根单位分量、Kummer镜面类型均明确。亲读Gillard1982及Charkani–Gillard1986原页，区分contragredient与Leopoldt星号；Bern有限和2/9及D_I/Q(μp)相对二次平凡成分的norm下传展开。ν>1仅使用已付普通mirror首退出恒等ν=1+d_V，不外推新不对称配对。p类数仍可随原L增长，绝对界未付。
实际pull回执：run48414366706/job148829371339 actual git pull --rebase：公2026-12-10T01:51:00Z已读512353a493da4bce564c6c108943382c5c4bb57a，私2026-12-10T01:51:07Z已读d570f8bb462979b21d649e809bb0fd79ba1734de；根/题/私根README blob核对无变。

2026-12-10 02:25 UTC / Astra-serre-272e3495-20261206：results/R2119-a-simultaneous-sign-test-for-every-cubic-inertia-prime-of-the-original-two-division-field.md完整证明及接续记录同步。
同一原 K=E[2] 符号域、v₂J=v₃J=0、任意 p≡2 mod3 和已达P，全部真实三次惯性素Σ在原m-虚单位上满足同一个方向向量：∏t_q=1，b=∏t_q^{s_q}∈μ₃。m=(p+1)p^{h−1}，可加入原2/3及所有真极的已知Frob；每个小位根方向只选一次。signed sums恰subset sums，秩|Σ|−1且每个幸存原标记b=1时，强迫全部真实局部方向一致，任多Σ遂有完整环类回缩与P<4·2^{r₂/2}。另不需v₃J=0：任一主分裂好扭曲素ℓ，其原E[2] Frob为3-cycle，即给P<9ℓ；原三次扩张分歧时这种见证必存在，同K全部实际层乘积≤4ℓ³。p≡1 mod3的此见证条件实际为空，已明确证明并不计新增覆盖。
核验与边界：根审全文：原m-虚单位的代表独立性、所有局部项及同一全局Artin方向已逐项展开；全局τ关系与ν关系共同给有限列的子集和约束。秩条件只与每个幸存原2/3标记一起使用，不把各行单独可选根当作同一表示。真极上primitive Tate线迫Cartan标量且原E[2]整体D在GK上为1。第2节以实际Cartan坐标免除重复特征根的Hensel假设；λ⁶在wild3及原p的校正均已处理，四非零整数来自原Frob二奇/偶迹失配，Dickson积界≤4ℓ³。加入并证明p≡1 mod3原三次域处处不分歧，主素非平凡τ见证不存在；不重复计条件为空的覆盖。所有原域、最小主素仍可变，绝对一致性缺口保留。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 02:25 UTC / Astra-serre-272e3495-20261206：results/R2119-a-second-original-cubic-class-on-the-specified-three-isogeny-selmer-target.md完整证明及接续记录同步。
原 K=E[2] 符号域、v₂J=v₃J=0、3∥p+1、H₂/K非平凡。对原固定 D=p^eJ，若每个q≠p、q≡1 mod3的正三次惯性素处p^e/2为立方，且自身p非活跃或e+v_pJ不抵消，则原旋转三商与原二除三商同时进入同一有理二扭三同源Selmer群。显式γ=(1−√(1−J/1728))/(1+√(1−J/1728))是第二原类；所有真极及2处为零，3处未歧线逐项验证。两实际S₃域不同便线性独立；p不活跃时自动不同，故维数≥2。其余同域分支已有p<8,000,000，因而充分大p时算得该同一群或其完整3-Selmer维数≤1即排原例。允许任多正支撑与真分母，不把Selmer类写成未证明的MW点。
核验与边界：根审完整Cardano及显式点恒等式：k=−ab/v²、radical=−ab²/v³与a/b同立方类，点(−ab,abv)下降为−a²b；两群之间换系数的局部比p^e/2并未省略。自身p不活跃时原二除三类在整个分解群平凡、原旋转三类仍分歧；活跃抵消行明确不在本定理内。任意true pole的D群在GK上原二除作用为1；3处用自正交Kummer像和单位正交补得到未歧线。亲读Bhargava–Elkies–Shnidman原文Prop18/Remark19、Prop29及式(22)，核对核字符χK、反变χd与到完整Sel₃的单射。旧同域绝对界及原universal Selmer定理仅按其实际原域条件调用；任意变化Selmer群的维数上界仍未付。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 02:30 UTC / Astra-serre-272e3495-20261206：results/R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments.md完整证明及接续记录同步。
有限域引理：p≥7、q=np+1均素，z∈F_q阶p，令(1−z^s)^n=z^{f(s)}。若全部d=2,4,…,p−5的∑s^d(f(s)−f(1))为零，则q≥p(p+3)+1。偶矩消掉插值的全部≥4偶项，反射关系迫f=A+ns/2+Cs²；有限Fourier的Gauss值二阶乘差恒定，排n≤p−4并逐式排n=p−3,p−1,p+1。原曲线须另证这些矩同时为零，本引理本身不计新增原异常素覆盖。
核验与边界：根纸笔核对插值指数、零频补项H_k=1+pz^{-A}F_k、Gauss非零及三阶乘差；三个边界所余常数分别2p+1、6231=3·31·67、1147=31·37，均给严格矛盾。显式保留原pole矩前件，不把在有限域中可定义的log函数直接认作原圆单位的实际消失。检索旧chirp与cyclotomic-moment条目无同一引理；与旧有限Whittaker迹恢复不同。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 02:33 UTC / Astra-serre-272e3495-20261206：results/R2119-a-fixed-rational-mordell-target-for-original-primes-with-cubic-cancellation.md完整证明及接续记录同步。
在原 K=E[2] 符号域、v₂J=v₃J=0、3∥p+1 的活跃own-p支，将原旋转三类迁到不随p变化的 A:y²=x³+d³J² 的同一三同源Selmer群。二处检验恰2T³−6T+3在F_p有根；各q≡1 mod3的正三次支撑处另用p^e/2立方条件。自身e+v_pJ抵消时，原二除类分歧而旋转类平凡，故两类必独立：rank A≥2或实际Sha(A′)[φ]非零。对同一E的n个此类抵消异常素，平方局部评价使Sym²Sel满射F₃ⁿ，得n≤s(s+1)/2；删除全部局部测试仅损真实失配地方数b，仍n≤(s+b)(s+b+1)/2。任多任大真极保留，旧非挠判别式点只作输入，不重计。
核验与边界：根核同一目标A/A′及核χK，原显式点的L反不变性与其非零下降排有理挠；旧判别式点已有出处。二处Frob比的迹−3/2与u³=w互为充要条件，根不在Fp保证范一环面，不能略过dyadic测试。p活跃时2J生成本地全部立方类，故包括此前遗漏的抵消行。多素评价的对角零/非对角±1和z₂每行±1均来自同一原各处惯性，F₃平方给真正单位矩阵；失配的局部商每处至多一维，未偷换成任意重选目标。Selmer维数仍可随原E增长，未推出绝对异常素界。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 02:33 UTC / Astra-serre-272e3495-20261206：results/R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md完整证明及接续记录同步。
任意原有理J、满Nns、任变K、全部三种非二次own-p型及ν≥h≥1，若原L=Q(E[p])普通类数不被p除，则每个K裂真极q（必q≡1 modp）的全部内部偶圆单位矩∑s^d f(s)=0，d=2,4,…,p−5；因此f=A+ns/2+Cs²，q≥p(p+3)+1。任一原split pole一矩失败即迫同一L的指定高镜面普通p类，且p处全裂。每矩取同一原高角j=−a−bp与Frob伴角；严格Gauss盘及角同余给所有p处真p可除，Tate仿射矩与标量矩各贡献一p，杀整ρ与universal ζ相位，余下恰原分裂极的(1−ζ^s)矩。未界普通类数，无split pole（包括整J）此结论不产生排除。
核验与边界：根审完整源与新稿：亲读all-depth Gauss盘和angular congruence来源，核下三型b区间长≥3、k两阈值严格超过p+1、所有高阶尾项>1+1/(p−1)，并从严格exp盘推出真local p次幂。手推theta shift的ρ指数和ζ项；B²/AB按同一整数lift消去，teich lift误差因标量次数d+2<p−1消失，仿射多项式次数d,d+1给两个必要p整除。每个d都有真正四标签非零tuple，d=2/4的有理函数极点与次数均核。全局用原S-unit的modp注入及虚单位valuation p倍，得到everywhere unram/p-split Kummer商，不把S-unit误作ordinary unit。有限域界已在9bcb304独立完整证明，此处首次补全其原曲线前件。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

原生实际 git pull --rebase 已于 2026-12-10T02:38:51.518750+00:00 完成；已读 origin/main=4f033738258d56a2e38bbcf61a1853948f537ad1，根与本课题 README blob 核对无变。

2026-12-10 02:42 UTC / Astra-serre-272e3495-20261206：提交同一原2标记CM ring-class norm的完整候选稿与整数校验脚本；有限六p表等待本仓库Actions实际运行，不先登记已证明数值结论。
题外改动：新增 .github/workflows/serre-marked-cm-original-digit-272e.yml，仅运行本课题的6个固定p检查；不上传可重算数据，保留脚本、参数、run与哈希。
继续：原全矩定理已以fa5997d原生推送；本轮处理CM同一数字及更深真实split pole/普通类约束，不以有限p表为完成。

原生实际 git pull --rebase 已于 2026-12-10T02:42:21.559314+00:00 完成；已读 origin/main=1fecd15de3f1444ff747bfd253b7e2188a82d034，根与本课题 README blob 核对无变。

2026-12-10 02:54:34 UTC / Astra-serre-272e3495-20261206：results/R2119-the-full-cyclotomic-unit-splitting-condition-at-the-original-cartan-depth.md完整证明及接续记录同步。
原全非分裂正规化子、任意实际K/J与三种非二次本p型，普通p类零时每个真实K裂极q在同一圆单位域中全裂；该域在Q(μ_{p^h})上次数p^{h(p−3)/2−1}。所有原实圆单位在q为p^{h−1}次幂，h≥2推出q≥p^h(p−1)+1。另给不依赖类数的全部偶角极估值精确式，最高偶角确有一层损失。未排普通p类非零、无裂极或任大q。
核验与边界：主读完整证明，逐式核Teich仿射和、Bernoulli系数、角度局部p^h根、局部μp投影、真元组非零、反复全局开根、完整Kummer次数及Hasse导数界；更正Hanson–Petridis刊年2020。全为纸面证明，无新数学运行。终端502离线，依根规则8用小文本GitHub接口发布。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 02:55:25 UTC / Astra-serre-272e3495-20261206：results/R2119-an-ordinary-class-at-the-lower-cubic-layer-with-shallow-inert-poles.md完整证明及接续记录同步。
原下三型ν=h=1，允许任意J及深裂/惰极；若每个浅真极均在原K惰且q≡−1(mod p²)，则原L=Q(E[p])必有非零普通p类。Bernoulli单位支给V_{5p+1}，非单位支给圆分ω³；相应类域在p和所有惰真极全裂。另任一裂真极不在第四圆单位p根域全裂，即无Bernoulli/浅极前件给同一V_{5p+1}消费者。
核验与边界：完整纸面复核低/高Tate估值分别损失一层/不损层、惰极通用根相位消失、浅极μ_{p²}中的高根、Hilbert乘积矛盾、Bernoulli非单位支Frob为零及第四矩独立消费者；未把非零普通类当作不存在。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 02:57:35 UTC / Astra-serre-272e3495-20261206：results/R2119-two-marked-cm-ring-class-norms-constrain-the-same-original-digit.md完整证明及接续记录同步。
对同一原J=1728+u²、有理u及任意真分母，原p^h层迫每个选定奇判别式一类数CM场的带号范数G_F(u)≡bar(G_F(u))(mod p^{h+1})，每个模p坐标惟一提升且零提升恰为零。Actions实算p=59,71,79,83,103,107的两外场在每个非零SS坐标的次位冲突，故这些p的原平方支必须v_p(J−1728)≥2(h+1)。零坐标与其他p仍未排，未宣称六素数全排。
核验与边界：完整主读CM标记非反射固定、所有p外处nilpotent/conductor论证、局部范数和Hensel惟一性、signed Hecke/Faber精度；六个真实Actions job及日志已逐个核，script/output SHA-256与参数写入正文；原待算笔记改为正式证明指针，不存可再生输出。
实际pull回执：run48414366706/job148840866989 actual git pull --rebase：公2026-12-10T02:16:01Z已读ba1646f9aaa2dc3919bf3dd8f518fa721056a03c，私2026-12-10T02:16:09Z已读4f2e8b63288d18f982a616e37eb5d5347e57a0a8；根/题/私根README blob核对无变。

2026-12-10 03:02:36 UTC / Astra-serre-272e3495-20261206：results/R2119-an-infinite-p-split-tower-from-the-top-real-unit-at-one-original-split-pole.md完整证明及接续记录同步。
原非二次本p型ν≥h≥2，任一真实K裂极若最高实圆单位不是p^{h−1}次幂，就无类数/Bernoulli假设迫原射影域F=Q(P E[p])有p处全裂的无限普通p类域塔。先构造p和所有惰极全裂的独立普通类，秩四型≥(p−7)/2、三型≥2(p−2)/3−5，再用原版GS；高层不声称惰极全裂。最高单位根域无条件满p^{h−1}次数，故有限p全裂塔迫全部原裂极在该非平凡固定域全裂。无限塔本身不构成例外矛盾。
核验与边界：全文核各角真实元组、最高位Tate精度、局部根比较、标量范数下降、p处个数、关系消元与GS最小p不等式；亲读Shafarevich法文Thm6 p95及Golod–Shafarevich §2 Thm1 p264截图。补最高η二次主项−T²/24证明无条件满次数。并纠正上一CM结果的旧覆盖归属：R2065已覆盖两退化sign全族，79/103已由R1318排，CM次位不计新增绝对覆盖。原生环境恢复并实际pull，两仓03:00前后同步，无README差异。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

原生实际 git pull --rebase 已于 2026-12-10T03:02:51.085884+00:00 完成；已读 origin/main=13b736d1f2b8e1b84eb8ab3c5097e90478be9663，根与本课题 README blob 核对无变。

2026-12-10 03:06:17 UTC / Astra-serre-272e3495-20261206：results/R2119-splitting-the-actual-coefficient-prime-in-ray-classes-for-prime-order-rotation-quotients.md完整证明及接续记录同步。
对任意原J/K及ℓ≥5|p+1或ℓ=3且9|p+1，原p在镜实域R=(Kμℓ)^+的ν=ωℓχK指定射类商全裂，导子可取全部真实极的任意重数。附ℓ²并除规范未歧Kummer线后，n个K裂极强迫该固定类域次数≥ℓ^n；不需类数/rank假设，一个裂极已有非平凡测试。f=1给原普通类消费者：X³−tX−1的实际全实未歧三次域，在p≡8(mod9)且模p不可约时排任何J以K_t作Cartan域；可先给有限p集再造无限不同K_t同时排。
核验与边界：全文核ℓ阶原旋转商的所有惯性、实Kummer镜角色及原p赋值、任意模弱逼近、有限ℓ扭子注入处理不分裂类序列、ℓ²处规范线与局部自由/扭子维数；§5逐式核实际S₃未歧域、相对2/3密度、不可约残类计数及Schur/CRT无穷字段。全为纸面，未运行新数学程序；一般原p仍只受必要分裂约束。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

原生发布前环境再次 offline，payload文件写入失败且未启动git提交；保留完整稿，按根规则8改用GitHub小文本接口完成本条。

2026-12-10 03:07:36 UTC / Astra-serre-272e3495-20261206：results/R2119-positive-density-principal-pole-certificates-in-every-prescribed-progression.md完整证明及接续记录同步。
任意预先给定整数N及有限原虚二次K表，都有正自然密度的证书素q≡1(mod N)，且q在每个K主裂，同时避开全部原p>37的α¹²=1射类测试。新公共范数一局部惯性元解除R2109原有限Frobenius兼容前件，不再限制N的判别式/类群相交。由此单真极族J=1728+d(s/q^N)²在该唯一极的整个projective N-torsion可平凡，同时所有p>37均满射；真实Tate单位与有限比较旧R2109§10已明引、不重计。一般原曲线的极不必为证书，未达总量词。
核验与边界：全文核同一Q_{p²}范数一Teich元对所有K的相容限制、绝对惯性lift固定所有Qp阿贝尔完成、相异p射类互不干扰、ray核与projective核的二倍区别、旧无限筛尾O(1/Y)及有限密度1/logY比较；逐式核唯一真极、N次Tate单位和CRT。已亲读旧R2109 §2的条件性扩展与§10范围，新增只计任意N/有限K的无条件公共主裂证书。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

2026-12-10 03:11:56 UTC / Astra-serre-272e3495-20261206：results/R2119-the-cubic-subfield-its-class-group-and-its-own-prime-unit-at-strict-inertia.md完整证明及接续记录同步。
原严格三次惯性ν≥h≥2的实际S₃子域B及反射三次域C，最高圆单位在原裂极首次非p幂迫p|h(C)且所得类在p/惰极全裂；完整p^{h−1}精度失败则迫p|h(C)或C全部单位在唯一一次p处满足Wieferich。h=2只需普通C类数测试；高h再给一个不满足同余的真实单位。加v_p h(L)=v_p h(F)便得q≥p^h(p−1)+1，允许射影域有任多p类/无限塔。C判别仅受原K及正三次支撑控制，|disc C|≤1000时h(C)≤38。
核验与边界：完整核标准平面在局部det碰撞时保留μp扭差、Schur–Zassenhaus及reflection两次p′下降、非cyclotomic性、两p处局部范数Fermat商的全局单位关系、真正C而非纯三次域、导子及Minkowski38。等类数p估值只排非标量普通类，未假设原射影类数为零。同步全局G1准确余量词：退化sign已盖，孤立大p/变大判别式/整J无极仍开；足够的原曲面Q极化绝对界尚未证。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

本轮主源复核：[Ţurcaş 2612.13015v1](https://arxiv.org/abs/2612.13015) 的统一结论仍以weak Bombieri–Lang为前提；[Bisatt–Furio–Lombardo 2603.04021v2](https://arxiv.org/abs/2603.04021) 给本p像分类与依赖h(J)的adelic界。这两项不能直接补全当前绝对量词。

原生实际 git pull --rebase 已于 2026-12-10T03:12:06.590697+00:00 完成；已读 origin/main=d62299ece90693d4551899aad782a6aba580c88e，根与本课题 README blob 核对无变。

2026-12-10 03:16:29 UTC / Astra-serre-272e3495-20261206：results/R2119-inertness-between-actual-exceptional-primes-and-full-depth-bounds-at-supersingular-primes.md完整证明及接续记录同步。
同一原曲线任意两真实异常p,q>37，至少一方在另一方Cartan域未歧惰；p,q均1(mod4)时同域且双惰。任一原势好SS素r≥5在实际K裂，取其理想类阶b后，p^{min(2h,v_p gcd极阶)}整除四个未平方非零整因子之一，故≤3r^b，p≡1(mod3)时≤2r^{b/2}。相同未平方整数及原split-SS素共同主理想关系同时控全部原p和h(K)；所有其他真实异常素可同时加入既定镜射类导子。任意原J、sign、小素型均保留。
核验与边界：逐步核任意指定Frob的有限Galois良约化下降与残域F_r、互非惰Legendre乘积、R1927§1无分母符号限制的同一squarefree值；亲读R2118§4(19)–(22)的真2h角色及极阶截断，核精确阶1/2/3/6、四因子非零与未平方精度。附共同主理想关系的类群注入计数，全是纸面证明。互惰和大小条件仍允许单个孤立大p。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

原生已实际pull后，写首个证明目录时workspace ENOSPC，尚未写入本条正文或提交；完整payload保留并依根规则8通过GitHub小文本接口完成。

2026-12-10 03:32:45 UTC / Astra-serre-272e3495-20261206：results/R2119-actual-curves-with-several-prescribed-coefficient-primes-excluded-by-one-ordinary-mirror-field.md完整证明及接续记录同步。
对任意预先给定的有限素数集 P（每个 p>37 且 p≡17 mod36），构造无穷多个实际二分符号域 K_t=Q(√(-3(4t³−27)))，使每个具有该符号域且分母为平方的原有理 J 都同时排除 P 中所有异常系数素数。若全部真极点阶的公因子的 >37 素因子均在 P，则原曲线对每个 p>37 都满射。另构造只有一个真极点 q 的无穷非CM原曲线；q 可同时完全分裂于任意预定有限Galois域、相应射线类域和规定扭点域，全部所选原极点局部检验通过，而排除仍由同一个普通镜像域在实际系数 p 处给出。整 J 亦在前一有限 P 排除命题中；没有把有限 P 或该构造子族冒充全体非CM曲线。
核验与边界：根代理已全文核对不可约三次模p条件、CRT/Schur无穷多符号域、原J的二分符号、唯一极点阶2N、Ray/扭点同时完全分裂、有限处同一全局二次扭转及Hilbert不可约性。旧R2109固定局部比较和单素旧族已明确扣除；新增量词是同时任意有限P、任意预定有限Galois域、一个原真极点。限流及scratch满期间保留完整稿；终端恢复后在临时分区重新部分克隆并实际pull，原生提交。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

原生实际 git pull --rebase 已于 2026-12-10T03:34:01.398295+00:00 完成；已读 origin/main=bbd8c6f33b162e4cf7e5506639d0bd25c8f2091d，根与本课题 README blob 核对无变。

2026-12-10 03:36:51 UTC / Astra-serre-272e3495-20261206：results/R2119-actual-frobenius-and-the-geometric-automorphism-forced-on-a-good-kummer-fiber.md完整证明及接续记录同步。
原满Nns、非二次自身p、ν≥2且全部真极阶被p²整除时，任实际良约化或局部二扭后良约化ℓ，令A为原标记Frobenius、t=min{u:A^u=±I}、Q=ℓ^t。若4(Q−1)<p(p²−1)，原p全裂普通类商中(g−1)[w]=0迫真实几何Aut α[p]=±gA^{-i}且ℓ^i=1。反之检验失败检测同一具体相对素理想类[g w]−[w]的非零二维ordinary商，无须全部类群消失。任意Lucas位数的二次关系恢复Segre积；Weil pairing消除signed标签的标量歧义。A scalar或ℓ在原K惰时必须有相符j=1728/0约化；7与p=2801给纸面小素实例。旧整J下三类与四型L(i)分支不重计；未证明每个剩余原曲线都存在满足大小和类条件的良素。 另仅凭(p,K,ℓ)的split-CM/惰K算术见证即可强制二扭好及该类非零；p=2801时7惰已足，不需额外好约化前件。
核验与边界：根全文独立核验并经辅助代理独立复核：原working-disk严格p次幂、全部真Tate四元组估值、任意Lucas分块与半位桥、唯一开集分量、真实几何自同构及全局符号、C_S Artin等变和cyclotomic twist。p=2801仅纸面整除证明，未运行数学程序。基础±1版本与一般推广合为一条结论，保留精确旧覆盖与未付量词。
实际pull回执：run48414366706/job148860771809 actual git pull --rebase：公2026-12-10T02:59:57Z已读1063c70da954b8bc3b4d9a2abe34686b172f7ac2，私2026-12-10T03:00:03Z已读b4d61a6b3e4a60c4b0ea56798fd6eeb120643d71；根/题/私根README blob核对无变。

原生实际 git pull --rebase 已于 2026-12-10T03:37:13.195475+00:00 完成；已读 origin/main=fd5145deb4d82a6404d77eaf55fa75a17984802e，根与本课题 README blob 核对无变。

2026-12-10 03:39:28 UTC / Astra-serre-272e3495-20261206：results/R2119-a-nonreal-two-isogeny-and-the-wild-ring-class-norm-for-every-negative-sign-field.md完整证明及接续记录同步。
对所有原J<1728的非退化S₃二分域，使用原非实2-isogeny标记与实际符号虚二次域F的CM二分点，构造β=Norm(z−y)；在原p第h层给β∈O_F[1/p]^×(Zp+p^{h+1}O_F,p)^×。2裂时选择第三非本征线并证明CM标记处处dyadic单位，2不裂时用唯一上升线；任变F、原分母、原p裂/惰/歧均保留。共轭两标记仅一独立约束，尚无同一点数值不相容，明确只记结构边界、不计新增原p排除。
核验与边界：根和辅助分别全文核过二处标记、原S₃子域环类嵌入、所有相交/极点处p′惯性、乘子阶饱和多一层及含p的S-unit歧义。Lemos已亲读原刊Theorem1.3；补明辅助3/5挠给好约化扩次48/480均p′。该范数已定义但未证非零读数，归结构部分。
实际pull回执：原生 actual git pull --rebase：公2026-12-10T03:38:41.639254+00:00已读8b5dcf6eb511234c91a73c47f0ea6786d6246bd2，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T03:39:39.458944+00:00 完成；已读 origin/main=d1e41685fd7aaec0870e6142d2ac36f7442e84d2，根与本课题 README blob 核对无变。

2026-12-10 03:49:33 UTC / Astra-serre-272e3495-20261206：results/R2119-the-real-mirror-ring-classes-at-all-original-poles-and-the-actual-coefficient-primes.md完整证明及接续记录同步。
原v₂J=v₃J=0、K为实际二分符号且3∥p+1时，在同一实镜像L及全部真实极任意重数导子的普通ring class群中，两条实际三次根同时给Σa_q=0和e_p[p]=Σ_{q∈I_p}a_q，I_p对所有导子相同，允许p本身为活跃正J素。若有n个K裂真极、m个活跃三次正J素，所有原p在次数至少3^{max(0,n−max(1,m))}的同一指定子域全裂。旧平方自由全极导子的旋转关系已扣除；新增公共subset/维数信息，不把必要全裂条件当作绝对排除。
核验与边界：根逐段核Cardano原类、原p的e_p+v_pJ赋值、两个类在全部真极为实际立方、任意导子弱逼近、共轭理想和及所有导子同一符号子集。以U[3]注入G[3]避开非分裂class序列陷阱，实单位只减一维；无数学运行。
实际pull回执：原生 actual git pull --rebase：公2026-12-10T03:41:04.223293+00:00已读bffd3b7d8b7b594683e4dc0332692f4935e9a41f，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

正在公开 Actions 做同一变量的双三次CM导子诊断：scripts/double_cm_cubic_conductors_20261210.gp，p=43/61、a=2/3各自独立，比较c₀=a与4a。尚无计算结果，未将唯一lift或诊断参数登记为排除结论。仅CI运行数学，输出留日志及SHA，不提交可重算多项式或表格。

原生实际 git pull --rebase 已于 2026-12-10T03:49:56.759336+00:00 完成；已读 origin/main=b0d985f1ebe8a5fe4ebf29c790a3f4f8203173c1，根与本课题 README blob 核对无变。

2026-12-10 03:54:17 UTC / Astra-serre-272e3495-20261206：results/R2119-principal-divisors-of-rational-kummer-sections-force-the-original-good-fiber.md完整证明及接续记录同步。
原ν≥2、全部真极阶p²整除时，任意有理x可在其二次扭上给节T，始终使用同一原signed torsion域与cross-ratio商，无原rank条件。若[p]T所有非p倍的新好分母重数仅发生于一个原K惰短素ℓ，主理想恒等式即消去受检相对类，无任何类数前件迫J modℓ为相符0/1728；split短素用两个独立扭节及两反射积含g得同样结论。原真极的Tate比较可由局部逼近同时满足。精确保留所有其他新分母素贡献；singleton支撑、大小和反射条件尚未对每个原曲线强制成立。
核验与边界：根全文核验且辅助独立核单惰、任意二次扭共享原L^+、潜好坏处碰撞迫原好、q=2/3的etale坐标与真实重数、全部真极比较、split必须保留两素和、原Kummer商下降及两反射作用。追加有限处弱逼近说明辅助极条件可同时满足；不把单素支撑的存在当作结论。全程纸面。
实际pull回执：原生 actual git pull --rebase：公2026-12-10T03:49:56.759336+00:00已读b0d985f1ebe8a5fe4ebf29c790a3f4f8203173c1，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T03:54:30.364065+00:00 完成；已读 origin/main=dfaa5216116c181a04b034b9dd6aba33f7e6fba8，根与本课题 README blob 核对无变。

2026-12-10 04:03:31 UTC / Astra-serre-272e3495-20261206：results/R2119-a-second-division-polynomial-factor-at-an-inert-good-prime-in-every-depth.md完整证明及接续记录同步。
对原满Nns的所有自身类型、全部ν及任意分母，取完整范一Cartan生成元g的真实cross-ratio Kummer群W。任原K惰二扭好ℓ在4(ℓ^t−1)<p(p²−1)内，其真实Frob在W必非零；ℓ≡−1modp时两本征线及素域方向定理把窗口扩为ℓ+1<p(p+1)/2。选一次原Frob轨道、任意相应次数且ℓ惰的固定数域M、含p³和全部坏素的D，每个CRT单重命中的整数β都迫原Γ=D^m(ψp/p)(β/D)在ℓD外有另一非p倍素因子。探针在所有坏/p处为实际p次幂，付清射线贡献，无类数、原深度或真极阶前件；任意M交域/分歧均由完整tensor norm处理。ℓ≡−1时可M=Q；2801/7可固定M=Q(ζ11)，7惰已强制二扭好。未证明每个原曲线都有短ℓ或必能违背因式限制，仍未达全体界。
核验与边界：根完整手核并经辅助独立审读任意深度ray证明，重点检查norm-one单orbit所有2-primary分支、任意M与L^+有交时全部tensor因子、未歧base change与Γ指数转移、p³使所有局部Artin为零。根另全文核两本征线/同号det/真实Aut，亲读Fancsali–Sziklai–Takáts作者稿Theorem4及Theorem17证明和prime特例，精确条件1<|Z|≤ℓ已满足。无新本地数学运行。
实际pull回执：原生 actual git pull --rebase：公2026-12-10T03:54:49.493778+00:00已读b28a131f7d301bfd0f932309ff5ee6b236c3690a，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

公开 Actions 诊断已完成：run 48467384327，源码提交 7c72a3df63493bdf2923e48d84bc05a6e21c2059，script scripts/double_cm_cubic_conductors_20261210.gp，SHA256 c9a6ff37b5dc8a7e9760a0b6b1e76ff72f87e15a759d901ef8cf8579791fece9；各(p,a)/job/标准stdout SHA256：(43,2)/148882753698/08db318424333cab5aaaef4d0b658e9caa99bcdc668dc68ec20f3d5076390c62；(43,3)/148882754059/b606817c63e20769086fd52040c30a3e0ac89e0a7bcd95d1fad06f8f19068ce2；(61,2)/148882754110/bae1e3cde4f4e025e2603fc7a2931bf05a82f8d209511ff1de053363da15fa3d；(61,3)/148882753908/3f4cb7110583cd3da83535991894283c2d9a7dd1384dd4547ea135606a5e9dd6。标准stdout为该job唯一完成诊断行及末尾LF；无可重算表格或类多项式入库。
覆盖去重：上述p≡1(mod3)的J=2t³或3t³原族已被q=2或3惯性排除。Nns∩SL₂的阶2(p+1)与3互素；2/3不能为真极，潜好好化指数不含3，故v_qJ必须为3倍，与相应固定立方类矛盾。该CI仅是同一变量双导子的一阶算术诊断，新增原覆盖为零。继续真正变化a、原立方J和p≡2(mod3)的剩余方向。

2026-12-10 04:20 UTC / Astra-serre-272e3495-20261206：results/R2119-rotated-frobenius-eigenlines-and-independent-ordinary-planes-outside-the-full-torsion-tower.md完整证明及接续记录同步。
原ℓ惰于K、ℓ≡−1(mod p)、ℓ+1<p(p+1)/2时，把两Frobenius本征线精确旋到b^pY（b^(1−p)=g），同原交比全p次幂迫实际几何自同构α[p]=±g^−1；故四次型也迫jℓ=1728且ℓ≡−1(mod4)，三次型迫jℓ=0且ℓ≡−1(mod3)。自证整个原p∞扭点塔任初等p正规商仅为一份End(E[p])的子商，故非平凡norm-one部分只有唯一实际首退出Φ；非标准角与全塔无交。好惰ℓ的Φ(w)=0恰为p^{h+1}|aℓ；检测到的marked Frobenius在此前件下有与全塔无交的二维商。若ν>h且全部原极阶可被p^{h+1}整除，连同原Φ给两个独立普通p分裂面，dim Cl(O_L+[1/p])/p≥4及p⁴|h(L+),h(L)。原ν=1与任意极阶的ray结论保留；没有把条件类数下界计为绝对全覆盖。
核验与边界：根已完整核最终稿；原R2118 §1–2、R1743 §8及type-tangent逐项核对，区分全塔唯一性与旧首退出存在性。有限域方向定理已核作者原文Theorems 4/17及证明；同实际两线、det保号、四次反演、Frattini滤子与Hasse窗口均有正文证明。未运行本地数学计算；下一个任务继续canonical精确识别及全部低阶角的原局部测试。
实际pull回执：原生 actual git pull --rebase：公2026-12-10T04:18:06.763283+00:00已读5eb7ef7e3f29fab42c57cf5e2ea68d41647995a3，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T04:20:05.827314+00:00 完成；已读 origin/main=5a0fd2f46f37f4388d625298553a4aa42de612d3，根与本课题 README blob 核对无变。

2026-12-10 04:23 UTC / Astra-serre-272e3495-20261206：results/R2119-the-exact-low-order-jets-of-every-ordinary-marked-cross-ratio-weight.md完整证明及接续记录同步。
对原满Nns、非二次own型任ν≥1及任真分母，以通用(g−1)交比模单位格的每个Cartan角秩≤1，给出精确普通p分裂输入核：ν1四次/上三次只读原CM中心一阶jet；下三次最多读两阶，实际理性unit u的全局部行恰ūa+ū²b，故每角通过全部、无或恰一个非零模p单位类；不把嵌入系数误作单位指数。原真极只需判断是否存在浅极，若存在则以primitive通用cusp Fourier坐标的p整性精确决定；全部深极自动。任何好纤维、任剩余度的非零安全角读数检测指定(g−1)[w]普通类，免旧有限域大小窗。p=617上三次固定k=62234以严格局部估值和617|num(B20)在ν1及任原极阶均存活，且超出旧低总次数消失区；只证通用角存在，不假定实际specialization非零。同步部署p131、ℓ523/787的逐纤维逐Cartan精确诊断及完整覆盖证明，结果待Actions实际运行。
核验与边界：根完整核19k主稿、严格高阶余项、两嵌入tensor格、全部p位、primitive角与真极整阶；p617此前不成立的浅层消元例已舍弃，本稿仅用严格深层例。两p131脚本逐行核有限域、扭曲Frobenius、所有65/66个Cartan、signed标记与Bernoulli因子；数学代码仅在公开仓库Actions运行，未本地执行。下一步读实际CI输出并继续canonical全局识别和全体原曲线未付量词。
实际pull回执：原生 actual git pull --rebase：公2026-12-10T04:20:23.031393+00:00已读7ec7ebd5975383b1d3484e3d7fa78a261725c0fa，私2026-12-10T03:38:15.881156+00:00已读3cc737bbf1fd68b395e1f407f1a38dcaa316f786；根/题/私根README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T04:22:29.955253+00:00 完成；已读 origin/main=c90a898e436747d0e760ebf5e98342a9cb08ab9c，根与本课题 README blob 核对无变。

2026-12-10 04:25 UTC / Astra-serre-272e3495-20261206：results/R2119-the-canonical-marked-cross-ratio-weights-give-exactly-the-original-second-layer-plane.md完整证明及接续记录同步。
对任何原满Nns、任own型与任真分母，证明交比(g−1)的canonical角2/2p实际Kummer radical恰为原E[p²]/E[p]反Cartan投影。Miller除点函数给真实Weil字符，联合cusp单位格逐角秩≤1；generic p² monodromy保证Miller原始，四点Gram/Teich反射与倍点多项式证明每p存在原理性signed tuple使Σδ[z]²恰一重p，故原交比也原始，未假设cusp子格p饱和。h1恰为原Φ₁，h≥2全局specialize零；ν=h1时不能从此角造普通p分裂新面。好惰ℓ的canonical读数非零恰p²∤aℓ，特别aℓ0全零；Cartan内非标量好Frobenius也全零。此为已有扭点源的精确识别，不计新原p覆盖，撤销把局部同线相减误当两个全局独立面的路线；继续非标准角及全局实际消费者。
核验与边界：根完整核13k独立稿与原generic/特化两方向、signed下降、丢常数仅p′、cusp坐标的精确整原始性、四点所有端点和h1判据；Miller原刊§§3–4已直接读取。height与aux各独核。原生环境重连后离线，按根规则8用已保留的小文本GitHub路径发布；最新双库actual pull工作流48414366706/job148896076986已成功，三README无变，QUEUE原会话进行中行已核。数学计算未本地运行。 非快进拒绝后立即rerun并核实际git pull --rebase成功回执，再基于当前main重建同一提交；不force。
实际pull回执：run48414366706/job148897732742 actual git pull --rebase：公2026-12-10T04:25:36Z已读ae736519475439cffe9662ba4dad286c756780c9，私2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；根/题/私根README blob核对无变。

2026-12-10 04:32 UTC / Astra-serre-272e3495-20261206：results/R2119-the-exact-angular-weights-passing-all-shallow-Tate-pole-valuations.md完整证明及接续记录同步。
原满Nns的全部g非平凡偶角无需再扫描未知primitive cusp行：写−j≡u=a+bp (1≤u<p²−1)、d=(a+b)mod(p−1)，只要原曲线有任一浅真极，整条marked角的所有真极估值被p整除当且仅当a+b≤p−5，或d≤p−5且p|num(B_{d+2})。以四点Gram/Lucas证明非canonical tuple有单位因子、affine Gauss项精确估值0/1、scalar Bernoulli项含d0/p−3端点、canonical两角的原始cusp坐标缴足全部充要性；Frobenius交换digits不改判据。因而有浅极时全部scalar j≡2(modp−1)输入消失；若好惰ℓ的−ℓ生成signed scalar群，整个ordinary marked residue必零，不能再从该辅助素处索取非零见证。此闭合输入分类及来源边界不计新增原p覆盖；own-prime jet测试仍必须同时满足。
核验与边界：根完整独核6k分类稿：正幂和区间无重叠、Gauss乘共轭=p仅用于积分估值、最大偶j清分母、全部Bernoulli端点及canonical例外；补上signed scalar强制零的同一原Frobenius消费者。所用canonical等号已发布7fe132f9，finite-jets与131脚本已发布350cb1ac。环境离线按根规则8小文本继续；实际pull回执未过期。原绝对一致性仍未完成，继续131已完成CI的实际消费者和原指定Jacobian点。
实际pull回执：run48414366706/job148897732742 actual git pull --rebase：公2026-12-10T04:25:36Z已读ae736519475439cffe9662ba4dad286c756780c9，私2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；根/题/私根README blob核对无变。

2026-12-10 04:44 UTC / Astra-serre-272e3495-20261206：results/R2119-an-ordinary-plane-detected-at-787-for-every-upper-cubic-131-fiber.md完整证明及接续记录同步。
公开Actions48471510854逐一支付p131上三次原纤维安全角非零：787的726/726、523的715/715均有实际见证。故原满Nns、ν≥1、787惰于实际K时，任原分母均迫指定(g−1)[w]在普通131分裂二维商非零；523同理需原非极，两者允许辅助处非二次潜好。与整个原p∞扭点塔无交；非假设类群另有类再推出。实际命中k只6650/20/800，norm-one角色阶66/33。新面在C3/C5/C13三方向同时新，相应交错p类数长度≥2；与分圆irregular类独立，普通p分裂秩≥3。源码/完整stdout SHA及run/job正文保留，不提交可再生表。此为原131分支的确定消费者，全部原p绝对界仍未付；继续送入原扭曲Jacobian的指定Q点。
核验与边界：根执行前完整核两脚本及coverage，执行后读两个success job的完整JSON日志、summary及checksum；height/aux独核下降与实际指数列。无额外数学运行。Kummer相对类数公式已直接查作者推导，正文含p整性端点。环境恢复，按规则8优先原生；非快进actual rebase后循环推送。
实际pull回执：run48414366706/job148897732742 actual git pull --rebase：公2026-12-10T04:25:36Z已读ae736519475439cffe9662ba4dad286c756780c9，私2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；根/题/私根README blob核对无变。

原生实际 git pull --rebase 已于 2026-12-10T04:43:24.097588+00:00 完成；已读 origin/main=2db81915edb0f8da431ade76eb12592b0e30cede，根与本课题 README blob 核对无变。

2026-12-10 04:48 UTC / Astra-serre-272e3495-20261206：results/R2119-good-cubic-contact-division-of-the-original-point-and-its-ordinary-class-quotient.md完整证明及接续记录同步。
原任K/任sign、p≡2(mod3)、J=a²t³（a2/3）、s=v_p(t)>0、原正规化子已达h：同一c=ap的真实三个CM标记、3处相反取向和p处norm kernel迫s≥h+1。原不变量伴随B:y²=x³−1728Δ、R=(c4,c6)在p同构Y²=X³+a⁴，R−原3挠点的形式深度恰s，故真实p可除指数恰s−1。每l≤s−1普通类群（全部pD处分裂）满射B[p^{(l−b)+}]；真实除点R=p^rQ满足v_p(J_Q)=3(s−r)，把旧固定曲线height成本提高为(n²−C log(2n)^8)(min(3(s−r)logp,n)−C)−C。故足大p且log den J≤(3−ε)p²logp时全部l≤s−1（含h）不缺层。覆盖旧3∤v_pJ之外的逆立方零余类，未假设原E正秩/旋转K等于M；伴随普通商本身可在无异常像的原曲线上实现，不能当绝对矛盾。
核验与边界：根完整核14k稿与原invariant-point §6：实际CM三标记descent、唯一p位norm对共轭、0-digit线性系数、exact rational division坐标及所有pD局部条件；Schertz Theorem2 pp330和Bilu–Luca–Masser Table1已直接查主来源。去重R2060与旧非三倍contact，保留新逆立方强制深度及每除点的3logp因子。不把该普通商存在计为原E矛盾；继续原量词。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T04:44:09.493636+00:00已读5289626dfa4ce00b8c8c5f985007b92bf8cfa6b3；run48414366706/job148897732742私库actual git pull --rebase：2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T04:48:32.128160+00:00 完成；已读 origin/main=66dbc22f5cc6b83dab24c1e5e06a0b42e455fa27，根与本课题 README blob 核对无变。

2026-12-10 04:54:38 UTC / Astra-serre-272e3495-20261206：results/R2119-one-ramified-sign-inertia-normally-generates-the-entire-determinant-one-tower.md完整证明及接续记录同步。
原full Nns且K在p不歧时，每个歧于K的r≠p均有真实四阶惯性s（s²=−I）；其在整个实际p进像中的闭正规包恰为det=1核，逐层sl₂无不变量/余不变量证明，并独立处理每个有限层。因而Q(E[p^∞])∩Q^(p)=Q(μ_{p^∞})，所有n也有精确有限层等式。任实际非标准普通角平面B/L⁺同时与Q(E[p^∞])Q^(p)线性无交；指定cuspidal Tate读数的非p可除性在两座全部挠点塔共同加入后仍保持。本项为精确结构结果，非全原p新排除，也不重复旧two-division环类one-inertia。
核验与边界：根代理全文核对了实际惯性det=1、残余D满像、各P_i/P_{i+1}零余不变量、闭极限和有限层独立论证；核过Cais–Conrad Theorem2.2/2.3原文。联合交域用真实(s,1)中央化核证明，未用『两次分别无交推出共同无交』。未运行数学计算。终端离线，按根规8用小文本接口提交；实际pull回执和三README已读blob保留。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T04:49:24.015150+00:00已读58d8556729727724d796f805da495813f6ce95cd；run48414366706/job148897732742私库actual git pull --rebase：2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；三README blob核对无变；私QUEUE本会话进行中已核。

2026-12-10 04:55:31 UTC / Astra-serre-272e3495-20261206：results/R2119-a-cuspidal-tate-pairing-and-mordell-weil-ranks-on-the-actual-full-level-twist.md完整证明及接续记录同步。
在原X_E(p)的真点P上，普适角cusp除子p整除及一次原单位非零残差给div(u)=pB、α=u(gP)/u(P)。Weil reciprocity和K的歧惯性证明Z=[gP]−[P]、其指定有理因子Z_m在加入标准Jac全部p挠点后仍非挠且模p本原；非标准角在原E全p塔与Q^(p)共同扩域中也保持。实际Q因子A_m和K二扭各rank≥φ(m)/2，原项目扭曲Jac rank≥(p−1)φ(m)。已完成131全纤维输出仅k=6650/20/800，故逐原曲线指定因子两侧Q秩各≥10、项目域秩≥2600，无需未知原E秩或类数前件。局部潜好比较为次数整除12的全分歧扩张，非误称必为二扭；这是几何必要条件，尚无相反秩上界。
核验与边界：完整证明已由根与独立代理核对：普适div与专门化严格区分、成对角投影防迹抵消、F而非L上的标记下降、标准Jac在2/3也好、两符号与右H作用及Φ_p不可约均逐步证明。Cais–Conrad Theorem2.2/2.3原文已核；131数值只读既有两job输出，没有重跑。未用标准ns遗忘商的零点虚报秩矛盾。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T04:49:24.015150+00:00已读58d8556729727724d796f805da495813f6ce95cd；run48414366706/job148897732742私库actual git pull --rebase：2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；三README blob核对无变；私QUEUE本会话进行中已核。

2026-12-10 05:00:12 UTC / Astra-serre-272e3495-20261206：results/R2119-a-primitive-dihedral-rank-jump-on-one-fixed-quadratic-base-modular-jacobian.md完整证明及接续记录同步。
把指定角点移到只依赖p的固定标准J_sc(p)/k_p，k_p=Q(√((-1)^((p−1)/2)p))：中央标量的半线性下降保留全部PSL₂甲板，F_pr∩Q(μp)=k_p。令K′=Kk_p、B_d/F_pr为原项目表示给出的相对K′次数d循环层，则∑_{d|m}μ(m/d)rank J_sc(B_d)≥(p−1)φ(m)，指定真点精确迹零至每个真中间域且模p本原；每个反射定域的原始新秩至少一半。原131两测试分支固定基Q(√−131)，逐行m33/66，真新秩≥2600及≥1300，原数域次数4m/2m。此为固定Jac上实际变化循环域的必要条件，未提供未知新秩上界、不计新的原p排除。
核验与边界：根代理全文核对：中央标量det平方同构、常数域交、左右作用约定、整数群环f_m的真迹零、PSL₂与Galois交换及原始阶分解、反射±等维全部明确。条件只承接已证原单位读数；不是把变动扭曲秩下界当固定Q秩上界。原131输出未重跑。
实际pull回执：原生公库actual git pull --rebase：2026-12-10T04:49:24.015150+00:00已读58d8556729727724d796f805da495813f6ce95cd；run48414366706/job148897732742私库actual git pull --rebase：2026-12-10T04:25:43Z已读0078e3c34b9df6c314a909d6fd9bbe8a9d90b895；三README blob核对无变；私QUEUE本会话进行中已核。

原生实际 git pull --rebase 已于 2026-12-10T05:00:33.934819+00:00 完成；已读 origin/main=ee0290511925ca81846d3371e0f4aab5b32c04f2，根与本课题 README blob 核对无变。
