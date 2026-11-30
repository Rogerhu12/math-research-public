# A complete gentler first shoulder at the prescribed five-harmonic core

The prescribed threefold support coefficients are `[7/48,-2/105,1/320,-1/2574,1/40320]`. The center curve has radius of curvature in `[3/10,283/90]`, and its support difference is `6007/20160`. For this same core the earlier compact shoulder had meridional normal curvature about `−6.0869` by physical arclength `s=.003`. The new first shoulder extends from `s=0` through `s=1/5`, with the original flat acceleration law at `eta=1/20`, terminal radial speed `19/100` and initial radius one. Its terminal radius is exactly `1+19/1000`. This defines a different metric over this shoulder.

On the metric `ds²+r(s)²du²`, the code starts the complete periodic material-arclength data `k(0,u)=1/rho(phi(u)), q(0,u)=0`. It computes `p=(−r''/r+q²)/k`, then evolves `k_s=(q_u+r'(p−k))/r` and `q_s=(p_u−2r'q)/r`. The meridional normal curvature alone can miss a large off-diagonal term. At every full radial time step and every material angle the reported largest absolute principal curvature is `|p+k|/2+hypot((p−k)/2,q)`. The sign of `k` is also checked at every RK substage. The material period is `2π/3`.

| angles | physical step | largest sampled absolute principal curvature | final largest sampled curvature | max difference of two terminal Cauchy fields at common angles |
|---:|---:|---:|---:|---:|
| 128 | .0002 | 3.33333333334 | 3.266357951 | — |
| 256 | .0001 | 3.33333333334 | 3.265780489 | .004578815 |
| 512 | .00005 | 3.33333333334 | 3.265748632 | .000341312 |
| 1024 | .000025 | 3.33333333334 | 3.265746684 | .000022156 |

The finest sampled minimum `k` is `.31802120141342755`. At the shoulder end its minimum is `.4200778142053497` and `max |q|=.7155015583421016`. The curvature maximum occurs at the central cut. These are measured on the whole first physical acceleration for the prescribed endpoint member. The remaining shoulder, design shooting, continuation in the common metric, embedded closure, holding region and global reach require separate evidence.

From the topic directory run `node scripts/resume_605683e0/g_branch/reach10_m3_soft_first.mjs NEW_OUTPUT.json`. The independently reproducible JSON has SHA-256 `45edec9091632b33e4824433d1581d554cade129644f6cf15147fa52316c3b94` in the numerical executor used here. The output contains scalar rows only.
