

# Polynomial fields on the moving three-mirror sphere

## The exact eight-frequency trace with a common radial coefficient

**Numerical evidence.** Use the [one-moment method](../results/R940-one-polynomial-moment-gives-a-closed-waist-and-an-automatic-polar-jet-without-a-fixed-cap.md) with $H=2.24$, $K_*=1.1$, $C=1.0477$, $R=.29869$. The base radial coefficient is the degree-six Hermite interpolant to the end jets. For the indicated sizes $d,e,m$, add $d$ Legendre terms with the factor $v^3(1-v)^4$ to this coefficient, where $v=r/H$. Take $m$ mixed sine modes with $e$ Legendre terms multiplied by $v^2(1-v)$ in each, plus the first-mode pole term $\beta v^2$. The mean uses $e$ terms with factor $v(1-v)$ plus $Lv$. The first free radial function in each block supplies the exact missing moment. All moment corrections are differentiated in the solve. Time interpolation is piecewise cubic through seven half-clock controls, with two splines meeting at the inner waist. The turn data are piecewise linear between the three actual prescribed turns. The opposite half is given by symmetry.

The inputs to the backward integral are polynomials in the radial coordinate of degree at most $2(d+6)+(e+2)-2=2d+e+12$. The solver uses $2d+e+17$ Gauss nodes and integrates the interpolating polynomial from the pole in the Legendre basis. Audit on 23 extra radial and angular sites per direction and 67 half-clock samples. The RMS is uniform in radial distance and discrete in longitude and time. The integral column estimates the greatest $\int_0^H |P|dr$ over fixed longitudes and times, and focus is for the proposed second form.

[script](https://github.com/Rogerhu12/math-research-public/blob/030ed81718126104b7b40a89148082b1b5d639ff/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/030ed81718126104b7b40a89148082b1b5d639ff/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48928395292. Output archive 16596879967 SHA-256 c3dd3ebb58755a62cbc29fc95878b2aa29ae23ca4dbf7a11604941e2f80b8ece. moment-0.npz SHA-256 bb2b0ba96ee0a71a8b37449e935a0f6f8c22b55ef00e4161d03a410607ff38f0, moment-1.npz SHA-256 cf9d51198d8b935a49ae5ca27aa581fec688b58a3389c7c0672168b0e9e68067, moment-2.npz SHA-256 fc5aa8bd742f4378590c92588946a02967b40dfe060b66808174d2c614f473fb. 

|basis sizes|variables|peak Gauss error|peak polynomial|RMS of Gauss|absolute radial integral|max focus|area|turn moments|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|5, 8, 8|483|0.798598638|0.799039723|0.117656074|0.461164999|0.975055795|22.7077223|4.44089210e-16|
|9, 12, 11|951|0.795327269|0.795466795|0.107857494|0.426981441|0.992481961|22.9283083|4.44089210e-16|
|13, 19, 15|1995|0.772021241|0.772031727|0.105306100|0.425498221|0.981387371|22.9078633|4.44089210e-16|

Worst best relative directional derivative difference 2.33406772e-9. The maximum of $|E|$ at the last order is near $(t,r,\phi)=(0,.024923,0)$. The polynomial forcing at that location is also large. The turn moments and the pole conditions are compatible with these trial fields but the Gauss residuals do not yet produce accurate positions. The metric changed at every fit. The next run admits longitude variation and starts from the third actual field.
