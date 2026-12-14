# Increasing negative curvature across the whole waist before solving the cap

**Numerical evidence only.** The aim was to lift both the short-axis turn and the radial slope at the start of the cap. Run [the script](../scripts/r940_increasing_negative_curvature_across_the_whole_waist.js) in Node without arguments. It only prints scalars.

With the notation of the [turning-coordinate comparison](../results/R940-characteristic-turning-crosses-the-minimum-curvature-threshold-on-a-large-marked-stadium-and-both-sign-changes.md), use the material angle $\theta$ with parallel radius $P$, $K=-k^2$, and
$$
 \tau(\theta,y)=\int_0^\theta Pa\,d\theta,\quad
 Q(y)=\tau(\pi/2,y),\quad \eta=\tau/Q.
$$
The input waist is defined by its radius of curvature as a function of turn $\tau$ on the first quarter. The shallow part has reciprocal radius $.035(1+.6\min(1,(\tau/.139)^2))$. Blend to radius $1.005$ on $[.114,.164]$ using the cubic in the script. The half-width difference by the 500-point midpoint rule is $3.02026$.

The code uses $R=(1+m/k)/a$, $S=(1-m/k)/a$. At fixed material angle $\tau_y=m+q$ with $q(0,y)=0$ and $q_\tau=-(P'/P) k^2 R S$. Thus $Q'=q(Q,y)$ and the two characteristic rates in $\eta$ become $(q-\eta Q'\pm k)/Q$. In particular the evolution includes the effects of both feet even after they leave the shallow part. First-order upwinding with step $.5/N$ treats each slice as constant $k$, transporting $R,S$ with sources $(P'/P)S(1+k^2 R^2)$ and $(P'/P)R(1+k^2 S^2)$. Between slices the state $a,m$ is preserved. The new $k$ is $.996$ times the square root of the minimum of $1$ and all $a+m^2/(1+a)$. This uses the lower principal curvature constraint. The upper one is monitored separately, as part of the sampled absolute maximum.

At $y=1.59$, taking the state just before any transition to the positive side, the calculation gives the following. The notation is that of the [integrated height test](../results/R940-an-integrated-mirror-height-test-before-solving-the-positive-cap.md).

| angular subintervals | $X_l$ | $X_s$ | $Z_l$ | $Z_s$ | $\epsilon_l$ | $\epsilon_s$ | $P$ | $P'$ | $B$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 4.318 | 2.222 | 1.586 | 1.025 | .157 | 1.534 | 3.324 | .477 | .287 |
| 400 | 4.317 | 2.208 | 1.586 | 1.056 | .157 | 1.480 | 3.323 | .476 | .269 |
| 1600 | 4.316 | 2.199 | 1.586 | 1.073 | .154 | 1.452 | 3.320 | .469 | .262 |

The sampled absolute curvature was below $.996$. The feedback, angular grid and first-order radial integration are experimental. No tube, continuum enclosure, smooth transition or fixed-profile convergence is claimed. The large tilt by itself passes the older long-axis check. The new test excludes a whole box containing these outputs for any exact shoulder with the indicated one-sign mixed term, even with the positive profile free. Future adjustments must change the shoulder data enough to escape that box or relax the hypotheses on the angle sector.
