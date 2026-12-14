# A single vertical mirror and the second and third modes on a whole sphere

**Numerical experiment.** Use [the one-mirror script](../scripts/r940_two_and_three_on_a_whole_sphere_with_only_one_fixed_meridian.py). It keeps one vertical mirror. Neither a half turn nor a horizontal mirror is required on the positions during the solve. The two initial radial profiles can have several negative intervals. They do not imply an instance of the single-negative-belt theorem.

Shoot from the regular pole with $\alpha=t+\sum_{j=1}^4 p_j\sin(2jt)$ and $R'=\cos\alpha$, $z'=-\sin\alpha$. For the two modes $j=2,3$ solve
$$
 u_j'=\sin\alpha\, B_j,\qquad w_j'=\cos\alpha\,B_j,\qquad
 RB_j=j^2 w_j-(j^2-1)\cot\alpha\,u_j
$$
with $w_j\sim t^j$ and $u_j\sim\alpha'(0)jt^{j+1}/(j+1)$. The first two $p_j$ set $w_2=w_3=0$ at the middle. For the unit tangent its longitude and tilt first variations have respective sine coefficients $(j-1/j)u_j/R$ and $-j w_j/R$. For finite changes remove the mean of the tangent before integration. Only the $y$ component may need it. Accordingly the angular speed is tested as part of the Gram matrix, and the curvature formulas divide by the actual local speed. Both the horizontal and the vertical location of the center of each parallel are free cosine sums, including the two pole positions. The meridian and angular target coefficients are the angle-averaged squared speed in $t$ and the squared angular scale.

Use four evenly spaced labels starting at the vertical mirror. Add the two fixed poles with equal weight. Vary their total fraction and minimize the weighted sum of squared distances over orthogonal transformations and translations for each sign independently. The implemented three-by-three eigenvalue test is for this marked lower bound. It does not certify a nontrivial change of unmarked image. A positive last script argument targets horizontal displacement between the two diametric centers on a parallel, to test departures from half-turn symmetry.


## First full positions

[Run 49216386872](https://github.com/Rogerhu12/math-research-public/actions/runs/49216386872), job 151407684660, [script at launch](https://github.com/Rogerhu12/math-research-public/blob/18e04aa8043e842bb85c05cf591b5bb6a86b59bc/topics/visible-flex-new-mechanism/scripts/r940_two_and_three_on_a_whole_sphere_with_only_one_fixed_meridian.py). The initial reference on each half has three curvature transitions. The unpenalized solve returned near half-turn symmetry, while the other two retained a visible horizontal separation of the two diametric centers. That separation divided by two and maximized over sampled latitudes is the third column. The mark estimates use a sampled radius upper proxy for the half diameter. The figures are on the finer grid at target $3.025$.

| Parameters | Mark ratio | Center split | Focal | Gram ppm | Final state SHA-256 |
|---|---:|---:|---:|---:|---|
| 1 17 8 28 -1 | 0.302966 | 0.000050 | 1.07315 | 72434.15 | 94926d71530cb4fc316bf8112ec24ffa03fdee16dd090895cb8eb1572591efd3 |
| 1 17 8 28 1 | 0.303217 | 0.231116 | 1.10434 | 115400.71 | 337aba9801db90e11395a17fd492b874ce651b1b1ff0820080e43e60faf5a608 |
| 2 17 8 28 1 | 0.302040 | 0.213244 | 1.13664 | 81856.87 | ce7aa8f5524791ca7145ba3b16818b1fc796d30fd4cb5279211353677efa6f66 |

All three final positions fail the focal and common Gram tests. The two forced displacements are far from their maxima on the marked latitude itself, indicating that the quarter cycle need not exploit the third mode. A better alternative tests a $2\pi/5$ shift on a vertical chord at a noncentral latitude.

## Prior D results and experiments

[整平行圈的三角位最优靶](../results/R940-three-angles-sharply-determine-the-best-rotational-metric-of-a-whole-parallel-and-a-regular-unit-tangent-sphere.md)。单位切向直接定整球，免法经图。每纬三角位置确定最佳旋转靶，真光滑嵌球可必需三点；锁真角长时两点有显式式。 续整球真物。

[全局消去两极和生成坐标约束](../results/R940-an-exact-global-polar-parametrization-with-free-height-two-unequal-pole-tensors-and-no-unresolved-differential-constraints.md)。全角矩校正系数固定 3/4，坡度、原始经角、竖向函数和两极非脐比各自自由。Poisson 极迹直接给 C² 真闭球浸入，未要求预置整盘。 续自由标纬真实改形。

[法经度整球](../results/R940-a-longitude-primitive-gives-closed-positions-the-true-strain-and-the-two-curvatures-through-both-polar-disks.md)。原函数确定双极位置、谱误差与主率。

[双镜积分高度检验](../results/R940-an-integrated-mirror-height-test-before-solving-the-positive-cap.md)。整角 Codazzi 积分和两镜同高给出肩前必要式。H≤5、短倾角 1.40 至 1.60、P′=.46 至 .49 的指定盒虽过长轴检验，仍不容单号混合项正帽。 [全腰增曲率试算](R940-increasing-negative-curvature-across-a-whole-waist-before-the-cap-test.md) 短倾约1.45，落入排除盒；改混合项符号和正帽输入。

[锚定密度环面](../results/R940-critical-chords-and-time-dependent-physical-scales-of-two-genuinely-rolling-quintic-tori.md#a-certified-27438192-error-on-the-complete-marked-density-world)对同一固定共形靶有 .32474994010<E≤2743/8192=.3348388671875；直接形父真下界>.33484460257。435段全管≥.258575411，初径≤2.58575411，双签>.30869280987/.57707921473D₀、去标>.19078187773世界长度（>.07378191027D₀）。靶满足r²|K|<.999964711、全正曲率积分>17.79542737。

[斜周期共振](../results/R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md) 任意 C² 环面浸入的内禀圆如有统一有限角均曲率，必为环境旋转；另以无限模格林积分和单次求积解全部 Codazzi 及平均 Gauss。余零均角式、零点和双周期，宏与管另查。

[整角联合试算](R940-whole-angular-curvature-and-mirror-positions-on-the-planar-waist-sphere.md) 切向整球放开材钟与比较靶后细网标比.30316、焦1.036、误59747 ppm。续去半转。