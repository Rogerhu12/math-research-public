# The first registered return of the short-mirror obstruction and the joint radius search

**Classification.** Official source data meet all the strict windows in the [short-mirror projection theorem](R938-a-single-early-curvature-switch-in-the-fixed-quintic-clock-excludes-the-returned-short-mirror-arc.md). This excludes the previous length-$.885$ Hermite quintic for a mirror-preserving thick completion of those windows at the registered placement. The input is the recorded finite negative-shoulder/spindle interface. Transfer to the exact negative-shoulder position requires containment of its true endpoint in the open windows. The first joint search also isolated an unnecessarily restrictive coefficient bound at the *initial* mirror. It produced no replacement reference.

[Official run 47231393643, job 144699114571](https://github.com/Rogerhu12/math-research-public/actions/runs/47231393643/job/144699114571) completed successfully at commit `823a71772a26800287702043817fb7dff2c04941`. It consumed the existing 32,768-angle shoulder and 256-angle ruled receiver. The original six primitive-bridge LPs, negative shoulder evolutions and positive-spindle developments ran zero times.

## Registered data and exact gate

The shared initial radius data were $(p_0,v_0,a_0)=(.8190605938780902,.03804426692997904,.1733132216646039)$; the upper rim has $p_1=.55,\ v_1=-.7999999999968818$, with both pole heights $\pm1.218$. On both mirrors at both ends, the normalized dot of $X_u\times X_s$ with the chosen axis normal was $1$ to the reported rounding. The signed curvature data are

| Mirror | Left meridian | Left parallel | Right meridian | Right parallel |
|---|---:|---:|---:|---:|
| Long | .0623992737018 | −3.39106251546 | $1.35\times10^{-54}$ | −.948234631521 |
| Short | 1.09121449077 | −.193912381979 | $3.80\times10^{-34}$ | −1.43444223283 |

The short-axis headings were $.3644722346856087$ and $-.9715745586535139$. The displacement was $(.17946872692054966,.6773722708509669)$. Applied directly to the stored dyadic tangents and positions, the rational test verified both principal-angle intervals, the signed displacement window, the radius sign switch and the diameter implication for $B=4.55$. In the projection inequality the available upper bound and compulsory lower bound were respectively
\[
1472226718187415009/22517998136852480000
\quad\hbox{and}\quad 8181/113750 .
\]
The latter is larger. This certifies the indicated incompatibility even though the quintic passes a separate absolute intrinsic curvature test.

## Where the new search stopped

Each of the twelve signed-carrier designs stopped at its linear constraint screen with HiGHS status 8. Consequently the number of nonlinear axis fits, independent axis displacement integrations, exact reference selections and complete spatial fits was zero. For the first long mirror the imposed row was $a_0\le3.975(.48)b_0$, with $b_0=.062399273701771736$. Its right side is below $.120$ and the fixed left side exceeds $.173$. Using the physical $p_0$ puts the right side above $.20$. This row alone explains infeasibility for every tested carrier. It supplies no obstruction to varying the radius and two axis turns together. The local-radius replacement derives one lower bound for each spline support from the two fixed-end jets and then tests $Bp(s)b_i(s)\pm a(s)c_{1-i}(s)$ on the actual corrected polynomial over every radial span.

The outer elapsed time was $1\,315\,725\,489$ ns, including $676\,374\,227$ ns inside the scientific entry point. Summary `5457` bytes, SHA-256 `3b15a73b73e52685113afd7af918c3e4e31e78cc7632de938d01fe25c960a901`. [Official artifact 15785148825](https://github.com/Rogerhu12/math-research-public/actions/runs/47231393643/artifacts/15785148825) was 2365 bytes, ZIP SHA-256 `cb447782463d466696731a6fce0e4263f8c08bacf60404dfada787faed6ea717`.
