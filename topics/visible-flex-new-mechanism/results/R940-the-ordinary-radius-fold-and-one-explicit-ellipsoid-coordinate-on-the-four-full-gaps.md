# A true radial fold and a working ellipsoid coordinate on every affine gap

**Proved.** Take the [five 31.2 ppm embeddings](./R940-five-whole-thick-spheres-sharing-the-middle-metric-at-31-2-ppm.md) at $0,9,18,27,36$ and interpolate adjacent **positions** affinely. For this particular continuous motion through all five, use $T=\operatorname{diag}(1,1,1/32)$. At the five nodes we have
$$
               N\cdot TX>.003,\qquad N\cdot TX>.009|TX| ,
$$
and throughout every intervening affine interval
$$
               N\cdot TX>.002,\qquad N\cdot TX>.006|TX| .
$$
Here $N$ is the outward unit normal. In particular the whole motion is embedded and the [ellipsoid inverse](./R940-an-ellipsoidal-level-replaces-the-failed-star-coordinate-on-all-the-real-cylindrical-disk-families.md) applies. In contrast, at one specific material point of the initial surface $X\cdot N<-.00993$. The ordinary spherical projection cannot be made positively transverse even by moving its center. These new affine gaps are used for transversality and embedding only. They have no claim to the node reach and metric estimates.

## Inputs

Use [the interval computation](https://github.com/Rogerhu12/math-research-public/blob/8a777f15f59139f17f36fe50514aa539f82b7b9b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8a777f15f59139f17f36fe50514aa539f82b7b9b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48945408945, archive 16604811012 SHA-256 693512b7a90d18a520df7ff4b2b460e8fb5625bd9f337a3ea57220e0f502b4cb. Input annulus/pivot-1.npz SHA-256 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a comes from [the five-position computation](https://github.com/Rogerhu12/math-research-public/blob/2ac58327bc0dd54c89395d16cd9f9274f0bb8e60/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2ac58327bc0dd54c89395d16cd9f9274f0bb8e60/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48933405177. Read the exact binary64 coefficients, exponential scale $\sigma$, knots and radial conventions as in the cited five-position proof. The new output disks.json has SHA-256 823d16ff6d5e59e893cb36118ef4b262aad02953cc13847df89c4eb6bc9f4915. Its limit field is inherited from the node test and plays no role here. The two angular endpoints of a panel and every time and radial parameter are included in the enclosures.

## Interval argument

It suffices by the quarter action to use nodes 0, 9 and 18 and the two adjacent gaps. The symmetry operations commute with $T$. On a radial cell take the **unscaled** position $x$, radial derivative $u$ divided by the nominal length and azimuthal derivative $v$ divided by $C(1-\text{radial parameter})$. At the last span the divided value is evaluated by exact removal of the polar zero in Bernstein form. The circumferential order is $v$ before $u$ for the positive normal. Use the same Taylor order 17 on 640 equal angular panels per quadrant, the same half-turn primitive enclosures and the same quintic Bernstein control hulls as in the node computation. On a segment from $(x,u,v)$ to $(y,i,j)$ the unnormalized normal has quadratic Bernstein coefficients
$$
      A=v\times u,\qquad B=(v\times i+j\times u)/2,\qquad C'=j\times i .
$$
Set $P=Tx$, $Q=Ty$. The scalar dot product has cubic coefficients
$$
    A\cdot P,\quad (A\cdot Q+2B\cdot P)/3,\quad
         (C'\cdot P+2B\cdot Q)/3,\quad C'\cdot Q .
$$
If their interval hull has positive lower bound $d$, take $U$ an upper bound for $|A|^2,|B|^2,|C'|^2$ and $V$ for $|P|^2,|Q|^2$. Convexity gives valid upper bounds on the entire segment. Thus $d^2>U(r/\sigma)^2$ and $d^2>UVc^2$ prove the two claims with physical thresholds $r,c$. Positivity also forces immersion, including the divided pole limit. For a single node both ends coincide. The script implements the comparisons with ball intervals and, if needed, bisects a physical chord before retesting its pieces.

The computation resolves all 42 spans and 640 panels in 33,657 accepted joint cells, at most two radial bisections and no further angular split, with no remaining cell. Use the global projection along the trajectories of $TX$ to get the embedding on every interval. The exact $C^2$ polar and waist jet constraints are linear for position interpolation, and the sign just proved chooses the outward normal continuously.

## Failure of unweighted transversality

At the **midpoint** of angular panel 513 and radial span 20, both zero-based, on node zero, the original support lies in
$$
   [-0.00993542516039576905927936958338908862 +/- 3.35e-39] .
$$
Here the radial parameter is $.18055$, halfway between $.175$ and $.1861$. This is evaluated by the angular model at local argument zero and the binomially weighted Bernstein average at the radial midpoint, with the unit normalization and the scale applied. By central symmetry the opposite point has opposite normal and the same support. Subtracting any fixed center leaves the average of those two supports unchanged. This proves the fold obstruction for the ordinary positive-support chart on this real input. It does not obstruct the new chart or deformations of the images.