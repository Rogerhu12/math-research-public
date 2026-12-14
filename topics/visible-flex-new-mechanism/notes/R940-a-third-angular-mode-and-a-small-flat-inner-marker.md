# A third angular mode and a small flat inner marker

This is an input search, with an elementary local scaling calculation. It is not a large exact bending or a completed flat-end graft. The pure third-mode run is pinned to [source](https://github.com/Rogerhu12/math-research-public/blob/7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json).

## Which small-port restriction applies

The [inward flat-end construction R1235](../../visible-flex-larger-amplitude/results/R1235-an-inward-flat-end-on-the-oscillator-cap-gives-a-genuine-shape-change-for-one-closed-rotational-weld.md) already gives the exact marked-flat-disk mechanism. That argument is not reproved here. A tiny *inner marker disk* on a large active exterior is different from confining an entire moving patch inside a tiny fixed *outer mouth*. The latter displacement estimates do not bound the former disk's radius from below by reach. The existing thick radial completion already permits an inner flat radius .04 with reach .29. A separate handle restriction in R657 assumes the particular return handle of R655 and does not apply to a flat marker alone.

The actual issue is the cost of the complete transition, the nonlinear boundary return and the global fixed-metric solve.

## Local scaling and its limitation

On a fixed annulus $r_a\le s\le r_b$, write a height contribution as $\phi(s,\theta)$. For an integer $j\ge2$ put
$$
                 h_\eta(r,\theta)=\eta^j\phi(r/\eta,\theta).
$$
In Cartesian coordinates on the scaled annulus,
$$
 \|D^q h_\eta\|_\infty=\eta^{j-q}\|D^q\phi\|_\infty,\qquad q=0,1,2.
$$
This is the ordinary chain rule, including the angular factors because Cartesian differentiation is performed after a full planar dilation. Thus a **fixed finite** second-derivative cost of a normalized third mode is multiplied by $\eta$, whereas a second mode has no such gain. This statement neither bounds the donor's constant nor proves its nonlinear matching to a prescribed exterior.

For a smooth graph at an umbilic pole invariant under a rotation through $2\pi/3$, the quadratic Taylor part is radial and no first or second angular mode occurs. If its induced rotational metric has positive pole curvature $\kappa^2$ and the pole orientation is fixed, the quadratic part is $\kappa r^2/2$. Subtracting the rotational realization with the same pole metric removes this quadratic part. The first allowed nonradial Taylor term is
$$
             r^3(a\cos3\theta+b\sin3\theta).
$$
On a smooth small branch for which a phase $\pi/3$ exchanges its signs, any axis-mean coefficient is even in the amplitude. Its first possible change after the matched quadratic term is quartic in radius. These are Taylor and symmetry statements for the stated smooth local graph; they do not assert that an arbitrary $C^2$ immersion has this expansion. In particular one must still control the entire nonlinear mean field, rather than only its third harmonic.

A useful donor must have bounded reference curvature as well as a controlled bending field. The slope and the bending height have different scalings. The old enormous normalized mode constants are not silently discarded. No value of $\eta$, global graft or machine-representable completion has yet been certified.

## Regular pure third mode on a different closed reference

Use meridian arclength $t$, radius derivative $r_t=\cos\alpha$, and downward height derivative $z_t=-\sin\alpha$. For angular order $j$ the regular linear mode satisfies
$$
 u_t=\sin\alpha\, f,\qquad
 f_t=(j^2-1)\frac{\alpha_tu}{r\sin^2\alpha},\qquad
 w=\frac{rf+(j^2-1)u\cot\alpha}{j^2}.
$$
At the pole,
$$
 u\sim\frac{j\kappa}{j+1}t^{j+1},\quad f\sim jt^{j-1},\quad w\sim t^j .
$$
The source integrates regularized variables and shoots $u(\pi/2)=0$. Its exact linear second-form entries are
$$
 A=(j^2-1)\frac{u}{r^2\sin\alpha},\quad
 M=\frac{j^2-1}{j}\frac{u\cot\alpha-rf}{r^2},\quad
 N=-\frac{\alpha_t}{\sin\alpha/r}A .
$$
Their leading size is $j(j-1)t^{j-2}$ with signs $+,-,-$. Hence the regular third-mode polar coefficient is $6\,\text{cut}$ multiplying $\rho$, rather than the second mode's nonzero constant. The pole is isotropic. With pole mean correction $\mu$, its metric compatibility is
$$
                  2h_2/\text{cut}^2=2\kappa\mu+\mu^2 ;
$$
the squared third-mode coefficient is not subtracted from the constant pole equation.

The new meridian is an explicitly supplied nine-term trigonometric profile. A floating search selected it by its regular third-mode return and full linear curvature diagnostic, and the native run recomputes the shooting root at tighter ODE tolerance. Its approximate reference diameter is 2.078 and maximum reference principal curvature is 2.985. The linear amplitude suggested by the antipodal material test is approximately .281, but its formal linear focal ratio is about 1.453. Thus the linear trial does not satisfy the required thickness; the nonlinear calculation must actually improve it. The established single-mode affine obstruction is not being evaded by calling this trial a solution.

## The different waist reflection and a valid material diagnostic

For $j$ set
$$
 S_j=
 \begin{pmatrix}
 \cos(\pi/j)&\sin(\pi/j)&0\\
 \sin(\pi/j)&-\cos(\pi/j)&0\\
 0&0&-1
 \end{pmatrix}.
$$
The lower half is obtained from the upper half by $S_j$ and the material reflection $\theta\mapsto\pi/j-\theta$. The radial parities of harmonic number $n$ are exactly those in the previous construction, while the physical angular frequency is now $jn$. The same explicit waist Hermite projection uses this $S_j$ on all position and derivative jets.

When $j$ is odd, the cyclic symmetry and meridian reflection imply that the lower point at $\theta+\pi$ is the negative of the upper point at $\theta$. Indeed $(\pi/j-\pi)$ is an integer multiple of $2\pi/j$, and composing the two planar reflections gives the remaining half turn. Therefore the opposite material pair has chord length $2|F_{\rm upper}(t,\theta)|$. Comparing phases $0$ and $\pi/j$ gives the exact rigid-registration lower test
$$
 \delta_{\rm mat}\ \ge\
 \left||F_{\rm upper}(t,\pi/j)|-|F_{\rm upper}(t,0)|\right|.
$$
The new recovery code evaluates this test, instead of applying the old four-axis formula to a third-mode input. It still computes actual metric and principal curvature from integrated positions, including the waist correction.

A phase translation alone leaves the whole static image unchanged. No positive unmarked displacement is asserted for these computed spheres. The missing steps are a sufficiently large actual static input, its controlled flat-end replacement or direct construction with that end, and the all-time global geometry and fixed-input precision tests.

## Scope of the existing flat-grip theorem

The [twofold near-umbilic flat-grip construction](../../visible-flex-larger-amplitude/results/R1390-a-twofold-near-umbilic-polar-disk-with-a-genuine-flat-grip.md) has now been checked against the proposed local insertion. It proves actual local disks with a redesigned inner rotational metric and convergence of the outer Cauchy response, including its derivative on a boundary-input neighborhood. Its last section still requires a **genuine bounded right inverse for the full closed shoulder-and-cap return** before the small outer mismatch can be removed. It does not keep arbitrary prescribed outer two-jets exactly unchanged.

That theorem uses the even, pi-periodic Fourier class and a sufficiently small pole-anisotropy neighborhood. The present pure angular-three symmetry is a different class. The elementary r-cubed scaling established above neither extends its inverse theorem to that class nor supplies a full closed return. Even where a fourfold or twofold local theorem applies, small normalized insertion data alone do not pay the global matching equations. If the positive-curvature metric on the removed polar patch were required to stay unchanged, Gauss would itself prohibit replacing it by a flat patch; the contemplated design explicitly permits changing the inner static metric before it is frozen.

Accordingly the current numerical third-mode sphere is only an input search. A successful large static result would still need an applicable flat-end construction and a verified closed return, in addition to the already recorded actual-metric, tube and marked-chord tests. The existing marker-to-image-change argument is not repeated here.

## The first complete pure-three calculation

**Numerical evidence.** The [general-mode source](https://github.com/Rogerhu12/math-research-public/blob/7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7ae49e1bad0f21163ec8f1c8f1feb0e2563b1f32/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49246848545 completed its linear-kernel, Jacobian and actual zero-amplitude checks. The native shooting value is p0=0.05800585196567077; the normalized polar curvature is 0.8889969532726041. The true linearized residual is 3.959778843755418e-10, the finite-difference Jacobian defect is 2.3905120294289567e-9, and the actual rotational baseline metric error is 7.882583592882346e-14. These checks validate the implemented mode-three powers and signs at their tested precision, not a global nonlinear existence theorem.

The following are actual Cartesian metrics **after** the reflected-waist correction, and actual antipodal-chord diagnostics under the phase pi/3. Each row retunes the static radial metric; this table is not a frozen-metric refinement sequence.

| amplitude | actual metric error, ppm | marked antipodal-chord lower bound | sampled local focal ratio | maximum abs h |
|---:|---:|---:|---:|---:|
| 0.003 | 0.000521590588 | 0.00666165111 | 0.623553462 | 0.0001116836 |
| 0.006 | 0.00241869806 | 0.0133219647 | 0.626906798 | 0.0004465531 |
| 0.01 | 0.00638414988 | 0.0221980607 | 0.631393114 | 0.001239196 |
| 0.015 | 0.270520207 | 0.0332734451 | 0.637265980 | 0.002906922 |
| 0.022 | 20.1480376 | 0.0442457210 | 0.673694866 | 0.07706667 |

At amplitude .015 the working GC peak is 9.284429381507724e-7; the actual metric is below one ppm. Its marked chord is still only 0.0332734450688722, far from the required scale. At .022 the working peak rises to 0.0000693992988227626 and the independent peak to 0.00006939073900153316; 100 steps reach the iteration limit. The mean metric parameter moves to .0829983 and the radial log-scale to .07707. The omitted Gauss mode 45 is 1.09578e-5 near x=.76798, but the largest Gauss mode is the **mean**, 5.68635e-5 near x=.47556. The failure cannot be assigned to the angular tail alone.

The .022 raw waist position, tangent and second-jet discrepancies are 0.000005357711586384539, 0.000008664005816392747, 0.000022528913005997423. The implemented projection pays these; the returned corrected discrepancies are at rounding level. Its largest tested correction jet is 0.0003915291778282537. At .015 the corresponding maximum correction jet is 0.000008901205840058934, already included in the metric error above.

Continue from the better .015 state with higher angular and nested radial resolution and smaller amplitude increments. There is no flat end and phase alone leaves the whole image unchanged. Neither the local focal sample nor this small chord proves the final reach or amplitude requirements.

The .015 state SHA-256 is `b253e73ce1afeba2dfe3293e50cbb5c9183bd42956dd50e05266b4eb741a73fd`, positions `34e3bb99fa9bf1db58237c3b61e1adcd2225bf9c6ff6cd3861c1b3c97ddcd809`; the .022 state is `039185e0da87919f4999f34b80c939abe01909dbc800eaa365370990775c25a6`, positions `c549b48ee87bfd47a3f2decfa1286000b0b28fc5f495f31ace0f161a54f7b524`. The report containing all stages is `a3eee56a8bbfb8692e610f581eacd3f78e23d6c70536b5180a2e4715b893df89`; archive 16735291347 SHA-256 e0de92cc108ccfd0b89c74f3cd382c69f3843ed05b9b554992114f39c2bf7477. Runtime 2783.485 seconds, peak memory 2646 MiB.

## Frequency 72 and small amplitude steps improve the actual third-mode sphere

[The third-mode refinement and small-step continuation](https://github.com/Rogerhu12/math-research-public/blob/803ffe03f7f6beefa291e37dc3e96bf0474055a4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/803ffe03f7f6beefa291e37dc3e96bf0474055a4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49255961436 preserves the genuine regular C3 input, extends to 24 harmonics and bisects the indicated radial bands. At amplitude .015 its actual corrected metric error falls from .2705202072 ppm to **.01497014362 ppm**; the opposite-label chord is .03328490754 and the sampled focal ratio .637143276. The metric coefficients are retuned, so this is not a same-g convergence statement.

The next .016 state has actual error **.07622934664 ppm**, opposite-label chord **.03534475431**, sampled radius 1.042969875433, curvature 3.069409213157 and focal ratio .640260268940. Its metric coefficients are [.00503557619649167,.0023400247568518225,.0008249017103796172]. Its physical pole stays umbilic, with common principal value .8888178239863. The final independent GC peak is 2.777709096e-6, chiefly a mean Gauss term near x=.99488 and mean Codazzi near x=1.40220. The unprojected waist discrepancies are 9.4253e-9, 8.6600e-9 and 2.0679e-8; the explicit correction has maximal jet 2.1032e-7 and is included. The prescribed reflection is satisfied to rounding error, not asserted as bitwise equality.

The chunk limit interrupted the .016 solve after fourteen accepted steps and 2533.15 seconds, with 8439 MiB peak memory. It wrote a resumable .016 state **299b075394a459dd9ace3ff4abe9caa55257b19897130d717c9dca9a27f23491** and actual positions **eba5d7eaee0fdeeff4b12cf52ac7f63d57ceedd93c30736f2d9a2a0af413dbc9**. The improved .015 state is **99bdbce9eaeb780c2a872a3640b769942a8a16825a8ae5e931c32348fa431b07**. The report hash is **d5b5c64680fd1873cb7eb49b3d538982faeaa1356bc23871bc80e014f3126b11**. archive 16740015250 SHA-256 1ad24f02fd874744ed9539264ea3effe1ef7732ddf1d0420a7dc66938420cc92.

The saved state is being continued. Both the small-step continuation and treatment of the radial mean defect remain necessary. No large marked displacement, whole-surface reach certificate, matching flat grip, or image-changing transfer for this C3 input has been established.

## The third mode with the complete moving metric background

**Numerical evidence on the full regular C3 sphere.** [Source](https://github.com/Rogerhu12/math-research-public/blob/af955fdf1eba839dc6ceb3f4b12845f74b4bfb31/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/af955fdf1eba839dc6ceb3f4b12845f74b4bfb31/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49265896493 keeps all 24 harmonics, the entire previous state and the three smooth metric profiles. It reparameterizes the polar coefficient independently and subtracts the exact current rotational background. In the nonzero-metric baseline the normalized GC residual is zero and actual metric error 5.699885009945315e-12. The restored-state directional Jacobian defect is 9.69049898658092e-9.

After 85 accepted steps at e=.016, the working GC peak is 4.214351318706893e-7 and the independent peak 3.9797514996822023e-7. The actual closed-position metric error is **0.0107699380544 ppm**, reduced from the earlier .07622935 ppm at the same amplitude but a different fitted metric. The actual antipodal-chord difference is 0.03536057224238631, the sampled radius 1.0424031262840725, actual maximum curvature 3.0696133130559335, and necessary local focal product 0.639954902802543. The actual metric maximum lies at x=0.10155574287564274, theta=0.5781403147231217. The maximum waist correction jet is 4.2670525529642234e-8.

The metric parameters are [0.004666470283453007,0.0016785241082388853,0.0007953407618575885], with h2=-5.210130770709498e-7. The pole is umbilic with mean 0.8889562531422011; 0.011344102688759567 is the regular leading frequency-three coefficient, not a polar anisotropy. The remaining residual is mainly radial: independent frequency-three Gauss 3.09854e-7 at x=.952372, Codazzi 2.16368e-7 at x=.9601226053, and the other Codazzi equation 7.04347e-8 at x=1.3693574294. The continuation therefore adds knots in those bands while preserving every previous direction and starts at .017.

This is a free-metric static search, not fixed-g convergence and not a macroscopic continuous flex. A planar inner marker is one possible route to true image change, not an extra requirement imposed by the topic. The general finite-amplitude positive-waist transfer currently uses an unequal positive polar tensor; a higher polar jet could replace that observation only after its actual inverse and image-change argument have been supplied.

State SHA-256 e9274af124b9ffee41c205762b404b8773a73838d0ac7a067a07cf755af397b7; actual positions ede03839355d1cab8feb12bef2667aab7f08a30ad14b2dcccf4061d65d52fc84; report 4f8927997f18c78750cfbe4f2330d099521aa403a37b40fd567f01cc1c22f702; archive 16744560050 SHA-256 aab783ade7ee0bf0ec4676ba747fb5b122b86f93b6b18baffdb06cb547c879df. Time 2469.28 seconds, memory 8296 MiB.

## 三角模动态完整度量连续推进 .017 至 .021，.022 待续

[源码](https://github.com/Rogerhu12/math-research-public/blob/ca628ff190ff8f1ed94256ede55bf85150ded187/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ca628ff190ff8f1ed94256ede55bf85150ded187/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49274369080；archive 16747049257 SHA-256 5973d3503f2c5f338853eedc85f56623476cb99a81e6f1e04d0bd621fd1a5f52。保留 24 个谐波（物理最高频72）、全部三个形分量、三个内部 g 参数与 h2；对此前独立残差峰增添 [.94,.98] 和 [1.35,1.38] 径向中点。恢复态全 Jacobian 差 1.029328818e-8。

| 幅度 | 接受步 | 工作 GC 峰 | 实际完整 Gram（ppm） | 真对跖弦量 | 必要焦比 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.017 | 28 | 0.000001164774266429144 | 0.03057140739413823 | 0.03747383832189666 | 0.6412009817423407 |
| 0.018 | 28 | 0.000004035052784053562 | 0.09924456636500574 | 0.039527359561813746 | 0.6429620864623998 |
| 0.019 | 28 | 8.564131958212128e-7 | 0.04967648703502192 | 0.041575699946481914 | 0.6455824144932634 |
| 0.02 | 28 | 4.3360714663330107e-7 | 0.07097779201162331 | 0.043604415059462776 | 0.6481120661107206 |
| 0.021 | 28 | 0.0000023331919801220842 | 0.2020092162997543 | 0.045688404143595096 | 0.6509713966695719 |
| 0.022 | 3 | 0.00032415407972910006 | 66.54839009212488 | 0.047554201776950134 | 0.6546567054028548 |

前五幅均为实际位置逐点测得小于 1 ppm；全时族并未由这些离散幅度建立。末幅 .022 仅接受三步便到分块时间点，真实 Gram **66.54839009212488 ppm**，不能列为成功态或衰减极限；原样保存继续。其独立 GC 峰 .00032432329985131224。

已过的 .021 态：半径 1.0389786904627691、主率 3.1327466224529794、腰校正二喷 .000010483799147257417，g 参数 [.015145599193336249,-.014139405666214735,-.0038568664778514616]，h2=.0003991685931635846。状态 `8350b28e9be29839ed65af4cf02b0bb0c9aeca7491f269d356b934d9c81b05ba`，位置 `4433acf498ea448ad552147789eb7d77636ad5f0ab4df9302016032e0d782b1c`。
.022 待续态 `af81d58957fe1ec6adeb93982a86dd063cc08d92e359a4a61ae18b405861a04a`，位置 `8509f992b30c326196696a59ba37e65675e945eed9a074607232a1f6da11a445`；报告 `c782f14f9dc5fe80339aceafb8786e3ef2de43de4fc66aa7d374692e36c768c5`。2416.42 秒、8554 MiB。

这些仍是自由选择 g 的静态输入。纯 C3 没有原半转对称；非零三喷也不能替代旧转移中不等极主率的所有用途。GAPS 中列出的新返回对称、极点矩阵/应力列及光程三个门均保持未解。

## Continuing the unfinished .022 stage and changing to actual position variables

[Complete C3 continuation](https://github.com/Rogerhu12/math-research-public/blob/393468800fd8f40001a94e2979ac93ebaffad762/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/393468800fd8f40001a94e2979ac93ebaffad762/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49283004022. The resumed .022 stage accepts 28 steps and yields actual relative Gram error **.590533509426 ppm**, with true antipodal half-chord diagnostic .04757406731 and focal diagnostic .65459887789. State SHA-256 4c77d1b5137e2da997516ebe76316f9cf265aba79b764b4f7352740dbf2ae5cc; physical positions a94285f0c8110156e9246b40db017a7e91a93fb0cc6dca8cd5cce72c87c59a52.

The exploration then performs 28 steps each at .024, .026 and .030. Their actual errors are respectively **3.48915052661, 10.6365635998 and 120.527784037 ppm**. The corresponding focal diagnostics .66042999498, .66988159393 and .68011258176 leave substantial local curvature room but do not cure the metric failures. The .024 state is b3dd2434bc6078698204c4a1e31d5857867cc99cacb58e151bbc19085c104605, positions 12bbbf176065c912e1d4a964824a9015d6c81e9d68771472f7d2f8f83d7d8db3. The .026 and .030 states are 2061f974b2597e4149e21360ac49b3491f2d24556b23fdfe0d446286c26e0a8c and f5d1099154853ebc5c68d2c8eed6ca8f743c19a71bb0defa284a1bd9fa0827fe. The last actual waist-correction maximum jet is .00554029715. No stage after .022 is registered as passing one ppm.

Report f9cd583074c255c5c3711d3e91c59760e035b71deec5638cf653c7e392e9ccc8; archive 16752741321 SHA-256 982633ff933fc11bb47aecba292da82f3f167e376cd4a7d35ff799afad2db504. Total 2013.050 seconds, peak 8555 MiB.

The next solve starts from the **actual .024 positions** and pays their true Gram tensor directly. The position is represented as the known rotational reference plus Cartesian corrections, so the radial splines need not re-approximate the whole reference surface. The [full direct-position construction](R940-direct-cartesian-gram-equations-on-the-ninth-alternating-waist-sphere.md) specifies the corresponding C3 Fourier basis, actual chord and curvature derivatives. The three previously documented moving-transfer gaps remain open.

## Direct C3 Gram correction succeeds at the old chord; the next arbitrary step fails

[Direct C3 position solve](https://github.com/Rogerhu12/math-research-public/blob/94d4c344d733d3c69c0b457c58a3efa6b2c77d38/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/94d4c344d733d3c69c0b457c58a3efa6b2c77d38/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49295612220. The complete C3 Cartesian basis fits the previous .024 physical input, including its actual waist correction. The fit has radial Fourier errors 1.069e-8, 2.773e-6 and .000707582 through the first two derivatives. Before solving, the independent actual metric is 2.16353735519 ppm. The actual metric and curvature Jacobian gates have finite-difference defects 6.180e-9 and 6.651e-9; the true antipodal-chord derivative defect is 5.251e-11.

Holding the actual half-chord difference .0513800138114 for 20 accepted steps reduces the independent metric error to **.637769102896 ppm**. The focal diagnostic is .66047205920; radial support is .73581143051 and the support-to-radius ratio .70818765509. The four metric coefficients have moved slightly, including h2=-.00167981292921. This is a new sampled static surface with the true C3 closed-sphere symmetries. It is not fixed-g refinement. Its state is ec1bec7b2ef499b984d4455b51650d8c2224a147703b9bcf9171b341042caa6f.

The next .053 target receives 20 accepted updates but reaches only .0526762725440. The actual metric is **486.062028539 ppm**. The working focal diagnostic .97152745783 misses a finer-grid peak, whose diagnostic is **1.04609980780** near x=.4134789126, theta=.1308996939. This step fails both the metric and geometric gates. Its state is 47855c83aa02d4e20cceb90870897804d5536ba42d13a355c0748dc7b2c00fcb.

Report SHA-256 843f4f5539b2332b2887609cd56e669f3f644aebf946ff79c9adf99b8719f4ae; archive 16759030995 SHA-256 5bf72f6968fe48d33b97744c38c0ca864301766426b25adde72e930a057d6d22. Total 1362.507 seconds, peak memory 4841 MiB.

The continuation uses the successful direct state and the earlier completed .022 actual surface for a physical secant predictor. It adds the exact angular first/second-derivative step norm and checks the fine-grid curvatures during every trial. The failed .053 state is not the starting point. The three C3 moving-transfer hypotheses remain unchanged and unresolved.

## 2026-12-14 — Actual .053 chord with the curvature spike removed

[Direct position source](https://github.com/Rogerhu12/math-research-public/blob/ab972114128d999281fa92d93ec75f475a394150/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ab972114128d999281fa92d93ec75f475a394150/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49301769161 restores the accepted .051380013811318515 state. The extrapolation from the older .022 physical solution would give 336.107268738 ppm, so the 50 ppm trial gate correctly declined that predictor. The subsequent constrained solves therefore start from the accepted actual surface.

With the first- and second-position derivative step regularizers (10^{-6}) and (10^{-8}), and the independent grid used during every curvature penalty and trial, all 24 accepted iterations take full steps. The actual final chord is **.05299999999999838**, independent-grid metric error **2.6162453958811227 ppm**, curvature 3.1813382232705787, focus .6610908184954877, radius 1.0390137295993829, and radial support .7341073525558317. The support/radius ratio is .7065424947164892. The previous unregularized .053 attempt had failed its independent curvature gate; that specific failure is absent here. The metric gate has **not** passed.

The final three independent metric errors are 2.7953789352164193, 2.702981764524104 and 2.6162453958811227 ppm. The remaining peak is near (x=.6199110215469639), angle (pi/3), close to the marked material latitude. This evidence supports further refinement of the same chord with smaller, still positive derivative step regularization. It does not establish convergence or one common metric along a physical motion.

State SHA-256: `dad01886191b35e2f0792fc4110c29327e7ff01c45c4f1785b7540cb24b9ae03`; report: `54dc99edfadc39a9f151db636e30bbef83ef8cffa50515250e527b5b1d1d1654`; archive 16762940734 SHA-256 5a434cfe0c6c00558e354af71c98df760a5aa68eeb4569ba8739ebe319c61da5. Runtime 467.621 seconds; memory 4839 MiB. Next: retain this true .053 chord, reduce both step penalties by a factor of about three, then attempt .054 only after the actual independent metric gate passes.

## 2026-12-14 — Four accepted C3 chord states with actual curvature margins

[C3 actual-position continuation](https://github.com/Rogerhu12/math-research-public/blob/c3e4fd053ea5ced02287fae9cec9489d130da5bf/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c3e4fd053ea5ced02287fae9cec9489d130da5bf/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49305516411 first refines the existing .053 chord, then continues. All actual results below satisfy the independent 1 ppm metric test and retain the regular physical pole and exact waist two-jet:

| True chord | Independent error (ppm) | Focus | Accepted steps | State SHA-256 |
|---:|---:|---:|---:|---|
| .053 | .6367229138815653 | .6611018701645514 | 48 | `50fdb386504e9dbfadab6aa0a4ff2062f6233408a69e5bd758e3298c0a787220` |
| .054 | .6901653207824765 | .6615370526241281 | 48 | `2dcc8581edac706bb765a0f0febb6921eb0255e02ad97d9b625e753c669a25b4` |
| .055 | .6237566533541725 | .6619717897295144 | 48 | `1459a830cebd7afbf4254e931634d20d44cfc768f5fc441f49920f2e86f2915f` |
| .057 | .7073671665524037 | .6628314420875396 | 37 | `3de22b24e69091368d27509ec97e1218e5696541bfec1bc6fec617a2522168b5` |

The .057 state has radius 1.039036056273167 and support .7297913126324322, with support/radius .7023734241235676. The remaining maximum is near $x=.7466873041393002$, angle .09272061651219875. Earlier stages also exhibit a recurring peak near $x=1.2657291203581225$.

Using 48 iterations to pursue the old very small changing-input tolerance repeats many already sub-ppm corrections. The next run uses the accepted .054/.055/.057 physical states for quadratic prediction, frees both complete metric averages as derived in the direct-position note, and uses a .7 ppm search stopping tolerance with a .9 ppm advancement ceiling. This is input search, not the fixed-metric refinement required for completion.

Report `8fa705d06f23960855ed4c0ea43738f149d59c2db6ee7d87a931fb73d42d8f91`; archive 16766720791 SHA-256 c6fe2396d5ac15718210cb916bc329c0033ff8f19a1cebe4e9ece6a453c904f4. Runtime 2452.040 seconds; memory 4837 MiB. The C3 static-to-changing-image transfer hypotheses remain unproved.

## 2026-12-14 — C3 full metric means advance to .060; .062 needs refinement

[C3 full-mean quadratic source](https://github.com/Rogerhu12/math-research-public/blob/69e742bf39b07cd39e2ca068b866d352e9f3e493/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/69e742bf39b07cd39e2ca068b866d352e9f3e493/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49315452507 starts from the accepted .054/.055/.057 positions. Both complete Fourier means agree with direct angular integration within $8.89e-16$. One actual correction at true chord .06000000000000327 gives **.6829217233939033 ppm**, focus .6640972272941986 and radius 1.0390528137121071. Its state is `7fa6cad20766a3d3609269b66813755008e2f55c32b8a0222c60d3ddf2600bb3`.

The next .064 prediction has 66.6532 ppm error and is declined. The half step .062 is admissible as a predictor; after 24 full corrections it reaches .062000000000001165 with **1.0170605808974563 ppm**, focus .6665662072996913 and radius 1.0390647737713385. It narrowly fails even the 1 ppm requirement. The last two independent errors are 1.0257797851675457 and 1.0170605808974563 ppm; the unfinished state is `bb991a1322244097dac8b5a502686422d388550796611e6550896b7bac860bfb`. Its main peak is near $x=.8373620745639812$, angle .0545415391248228. It will first be corrected in a nested 28-mode space with radial insertion near that peak and the earlier upper-cap peak, before any larger chord is accepted.

Report `72d3062e5b2899e5cdc4f49b91430e341228bd5193a3a17faa510f16e5180008`; archive 16768591237 SHA-256 40a03af0f19676839fc82c672b8bd147fe5b38b0033de9cb3ab4853f4764679a. Runtime 335.064 seconds; memory 4870 MiB. The metric functions in this search vary with the static input.

## 2026-12-14 15:39 UTC：M28 嵌套后真弦 .064 过门，.066 的主残差到达高角频

原生 **49317579216**（源 **86b893ef49f78b988e15bc89d580fee5eade19d5**）将上一条 $.062$ 实位和两个实位预测节点精确延拓到同一新空间：角槽从 24 增至 28，径向结点从 249 增至 294，在 $.78$–$.90$ 与 $1.23$–$1.30$ 共插 45 个结点。原始样条系数误差不超过 $6.94\times10^{-18}$；三个延拓的位置、一阶、二阶 jet 差不超过 $6.94\times10^{-18},1.374\times10^{-14},3.729\times10^{-10}$。新频率置零，旧位置及弦保持。实际半径导数差分误差 $5.639\times10^{-11}$，三项 Gram/曲率/弦导数检查均通过。

| 真弦 | 独网最大相对谱误差 | 细网焦比 | 接受步数 | 状态 SHA256 |
|---|---:|---:|---:|---|
| .062 | .49209339794 ppm | .6665677425 | 15 | dcfb90e4b3badcd656cfd58a900e17e30203ef67a0fea9ea6693227a61a3f25b |
| .064 | .78493217841 ppm | .6867230578 | 32 | a0fa8ab48e5b9094097632c9c0d86e38c8435e962ddd2c22da4bcdf40d965d4e |
| .066 | 1.02901119532 ppm | .7294373300 | 32 | 65f4eaf14559970101e3cf5c2805225ade8b9bc0c61c8cb4dc4b3a2fbe467964 |

$.066$ 第一次二次实位预测是 $52.8512$ ppm，未过 $50$ ppm 搜索门，故先实际推进并修正 $.064$，再重新预测 $.066$。表末条是真实弦已到而度量尚不合格，不能将它登记为已接受延续。峰在 $x=.8396710,\theta=.0436332$；半径 $1.0390987662$，径向支撑比 $.6921485$，焦比尚有余量。

最终角 Fourier 诊断的第一方程主要系数已在频率 $72,75,78$，分别约 $1.95,1.68,1.70\times10^{-7}$；混合方程频率 87 约 $-1.82\times10^{-7}$，第三方程频率 $27,30,33$ 也约 $10^{-7}$。这与小弦固定 $g$ 分支的低角频径向瓶颈不同，下一次应实际增加角槽并在同一嵌套位置上修正，而非只重复原频宽的迭代。

报告 SHA256 **78e20751c0fcc182740a52f43f8bc0241daad4524a11fb1e66b49f1f757df382**；1580.70 秒，6539 MiB。临时工件 **16774556783**，ZIP SHA256 **9caa88d06f52c365714ed7d416e3f49a7020b86693af87c96900dc7553d66260**。本分支仍按每个实际位置的两个完整角平均系数寻找输入，未冻结比较 $g$；它尚无宏幅位移，也未补出 C3 真换像转移。

## 2026-12-14 16:39 UTC：M40 真弦 .068 过门，.070 的一次步留待续解

原生 **49325248607**，源 **bb1068f73f9f4e0bf1a8dd2ce0a454d2f09dd29c**。把 M28 的实际 $.066$ 及两个实位预测节点精确延拓到 M40；径向仍294结点、极次数未变，新角字段置零，位置各阶 jet 重现差为零。工作97角、独立257角。完整位置变量数为 **37026**；小网分块矩阵/梯度/三方向乘法均与直接 $J$ 在 $1.36\times10^{-14}$ 内相符。

| 真弦 | 独网相对谱峰 ppm | 焦比 | 接受步数 | 状态 SHA256 |
|---|---:|---:|---:|---|
| .066 | .53845289106 | .7359321045 | 32 | ca655a3c58d30163d3b30947bc87c28f1c1164649a9efe6104d71700a8eca315 |
| .068 | .84184114740 | .7913652659 | 32 | ac595bd28f655cb8b165718f8e7ca4223016a4b0f8b82f71b1053ced503a2e96 |
| .070 | 1.95063354142 | .8533372448 | 1 | cef9d88c584c305d00cd2ff44be9f1c042a143926d45ad777354834beef0a72e |

$.068$ 在 $.9$ ppm 继续门以内且低于1ppm。最后 $.070$ 的实际弦已到，但执行块只剩一次求解，故尚未过度量门，不能当作新合格点。该末态半径 $1.0391485448$、支撑比 $.6876681$；残差峰 $x=.72587097,\theta=.04090615$。首方程主频含 $42,63,78$，混合及角方程主要为 $30$–$45$，这一未修正状态还不能据此判定 M40 的最终截断底。

本次13次正规矩阵组装各约123–133秒，3019.02秒、4221 MiB；报告 **037d3773e1ec6c98978f0cf1f372301e010b1a594a22982e48736bcfadd57f03**。临时工件 **16778949125**，ZIP **17424841e1e3df44f6731e6d24c35c9888282cc367630b7b58549a447f20f6f5**。接着在同一频宽、同一径向空间修正 $.070$，改用已核验的角向矩组装，并让其先对自由角平均的完整链式 Jacobian 单独作等价检查；步长正则减小以允许真实低频轮廓调整。此分支仍是自由输入搜索，未固定 $g$，未有宏幅或 C3 真换像结论。

## 2026-12-14 17:15 UTC — Exact free-mean angular moments advance the actual C3 position to .070

[Source](https://github.com/Rogerhu12/math-research-public/blob/290bcf0a3bf486ec96ed68551c8cc7b9d2e3ebee/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/290bcf0a3bf486ec96ed68551c8cc7b9d2e3ebee/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49339213481 ran as **49339213481**, push `290bcf0a3bf486ec96ed68551c8cc7b9d2e3ebee`. The actual .070 state, not a generated fit, was restored with M40 and 294 radial knots. Both full Fourier mean functions remain variable in this input search. The angular-moment normal includes their denominator derivatives. Its independent direct-Jacobian check gave relative matrix error $1.611\,10^{-15}$, gradient error $8.102\,10^{-16}$, and three action errors below $5.598\,10^{-15}$. This verifies the new assembly for free $q,Q$, as well as the previously checked fixed-metric case.

Forty accepted corrections at actual chord .06999999999996698 produced independent spectral error **$8.074697146090323\,10^{-7}$ (0.807470 ppm)**, RMS $3.762097353181572\,10^{-8}$, sampled focal quantity .8543231865854298 and radius 1.0391443914559746. The pole is regular and umbilic with curvature -.7837021044744364. State SHA-256 `749515cf5a35f6f9947686da7a193cded663d4a27bfa77de25cc59d49dd99bcd` passes the configured $9\,10^{-7}$ advance gate.

The true quadratic predictor from .066/.068/.070 was accepted for .072 at initial error 32.47604 ppm and focal quantity .924717. Forty actual accepted corrections reduced this to **1.078152 ppm**, RMS $3.472743655607549\,10^{-8}$, at actual chord .0719999999999772 and sampled focal .9294645792403708. This stage fails the metric gate and is retained for correction, not entered as a passed input. Its final three independent peaks were 1.083063, 1.080359 and 1.078152 ppm, all with accepted full steps. State `44b1d2b8a82b4b531974c8f73827d1c60ba7146c03177e058a68da2501dfa8d3`.

The remaining meridional residual is concentrated at actual frequencies 102–117, led by frequency114 at $x=.7725943814$ with coefficient $1.49436\,10^{-7}$; mixed and angular equations contain frequencies126–150 at $3$–$6\,10^{-8}$. This is a concrete reason to enlarge M40 to M52 and refine the .75–.85 radial region before retrying .072. The normal builds now cost 10.75–10.94 seconds instead of the earlier 123–133 seconds. Total 1543.73 seconds, peak memory 5610 MiB, report SHA-256 `d3bde44fbeb9490c685b834d1387155d949d342a849705553727feaf2ae31f43`; temporary artifact 16788390684, archive `a930f32e0026f18f6499774f1fe0ae1ce832edfbd48c5ad6fe2223ea97ae7b56`.

These remain finite-position diagnostics with changing input metric. The required macro displacement, one fixed metric refinement and C3 genuine-motion/tube transfer are not supplied by this computation.

## 2026-12-14: wider actual C3 positions pass the .072 continuation gate

**Numerical evidence, not a continuous tube or fixed-metric certificate.** Run [49346084481](https://github.com/Rogerhu12/math-research-public/actions/runs/49346084481), source commit `2135e13cd8a4b3ad16d8b970351bc0dd892ecf26`, used the unchanged actual full-position angular-mean model with 52 angular fields, 129 working and 321 independent angular samples. Boehm insertion increased the radial knot count from 294 to 322, adding 28 knots in the prescribed .75–.85 range. The old and new raw coefficients agree exactly; the checked position, first and second derivative discrepancies are at most $1.388\times10^{-17}$, $2.110\times10^{-15}$ and $2.946\times10^{-12}$. The previous .068 and .070 physical predictor states were prolonged in the same way. This extends the actual embedding space; the two mean functions remain free and are not a frozen target metric.

The angular-moment normal assembly has 52,376 position unknowns. Its independent direct-matrix comparison on seven radial points gives relative matrix and gradient errors $3.930\times10^{-15}$ and $2.236\times10^{-15}$, and three matrix actions agree within $6.070\times10^{-15}$.

| Actual stage | Accepted steps | Independent maximum relative Gram error | Independent focal quantity | Independent radius |
|---|---:|---:|---:|---:|
| Repair .072 | 16 | .495164518277136 ppm | .9300053025446041 | 1.0391802809742277 |
| Actual backed-off .073 | 20 | 1.574342336940759 ppm | .930011370639661 | 1.0391926250664332 |

The repaired first state has actual chord .07199999999983953, independent RMS $2.104828946724\times10^{-8}$, and passes the previously declared $9\times10^{-7}$ forward gate without changing that gate. Its state SHA-256 is `1e2a11d9708093b6c7297bf3eabf1f8d547023435eea97db022d3f559399e40c`.

The requested .074 predictor was **rejected**: its sampled focal quantity was 1.024183985451705, above the unchanged .985 hard gate. The ordinary quadratic predictor from actual .068, .070 and repaired .072 was then backed off to .07299999999991977. Its initial independent Gram error was 10.38832930703 ppm and focal quantity .9743132726418411. Twenty actual steps brought the chord to .07299999999631779, but the independent maximum remains above both 1 ppm and the .9 ppm continuation gate. The run reached its computation chunk limit after this stage; it did not try a later target. Its state SHA-256 is `1d4f2260fd7f067ba18c13659b2606f2d7fb38a701a079ca8e5c0cc240afa20b`.

The .073 working-grid maximum is 1.34312856459 ppm, so it must not replace the larger independent value. The independent peak is at meridian coordinate .9033717890478368 and angle zero. The final first-equation spectrum has frequencies 39–63 near .9395331105246485 and frequencies 141–153 near .774903349664666; the third equation has frequencies 168–180 near .77. The last four independent maxima continue downward through 1.62260, 1.61052, 1.59902 and 1.58639 ppm before the final 1.57435 ppm check. The soft focal level .93 is active through this continuation. These observations justify continuing the true .073 state and, separately, changing the mean geometry to restore focal room; they do not prove an obstruction.

Total runtime was 2456.243 seconds, peak recorded memory 11,377 MiB. The largest listed normal matrix has 103,227,642 nonzeros. The report SHA-256 is `32e5c67f108f766593fd66903e0db0a69144ecaedb3909a4a7286055349a7c72`. Temporary input archive: archive 16791798130 SHA-256 f8961cca8ee9b3f0fa08d8f6e0d6ec0a216aced051abe22ec55fcd9b9f0e23f3. The archive contains the actual stage states and spectrum; no regenerable position array is committed to the repository.
