# Moving the wide polar donor delays the first focal point and clears the finite chord chains

Run **47374422720**, job **145185618164**, changed the complete receiving disk and the adjoining nonconvex Cartesian annulus. The final shape parameter was $h=0.9968014551107535$, with $H=1.45$, $S=1.14$ and the same material cut $0.52$. Changing $h$ preserves the prescribed spherical metric of the receiving disk. The complete annulus still fails the curvature, rolling-ball and material tests.

The starting world was the recovered thirty-mode rim-tail graph from run 47372313982. The six archived Cartesian fields replayed with maximum absolute differences 0, 0, 0, 0, 0, 0. Its two original hard strips and the two true mirror arclength roots were used in every world. The two final mirror lengths were 1.3872872203981745 and 1.3872872203981732. The lower shoulder uses the registered finite donor. Independent error against the underlying analytic shoulder remains separate.

## Geodesics and boundary distances

| Physical quantity | 48 rays | 84 rays |
| --- | ---: | ---: |
| First focal events | 6 | 10 |
| Reached the upper rim before a focal event | 42 | 74 |
| Earliest observed focal length | 1.17796113 | 1.18018885 |
| Largest end azimuth defect in the continuation through focus, radians | 0.28710249 | 0.28754869 |
| Largest absolute end tangential component in the continuation through focus | 0.27644774 | 0.27648319 |
| Minimum signed Jacobi field in the integration through focus | −0.43578797 | −0.38725337 |
| Largest fixed-offset spread among the boundary paths | 0.10613904 | 0.11042800 |

The parent first-event layout found 30 focal events among 76 rays, with the earliest at 1.01425 and a maximum arrival azimuth defect of 0.41636 radians. These layouts sample different starting labels. On the 84-ray first-event integration, the 74 rays that reached the receiving rim had maximum azimuth defect 0.28740942 and tangential component 0.27632906. The finer new angular table disagreed with the direct analytic world by at most $1.91\times10^{-4}$ across all six sampled fields. The independent fixed-end path solver used 36 iterations on both layouts and retained gradient norms 0.01183 and 0.01842. Its output gives feasible curves and length upper estimates. A global minimum has not been proved.

The independent 100-offset chord-chain scan gave a largest discrepancy parameter of **−0.01237210** at offset 15, using length 1.56852691 and required value 1.54923951. Run 47372313982 had given +0.01128073 on its own 96-offset layout. The new list contains no separating chain. Other paths and intervening material shifts remain open.

## Complete physical and material reads

| Quantity | First grid | Second grid |
| --- | ---: | ---: |
| Physical maximum absolute principal curvature | 3.63898091 | 3.64502793 |
| Physical maximum norm from the origin | 1.50677906 | 1.50693681 |
| Minimum physical area density | 0.83436548 | 0.83406742 |
| Minimum radius from the vertical axis | 0.56889623 | 0.56889601 |
| Registered local-ring RMS Gram diagnostic | 1.05649565 | 1.21017144 |
| Registered latitude phase diagnostic | 2.46597954 | 3.04119493 |
| Minimum material chart Jacobian | 0.54049688 | 0.55928448 |

Both six-field material seam comparisons stayed below $9.4\times10^{-14}$. The sampled inward and outward ball penetrations were 0.00314451 and 0.000006133 at radius 0.30049, and 0.00065531 and numerical zero at radius 0.29. The parent had a smaller inward penetration of 0.00010583 at 0.29 and a peak curvature 3.52566. The parents and the new world remain separately archived.

## Calculation and receipt

The four new physical donor trials used $h=0.998,0.962,0.922,0.875$. Their work objectives were 0.35076337, 0.35274380, 0.46179685 and 0.93456154. Four bounded linear least-squares steps each used fifteen new centered difference columns. The sixteen attempted amplitudes included 7 stopped by the six-jet trust condition, 9 with a full work read, and 4 with an additional held read. Three steps accepted amplitude 0.13. The fourth accepted no amplitude. The receipt records zero old LPs and zero old trial amplitudes. Inner execution took 221,965,395,542 ns and outer execution took 222,848,255,339 ns.

The workflow commit was `a69f44f0307fd426928f74d8313225c6c771fb50`. The configuration blob was `b0ee96946bf698b25ad2115ba0a82db913d33f6f`, SHA-256 `133a50e235abb1270f4f4ca50945cb24024f7b783e1ae133cdcfffb37c7e3d54`. The first three scientific blobs were `466862bcc78703fa4e7ae92cd5e0548e9d64091c`, `ff216a0504e01e6079f2f7ad61305bea89a551af`, `7758eabfce5c3170f734822ed72b8c2aa1c07401`. The parent input artifact was 15858334162, 4043039 bytes, SHA-256 `36476d64662b075852743da79016a1704705bf7748058b0a34c721bff91104fd`. The new artifact was 15860383094, 4635519 bytes, SHA-256 `3e4256a5760578a174c4984521aafac49edbe7448edacec3726ce4076eb96dda`. Its summary was 65398 bytes, SHA-256 `8138a5567d6c3d20707b912b003fdfed37328586cefcee24d447e1dfe19bdc25`.

| Archived member | Bytes | SHA-256 |
| --- | ---: | --- |
| `wide-moving-polar-donor-and-fan-controls-0.npz` | 4505 | `eb9991a2183f77a515ee1bb830d0245ed8952ec5bbe750d9f7c576efbacf321d` |
| `wide-moving-polar-donor-and-fan-controls-1.npz` | 4482 | `b7229eedb364562dc5ebfd42a9e2a72aafac49f705abfc7384ce0f526ec50aef` |
| `wide-moving-polar-donor-and-fan-controls-2.npz` | 4483 | `b3ba810768ae05fc46f5bedd06afc2d2cc3eb4e42047385fe50c1aedebaf1e72` |
| `wide-moving-polar-donor-and-fan-controls-3.npz` | 4478 | `9fed57d2ace07666638fbe5c2a4631480f5a34b9539a3f9dec3cc4b54af8125a` |
| `wide-joint-donor-physical-0.npz` | 944529 | `ee7aafaf85ac492a64c41f0feb6086a2256eb15f3c07095d360d22e21e19dcae` |
| `wide-joint-donor-physical-1.npz` | 1637350 | `59b8d4edfaa03acac38141d6f0f0a7c23f372b397e18dbe1c81f93bde6017af9` |
| `wide-joint-donor-material-0.npz` | 136603 | `933ef7363808a64282bd4017df4ffafa3ff8cdc5cb73b9539ca7fcb606339210` |
| `wide-joint-donor-material-1.npz` | 321246 | `2535f497cbbc22461793da9f927ec1d6206f4b1366c597076352e28b3e44039a` |
| `wide-joint-physical-rays-and-paths-0.npz` | 373067 | `24850d67416f4a1747afabaf867275fbdbb4c84744ceaad72bd5f96ed760c0c0` |
| `wide-joint-physical-rays-and-paths-1.npz` | 1316869 | `7853586e14734f3bc30def7c154ac9b15ae8eb4d171c4181438d08fcd2aaa42d` |
