# A cold-generated closed spindle comparison movie

The comparison movie is a spatially $C^2$ map on a closed sphere, continuous in the $C^2$ topology through the whole material clock. On a 17-phase audit its largest sampled relative Gram error was $0.11110297662595031$. The sampled initial-to-quarter material witness was $0.7163507787403528$, or $0.2194913$ of the initial centered diameter proxy. The fixed-metric condition and the geometric thickness condition are still open for this construction.

## How the inputs were produced

The full generator starts from $a_0=0.675,\ R=1.15$, the displayed axis ansatz and random seed 2207. It fits the two meridian traces, continues the common shoulder width through three unit-tangent fit stages, then fits three Cartesian shoulder fields. Their normalized clock phases are $0,1/4,1/2$, in units of a quarter-turn. The full run produced a common width $W=1.3937957191685455$. The three phase fits used $(J,M)=(4,6),(4,6),(5,8)$ and respectively 111, 215, and 169 real coefficients. Those coefficients are outputs of the fit.

The first full cold generation used source SHA-256 `84d13da5b249e564cc570c2a028e483ad05bf8e815ec048d5b439bf97e859175`. The resulting `rows.json` was 11,377 bytes with SHA-256 `8fc38da845d5d0270444edcf974aa7e5a8552e94a9646a8b31be333ac821066d`. The corrected generator has SHA-256 `e0b2374b6bc348c58d5f88e236552e63cee7d6b44078ef8d05ae435a1212a3a7`. It applies every interpolation coefficient continuously, includes the analytic cap curvature in the whole-body maximum, and reports both diameter normalizations. The numbers below come from running its `--rows` audit on the first cold fit. A new cold execution of the corrected source starts by fitting all three fields again. Neither path needs a source file containing a precomputed phase coefficient table. [Full generator](../computations/generate_spindle_clock_movie.py)

## The continuous surface and the clock

At physical phase $\tau$, both spindle disks use $a(\tau)=a_0+\sin^2(2\tau)/4096$ and material longitude $q+\tau$. The cap formulas give the same round metric $ds^2+\sin^2s\,dq^2$ for every $a$. They are smooth through the pole. The analytic maximum of the absolute cap principal curvatures is $\sqrt{1-a^2\sin^2 R}/(a\cos R)$.

The shoulder’s radial coordinate $t=(s-R)/W$ ranges from zero to one. A quintic Hermite interpolant supplies the exact position, first and second radial derivatives of the current analytic cap at $t=0$. The fitted corrections have zero jets through order two there. At $t=1$, all angles lie in one plane $x=x_c(\tau)$, the first radial derivative is the fixed axial vector $(-W,0,0)$, and the axial component of the second radial derivative vanishes. Mirror the entire northern half across this plane with reversed meridian parameter. The positions, tangents and second derivatives agree across both welds. The resulting domain consists of two disks joined at the common waist circle.

Set $c=\cos(4\tau)$. The three even corrections have coefficients $c(c+1)/2,1-c^2,c(c-1)/2$. The odd correction of the middle fit has coefficient $\sin(4\tau)$. These smooth functions and the exact polar data are defined for every real phase. The stored fields and $a(\tau)$ repeat after $\pi/2$ in the moving longitude. Thus in fixed material coordinates $F_{\tau+\pi/2}(s,q)=F_\tau(s,q+\pi/2)$, and four steps return the entire map to its starting value. The endpoint image agrees with the initial image. A positive image displacement would require a separate intermediate-phase witness.

## What the grid measures

The audit used 60 shoulder intervals, 80 angles and 17 equally spaced phases including both ends of the clock step. At the given grid size it formed one common material reference from eight phase Grams, then symmetrized its quarter shift. The Gram error is the largest absolute generalized eigenvalue of $G_\tau-g$ relative to this reference. The cap contribution has its exact round metric. The program evaluates radial basis derivatives analytically. For the reported shoulder metric and curvature it differentiates the sampled angular fields by FFT with the even-grid Nyquist multiplier set to zero. The nonpolynomial cap-trace terms have an angular Fourier tail. A uniform continuous derivative enclosure, all-phase extrema, and convergence against one frozen reference still need to be established. Changing the grid or the eight-phase averaging rule currently constructs a fresh reference array.

