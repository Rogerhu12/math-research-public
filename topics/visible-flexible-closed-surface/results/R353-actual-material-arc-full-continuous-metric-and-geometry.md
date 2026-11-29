# R353　实际材料弧长入口的全域连续度量、几何与严格精化

**状态：已证明的实际有限场全域界与真实误差下降。** 2026-11-29，Astra-visible-flex-3f95e8ce-20261129。根已直接读取下列四个 job 的完整输出并核对实际源/场身份。本结果针对完整输入段；尚未把外接桥或自由边法锥的费用算作已付。

## 固定的准确目标与实际空间定义

令 $\Gamma$ 为 R351 的准确闭合曲线，使用其唯一闭合根 $w_*$ 和原准确矩 $A_*$。终止小数在以下物理目标中均指准确有理数。设 $c=.4,d=.018,\epsilon=.0001$，
$$
 f(s)=1+\epsilon s^4\quad(0\le s\le c).
$$
记 $f_0=f(c),p_0=f'(c),c_0=f''(c),j=(1.44-c_0)/d$；在 $s=c+y$、$0\le y\le d$，令
$$
 f=f_0+p_0y+c_0y^2/2+jy^3/6.
$$
记这段末值为 $f_1,p_1$，取 $\mu^2=1.44/f_1$，在后段 $s=c+d+y\le.781$ 令
$$
 f=f_1\cosh(\mu y)+p_1\sinh(\mu y)/\mu.
$$
同一个准确目标为 $g=ds^2+f(s)^2du^2$，与分辨率无关。负侧用同一原构造的反射。

实际二进 PVA 定义圆柱三重角谱位移 $D(s,u)$，每个原径片内使用准确的五次 Hermite 插值，不另行截断任何已保存模式。原始空间场是
$X_0=\Gamma(u)+s e_z+D(s,u)$。在 R351 已证明的真圆材料平台，以精确旋转面
$Y=\Gamma+(f-1)N/.63+(Z-s)e_z+s e_z$、
$Z'=\sqrt{1-(f'/.63)^2}$ 作同一双变量刚肩替换
$$
                    X=Y+(1-\chi)(X_0-Y).
$$
角门在 $|u_{\rm sector}|\le.877$ 为 1、到 $.883$ 为 0；径门在 $s\le.4$ 为 1、到 $.406$ 为 0，均用 C² 五次台阶。原始零片 PVA 为零，公共节点 PVA 相同，故这是一个准确指定的有限 C² 空间场。源程序的数值 Cauchy 演化仅产生它的字面系数，未被用作准确 PDE 存在性的替代。

全体相位按 R351 的材料角平移和环境轴转动定义，目标 $g$ 角向不变；因此对全材料角的界同时覆盖全部相位。整个二维肩区在各分辨率均恰为同一准确 $Y$，可装入同一已登记的肩修改和完整真臂；这些固定局部修改的共同诱导度量没有分辨率误差，远离肩的下界见证保持。

**Proved for the stated finite donor and its fixed collar metric.** Public run 46281592345 evaluated all 384 actual radial quintic spans of the fine PVA field `eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36`. The maximum full-domain relative Gram error is at most 2.818766253105726e-7. The coarse donor on the identical physical $f$ and exact R351 material curve has actual supremum at least 3.7692208841096863e-6. Thus the measured change of resolution decreased the actual supremum by a factor greater than 13.37, and the fine field meets the 1e-6 collar tolerance. Its all-time statement follows by the angular shift and axial rigid rotation. The prescribed circular two-dimensional chart holds the actual arm attachment exactly throughout the phase interval by R351.

The unperforated gated finite donor has both principal curvatures of modulus less than 8.64, literal R347 support at least .4985965002388862, norm at most 1.3785937638334609 and mixed distance bound at most 3.4843663986170124. Each cell with possible physical height at or below .348 has bare horizontal displacement from the true unperturbed material curve below .001 and vertical displacement from the corresponding s below .0005. These estimates supply the finite donor input for the complete cap/bridge/arm reach proof. Free-edge conormals or global reach of an arbitrary bridge are outside the claim.

## Actual disjoint radial quarters

| Inclusive span range | Public job | Gram upper | Minimum raw Sylvester margin | Gated curvature upper | Minimum W |
|---|---:|---:|---:|---:|---:|
| 0–95 | 141404791672 | 1.1434888121918647e-9 | 4.880493447392585 | 2.350182755436652 | .894992510449944 |
| 96–191 | 141404791652 | 1.0493054219850529e-8 | 4.880503067581076 | 3.1199174155044433 | .8949936667710445 |
| 192–287 | 141404791611 | 9.608377176782817e-8 | 4.880681387304426 | Gate absent | .8801201891548961 |
| 288–383 | 141404791422 | 2.818766253105726e-7 | 3.4464875280154694 | Gate absent | .4985965002388862 |

