# R1758. Positive turning interpolation with the forced fourth derivative and the physical pole determinant

Use exactly the [R1600 sphere](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) including its metric. Keep the Cartesian maps $X+eY,X-eY$ at the two ends $y=1,-1$. Thus the same full-group displacement $\ge .664$ on $D_0<3.28$ and the finite-isometry argument of [R1754](R1754-the-frozen-dihedral-endpoints-and-a-pole-constraint.md) would apply to a successful path.

## A regular correction for every intermediate waist

Use $S,C,c,U,A,M$ and the quarter-turn convention of [R1750](R1750-the-fourth-transverse-jet-of-the-dihedral-longitude.md). Take the waist longitude $p=y\arctan(cS)$ in the frame $ie^{iq}$. Its turning rate is
$$
 k=V_y/U,\qquad V_y=U+2cyC,\quad U=1+c^2S^2,\quad c=1.5e .
$$
In particular $k\ge1-2c=.004$. The waist has speed $\sqrt U$, half-turn antisymmetry and unique centered primitive. In the forced fourth derivative $A T+D N$, the component $A=6Bp_0 c^2 SC/\sqrt U$ is fixed. At $y=1$ projection of the explicit endpoint derivative onto the positive quarter-turn of $T$ gives $D_1=-3Bp_0(U-2cC)/\sqrt U$. Since $kD=A'-M$ is independent of the realization,
$$
 D_y=\frac{-3Bp_0(U^2-4c^2C^2)}{\sqrt U\,V_y},\qquad
 D_y-\frac{(1+y)D_1+(1-y)D_{-1}}2=
 \frac{12Bp_0 c^2(1-y^2) C^2}{\sqrt U\,V_y}.
