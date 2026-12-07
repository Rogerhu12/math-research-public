# 当前缺口与完成标准（R155–R157）

## A. 每个有限素集以外的通常主部

对每个有限素集 $S$，须证明存在研究素数 $p\notin S$ 以及 $d\in\{137,219\}$，使通常的 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。此命题仍待证明。其成立即由抽屉原理得到同一条曲线对无穷多个 $p$ 成立。

R129（137）及 R137（219）保留原四个角、各自全部旧标、分裂或惰性的充分大研究素数，且覆盖任意 $p^h$ 精度。四个原角的阶的素因子并集无限，足以推出 A。219 的实际旧迹为 $6H$。此处只须完整 $p$-主分量非平凡，首位可以为零。

对所有充分大的普通分裂素数，137 另有精确入口（a091/R28原integral Robert补篇已付全部ordinary范围，R158末节归先；只有另BSV比较有子族限制）。令 $F_{0,h}=\mathbf Q(i)(E_{137}[\bar{\mathfrak p}^{\,h}])$。R155 对同一研究素数证明
$
 \Sha(E_{137}/\mathbf Q)[p^\infty]\text{有限}
 \quad\Longleftrightarrow\quad
 \exists h\ge1,\ V_{p,h}\notin (F_{0,h}^\times)^{p^h}.
$
因此，若对每个有限 $S$ 在其外找到一个允许的 $p$ 和一个可依赖于 $p$ 的 $h$ 达到右式，就完成 A。一般目标仍允许惰性 $p$、其他分裂分支以及 219 成功。见[R155 单轴判据](results/R155-the-one-axis-power-test-for-the-original-robert-derivative.md)。

## B. 须控制的具体量

R149 已证全部 32 个固定旧伴随值非零。R150、R152 把每个原旧嵌入的有号角与相应三重积投影比较；R153 在反圆分增广处的特征零局部环中给出实际 Robert 类 $c_{\mathfrak a}=u_{\sigma,p}\mathcal T Z_\sigma$，其中 $u_{\sigma,p}$ 为该环的单位。于是派生 Robert 类 $z_p=(c_{\mathfrak a}/S_{\rm ac})(0)$ 等于增广单位乘 $\mathcal T'(0)\kappa_{\sigma,p}$。R154 校正了所需紧 Selmer 控制，原类的特化仅用自然单射。R155 中 $V_{p,h}$ 读出的正是 $z_p\bmod p^h$。固定旧伴随值和普通角级数在特征零下非零，所余问题是上述指定派生类对足够多的不同研究素数非零。见[R149 固定旧值](results/R149-all-thirty-two-fixed-order17-critical-values-are-nonzero.md)、[R153 原类比较](results/R153-the-original-angular-series-and-the-anticyclotomic-robert-class.md)和[R154 控制](results/R154-compact-control-at-the-anticyclotomic-augmentation.md)。

[R157](results/R157-the-marked-isogenies-in-the-original-robert-derivative.md) 将 R155 中的全范数写成保留全部旧标记的 Kato theta 同源乘积；首层还给出两步同源的明确权。其[去平滑形式](results/R157-supplement-the-fixed-odd-miller-function-in-the-original-robert-derivative.md)以固定 $K(E_{137})$ 中的 Miller 函数 $g$ 表示这些值。研究素数变化时，所取的除点、范数域、对数权和幂指数同时变化。须在该指定乘积中证明非幂。无分歧类群中其他类的存在或某一因子自身的非幂，尚未给出这个结论。

R132–R148、R151 和 R156 保留另外一条途径。两条完整原角表已有绝对定标、共享标记和特征零有限截面集。R128–R131 以及已归先的私库补篇给原 137 角与所标 Miller 响应的比例，比例可含未知的 $c_p$；已知几何余子式本身的非幂供给仍须传到原角。历史全局清单保留较早的局部预算和精度条件。见[R156 二变量迹](results/R156-the-complete-two-dimensional-original-theta-transfer.md)和[历史全局清单](notes/gaps-through-R134-20261206.md)。

补充：R156 的固定 121 点与有向 441×441 点重现式使用实际 $P,T$，但全加权和只是精确恢复原点值；它不把某一新标记的非零自动传给原角。先前完整缺口措辞另存于[截至 R154 的清单](notes/gaps-through-R154-20261207.md)。

