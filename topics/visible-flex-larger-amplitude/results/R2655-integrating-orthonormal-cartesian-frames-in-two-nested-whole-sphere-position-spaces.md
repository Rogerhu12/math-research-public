# R2655. Integrating orthonormal Cartesian frames in two nested whole-sphere position spaces

Keep the original R2151 physical initial map, both native charts, and its fixed initial metric. In a $g_0$-orthonormal material frame write the actual two-by-three tangent matrix $U$. Its nearest orthonormal two-frame is $P=(UU^T)^{-1/2}U$. The signed change is evaluated as $P-U=V\,\mathrm{diag}[-e_i/(\sqrt{1+e_i}(1+\sqrt{1+e_i}))]V^TU$, where $V\mathrm{diag}(e_i)V^T=UU^T-I$. At each step project this desired change in weighted least squares onto the actual three-component R2151 position dictionary. This projection preserves both global cap-shoulder joins, pole constraints and the waist reflection. The local orthonormal changes themselves are not integrated as if they were automatically gradients.

Use separately the original low and intermediate $C^2$ spaces, with 45/29/33 or 69/43/47 shoulder/disk/quarter-angle nodes. Realization uses repaired material transmission coefficients. Solve each of the three coordinate normal systems with column scaling and a $10^{-9}$ normalized diagonal. Keep the initial weighting (0.1 plus the squared normalized peak) throughout sixteen updates. After each group of four, fit an extra linear combination of these four integrable directions against the true signed metric. Select between that direction, its half and quarter and the unaccelerated step using training points. Independently rebuild the unchanged target and all true positions on the 117/75/83 shifted whole-sphere grid. Records at iterations 0,1,2,4,8,16 include nonlinear Gram spectra for both charts, maximum displacement, and material periods of the normalized two-frame.

| Original clock | Original peak (ppb) | Best recorded low-space peak | Best recorded intermediate-space peak | Original largest rectangle price, ppb | Original largest join-crossing price, ppb |
|---:|---:|---:|---:|---:|---:|
| 0.015225380246798 | 2.574425 | 2.574425 | 2.574425 | 0.733382 | 0.128596 |
| 0.5 | 0.842890 | 0.842890 | 0.842890 | 0.288682 | 0.089715 |
| 0.972 | 0.841797 | 0.841797 | 0.829585 | 0.249653 | 0.104997 |
| 0.9857955337261094 | 0.890041 | 0.890041 | 0.890041 | 0.305019 | 0.113726 |

The smaller uniform peak at .972 is measured on an actual full-sphere position. On the other three clocks retaining the original is best among these recorded steps. For the rectangle test integrate the *small signed polar correction* by the trapezoidal rule on both charts, restore the factor of physical radius in disk angular covectors, normalize by the original intrinsic perimeter, and test nine radial and seven angular index widths. The recorded rectangular circulations approximate a subset of the continuum prices in R2651. They supply neither rigorous lower bounds nor an upper bound on arbitrary loops. The positive measured prices motivate simultaneous optimization over physical rotations and integrable position fields. This four-clock test does not establish whole-time accuracy.

[Program and public run 48966411420](https://github.com/Rogerhu12/math-research-public/actions/runs/48966411420), commit `73d30636e1cf94dbc6e92d2cd3e7b1c89909e4b0`. Complete physical-control JSON SHA-256 by case 0–3:

- `ba1af4a0f2429e7022642784f34041bb78d1dd848ea5fb1d6bb0cafad9917499`
- `8a314ab7dff71d15f89c6d9f324d0fc4969d5558b06b08c8da87f9c08141dc85`
- `8159f56390ad982b87343e65b288f921929b892aaba6576d333f51ecb5a91319`
- `494425ba283898c80b6996920418f6405cc4533b5ea38a8daa470b5050fb49f0`
