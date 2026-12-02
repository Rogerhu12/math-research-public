# The definite 3a5348 wall circles still miss the fixed Gaussian curvature quantitatively

Use the 3a5348 physical field and complete metric 89388d37 from the central support floor note. For any exact realization of this metric with $\operatorname{reach}\ge D/10$, the maximum absolute principal curvature is at most $10/D$. At an elliptic point Gauss's equation therefore requires $\min_i|\kappa_i|\ge K_gD/10$. The directed diameter chord for 3a5348 exceeds 3.66258. In a sufficiently small uniform neighborhood the diameter remains at least 3.66.

For each of the two material circles $v=1/40$, divide the body interval $[0,2\pi/3]$ and the time interval $[0,\pi/3]$ into $2^{22}$ equal pieces. Indices below start at zero. Direct interval evaluation of the complete six-jet physical tensors and the true radial reference gives the following strict outward bounds on the entire indicated boxes.

| Chart | Body index | Time index | $K_g$ | Actual $K_X$ | Actual $\min_i|\kappa_i|$ |
|---|---:|---:|---:|---:|---:|
| 5 | 858676 | 1198372 | $(.01195893510,.01196223299)$ | $(.00342318457,.00342785141)$ | $<.00309478291$ |
| 0 | 825650 | 898779 | $(.01194867113,.01195196868)$ | $(.00426987521,.00427431550)$ | $<.00399625781$ |
| 5 | 2443925 | 4194303 | $(.01195893510,.01196223299)$ | $(.03287302850,.03288173174)$ | $<.02425528244$ |
| 0 | 2113665 | 0 | $(.01194867113,.01195196868)$ | $(.02817136635,.02817925194)$ | $<.02271207065$ |

Both first-row and second-row principal-curvature upper bounds fall below the necessary exact thick target $K_g(3.66)/10>.00437$. The actual minimum changes continuously with the position two-jet at a regular point. Thus these strict gaps persist in a sufficiently small $C^2$ neighborhood of this specific field. The actual Gaussian curvatures at all four boxes also differ strictly from the prescribed curvatures. Both circles retain the already-proved definite second form throughout the motion. The conclusion concerns correction toward exact realization of the fixed metric. The actual reach of 3a5348 remains open.

The numerical price pass selects the boxes, and the subsequent outward evaluator covers them. The latter evaluates the meridional $K_g$ from the exact Fourier means of $E,G,E',G',G''$. The identity $G''=2\langle|X_{vu}|^2-X_{vv}\cdot X_{uu}\rangle_u$ follows by periodic integration by parts for the reference. The two curvatures of the true position are the eigenvalues of its second form in its own orthonormal tangent frame.

    S=topics/visible-flexible-closed-surface/scripts
    P="$W/R436/positions"
    python "$S/2026-12-02-2f975-fixed-c3-gauss-pricing.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/c3-3a-gauss-prices.json" --phase 15 --angles 127
    python "$S/2026-12-02-2f975-fixed-c3-gauss-ring-box.py" "$P/native.npz" "$P/metric.npz" "$W/r436-fit256/step-7.npz" "$W/c3-five256-contact.npz" "$W/c3-3a-gauss-prices.json" "$W/c3-3a-gauss-box.json" --arc 16384 --cells 4194304

The two sources hash to 84b1fee227b490a183197bd43247b79fc1529d8122341101c797afe8ee4466b9 and eafa38781fb6705a6c197ddedbd0395338d2f5f2c5389163aaf500454e6e1fd3. Their receipts hash to 9cabaf43fd782ff9087db34e9152ccb6c374e2742ff81f93cfc73b2854c8c83c and a9fe49ca3e3058feb10bc59ef2ac881f2f1021c6a1240c6c19df5993fa16cc6b.
