# Complete original linear-strain tests at the displaced balanced disk

Status: numerical tests complete. [R1562](../results/R1562-balanced-mean-curvature-on-a-signed-two-annulus-disk.md) treats a sufficiently small parameter neighborhood with exact integral matching. These three independent physical examples evaluate the strain at a displacement that is already present. A midpoint infinitesimal field need not remain in the kernel there.

[Original source](../scripts/r1562/balanced_first.py), 9369 bytes, Git d7be027992b72cb340b48a356c05e8e7567af691, SHA256 2179d0c890e91c563615820143cb3cb54a54e8eefb7344ee3588313abe90953c. Original workflow [.github/workflows/larger-6b811939-balanced-first-kernel.yml at its trigger](https://github.com/Rogerhu12/math-research-public/blob/23467c9a6fe2ae4a84b729b7f0d1d991f363fe5a/.github/workflows/larger-6b811939-balanced-first-kernel.yml), 14036 bytes, Git e1e438484fdf6014ce6bd6bfad8948a3f9234e38. Its literal program reproduces from Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. [Native run 48496981344](https://github.com/Rogerhu12/math-research-public/actions/runs/48496981344) completed the three fixed words on December 10. The cut radius was .40 and the positive bump used $\gamma=.11(1-.40)^2$. Each word found the first positive balance root in its original amplitude bracket. The independent higher radial quadrature checks are reported below.

The outer backing is fixed, the full inner core has unit vertical velocity, and the intermediate material circle moves freely. Corrections vanish to all orders at the inner and outer rims. One independent direction combines the two analytic midpoint infinitesimal fields. The Cartesian and vertical corrections use radial degrees 6,10,13,13, angular indices up to 2,4,6,6 in units of mode two, and envelope parameters .045,.045,.045,.016. Every calibration of both analytic fields on all three grids of the midpoint body returned zero for every measured linear strain. None of the three displaced physical words produced a verified nonrigid kernel. Each represented class and resolution is finite. A nonzero residual in it gives no theorem excluding a full function-space kernel.

| Word and native job | Original UTC rule read | Artifact | Output bytes and SHA256 |
|---|---|---|---|
| small / 148981572462 | 07:35:51Z / ac511a3a9e279ec6024a7306a5529ccc78ef65a9 | [16378175574](https://github.com/Rogerhu12/math-research-public/actions/runs/48496981344/artifacts/16378175574) | 21064 / 8caf1181957a1890c3ec4cb57dc702035d58d21f68a0ffbe6f0b357944f936b7 |
| middle / 148981572180 | 07:35:52Z / ac511a3a9e279ec6024a7306a5529ccc78ef65a9 | [16376944397](https://github.com/Rogerhu12/math-research-public/actions/runs/48496981344/artifacts/16376944397) | 20671 / 8d2e892e421ba92cb72f433306cbb388fdf5b2f4c2d7bfd5684507d9baa0cfa5 |
| broad / 148981572637 | 07:35:55Z / ac511a3a9e279ec6024a7306a5529ccc78ef65a9 | [16376859723](https://github.com/Rogerhu12/math-research-public/actions/runs/48496981344/artifacts/16376859723) | 20258 / 1af3e67282f2acbf90fa998aece5f57441a6f3ebe27a34926d5bddcfd695c9b9 |

All three actual partial clone/pull checks compared the same three README files against 399122ec09e684825d76d850988b2650ded6e9c2, with empty differences. Each native output carries the actual controls, brackets, calibration, original fitted vectors, rank and both held grids. The following original scalars give for every row the grid order, active column rank, training maximum and the three normalized errors on each independent material grid.

```
FIRST_AT_DISPLACED small 6 2 0.045 57 0.0744251528823394 [[0.17140044251835018, 0.012210978845895034, 0.013854718848204318], [0.17268756689508635, 0.01220939752906837, 0.01389775944850184]]
FIRST_AT_DISPLACED small 10 4 0.045 155 0.05771637761073324 [[0.05872392411240566, 0.012158417342220819, 0.013070141325030182], [0.05801201875173946, 0.011846840680239184, 0.013077510918607387]]
FIRST_AT_DISPLACED small 13 6 0.045 281 0.02816603308948307 [[0.04505270688663916, 0.010252806992440263, 0.011273402830736436], [0.03249719965117118, 0.010144660635162341, 0.011277649705643808]]
FIRST_AT_DISPLACED small 13 6 0.016 281 0.017660071794477955 [[0.09241680872412456, 0.007048602722506157, 0.009124807491144334], [0.087046494616028, 0.006959471329389595, 0.009127812347590743]]
PHYSICAL small 0.035 0.015625 0.021207283504007957 2.840757006823417e-14 0.000814543878395138 [[0.0, 0.0], [0.0, 0.0], [0.0, 0.0]] {'C': 6.4693099124717595, 'opposite': 0.39929888193018914, 'jac': 0.9998406863637352}
```

```
FIRST_AT_DISPLACED middle 6 2 0.045 57 0.6540451376154608 [[1.2150028040588698, 0.2238409975086178, 0.17684042045924123], [1.226437713618922, 0.22413824360539367, 0.17693059529400687]]
FIRST_AT_DISPLACED middle 10 4 0.045 155 0.29266897173377693 [[0.35846503019917253, 0.0975619315165022, 0.08036074001874087], [0.3321498642745433, 0.0802671701112215, 0.08045933923762129]]
FIRST_AT_DISPLACED middle 13 6 0.045 281 0.35423106353196854 [[0.5949337227883913, 0.06679670146902716, 0.07116792000765206], [0.44162965033573354, 0.06689238646649395, 0.07117470948911306]]
FIRST_AT_DISPLACED middle 13 6 0.016 281 0.1596788442800625 [[0.9656394736455902, 0.05166201164315321, 0.04595188120706544], [0.9259791209573232, 0.05158355605330136, 0.04593541741378794]]
PHYSICAL middle 0.12 0.1875 0.25553000031576323 4.756397828766315e-10 0.00972696385581175 [[0.0, 0.0], [0.0, 0.0], [0.0, 0.0]] {'C': 76.76599320502348, 'opposite': 54.720546728573495, 'jac': 0.9934453818222488}
```

```
FIRST_AT_DISPLACED broad 6 2 0.045 57 1.5449182516731779 [[3.214705117023151, 0.5890010455123234, 0.5229615985912044], [3.2193398360078365, 0.5879647156138893, 0.5229615985912044]]
FIRST_AT_DISPLACED broad 10 4 0.045 155 0.9923809976504021 [[2.6369161395188723, 0.26807352806750856, 0.3188264390821897], [2.4346347196480753, 0.26805218805247333, 0.3186397515998887]]
FIRST_AT_DISPLACED broad 13 6 0.045 281 1.1862762891229393 [[1.7066309749588386, 0.2232337745634233, 0.25914939207147886], [1.5186963618173515, 0.22277568495049666, 0.25908622771498796]]
FIRST_AT_DISPLACED broad 13 6 0.016 281 0.9632732799218218 [[6.11512992627538, 0.2636043934285123, 0.27409013186616893], [5.762221263181919, 0.2629753332965345, 0.27394506280300346]]
PHYSICAL broad 0.24 1.25 1.8877047149617474 -5.856956557109827e-07 0.05644464184577676 [[0.0, 0.0], [0.0, 0.0], [0.0, 0.0]] {'C': 391.8257380651522, 'opposite': 1070.7248394482078, 'jac': 0.9126050909633173}
```

In the smallest word, the sampled initial curvature exceeded 6.46 and the opposite component Gaussian curvature exceeded .399. The larger two words also missed the signed curvature and reach requirements. The returned pole displacements .00081454, .00972696 and .05644464 use their own amplitudes. None supplies a macroscopic isometric movie. The nonrigid separable flex of the quartic inner disk is a different boundary condition which these original jobs did not impose.
