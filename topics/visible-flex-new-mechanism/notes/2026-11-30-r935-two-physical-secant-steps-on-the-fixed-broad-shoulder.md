# Two physical secant steps on the fixed broad-shoulder metric

On November 30, 2026, the interior-distance solver inherited the A40 shape and accepted two Cartesian changes. Its terminal state C42 contains 40 physical changes and two material registrations. The two steps improved the finite selection objective, which includes the physical bounds on distances between nearby material points. Most of the relative Gram and geometric requirements remain unresolved.

| Terminal grid | Relative Gram peak | Scaled principal curvature | Least signed ball margin | Held-frame displacement / required value |
| --- | ---: | ---: | ---: | ---: |
| Work | 0.60116416 | 1.00958881 | −4.98975e−9 | 0.99929016 / 0.98354361 |
| Check | 0.60116416 | 1.01836310 | +9.47851e−12 | 0.99959778 / 0.98461426 |
| Holdout | 0.59836776 | 1.00887066 | +6.06350e−12 | 1.00024806 / 0.98396930 |

The first two grids attain the Gram peak at $(y,p)=(0.289375,5.579055246424889)$. The observed entries $(E,F,G)$ are $(17.64998662,-1.10026752,1.31963595)$, compared with the fixed target $(20.37957444,0,0.87464105)$. The two relative eigenvalues there are $0.77367272$ and $1.60116416$. The check grid attains its curvature peak at $(0.3025,2.356194490192345)$. The held-frame motion passes the finite tests on all three grids.

The solver replayed 40 nonzero finite trials. Both accepted steps used the physical secants and tangent Gram system. At successive centers the fixed-weight Cartesian energy had measured negative second variations, including $-0.01938793$ and $-0.01866243$. The acceptance record identifies the updates separately from those negative modes. The solver also computed outward rational bounds on intrinsic distances for two held-out pairs. The printed ambient chord lengths, $0.32920499$ and $0.07580842$, come from numerical world positions. Qualifying a continuous chord comparison would also require enclosing those endpoint positions.

The fixed material SHA-256 is `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04`. Run `46365158887`, job `141669051081`, completed at 07:16:54 UTC on commit `15422289f8412ab4c2c918462a639c0b56a1977e`. The scientific controller reached its time budget in the next analytic-wing read after recording the two steps. Artifact `15354982132` has 854,544 bytes and SHA-256 `1ecf4f35b05a421b9d9cc9db1683ed4e0723cfdf077cd4a81eb65b4d9b98b70b`. The separate two-coordinate calculation starts from the unchanged D40 state.

The stored summary is 604,829 bytes with SHA-256 `ca63a062e71fab158c18c08714a1fc1023d600ec92fd157ee9c1f3ad92dceacf`. It records 374,867 new calls and 3,569,577,530,944 exclusive nanoseconds. Four of the 16 negative-second-variation trials and nine of the 24 physical-secant trials were eligible. The retained secant scales were 0.5 and 0.18. The exact terminal scene is `cf0af7e09dd0c70cf5e38930ea2fe2ce47fe4211cf05394edd92796abfaa3e60`. [Read-only cost and decision record](https://github.com/Rogerhu12/math-research-public/actions/runs/46374232881/job/141697884416)

[Public solver job](https://github.com/Rogerhu12/math-research-public/actions/runs/46365158887/job/141669051081)
