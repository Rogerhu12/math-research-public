# Keeping the first .13 of the negative-curvature belt

The [script](../scripts/r940_feed_the_whole_hyperbolic_belt_into_the_two_shared_time_controls_of_the_polar_cap.py) and [parameters](../computations/20261211-continuous-hyperbolic-entrance-at-the-outer-boundary-of-the-proven-belt.json) for run 48705931761 start with the same a0287ecbdafd527f058e9b8014a4cbf7064dd35e573c2285a501971dca29b91d free-field seed as the [affine cap solve](./R940-affine-time-physical-fields-and-two-spectral-hinges-on-the-whole-oval-cap.md), and move the attachment onto the actual propagated exit at distance .13. Use the [diagonal hyperbolic variables](../results/R940-an-analytic-moving-oval-with-fixed-perimeter-has-a-uniform-hyperbolic-belt-and-actual-reach-including-the-edges.md), evolving the spatial point and the entire oriented frame with them. Take periodic FFT differentiation on 2048 arclength sites and 256 fourth-order Runge-Kutta steps. Reconstruct all the mixed entrance jets there using the evolved frame and angle data. In particular the angular metric factor and its meridional derivative use $\cosh(.065)$ and $\sinh(.065)/2$ respectively. The cap starts with a nonplanar spatial curve. Include a nearest-opposite-center penalty against the actual propagated strip of normals, in both signs.

At all nine clocks the maximum of the four reported consistency defects of the propagated frame is below $4.68\cdot10^{-12}$. Halving both resolutions changes the exit position by less than $2.03\cdot10^{-12}$ componentwise on common sites, and the full mixed-data array by less than $2.19\cdot10^{-9}$. These differences are numerical checks only.

| stage | max spectral error on cap | scaled focal | sampled initial cap radius |
|---|---:|---:|---:|
|0|.067495|1.253074|1.476581|
|1|.049139|1.158184|1.477004|
|2|.047283|1.005070|1.481616|

Rounded up across the sampled sites, with radius restricted to the initial placement. The last minimum sampled cross-center distance against the belt is .5920000032 rounded down. The focal and radius failures persist on the disk. The last peak strain occurs at normalized cap coordinate .105 and angular coordinate .1328125 in the script. Thus even supplying an entire already controlled belt has not solved the common metric on its complement.

SHA-256 of `hyperbolic-j.npz` in order:

- 48a3ae22d77621b12f49aa381698d47b2aa031d0a4fbb05beefa188368f66732
- 514b53c061e764aa1d4a397336e19c683f78aa9d9e490cb24954cd96ee8e61ae
- a87e2018f92ed0d115a1a3c2e338f79ee73ab4a5bc6ee50d79c0dffe6a4eda39