Each job independently bound the same fine field and manifest `385d5799a024f1212e6096d2be7e3835839de1c1f000c78429658749e07e6ccc`. The degree-five Bernstein and directed Fourier Gram consumer `462a74701df353a71f39455b9a0692e2ed27abb6c8adbc2ab6a9966eb05c80cb` enclosed 32,768 closed angular cells per radial span, totalling 12,582,912 cells. The geometry program `eacef4d16872d9a93d2a9d17a8e99fc36f7d76f14ad7a3ee54a041ced0b49b0a` used 8,192 per span, totalling 3,145,728. All four geometry subsets returned zero unresolved radial spans. The numerical Cauchy evolution was used solely to produce literal coefficients of these finite maps. The certified position uses the true implicit R351 curve and its true material tangent, with moment-width enclosure (.05523651,.05523652).

The detailed Bernstein, angular Taylor, circle-gate and unit-normal error estimates are in the preceding proof note `2026-11-29-3f95-short-arc-actual-directed-witness-and-pilots.md`. The comparison uses the exact rational witness at s=12403919/16000000, u=−5437041504581863/100000000000000000 in public job 141401318756. Its lower bound involves no numerical derivative of the material curve. Since the protected circular chart has the same exact shape at both resolutions, inserting the same R351 fixed local shoulder modification there preserves the common target and this Gram bound. Both complete attached rigid arms have exactly preserved induced metric. The same nonlocal physical-arm ball checks still require the complementary whole mother in any final closed geometry.

To reproduce the full continuous field, generate `node scripts/3f95_short_arc_field.cjs 6144 960 128 "$TMP/fine"`. Run `python scripts/3f95_short_arc_continuous.py "$TMP/fine/manifest.json" "$TMP/gram.json" --angles 32768` and `python scripts/3f95_short_arc_geometry.py "$TMP/fine/manifest.json" "$TMP/geometry.json" --angles 8192`; the reported four jobs partitioned exactly those same radial spans with the explicit `--spans` argument. The external closed bridge retains a significantly larger error and is analyzed separately.

## 完整消费者的证明

## A lower bound on the coarse field’s actual supremum

At the exact rational physical pair s=12403919/16000000, u=−5437041504581863/100000000000000000, the angular and radial rigid gates vanish because s>.406. The literal true map is Gamma+s e_z+D and E=|e_z+D_s|². The exact Gamma therefore cancels. Form the six radial quintic Hermite derivative weights as rational numbers at this one s, multiply by the exact dyadic PVA coefficients, and sum cos(3ju),sin(3ju),cos(3ju) in the orthonormal rotating frame using 62-decimal interval arithmetic. Since the target radial coefficient is 1, the absolute radial error is a lower bound for the true relative operator residual.

For the coarse field `8db3ddc8828cbf1ea7fe68e75b307c9d7ee98624ba69633367a66c272cd82938` (span 143), E−1 belongs to [−3.769220884109687e−6,−3.7692208841096863e−6]. For the fine field `eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36` (span 381), the same E−1 lies in [−7.448731251727442e−10,−7.44873125172744e−10]. The coarse number is a global supremum lower bound. The fine one is a pointwise interval. These two facts are enough to separate the true suprema once a fine global upper bound falls below the coarse lower bound. The witness program content SHA256 is `dd9d8e677d0ba20d89da20ba3df3a99e7270c00acf1b2cefee6bd4ac2c422ff5`.


## Gram enclosure and true analytic baseline

The finite displacement is the exact quintic radial interpolant of the literal binary right and left P,V,A values in every cylindrical harmonic. Its Cartesian positive harmonics have indices 3j+1 and 3j−1 in the horizontal plane and 3j vertically. After conversion to Bernstein coefficient intervals, the R339 directed radix-two transform encloses each angular derivative through fourth order at every cell midpoint. The actual analytic R351 curve uses its unique implicit root w in (.05523651,.05523652), its original exact moment, and its unit tangent T. On the full material circle its curvature is at most 3.65 and its first and second derivatives have absolute bounds 135 and 40000. These follow by differentiating the given ninth-degree step. Only T, its first two derivatives, and their global third-order angular remainder enter the Gram evaluator.

