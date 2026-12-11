# R2058. Test the full relative operator without a prescribed half-turn

**Numerical evidence.** The full operator objective of [R2054](R2054-full-relative-form-after-bernstein-elevation.md) also applies without the extra half-turn. Keep the spatial symmetry and time basis of [R2018](R2018-free-opposite-chords-with-the-true-initial-form-on-a-rational-sphere.md). In particular at the waist use half the difference of the two actual vectors at $q=0,\pi$. The norm of the first position alone would implicitly impose an extra symmetry. Use the same signed end difference of half-chord lengths as R2018. Neither solve sets the mixed entry to zero.

Restore the 88th state of R2018 section 0, archive 16522367202, ZIP SHA256 d8797fe1576b7f2ce6295b57dc593e584dcfb170ce6a85eb4f746adcd15232b3. Use [the source expansion](../scripts/r2058/source.py), the same dependencies, WORD 0, PART waist. Run 48786595441 at ed3d2aba7a3ae25b41cd9fc77c10ccd5caac4b0d. Run 48786488015 stopped before updates on an obsolete variable reference. The two resolutions have the same denominator degree 6. Use curvature transition 2.990, initial radius 1.653 and support margin .02 with respective sharpness 2100, 4600 and 520.

| Section | $D,M,K$ | Shoulder, disk, half-circle | $n$ | $\eta$ in ppm | Accepted |
|---|---|---|---|---|---|
| 0 | 18,15,10 | 40,28,46 | 8 | 30 | 144 |
| 1 | 21,16,11 | 45,30,48 | 9 | 18 | 134 |

Both original limits were reached. Centered directional tests at $10^{-9}$ gave scaled errors below $1.30\cdot10^{-8}$. The R2054 validation sizes apply here with the displayed values of $n$. Both cosine-grid maxima occur on the shoulder at $(t,x,q)$ near $(.941,1.3455,2.4435)$ and $(.09042,.3683,3.0107)$ respectively. The individual radial, mixed and angular maxima in ppm were $(60.597,51.613,58.282)$ and $(39.721,28.152,46.767)$. Both finite films retain large errors. These measurements do not isolate the effect of symmetry because the inputs, resolutions and costs also differ from R2054.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 65.33843 | 65.09719 | 3.3061093 | 1.39089835, 0.72589880 | 3.017410 |
| 1 | 46.85546 | 46.30271 | 3.3062922 | 1.37024039, 0.70524067 | 3.008109 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16529605341  144  525b30a7bfcfdeaa2f91324d0234a587426ef9c6843324bf7295a2f0fe47c567
- 16536845113  134  eb686bf5dfd161ce93882441d7ac9aa7fdc98ede24150bf28849e62602b21329
