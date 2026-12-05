# Controlling both physical center joints reduces the outer curvature at the first two times, while three later outer height maps still fold

**Numerical result.** Five complete center surfaces were measured between the fixed wide shoulder through ring 23 and disks with $S=1.10$, cut $.83$, $H=1.30$, and $h$ increasing from $.69$ to $1$. The reference diameter and the thickness test use the first body and $r=.2997$. The input surface is the family with [the proved whole-disk center height](R939-the-lowest-point-of-every-contracted-widening-disk-is-on-a-material-mirror-but-the-first-two-center-bridges-fold-at-their-physical-joints.md).

Each saved center has a fifth-degree radial and angular spline, with a quintic change between this spline and each true donor. The lower and upper transition widths are $.058$ and $.082$. The calculation recovered the previous three center nets as positional references and enlarged the evaluated part of the same native shoulder. At the upper boundary it parameterized the actual outward normal by $(\sqrt{1-m^2}\cos\phi,\sqrt{1-m^2}\sin\phi,m)$. Writing $v$ for the spherical spindle latitude and $d=\sqrt{1-h^2\sin^2v}$ gives $h\sin v=\sqrt{1-m^2}\cos\phi$. The actual center height reduces to one scalar equation
$$
 Z=H-Sh+m(Sh\cos v/d-r).
$$
For $Z>H-Sh$ the second factor is positive. It increases with $m$ since $\cos v/d$ increases as $|\sin v|$ decreases. Thus the selected northern root is unique. Each evaluation also checked it against both original spatial coordinates.

If $h_c$ is the actual center support, the derivative of the height of its parallel at signed distance $d$ is $1-d q_z$ with $q=h_{c,z}/\sqrt{1+h_{c,z}^2}$. The trial imposed the one-sided condition $h_{c,zz}\le(1+h_{c,z}^2)^{3/2}/(2r)$ on both physical joints. A supporting line to the convex right side gave an affine sufficient constraint at a collocation point. The complete expression for $h_{c,zz}$ included both derivatives of the graft weight. The remaining pure spline region used an upper bound on radial second differences and positive horizontal curvature-radius controls. The table reports an independent height/angle check at 89 angles. Its radial stations were the union of 49 full-height and 31 lower and 31 upper splice stations.

| Time | Largest $q_z$ on the independent layout | Smallest $1-2r q_z$ | Largest absolute outer principal curvature there |
|---:|---:|---:|---:|
| 0 | 1.845427 | −.106149 | 3.856786 |
| .25 | 1.768209 | −.059864 | 3.758002 |
| .5 | 11.024349 | −5.607995 | 6094.70 |
| .75 | 17.280062 | −9.357669 | 1705.57 |
| 1 | 19.103250 | −10.450488 | 4352.08 |

The outer target curvature bound is $1/r=3.33667\ldots$. The first two shapes attained working-layout $q_z<1.665$ and retained strictly positive outer height derivative at distance $r$ on the independent check. Their independent curvature peaks exceed the target. The final three shapes already have negative outer height derivatives at distance $r$ on the independent check. These are concrete failures of the five fitted nets.

The genuine quarter-time physical-bearing material surface on the $29\times37$ grid gave peak $3.317794$, diameter witness $2.801398$, measured origin radius $1.405585$, and no positive penetration at the tested $r$-ball points in either order. Its two sets of hard material traces agreed through order two to $6.66\cdot10^{-9}$. The independent angle-height sample above exhibits the missed curvature peak. Inverting the physical height for the initial material surface and the second quarter-time layout stopped at residuals $4.69\cdot10^{-10}$ and $3.27\cdot10^{-10}$. The full five-time common metric error was therefore unavailable.

[Official run 47498128991, job 145605790904](https://github.com/Rogerhu12/math-research-public/actions/runs/47498128991/job/145605790904) took 506.40 seconds of scientific work. Artifact 15924060919 stores all five center nets, all five independent physical outer grids and the quarter-time labelled six-jet field. Its SHA-256 is <code>a234117c80beec45ac46ca0fd5719cbb1d831e83761f9a635963373861f4ea3d</code>. The reported cutoff choices and misses precede a common-metric refinement; all-time reach and isometry remain open.
