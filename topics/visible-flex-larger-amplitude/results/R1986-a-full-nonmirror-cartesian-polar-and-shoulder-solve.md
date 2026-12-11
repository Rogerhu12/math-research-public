# R1986. Removing the whole mirror restriction from the Cartesian two-chart problem

**Numerical failure for four finite inputs.** Use the full [R1942](R1942-cartesian-displacements-through-the-whole-disk-and-the-actual-shoulder.md) sphere chart with its original numerical reference metric. Previously the $x,z$ coordinates used cosines and the $y$ coordinate used sines. Give each coordinate both kinds of harmonics now. Keep the true central inversion condition, spatial two-jet joins and regularity at the polar centers. In the added part the $x,z$ coordinates use sines and $y$ uses cosines, including its own axisymmetric term. All three coordinates have the same independent radial space at each nonzero harmonic.

The gluing proof is unchanged for this enlarged space because both sine and cosine acquire the factor $(-1)^m$ under $q\mapsto q+\pi$. At the disk center the radial factor of frequency $m$ is still $y^m$ times a polynomial in $y^2$, now multiplying both real and imaginary parts of the angular mode. The coefficient projections still impose every required derivative match independently in each mode. Thus the enlarged fields remain globally $C^2$ at the level of the exact ansatz.

## Input that excites the missing modes

Let $J$ reflect in the world $xz$ plane, $\theta=\pi/4$, and $R_\theta$ be rotation around the vertical axis. Form
$$
 Y(x,q)=R_\theta P_0(x,q-\theta),\qquad
 W(x,q)=A\sqrt{t(1-t)}(Y(x,q)-JY(x,-q)).
$$
Use the corresponding polar chart on the disk. The second term uses an angular sign for each angular derivative, including the mixed derivative. Project these six jets of $W$ into the complementary space with weights $1,1,1,.001,.001,.001$, using 47 shoulder radii, 26 disk radii and 72 angles. Add that projected field to the actual already fitted R1942 field. This gives a nonzero input to the released directions even when an exactly mirror-invariant objective would have zero first variation in all of them. A material rotation of the initial field on its own need not preserve the reference metric.

A rigid-motion invariant test of the resulting mirror asymmetry is
$$
 d=\tfrac12|P(0,\pi/4)-P(0,5\pi/4)|
   -\tfrac12|P(0,3\pi/4)-P(0,7\pi/4)|.
$$
The two terms equal the two position norms in the centered gauge by the exact inversion. The original material mirror, in any ambient pose, implies $d=0$. A nonzero value therefore detects genuine loss of that mirror alignment.

## All sections

Run 48775643643, WORD=0, PART=waist, SECTION 0–3. Generate `python scripts/r1986/source.py > coupled.py` from [the edit](../scripts/r1986/source.py) to the R1942 source, using its dependencies. Use the final R1942 sections 0, 1, 2, 0 respectively, at 48 accepted updates. All use $D=22,M=18,k=7$, a 45 plus 22 radial fit grid with 84 full-circle angles, scale .00075 and the original physical half-distance penalty. Every new update was accepted. At $10^{-8}$ the scaled directional checks were below $1.36\cdot10^{-7}$. Validate the initial states on 93 plus 52 radii and 232 angles and final states on 155 plus 85 radii and 384 angles.

| Section | Time | $A$ | Updates | $d$ before | $d$ after | Shoulder Gram peak | Disk Gram peak | Absolute curvature peak |
|---|---|---|---|---|---|---|---|---|
| 0 | 1/2 | 1 | 70 | .663970 | .00017367 | .00148939 | .00053188 | 3.19894 |
| 1 | 1/8 | .7 | 65 | .304901 | .00050822 | .00415905 | .00164825 | 3.18403 |
| 2 | 1/24 | .4 | 60 | .104920 | −.00000054 | .00193024 | .00080555 | 3.15058 |
| 3 | 1/2 | .12 | 70 | .079677 | .00026811 | .00148266 | .00053050 | 3.12941 |

Both widely different half-time starts approach similar measured shoulder errors. In all four cases the large directional difference of the two oblique diameters has mostly disappeared, even though the complementary coefficients were free throughout. The test says nothing about all other choices of symmetry breaking. These are separated phase solves, with neither a demonstrated path nor a proof that a path has to respect the old mirror.

Uncommitted archives by section with SHA256

- 16518032073  9c4083c1937bc0739646a1e40edd40c4c1fb277dad7fdc03a2ff1fdb9ec6ad98
- 16518581729  2c14d7c2a0f6009a895467dbcc9bb20456a45aa42ba347a3458cf44e0daaae6a
- 16519420908  1b0fa7002a95471294a3e0557beb2bacb62f9dd10502b1b3e3e4eaab66e3c200
- 16519226464  b46cf94dd5e419bcde4369efb39728cde7fac927ea520a8e1f24ae280b1edafd
