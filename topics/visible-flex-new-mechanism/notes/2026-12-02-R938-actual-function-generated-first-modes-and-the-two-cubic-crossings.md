# Actual function-generated first modes, new geometric margins and two cubic crossings

The run evaluated 2436 new function-generated inputs. It reused no old cone or position search and performed zero old first-root searches. The exact first-mode formula is $A=\exp(-2\int w)$; the independently integrated physical first field was checked on six selected fixed inputs. Of the new rows, 2424 had a positive tested tail, 54 passed the sampled curvature-diameter gate, and one also passed the conditional old terminal-waist displacement ratio $.3$. These are numerical geometric tests, not certified full reach or an actual finite displacement.

The eight parameter columns are `first_rate, middle_rate, last_valley, length1, length2, length3, length4, first_plateau`. The sole combined sampled candidate is row 2336:

```text
[-3.8813298960861156, 0.6955663978703173, 0.8609921466981679, 0.10082086009808253, 0.42690250315514977, 0.3168054816233039, 0.7449782231924371, 0.010904511343265927]
```

At the same fixed input, the two finer evaluations gave cubic values $1536.6656736872574$ and $1536.6628627665195$; independent DOP853 gave $1536.6627906542817$. Its independently read $D_{sample}=2.3678220730187576$, curvature $4.208316965703165$, product $\kappa D/10=.9964545801651277$, and conditional terminal-waist ratio $.30330615132934896$. Its true first Robin diagnostic is $1.4437784301435386\,10^{-11}$. The cubic deficit is positive and substantial; this is not an admissible cubic material.

The run also produced two new numerical cubic zeros by continuing between actually measured new rows:

| Endpoints and interpolation | Cubic, independent physical evaluation | Sampled $D$ | $\kappa D/10$ | Conditional terminal-waist ratio |
|---|---:|---:|---:|---:|
| 1010→1864, $.24161077235598877$ | $-2.1316282072803006\,10^{-14}$ | $6.063288868832662$ | $.8734315509378432$ | $.11844644309982662$ |
| 2336→2306, $.765592497042607$ | $2.6645352591003757\,10^{-15}$ | $4.028460135918749$ | $3.6936917455768836$ | $.17827531507549838$ |

Their exact saved floating parameter rows are:

```text
[-0.6569536064032675, 0.3216906471123946, 0.40836837944166793, 0.3199365049932115, 0.7344537913692453, 0.3325651731480452, 1.269482082088763, 0.14941407487067054]
[-0.9098128490954239, 0.7013230036392577, 0.9759678613618539, 0.08660238447107739, 0.4180051161047482, 0.33868449741678874, 0.6082441353603805, 0.004087284269030747]
```

The first zero has a sampled curvature margin but is too large for the conditional macro target. The second misses both the needed combined geometry and the conditional macro target. None is a finite same-metric deformation. The six selected refinements also include a new negative cubic row 2250 and small negative cubic rows 2292 and 2176; the entire returned array is preserved. Future signed functional changes can start from these actual rows and preserve the exact first field, instead of repeating the 2436-row search.

The saved state is `inverse_functional_input_rows.npz`, SHA-256 `ca7ff9a0040d4a88486b7db8e971bb77503fd6d9fa0ad3b822d295a7347b238c` in the artifact below. It contains all newly evaluated rows and their physical outputs. This note retains only the irreducible new continuation coordinates and compact comparisons.

## Actual receipt

[Run 46933999476, job 143650469067](https://github.com/Rogerhu12/math-research-public/actions/runs/46933999476/job/143650469067). Source commit `b117d05867c078c0425bb8084622275f492dfbcb`; entry git blob `fadd44caa495a5705660d2ba6d427b865c185c4a`; source SHA-256 `0a9ad008970ee0df4bf9d447b372cfb460088f641880470d07ea7a56088f2184`.

Summary: 29380 bytes, SHA-256 `04dc0889067655d7fd3d183d25d0aefb1dd633f15731416a104fdb9261e622a5`. Artifact 15639030976: 507907 bytes, ZIP sha256:6f2eb5ed94a3be744d8cd84ab0802d83b65d1a00954e9be323937bf1fde27aa8. Actual entry/import/output time: 14459444622 ns; internally reported time: 13499457229 ns, contained within the outer time and not additive. Artifact retrieval and dependency installation are excluded. The complete original result stays in the official artifact; it is not duplicated here.
