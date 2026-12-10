# Integrating the two opposite plane reads on every real time cell

**R634, proved at the R607 lock.** A joint price of **385** replaces [626](R634-the-actual-jost-deviation-on-each-signed-cell.md) for the full first insertion above 24575. With the [eight physical rows](R634-eight-and-nine-physical-directions-with-both-complete-optical-arms.md) the remaining Schur dimension is **32015**. Both real directions, and their complexifications, are included.

## What can be integrated on the other label

Use the same normalization $u=x+3s,\ v=x-3s$ as in the [complete plane decomposition](R634-the-full-first-insertion-on-both-physical-feet.md). The two opposite plane reads are $f(u),g(v)$, each of norm at most one in its own normalized label measure, for arbitrary unit coefficient inputs on magnitudes $\ge L=24576$. They include both signs and their individual, constant frequency phases. Let $G$ be the zero-mean periodic primitive of $g$, of norm at most $1/L$ by orthogonality.

Replace the potential by any step function with value $a_i$ in the $i$-th **material-time** slab, not in an optical rectangle. On each interface the map $u\mapsto v_i(u)$ has derivative $J_-/J_+$ with $.754<J_\pm<1.246$. At fixed $u$, material time increases strictly with optical time: from $s=f_{\rm clock}(\tau,x)$ and $x=u-3s$ one gets $ds/d\tau=\ell/J_+>0$ in the interior. Consequently each slab is traversed once; the two boundary circles follow by continuity. Since $dx\,ds=du\,|dv|/6$, the contribution at an interface after summing slabs is, up to sign,
$$
 \frac{a_{i+1}-a_i}{6}\int f(u)G(v_i(u))\,\frac{du}{2\pi}.
$$

The interface operator is bounded by $\sqrt{1.246/.754}<1.286$ times the primitive norm. Include zero outside the time interval, so the initial and terminal contributions are counted too. The complete price of the step part is therefore $1.286\,\mathrm{TV}(a)/(6L)$. The identical estimate holds in the opposite orientation by interchanging the labels. For the remainder use $1.032$ times its material $L^1_\tau L^\infty_x$ mass with weight $\ell$, by the same product of the two Jacobians as in the earlier proof. There is no differentiation of the real potential here.

## Actual constants, including the two root rows

On the exact rows of the [signed mass calculation](../notes/2026-12-10-e68bc6c3-R634-correlated-full-material-wave-mass.md) let $z=\sqrt q$ and $B_i$ be the interval called `avg`, enclosing $z\ell U_{\rm reg}$. The remaining third derivative and narrow acceleration have their own unit-mass price. Bound $\ell/z$ by the harmonic mean of the two true $r_\pm$, i.e. $D/r$ in the notation there. Each factor has the form $k_\pm f'_\pm/\bar Q_e$, since the own characteristic density ratio is $k_\pm$ and the final label derivative contributes $f'_\pm/\bar Q_e$. Both $k_\pm$ lie in the same row enclosure $K_i$ obtained by integrating the signed rate on the inward material intervals. Thus take
$$
 R_i=(K_i[m,M]/\bar Q_e)\cap[.5,1.230].
$$
Indeed the lower end is valid already from $e^{-.259}m/\bar Q_e$ at either end, and the upper bound is the original one on the harmonic mean. If $Q_i$ encloses $q$ and $w_i$ bounds $\int_i q^{-1/2}\,d\tau$, a valid regular error is
$$
 E=\sum_i w_i\max |B_i-Q_i R_i a_i|.
$$
There is no division by the root value of $q$. Directed evaluation with the same 16 signed pieces gives

|Half|$E$ below|total variation below|$1.032E+1.286\,\mathrm{TV}/(6L)$ below|
|---|---:|---:|---:|
|South|263.679616|689199|278.128035|
|North|632.250616|14612553|779.922293|

The last column uses the unrounded operands. The two halves are priced with separate zero extensions, overpaying any common interface. Use the [reader](../notes/r508_physical_material_integral/r634_opposite_planes_by_material_slabs.py) locally as

    python r634_opposite_planes_by_material_slabs.py integrated-signed-r607 refined-physical-clock.json

Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0; the input convention is exactly that of the 626 proof, with the refinement of run 48508857657, artifact 16384887972, SHA-256 0f67a02e731d5c6d2349e36fd15a47498255f10ffe8315c89022b573adcbb616. The compact JSON output with LF has SHA-256 0d1168083ec16a59af35fb671c59468e0fe966a3601f0702801ade0c2c681a2b. The linear program proposes constants only, no assertion about optimality or even feasibility is used. Its rounded binary64 choices are interpreted as exact dyadics. The original 60-place interval arithmetic encloses each product, absolute difference, sum, and both endpoint jumps on these choices. A different choice gives a proof whenever the same directed upper tests pass.

## Both true amplitudes

Keep 40 for the entire equal-foot plane piece and restore $1.032(.56288)$ for the omitted terms on the opposite plane. For the deviations telescope **both** kinds of products, using the cell-integrated loss in the 626 proof.

With each true read bounded by $1.0073$ the joint price, including the directional mean convention, is at most
$$
 \frac{1.000003}3\left[40+278.128035+779.922293+1.032(.56288)
 +(1.032+1.327)(2.0073)(1.189471+6.605717+2.0073(.56288))\right]+4.46
 <384.76 .
$$
The remaining histories, near and far pressure actions and normalization are unchanged.

Use these thresholds in the same eight-wave test:

    3619.93361 2233.58669 1651.19433 1448.06869 808.16952 967.19438 602.09678 433.86935 149.17866 53.20484 18.37138

Each decrease in groups zero through eight is at most $241/(2\cdot3.141592)$, so the new charge leaves each net diagonal at least as large by the same polynomial derivative bound as in the 626 proof. The last two thresholds, exceptional estimate and both positive test vectors are retained, giving the same weak and shifted fourth-order estimates 45.79 and 359/390. On the same 37380-input roster from run 48539611437 with expected length 32020, the exact removals are $350,230,174,140,241,42,66,855,2948,265,49$. Retained and removed LF lists have SHA-256 3876b8f2b0680e91763bf89cde88759d34881fb8b5d6d9cb12196a163e96d783 and 2f17fdbd0300dd26ec92d71b0b38eca5a592a1327baa2a41107854cb9a795d55. The remaining dimension is $32020+3-8=32015$. This is not an estimate of the remaining inverse.
