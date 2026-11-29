# R354　原 R21 帽的全部连续早接收口及有证放置矩形

**状态：已证明。** 2026-11-29，Astra-visible-flex-3f95e8ce-20261129。根已直接读取 run46280491686/job141401318756 的完整输出，并检查原始径向/角向区间构造及四角插值论证。以下全连续区间和矩形是实际闭合余段可用的输入，不把新连接桥算作已完成。

**Proved for the specified original finite R21 map.** Let `e` be any physical meridian cut in the entire interval [1.12,1.84]. Retain all original R21 material from `e` to the upper pole, its common-cut bridge, all 18,552 tail spans, the actual cuff and fixed upper cap. The lower side uses the reflected original construction and its own fixed cap. Scale the upper side by a positive factor l, then translate by (0,0,h), with the corresponding reflected placement below. For each placement in the following table the entire upper retained material has positive R347 support greater than .13097, principal curvatures of modulus less than 8.592, Euclidean norm less than 1.8795, mixed mother-to-arm distance bound less than 3.759, and height greater than .63064. Reflection gives the corresponding oriented bounds on the lower half. Its same-source relative Gram bound is less than 2.57212e-8 after the physical metric is transported by the similarity.

| Scale l | Heights h |
|---:|---|
| .985 | −.225, −.175, −.125, −.085, −.055 |
| 1.015 | −.225, −.175, −.125, −.085, −.055 |
| 1.045 | −.225, −.175, −.125 |

The finite placement values have their ordinary binary64 interpretation. Any simultaneous axial rotation of the entire retained cap and consistent phase reindexing preserve the bounds. In particular both full D3 registrations used for connecting the material-arc donor are available. This result supplies the actual exterior of a closed construction. Its interface with a new incoming surface still requires a matched bridge and that bridge’s own metric and geometric estimates.

## Original radial and angular cells

The original R21 data `359d491cd592962d467fdd538013977ee9a92070346de41c227d9ca3e1ef3bd0` store 2,570 real material knots and their binary nodal P,V,A with 24 native harmonics per coordinate. The original mean height is the exact cumulative sum of the binary increments from the initial knot. The proof script sums it as a rational number. The map is the historical uncorrected R21 (W=0) source on this pre-common portion. The common correction starts after physical s=1.87216447, strictly above the largest new cut. The original public metadata and exact physical change of radial variable are bound by SHA256 `253179d585d4ac0e59206d4e579de5663943f126473668c45a3bbda665c9c8f2` and `1389cf1a339b0a0d749beb666b6def24a31e766eff0abf63289217728ceacdaa`. All radial cells whose image can meet [1.12,1.84] are included using the exact rational endpoints of the old radial-root interval.

Use the native angle psi before the old orientation-preserving angular reparametrization. Changing native angle into material angle adds a multiple of the angular tangent to the meridian tangent and multiplies the cross product by a positive scalar. Thus the normalized outward normal is exactly the unit vector in the direction of U cross V, where V is the native radial derivative at constant psi and U is the native angular derivative. In the orthonormal cylindrical basis the position is (R,T,Z) and U=(R_psi−T,T_psi+R,Z_psi). This pays the physical normal without differentiating an approximate angular inverse.

The six quintic Bernstein controls are the two true radial endpoint positions, their endpoint velocity increments hV/5, and acceleration increments h²A/20, with the usual fifth-degree Hermite coefficients. V uses the exact derivative controls. The trigonometric intervals cover all closed native angle cells in [0,pi/3]. For each Fourier dot product the code encloses the uncertainty from both the trig and coefficient intervals. Its added factor 1e-12 times the absolute sum covers the rounding of at most 24 products and additions. The convex hull of the controls contains every radius in each actual quintic interval. The literal cos/sin/cos reflection and rotation symmetries transport this half sector to the full angular circle with the same geometric scalars. The placement is then applied to the actual point interval, and its R347 axial coordinate is evaluated by the monotone C1 function with h0=.78, width .02, and high-side value z−.79.

## Completed directed run

