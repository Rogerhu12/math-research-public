# Two physical steps reduce bending and both measured normal-ball penetrations on the low-contact wide annulus

Public run [47281688292](https://github.com/Rogerhu12/math-research-public/actions/runs/47281688292), job 144868587765, accepted two full steps from world `4617d3c68af42a56b00f7387d2bddacb7eeab95705726402361342da3cd4d145` with its previously fitted material coordinates `9b3c27fcb76fb29ef5ed6dca22c156f18b953f8a3e8de245ec398f71e20314c1`. At zero new controls all six world derivatives and all six material derivatives, counting position, agreed exactly with the two archived grids. The two material coordinates stayed fixed throughout this experiment.

| Measurement | Incoming fine grid | Final fine grid |
|---|---:|---:|
| Ordinary material Gram residual | 0.762196 | 0.751390 |
| Ordinary ordered phase residual | 3.648872 | 3.228046 |
| Supplementary fixed-world absolute principal curvature | 14.482477 | 13.016326 |
| Supplementary negative normal-ball penetration | 0.011996 | 0.007396 |
| Supplementary positive normal-ball penetration | 0.018273 | 0.014973 |
| Supplementary positive penetration with source on a fixed hard rim | 0.001320 | 0.000891 |

The coarse and fine ordinary grids gave absolute curvatures 12.967103 and 12.831455. The independent fixed-world grids gave 13.021922 and 13.016326. The latter peak was at radial fraction 0.85 and world azimuth 0.176523. Five local curvature searches in the accepted field attained a maximum of 12.763228 and missed the larger peak on the independent fixed-world grids. On the fine grid both largest signed penetrations involved moving points. Holding the source on either hard rim gave negative and positive penetrations 0.004834 and 0.000891. The negative fixed source was on the right rim at angular index 240 and its moving target was at radial fraction 0.956762. The positive fixed source was on the right rim at index 520 with target at fraction 0.903025. The finite hard-to-free constraints below apply to that source order. None of these finite grids gives an all-pairs reach certificate.

Each physical direction used 25,298 radius inequalities for 5,537 work sites and 7,112 guard sites, in addition to spatial and spline derivative trust bounds. The incoming penetration and sign-specific allowance determined the width of each site's radius interval. For the first direction, both grids used ceilings 0.005851107 and 0.001869709 for the negative and positive hard sources. For the second they used 0.005836170 and 0.001505101. The interval construction bounds the entire admitted radial displacement at each selected site. The independent endpoint read also measured moving sources, reversed pairs and reflected copies of the annulus.

| Direction | Fraction | Peak divided by the design curvature | Work/guard Gram | Work/guard phase | Realized six-derivative trust ratio |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 4.235904 | 0.757097 | 3.453222 | 0.691903 |
| 1 | 0.76 | 4.281241 | 0.758006 | 3.491162 | 0.525840 |
| 1 | 0.49 | 4.334897 | 0.759020 | 3.534181 | 0.339023 |
| 1 | 0.245 | 4.384711 | 0.759932 | 3.573525 | 0.169510 |
| 2 | 1 | 3.984103 | 0.750255 | 3.217569 | 0.610067 |
| 2 | 0.76 | 4.040632 | 0.751939 | 3.273169 | 0.463625 |
| 2 | 0.49 | 4.104193 | 0.753802 | 3.336440 | 0.298898 |
| 2 | 0.245 | 4.168076 | 0.755463 | 3.394515 | 0.149441 |

All eight trials passed the finite interval, coordinate, derivative and physical acceptance tests. Each of the two directions required six new HiGHS master solves. Their final unscaled epigraph excesses were 2.712e-12 and 0.077638. The solver compared the trust-rescaled solutions against the complete working model, and the line search measured the actual new surfaces. Earlier path programs, material registration solves and physical trial amplitudes were reused from their archives.

The fine ordinary grid attained minimum area 0.335515, smallest relative metric eigenvalue 0.248610 and antipodal diameter lower bound 3.049842. The finite endpoint projection discrepancy was $1.14\times 10^{-11}$. The control certificate retained the enclosing radius $6895011029504229/4503599627370496$. The positive penetrations and the remaining Gram and phase residuals leave both the tube and the requested common-metric construction open.

| Returned object | Bytes | SHA-256 |
|---|---:|---|
| selected-world-controls-inside-hard-radius-windows.npz | 9442 | `e871b3a7b22740e28ecce09bd1e29f478dbbcc5fe68b7bc8a18c06c5914d7130` |
| hard-source-window-world-and-material-0.npz | 2054720 | `c511994694ef7991b9933e43864ee68b1a95efa60a13ba07fedd3f4374d39715` |
| hard-source-window-world-and-material-1.npz | 4357026 | `73e9421280f6bc3289473c28f33f87bd18d9b6d6a90a0893831b8bb20f9e2a21` |
| hard-window-direction-0.npz | 2768 | `336a2f465c7e55f1c58040b0d2b342fc9c90d35c8e19bd1416de9d1a2199acd6` |
| hard-window-direction-1.npz | 5503 | `5b7bb1925ff80b676718d670bcef918137cf95b60a4d4bec2908db052c0f2b4e` |
| summary.json | 126308 | `7b561bfbb7e1d96a42b8f6b05c730e84cc95395ae5101225f10218d8631b8dc1` |

Artifact `15815728224` has 6,536,312 bytes and SHA-256 `bbab6e86b944d5ea6853adf8d60ad05c6c7f2ce05155cdd0777ec0afb38beaeb`. Trigger `7128edd1856ce01e1a57a74261661f00e23aa98a` used configuration SHA-256 `a72555649adc7650614fcf4774f6b5870c97fd23655b9ca5c38a09f1cc13c94a`. Inner scientific time was 379,651,511,126 ns and outer timed invocation was 380,494,132,149 ns.
