# R3071. A fixed material direction requires a signed correction throughout the B motion

**Proved.** Keep the original B path $Y_R$ of R2874 and R3006, and write $X=Y_R(0)$. Compare this path in its original labels to either one of two fixed reference surfaces. Let $A_{13}$ be the R2698 initial position, $A_5$ the R3018 initial position, and $g_i=A_i^*e$. On the shoulder there is one fixed label and one fixed nonzero material tangent $v_i$ for each input such that **for all real times** $0\le t\le1$,
$$
 10^9\left(1-\frac{|dY_R(t)v_i|^2}{g_i(v_i,v_i)}\right)>
 \begin{cases}
 129.454 & i=13,\\
 266.878 & i=5.
 \end{cases}
$$
Thus a splice into either motion cannot return to $Y_R$ in the original labels, even for one clock, at the final tolerance. If the images are retained the labels must change. Physical corrections of the images are also possible.

**Point calculation.** All coordinates in the table denote binary64 values. Write $v=(1,b)$ in the shoulder radial and angular coordinates. The last column encloses the positive deficit in the display to within $10^{-8}$ ppb at the listed clock, using its own listed direction.

Input | Time | Radius | Angle | $b$ | Deficit
---|---:|---:|---:|---:|---:
$A_{13}$ | $0$ | 1.9013041269841273 | .6143119234714992 | −.1580548698870067 | 145.65447537
$A_{13}$ | $1/4096$ | 1.9013041269841273 | .6143119234714992 | −.15805865696185878 | 145.65901651
$A_5$ | $0$ | 1.6557485714285718 | .6132919258566973 | −.13721298935342224 | 283.07809390
$A_5$ | $1/4096$ | 1.6557485714285718 | .6132919258566973 | −.13721905429988862 | 283.08352329

Use [run 49049415068 source](https://github.com/Rogerhu12/math-research-public/commit/216153962c3bbae417607e14404edab747307ffc) part 4, report SHA-256
`2829d276ef9c4ea8a845b3b2244ee0211dfee42986f4ef878077ed74b419fd4e`.
For $X$ combine R2151 with the three B layers. For $Y_R(1/4096)$ take the first piece ending at $.013671875$, its secant in displacements from R2151 and its seven interior fields with the degree-eight cosine cardinals. For $A_{13}$ add R2698 row 1 to $X$ and for $A_5$ add both initial fields of R3018 to $X$. Use R2958's exact seam convention. Expand in the local variable with radial scale $2^{-44}$ and recover value and derivative from the first two coefficients. Sum the finite angular series and their derivatives at the displayed angle, with 640-bit balls throughout. The floating point search proposes directions only. The program reevaluates the directional quotient in balls with error below $10^{-9}$ ppb before printing.

**Uniform conclusion.** Use the direction of the **zero** row at every time. For its measured static deficit $d_i$ in ppb, R2874 bounds the entire squared speed ratio between
$$
 (1-d_i10^{-9})(1-16.2\cdot10^{-9})
 \quad\hbox{and}\quad
 (1-d_i10^{-9})(1+16.2\cdot10^{-9}).
$$
This proves the display. In particular the motion of any successful differential must compensate the same sign throughout the interval. Normalize $v_i$ in $g_i$. If $Y_R(t)+V_t$ has error at most $.01$ ppb, its required signed correction
$$
 10^9\big(2\langle dY_R(t)v_i,dV_t v_i\rangle+|dV_t v_i|^2\big)
$$
lies in $(129.444,161.865)$ for $A_{13}$ and in $(266.868,299.289)$ for $A_5$. Dividing the lower bound by the sum of the two tangent lengths, which is below two, forces $|dV_t v_i|>64.722\cdot10^{-9}$ and $>133.434\cdot10^{-9}$ respectively.

For $A_{13}$ this also quantifies the whole-time benefit of the material map in R3074. In R2970's untransported rational version the original $Y_R$ is retained at $1/4096$, outside all replacement supports. Its true peak exceeds $145.659$ ppb. With the same choice of the accurate arc in both motions, R3074 gives below $30.48$ ppb after transport and centering. The decrease on one fixed reference therefore exceeds $115.179$ ppb, including for the all-time thick ten-position version. The fixed-direction inequalities apply only to the stated original labels and impose no lower bound on general corrected motions.
