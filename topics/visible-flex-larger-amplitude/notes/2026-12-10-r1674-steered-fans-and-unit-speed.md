# Shifting the characteristic and continuing beyond unit radial derivative

**Numerical evidence and failed trials.** The entrance is the selected short input from [the R1669 experiment](2026-12-10-r1669-rim-moments-and-the-short-entrance.md). The full circle is reconstructed from a whole quadrant by rotating through $\pi/2$ and changing the sign of height. No mirror condition at the low mark is imposed on the first two trials.

Use [the C++ program](../scripts/r1674-continue.cpp) and [the selector](../scripts/r1674-select.py). From the topic directory, replace 3 with the desired trial.

```bash
python3 scripts/r1674-select.py 3 > four.cpp
g++ -std=c++17 -O3 -o four four.cpp
./four | tee four.txt
sha256sum four.txt
```

The independent runs used the following seeds and standard output hashes. All parameters, including the graded meshes and fixed initial inputs, are in the selected source.

| trial | native run | seed | SHA-256 of four.txt |
|---|---|---|---|
| 1 | 48664042883 | 13992179 | `527e1fa10817189418dbc792d5e0b0e4b73e418f18a2212bfcb2de0a23951cae` |
| 2 | 48664276050 | 7749912511 | `27a38a80ccca38ae8885978ae18ccb1c6f91effe9be806ac6be533d267db3c5c` |
| 3 | 48665273683 | 10608743 | `fab4f52d7e3cbae852983b3190c9c8a614a09da36543df7a9e7206fae3567883` |

## Steering

In the coordinates of [R1674](../results/R1674-the-radial-derivative-must-exceed-one.md), the seam control is $P/L=\phi(X)$. Its material angle satisfies $\gamma'=-\phi$, and $M/Q=w$ satisfies $w'=a\phi-bw+gw(1-\phi w)$ by (3). Use a cubic with zero slope at each of nine knots $.06+.19j$ and zero outside, with zero first and last values. The left and right incoming controls are $\phi,-\phi$. The two angular inputs at the meeting point are transported from their distinct sides. In a quadrant with unit aperture set
$$
 S=\min_{u,\lambda}\frac{\lambda+\sqrt{|F+\lambda E|^2+(F_z+\lambda E_z)^2}}{.2505},
 \qquad \lambda\in\{.205,.2505\}.
$$
Here $F,E$ are evaluated at the inner rim on the sampled angles. The square root times $\sqrt2$ is the distance between adjacent extrapolated points under the quarter-turn symmetry. For a straight axis it recovers $S=(1-V)/.2505$ at that angle. It measures only linear extrapolation and gives no true lower bound on geodesic separation.

* Trial 1 used the extrapolation criterion and a soft curvature penalty. The apparent gain $S=2.46124$ at $N=2688$ failed the tube immediately, with largest sampled curvature $4.31049$ and sampled chord radius $.23206$.
* Trial 2 raised the curvature penalty. At $N=3456$ the best measured height was $.25080470$ at $u=.771763$ with $V=.39925427$, $A=.73513471$, $S=2.39827$, maximum sampled curvature $3.97078$. Sampled chord radii were at least $.25234$ against the active annulus and $.25055$ against the exterior with the R1661 cutoffs. The radial and angular paths still disagree by up to $.0000853$ in position and $.000151$ in frame vectors. The test did not improve on the extrapolation at the straight entrance. The first pair of trial outputs report twice as many angular radians per sample as the half-quadrant input.

## Continuing the static surface

Trial 3 returns to the fixed short input without steering and varies only the subsequent $k$ profile. Write $s=X-X_0$ from the measurement. At $s=0$ take $h_0=\sqrt{1-p_0^2}$ and $a_0=-p_0r_0k_0/h_0$. Then
$$
 h=h_0[1+.06a_0(1-e^{-s/.06})],\qquad
 v_X=h/k,\quad p_X=rkh,\quad r_X=ph/k .
$$
Use cubic Hermite control values for $k$ at spacing $1/12$, with the derivative matched at the measurement. The code uses (3) and (4) in R1674. The initial mesh is allocated three quarters of the radial rows and this continuation gets the last quarter. In the terminal search $0\le s\le.61$.

On the $2688$ mesh $p$ passes through one between $v=.42899$ and $v=.44122$. At the final latitude $v=.5251514$ one has $p=1.884278$, $r=.9478523$ and the low mark reaches depth $.3771973$. The Jacobian ratio monitored in the two characteristic charts stayed above $.2707$. The path discrepancies at that resolution are $.000207$ and $.000392$ rounded up. The continuation **fails** the reach condition before unit speed. Even at $v=.40414$ the sampled curvature maximum already exceeds $4.12$. By the final latitude the low angular normal curvature reaches $5.52748$.