For the ungated field use V=e_z+D_s, U=T+D_u. Expand E−1, F and G−f² before enclosing Bernstein products, using |T|=1 exactly. Angular Taylor enclosures through degree two use the full absolute modal third-derivative remainder. The radial f is the exact quartic, cubic-ramp or constant-negative-curvature solution, including any sub-ulp difference between the physical decimal transition and its binary representation in the mesh. Since f≥1, the larger row sum of the absolute Gram error bounds the relative operator norm.

The exact rigid replacement is a surface of revolution around the relevant horizontal curvature center on each angular window. Its horizontal radial correction relative to Gamma is (f−1)N/.63, its vertical correction relative to s is Z−s with Z'=sqrt(1−(f'/.63)²). The Gram equals the target exactly there. On a product cutoff chi, the finite replacement is Y+(1−chi)(X0−Y). Enclose the small difference X0−Y before multiplying by a cutoff derivative. Each first derivative of the individual quintic cutoff is at most 312.5. If the relative operator norm of the differential perturbation is at most e, its Gram perturbation is at most 2e+e². The code bounds the circle’s small axial correction by its fourth-order expansion in f'/.63 with explicit remainder; throughout the intersecting gate spans |f'/.63|<.007. Finite PVA at the outlet is unrestricted by either shoulder mask.


## Geometry enclosure and earlier actual third level

The separate geometry consumer encloses Gamma from its true initial moment by integrating its unit tangent with its Lipschitz bound 3.65. The error of integrating a midpoint tangent over each angular interval of width h is at most 3.65 h²/4. All six physical jets then come from angular Taylor and radial Bernstein boxes. The signed oriented normal is U cross V. The two Sylvester tests at K=8.64 control the raw principal curvatures. In transition cells explicit second derivatives of the cutoff are at most 160400, and a mixed cutoff derivative is bounded by 312.5². Applying these to the small difference from the known circle bounds the curvature of the actual gated map. The same consumer directly evaluates the literal R347 field; the mixed-distance enclosure uses conservative arm confinement 2.197 and .233. Each cell either lies above the entire .348-height old arm-ball obstruction or has bare horizontal deviation from Gamma below .001 and bare vertical deviation from s below .0005.


### 连续覆盖与向外报告

每个 job 的 wholeDomain/wholeDonor 为 false，是因为该 job 只承担明确的 96 片；四个闭区间 0–95、96–191、192–287、288–383 的并恰为全部 384 片，且每片使用全圆角闭盒。四个实际场和 manifest 的 SHA 相同，所以这里组合的是同一有限空间场的完备覆盖，而非多个不同输入的上界。

为避免把二进显示末位误当更强的十进不等式，可使用下列向外放宽的严格结论：
$$
 \|g^{-1/2}(X^*e-g)g^{-1/2}\|_{\mathrm{op}}<2.818767\,10^{-7},
 \quad |\kappa_i|<8.64,
$$
$$
 W_{347}\cdot N>.4985965002,\quad
 |X|<1.378593764,\quad
 \sqrt{(\rho_{\rm cyl}+2.197)^2+(|z|+.233)^2}<3.484366399.
$$
粗场的同一实际全域误差严格大于 $3.76922088410\,10^{-6}$，因此粗细实际 supremum 的比严格大于 $13.37$。这由一边的实际下界和另一边的完整上界证明，不是由两个上界比较推断。

上述曲率和轴场支撑属于未挖孔的完整有限入口。与原肩/臂的局部改图用 R351 的准确二维同位区处理；外接桥、其相邻法球和完整全闭 reach 仍须按最终真实场另证。更高的两级实际观测在数值笔记中保留，不将它们没有运行的连续证算到这里。

### 复现来源

- 实际全域运行：[46281592345](https://github.com/Rogerhu12/math-research-public/actions/runs/46281592345)，冻结触发 b3c2f1ab5676b4593a67b1d7dea6ab73b05e4773。
- 有向下界见证：[46280491686](https://github.com/Rogerhu12/math-research-public/actions/runs/46280491686)，job141401318756。
- [连续 Gram 消费者](../scripts/3f95_short_arc_continuous.py)、[完整几何消费者](../scripts/3f95_short_arc_geometry.py)、[严格见证](../scripts/3f95_short_arc_witness.py)、[字面场生成器](../scripts/3f95_short_arc_field.cjs)。
- [完整输入笔记](../notes/2026-11-29-3f95-short-entire-actual-arc-domain.md)、[详细区间推导与各数值层](../notes/2026-11-29-3f95-short-arc-actual-directed-witness-and-pilots.md)。
