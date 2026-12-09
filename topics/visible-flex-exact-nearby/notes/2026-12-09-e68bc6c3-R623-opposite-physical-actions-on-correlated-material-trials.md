# Opposite physical directional tests after the two literal material response applications

At the R607 rotation lock let \(H_F,H_R\) be the two R623 wave heights, completed on each positive wing and original polar disk by the true Dirichlet solution. Write \(F_w=\sum w_iF_i\) for their associated physical domain load, \(C_w=\sum w_i C_i\) for the test row, and \(G[w]\) for their symmetric physical Galerkin energy. Use the original scaled metric \(16\dot\eta\), fixed curvature multiplier and both physical gauges. The following bounds concern the stored, unshifted normal and transpose trial applications \(X_w,Y_w\) with the actual physical border data restored. The numerators of the two columns are \(G[w]-C_wX_w\) and \(G[w]-Y_wF_w\), respectively. The denominator in both is \(w_1^2+w_2^2\). The independent original phase row can be applied afterwards as described below.

| Direction in the original forward/reverse basis | Normal | Transpose |
|---|---:|---:|
| \((33/64,1)\) | \((.00014896862747,.00025255088710)\) | \((.00014339601943,.00025812349513)\) |
| \((1,-5/8)\) | \((-.00251267510840,-.00042352125195)\) | \((-.00251828060070,-.00041791575963)\) |
| \((1/2,1)\) | \((.00014428868404,.00024844946481)\) | \((.00013875670348,.00025398144536)\) |
| \((1,-1)\) | \((-.00241151005985,-.00037922194612)\) | \((-.00241752391117,-.00037320809478)\) |

For example, the first normal numerator uses \(G[w]\in(.00032463645451,.00034568512163)\) and \(C_wX_w\in(.00002598874721,.00013606166607)\). For the second, \(G[w]\in(.00073073391619,.00077077077425)\) and \(C_wX_w\in(.00135973001524,.00422492273882)\). These signed load intervals include the true scalar volume on the original field, both complete conormal maps, the two scaled physical parameter data and the two gauge observations. The material \(H^1\) norms of the two respective unbordered normal ray fields are below \(4.495135923\) and \(122.135345752\), and their differences from the corresponding unbordered transpose ray fields are below \(5.562\,10^{-10}\) and \(8.844\,10^{-10}\). All 12 specified dyadic directions and both orientations are retained.

## Native flux contraction

On each material element first combine the two signed degree-six scalar fields, retaining both endpoint shapes and all five integrated Legendre shapes. Their exact value and derivative energies follow from Legendre orthogonality in physical time, with angular mass one on the constant and \(1/2\) on every nonconstant cosine. Apply the previously enclosed signed complete weak moments to that combined field before bounding uncertainty. For each actual turning trace use its signed reference load, its original conormal uncertainty and its closed latitude interval from R612. The domain gauges and transpose parameter tests are then restored with the independent four unit material responses. The code combines the fields with exact dyadic weights and allows the componentwise arithmetic error in constructing each linear combination and integrates that error with the physical \(H^1\) norm. [Original complete scalar rows and positive energies](2026-12-09-e68bc6c3-R623-original-probe-actions-and-two-measured-positive-energies.md)

There is an independent direct price on each native R623 meridian step of length \(h\). Put \(a_i=(h\int |\delta_i|^2)^{1/2}\) for the complete radial, mixed, angular and value coefficient differences \(i=D,S,G,V\), including the signed-cubic model error. With \(U,T,A,T_\theta,A_\theta\) the already certified step RMS upper bounds for high-wave height, radial derivative, angular derivative, mixed derivative and second angular derivative, the verified nonnegative native fees contain
\[
 d\ge a_D T+a_S A,\quad
 e\ge a_S A_\theta,\quad
 f\ge a_S T_\theta+a_G A_\theta+a_V U.
\]
They are obtained by rational subtraction of the identical stored product of length and reference residual from its directed sum. They are fees for the coefficient changes. The reference weak moment and its own integration radius have already been applied separately. Hence \(s=\min(d/A,e/A_\theta,f/T_\theta)\) bounds \(a_S\). The angular flux coefficient has total time \(L^1\) price at most
\[
  f A/A_\theta+s\max(0,T-A T_\theta/A_\theta).
\]
The radial and value prices are \(d,f\). Pair these three numbers with the true step supremum of the low radial derivative, angular derivative and value. Those suprema use the actual P6 midpoint and rowwise polynomial derivative bounds, intersected with the independent all-element bound. Across a material interface take the larger applicable supremum before charging the native step. Each retained radial/angle sum and the value term can independently take its sharper whole-element Cauchy bound. The value also has the separate whole-band Gauss-potential integral. The root-pad and cut charges are retained on their original domains. This calculation helps the directions whose individual low field coefficients have substantial signed cancellation.

## Remaining inverse term

The physical phase-feedback factor acting on these literal trial families has norm below \(1.481582\,10^{-5}\) by the preceding eight-field observation. Even charging it with its unfavorable sign to both trial readings leaves the first direction above \(.00012858019\) and the second below \(-.00040309993\). In passing to the true reduced matrix one still needs the actual material inverse applied to the residuals. In the original normal and transpose spaces the identity is
\[
 C_wB^{-1}F_w=C_wX_w+Y_w(F_w-BX_w)
       +(C_w-Y_wB) B^{-1}(F_w-BX_w).
\]
The full augmented version retains the original phase Schur row and its fixed-sign control convention. The sign of the determinant of a real nonsymmetric \(2\times2\) matrix additionally involves the square of half the off-diagonal difference. Its other finite optical and material ports remain coupled to this plane.

The [material contraction](r508_physical_material_integral/r623_correlated_material_tests.py) is 60ab1bf0aff703b3574e37bc6efa22a153a49085. The [native-step consumer](r508_physical_material_integral/r623_native_material_flux_tests.py) at 65e165fa0171ab4bea3dc1ac3ae8a78c04344242 checks the connected source partitions through all 3930 reference rows, each packet hash and the full time table of both true residual measurements. [Workflow and measured data](https://github.com/Rogerhu12/math-research-public/actions/runs/48236780204)

| Artifact | ID | ZIP SHA-256 |
|---|---:|---|
| South, 148074872990 | 16253380114 | 2c103744052cf5939cc413d2a6315623f0b7a7fc16abe8a0f7b4c718b54bef22 |
| North, 148074872479 | 16253420891 | 8f5090a0715076a812f7a7afef52a49f08ab8ebe52b43065acd6098f09a01ed1 |
| Combined, 148075328641 | 16252702213 | ceffa88afc88f9d97d180ea2d6f957bf1e8a2eb58d3aa50083ab3e3b037f93ab |

The final combined archive includes the three successful actual pull records and both unchanged README blob IDs. The earlier attempts also pulled at 05:32:31.393149423Z (south, 9582a642a1259bf4109c0a54324bef26c44c6ee7) and 05:32:35.256402515Z (north, f8dd8cc9f6d233ecd6493581eaa162f2d400d5ec). They stopped on an erroneous count of subpackets per directional archive. The successful checks verify the original connected physical partition, which can have several subpackets in the same downloaded archive.
