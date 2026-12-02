# Three 512-span position steps with seven retained grids

The [256-span position sequence](2026-12-02-2f975-structure-ten-further-free-angular-steps.md) ended at coefficient SHA-256 `ebf3d86059edf4c40f15b6bd49b0e2afdf9ca1f17000125b5619a167aa462bc4`. Exact spline knot insertion and angular zero-padding embed the old spline space into 512 spans, 107 angular modes. In floating-point arithmetic the lift has coefficient SHA-256 `b4ac0f4eb0fc91d2fe58c007bdb6012a5a642d631ae44948904f2140b91fcf04`. The central knot still has multiplicity three. The first 30 channels on 513 moving rows supply 15,390 physical unknowns. Each row is evaluated against the current spatial field’s own angular-mean reference. The four material marks lie on the same exact inactive collars.

Mesh order below is 256×61, 293×75, 521×91, 731×123, 519×89, 559×101, 1041×147. The first four were retained. The fifth and sixth fit the Gauss–Newton direction and the seventh is an independent denser observer. True principal-curvature inequalities use the directional derivative of the local generalized eigenproblem. New curvature contact sites exposed by rejected nonlinear trials are fed back into the direction. Each accepted step strictly lowers the joint sampled strain peak; the sampled curvature cap for an individual observer is 2.700, allowing an over-cap inherited observer to recover by at least 1e−8. All seven tested curvature maxima fall below 2.700 on every accepted step.

| Step | Fraction | Seven peaks in ppm | Maximum sampled absolute curvature |
|---:|---:|---|---:|
| 0 | lift | 12.378630, 13.524105, 15.470676, 15.274587, 15.472146, 14.731664, 16.363418 | 2.702013855 |
| 1 | 0.006 | 12.384013, 13.521430, 15.408512, 15.215332, 15.409985, 14.681728, 16.313137 | 2.699988306 |
| 2 | 0.025 | 12.405325, 13.508930, 15.151850, 14.970637, 15.153342, 14.475417, 16.134214 | 2.699784264 |
| 3 | 0.13 | 12.485921, 13.418102, 13.868336, 14.017272, 13.870089, 13.441643, 15.479781 | 2.699271301 |

| Step | Coefficient SHA-256 | Archive SHA-256 |
|---:|---|---|
| 1 | `3d3a390275c92d7476b59f5f947ad1e8d9af49f655a10ae528fc3476b1990411` | `ebc9e85155242c84948ac58bb3e882f292f3435476720c476bf0a222710aabd2` |
| 2 | `dfd98308df454e1240f501891f4da3f269ee99e2b4ff2c8e499f54cf383e665d` | `49fd182128306b0fe64021237e12dc08db966bb34a4637bacddc7862a5083781` |
| 3 | `b708efd7661925878f0e3076fa8c3e4c7656057493e80a72a4c139095fc567c0` | `57bec7461e0c96a08d40ebaf1cf3b7ddfbb5f42dcda33a0bc5f9e416120861be` |

Step three used 43 curvature sites after one new contact-pricing pass, up from 35. The fourth direction had no accepted fraction. The last field has exact marked material-triangle lower bound `195937557923202157227013/1000000000000000000000000`. The seven-grid extrema include sampled support minimum 0.4270657420 and sampled maximum of twice the distance to the origin 3.6875943704. These finite scans do not bound the whole normal tube, the whole strain, or the fixed-reference error. No zero mode was frozen.

## Reproduction

Use the [nested solver](../scripts/2f975-structure-nested-free-waist.py) with the regenerated `707d` field, R435 archive reference and 256-span output. Single-threaded BLAS was used.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u 2f975-structure-nested-free-waist.py "$field707d" "$r435_reference" "$ebf3d860" "$out" --spans 512 --degree 107 --nm 30 --steps 10
```

Producer SHA-256 `14c8f4c31f1c17684fe1cac7e900772a3bc938a8e196f62edf3215914edfb21c`. Raw JSONL SHA-256 `ed9b9c75d4a26b38e3d88e32cd6d537c313c292beff34e82f95db5bde6c27171`.
