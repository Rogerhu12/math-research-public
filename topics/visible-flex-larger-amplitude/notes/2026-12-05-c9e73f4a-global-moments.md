# Actual 2396 Gauss moments, signed shape derivative, and two-mode change

Use the full archived state `2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f` (run47467668839, job145508392626, artifact15910807668, ZIP1224aebc7c500bf89ccc515ab16fbf524764901399ade03a40b4820f44b0fa35, source ab2a38c65f30418cacf0005dc19d44710857fbaf). The otherwise unchanged target is `58e84798d9deebccd08a8730ee0c3e7e1c1ef11b10f4c0dfc09f98e5519ec686`.

| Local filename | Bytes | SHA-256 |
|---|---:|---|
| `cartesian_capacity.py` | 4632 | `1e044175106928998a2481dca417d18b2b5c9f7fc2b855fca1bdc84ebc62bd9f` |
| `native_moments.py` | 2008 | `16bb94c3c6200d58a5145d7628b74859f3c2b5b080d227ccea2eb9b9dc294a0b` |
| `native_adjoint.py` | 6636 | `8406f17673d38c7900233adb1d052d13f1dd83f55606a8ed7c19ccf2a1a18feb` |
| `target_span.py` | 3335 | `153d8288bb8b1f9206fd1db44bb7c6c1301e69bc4cfaf5cd4b69a5a09ae4b2ed` |
| `cstar_replay.py` | 823 | `5a237fa6c0a56ee2adb5b88296c4bb59cfe58e9a622d49f3d8ba2487a8d7392d` |
| `native2396.log` | 3709 | `ae8a93d3807a20f3b3b036fb8bb2709b9caae5f9bc14610c3ddc038189e79eb0` |
| `native2396-high.log` | 1419 | `b16f12a14b01cda6d39eac86187d52082ee7fb0b48298844693b1ffc49a08a0c` |
| `target-2396.log` | 677 | `5f728ce905d6be990d44ff27fe974f3c6dbb9a76923e33a9b3c48e35d56a8dbc` |
| `native-adjoint2.log` | 3532 | `49ffb708c3ff54fa87299b91507d159098ab183e76d91a242385bb0f5623b0cc` |
| `native-adjoint4.log` | 2746 | `8b40e7ba14f7f3282d31c9353a4685544260464d474138fd00671501e1cfc33d` |
| `cstar-actual.log` | 880 | `324129804c0b5d2a94810a8b26ab3424425e1806f5de09ebbaa056e37994117a` |

Each call below uses the same ordered seven arguments, denoted `"${objects[@]}"` for a bash array. These are the true original source `step3.json` SHA256 2286d5e9dfd3081c49b362f468b9321b6dede173c3cad763441ed7627ec2fc9d, original graph `shape4.json` SHA256 2228f6f49b0cd472b9d6dd6f30416b88d619de726d5a3694a0df3b78708da11b, native polynomial `collar.json` SHA256 10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f, `wide-final.json` SHA256 2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f, that last SHA string, material-coordinate `mixed-guide.json` SHA256 79edbbb4a39de7a1e30e97d2848c128320d2c204fd62a207ee672eefd12bb532, harmonic `guide.json` SHA256 72206cc453efa3319af6d50e36f9c0928f3ea53037768d6f85e72cf5ac680d3d. The five complete sources are published in `computations/c9e73f4a_global/`. Add that directory and the parent `computations/` directory to PYTHONPATH. The source filenames in the table are the actual import names. The full harmonic forms live on the true closed circumference of the annulus. The three marker disks are outside this annulus.

```sh
python native_moments.py "${objects[@]}" --levels 1 2 4
python native_moments.py "${objects[@]}" --levels 8
python target_span.py "${objects[@]}"
python native_adjoint.py "${objects[@]}" --scale 2 --fd
python native_adjoint.py "${objects[@]}" --scale 4
python cstar_replay.py "${objects[@]}"
```

The sample grids of the first and second commands were [[[206, 32], [270, 64], [397, 128]], [[652, 256]]]. The last command uses the same quarter-domain quadrature and all six physical jets, separately re-solving both material potentials for the changed world. The listed output for this command was originally produced by a filename-specific launcher executing exactly the same two calls in the same order. That launcher is `replay2396.py`, 671B SHA256 7397411f06754969614d26c884ed19f25f2277f8f066f07ac55d2f326795928f. The CLI form above is portable.

