# The complete finite lower rim passes contracted self support, and dense bracketing corrects two sampled nonmaximal stationary branches

[Run 47334206928, job 145045284520](https://github.com/Rogerhu12/math-research-public/actions/runs/47334206928/job/145045284520) made the first full ordered self-support read of the saved 16,384-angle native rim at radius .255 and examined 4,626 new support-normal sites. All 268,419,072 distinct ordered native pairs passed the finite contracted-support test. The coarse six-step Newton selector returned positive stationary second derivative at two new lower-circle sites; dense-seeded derivative bracketing returned negative second derivative at every new site and stationarity residual at most $3.50\,10^{-13}$.

These two erroneous coarse branches were inactive in the newly tested mixed supports. Both old and bracketed full height derivatives remained positive on this new set. The diagnostic therefore exposes a defect of the local selector, but does **not** identify the precise failing label from run 47332486072. The corrected selector is the next construction to use with fresh complete layouts; no old complete layout was replayed here.

## Full native finite self support

For every distinct saved pair $(i,j)$ the value
$$
 N_i\cdot[(X_j-.255N_j)-(X_i-.255N_i)]
$$
was read. Its maximum was $-2.9409999990903657\,10^{-9}$, at labels $(2,1)$. The first position and normal were
$$
 X_2=(1.11080929273268,.00022624256738,.24823649012859),
$$
$$
 N_2=(.99990587003143,.00076690995703,-.01369901185477).
$$
The second was the adjacent native label. The negative finite maximum supports this input's suitability for a continuous rolling-center construction. It is not an interval enclosure of the original smooth shoulder or of all labels between the saved points.

## Local support branches at entirely new normals

The new grid consisted of 18 specified Gauss-strip radial stations and 257 shifted longitudes, with a different set of labels from the failed world request. Each circle's coarse local maxima were selected from 1,024 samples. The corrected selector first located a maximum on 16,384 lower or 8,192 upper samples of the same quintic curve, then bracketed the positive-to-negative zero of $n\cdot C'(q)$ and used 45 bisections.

| Quantity | Lower curve, coarse Newton | Lower curve, dense bracket | Upper curve, dense bracket |
|---|---:|---:|---:|
| Sites with $n\cdot C''\ge0$ | 2 | 0 | 0 |
| Largest $|n\cdot C'|$ | .00018276449 | $3.496\,10^{-13}$ | $1.586\,10^{-13}$ |
| Smallest $-n\cdot C''$ | −.13387121 | .01885286 | .13862233 |
| Largest improvement in $n\cdot C$ over the coarse branch | — | $1.781\,10^{-7}$ | $3.714\,10^{-16}$ |

Only active branches enter the regularized two-circle surface. On this new set the smallest active negative second derivatives were .02786173 and .13862233. The lower curve's smallest dense separation between sampled local maxima was $1.3733\,10^{-9}$ at an inactive region; such a small separation cannot be promoted to a global branch uniqueness certificate. In the active sets the discrete selector found only one local maximum.

An independent radius identity gave the actual height derivative to within $2.46\,10^{-12}$ for the coarse evaluation and $1.94\,10^{-12}$ for the bracketed evaluation. Both minima on the new set were .14524935862805438, at the right boundary. The compact smooth maximum and jet differentiation therefore agreed with the local geometric identity on these sites.

## Inputs and reusable diagnostic state

The exact source is scripts/r938_diagnose_the_continuous_small_support_branches_and_read_the_full_native_self_support.py, Git blob **b180836005a1c189a097f784a94a70c4ace327d0**, SHA-256 **b5a91312f3d339c02cf6ff245e9fd8ac890ce1179605227dbcde1329615e10c6**. Config blob is **602379369b7add810195f0b5220cfeabde09eaa4**, SHA-256 **240b4a4973d232f9284242006bf8fed66a2da11d0c5fe69ef06a36e13778648f**. Workflow blob is **e764deea361780bacf28583d4dad2820a424ecc2**; trigger **70753136bdfae012fa29dfa211d413f83ba9b192**.

The original native positions/normals and genuine new core were restored from archive 15833067791, with the input hashes in the config. No shoulder development, old clock fit or old full-height layout was repeated.

Output artifact **15841746347** has **509,192 bytes**, SHA-256 **9c0989cdce191f9d85112b4790051fc8ce365ef2487d36f3b1d2fc7ef5b8e031**. Its complete new-site object, new-continuous-support-branch-diagnostics.npz, has **508,844 bytes**, SHA-256 **011b24994393ae769634b8b7578561c480fe1e1a811ebf863c390cc62d6b42d4**. It records every tested normal, both sets of branch roots, denominators, switching weights and independently computed height derivatives. The summary has **3,248 bytes**, SHA-256 **8a5af86386ce5826187dd5d234ee29e1968fbd667b55d892b9f7eecf0bf3e608**. Scientific time was **3,013,979,453 ns**, inside outer time **3,698,825,121 ns** including imports.
