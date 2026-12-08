# Free torus endpoint markers give twenty-four distance corridors and one genuine joint world and metric step

The two physical endpoint shapes and the two marked material trajectories have changed. A half step acting on the three world coordinates and one common positive tensor reduced the independent maximum absolute log eigenvalue from 0.9156401831 to 0.8974154023. The macro certificate from the two sampled material positions has substantial headroom. The common metric remains far outside the required accuracy.

## Physical and material definitions

The new initial endpoint uses a quarter of its 26 compact ambient field coefficients and the new terminal endpoint uses half of its own 26 coefficients. The full closed source shape and all coefficients are defined in [the endpoint geometry note](R940-both-endpoints-of-the-actual-torus-move-near-their-parabolic-curves-before-their-two-material-markers-are-reassigned.md). The first physical correction interpolates the two endpoint fields linearly in time. At every time the reference signed parallel is evaluated from the same 192 by 96 periodic quintic guide, anchored by two exact guide values. Its continuous-time global transversality still requires proof.

On the 112 by 60 endpoint grids, a length-weighted graph of genuine world paths found 24 connected possibilities. In the first one the initial chord is 2.22070646 and the graph distance is 13.83276573. Holding one terminal point fixed and moving the other on the full straight parameter arc gave graph distances from 10.3190239 to 17.3051860. The minimum sampled terminal chord on this arc was 9.7859951. These path-length estimates select a candidate. The exact two-sided intrinsic-distance test requires a separate closed-surface lower bound and an upper bound on an actual path.

A unimodular angular change followed by two explicit periodic shears yields a material diffeomorphism of determinant one for every time. The chosen initial raw coordinates are $(6/7,2/5)$ and $(11/28,7/20)$. The terminal coordinates, in the same order, are approximately $(0.7706971624,1/6)$ and $(5/14,1/10)$. They are frozen in the returned material coefficient file. The terminal coordinate on the arc was picked by interpolation of graph distances. The true endpoint chord values for this numerical candidate are 2.2207064583 and 10.3631679098. Their difference gives 4.0712307258 after division by two and applies to alignment by any Euclidean isometry. The finite initial diameter was 9.5245641054.

## Coupled world and common metric update

The complete 25-phase output contains registered tangent matrices and all six raw second-order world jets at 1,232 material stations. One smooth positive target starts from nine physical time slices and a 31 by 17 log-Cholesky interpolation. Its independent 37 by 19 spatial evaluations over all 25 phases have maximum relative spectral error 1.4983742 and log magnitude 0.9156402. A linear program couples 117 localized physical vector coefficients and 72 common tensor coefficients, including the true initial world variables. Its linear log epigraph is 0.876112.

| Step | Actual log peak | Smaller finite focal or rolling radius | Radius less one tenth of the finite initial diameter |
| --- | ---: | ---: | ---: |
| Parent | 0.91564018 | 0.95112643 | −0.00132998 |
| Full | 0.88284648 | 0.93795075 | −0.01450566 |
| Half | 0.89741540 | 0.95432962 | 0.00187321 |
| Quarter | 0.90613779 | 0.95272533 | 0.00026892 |

The accepted half step retains all three physical jet components, the full fixed common tensor correction, the actual 25-time world data and the 117 defining physical field amplitudes. Its finite radius is a diagnostic for these stations. The changed physical family needs its own whole-time rolling and focal proof.

The macro corridor search ran in 48168505999, job 147839797472, artifact 16220858778 (6,525 bytes, SHA256 7e6dad58565235b3a6c219e12c38a501024415ac4a195f5e49c9396363e2594f). The complete movie and the joint correction ran in 48171436938, job 147850183028. The complete movie artifact 16221553812 is 6,446,097 bytes, SHA256 24ce992d680b344a967eded9e670588f9be5312c5d95952d0ff9d427a3675fb8. The correction artifact 16221189190 is 4,295,369 bytes, SHA256 392a3e3b487dbc9b0b8751e7c85f97496cc6100300eb423bd9a7053a243b98c4. The separate [intrinsic distance obstruction](R940-the-intrinsic-distances-of-two-literal-torus-markers-exclude-a-common-metric-for-two-complete-endpoint-shapes.md) refers to the retired fixed-marker input. It does not assert an obstruction for these newly assigned positions.
