# A complete rolled waist with four material normal graphs

Let Y denote the actual six-chart family with descriptor `97221e3cd3330fdb8de7fa09685c25fe20b920a938e512962bbc268f723b1bcf`, obtained from the R419 shoulder and the two R424 bands by the analytic normal-mark modification. Keep the original R395 metric and phase interval. Over the entire material torus and all phases,
\[
\epsilon(Y)<.005079963,\qquad D<3.699087171,\qquad
\inf_h\operatorname{reach}(Y_h)\ge .37,\qquad \delta_{\rm mat}>.20647034674346,\qquad \delta_E>0.
\]
The ratios exceed .10002467 and .05581656 respectively. The change is confined to the two developed annuli and their respective returns on the curved inner wall. The R424 lower outer point remains in the unchanged region and retains its lower bound .00463449. This gives a different closed position with a continuously certified bending of the marked neighborhoods. The global upper bounds for the two positions overlap.

The full identity ties together the original archive `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`, the two-band archive `9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64`, its literal coefficients `93a22f7f141d9c1fcb7696cab2dc2bae150d9bdcdaeccb07a290525c56974d45`, the two source digests, and three exact reflection slopes (1/5,1/2,2). The registration and six Cartesian jets are available as `3f95_strong_waist_rolled_normal_parent.py::Outer(shoulder,band).six(j,t,u,h,mark=True)`.

## Marked developed annuli and their degree

On each polar material annulus 1≤r≤1.02 the bare developed sheet is an exact isometry of the plane. Write the new sheet as X+bN, with b the original stationary material mark. The original target there is the planar metric plus db⊗db. The resulting signed tensor discrepancy is −2bII+b²III. The rational calculations in the companion normal-marker note give a relative bound of 2.8e−8, a bound of 2.597821611 on both absolute curvatures, and a change exceeding .0193 in the distance between two distinguished Hölder points. The latter use different Hessian regularity exponents, which an ambient Euclidean isometry preserves.

To check the degree and the global normal tube, the material inverse consumer evaluates the physical direction through every possible spherical preimage. It brackets the lift of the inverted angle over three circular copies, using the analytic degree-one inverse. The candidates are taken from every interval whose directed image can overlap the target interval. The smallest and largest eligible labels include any intermediate bins. The true ruled-sheet Jacobian has a positive lower bound on the entire range. The series for arctan of the ruling slope is taken through degree 15 with an absolute remainder .12¹⁷/17. All returned derivatives include the change of the cylindrical basis.

For a bare annular tangent of unit material speed the normal-displacement derivative has operator norm at most |b|K+|db|<.000117=e. The angle between the old and new normals satisfies sin(angle)≤e/(1−e), by the least singular value bound and projection onto the actual new tangent space. By continuous choice of the normal the norm of the normal change is bounded by 2e/(1−e). The bare cross product divided by r gives the unit bare normal exactly.

Over 19 radial intervals and 192 full-circle angular cells, with 3072 directed cells for the spherical preimage, inserting these normal and position errors gives W·n>1.1873265, offset comparison <.000829, cylindrical radius >.9998450 and squared norm <2.480772. The vertical normal component in the reflected upper frame is >.9954640. The complete straight-line homotopy to the actual upper and lower R424 positions has horizontal radial component >.9993505 and signed vertical height >1.1866256. The angular-cell bounds include arbitrary time translations of the bare sheet, with the four material marks at their original material angles. The annular receipt is `9acbd031ee08f559fcdc15e48843c03180013c8801a0c3439b0a1a1b2b1b887a`.

## Both inner-wall returns

For v increasing from the rim of the inner curved wall towards its equator put x=v√(2−v²). The original radius is 1−3x/4+x⁶/5. When v≥.1 this convex function of x is below .9 at both extreme x values, so the reflected correction vanishes. On the remaining interval each of the three terms is composed with 1+k(1−r). The zero extension past 1.02 and the two-jet match at radius 1 follow from the exact moment identities for the reflection weights in the companion note. Both physical band corrections enter the appropriate sides independently.

Each of five radial and angular subdivisions bounded both returns. Columns list the full angular count, radial rows submitted, actual angular cells tested and radial rows with unpaid angular intervals.

| Angles | Rows | Cells | Remaining rows |
|---:|---:|---:|---:|
|384|97|37248|97|
|768|194|148676|194|
|1536|388|317028|40|
|3072|80|89820|46|
|6144|92|124108|0|

Subdivision preserves exact width 1/10 and each child list authenticates its parent. The final receipt `91da8fe3119cd18afc6a5767115e986fc442fc4a7392cc3b61fce4af6358cd08` gives smallest signed Sylvester margin >3.5708047e−6 for curvature 100/37, normal support >1.14267, offset <.001534, cylindrical radius >.8938529, and squared norm <2.497672. Along the homotopy to the two actual preceding returns, cylindrical radius exceeds .8938529 and squared distance from the toroidal core exceeds 1.3796115. The greatest accepted relative spectral upper on these two returns is .005079962178788971.

The remaining points belong to the unchanged R424 arcs. The radius, support and normal-offset inequalities, with the degree-one map to the original toroidal direction space, now apply on every piece, across both seams. The signed curvature inequalities also apply on every closed piece. The compact local diffeomorphism and degree argument of R421 identifies every offset with one sheet for distances up to .37 by taking limits from below. The unchanged six equatorial points give the stated material lower bound against all of E(3). The distinct marked chord lengths exclude congruence of the two endpoint images.

## Reproduction and meshes

For return levels 0 through 4 use `3f95_strong_waist_rolled_normal_return_cover.py SHOULDER BAND OUT` with angular counts in the table, spherical grids 6144,12288,12288,24576,24576 and 32768,32768,32768,32768,65536 arclength cells. The first radial mesh uses 96 equal intervals on [0,.1] in addition to the true native breakpoint. Give every following run the preceding JSON as `--prior`. Run `3f95_strong_waist_rolled_normal_annulus_cover.py SHOULDER BAND` with default arguments. The normal parent driver accepts `--meshes DIRECTORY`.

| Phase | Bytes | Actual ASCII STL SHA-256 |
|---|---:|---|
|0|3906843|`16d03eb148cc0c7edf8d35db00b44d10f4b5c749d7e1a226f25f34b823e45341`|
|π/6|3904089|`937534fafa085aae626cfeffce0daa7cd534be1dfdfb63197cb9597466daec30`|
|π/3|3906520|`80594dc8204f5fe15fc7984e00914c831c6c84ec6bcd63f3d48bf7b799a4491a`|

Each printed decimal mesh has 6360 vertices, 19080 edges, 12720 triangles, positive face transversality and one oriented regular ray preimage under the R422 integer embedding check.
