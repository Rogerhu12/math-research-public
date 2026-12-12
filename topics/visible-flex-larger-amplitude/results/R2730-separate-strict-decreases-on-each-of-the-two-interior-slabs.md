# R2730. Separate strict decreases of both physical interior maxima

The R2726 comparison holds on **each** interval separately. With the same fixed B input, write $E_j$ for the whole-sphere maximum over time interval $j$ in ppb. Then
$$
\begin{aligned}
 E_8(Y_8)&>467.69>350>E_8(Y_{16})>125.58>16>E_8(Y_R),\\
 E_{13}(Y_8)&>566.44>122>E_{13}(Y_{16})>25.18>20>E_{13}(Y_R).
\end{aligned}
$$
The upper bounds are R2654, R2662, R2706 and R2726. R2726 gives the lower bounds on the second and first positions of the two rows respectively. Two additional point estimates suffice. The second is important here because the measured global maximum for the middle motion is on the *other* interval.

Apply the R2726 signed generalized eigenvalue calculation to the following two points with 640-bit ball arithmetic and the same $10^{-10}$ ppb tolerance. Each displayed binary64 radius label is increased by $2^{-40}$ before using the exact radial segment. The degree-eight comparison uses the R2586 archive. Restricting the R2642 degree-sixteen array to every other interior control would change that first position.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9695eec8cfcf89224d28d7059e54a7f45ee06f1a/.github/workflows/larger-6b811939-separating-the-real-interior-peaks-by-material-directions.yml) · [Public run 48968979344](https://github.com/Rogerhu12/math-research-public/actions/runs/48968979344), parts 0 and 3. Rows give interval, degree, time, chart, label, angle and discrepancy in ppb. SHA-256 of coupled-report.json follows in part order.

```
[8, 8, 0.36592187499999995, 0, 0.0, 0.7113934866471268, 467.699290457132]
[13, 16, 0.6420826296296296, 0, 0.002473913786488695, 0.9806047512775081, 25.181249894257856]
d8bc62815eccde5c20f2a951d0247efb682d39f36ff19d2a11f61e25574331c3
8a3b7ff8adb632cd3483234a4843c7953cd3aaf148980a5b697e4b56634a3009
```
