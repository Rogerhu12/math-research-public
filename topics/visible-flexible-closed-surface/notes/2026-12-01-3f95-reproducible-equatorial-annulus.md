# A second physical realization of the R433 annulus

The recovered runtime generated the following independent realizations at the same original R395 target. Its 13-mode shape used 48 fourth-order panels and its 21-mode successor used 72. Both used 28 optimization steps per regularization stage, high-mode weight .18 and outer material target .1905. The second solve was initialized with the first. The position integrations retained degrees 108/165 on 384/576 angular nodes, respectively, at 97 radial stations. This continuation produced new coefficients. The strict inequality below compares the two coordinates obtained in this run.

| Field | 13 mode | 21 mode |
|---|---|---|
| Codazzi archive | 14e461183596c705d64eceb3cfff80f118a354f9b477f1677bf9cac74aaa5deb | 03044d3f326ebf4c7468460a9ce6e7287e0803e25494ec48bc698fb97d68a456 |
| Position archive | ea92b516cfc664119b19096057963cda6e48b1dbac5e73c1740221bb990b266b | 47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596 |
| Pointwise lower bound on relative error | 1.1753185031626352e−5 | 2.8993637736893865e−7 |
| Lower-bound angular node of 1536 at the free rim | 1198 | 785 |

All 6,145 radial intervals were enclosed over the entire circle. The 21-mode table's continuous upper bound was 5.755677746272878e−7. The exact seam adjustment at the equator was the same rational −311/880453727150931968 as in R433 and changes this metric estimate by less than 8.2e−18. Both sides together therefore give strict full-annulus improvement at every phase. Three equatorial material labels certify displacement greater than .19049999961489 after arbitrary rigid registration, including reflections.

The independently enclosed two-sign Sylvester margin exceeded .22926701 at the budget 100/37. The cylindrical support exceeded .40196473, offset comparison stayed below .05569274, radius exceeded 1.39354574 and squared position norm stayed below 3.41751178. All 1,152 radial pieces times 1,536 full angular cells passed. This particular geometry cover encloses both the unadjusted and the exactly seam-adjusted entity. The exact common radial width in each calculation is 990791918021509/2251799813685248. The two inner-facing boundaries of this construction remain open.

The file R433-equatorial-annulus-reproduction.zip contains both fitted shape archives, both XYZ position archives, the original fitting seed and all four actual enclosures. Its SHA-256 is 52350eba6c4de274da3c9bdb4ae9fd4485106624fa44ca07f502780c824cee7c. The Gram and geometry receipt digests are 1ddbcdee3013a24a856324f4a2d760de710d7c5e31e90aeeee90b44afe75e5f7 and 98083b48c918cde8e50aa54b5cea47319d7887c557b86c07d88af767fed73bb3. Subsequent surface constructions can evaluate the stored physical fields directly without repeating the sparse fit.
