# Sixteen actual two-group octic fits and eight strictly positive inherited initial strain floors

The [eight H112 two-leg motions](2026-12-01-r935-seven-new-physical-changes-in-each-of-eight-spherical-octic-fits.md) each supplied a physical time-zero position at the native end of leg zero. On the actual H112 inputs, all eight have a strictly positive directed lower bound for relative initial strain against their original marked metric. Hence a branch keeping *that* inherited physical endpoint fixed has an actual positive obstruction to reducing its all-time error below the listed floor. The lower bounds use traceable tangent directions at explicit material labels and the same binary frozen reference throughout each comparison.

| H112 branch | Retain protected middle velocity | Sampled initial error | Directed initial lower bound, rounded down |
|---:|---|---:|---:|
| 0 | yes | 0.67436 | 0.642085 |
| 0 | no | 0.58471 | 0.566909 |
| 1 | yes | 0.96177 | 0.954689 |
| 1 | no | 0.69348 | 0.691985 |
| 2 | yes | 0.43622 | 0.429941 |
| 2 | no | 2.9242 | 2.738304 |
| 3 | yes | 0.399 | 0.398481 |
| 3 | no | 3.3539 | 3.353325 |

H117 independently compared an exact-reference physical start and a movable physical start for all eight inputs. The independent normalized radial dictionaries retain all original coordinates while adding the newly selected material directions. The column headed **updates** counts successful coupled field steps after the initial-endpoint retraction search or exact reset. A zero there does not imply that no physical endpoint trial or change occurred. A zero directed lower estimate on a freely moved start, by itself, does not certify exact equality with the reference.

| Branch | Keep velocity | Physical start | Updates | Held Gram, curvature, ball | Dated Gram, curvature, ball | Directed material / $D$ | Initial strain lower | Image witness |
|---:|---|---|---:|---|---|---|---:|---|
| 0 | yes | free | 6 | 1.1602, 3.5438, -0.87612 | 1.1608, 3.6266, -0.88048 | 2218511373708/10801852058563 | 0.641436 | unresolved |
| 0 | yes | exact reference | 6 | 1.1618, 2.9702, -0.79761 | 1.1624, 2.9996, -0.79837 | 72285818377/603526321816 | 0.000000 | positive |
| 0 | no | free | 6 | 1.0017, 1.6637, -0.35597 | 1.0015, 1.6649, -0.36512 | 872250639670/3394728578063 | 0.565333 | positive |
| 0 | no | exact reference | 6 | 1.0024, 1.4795, -0.24022 | 1.0022, 1.4805, -0.24737 | 554373265169/3621157930896 | 0.000000 | positive |
| 1 | yes | free | 6 | 0.96463, 4.4435, -0.99063 | 0.96615, 4.6508, -0.98616 | 2080880728246/10768367241441 | 0.956314 | positive |
| 1 | yes | exact reference | 3 | 0.83977, 3.7405, -0.96451 | 0.84095, 3.9153, -0.96592 | 1489902925099/9052894827240 | 0.000000 | positive |
| 1 | no | free | 6 | 0.99937, 2.3217, -0.7243 | 0.99917, 2.3122, -0.71461 | 2494075686453/10015900781194 | 0.691390 | unresolved |
| 1 | no | exact reference | 6 | 0.99819, 2.0979, -0.63532 | 0.99794, 2.0893, -0.63213 | 97453960433/603526321816 | 0.000000 | positive |
| 2 | yes | free | 0 | 0.40426, 1.0218, -0.00094207 | 0.40617, 1.0287, 0.00068931 | 549258942549/9894773153938 | 0.000000 | unresolved |
| 2 | yes | exact reference | 6 | 0.40318, 0.94425, 0.00043172 | 0.40491, 0.95248, 0.00084167 | 550488382159/9052894827240 | 0.000000 | unresolved |
| 2 | no | free | 6 | 2.449, 2.2668, -0.63242 | 2.4498, 2.2981, -0.63815 | 1462895423705/7739593271088 | 2.293320 | unresolved |
| 2 | no | exact reference | 6 | 0.6251, 0.98744, 0.00017262 | 0.62685, 0.90767, 0.0004178 | 458374382767/9052894827240 | 0.000000 | unresolved |
| 3 | yes | free | 6 | 0.40014, 1.0084, -0.00038903 | 0.40053, 1.0195, 0.00068307 | 494227306054/9957696940089 | 0.142669 | positive |
| 3 | yes | exact reference | 6 | 0.40043, 0.92301, 0.00047356 | 0.40082, 0.93394, 0.00084599 | 1820715857/34291268285 | 0.000000 | positive |
| 3 | no | free | 6 | 2.7988, 1.7637, -0.33288 | 2.7994, 1.7683, -0.36309 | 2783835971819/14548833532845 | 2.798414 | unresolved |
| 3 | no | exact reference | 6 | 0.66152, 1.0264, -0.0020492 | 0.66345, 0.95243, 0.00039734 | 13540193404/377203951135 | 0.000000 | unresolved |

For the exact-reference starts the initial strain vanishes identically by construction. Their remaining held Gram errors exceed $0.4$ except as indicated by the more precise returned values in the table, and no strict material witness reaches $0.3D$. For free starts of branches 0 and 1 with an unprotected middle, the held material estimate exceeds $0.3D$, while their directed ratios remain below $0.3$. None of the sixteen new states passes the complete fixed-metric and amplitude requirements. The separate image-witness flag is true when the retained first bending or a directed endpoint image gap supplies the witness; a retained first bending need not distinguish the two endpoints specifically.

[Public run 46761557031](https://github.com/Rogerhu12/math-research-public/actions/runs/46761557031), head `93ff7e5026b79cf9e94b81cf1da19d3b47f2ee59`. Each job kept the original endpoint moves, full material and time coefficients, accepted steps, both signed endpoint bounds, directed initial witnesses, historical tag readings and finite-label temporal hulls. The H112 parents came from run 46752256062, separate official archives 15544181035 and 15544841084. Additional exclusive current costs are recorded per job below.

| Pair | Exact-start task | Job | Archive | Bytes | SHA-256 | Additional exclusive ns |
|---:|---:|---:|---:|---:|---|---:|
| 0 | 0 | 143051193735 | 15549155422 | 1029710 | `acbcf4665b2065e3d1187f048e1dcb25f50d7c6a81bd77970d953a1ec693b7d6` | 307320310413 |
| 0 | 1 | 143051193578 | 15547389935 | 1002321 | `fcfae8efc2f8b133bb31906d625f42e1b0740081686cdc30011105a00cc24d12` | 305156403880 |
| 1 | 0 | 143051193635 | 15549325795 | 943717 | `67b2adec8027d5c0e85b800cc7a0aa5dcc44f315ab388d1e0788957209f2568c` | 524092287233 |
| 1 | 1 | 143051193230 | 15548497734 | 926640 | `fd83630b346006d94af73ff0d72ca7d9551212dead25f9911b4a2a4486258b77` | 489579726032 |
