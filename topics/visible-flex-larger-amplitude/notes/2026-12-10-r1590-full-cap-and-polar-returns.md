# Original finite polar and full-cap budgets

The scripts use the existing physical meridian and interval routines. From this topic directory set `PYTHONPATH=scripts/r1590:scripts/r1586` before running a script. Each original input and output digest is listed below.

## Joint cubic/fifth and fixed parameter audits

Run 48538626282, used [joint.py](../scripts/r1590/joint.py), and the original R1586 polar solvers. For the two different positive-radius pockets b and c from R1586, solve the cubic axial scale and then the fifth physical pocket strength on grids 86/156/268, polar cuts 3.8/4.7/5.5. Freeze exactly the finest pair (beta,k) on entirely separate grids 380/530, cuts 5.9/6.25. Eight real strokes from .002 to .6 per audit, 67 independent angles and all three Cartesian metric rows were included, using both an independently differentiated position spline and the algebraic jet. The zero vertical mode was integrated from its mirror waist. The full polar endpoint chart and global moving reach are not certified by this truncated computation.

The fine b design gives (1.6742438471996726,1.7173276910119206). The c design gives (2.317969291499127,1.6892956431289983). At their own construction grids both cubic/fifth values have magnitude below $3\times10^{-12}$. At the frozen 530 grid the actual returns (third,fifth,seventh) are $(3.170\times10^{-6},.002774,-269.60)$ for b and $(1.851\times10^{-6},.000539,-127.69)$ for c (rounded). On c the independent maximal Gram errors are $1.73\times10^{-8}$ at .01, $2.42\times10^{-6}$ at .025, .557 at .1, and $1.343\times10^8$ at .6 (rounded upwards). For b these are $2.11\times10^{-8},1.08\times10^{-5},4.00,1.072\times10^9$. Thus the fitted paired zeros and the separate meridian geometry do not pay macro strain. The registered waist differences and the actual seam mismatches are in each original JSON.

## Weak shape calculations and their physical boundary condition

All later calculations use the whole positive-width $u=.42,\eta=.006$ reference, not either pocket. Three independently specified scales are 1.65, the previously returned approximate cubic match 1.7358020980321047, and 1.80. The directed proof covers the full interval and uses the rigorously matched $J$ range. The weak functional tests the two linear Codazzi equations against the exact curvature/elliptic-sign convex hull of the true pointwise Gauss shape.

1. Run 48539561712, [weak.py](../scripts/r1590/weak.py). Nine cases, a circular control and two terminal resolutions on each scale. The original three L-BFGS iteration limits were 260, 500, 800; all completed. For the terminal reference the best recorded values of the normalized upper support at the matched scale were 1.07420 and 1.11315 on independent quadrature. Those incomplete optima do not exclude the required value 1.
2. Run 48540197802, [shape.py](../scripts/r1590/shape.py). Same nine geometries; the original conic amplitude scaled all waist curvature, including its mean. The three circular controls solved; six terminal solves reached the original CLARABEL guard. No terminal tensor or verdict was recovered by that matrix. The three successful physical circular controls had maximum sampled determinant discrepancies under .00117. Each saved tensor has its own hash below.
3. Run 48541003697, [periodic.py](../scripts/r1590/periodic.py). The changed physical path $\kappa_t=1+t(\kappa_*-1)$ keeps unit turning integral and half-turn anti-periodicity of the unit tangent. Hence each $0\le t\le1$ is a closed unit-speed convex curve. Each weak row was scaled by its norm. Two original meshes on each of the three scales returned their primary and adjoint solutions. The fine upper supports evaluated on independent 542-angle, 24-point meridian Gauss quadrature were .81635, .80129, .78865 in scale order. All six terminal $t=1$ values were outside their relaxed sampled amplitude. The nearer .80/.98 fractions of the full estimated admissible amplitude yielded sampled shape tensors; their determinant RMS defects exceed 1 and do not give actual surfaces.
4. Run 48542419336, [extract.py](../scripts/r1590/extract.py). Used the original matched conic.json from run 48541003697. The original 2/3/4/5/6 available harmonic counts and 3/5-digit coefficient quantizations were all retained when present. The smallest candidate meeting the uniform coarse margin was the base test at all six harmonics and three decimal places. The output test.json specifies the complete finite integral. Its coefficient arrays are embedded literally in the independent directed program. The physical frozen test uses chart knots at integer multiples of $10^{-7}$, including its exact zero tail.


5. The [directed program](../scripts/r1590/certify.py) uses the published positive-width R1586 transfer, the complete rational test, and all six successive scale blocks [(66+i)/40,(67+i)/40]. Native run 48547306439 completed. The earlier rule-change stop preceded every scientific calculation. The adaptive levels and final bounds are in [R1590](../results/R1590-the-terminal-hard-oval-cannot-bound-a-reference-metric-cap-with-tenth-reach.md).

## Native numerical outputs

In the following input order the entries give the native run, job and SHA-256 of its uncommitted numerical JSON. The three-scale computations use the input labels in the workflow. Tensor NPZ hashes, when present, are printed alongside their numerical JSON by the corresponding producer.

```text
48538626282 149124530658 d68275970de7a1076fe76bf9d50d12441a005a140def440f8ac0a70f21033e86
48538626282 149124531263 ec399a781275b94ca85c41ebeb8cf3b380f747c869eb00a75dfe9a29cd3b8e05
48539561712 149127795546 cf1545d1bd593fcf23dec511c344007bfd401d0785f72b711d07cda7a9962e37
48539561712 149127796124 d7144cf383b5fe605701a6d824663b63e00f9577f995e2d76922856e0712151c
48539561712 149127796339 07b3ee50b858022751e50e175f4d786167902e72cbcfaa07d534931727376377
48540197802 149130007215 b2b8e40d535521cf5d651ab89425d6ad633ae44cae67f0f936f6819f82893543
48540197802 149130007679 6ea0442f1564c50fee6fa3785741b3b389004e217bdf75aaa03ddcdc380601f7
48540197802 149130007706 1605bcb27f44fe2b29b863d77accf2349af18cd6380e368df3c6840b4a704176
48541003697 149132835940 c90b25104d5010af24c423a898cc1ae2a5af25a229e1c7cb61da8e91d6f4e94f
48541003697 149132836468 2de58a399c75b210139e4ec62ffd4fab0826b06b5991aa96d28a70d05b6918b5
48541003697 149132836522 c44ed30a8fc3714d955fed79d647849969d9ce04cb40c1d19b4383f84c3576b2
48542419336 149137672951 0b5dee48f0523339a830daa87709d641e0806d741a9039d29dfe71e9506d2b30
48547306439 scale-block-0 d2a3abc42bacd981c8effcddb4dcb9f3a97df547d323ea754d8b47b3d3d67d7f
48547306439 scale-block-1 42ababb7acedef5dfb1465e686a7f1f20bac04ad151c9f18fdb36719090224c9
48547306439 scale-block-2 9314856279720b7ad6cf3761839a4b6c940f7d695b850cea4136870142417e69
48547306439 scale-block-3 fc022b4a7ce75451efcb2e23e821d0828d9b1fb54e86f902131266ce4cfb62de
48547306439 scale-block-4 8d5296351a0a5d724e1942bdaf0e1938e272802ad8748031a3fd4fe273f5ad5a
48547306439 scale-block-5 c0379dc82e9535fe6a57189a1068da862a0450ddd2a5cfc32b95f8cbdd5c461c
```
