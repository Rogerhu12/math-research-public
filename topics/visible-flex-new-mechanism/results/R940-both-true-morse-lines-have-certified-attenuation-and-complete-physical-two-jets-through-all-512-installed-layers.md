# Both natural Morse lines through all 512 physical layers

Take exactly the 512-layer installation of run 48366506608 at the material circle $c=.985$, followed by the literal Morse tail from cell seven. Let $p=rf_r$, $j=2,3$, $m=j^2$, $\Lambda=m(m-1)$ and $g=w(f_r-mf/r)$. Both natural lines have $f(c)\ne0$. With $|f(c)|=1$ the following bounds are directed.

| $j$ | $p(c)/f(c)$ | $\log_{10}|f(c)/f_7|$ | Full Cartesian field and first/second derivative component bound |
|---|---|---|---|
| 2 | $(4.2717794613,4.2726008298)$ | $>610.00955$ | $1273.304$ |
| 3 | $(10.8691844612,10.8770318790)$ | $>1031.02059$ | $2532.754$ |

Here $f_7$ is the actual height at the physical Morse entrance. The two-jet bounds apply from the original cut through the final flat circle by the [infinite-tail estimate](R940-the-individual-low-fourier-bending-fields-have-a-uniform-complete-physical-two-jet-bound-on-the-actual-infinite-morse-tail.md). They apply to each sine or cosine phase separately. The complete finite-layer suprema of $(|f|,|f_r|,|f_{rr}|)$ are below $(1.243,19.219,1141.261)$ and $(1.697,41.245,2144.158)$. These upper bounds use the actual cut normalization. The finite-tail transfer and local operator bounds do not establish a nonzero finite-amplitude isometric cap.

## Physical equations and the endpoint

The state $(f,g)$ solves the traceless equation with matrix $\left(\begin{smallmatrix}m/r&1/w\\-\Lambda w/r^2&-m/r\end{smallmatrix}\right)$. Each layer has $h_n=.09/n^2$, $H_n=10^{-4}\exp(1-\sqrt n)$, $L_n=H_n(h_n/r_n)^2$, where $r_1=1.066$, $r_{n+1}=r_n+3h_n$. Use, in order, a low plateau of length $h_n$, a log blend of length $h_n/2$ to $H_n$, a high plateau of length $h_n$, and a log blend of length $h_n/2$ to the next low level. At $n=512$ this last level is the true Morse entrance slope. The original derivative cutoff of width $.001$, the entry log blend of width $.08$, the end plateau of length $10^{-6}$ and the positive sub-ulp germ are included. The cutoff slope was integrated by enclosing its integrand on all 2048 pieces.

For the [true cell-seven cone](R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md), start with $f_7=1$, $g_7=(w_7/r_7)\Lambda A_7 x$ for every $.8\le x\le.9$. With $A=A_7$, the cited equations (9)–(11) imply
$$ |r_i-(1-15A/16)|<20A^2,\qquad |V_i-(3A/8-9A^2/256)|<20A^3. $$
The defining integer lies between $e^{49}$ and $e^{49}+2$, so $A/e^{-49}$ differs from one by less than $10^{-19}$. These bounds enter the physical formulas $s_7=(r_{513}+10^{-6})/(r_i-A^2)$, $w_7=10^{-7}s_7V_i$, $r_7=s_7r_i$. The sub-ulp bridge is enclosed by its genuine width $s_7A^2$ and its already proved absolute slope bound $.000008$. This places $s_7$ strictly between one and two.

## An enclosure for every continuous transfer

Each stage uses a constant positive floating number $Q$ as a change of units for the flux, $b=g/Q$. Its exact value is arbitrary. Let $\delta$ be the inward length of a substep, $\underline r$ its lower radius and $w\in W=[w_-,w_+]$ a positive enclosure throughout. On a constant plateau the exact backwards matrix is
$$
\begin{pmatrix}
1-m\delta/r_R &-\delta Q/w\\
\Lambda\delta w/(Q r_L r_R)&1+m\delta/r_L
\end{pmatrix}.
$$
On a blend freeze at a fixed $w_*$ inside the slope enclosure and start with this exact matrix. To bound the correction put $D=m\delta/\underline r$, $U=\delta Q/w_-$, $V=\delta\Lambda w_+/(Q\underline r^2)$. Every true or frozen partial fundamental matrix is bounded in componentwise absolute value by
$$ E=\frac1{(1-D)(1-UV)}
\begin{pmatrix}1&U\\V&1\end{pmatrix} . $$
Indeed exponential comparison with the constant positive majorant $\left(\begin{smallmatrix}D&U\\V&D\end{smallmatrix}\right)$ gives this by the even and odd power series, using $D<1$ and $UV<1$. Both inequalities were checked on each variable substep. For the integrated absolute coefficient difference use $J_{12}=\delta\sup_W|Q/w-Q/w_*|$, $J_{21}=\delta\Lambda\sup_W|w-w_*|/(Q\underline r^2)$ and zero diagonal. Duhamel's formula encloses the error componentwise by $EJE$. The same $E$ bounds $(f,b)$ between substep endpoints. On plateaus $f$ is affine in $r$, so endpoint bounds control it everywhere.

