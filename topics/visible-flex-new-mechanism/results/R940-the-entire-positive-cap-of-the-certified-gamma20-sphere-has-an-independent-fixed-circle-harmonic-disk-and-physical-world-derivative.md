# A complete fixed-circle disk on the certified sphere

The starting position is the complete embedded Gamma20 sphere with $D_0\le10.045003$ and reach at least $1.01$. Its polar geodesic fan developed a fold on the canonical cap. A pair of scalar Dirichlet equations with circular boundary values gives an independent material map of the whole disk. The physical variations change the same cap in all three world coordinates while preserving the exact seam and regular planar pole.

The disk has a single pole node, complete periodic radial rings and exact physical first derivatives at triangle centroids. The stiffness is assembled from $A=\sqrt{\det G}\,G^{-1}$. Both right hand sides share a factorization, following the earlier complete-disk implementation in source `af19275c7d90492a6ce399a788f878830bda29d6`. For this physical model the prescribed rim is $(\cos u,\sin u)$ and $G$ is the actual tangent Gram. The material map is clamped near the rim by a fifth-degree transition to a radial coordinate having the two prescribed conformal collar derivatives. This clamp is included when differentiating the final map. A finite piecewise-affine map supplies the material seed. A continuous $C^2$ material map with a positive Jacobian still requires a separate realization.

For every world direction let $P$ denote the full physical differential in reference Cartesian coordinates. The responses obey

$$
dG=dP\,P^T+P\,dP^T,\qquad
dA=\sqrt{\det G}\,\bigl[\tfrac12\operatorname{tr}(G^{-1}dG)G^{-1}-G^{-1}dG G^{-1}\bigr].
$$

The harmonic variation has zero boundary values and satisfies the two Dirichlet equations with load $-\int \nabla\psi\,dA\,\nabla W$. Write $D$ for the full gradient of the clamped map in the convention that its rows correspond to reference directions. Then $B=D^{-1}GD^{-T}$ is the actual comparison-coordinate Gram. A radial conformal target $e^{h(|U|^2)}I$ gives the three-entry residual $\log B-h(|U|^2)I$. All world columns include the material derivative of both parts, including $2h' U\cdot dU$. The curvature, pole and collar conditions act on that same radial spline. The code tests the spectral peak, focal matrices, centred diameter and ordinary and opposite ball pairs after each physical trial. The original continuous tube certificate remains attached to its original world until a new world has been checked.

[Original closed sphere](R940-one-actual-negative-annulus-joins-the-exact-broader-product-waist-and-the-full-canonical-cap-with-all-position-two-jets.md) · [Intrinsic geodesic fan](R940-the-intrinsic-polar-geodesic-fan-and-its-transverse-jacobi-fields-test-the-whole-certified-gamma20-cap.md)

### Five accepted physical steps

The complete physical-to-Dirichlet-to-log-Gram response had directional finite-difference error $2.511\cdot10^{-8}$. Five accepted world and radial-target steps lowered the maximum absolute log eigenvalue from $0.513228$ to $0.473292$ on the $36\times64$ solve and from $0.529654$ to $0.489828$ on the $64\times112$ solve. The independently reconstructed $83\times144$ chart gave $0.504878$, with minimum triangle Jacobian $0.0340951$. The final sampled radial-target curvature range was $[-0.931286,0.905926]$. The denser physical focal ratio was $1.026176$ despite the working $80$-angle value $0.996776$. The centred diameter was $10.082596$ and the maximum sampled ball ratio was $0.973211$. The new world fails the independent focal gate. The actual coefficient table and third chart are saved for a repair at the missed feet.

Run 48322954829, job 148370211595, artifact 16294659475 (261,325 bytes, SHA-256 `97a3b61d5b3f65ea39130991250c7f2a7ce3a76b14e773849a1b81ddbfe6b8a5`). Source `e3a9811d52a143be20fa35965fa826dbdf7c07b1`, trigger `4909c642b74d6b272a57d2e4aa5c16583732327a`.

### Repair on the five-step world

The independently missed focal ratios were $1.026176$ at 144 angles and $1.029238$ at 256. Twenty-two physical normal second-jet controls and the original full Cartesian controls reduced them in one accepted full step to $0.989231$ and $0.989564$. Three subsequent world/target steps were accepted at fractions $1/16$, $1/32$ and $1/256$. The next direction was rejected. The independent $88\times160$ disk solve gave log peak $0.501885$, minimum chart determinant $0.0339925$ and Dirichlet energy $3.1516362$. On a separate 213-angle physical grid the focal ratio was $1.012874$, centred diameter $10.080681$ and largest sampled ball ratio $0.974113$. This saved world still violates the focusing requirement and has to be assessed at the actual worst physical points.

