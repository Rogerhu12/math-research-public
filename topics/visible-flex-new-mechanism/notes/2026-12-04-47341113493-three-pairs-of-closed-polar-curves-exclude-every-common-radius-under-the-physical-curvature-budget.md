# Three registered pairs of closed polar meridians exclude every common positive radius, including clocks with changing Gaussian curvature

Run [47341113493](https://github.com/Rogerhu12/math-research-public/actions/runs/47341113493), job 145068904099, produced six positive-curvature planar meridians. Each has the prescribed physical length, position and tangent at its finite native shoulder endpoint. All three pairs were independently incompatible with a common radial metric under the necessary curvature budget. The result fixes the six particular curves, their signed orientation, their finite native endpoint data and each displayed height and length.

| Pair | Polar height | Total meridian length | Dual endpoint coefficients | Normalized separating gap | Finite positive and negative ball defects |
|---|---:|---:|---|---:|---|
| 0 | 1.1575000000000002 | 1.4799999999998175 | -1, -1 | 0.38121253 | -4.90000e-7, -9.05391e-9 |
| 1 | 1.205 | 1.5292533647104105 | -1, 0 | 0.23619148 | -4.90000e-7, -1.94350e-8 |
| 2 | 1.235 | 1.5660116379938205 | -1, 0 | 0.19359469 | -4.90000e-7, -1.91466e-8 |

### The actual closed curves

For each registered meridian, use heading θ(y)=θ₁y(3−y²)/2 for 0≤y≤1. Its physical speed is θ′/B plus a strictly positive cubic baseline and three nonnegative cubic functions with disjoint supports. The baseline uses specified polar and terminal speeds. The three remaining coefficients are defined by the three linear integrals of speed times 1, cosθ and sinθ, fixing the arc length, horizontal radius and vertical descent. Verified Cramer intervals enclose all 18 coefficients in the positive half-line. The Taylor argument uses rational endpoints, trigonometric remainders and signed bounds for each weighted arc integral. Independently evaluated terminal discrepancies were below 9×10⁻¹⁶ for all six curves. The exact closures apply to the dyadic position and heading data used by this run. The spread from the analytic shoulder through the earlier finite taper solver has not been certified here.

The two curvatures along the spatial mirror meridians are nᵢ=θᵢ′/vᵢ>0 on the open disk and reach zero at the flat shoulder. Their terminal rates were tied using the measured circumferential curvatures 3.38960584287596 and .32911372886775725, so that K/nᵢ can have the two specified limits. The finite ball checks used each polar height divided by five and 5282 points including the reflected curves and sampled registered native rim. The displayed nonpositive readings are finite diagnostics.

### Why allowing negative Gaussian curvature still cannot help these curves

Write x=ρ/R and p(x)=P(Rx)/R. For any regular positive radius, p(0)=0, p′(0)=1, p(1)=Pⱼ/R and p′(1)=−vⱼ. The Gauss equation and the physical curvature bound imply −p″≤q p with q=R² B min(n₀,n₁), regardless of the sign of K, since both nᵢ are positive along these particular mirrors. Reflection gives the distance lower bound 2H, hence B≤5/H for a candidate of normalized reach at least one tenth of its diameter.

On each of 256 common physical cells, the positive Cramer enclosures and the integrated cubic speeds bound both actual nᵢ. Working backwards with endpoint values h(1)=β and h′(1)=−α, the computation constructs a C¹ piecewise quadratic barrier. In each cell let L be its right tangent and take the second derivative as the upward-rounded value of (sup q)max(0,−min L). This yields h≥L and h″≥q max(0,−h). In every selected witness **both endpoint values of h are nonpositive and h(0)<0**. Convexity of h consequently gives h≤0 throughout the entire interval. The Wronskian identity then yields

```
(h p′−h′p)′ = h p″−h″p ≤ 0,
  α Pⱼ/R−β vⱼ ≤ h(0).
```

The three rational positive gaps in the table violate this necessary inequality. Its proof only uses the upper curvature constraint in these three witnesses. It excludes every P>0 with the prescribed two jets and physical curvature budget on the indicated pair, including choices whose Gaussian curvature changes sign. A different pair of curves can redistribute the signed turning and is outside the exclusion.

### Costs and reproducibility

The run constructed six physical meridians and applied three all-radius tests. It solved no radius LP, attempted no switched-clock optimization after a strict exclusion, and repeated none of the previous 49-node velocity LPs, local scalar fits or shoulder developments. The trigger was `29013a7a96fdab9f420356d79700664f182f7390`. The core was `bb95bc1d7494df9fd353b227160c591fa6bc4591`, the entry `51b15ae117a008050688550d440e259186ba5a80`, the configuration `90316b4a2dc185eec1a97135c87f7af4d45f36e6` and the workflow `c14afd219417a7e1fcd810604b21dbcfe23cb7a2`.

Archive 15845070831 contains 132081 bytes, SHA-256 `a5ecc69e36457b8952622bd77fa8ff18e71e98907e6d131d710f77e5bd25d616`. The summary contains 7787 bytes, SHA-256 `a623f8bf815be6ac85f6d6857c79c6326c6aa60a254ac264c61de44e04db27e1`. The scientific interval was 6,502,614,921 ns inside the outer 7,248,792,638 ns.

- Pair 0. `positive-closed-meridians-and-both-true-speed-definitions-0.npz`, 46250 bytes, SHA-256 `f743a5c7cec3e9b51907e19dcd96d618e22e7f5fd1b5c444514fccf7ac290c6d`. Exact normalized separating gap 1665255292116151524126830559676535762379/4368312019621594516622739896530626412544.
- Pair 1. `positive-closed-meridians-and-both-true-speed-definitions-1.npz`, 46547 bytes, SHA-256 `72bd804886e59752397b6ad8c0b038dea74adb0740256e8203df560188c159f1`. Exact normalized separating gap 62900521312532213518763437735367496806539/266311555537214979658959868207653701287936.
- Pair 2. `positive-closed-meridians-and-both-true-speed-definitions-2.npz`, 46529 bytes, SHA-256 `4475d596efb655bde937e4fb283e8e0d44544c0102d47e3313e0280391fa6d7c`. Exact normalized separating gap 52796322224192080217216065446104461569145/272715749962459365400900661887319588995072.