| Measured quantity | Corrected audit |
|---|---:|
| Largest sampled relative Gram error | 0.11110297662595031 |
| Initial centered diameter proxy $D_0$ | 3.2636862883152142 |
| Largest phasewise centered diameter proxy | 3.2733540369146596 |
| Largest sampled $C_\tau D_0$, including cap curvature | 11.423288043344247 |
| Largest sampled $C_\tau D_\tau$, including cap curvature | 11.45699985907061 |
| Minimum sampled shoulder support relative to its mirror center | 0.3896902108552789 |
| Initial-to-quarter material witness on the sampled orbit | 0.7163507787403528 |

The largest sampled Gram error occurred at $7/8$ of the step. Both curvature products peaked at $13/16$. Each diameter proxy is twice the largest sampled distance to the mirror center, including the cap samples. The underlying centrally symmetric surface has diameter twice the continuous supremum of this distance. The support measurement alone does not establish global embedding or exclude competing normal contacts. The material readout compares the two mirrored half-turn orbits after quarter transport and is invariant under translations, rotations, and reflections. Its ratio above uses the sampled $D_0$.

The runtime mesh at one quarter of the step has 10,162 vertices and 20,320 triangles. It includes both poles, both disks, both shoulders, and a single waist circle. The ASCII OBJ occupied 857,609 bytes. The closed mesh connectivity and the exact weld identities leave immersion, global embedding, full reach and a common-metric refinement to be checked on the actual continuous movie.

## Reproduction

For a full cold generation run

~~~sh
python computations/generate_spindle_clock_movie.py --output spindle-clock-run
~~~

For a new evaluation of those fitted rows on the audit described above run

~~~sh
python computations/generate_spindle_clock_movie.py --rows spindle-clock-run/rows.json --output spindle-clock-audit --nt 60 --nq 80 --around 16 --steps 8 --phase .25 --rings 32
~~~

The corrected audit of the original cold rows produced receipt SHA-256 `db78d59d56f8a70e8436bcbcf06bf22de8e8346f7e8f34b4018f4772b7bdba63` and mesh SHA-256 `85dba802d7625ecf007607a99a526b87f869dea16c602366d55df6520de0587d`. Cold replay on another numerical stack may produce different fitted coefficient words. Preserve the cold row identity together with the audit of that word.



## Completed public cold replay

[Run 47735092903](https://github.com/Rogerhu12/math-research-public/actions/runs/47735092903), job `146353162860`, completed the entire cold chain and both movie assessments successfully. The root read its full numerical log. Its source and actual pull/read commit were `f61fafbe0070756352a8ee60e24c78eba5a09c41`; all three README differences were empty. This regenerated the nine axis starts, angular unit-field stages and three successive Cartesian phase fits from the independent parameters.

The final public cold axis data had $W=1.3937957192020487$, $x_c=-.9231212812963215$, sampled axis diameter $3.1990884016128223$ and axis curvature $2.8669999999919344$. The three complete angular stages had Gram diagnostics $.1442528341,.1124096520,.1259606260$. The Cartesian phase fits used 111, 215 and 169 coefficients. These are actual returned diagnostics, not assumed input values.

| Public assessment | 60×80×17 | 80×120×33 |
|---|---:|---:|
| Complete sampled relative Gram | .11110296658353357 | .11259825625573247 |
| Initial diameter proxy $D_0$ | 3.2636862883996054 | 3.263672804756381 |
| Largest phase diameter proxy | 3.2733540689045557 | 3.2732514522155425 |
| Largest curvature times initial $D_0$ | 11.423120397888178 | 11.499599493515849 |
| Largest phase-normalized curvature product | 11.456832410495574 | 11.529219238993225 |
| Support diagnostic | .38968943704740705 | .38968943704740705 |
| Material marker diagnostic | .7163507786614983 | .7165285569337241 |
| Mesh vertices / faces | 10162 / 20320 | 19082 / 38160 |

The finer diagnostic reconstructs its reference metric, so this pair is not refinement against a frozen whole metric. Both the true physical metric and the curvature-thickness budget still fail. Artifact `16022998779` contains 613112 bytes; ZIP SHA-256 is `818a48fcf9b38a356e35e147db179272828dfdf3bdc49a9fce149d8f69284aa4`. The public rerun has its own actual fitted word; the earlier native row identity and its audit remain separately recorded above.