The radial slope ranges and their derivatives on each blend use monotonicity of the actual step and its explicit derivative; the two ends of width $1/64$ have $|S'|<10^{-18}$. The Python driver encloses these coefficients by Arb before writing outward IEEE endpoints. The C++ kernel rounds each basic interval operation out by one binary64 spacing and disables fused contraction and fast math. The scientific helper uses native-endian doubles on the same host for producer and consumer. Every variable leg has 2048 substeps and the two original constant pieces in each cell use the exact transfer. With incoming ratio $x=g/(Qf)$ the enclosed height gain is $a+bx$ for the cell matrix $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$. All these gains exclude zero. The projective map has derivative $1/(a+bx)^2$ by the exact unit determinant. Therefore evaluating it at the center of the incoming interval, then adding its radius divided by the squared minimum absolute gain, bounds the entire outgoing line.

For each stage record a lower absolute height gain $d_i$ and the six whole-stage suprema divided by the true incoming height magnitude, in backwards propagation. In order from the cut outward each stage's contribution after cut normalization is bounded by its local bound divided by $\prod_{k\le i}d_k$. The driver multiplies these positive lower bounds and divides the local upper bounds using Arb. This accounts for possible signs and interior zeroes of the true height.

## All components and reuse at an interior cut

From $f_r=mf/r+g/w$, $f_{rr}=-w_r g/w^2$ and the linear bending amplitude identities $|A_0|=r|g|/(m-1)$, $|A_0'|=|wf_r|$, $|A_0''|\le |w_r f_r|+|w f_{rr}|$ the table bounds all material radial derivatives. Differentiation of the two explicit trigonometric phases supplies the angular and mixed derivatives. Conversion to horizontal Cartesian coordinates uses $r\ge.985$ throughout. The uniform constants include the displacement and all individual components through order two.

There is a direct interface for refining the cut line without repeating the interior transfer over the remaining hundreds of layers. At any earlier finite circle $b>c$ take the exact backwards fundamental solution $v$ with $v(b)=0$, $g_v(b)=1$. The Wronskian gives
$$
\left|\frac{g_f(c)}{f(c)}-\frac{g_v(c)}{v(c)}\right|
=\left|\frac{f(b)}{v(c)f(c)}\right|
\le \frac{M_j}{|v(c)|},
\quad M_2=1.243,\quad M_3=1.697 .
$$
Use this when $v(c)\ne0$. It binds the true remaining tail through the global estimate already obtained. For an intermediate circle $s$ let $B,C$ be the physical transfer matrices from $s$ to $c$ and $b$ to $s$. Setting $D=BC$ gives the exact formula
$$ f(s)=\frac{C_{12}f(c)+B_{12}f(b)}{D_{12}}. $$
When the resulting lower bound for $|f(s)/f(c)|$ is positive, the same Wronskian formula yields a reusable enclosure for the true physical line at $s$. These identities do not require knowledge of the heights at individual deep cells.

[Directed coefficient source](../scripts/r940_enclose_the_entire_512_layer_physical_filter_and_its_two_true_morse_inputs.py), [interval kernel](../scripts/r940_interval_transfer_on_the_512_physical_layers.cpp) and [actual parameter file](../computations/20261209-directed-true-morse-lines-and-complete-two-jets-through-the-512-physical-layers.json). Run 48369066958, job 148535944987, trigger af5305714695d54b6fa7eb8ae79061d769d7218f, artifact 16317440306 (618 bytes, SHA-256 2032b7ccd3ae8a804e6ff5600438927d01640d0d5e1c0bdb4c0a46c8f3f420b7). The earlier run 48368523687 stopped at the final cell when its isotropic error estimate enclosed zero. The componentwise enclosure above passed on the same mathematical input.
