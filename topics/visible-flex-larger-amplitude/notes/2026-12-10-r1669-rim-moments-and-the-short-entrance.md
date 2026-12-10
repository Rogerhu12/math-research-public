# The second angular moments at the physical entrance

**Numerical evidence.** [R1669](../results/R1669-an-angular-integral-forces-a-wide-collar-before-a-radial-cap-can-turn-elliptic.md) uses two measured inputs and the vanishing mean from the sign-reversing rotation. The [C++ source](../scripts/r1669-short-entrance.cpp) with no arguments gives the values and then searches for a changed entrance. From the topic directory run

```bash
g++ -std=c++17 -O3 -o four scripts/r1669-short-entrance.cpp
./four | tee four.txt
sha256sum four.txt
```

Native Actions run 48663669111, output SHA-256 `d864b6267b856637e0c8fe611c2dc47b1a9514d2c6b86dd0802fc2d1d61c655d`. The radial input and coordinates in the first three cases are exactly those in the [last R1661 trial](2026-12-10-r1661-four-saddle-sectors.md). The script integrates $r^2 n\sin(2u)$ and $r^2 m\cos(2u)$ on $[0,\pi/4]$ by the trapezoidal rule, using the same angular mesh as the frame integration, and multiplies both by eight by symmetry. In order, the results are

| $N$ | $X_0$ | $Y_0$ |
|---|---|---|
| 960 | 5.993920 | -7.161562 |
| 1664 | 5.993902 | -7.161565 |
| 2944 | 5.993674 | -7.161626 |

The inequalities on the moments have appreciable margins here but have not been certified between mesh points.

## A different radius and a shorter path to the marks

To reduce the exposure to the straight-ray constraints, use the independent lower bend of R1661 with top flat radius $1.0001$, upper turn $.25055$, cylinder end depth $.30$, lower turn $1$, and bottom flat radius $.25065$. The comparisons in the script use the circular limit of the two turns. The target scale for the numerical search is $\rho=.2505$. The objective penalizes the length $V$, shortfall in $Z$ below $.251$, and curvature above $3.954$. The search uses seed $9257662$ and the four grids $84,136,204,288$. Its final Hermite values and terminal angle are

```
3.9549875590567098 3.9537132754103332 3.9502265202761042 3.9291505808777227 4.50079043981198 5.7072105063568035 6.646860469338927 6.8138099860367403 7.3016682003783844 8.7359678549598012 9.4060926890619321 10.999235636492275 11.952519380123945 2.2079862430145489
```

At $N=4032$ this gives the following entrance data.
$$
 V=.39778056,\quad r=.79122046,\quad p=.59493913,\quad
 \sigma=.81310109,\quad A=.73767403,\quad Z=.25100408,\quad N_z=.12863160
$$
where the normal is taken at the low mark and $\sigma=\int k\,dv$ is the angle at the straight ray. The straight mark radius $(1-V)/\rho=2.40407$ exceeds the $2.375$ upper end in the last test of R1672. The moment pair $(6.02899,-7.34161)$ is large, but the bounds on $L,r,p$ in R1669 no longer match. The sampled maximum absolute principal curvature was $3.95631$ rounded up, with sampled chord radii above $.25285$ on the annulus and $.25055$ against the fixed exterior, using the same $.02$ cutoff as in R1661. The maximum discrepancies of radial versus angular paths were approximately $.00000714$ in position and $.0000589$ in frame vectors. The checked angular edge defect reached $.0004521$. The physical annulus and the missing disk therefore still require independent analysis. No complete surface is asserted.