Run 48324299863, job 148375068673, artifact 16296047942 (177,994 bytes, SHA-256 `2ab3fa5339fed0673259932ec8a0ee47f01bb5fee265e375d5454329c6476452`). Source `76801e6caec1a38630284991dadac49288982112`, trigger `da61aec576dbd666aeddd97df2a0c58faa83daaf`.

### Directed focal tests on the actual displacement

The exact displacement has 67 real coefficients, including the 22 compact covariant-jet repairs. Its amplitude multiplies the same world position and both of its derivatives on the frozen canonical cap. At radius $101/100$, full amplitude has a strictly negative signed focal-matrix witness in material cells $(198,48)$ and $(198,79)$. A single such witness suffices to retire this amplitude at this working radius. At half amplitude all 83,200 nonplanar material cells pass both focal matrices in 707,498 interval visits and 395,349 terminal positive leaves. At quarter amplitude 385,304 visits give 234,252 positive leaves. Each smaller amplitude has zero undecided annular cells. The planar continuation, global pairs, diameter, harmonic chart and radial target are separate evaluations on each changed world.

Run `48327135523`. Source `ab980f88a73f6c6b96d5e7d98af9c9075f538fd7`, frozen input `cf8c2f453bb133f77ac49ceba12fc7e1567044c7`. Jobs grouped by angular partition and amplitude numerator over eight, with visits, positive leaves, undecided and strict-witness counters in the original receipts.

| Amplitude | Group 0 job | Group 1 job | Group 2 job | Group 3 job |
|---|---|---|---|---|
| 1 | 148385218866 | 148385219035 | 148385219158 | 148385218829 |
| 1/2 | 148385218911 | 148385219093 | 148385218837 | 148385219015 |
| 1/4 | 148385218375 | 148385218998 | 148385219029 | 148385219059 |

### Complete static sphere at half amplitude

The run `48329327864` uses the half-amplitude displacement of the exact same 67-coefficient parent. On the planar continuation beyond the nonplanar root partition, 4,732 terminal subcells certify immersion and both focal signs, all the way into a translated Cartesian pole. There are zero undecided cells. The 338,136 remaining angular/radial pairs of large blocks include every changed cap foot, with only the unchanged hard region and individual exactly planar patches discharged separately. The four partitions use 522,292 interval pair calls and retain zero pairs. The closed-surface double-normal criterion and Jordan separation give embedding and both signs of the tube. The centered world enclosure is $D_0<10.069431157$, so the actual reach bound $1.01$ strictly exceeds $D_0/10$. All these geometry bounds hold on the changed static sphere.

On the $89\times160$ independent material disk, the computed harmonic energy is 3.152515152, the clamped comparison Jacobian is at least .0344618335 on the triangles, and the global radial fit has relative log-spectral peak .51543155. The harmonic and target values use numerical quadrature and finite elements. The full physical boundary-value problem for a common rotational metric and the moving weak-seat family remain open.

| Artifact | Name | Bytes | SHA-256 |
|---|---|---:|---|
| 16299095063 | complete-half-world-pairs-2 | 417 | `b35f2090adebc3e65e4a82ff81f1c2a7c6c696f675ea8e51c8288f0f03228fc3` |
| 16298017634 | complete-half-world-pairs-1 | 416 | `ae62c5996f767afc64de8b1af6994a8b281121b54ca5071702abc0c7f4ef35bf` |
| 16297882946 | complete-half-world-pairs-0 | 417 | `7dca4ae6c8deae401c3628c220359b3238367e6a576750e902590629b9a03751` |
| 16297782627 | actual-half-amplitude-Gamma20-sphere-and-comparison | 10780940 | `75a8750ea30dff2e01cfd2007331d61c278ef6cd3fc7ab0ab4674f5e3423fcf8` |
| 16297517305 | complete-half-world-pairs-3 | 417 | `1a7f1479be0738b2213207101eb121b6eea13a3bad42ac4021677e53092ec449` |

### Seven Cartesian world steps and three complete boundary fluxes

Start on the certified half-amplitude sphere. For material Cartesian disk radius $t$, the 48 new world fields are the real and imaginary Cartesian monomials $t^m e^{imu}$, multiplied by $(1-t^2)^3 T_j(2t^2-1)$ and assigned to the mirror-compatible world component. These polynomials preserve the actual rim through two derivatives and allow the true polar two-jet to change. For each of the first three boundary harmonics the two Dirichlet fields and all boundary flux coefficients are recomputed, with the factorized interior solve differentiated against every world coefficient. The flux Jacobian's independent directional deviation is $1.75\times10^{-8}$.

