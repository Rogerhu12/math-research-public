# The archived polar collar removes the measured curvature peak of the wide annulus

The accepted finite surface on the repaired wide metric has maximal sampled curvature **4.771570** across three grids in two coordinate systems. Its predecessor had a principal curvature below **−16.818163** near the receiving boundary. Evaluating the original dyadic quintic data with directed arithmetic verifies that the spike was present in the position itself. The new world has area between **7.562461 and 7.590207**. The same metric requires area at least **7.731153** at relative tolerance $10^{-6}$, so a further spatial change is necessary. [Official run 47303954719](https://github.com/Rogerhu12/math-research-public/actions/runs/47303954719/job/144942137761)

## Receiving geometry

The starting spatial field was `ef53c2f57b7318db9f952d5b2e83164e5ec5e3128e3f961c8903b35a69a182f2`. Both material coordinates came from that archive. Their strictly subunit contraction bound and the fixed target `a6fae966e9e45c866a9935dab5b1bc10fe383365ce5a3557b0f27f4f8d1898a9` were retained. The independent disk archive provided `refined-registered-disk-1.npz` (1079267 bytes, `513f84137059c0f13b0f19187e972829a5ca4520fdfa8efe1fe71db35c7524bb`). Its pole height changed from 1.41 to 1.4665345030849481. The joint quarter-turn of the disk and angular labels matched the terminal primary position, first radial derivative, and second radial derivative to angular coefficient sum bounds 4.093e-15, 4.397e-15, 1.884e-14. The identity pose gave 3.08462007. One quadratic in the physical radial variable absorbed those three residuals. Every candidate used the archive with its actual meridian orientation. This gives a finite continued polar patch. Comparison with the exact analytic disk over its whole retained collar is a separate question.

At native coordinates $x=0.9979887640449437$, $u=2.809388386525438$ the directed calculation recovered the following principal curvatures. It rebuilt the four Bernstein coefficients of the cubic acceleration from the two endpoint positions, velocities and accelerations, integrated them to recover the same quintic position, and enclosed the true angular Fourier evaluations.

| Canonical position | Lower principal curvature | Upper principal curvature | Largest difference between the two evaluations of $X_{tt}$ |
|---|---:|---:|---:|
| Original two-rim Green position | [-2.7898295838404015, -2.787742571903436] | [-0.1326652802545141, -0.13057826831754935] | 1.489e-10 |
| Previous height and material fit | [-2.8543556369859293, -2.852264806626408] | [-0.14363215677622068, -0.1415413264167] | 9.075e-11 |
| Previous area and Gauss fit | [-16.820150047542487, -16.818163290618028] | [-0.46790713072005025, -0.46592037379559764] | 6.287e-11 |
| New open disk and final world | [-3.0122861061281587, -3.008123120289383] | [-0.16255046613878224, -0.15838748030000713] | 1.293e-10 |

All four collar widths retained positive graph orientation in the continuous certificate. Only the third also obtained the specified enclosing-ball certificate. The upper bounds in the other rows do not prove that their actual surfaces left the ball. The open archived patch begins at the right endpoint of each listed transition.

| Transition in normalized radius | Angular frequency scale | Outermost continued disk arc | Certified radius upper bound | Admitted |
|---|---:|---:|---:|---|
| 0.79053841–0.98470013 | 5 | 0.50945111 | 1.53524772 | No |
| 0.85355339–0.98470013 | 9 | 0.50945111 | 1.53213708 | No |
| 0.91858324–0.98935842 | 14 | 0.50219776 | 1.53000660 | Yes |
| 0.73797370–0.97921374 | 10 | 0.51799389 | 1.53706546 | No |

## Five spatial updates

The new field used 308 Cartesian controls. Each step included 93 actual rim-to-rim paths, with fixed endpoints and three different angular profiles. The scalar design length was 1.4829962915400952, the midpoint of the certified physical reference interval [1.4827573180566753, 1.483235265023515]. The old unit chord directions give a lower affine support for each candidate polygon length. Only the directed area and radial occupancy bounds below justify excluding a fixed world.

| Step | Amplitude 1 score | Amplitude .54 score | Amplitude .25 score | Accepted amplitude | Shortest polygon before update |
|---|---:|---:|---:|---:|---:|
| 1 | 14.77464305 | 11.94389667 | 11.47590101 | 0.25 | 1.29736218 |
| 2 | 11.07962216 | 10.21400379 | 10.76451808 | 0.54 | 1.30543159 |
| 3 | 9.51995368 | 9.50784384 | 9.83451539 | 0.54 | 1.32365784 |
| 4 | 10.02590956 | 9.27977617 | 9.15123655 | 0.25 | 1.33472723 |
| 5 | 10.43318839 | 8.98847124 | 8.75997196 | 0.25 | 1.33875796 |

All fifteen amplitudes have separate objective vectors in the official summary. The curvature and both directed normal-ball penetrations participated on the native and material grids. The free position controls and their first two derivatives vanish on the restored open collar. The two material coordinates stayed fixed through these five updates.

## Final measurements

| Grid | Coordinates | Relative metric error | Max. absolute curvature | Ordered phase excess | Negative ball penetration | Positive ball penetration |
|---|---|---:|---:|---:|---:|---:|
| 1 | Material | 0.32922716 | 4.76784898 | 0.79852707 | 0.00769149 | 0.00696666 |
| 1 | Native | 0.40858916 | 4.76494909 | 1.05078829 | 0.00765200 | 0.00703295 |
| 2 | Material | 0.32897020 | 4.76754313 | 0.80006570 | 0.00759381 | 0.00698614 |
| 2 | Native | 0.40845468 | 4.77056066 | 1.05228052 | 0.00771078 | 0.00694590 |
| 3 | Material | 0.32944332 | 4.77156915 | 0.79970652 | 0.00762075 | 0.00702017 |
| 3 | Native | 0.40868697 | 4.76995280 | 1.05222341 | 0.00770439 | 0.00703034 |

Grid 3 covers the complete angular circle and samples five interior fractions of every original cell near the two boundaries. The largest new principal-curvature magnitude on that grid occurs at index 188, 129 in material coordinates. All six reads are finite. The signed graph calculation covers the full canonical annulus and proves azimuth determinant at least 0.15238744580089922, flow determinant at least 0.11113051888989513, and enclosing radius at most 1.5299446922582869. A graph certificate establishes neither the required global reach nor the full metric tolerance.

The direction-independent total-area deficit is at least 0.1409463 at tolerance $10^{-6}$. Among 528 target bands, the largest capacity deficit is 0.22255058, and the largest empty radial coordinate window has width 0.09434659. These conclusions apply to the accepted physical world with the two registered rims. Both the wider enclosing-ball branch and earlier small-penetration branch remain in the preceding archives.

## Reproducible state

- Main workflow trigger `c09f29f166e085e40e0c3fb6251155d7e36a372e`, job 144942137761, operator/config/workflow blobs `14f2afe96bd4107a3bf3de8863fdf34ce9b9a889`, `536210a7c79ab1e2fa14455d84a128e0df7f3265`, `953f3308236054567060fd6ab681216207b9f4c3`, `4bf5d50ea62fe2c507275606b2996bc3794d5e77`, `3e7c4f4bfa6f3ccdbf20e0103eb5f68e52471d43`.
- Accepted canonical surface `complete-wide-open-receiving-collar-and-short-path-changes.npz`, 3206758 bytes, SHA-256 `bd43852c1d025407357a76c5e806d252dd96ff069f5ac6779d0406f85ab94cd2`.
- Six-derivative grid 1, 1856429 bytes, SHA-256 `a81bb6b8aa00fa57b9651cd93150be0e82044eb69294e0198494ac5e9983baaf`.
- Six-derivative grid 2, 2592847 bytes, SHA-256 `0f75720701058b19af5741e9b53c64c182255416e3655f17914b13579e982190`.
- Six-derivative grid 3, 7504488 bytes, SHA-256 `de156c9abb534d3ba03245c6db301741b79e88ae67c60f471e930a197a368c8d`.
- Artifact 15826821285, 14971540 bytes, SHA-256 `9651128e8630a318f1f981d5b1172bfe9038ede389d9eb31ee93d1664eea1cf8`. Summary 51807 bytes, SHA-256 `2a888810b7b0db0791d8ef0488b14c3d29c7deed1abed3cfb84aa1ff935cd78e`. Configuration SHA-256 `ffce7caef741753ac1ae3594c38650bd2a012637953ca75f26b26ccd6993ae3a`.
- Inner runtime 592804818800 ns and outer runtime 593538107163 ns. Four new disk-width cases, five new spatial least-squares directions and fifteen amplitudes. No earlier disk evolution, Green reconstruction integral, height program, material solve or spatial search was rerun.