## C. 同一条曲线的整个通常群

A 后还须对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并证明有限个剩余素数的全部通常 $p$-主部有限。两项合在一起方能得到该曲线的整个通常 $\Sha$ 有限。现有固定素数证明和有限层证书只覆盖各自指定的情形。

## D. 两标记交比与原导类的不同读数

R157第三补篇证明同一固定g的两标记交比C非挠，并与R112完整Heisenberg测试独立；这是正密度辅助输入。实际V的局部阶同时受connected Frobenius的ρ−1限制，在原−I ray上恒为幂。因此新输入须通过真实允许射线上的完整带权乘积进入原导类，不能直接以C或Z的单值代替它。R372的新绝对乘积仅具体化固定伴值和系数的例外集。


R155整指数补篇把有限primary时的未知b_p整除性分成原Sha全长度、integral反圆分Bockstein和原局部log指数；未给横向上界，也未排b_p=0。所有长度公式保有限primary前件。


R158的高代数权与原导类在精确p^{2h}商相同，研究p改变时高权和域也变；两个p处局部零，所以非零临界值不直接给全局非幂。


R158惰辅助射线让原两mark的全部cofactor网格忠实读取b_p，并提供两个方向的辅助q；其完整norm-one乘积自身的横向非平凡仍缺，不能把固定C的Kummer独立偷换为全mask独立。


## E. 原tame单位的更强有限精度目标

R159给两原g_d在忠实tame格的精确class指数；其global p³非幂足给whole-primary零，split原R8的local p⁴非幂亦然。尚无无穷研究p的成功供给。class p-rank、class length与local regulator指数不同，非零p-adic logarithm不能替代所需上界。


R159两辅助素补篇的mod p证书是必要且充分的，但给定p的自适应Chebotarev构造需要r个辅助素，仍缺无穷p的r≤2。不得把原R112 −I处几何nonpower或R158全mask直接当新增导子的canonical Kolyvagin类。


## F. 两曲的单一固定原source

R160统一两个ordinary原test为K′上同一个固定g_+的同一个complete mask。其在某h非幂 iff至少一条usual primary有限，适用所有大split p。所余无限量词仍为每个有限S外找到这样的p、h；两函数的±投影及fixed Euler-unit除法不证明它。


## G. 固定有限群尚不固定原角乘积

R161已付真实有限合同群、完整相位及原种子。所缺在每个变化的Q上，全部angle到合同类的具体排列和相应原乘法矩；有限operator alphabet不等于该乘法矩的固定Galois读数。


## H. A moving-centre rank statement must retain the identity value

R162 proves actual full-mask Kummer independence, at every fixed p,h, for any finite family of distinct Gaussian non-torsion translates and all but finitely many Gaussian specializations. These exceptional sets depend on p,h and may contain the prescribed identity reading. Its O(n²) collision divisor bound is not a determinant denominator estimate. The needed high-nullity congruence for one common matrix still has to follow from the two usual conditions at the actual original mark.


## I. The actual Hecke averages retain arithmetic identification as a gap

R163 pays the complete Hecke frame relation and its nonzero 18^{16} forcing. Giving each translated omitted-end table the original usual-primary implication would discard its nonzero mass. The Artin–Schreier dimension lower bound and the inhomogeneous equation are proved, but no bounded-dimensional arithmetic space containing their whole orbit has been obtained.


## J. Exact binary theta forms still require their original CM values

R164 identifies both whole original middle-jet sequences at one fixed CM point and the actual divided ordinary quadratic digit. The outstanding nonvanishing concerns that CM evaluation, not the q-expansion at a cusp. No infinitely-many-prime result follows solely from the integral Fermat-quotient coefficient formula or from the real-period and sequential-period literature reviewed with it.


## K. Matching all named local types still leaves a global Hecke question

The second R163 harmonic supplement constructs actual integral/residual edge classes with the E1 or E137 types at every named old and added place, and the correct Q-new sign. It retains the whole original angular row. No assertion identifies their localization at the simultaneous good-prime elliptic Hecke system or their arithmetic marked image. A compact representation type does not specify those unramified eigenvalues.
