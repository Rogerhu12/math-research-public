# R3692. All remaining affine pressure interiors

Use R3608. Omit 36 and 37, and the 24 arcs with cubic replacements in R3640. Each of the remaining 36 complete arcs has true pressure price below $1.0331$ ppb.

Repeat R3600 with the native conversion and $C$ of R3664. The new [four parts](https://github.com/Rogerhu12/math-research-public/actions/runs/49222163447) take increasing arc rank modulo four starting at zero. Use R3094 on 21, R3438 elsewhere. For speed, multiply each corrected R3442 harmonic matrix by all its old spectral control columns at once, store this Arb matrix, then multiply by the Chebyshev time table for the current arc. For each shoulder harmonic use the first $D+1$ entries, exactly the old Chebyshev series before conversion to world powers. Differentiate directly in $z=2x/X-1$ by
$$
 b_j=b_{j+2}+2(j+1)a_{j+1}
$$
descending from zero tails, then halve $b_0$ and multiply by $2/X$. This follows from $T_n'=nU_{n-1}$ and $U_i-U_{i-2}=2T_i$ for $i\ge2$. Apply the old binary64 conversion test before radial restriction. Reuse restrictions only at equal centers and half widths. Thus the same errors suffice.

All 36 groups of 892 strips have discarded masses below $5.900\cdot10^{-9}$. Maxima of $C$ in part order are below
$$
 .46578,.46559,.45822,.52504 .
$$
Use $.508$ on all these pieces by R3454. Apply the R3580 denominator correction. This excludes the two frozen joins, treated separately.

SHA-256

    225190af361ed33eaf06f98d8b8d66bc8a26559296237801a6ce60a6f7cfe8ad
    f17224d88ba13aca8bc322b74bb5dbc44f83d4a032b724450f020c72705de956
    9a8613924ac0969cd2a50d117e20f4342280187bdac3e83799f6d5e301ca8146
    9b4a12105e21744f522efd9c40ef93da3b79e2048133ca60eab9c581b9384396