Run `48330170898`, job `148396172638`, artifact `16298905942` (375275 bytes), SHA-256 `29cf80ca6406a6016fc1783bf4d180ffc974a178f71b873ac320d5fe671507fe`. All seven real position steps were accepted. At $71\times132$ the full radial log-spectral peak changed from .51760320 to .40658392, its RMS from .29332137 to .14120516, the first flux peak from .14419053 to .12298623 and the first harmonic energy from 3.15222259 to 3.14651943. On the independent $96\times180$ disk the final peak is .41367771 and the Jacobian minimum .08289115. The two higher flux peaks on this disk are .05726920 and .03437262. The independent 239-angle geometry records $1.01\max|\kappa|=1.004192324$ at $(s,u)=(1.695,1.10415809)$, centered diameter 10.08675338 and largest tested ball ratio .97471889. The seventh world fails its finite focal test at the working radius. Its true pole factor is below .954181. The starting sphere's proof remains attached to that starting sphere.

The earlier complete Killing-transport diagnostic is `3f484d92e521ee37b555fde4ec2b365adc822b08`. The continuation on the seventh world uses its specified boundary tangent, the current connection along both coordinate directions and the derivatives of the entire matrix propagation with respect to each world coefficient, including localized focal-repair jets. It also retains the independent harmonic disk and the full three-Gram target.

### Physical Killing-transport response on the seventh world

Run `48331458362/J148400807760`, 101.47 seconds, artifact `16300005519` (1,072,556 bytes), SHA-256 `7c746f55bf3b4f24471d4096a37723485fa089da47ed548e2abfd090ac1c84a5`. The seam tangent and its covariant angular derivative determine the initial two velocity components and the scalar spin. The world gives the Gaussian curvature from its actual two-jet. At every point of the material disk the computation compares radial transport from the seam followed by an angular edge to radial transport on the next ray. For an exact intrinsic circle action the two results agree, and at the regular center the transported velocity vanishes with angular spin $-1$ in the inward frame. The previous static forward diagnostic is `3f484d92`; the new finite-step kernel differentiates both matrix paths and the world pole condition in all physical coefficients. Its full derivative directional check has maximum discrepancy $9.59\times10^{-8}$.

The independent seventh-world working focal maximum 1.00419232 fell to .98803354 in one physical two-jet correction. Two further updates reduced the $101\times104$ angular closure peak 24.10877 to 13.93444, starting after that correction. A third proposal had no acceptable step. The independent $151\times156$ closure peak is 16.01736, its pole spin ranges from $-1.92047$ to $-.14179$, and its largest transported pole velocity is 2.99958. The actual $90\times168$ radial log peak is .408983 and its RMS .157631. On 283 angular sections the largest focal factor is .99916647, the centered diameter is 10.090690, and the largest tested ball factor is .97382262. These finite data require a new continuous physical test. The clock closure gaps are exact-symmetry diagnostics; a fixed-size $C^0$ metric-error threshold does not bound curvature derivatives.

### The changed polar patch and a native comparison with two radial functions

On the ten-update world, `48332730094` encloses the entire nonplanar regular pole patch through its Cartesian polynomial two-jet. The 802,336 accepted leaves leave zero undecided pole cells. The centered diameter of the complete static sphere is less than 10.098880034. The four remaining annular partitions reached their limits with 6,842,185 pending dyadic addresses in total; those addresses include unvisited coarse cells. No signed focal counterexample was obtained there. This certifies the physical diameter and the polar patch alone. The new derivative-net continuation retains every successful annular leaf.

A separate physical continuation starts from exactly that ten-update world. It uses independent clamped coefficients of $e^{a(t^2)}dt^2+t^2e^{b(t^2)}du^2$, with $a(0)=b(0)$, on a degree-one Cartesian disk. The inherited comparison is first transformed by an explicit regular radial diffeomorphism whose boundary derivatives reproduce the seam through second order. Thereafter 31 scalar metric coefficients, 32 material disk coefficients and 70 physical world coefficients can change. For $z=t^2$ the curvature used in the nonlinear acceptance test is
$$
K=-e^{-a}\big[3b'-a'+z\{(b'-a')b'+2b''\}\big].
$$
Seven material/target changes brought the held maximum absolute relative log spectrum from 3.097642 to .41324743. Seven subsequent genuine world/material/target changes reduced it to .22293869. The independent $121\times212$ test has peak .22250402 and RMS .10664496, with smallest sampled chart determinant .19861061. The independent 277-angle geometry bank gives focal .99884737, largest tested ball ratio .98358025 and centered diameter 10.08559934. Sampled target curvature is between $-.897231$ and $.767157$. The full generalized-eigenvalue sensitivity error was below $1.48\times10^{-8}$. These finite prices refer to the final changed world, whose full continuous geometry needs a new certificate. The same-world finite radial pullback at initialization can differ from the earlier harmonic chart, so the two initial log peaks use different material maps.

Run `48334128394/J148410321326`, 103.44 seconds, artifact `16299368369` (12,231 bytes), SHA-256 `b694fd90567db453130d69844cfbe04e2f44659be89581cf7ed6b3306516a0d9`. Source `4f0295140983789f4cfe3b508c91a8289474f3e9`, trigger `13ad3ccbab555b298775b56d8619cc4099678ad6`.
