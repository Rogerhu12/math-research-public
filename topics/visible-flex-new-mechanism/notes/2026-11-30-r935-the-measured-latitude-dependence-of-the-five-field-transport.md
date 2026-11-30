# R935 measured latitude dependence after one five-field transport

The five-field experiment started from the saved 39-operation closed surface on the fixed broad-shoulder metric with descriptor SHA-256 `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04`. It selected one coupled five-field update. This gives a 40-operation branch distinct from the full-projector experiment's 40-operation branch. The new result has a slightly smaller sampled metric error and larger measured curvature on two grids.

| Measured quantity after the selected operation | Work | Check | Held out |
|---|---:|---:|---:|
| Maximum relative Gram error | .589256 | .589368 | .587903 |
| Maximum absolute principal curvature times the required radius | 1.043233 | 1.043941 | .971722 |
| Minimum signed squared ball clearance | −2.03532e−7 | −3.81599e−8 | 6.06351e−12 |
| Lower bound from the finite antipodal image test | 1.005949 | 1.005764 | 1.006721 |
| Corresponding required separation | .979162 | .979950 | .979470 |
| Latitude mean's fraction of the weighted squared Gram error | .258336 | .256203 | .258377 |
| Relative error using the unrestricted formal three-entry latitude mean as reference | .559299 | .565897 | .524129 |
| Directional lower estimate for a longitude-independent metric at these same labels | .406241 | .406213 | .389379 |

The three entries in the normalized metric were evaluated on the actual material grids. At each radius the error splits orthogonally, for the chosen positive angular weights, into its latitude mean and its deviation from that mean. The largest signed eigenvalue error at the work peak breaks into .134344 from the mean and .454912 from the angular deviation. The mixed entry makes the largest contribution to the angular squared error on every grid. The work-grid value for that entry, counting both symmetric positions, is .044936 out of .072576. At $y=.366$ two longitudes give .639655 and 1.514938 for the same tested quadratic direction in the frozen frame. Their directional contrast supplies the .406241 entry in the table. These estimates use finite, binary64 tangents at the displayed material labels. A future change to either the immersion or the registration changes the data to which they apply. No directed enclosure or continuous obstruction is claimed.

Both selection grids found a curvature violation near $y=.8598125$. The independently sampled held-out grid passed the tested curvature and ball gates. All three passed their finite antipodal separation test. The full closed-family metric tolerance and continuous geometry requirements remain open. The joint Cartesian and angular continuation uses the better curvature margins of the separate full-projector state. It retains the same metric, and counts the two branches separately.

Public run `46360562783`, job `141654543333`, completed on 2026-11-30 at 06:43:55 UTC. It exhausted its scientific budget during the next level after saving the first level's three complete checks. The official ZIP is artifact `15352594196`, 822164 bytes, SHA-256 `b255005f47d252824c34e270b1cbe21381a45f06a53da2ae84c99a2836c1cc5f`. The saved summary contains the scientific call and cost dictionaries. Its compact public receipt is obtained by reading that ZIP in the joint continuation's separate report job.