$$
In the forced longitude derivative $(D_y'+kA)/\sqrt U$ the second term is affine in $y$. The endpoint interpolation is $y\partial_x^4\arctan(chS)|_0$. This gives a single explicit real regular formula to the required order:
$$
 p=y\arctan(chS)+\frac{x^4}{24}e^{-(x/\ell)^2}\Delta_y+\eta,\qquad
 \Delta_y=\frac1{\sqrt U}\partial_q
 \frac{12Bp_0 c^2(1-y^2) C^2}{\sqrt U\,V_y}.
$$
Here $\eta=O(x^6)$. This correction is generally rational in the trigonometric variables, beyond the finite corrections ruled out in R1750. The first three positive transverse derivatives of the longitude at the waist are zero. Matching the speed and the forced longitude derivative matches the angular derivative of $A T+D_yN$. Both fourth jets have zero horizontal mean by half-turn antisymmetry. The vertical fourth derivative is zero by the construction below. Thus the physical fourth vector itself is matched. The waist at $y=0$ has curvature $1/\sqrt U$ and in particular does not retain the nearly straight ends of the original curve.

## The other end of each half-meridian

Use the R1754 fixed speed, centered primitive and equatorial reflection. Its horizontal unit factor is now $ie^{ip}$. Use $W=cayS$, $Z=-2ebyS$ in its tilt factor $V_0$. Write $v=\tanh(dx)$. The added longitude and tilt have factors $r^2 v^6$ and $r^2v^7$ respectively. The added functions use the R1754 quintic splines, sine modes $2j$ only, and Chebyshev orders $i$ with $i+j$ even, all times $1-y^2$. The angle of the mean before tilt normalization vanishes by parity whenever the mean is positive.

For $d_\infty=\lim b/r^2$ put $\rho=2ed_\infty B/L$. Use center velocity
$$
 Lr^2\left[1+v^6\left(\sqrt{1-(1-y^2)\rho^2}-1+
 .052r^2(1-y^2)s(x,y)\right)\right]
$$
with the even time orders of the same splines. At the waist $b=O(x^7)$ and this center speed is $L+O(x^4)$. At the pole the horizontal map is the identity to order two in $(r\cos q,r\sin q)$. The vertical Hessian is
$$
 -\frac L B\sqrt{1-(1-y^2)\rho^2}\ I
     +2ey d_\infty\,\mathrm{diag}(1,-1).
$$
Indeed $r'=-ur$ with $u\to B$ and the height primitive has angular leading term $ey d_\infty r^2 C$. All free tilt terms give $O(r^3)$ in height, with the corresponding scaled derivatives as in R1754. The resulting determinant is exactly $(L/B)^2-4e^2d_\infty^2$ throughout. This satisfies the necessary pole equation without enforcing a full isometric polar neighborhood. Numerically the code uses $3e(B/L)^2(h/r^2)[(1+u/B)/2]^2$ at $x=19$ for $\rho$, removing the decaying homogeneous term of the limiting constant-coefficient equation for $1/r$. The middle square root minus one was approximately $-.02085485816$.

## Whole-sphere test of both remaining metric entries

[Source](../scripts/r1758-fourth-jet-and-polar-determinant.py), HIGHER_POWER as follows.

|index|$\ell$|$k_0$|$N$|$J$|$T$|focal weight|$d$|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.28|.57|14|5|6|.00025|1.9|
|1|.40|.46|16|6|6|.001|1.7|
|2|.22|.52|18|7|8|.00008|2.2|
|3|.31|.54|15|6|8|.003|2.45|
|4|.44|.43|16|6|8|.00025|1.35|
|5|.54|.38|18|7|8|.00025|2.0|

Use R1754's reference, normalized errors, support, size, endpoint check and both independent audits unchanged. At the 507 levels of the endpoint check all position errors were below $7\cdot10^{-16}$ and the three normalized entries below $1.5\cdot10^{-15}$. Initial directional derivatives agree with centered differences within $1.3\cdot10^{-13}$. Train at $T+7$ times, 56 levels and $8J+12$ angular points per half-turn. Use 460, 790, 1520 L-BFGS steps with coefficient costs $10^{-5},10^{-7},2\cdot10^{-9}$, focal factors $.1,1,1$ and the penalties in the source. The first two entries after the row number are coarse maxima. The rest use the finer audit.

|row|coarse $E$|coarse $F$|$E$|$F$|$G$|curvature|min det ratio|support|size|min mean|$y$|$x$|$q$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.04567784791030085|0.05357417567391579|0.04704797964705723|0.053447767898626805|1.6055157536964942e-15|4.442508010004087|0.9532816673507526|0.13296703908724697|3.2228515360967496|1.0000000000022367|0.0625|2.1666666666666665|2.0476452117147756|
|1|0.04126648203507225|0.047316257691335295|0.04131692627248202|0.04762348831852511|1.6969146020393695e-15|4.012770498088614|0.9622727618233682|0.13296703908724697|3.2228515360967496|1.0000000000022367|-0.125|2.1666666666666665|1.121997376282069|
|2|0.0431176419349572|0.047767122011381474|0.04392523579514174|0.04772262846974249|1.6826584479278023e-15|6.0591477870300405|0.962785563574105|0.132967039087247|3.22285153609675|1.0000000000022367|-0.19999999999999996|2.2333333333333334|1.1500473106891207|
|3|0.03849400341996978|0.0459076107174914|0.038503890855162204|0.046007900413678214|1.682372339848694e-15|3.659575303359698|0.9614961091448377|0.13296703908724697|3.22285153609675|1.0000000000022367|-0.09999999999999998|2.2333333333333334|1.1500473106891207|
|4|0.03735273938149839|0.045480167798541075|0.03886313971309222|0.04567030994656287|1.7245402278567321e-15|4.8454461871103085|0.9615441069542405|0.13296703908724697|3.2228515360967496|1.0000000000022367|-0.19999999999999996|2.0666666666666664|1.121997376282069|
|5|0.04309364660434788|0.04825553127026292|0.04361384547813361|0.0484693281915382|1.727570233151882e-15|4.7027218544313945|0.9633612586573223|0.13296703908724697|3.2228515360967496|1.0000000000022367|-0.19999999999999996|2.1666666666666665|1.1500473106891207|

At the two ends the radii $(1.332,.668)$ interchange. The central radii and errors are given below.

|row|both ends max|mid radius 0|mid radius $\pi/2$|mid $E$|mid $F$|mid $G$|mid curvature|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|1.4679331102312861e-15|1.0632970402861603|1.0632970402861603|0.04532117840158368|0.05338206437342532|1.0995736203328253e-15|4.41003406452399|
|1|1.4679331102312861e-15|1.0632970402861603|1.0632970402861603|0.04131692627248202|0.04590712321416474|1.0968470245681665e-15|4.0052367122668535|
|2|1.4768113864783316e-15|1.0632970402861603|1.0632970402861603|0.04392523579514174|0.045822566854117085|1.0829208412366889e-15|5.892189250287636|
|3|1.3604490637822175e-15|1.0632970402861603|1.0632970402861603|0.03728521594401335|0.04458119887610469|1.147362220243307e-15|3.6238620663555237|
|4|1.4679331102312861e-15|1.0632970402861603|1.0632970402861603|0.037684309413970205|0.044045766309570925|1.0991736447642566e-15|4.764195465559399|
|5|1.4679331102312861e-15|1.0632970402861603|1.0632970402861603|0.042854045732981766|0.04786039075304707|1.1866626975922505e-15|4.7027218544313945|

The largest errors are again in the band $2.06<x<2.24$, this time with the mixed row worst on every fine audit. Even row 4 has a sampled maximum above $.04567$. Matching the two necessary local laws has left a substantial interior error. There is no lower bound for other waist shapes, no uniform tube verification and no evidence of refinement to roundoff.

[Six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48699282352) used the same environment as R1754. The untracked fourth-order-dihedral.npz records case, coefficients, knots, stage histories and both per-time audits, locations and waist radii.

|row|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149694469307|485/843/1616|12333|9040d26fa6bdbe1ca8afa5c64c91324a9e96a56b3f525893b01dd2f9c6d08ec2|
|1|149694469648|492/836/1619|14465|45bf9e9a63809f220642796795c3cb297f5627d572a237ea5edf99d4b634a9c6|
|2|149694469616|483/830/1607|20460|d7f044a0583ed048448a62781f5d460239f9dcf35d59f190707d522888c30268|
|3|149694469745|487/838/1612|17306|640590f0d25f5af8466d234e1140da2f71361f557f2643e1bc11c246db956601|
|4|149694469712|487/845/1625|17769|2dee92b96c437fecc8cfb48dae5dffd3bbb84f4ae913a25eb51392046b7d881d|
|5|149694469504|487/837/1606|20424|68d53a4b426f18d981799a8f82168ad8c202fea646fb8bc1b92b1172fd66dec6|
