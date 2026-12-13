# R3446. The entire early window on the 62-piece B grid

Use the original motion of R3438. On the two closed intervals $20,21$ the actual Gram maxima in ppb over the full sphere and continuous time satisfy

Piece | Shoulder | Disk
---|---:|---:
20 | $<.737$ | $<.21$
21 | $<.113$ | $<.19$

Thus R2794 and R3438 give $.78190<E<8.90$ on the full interval. Replace just $36,37$ by R3019 and the price of the whole motion lies between $.52842466$ and $1.131$. Outside open piece $61$ the latter price is below $.737$. This uses the unchanged early witness and the R3019 bound $.54684$. There is no new descent claim from tightening an enclosure.

Use R3438 with $96,512$ subdivisions and $6\max(8,d_{13})$ clock subdivisions. The spatial and time secant products are below $1.39,1.155$. The mass checks of R3438 still hold, including combined spectral sums below $.007624,.021896$. Retain its full rounding allowances $.028,.067$ ppb in chart order. On piece 20 shoulder use also R3227's four-point estimate. Now
$$
 e_1+e_2+e_1 e_2<.074,\qquad (e_1,e_2)=\tfrac3{128}((34\pi/96)^4,(362\pi/1024)^4).
$$
All four filtered maxima are below $.532287$, so the final bound is
$$
 1.155\left(\frac{(.532287+1.563(.028))/.926+.002}{1-.018648}+.000201\right)+.000201<.737.
$$
For the other three entries use R3438 directly with unfiltered grid bounds $.028659,.037746,.018509$, in reading order. In both rows the extended initial defects are below $.018648,.034411$ respectively.

[Calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/49137442567) at [source](https://github.com/Rogerhu12/math-research-public/commit/79fccb6ad87fa813322656b86429dd4e8d85d2c3). Use SURFACE_SLAB entries 7,11–14 (zero-based) and not the smaller arithmetic allowances used for the diagnostic last column. Each of the two rows covers 1234 and 812 strips. OCTIC_REPORT SHA-256 in table order

    ef85d8a42bd6640efe86a03fcc39c1b916a960a1855d3ea419d5026198417b4d
    9c52c51e4c526713cecc5cddda5c22d1d501ab4996c8371fb134764460d8191f
    bb15553fd0cb1d3bb27942bae9e20118087f3a933be0f648ec179ab6781b3cf3
    2fa5a21898aeb6cd7428f067811cfaf0a951f07d0774d1982a670aeae217f49d
