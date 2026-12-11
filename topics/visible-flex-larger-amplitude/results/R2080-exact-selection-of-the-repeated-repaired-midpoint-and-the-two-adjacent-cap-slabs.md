# R2080. The actual repeated midpoint of the repaired cap movie

**Correction and proof.** R2052 reads section 1 before section 2 and retains the first occurrence of the shared midpoint at clock 32. The sparse interior-barrier generator used by R2060, R2068 and R2072 assigns section 2 after section 1, overwriting the midpoint trace. Their original certificates therefore certify that explicitly stored second-copy midpoint. The statements identifying it with the exact R2052 height at this one clock and on its adjacent interpolating windows required an additional check. The two independently computed traces do differ. Replacing the trace with the actual R2052 first copy and repeating both affected full-material certificates proves the stated exact R2052 result.

The comparison restores both complete degree-14 R2052 control archives by SHA-256 and selects the even rows exactly as its smooth-time workflow does. Each has 41 real angular sectors and 15 radial columns. The only boundary coefficients are column zero; all 20 extra angular sectors above frequency 10 vanish exactly. The high original $37\times23$ interior interpolant contributes zero on the rim because every radial height mode contains $1-y^2$. The odd-knot adjustments also have zero boundary trace. At indices 24 and 40 the corrections are zero by definition. At indices 26, 28, 30, 34, 36 and 38 all 21 remaining boundary coefficients agree exactly with the sparse barrier table. At index 32 twenty coefficients differ and the largest absolute difference is $5.690638932298597\times10^{-13}$. No bound on an inverse elliptic operator is inferred from this small size.

For each changed row replace just the $j=-1$ entry in its 21 radial groups by the exact R2052 dyadic value. Keep every radial vanishing-on-the-rim coefficient of the comparison function fixed. A change at clock 32 affects precisely the closed slabs [30,32] and [32,34]. On the two new full space-time slabs repeat the actual strict turning test of R2060 and the four physical disk region tests of R2068. The latter cover the four adjacent radial ranges including the infinite polar tail. Where both defining rows were identical no re-run of the unchanged inequalities was needed. The corrected jobs are configured to fail if an interior box remains open.

| Corrected clock interval | Accepted disk leaves | Normalized Darboux margin | Squared slope gap | Projected turning margin |
| --- | ---: | ---: | ---: | ---: |
| 30–32 | 254141 | $>7.50\cdot10^{-8}$ | $>.02537$ | $>.19173$ |
| 32–34 | 969111 | $>7.21\cdot10^{-9}$ | $>.03506$ | $>.21279$ |

Both rim runs accepted all 2,048 time-angle boxes; every one of the eight corrected disk-region reports returned an empty unresolved list. This proves the exact global strict barriers and projected turning for the physical selection in both slabs. Applying the finite-regularity elliptic proof of R2068 and the unique solution gluing of R2072 gives the entire true R2052 Dirichlet disk trajectory. R2064 needed no new argument: its two neighborhoods start at clocks 24 and 40 and can be chosen within the two outermost slabs, where all defining rows agree. R2076 also uses section 1's actual values at clocks 30 and 32.

**Reproduction.** [Run 48892422674](https://github.com/Rogerhu12/math-research-public/actions/runs/48892422674) used [workflow e3a97c08f3f515b471b55952346fd9dbf0d6e28c](https://github.com/Rogerhu12/math-research-public/blob/e3a97c08f3f515b471b55952346fd9dbf0d6e28c/.github/workflows/larger-6b811939-osc-frozen-metric.yml). Source section 1 archive 16570653667 has SHA-256 `ed9bbe144cdfcce0827a7196ea5620072a3125e8af59c9325b38a7901fb0d8a5`; source section 2 archive 16570247853 has `b8484349fe90aa334bcab5dd340b94398b99149998fdc570379f9ab868270f5e`. The eight corrected output ZIP SHA-256 digests in time then radial order follow.

- 30–32, region 0 `7fa05d51f6292ebd4c31484b77ab26421ae2ca7c098069f0acb2f03e799ee430`
- 30–32, region 1 `79309248fe746f55dcf58d990145523d918af8b9335f810a87667980de8816bb`
- 30–32, region 2 `54b8ea68dea891ceb4dfa54e7de9d0e3239adf9fdd50e4c911e7c077e13a96f4`
- 30–32, region 3 `9f4d4b3b8d3dec74320b0912b8ee589123be950d67981a1b037b9242a108b779`
- 32–34, region 0 `93317a97906ea66aa32d7ae1296db6db1201d1a0a1ad807709e4ab586fc7b6a8`
- 32–34, region 1 `d5f9cfff36481c32e0748b05de949cc46fcaa8fea6fafbe821196a3cd4309fa7`
- 32–34, region 2 `d5ec215876623fb995e081ed9ff05de5c6cdda232412276aed8fd2d674283748`
- 32–34, region 3 `7a63e34f39c29bfdd3bb33ba4ab5550507583edf1fbc2895cb9bb900988a0e39`
