# Two explicit quintic extensions through both original polar disks

At the R607 material metric let F and R denote the forward and reverse negative P7 boundary heights of R633. There are two explicit extensions on the complete positive parts of the surface that realize all four of their physical turning traces. Their radial derivatives of orders one and two vanish at either true turning latitude. Each field, including its complete angular mean, vanishes with both radial derivatives at the original outer cut. The extension by zero across each polar disk is consequently smooth at the pole and twice continuously differentiable through the cut. These fields can be joined to negative waves with those same three turning jets. The strict first-derivative rank of the original P7 pair at an internal seam remains as proved in the companion note on the exact derivative jumps.

## Definition on the original material coordinates

Use physical increasing meridional time `tau`, physical angle `theta`, and the real orthonormal basis 1, sqrt(2)cos(3j theta) for j>0. The south side retains every mode 0 through 4144 and the north every mode 0 through 2096. Each side has 208 consecutive radial elements from its fixed material face to the original polar cut. Start with the earlier two P4 design arrays in their whole original angular ranges and the two extended P7 Cauchy data in `two-negative-material-loads.npz`, whose SHA256 is 9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276. Restore F,R order and scale the incident unit harmonic by its original stored P7 height at j=355. The program checks equality of the complete coefficient vectors at the two turning faces, including zero-padded high entries. The incident normalization in both directions is 0.0009389667222259627.

At any interior radial knot take the literal common P4 height. Select its one stored physical slope and one stored second derivative by averaging the one-sided jets in the code and rounding to binary64. The stored dyadic values define the new field exactly. At the turning face replace these two radial jets by zero, retaining the prescribed height. At the cut set all three jets to zero. The previous P4 cut heights had L2 norms below 8.333e-17 in all four cases. This only measures the old outer height that changed. The H1 cost of the entire replacement is stated below.

In an element of physical width h, let (v,d,a) be the selected left jets and (w,e,b) the right jets. The six Bernstein coefficients of the exact quintic are

    v, v+h*d/5, v+2*h*d/5+h*h*a/20,
    w-2*h*e/5+h*h*b/20, w-h*e/5, w.

The endpoint differences give the selected physical slopes and second derivatives exactly on either side. At the true turns use the constant-in-time angular polynomial with the prescribed height between the certified bracket and the fixed face. The full joining widths, including the bracket, are less than 3.296e-13 south and 3.501e-12 north. Angular derivatives through order two agree because the same entire height is used, and the mixed derivative vanishes on each face. Continuity through the two polar cuts follows from all three zero data, for every angle.

## Measured action and derivatives

In each table the columns are the original F and R directions. The action norm here is ordinary material H1 in physical time and normalized angle, including the constant turning pieces. All entries are outward bounds.

| Side | Full H1, F | Full H1, R | H1 change from normalized literal P4, F | H1 change from normalized literal P4, R |
| --- | ---: | ---: | ---: | ---: |
| South | .04717687 | .04317846 | .00373907 | .00324739 |
| North | .19413351 | .05412401 | .00788448 | .00216020 |

| Side and direction | Height | Angular slope | Angular second | Radial slope | Mixed second | Radial second |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| South F | .001831 | 1.947 | 2069 | 3.743 | 3984 | 179658 |
| South R | .019794 | 30.445 | 55654 | 30.594 | 49794 | 1468500 |
| North F | .068614 | 80.079 | 106185 | 50.361 | 66076 | 2417304 |
| North R | .001435 | 1.528 | 1627 | 1.602 | 1706 | 76876 |

For each Bernstein component Jensen's inequality gives the square integral from the sum of its control squares times h divided by the number of controls. Difference controls times 5/h give the radial derivative. For the change in H1 compare the common quintic representation against the degree-elevated P4 using its own two exact one-sided jets, with arithmetic errors included. For the pointwise bounds take the largest Bernstein control of the complete weighted cosine sum, using the corresponding sine sum for the angular slope. The second radial derivative uses second differences times 20/h². All stored input dyadics are interpreted as exact, and the extended arithmetic encloses the derived controls and differences. The table gives coordinate derivatives. Physical Hessian conversion additionally uses w and its logarithmic derivative at each latitude.

The old harmonic positive solutions enter R633 by their true Poisson actions. The H1 change column compares to four literal P4 fields. To use these explicit quintics in another reduced operator, the true coefficients, both original disks, and all parameter, gauge and phase actions of the new fields have to enter that operator. The value of the negative-side perturbation and its source will also enter the new comparison.

## Reproducible input and output

Source `notes/r508_physical_material_integral/r633_quintic_positive_extensions.py` at commit 85227a6cd4984bd42868f1ca61318dbb7093115a. The workflow `.github/workflows/exact-nearby-e68-r633-quintic-positive-extensions.yml` at aaa2cfadf8b9600abf4b1dd364fc5a095ff1a432 produced run 48324456364, job 148375639380, artifact 16296387161. The job actually pulled main at 2026-12-09T14:29:39.825438432Z, commit c9c5f08a78e35316868d206e980d29967e041514. The root and topic rule blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.

| Direction or member | SHA256 |
| --- | --- |
| Original south P4 arrays | fb078f80f8c2c195afdf0842a7de8d1510eeff63fd52795f17853c0bed13d5a2 |
| Original north P4 arrays | ba5cfc88cd9d307da96361cb9035f457f4eaebf9ca80e6162a52b4d9a2fccad8 |
| Complete output ZIP | 554f5b5d4de7a563782ff074e930294e705305cfaf3d03878a5790f3ac931004 |
| South quintic nodal jets NPZ | f40198b4f5834da4bddcfd2cc7aec9d858b7f6dee473b807e73272fbf31ecc3f |
| North quintic nodal jets NPZ | 9efd4044da5c9eed7b2271212efd43be0d0d24ac413a303ef31e7d637c2bd6b0 |
| South bound JSON | a311478c811df67ededa44ae504a9383c708376b533f0b116413e476ff6f06dd |
| North bound JSON | ff9aef59f3035f5c5e139411e51315297b56d66748ff39872f7013fc71b9896d |
