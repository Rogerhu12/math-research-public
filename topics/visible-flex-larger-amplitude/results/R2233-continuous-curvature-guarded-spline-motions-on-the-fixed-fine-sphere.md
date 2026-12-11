# R2233. Continuous curvature-guarded spline motions on the fixed fine sphere

The twenty R2225 snapshots yield three continuous motions of physical positions over the full original time interval, all fixing the R2138 first surface and its metric. On 516 common audit times and the independent R2225 spatial grid, the relative Gram peaks are $2.84571\cdot10^{-9}$, $1.96940\cdot10^{-9}$ and $2.11128\cdot10^{-9}$. The common uncorrected peak is $2.59458\cdot10^{-9}$ to the indicated upper rounding. Every measured principal curvature of a corrected movie has modulus below 3.01014. The middle and fine levels improve the uncorrected temporal audit maximum. The middle level has the smallest peak, so these three continuous fits do not yet exhibit a monotonically decreasing independent error. The curvature and strain audits sample the surface. The analytic bounds below concern the common, finite fitting labels of each level throughout the continuous construction.

Fix the first slot's recorded knots on each level, interpret all twenty coefficient vectors on those same knots and enforce the one linear waist marker by elimination. The maximum absolute normalized-knot difference in reinterpreting another slot was below $10^{-6}$ on the first two levels and zero on the last. Reflected quintic spline gluing gives fixed spatial $C^2$ regularity. The coefficients at time zero vanish exactly. Form three continuous candidate correction fields by linear interpolation on all twenty physical times, cubic Hermite interpolation using the two-sided secant slopes there, and a degree-16 cosine-node barycentric rule using the seventeen recorded Lobatto states.

On the finite fitting grid let $F$ denote the tangent matrix of the uncorrected R2142 positions, whitened by the fixed initial metric, and let $T$ be a candidate tangent correction. Set $R=FF^T-I$, $L=FT^T+TF^T$, $Q=TT^T$. The exact residual of this candidate is $R+L+Q$. A jointly convex upper bound for its largest absolute eigenvalue over all fitting labels is
$$
 U(T)=\max_x\{\lambda_{\max}(R+L+Q),\;\lambda_{\max}(-R-L)\}.
$$
The first term is matrix convex because $T\mapsto(F+T)(F+T)^T$ is matrix convex; the second is affine before the maximum eigenvalue. Also $U(0)$ is the exact original maximum. Weighting candidates that pass $U(T)<U(0)$ with any nonnegative continuous weights, and retaining a positive weight on zero, gives a continuous field with fitting error at most $U(0)$ for every real time.

For a separate curvature bound at a fitting label whiten both differential slots by the *current* uncorrected metric. Let $d$ bound the Frobenius norm of the whitened differential of the candidate, $H$ its current covariant Hessian norm (the mixed entry counts twice), and $k$ the larger absolute original principal curvature at this point. The chart connection term is computed by projecting each original Hessian vector onto the current orthonormal tangent frame and subtracting that coefficient times the candidate's whitened differential. The flat polar Hessian supplies the disk frame. For a nonnegative scale $\alpha$ with $\alpha d<1$, contracting the new covariant Hessian with the new normal gives the bound
$$
 |\kappa_{\rm new}|\le (k+\alpha H)/(1-\alpha d)^2.
$$
For $K=3.015$ impose $\alpha(H+2Kd)\le K-k$ and $\alpha d\le1/2$ at all labels, taking zero scale if the original has no room. These linear budgets imply the displayed bound is at most $K$ whenever the original lies below the threshold. They persist under convex combination by the triangle inequality. The calculation uses the full available scale, its half and its quarter for each of the three candidate fields. Use weights proportional to $[(U(0)-U(T))_+/(4\cdot10^{-5}\ {\rm ppm})]^6$, with unit unnormalized weight on zero. The resulting coefficients depend continuously on physical time since the positive zero weight prevents a vanishing denominator. Thus the stated bounds apply in exact arithmetic on the fitting labels for the entire selection rule, including times between audits. Floating reconstruction on the held-out labels is reported separately.

Restore [the selection program](../notes/r2233-189.json), the four programs of R2225 and that run's nine spline archives. Run continuous.py for level and slot each in 0, 1, 2. The full time list is the union of 384 shifted uniform labels, the 129 cosine labels and the twenty fitted times, including the initial time. Run 48876633504 completed all nine reports and coefficient files. Each slot covers 172 times. The archives store the selected combinations as well as the complete per-time Gram and curvature readings.

| Level | Slot | Artifact | Report SHA-256 |
|---|---|---:|---|
| 0 | 0 | 16570330851 | 0e76f06c73bcca6f4d22b944a8ea5fbfebcbf0c2097b862c1ef40480c89ff106 |
| 0 | 1 | 16570126412 | 5801970af9cbb39bc047d632d1bdb49376d120b19214482df51b712428b1071f |
| 0 | 2 | 16570420632 | 4333a8acf41d257d863d41584d239c0a558faf305151bc4c508632097ffe5041 |
| 1 | 0 | 16568519466 | 64bb74646f89d5210f90631e95f964c01c1391b606548ea0d02ea4272be46670 |
| 1 | 1 | 16569563391 | 9e4f9a7b1bd108c62bd5d28860bf8db9e22b9b419a185c872abbe2e9d3c0ff4b |
| 1 | 2 | 16571005152 | 9e1802a97f1804e48eec80eb9f98ed5dd9f68341516caa2b58865327ff298a1c |
| 2 | 0 | 16569383216 | c6f86f9ca93a9fd6b2ea8728fda32c534ccd7ae7de684ad70f8fdb862add1bd2 |
| 2 | 1 | 16570596226 | 1304ffa7f6287740f31fef44c33f3a95347412607ed98f73dcc6416ef8602ad3 |
| 2 | 2 | 16571140175 | 1dd2ad06f3d9979c555cb130db8673190de58c158b75768839890186ab0e77a4 |
