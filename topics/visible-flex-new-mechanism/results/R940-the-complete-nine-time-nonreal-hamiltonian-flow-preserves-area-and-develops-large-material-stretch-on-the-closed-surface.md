# The complete numerical Hamiltonian flow preserves area and develops large material stretch

The registered area-form-preserving Hamiltonian now has all nine full Cartesian states and propagated tangent derivatives. On the original 23,510 moving free vertices, the largest terminal principal stretch of the numerical tangent system was 51.16975. The terminal peak of the relative Gram deviation from the initial tensor was 2,617.34369, with area-weighted RMS 29.70788. The largest determinant error in that tangent system was \(1.73\cdot10^{-13}\). Determinant conservation allows one principal stretch to increase while the other decreases.

| Time | Largest recorded stretch | Peak relative Gram deviation |
|---:|---:|---:|
| 0 | 1.00000 | \(1.34\cdot10^{-15}\) |
| \(\pi/32\) | 1.73117 | 1.99696 |
| \(2\pi/32\) | 2.99853 | 7.99115 |
| \(3\pi/32\) | 5.16087 | 25.63455 |
| \(4\pi/32\) | 8.57281 | 72.49313 |
| \(5\pi/32\) | 14.65865 | 213.87593 |
| \(6\pi/32\) | 25.05868 | 626.93754 |
| \(7\pi/32\) | 31.39332 | 984.54054 |
| \(\pi/4\) | 51.16975 | 2,617.34369 |

The complete closed material mesh contains 49,911 vertices and 99,818 faces. The integrator used 32 midpoint steps and parallel-transported tangent frames. It queried the original continuous-donor projection oracle 3,132,993 times. Every query returned a geometric enclosure. The largest retained zero-location distance allowance was .000327607 and largest normal uncertainty .078406. The propagated derivative uses the nominal active-simplex Hessian. Its determinant conservation is a property of the implemented traceless variational step. In a separate 25-point test with twice as many time steps and actual neighboring initial positions, terminal coordinate changes had median .000820 and maximum .005455. The difference between the finite-difference tangent and independently propagated tangent had median .03724 and maximum 14.724. These values limit what can be inferred from the late-time peaks.

The mathematically defined smooth Hamiltonian moves material on the same initial surface, preserving its area form and its image. A separate [true positive-time arbitrary-reference obstruction](R940-a-genuine-positive-time-hamiltonian-on-the-fixed-smooth-nonreal-sphere-forces-every-common-metric-past-one-ppm.md) proves a common-metric error of at least 89.851623 ppm on the actual fixed smooth level. It uses direct interval derivative bounds in a proven open patch and does not depend on the numerical late-time tangent approximation.

## Completed calculation and two transport failures

The first run `47786388390` stalled on its initial 23,510-point request. The Python side wrote the packet before reading any answer. The original subprocess emitted a 184-byte answer after each 24-byte input coordinate, allowing both pipes to fill. The repair reads the complete input packet before emitting responses and leaves the per-point geometry untouched. The entire original run was canceled without a completed anchor. Buffered run `47792960077` then exposed an assignment to a read-only NumPy view on the first projection refinement. It returned a failure receipt with artifact `16048341673`. The final driver copies that buffer before changing selected rows and saves completed time anchors until the complete result is written.

The successful run was `47793474887`, job `146541280822`, scientific wall time 77.710816197 seconds. Buffered C++ source `619968d4dd1acfb12e5fd86d1ee218284ea6e4ee`, final Python source `0ecd663955194aac73e172f6bd50f2a1541a4925`, configuration `492934cb91e7effeb12e1c9727aaaf85f7083cdc`. Artifact `16048462522` contains all nine complete states, all free tangent derivatives, independent refined positions/differences, and the summary. The archive is 26,611,661 bytes with SHA-256 `3c3b1d70c7ef9e68443e582171d58d5b1f7549c8e10d67a640ccfea02dfa5202`.
