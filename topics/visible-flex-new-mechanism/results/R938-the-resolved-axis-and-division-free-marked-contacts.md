# R938. Recovering the measured positive axis and testing its actual short chords

The first fixed-pole run reached the full physical rows. Its 22-spline fit to the previously measured 32-coordinate ray had component errors of 3.545374080923815, 0.9717303141868968 and 1.1829528860617935. The separate transfer comparison with that fitted spline measured errors below $4\,10^{-13}$. These are different comparisons. The run also observed zero separation for a selected pair of vertices. Its full-shell block flagged this event, but subsequently differentiating a ratio divided by the zero squared distance. The failed run was 46335823975, with 6,233 new units and no whole-shell acceptance.

## A second angular lift on the same axis

Use the complete positive source with its published 32 coefficients and resolved curvature law. Interpolate the remaining three discrepancies $b,o,a$ after the existing broad fit. Include the true $1/2048$ collars and transition endpoints, the original cubic-spline knots, the located zeros of $K$ and their recorded saturation neighborhoods. Bisect where the four interior value probes of a cell resolve an error over $10^{-3}$. The interpolation uses a common value and slope and zero second derivative at each knot, including exact zero correction jets at both hard ends. Its final independent probes and the values of the physical axis actually used by the meridian integration are reported separately. This finite interpolation has a measured approximation error.

Here is an exact extension of any such compact $C^2$ correction. Put $\alpha=U/D$, $f=D^2o$ and $p=D^2[(Da)'-Ub]$. For a row vector of angular functions $g=(1,\sin y\,e^{-z/w_1^2},z e^{-z/w_2^2})$, take $z=1-\cos y$. Then $g(0),g'(0),g''(0)$ are the standard basis in order. The positive widths are frozen from separate radial bounds on $f'/D$ and $p'/D$. With all integrals from $0$ to $s$, form the four radial rows
$$
 C=(b,f'/D,p'/D),\quad I=(\int Db,f,p),
$$
$$
 J=(\int Ub,\alpha f-\int\alpha' f,\alpha p-\int\alpha' p),\quad
 E=(\int D(H(t)-H(s))b,\int o,Da-\int Ub).
$$
Here the unqualified integrands use $t$. Integration by parts gives $I'=DC$, $J'=UC$, $E'=I/D^2$. Consequently $Cg$, $Ig'/D^2$, $(Jg+Eg'')/D$ solve the two homogeneous Codazzi equations, with axial values exactly $b,o,a$. This form avoids integrating the large second derivative of a sharp radial correction to obtain the prefixes.

To enforce both right collars let $S(y)=-J(L)g-E(L)g''$. Its value at zero is zero. Take $u_3=(\sin y)^3e^{-z/w_1^2}/6$ and $u_4=z^2 e^{-z/w_2^2}/6$. Their first nonzero derivatives at zero are of orders three and four, each with value one, and $u_3^{(4)}(0)=0$. Prescribe additional moments
$$
 r_I=I(L)[g(0)-g(y)],\quad r_B=S'(0)u_3+S''(0)u_4,\quad r_J=S-r_B'' .
$$
Each function vanishes through second order at zero. For $r_I$ this uses $f(L)=p(L)=0$. Insert these three moments into $\delta k$ using the compact radial duals for $(D,U,DH)$ from the preceding paper, and integrate their prefix terms by the same Codazzi formulas. The final mixed term vanishes because $I(L)g+r_I$ is constant. The final angular term vanishes because $J(L)g+E(L)g''+r_J+r_B''=0$. The three axial components and both open hard collars are preserved. The construction uses the original 24 axial and 12 off-axis search directions and the nonseparable moving-pole terms. The interpolation, finite integrals and $SE(3)$ transfer errors remain measurable parts of the numerical surface.

## Ordered contacts at zero or very short separation

For every ordered pair form $d=X_j-X_i$ and both signed physical slacks $|d|^2-2\sigma\tau N_i\cdot d$ with $\sigma=\pm1$. If a block contains a binary coincidence or an unresolved short chord, retain the two material addresses, phase, normals, positions and both signed slacks. Continue examining all remaining pairs of that block. The original unresolved-pair failure remains in the whole-shell measure.

For a frozen pair the smooth search row uses $(2\sigma\tau N_i\cdot d-.985|d|^2)/c$ with positive $c$ fixed for that search step. The derivative uses the actual position variations and the derivative of the normalized cross product. An exactly zero chord therefore has finite signed slack and a separately recorded embedding failure. A designated search direction can separate distinct material addresses. The direction and its small target are recorded, and carry no implication about reach. Final qualification still requires all of the original hard metric, embedding, ordered-ball, diameter and motion conditions.
