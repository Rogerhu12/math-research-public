# Paired Gauss designs for the complete nonlinear R486 equations

The [selector](design.mjs) runs the old physical Gauss equations with the newly defined metric sampled in its own optical coordinate. These are floating designs. They do not give upper or lower bounds on the true circular coefficients. The [two sampled meshes](design.json) use the same small complete-input file as in R407. They carry full mass $.002$ at each specified location separately; a null location means the genuine base metric of R486.

Write $x=\int_0^z H^{-1}$, $H=h+\epsilon F_r$, $a=1/h$ on the base. The sampler evolves the base $(a,v,y)$, new optical radius $z$ and new physical arclength $Y$ by
$$
 z_x=H,\quad y_x=Ha^2,\quad a_x=vHa^2,\quad v_x=-K_0a^3H,\quad
 Y_x=1/H.
$$
The new radius, physical derivative and curvature at each node are $1/H,-H',H^3H''$; the regular tail is the unchanged original sphere. The code samples the unsmoothed truncated cubic and base quintics, and uses explicit RK4 to choose the trial nodes. The tiny defining convolution and the floating selectors incur no rigorous allowance in this diagnostic.

At 64 modes, 170 radial cells and 33 Gauss iterations, the normalized sixteen-row residual of the base against the donor midpoints is $.0006911452$. The base frequency-20 and frequency-26 residuals are approximately $-246.62$ and $-242.40$ times $10^{-6}$. At the earliest atom, the finite changes in rows 2 and 4 are approximately $+.89470$ and $+.07864$ in these units. At 96 modes, 280 cells and 40 iterations the same paired changes are $+.89693$ and $+.07840$. The absolute low residuals vary more between meshes than these paired quantities. The full high-row defect and the geometry-independent zero remain open.
