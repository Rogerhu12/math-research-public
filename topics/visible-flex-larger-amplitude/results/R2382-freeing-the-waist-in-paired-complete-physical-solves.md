# R2382. Release the moving waist coordinate in fifteen paired full position tests

**Release exactly one constraint.** Take the R2246 Tile 3 initial geometry, its induced metric and the same R2298 cubic predictor through zero and all 21 positive nodes. In the held solves require the *new correction* at the moving waist label $(0,0)$ to have zero first Cartesian component. In the free solves remove the projection along the inverse normal matrix applied to that row in every linear solve, including the quadratic reprojections. No initial coordinate changes. The symmetries are the same. Use the ten reweightings and continuous nonlinear cost steps of R2366. Train with five probes at offset $.5$ and test with seven at $.197$.

Paired relative spectral peaks in ppb (held / free) in the independent audit

|Counts and grading|.015225383132953851|.31640625|.703125|.776|1|
|---|---:|---:|---:|---:|---:|
|152,98,51, .71|.094245/.094244|.117888/.117888|.387022/.387028|.317277/.317248|.365986/.365999|
|210,140,67, .71|.057999/.057994|.081832/.081832|.361795/.361799|.285524/.285501|.264982/.264982|
|252,168,73, .798|.051022/.051024|.044637/.044637|.343440/.343430|.267568/.267567|.143666/.143665|

The largest absolute change in any of the 15 pairs is below $.000029$ ppb. At $45/64$ the three free corrections of the marked coordinate are $-1.600208,-1.599586,-1.599784$ in units of $10^{-6}$. The corresponding RMS values are $.233260,.229942,.226240$ ppb. Thus the row does move the material point, yet its release in these solves leaves essentially the same distributed error. This comparison is confined to the given subspaces and five clocks. It gives no obstruction for other moving directions or for jointly changing the initial surface.

[Tracked program and environment](https://github.com/Rogerhu12/math-research-public/blob/346af8a0dec3c00f3aa2fec763bc73301969db0d/.github/workflows/larger-6b811939-free-coupled-shoulder.yml), SECTION 0 through 5 alternating held and free. [Run 48927674265](https://github.com/Rogerhu12/math-research-public/actions/runs/48927674265), ZIP identifiers and SHA-256

~~~text
Unpin 0 16597697637 281bf61f938a9be74cf04ce08d514a4b2432618e40d27a31290be076c5fae4f9
Unpin 1 16597577233 52b3f1d46d57d65c3edce39265401faeaca231f2fddabbc5508c5168594535bf
Unpin 2 16598445380 7a3a4c9b8e4d38af23205935bdca875742409dc7a2c86ebb0097794109a70f7e
Unpin 3 16597489338 01dea2b0124f884c0389d12ebf7f9fa4d5e98a55bfbeafab32e6a85d3f227533
Unpin 4 16597588718 6bc76dfe80721f7820e05f0c61476dfa03e005bae2c4406f7503d6fe4aac7fed
Unpin 5 16597554175 0f9d840c68176431470a54fdab725b715d618b91fc6ae585d9bb0875fc553b29
~~~
