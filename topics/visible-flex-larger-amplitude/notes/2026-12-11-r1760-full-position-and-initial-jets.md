# One closed material position, physical initial jets and the six time segments

All entries below are independent finite-mesh diagnostics. Each initial first jet has the prescribed derivative of the physical four-mark clock. The rotational-mother calibration is distinct from the true nonrotational initial first jet. A large forced second-order residual belongs to the selected finite first field and the listed finite trial space.

|Word|Meridian perturbation|Rotational control|Independent first maximum|Independent forced second maximum|
|---:|---|---:|---:|---:|
|0|(0, 0)|2.400753e-16|0.056654397|56.013266|
|1|(0, 0)|2.311649e-16|0.056473192|54.793452|
|2|(0, -0.044)|2.862645e-16|0.069007844|169.65298|
|3|(0, -0.044)|2.676183e-16|0.068607938|163.88570|

|Word|Phase|xx|xq|qq|Peak C|Minimum weighted support|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.1|0.0064826112|0.0054423626|0.0050539344|3.3804257|0.73594489|
|0|0.27|0.0065730052|0.0080650335|0.0091263313|3.7846660|0.81722412|
|0|0.5|0.0063682988|0.0054310147|0.0042671614|2.3231694|0.95998445|
|1|0.1|0.0064719037|0.0054415592|0.0050393199|3.3823650|0.73587735|
|1|0.27|0.0063121207|0.0082521963|0.0095672295|3.7185068|0.82006298|
|1|0.5|0.0067806181|0.0065722310|0.0052673299|3.1457213|0.96445205|
|2|0.1|0.0064600250|0.0051809045|0.0044925552|3.2924776|0.73517579|
|2|0.27|0.0062229653|0.0077169728|0.0044828038|3.2622659|0.81614407|
|2|0.5|0.0025014879|0.0018638749|0.0019319788|2.9109184|0.94808466|
|3|0.1|0.0064598695|0.0051754981|0.0044889983|3.2926882|0.73511016|
|3|0.27|0.0062471759|0.0076736106|0.0044215770|3.3383494|0.81610438|
|3|0.5|0.0025765466|0.0020803834|0.0022948072|3.2084757|0.96040705|

|Word|Worst tested between-node Gram|Time of that sample|
|---:|---:|---:|
|0|0.016052603|0.82|
|1|0.018912532|0.39|
|2|0.016384356|0.61|
|3|0.014353756|0.82|

## Reproduction

Original run `48706958527`, scientific branch head `a6c4e80497b4db0231546ded0e790b46fe467322`, workflow blob `c82e78c08df23c96264d29570f66b9b9141ebe14`. The original literal program is `scripts/r1760/one-closed-position-source.json`, Git blob `1749040b249b5ccb0d171a65c3ed4d11aeba8c2a`. Its immutable partial-git loader names each parent source. Python 3.12 used NumPy 2.2.6, SciPy 1.15.3 and single-thread BLAS. Original word 0–3 starts are the four corresponding complete R1756 `free-material-edge-fields.npz` archives. Their IDs and SHA-256 values appear in the R1756 note and are asserted byte-for-byte by the loader. All four native workers pulled and compared the three rules at main `b0e95aeaaa9bd4213b938feeb92de5d40024ea9d`. The output ZIP of each job contains the fixed physical parameters and complete spline/jet coefficients.

|Word|Job|Archive ID|Bytes|ZIP SHA-256|
|---:|---:|---:|---:|---|
|0|149720442130|16484615050|13628|`8b6522b164e5ea0d617af381b5ca7f374e430b91b2fc02a0b55c9f9942ee3b05`|
|1|149720441464|16484078737|14605|`1f4d3ad250371cdccf74e2af2eb1d43ce30376871d32d7d0fa34bcdc55d5a19f`|
|2|149720442003|16484565192|18029|`2b29a19a7f89ea06d55bfa2925b8f3cc32b2b2d49be9b05a6ba6a3dd3245b7c9`|
|3|149720441852|16484203297|19384|`37650cc3f220d888eb594d937d9e528da7c6b45024233ea59f6ed5e318d4e9fd`|
