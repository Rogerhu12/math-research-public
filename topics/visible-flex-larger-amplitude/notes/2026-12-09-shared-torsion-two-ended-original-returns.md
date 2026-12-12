# Regular polar caps, actual shared torsion and two-ended world returns

[Full original manifest and recovery information](https://github.com/Rogerhu12/math-research-public/blob/8188a47eaff72423c471914330bc061b5e8487b5/topics/visible-flex-larger-amplitude/notes/2026-12-09-shared-torsion-two-ended-original-returns.md). Numerical tables here show selected diagnostics. The linked version gives every original row, including intermediate iterations and all tested states.

All reported geometry values are finite-grid diagnostics.

## Two exact polar caps and the common GC annulus

Two meridian seeds per side, each 20 steps. Each of three states has an analytic R1421 disk and an actual ruled inner frame. The loss used Gauss and both Codazzi equations. Independent world shooting used 128 by 97.
Native 48413930519/148696717162. Source 1718e1250019355bef0078689954caff49987114.

|seed or Q|side|attempt/accept|h|actual G|actual C|
|---|---|---|---|---|---|
|0|1|20/4|0|0.22073051|1.8368005|
|0|1|20/4|0.5|0.41394817|1.5358962|
|0|1|20/4|1|0.66470679|2.6173799|
|0|-1|20/5|0|0.60697368|2.4836669|
|0|-1|20/5|0.5|0.34027698|1.4399003|
|0|-1|20/5|1|0.2007176|1.954114|
|1|1|20/20|0|0.24692548|1.8368005|
|1|1|20/20|0.5|0.3876494|1.431673|
|1|1|20/20|1|0.80667461|1.9748921|
|1|-1|20/20|0|0.71475849|1.8953249|
|1|-1|20/20|0.5|0.33509029|1.4076157|
|1|-1|20/20|1|0.24696107|1.954114|

## First source recovery for contrast masses

Recovery stopped before scientific work because the expected source length counted characters. The corrected input is 3688 UTF-8 bytes.
Native 48414562043/148698960621. Source 79acb2095a8e62483b3081dc2c9ac007c9b45640.

## First source recovery for the changed torsion

Recovery stopped before scientific work because the expected source length counted characters. The corrected input is 7878 UTF-8 bytes.
Native 48414693809/148699424530. Source 704b4506cc62ef80314e227f939c8a4e0ca81a36.

## Ordinary interpolated positive disk check

The true-positive curvature prerequisite failed in the ordinary cubic finite representation on the first cap. This run returned no moment envelope. The later log-curvature representation has its own identity.
Native 48414924223/148700275760. Source 79acb2095a8e62483b3081dc2c9ac007c9b45640.

## Changed common torsion in the actual waist, signed shoulder and positive disks

Added a cos(2q)+b sin(4q) to the common torsion at all five material times. Each closed Frenet waist was solved again by both half-screw equations. Each candidate has one intrinsic shoulder for the whole family. The nine candidates each developed both sides at all five times; all three finalists developed six complete true caps. The best by actual hard curvature and cap Neumann/frame mismatch had a=-.045,b=0. Its six caps were reconstructed at 320 by 600, Qdisk160 and 128 radial divisions.
Native 48414934987/148700316346. Source 704b4506cc62ef80314e227f939c8a4e0ca81a36.

|Q|tau2|tau4|five-state north C maximum|five-state south C maximum|all 20 pairs +2|
|---|---|---|---|---|---|
|160|-0.025|-0.035|2.493108|3.1605053|20|
|160|-0.025|0|2.9406842|2.4123855|20|
|160|-0.025|0.035|3.6075137|1.987266|20|
|160|-0.045|-0.035|1.9839176|2.777414|20|
|160|-0.045|0|2.2148624|2.1386379|20|
|160|-0.045|0.035|2.5926716|1.9764646|20|
|160|-0.065|-0.035|2.0112529|2.6454323|20|
|160|-0.065|0|2.1193834|2.0715908|20|
|160|-0.065|0.035|2.5667609|1.988105|20|
|192|-0.065|0|2.1195571|2.1098875|20|
|192|-0.045|0|2.2234039|2.1704326|20|
|192|-0.065|0.035|2.5668589|1.9884344|20|
|320|-0.045|0|2.2233691|2.1925424|20|

|Q|tau2|tau4|side|h|Dir level|G|cap C|
|---|---|---|---|---|---|---|---|
|192|-0.065|0|1|0|1|0.21052895|2.2159474|
|192|-0.065|0|1|0.5|1|0.1012886|2.2457746|
|192|-0.065|0|1|1|1|0.18498431|2.6054411|
|192|-0.065|0|-1|0|1|0.18508389|2.6177781|
|192|-0.065|0|-1|0.5|1|0.093434837|2.2320302|
|192|-0.065|0|-1|1|1|0.22318393|4.8878162|
|192|-0.045|0|1|0|1|0.17182787|2.1984987|
|192|-0.045|0|1|0.5|1|0.099708145|2.2468309|
|192|-0.045|0|1|1|1|0.16051661|2.3605395|
|192|-0.045|0|-1|0|1|0.16316375|2.351075|
|192|-0.045|0|-1|0.5|1|0.091197833|2.2331253|
|192|-0.045|0|-1|1|1|0.17788323|2.4980061|
|192|-0.065|0.035|1|0|1|0.19423942|2.2062843|
|192|-0.065|0.035|1|0.5|1|0.1037099|2.2441597|
|192|-0.065|0.035|1|1|1|0.19548319|2.8185444|
|192|-0.065|0.035|-1|0|1|0.17653357|2.4678382|
|192|-0.065|0.035|-1|0.5|1|0.095213052|2.2324534|
|192|-0.065|0.035|-1|1|1|0.24340305|6.1584239|
|320|-0.045|0|1|0|1|0.056233577|2.272027|
|320|-0.045|0|1|0.5|1|0.036116738|2.3811502|
|320|-0.045|0|1|1|1|0.049723646|2.4828905|
|320|-0.045|0|-1|0|1|0.050235347|2.4719872|
|320|-0.045|0|-1|0.5|1|0.035057918|2.3669612|
|320|-0.045|0|-1|1|1|0.058273336|2.2598827|

## Shared curvature-contrast mass in the two actual polar disks

Positive log interpolation, two sides and two complete angular/radial/normal-height grids, 8001 and 20001 tested masses. For outward normals the two boundary fluxes equal the moments of each normal against the same measure mu=-det(S1-S0)dA. Its density relative to Gauss mass is at most C^2/K+K/C^2-2. Both signs of the rearranged height moment must admit the very same total mass. Every sampled pair admitted a nonempty interval. The cubic predecessor and this positive finite representation are distinct.
Native 48415526958/148702422824. Source cabc69847a984f155c373287b8b2eeb219d91837.

|Q|side|h0,h1|best slack|
|---|---|---|---|
|128|1|0,0.5|2.4603747|
|128|1|0,1|1.4908328|
|128|1|0.5,1|1.5033625|
|128|-1|0,0.5|1.628555|
|128|-1|0,1|1.6085283|
|128|-1|0.5,1|2.5536534|
|256|1|0,0.5|2.063863|
|256|1|0,1|1.0718512|
|256|1|0.5,1|1.084381|
|256|-1|0,0.5|1.2125135|
|256|-1|0,1|1.1924868|
|256|-1|0.5,1|2.16083|

## Actual world shooting on the north

Direct Cartesian angular derivative matched against the moving tangent, with actual cap-frame rows and geometry penalties. At each trial time, the reference cap was fitted using the entire ring and a single world rigid motion. Both fixed budgets completed, followed by independent 160 by 101 world audits.
Native 48415383391/148701943031. Source 31c2c5efd7bcb1285fdf8551a76a4837e756c162.

|seed or Q|side|attempt/accept|h|actual G|actual C|
|---|---|---|---|---|---|
|28|1|16/16|0|0.2090374|3.6263622|
|28|1|16/16|0.5|0.24033532|3.545619|
|28|1|16/16|1|0.3220243|3.8224432|
|36|1|20/20|0|0.12172288|3.5487645|
|36|1|20/20|0.5|0.14827281|3.6017729|
|36|1|20/20|1|0.29973665|3.678355|

## Actual world shooting on the south

The same two original budgets were run on the southern ruled edge. The explicit cap has a complete isotropic pole in every state. The meridian length and entire shoulder radius are common to the three states on this hemisphere.
Native 48415383391/148701943445. Source 31c2c5efd7bcb1285fdf8551a76a4837e756c162.

|seed or Q|side|attempt/accept|h|actual G|actual C|
|---|---|---|---|---|---|
|28|-1|16/16|0|0.28204653|3.8217144|
|28|-1|16/16|0.5|0.21816357|3.5124898|
|28|-1|16/16|1|0.24939963|3.5805507|
|36|-1|20/20|0|0.26789951|3.6986263|
|36|-1|20/20|0.5|0.13635447|3.5648959|
|36|-1|20/20|1|0.11001259|3.5340737|

## General lapse and noncircular cut on the north

The starting edge is the complete signed prefix of the newly selected common torsion with coefficient -.045. Both an angular lapse and a genuine variable material cutoff in the same exact full-cap metric are free. The arc, target slope and orthogonal frame on this cutoff are computed from its true Cartesian parametrization. The seed includes a full 576-angle, 720-step hard integration. Budgets 18 and 24 were independently checked at 192 by 121.
Native 48416279339/148705130773. Source edee74108087efe2604fb88add7bf8c412051d77.

|seed or Q|side|attempt/accept|h|actual G|actual C|
|---|---|---|---|---|---|
|32|1|18/16|0|1.0164542|8.6990713|
|32|1|18/16|0.5|0.17214426|3.6077793|
|32|1|18/16|1|2.4452513|29.615058|
|48|1|24/18|0|0.76451853|6.3357125|
|48|1|24/18|0.5|0.23442606|3.5439083|
|48|1|24/18|1|1.7449408|12.318944|

## General lapse and noncircular cut on the south

The same new geometry was regenerated on the south. The tested representation does not give a common closed embedding. In particular neither inward frame alignment nor an individual complete regular polar disk suffices.
Native 48416279339/148705131584. Source edee74108087efe2604fb88add7bf8c412051d77.

|seed or Q|side|attempt/accept|h|actual G|actual C|
|---|---|---|---|---|---|
|32|-1|18/18|0|0.4917527|4.9019286|
|32|-1|18/18|0.5|0.36023384|3.2674741|
|32|-1|18/18|1|0.86152833|12.57053|
|48|-1|24/17|0|0.40584052|4.2860715|
|48|-1|24/17|0.5|0.2498679|3.5345323|
|48|-1|24/17|1|0.30170503|8.8024016|

## Image change on any actual closed completion of the selected new belt

The exact common torsion is t(q)=.24 sin^3(2q)-.045 cos(2q). On the actual normalized ruling F=Gamma+sB, K=-t^2/(1+s^2 t^2)^2. At s=0 and q=0,pi/2 one has t prime zero and t double prime equal to -4t. Both points are isolated in the level K=-(9/200)^2 because the Hessian has diagonal entries 4t^4 and 8t^2 and zero mixed entry. Their signed mean curvatures differ by 2b(h), b(h)=.405-.865h. Indeed H=kappa_h/2 on the directrix, the two sine controls vanish at both labels and the common term and cos(4q) cancel. On any fixed compact C2 initial surface the isolated points of this level form a countable set. Under any Euclidean congruence the absolute mean curvatures must both occur in this countable set of values. Their signed difference therefore belongs to a countable set. Since b is injective, at most countably many times can have an image congruent to the initial image. This applies to an actual continuous closed completion retaining the exact belt; its existence has not been established. A strictly positive material margin at an endpoint would persist on a one-sided interval containing times outside the countable exceptional set. The argument uses the actual new torsion and does not transfer an image claim from another closed surface.