The changed physical world is
```
X_C = X_2396 + e_x max(0,1-(4*t-2)^2)^3 [a*cos(6*u)+b*cos(8*u)]
a = binary64(.0004372087049776007)
b = binary64(-.00048509070063597603)
```
Then apply the original physical reflection into the other hemisphere. Of the 16 tested columns only indices 10 and 11, starting from zero, enter this candidate. The support is exactly [.25,.75]. All physical boundary data, the frozen nominal 58e target, and its time interval are preserved. In the original input the numerical finest $M_6=-.00341884598433162$ and $M_8=.00662106820012488$. In this single changed input the corresponding finest values are $-.0000012969894835966438$ and $-.000006024852871668793$; $M_4=-.0012177810191096553$ persists. All these moment estimates and both Galerkin modulus trials use Gaussian quadrature and carry no directed remainder. On this target the five *necessary upper bounds* at tolerance $10^{-6}$ are rigorous rational consequences of the already-proved neighboring positive-tolerance estimate. `target_span.py` gives exact rational upper ceilings at $10^{-10}$ for orders 1,2,4,6,8 as 238488,505740,1575510,3358461,5854592. The target input radius is the exact saved binary number $1934324288002161/2251799813685248$; it is not asserted equal to an independent exact perimeter integral. Original sign conventions agree with the computational source.

The independent sibling whole physical survey from `moment-shoulder-test.jsonl` SHA256 6f68f9be3cf5a68bf00406795a66db9405b118c078d3a6f6c2b4cd148469cb4a found $\kappa D=10.04238974875112$ sampled, with (fixed, fully accompanying, half-accompanying chart) Gram .00944968123/.00658574255/.00645860716. The complete directed point certificate, proof and exact parameter recipe are published in [R1319](../results/R1319-the-two-mode-moment-corrected-candidate-fails-thickness.md). Its complete output has SHA256 5018da1955880c03a76702f10142a1f8994ef5b0aa2cbb81409b5c2425f3ba3a. It gives $D>2.5685$, $|\kappa|>3.9086$, hence $D|\kappa|>10.0392391$ for exactly this perturbation. This proves that this particular C-star fails the reach target. Its moment improvement remains usable as a signed joint optimization direction.

The original numerical study used two independent trial energies $E_v,E_a$; the continuum variational identities give $2\pi/E_v\le T\le E_a/(2\pi)$ for exact integrals of admissible trials. Actual $E_v=1.8324168323490508$, $E_a=21.54513878896446$, against nominal target $T_*=3.429430723560159$. Their numerical gap or the truncation of a signed moment alone excludes no candidate in the family.

## Publication and the meaning of these returns

The main agent has read all five full sources and all six listed actual local outputs. The SHA table identifies those actual bytes; raw numerical reports and generated arrays are not stored as source files or placed in unreferenced Git objects for archival. The public [reproduction workflow](../../../.github/workflows/visible-larger-c9e73f4a-global-moments.yml) authenticates every original member, recomputes the exact C-star packet and directed point proof, and preserves the six numerical reports in an Actions artifact. This is the first complete public source/output preservation of this new study. The public run has not yet returned and no future bytes or success are claimed. Its actual manifest will be recorded on return.

The source `target_span.py` uses exact Fraction polynomials, same-degree positive Bernstein coefficient ratios, four exact subdivisions per original cell, and exact rational outward ceilings. It binds the constants of the previously proved [neighboring R938 theorem](../../visible-flex-new-mechanism/results/R938-near-equality-of-a-material-metric-forces-small-signed-gauss-moments-on-the-true-capacity-cylinder.md), not a new theorem about approximate harmonics. That primary theorem was read in full at commit 806a8a2cfdcc9d9d761b727efc17637a2b38b030. The exact radius input is the saved dyadic stated above. No identity with the physical perimeter integral is assumed.

By contrast the physical energies and Gauss moments are floating quadrature estimates. The continuum variational energy inequality would require rigorously enclosed full integrals to yield a strict modulus exclusion. Likewise the finite moment values need rigorous harmonic and integration error bounds before comparison against the rational necessary limits can exclude the full physical input. No such exclusion is asserted here. The adjoint was compared with one seeded random direction in the 16-dimensional control space; the largest reported derivative difference is 8.452135147329898e−8. This does not mean that each of the 16 columns received a separate finite-difference test.

The two-mode shape is rejected by the independent curvature/diameter proof in R1319. Its improved moments alone cannot rescue its failed thickness. It remains only a signed direction for future joint physical optimization, where the new whole geometry and every selected common metric must be checked again.
