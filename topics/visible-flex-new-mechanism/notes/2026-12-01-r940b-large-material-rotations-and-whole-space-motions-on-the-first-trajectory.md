# Large material rotations and whole-space motions on the first B11 trajectory

Run [46586296460](https://github.com/Rogerhu12/math-research-public/actions/runs/46586296460), job 142432905741, completed successfully on `fe0215642e83d24ac12037d9721865dc5bca293e` at 06:22:38 UTC on 2026-12-01. It accepted zero new spatial updates and zero new material maps. The original first trajectory and its fixed initial induced metric remain the physical parent. The new independent rules observed the following extrema over their stated labels and times.

| Physical path and proposal index | Maximum relative metric error | Maximum principal curvature times sampled rolling radius | Maximum signed squared-ball defect | Absolute material lower bound divided by sampled initial diameter |
| --- | ---: | ---: | ---: | ---: |
| Inherited first trajectory | 0.05057321315 | 0.9891793072 | −1.4290132e−7 | 0.0084101065 |
| Large spatial motion plus the full first Cartesian proposal $[25,0,1]$ | 33.49905252 | 11.26560578 | 1.0500995401 | 0.3099416443 |
| Same large carrier before that Cartesian proposal $[25,0,0]$ | 33.51927911 | 11.26141659 | 1.0501031480 | 0.3100000000 |
| Large material rotation $[6,0,0]$ | 32924.87260 | 1.313072293 | −9.1818182e−10 | 0.2727673974 |

The sampled initial diameter was 10.247530581790167. The first spatial proposal brought the metric peak down slightly relative to its own large carrier, while the principal-curvature and rolling conditions still failed. Its endpoint observations, coefficients and spatial centers were saved as an exploratory recovery state. The normalized last column uses the measured diameter. A rigorous normalized displacement still needs a full initial-diameter upper bound and a directed displacement lower bound. The negative squared-ball entries describe the tested pairs and signs.

The job recorded 1,710,905,442,748 exclusive scientific nanoseconds. The retained artifact is 15459006910, 160794 bytes, SHA-256 `20ff3f03cce29e4f6ee73a5568145ef926c5ce5d6e0c8be6d142f8163f6d0f18`. These counts apply to the first trajectory alone.
