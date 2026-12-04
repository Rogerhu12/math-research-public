# R938 — Changing both spindle mirror meridians halves the frame defect and exposes a second obstruction

GitHub Actions run [47254459395](https://github.com/Rogerhu12/math-research-public/actions/runs/47254459395), job [144778125498](https://github.com/Rogerhu12/math-research-public/actions/runs/47254459395/job/144778125498), completed at head `fcba284e76b73858c5dd76391a8beb11f540d867`. This is a new physical pair of mirror curves on the fixed 103-coefficient meridian radius, SHA-256 `703f158dff85728b565aca1ce19f0ab513e45ec25e93e7dbcd4493efcc5583ee`. Each turning rate changed as a function of physical arclength. Integrating it changes the actual heading, horizontal position and height of each curve. The common meridian length remained $L=.885$. The pole height remained $H=1.206068863734574\ldots$.

Six new linear programs each tested the prescribed list of six step amplitudes with nonlinear recovery of all six terminal data. The accepted fractions in order were $3/4,3/4,1/2,1/2,1/4,1/4$. The largest changes in heading, horizontal coordinate and height were $(.051997,.004962,.005453)$ for the first mirror and $(.053937,.002239,.003646)$ for the second, rounded up. The original common radius, shoulder and disk were reused. The scientific process took 5284592380 ns inside an outer 5823583278 ns. The measurements include six new LP solves and two independent final evaluations.

| Finite measurement | 1,225 stations, order 16 | 2,041 stations, order 20 |
|---|---:|---:|
| Coupled positive-curvature frame and chord excess | .0636248303 | .0638155829 |
| Registered quarter-rotation excess | .0014718491 | .0014718491 |
| Two-column positive-curvature excess | .0015546459 | .0015546459 |
| Maximum terminal heading or coordinate difference | $5.56\times10^{-16}$ | $1.34\times10^{-15}$ |

The original selection-grid peak was .1306904506. Both held evaluations found strictly negative defects among the tested ordered normal-ball pairs. A separate interval comparison bounds the maximum absolute change in the six terminal data of the exact integrated planar curves by $3.866\times10^{-13}$. This supplies an error bound for the hard joins. Exact six-end closure has not been asserted.

## Directed obstruction for the changed curves

The 160-bit computation used 2,040 cells. Exact rational Bernstein tests verified 2,448 axis-shape rows. The oriented inward and outward normal curvatures at the two mirror meridians obey the dynamic bound there. The upper bound for the axis radius was $1.148484$. Including the previously established two-dimensional hard shoulder and disk bounds and the two poles gives the exact diameter of the hard subsets $2H=2715825642649093/1125899906842624$. Every closed completion has diameter at least this large, so its curvature budget under the required thickness is at most $B=10/(2H)=4.1457002584\ldots$.

| Strictly violated necessary condition | Span, subcell | $p$ | $p_s$ | $K=-p_{ss}/p$ | Certified excess above the allowance |
|---|---|---:|---:|---:|---:|
| Coupled registered frame and world displacement | 34, 9 | .8297402523 | .0293543020 | 2.5373046374 | $>.06378404468130$ |
| Quarter rotation, even after allowing either quaternion sign | 87, 0 | .6662622161 | −.6009565123 | 5.0356787391 | $>.00211624834631$ |

Both witnesses use the negative principal-curvature branch of the second form on a positive-curvature latitude. In the first, the world chord is approximately $(-1.00688343,.58551762,-.07603071)$, and the terminal unit meridian tangents are $(-.54462565,0,.83867926)$ and $(0,.87497548,.48416723)$. In the second, the corresponding quantities are $(-.65013490,.67796736,.04072808)$, $(-.67847036,0,.73462777)$ and $(0,-.61317902,.78994398)$. The middle of a cell provided the witness in each case. The registered and unsigned quarter-rotation tests both fail at the second point.

These two strict inequalities exclude a thick exact isometric completion retaining this particular changed pair of physical mirrors, the 103-coefficient metric and the pole separation. They also exclude a sequence known to converge to such a completion. They supply no explicit lower bound of $10^{-6}$ for a single approximate metric. The finite search did not exhaust other mirror shapes, meridian radii, pole placements or meridian lengths.

## Reproduction and artifact identities

The solver blob was `56bfb66fbb63cb0eab8f38e139b7d1a954a53644`, the configuration blob was `87cdf89ae78c0fa7ecfed1e073d5c540c9e7ec20`, and the workflow was `9684314792d54d446d17dbed823e8f25616d0edc`. Artifact `15802253477` has 293997 bytes and SHA-256 `adcc91763aef598f6b6334071e4fd763a39a077ffa963f47e658cc2f9d901313`.

| Member | Bytes | SHA-256 |
|---|---:|---|
| `actual-curves-01.npz` | 7047 | `beb118c6c04ec5001dcdb5d185e4ad7be47996dd62a59e6e92c1791ed4c5bff4` |
| `actual-curves-02.npz` | 7049 | `60c65667603f8402e417aea4594c9a25b83e594a3cb9ea3f2dab2f728c358bb4` |
| `actual-curves-03.npz` | 7045 | `ff5a677d8d45b78976e28ddd627a9f8a9bdbba54b514b9baa724051dd1ac789f` |
| `actual-curves-04.npz` | 7047 | `23c371f496e1c7a335da7d86435911e382b415224008aaa88a453d5f2670b539` |
| `actual-curves-05.npz` | 7047 | `9d07582021439dc4d1676996ccc85eeccda5805ae88bfa7ee8b0b0f8b2f1eafe` |
| `actual-curves-06.npz` | 7044 | `3d9e441245384bef578c3934ddd90747b2802a0d518f5f991e9da079f76c659b` |
| `held-registered-curves-12.npz` | 83674 | `c1cc04cde7f722a3bdb17013b5c5859fe95ad68ca8652d87417cb68591a4f9d0` |
| `held-registered-curves-20.npz` | 136766 | `eb187243d0825d05057ed58aba08441ad87387c24c6a2c169348550ac3ad7895` |
| `new-full-bridge-mirror-definition.npz` | 16026 | `6d9df8a488e8838a396c3afb958006dcde620d724392fb52a126afc202c9f3d8` |
| `new-two-physical-meridians.npz` | 7258 | `eeb1e4fcc57815febdba6724da95ca7013412b6fab7217b592ce6659c8d10b16` |
| `summary.json` | 47736 | `9aed072c2771ba3f8cb4c1804756eb562e8707492fe37f6ef07256e53b788f6c` |
