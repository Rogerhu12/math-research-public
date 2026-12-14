# Independent public Actions verification of the two mixed-shell congruences

The public [run 49367897118](https://github.com/Rogerhu12/math-research-public/actions/runs/49367897118) completed all four jobs successfully. It used the [independent enumeration script](https://github.com/Rogerhu12/math-research-public/blob/bb7765eb365460323f3e4a9ccdc4e4accb96661d/topics/rank2-sha-infinitely-many-p/scripts/verify_r3778_mixed_shells.py) at commit `bb7765eb365460323f3e4a9ccdc4e4accb96661d`.

For each p in {11,17} and q in {19,37}, the script independently enumerated every Eisenstein pair at norms q^j p^2 for j=0,1,2, using 4N(x+yω)=(2x−y)^2+3y^2. It discarded the common p-imprimitive pairs, evaluated both zero-extended cubic masks separately, and kept the genuine old factor 2φ and Bol factor (−1)^((p+1)/2)/36. The independently counted ordered pairs agreed with 12p(p+1)σ₁(q^j). Only after forming all three shells did it test S01(j)+θ^(p+1)S10(j−1) and S10(j)+θ^(−p−1)S01(j−1) modulo p². Here θ=π/π̄, with π=5+2ω at q=19 and π=7+3ω at q=37. Coordinates [x,y] mean x+yω modulo p².

Every displayed error is [0,0]. The nonzero raw rows also check that the assertions were not obtained by replacing the original masks by zero. This finite verification concerns equation (2) of [R3778's proof](2026-12-14-all-old-powers-and-the-true-quadratic-reflection-annihilate-both-mixed-high-diagonal-classes.md); it does not prove the all-depth assertion, the global quadratic-twist argument, or finiteness of an entire usual Sha primary. No mathematical enumeration was executed in the local terminal.

## mixed-shells (17, 37)

[Original job log](https://github.com/Rogerhu12/math-research-public/actions/runs/49367897118/job/151932486535#step:3:1)

```jsonl
{"S01": [186, 85], "S10": [101, 204], "active_01": 3528, "active_10": 3528, "bol_sign": -1, "j": 0, "k": 2, "norm": 289, "p": 17, "primitive_pairs": 3672, "q": 37}
{"S01": [69, 136], "S10": [222, 153], "active_01": 128664, "active_10": 128664, "bol_sign": -1, "j": 1, "k": 2, "norm": 10693, "p": 17, "primitive_pairs": 139536, "q": 37}
{"S01": [186, 85], "S10": [101, 204], "active_01": 4762440, "active_10": 4762440, "bol_sign": -1, "j": 2, "k": 2, "norm": 395641, "p": 17, "primitive_pairs": 5166504, "q": 37}
{"error_01": [0, 0], "error_10": [0, 0], "j": 1, "k": 2, "p": 17, "q": 37, "theta_d": [171, 51], "theta_minus_d": [120, 238]}
{"error_01": [0, 0], "error_10": [0, 0], "j": 2, "k": 2, "p": 17, "q": 37, "theta_d": [171, 51], "theta_minus_d": [120, 238]}
```

## mixed-shells (11, 19)

[Original job log](https://github.com/Rogerhu12/math-research-public/actions/runs/49367897118/job/151932486861#step:3:1)

```jsonl
{"S01": [41, 88], "S10": [74, 33], "active_01": 1512, "active_10": 1512, "bol_sign": 1, "j": 0, "k": 2, "norm": 121, "p": 11, "primitive_pairs": 1584, "q": 19}
{"S01": [36, 66], "S10": [91, 55], "active_01": 27000, "active_10": 27000, "bol_sign": 1, "j": 1, "k": 2, "norm": 2299, "p": 11, "primitive_pairs": 31680, "q": 19}
{"S01": [41, 88], "S10": [74, 33], "active_01": 514728, "active_10": 514728, "bol_sign": 1, "j": 2, "k": 2, "norm": 43681, "p": 11, "primitive_pairs": 603504, "q": 19}
{"error_01": [0, 0], "error_10": [0, 0], "j": 1, "k": 2, "p": 11, "q": 19, "theta_d": [78, 33], "theta_minus_d": [45, 88]}
{"error_01": [0, 0], "error_10": [0, 0], "j": 2, "k": 2, "p": 11, "q": 19, "theta_d": [78, 33], "theta_minus_d": [45, 88]}
```

## mixed-shells (11, 37)

[Original job log](https://github.com/Rogerhu12/math-research-public/actions/runs/49367897118/job/151932486882#step:3:1)

```jsonl
{"S01": [91, 77], "S10": [14, 44], "active_01": 1440, "active_10": 1440, "bol_sign": 1, "j": 0, "k": 2, "norm": 121, "p": 11, "primitive_pairs": 1584, "q": 37}
{"S01": [74, 11], "S10": [63, 110], "active_01": 55584, "active_10": 55584, "bol_sign": 1, "j": 1, "k": 2, "norm": 4477, "p": 11, "primitive_pairs": 60192, "q": 37}
{"S01": [91, 77], "S10": [14, 44], "active_01": 2054304, "active_10": 2054304, "bol_sign": 1, "j": 2, "k": 2, "norm": 165649, "p": 11, "primitive_pairs": 2228688, "q": 37}
{"error_01": [0, 0], "error_10": [0, 0], "j": 1, "k": 2, "p": 11, "q": 37, "theta_d": [12, 22], "theta_minus_d": [111, 99]}
{"error_01": [0, 0], "error_10": [0, 0], "j": 2, "k": 2, "p": 11, "q": 37, "theta_d": [12, 22], "theta_minus_d": [111, 99]}
```

## mixed-shells (17, 19)

[Original job log](https://github.com/Rogerhu12/math-research-public/actions/runs/49367897118/job/151932487172#step:3:1)

```jsonl
{"S01": [119, 238], "S10": [170, 51], "active_01": 3240, "active_10": 3240, "bol_sign": -1, "j": 0, "k": 2, "norm": 289, "p": 17, "primitive_pairs": 3672, "q": 19}
{"S01": [119, 238], "S10": [170, 51], "active_01": 62856, "active_10": 62856, "bol_sign": -1, "j": 1, "k": 2, "norm": 5491, "p": 17, "primitive_pairs": 73440, "q": 19}
{"S01": [119, 238], "S10": [170, 51], "active_01": 1192968, "active_10": 1192968, "bol_sign": -1, "j": 2, "k": 2, "norm": 104329, "p": 17, "primitive_pairs": 1399032, "q": 19}
{"error_01": [0, 0], "error_10": [0, 0], "j": 1, "k": 2, "p": 17, "q": 19, "theta_d": [137, 272], "theta_minus_d": [154, 17]}
{"error_01": [0, 0], "error_10": [0, 0], "j": 2, "k": 2, "p": 17, "q": 19, "theta_d": [137, 272], "theta_minus_d": [154, 17]}
```

