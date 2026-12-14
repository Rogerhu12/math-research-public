# Common angular speed and the time fitting of entire closed spheres

**Numerical experiments.** The target is the metric of the actual central time. Use [the common-speed normalization](../results/R940-exact-common-angular-speed-by-a-C2-retraction-on-the-entire-sphere-movie.md) in a direct tangent chart with cosine polynomials in the polar variable and Chebyshev polynomials in signed time. The reported gap is the difference of the two opposed half-chords on the initial waist. The time-reflected last pose interchanges them, so this is a marked lower test. Amplitude divides this sampled gap by twice the largest sampled radius of the initial pose. No sampling result here certifies reach or continuous-domain error.

## Three fixed mirrors

[First script](../scripts/r940_common_angular_speed_and_a_whole_movie_of_spheres_with_the_middle_pose_metric.py), [run 49217794373](https://github.com/Rogerhu12/math-research-public/actions/runs/49217794373), job 151412176424. The fourth argument selects the [prescribed waist](../results/R940-complete-position-density-through-both-poles-at-a-prescribed-moving-waist-with-607-separation.md) at the last target $3.039$ when set to one with eight harmonics. In that case the equatorial transverse speed is still free. The first and third tests vary the waist and its speed. All three use the same angular line element at all times in the exact ansatz. The angular primitive on each sampled grid uses trigonometric interpolation. The finer grid uses 52 polar points and 14 nonnegative time values.

| Parameters | Amplitude | Peak curvature | ppm | Final pose ppm | SHA-256 of final state |
|---|---:|---:|---:|---:|---|
| 9 6 2 0 24 .9 .45 | 0.304705 | 1.039457 | 42723.37 | 23159.84 | b45088f2d916b15e98962a29d108277eb4c3fbf62b8cd422d6bdc2033ec03c43 |
| 9 8 2 1 24 .9 .45 | 0.303545 | 1.094149 | 60632.47 | 60632.47 | e1096ccb4ca897772e3c32133730db2c68f9767d377ac92355de15f0cb1bce00 |
| 9 6 2 0 24 1.3 .47 | 0.304697 | 1.030245 | 43394.40 | 21611.67 | 61c1714ebec37605e1a2894723bd1617a1c39c628dc8809a27f2804965d123ed |

The largest spectral errors on the finer grids for both free waists occur in the interior time interval. All three experiments fail both curvature and spectral tests.

## The static vertical test

The separate [vertical chord script](../scripts/r940_the_reflected_vertical_chord_at_a_free_latitude_from_a_two_three_resonance.py) had no visible run from its first push, so the job above also ran parameters $1,12,9,36,1$. At target $3.025$ with a fifth-turn chord, it reached gap $3.00005$, amplitude $.29755$, peak $1.26736$ and $392307$ ppm, with the sampled reflected rolling constraint violated by $.12629$. Its final state SHA-256 was b42ffcd6b87926707dce2374f93fc2a91eecfefbf454226df090535beb68b96c. This uses the limiting block shape of the [two-three theorem](../results/R940-an-exact-thick-two-three-resonance-and-a-mixed-vertical-chord-at-one-fifth-of-a-turn.md) as initialization. The large deformation solve changes the profile.

## Half turn and exchange between opposite times

Now retain the horizontal mirror and the half turn, with exchange of the horizontal axes between $a$ and $-a$. Neither vertical mirror is imposed on all times. For tangent longitude correction $\eta$ and inclination $\beta$ allow cosine as well as sine coefficients of order $2j$. They have time parity $(-1)^{j+1}$ and $(-1)^j$, respectively. A constant longitude correction can be odd in time. To close the vertical component use
$$
  \beta_{\rm new}=\beta-\arg\int W\exp(i\beta)\,dq
$$
with the first and second meridian derivatives of that scalar adjustment. The input is restricted to the chart where the integral does not vanish. The shared speed is symmetric under $q\mapsto\pi/2-q$ but can contain $\sin((4j+2)q)$. The starting third parameter of the polar seed correction introduces a second angular mode of the opposite phase at central time.