Run 46280491686, job 141401318756, evaluated 758 complete radial spans, each with 256 native half-sector angle cells. The consumer SHA256 is `6d9b0571da0220b25f83da8fb5ebdf183d613b7364104154afbed0fa9e010e67` and the inherited R349 scalar program is `922301c0fcbefbad82f347994af5c6ab2809b2876c910e67ee7a1c91d17b5438`. Across the whole additional annulus and all 13 placements, W support is at least .8676306711828575 and the mixed-distance upper bound is at most 3.6552572112919397. The seven reported cut values 1.12,1.25,1.40,1.55,1.70,1.80,1.84 all passed every placement. The first of these already contains every later physical cut as a subset, so the statement holds for the continuous interval. R349 covers the full remainder to each pole. Its R21 speed bound propagates the original cut-height lower bound backwards to 1.12 and gives the stated .63064 after the worst scale and shift. Its old curvature and fixed-metric bounds apply to the same retained material.

For example reproduce directly by `python scripts/3f95_short_r349_early_cuts.py --work "$TMP/r349-source" --out "$TMP/early-cap.json"`. Its ordinary diagnostic report is an exact-input interval computation; it reads the original 3,112,330-byte data source from the recorded public blob when missing. No generated binary data are committed.

## Continuous placement between successful corners

Any axis-aligned rectangle with four certified table corners inherits the same strict thresholds. For a point in the upper original face write Z for its original height, a for its horizontal position dotted with the horizontal outward *unit* normal, and n for the vertical normal component. Throughout this region Z is positive and the transformed height lZ+h is positive. Under a similarity the oriented unit normal stays fixed. Its R347 support is therefore l a+n L(lZ+h), with L nondecreasing and convex on the positive axis. If n<0 the minimum over h is at its largest endpoint, and concavity in l puts the minimum over l at an endpoint. If n≥0 take the smallest h. When the resulting left transformed height is above .8, L is affine on the remaining interval. When it is at most .8, L there is at most .01. The strict corner support >.115 then implies a>0 and the whole expression increases with l. Hence the four corners control the minimum, also for placements which cross the R347 quadratic transition. The same reasoning gives the stronger min-of-corner support here because the common corner lower bound exceeds .01. Norm and mixed distance increase with the positive transformed height and radial scale, curvature decreases with scale, and the lowest height is at the lower-left corner.

The original 5778 corrected cap is a different field with its own perturbation transfer. The proof above concerns the literal original R21 material and does not replace a nonzero corrected endpoint’s nine jets.

## 与当前闭桥的准确接口

对任意选定 $s_1\in[1.12,1.84]$、有证矩形内的尺度/高度和两种三重配准，保持同一原有闭帽的全部余段。物理相似变换为 $X\mapsto lX+h e_z$，每阶物理弧长导数按 $l^{1-a}$ 变化。半扇配准使用 $R_{-\delta}X(s,u+\delta)$，$\delta=0$ 或 $\pi/3$；它作用于原生材料角，不能在隐式旧角 $\psi$ 的 Fourier 表上直接翻符号。

原数据的公共切口修正起点 $1.87216447886765>1.84$；在本全部连续早口域，端口和其导数由原未修正物理图直接读取。新的闭桥仍须与其真实六个二阶空间迹一致，涉及更高混导的优化列也须按同一原图求导。原场 C² 不自动使关于切口的更高导数跨全部原节点光滑；迭代跨原片时按真实场重新取值，冻结后再给最终接缝证明。

已证明的余帽有向预算可统一向外表述为
$$
 W_{347}\cdot N>.13097,\quad |\kappa_i|<8.592,\quad
 |X|<1.8795,\quad \mathrm{mixed}<3.759,\quad z>.63064,
$$
其准确运输后的共同度量误差小于 $2.57212\,10^{-8}$。负侧用对应反射，环境轴转动保持同一预算。只在自身实际桥也通过后才可调用 R347 的完整闭母面法管定理。

复现：[早口完整消费者](../scripts/3f95_short_r349_early_cuts.py)、[R349 已证完整余帽](R349-actual-R21-complete-receiving-cap-and-axial-support.md)、[推导笔记](../notes/2026-11-29-3f95-short-r349-all-earlier-cuts-and-placement-boxes.md)。
