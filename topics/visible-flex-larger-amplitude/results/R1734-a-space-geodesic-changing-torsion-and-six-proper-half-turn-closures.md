# R1734. A spatial geodesic with changing torsion, a full mixed belt and six proper half-turn closures

The obstruction [R1730](R1730-straight-generators-trapped-by-simple-moving-zeros.md) used a swept interval of zero normal curvatures with zero mixed entry. Here the new closed material curve has **strictly positive normal curvature** and changing geodesic torsion. The join exchanging the two hemispheres is an orientation-preserving ambient rotation. Both signs of the second fundamental form off the waist are allowed. The true metric of the belt, the physical two-jets and the six numerical closures are distinguished below.

## Nonplanar Cauchy data

Identify horizontal vectors with complex numbers. For $0\le t\le1$ put
$$
 a=.460(1-t)-.425t,\quad b=.002(1-t)+.003t,\qquad
 \psi=u-a\sin2u,\quad \delta=b(\cos 2u-\cos 6u/9).
$$
Use a zero-mean waist $\Gamma$ with
$$
 T=\Gamma'=(i e^{i\psi}\cos\delta,\sin\delta).
$$
The horizontal tangent is antiperiodic over a half-turn. The vertical tangent is antiperiodic over a quarter-turn. Thus the waist closes with exact speed one. Its projection is strictly convex since $k=\psi'=1-2a\cos2u>0$. Define
$$
 A=(-e^{i\psi},0),\quad D=(-i e^{i\psi}\sin\delta,\cos\delta),\quad
 n=\sqrt{k^2\cos^2\delta+(\delta')^2},\quad
 c=k\cos\delta/n,\quad e=\delta'/n.
$$
Then the normal $N=c A+eD$ and transverse unit $E=cD-e A=T\times N$ satisfy
$$
       T'=nN,\quad N'=-nT+\tau E,\quad
       E'=-\tau N,\qquad \tau=c e'-e c'+k\sin\delta .
$$
In particular $\tau(0)=k(0)\sin(8b/9)\ne0$, since $\delta'=\delta''=0$ there. The curve is spatial. The horizontal half-turn about the first coordinate axis $R(X,Y,Z)=(X,-Y,-Z)$ gives
$$
       \Gamma(-u)=R\Gamma(u),\quad N(-u)=RN(u),\quad E(-u)=-RE(u).
$$
Here $\tau$ is even. Use an arclength transverse coordinate $s$ with $F_s=E$ at zero. For a prescribed constant waist curvature $K_0$ of the common metric the true jets are
$$
     F=\Gamma,\qquad F_s=E,\qquad F_{ss}=\ell N,\qquad
               \ell=(K_0+\tau^2)/n .
$$
The waist is geodesic. All mixed and tangential derivatives follow by differentiating the lower jets. Consequently $F(-s,u)=RF(s,-u)$ gives a spatial $C^2$ join. Its lower end has the same metric for all times whenever the upper side does. Neither side needs a reflection plane through the waist.

## Size, material displacement and a continuous tube

First use $K_0=0$ with the displayed $a,b$. At the waist $n>.0799$, $n<1.921$, and $|\tau|<.18$. For the latter bound put $y=|\sin 2u|$. Then
$$
 k\ge .08+.46 y^2,\quad |k'|\le 1.84y,\quad
 |\delta'|=(8/3)b y^3,\quad |\delta''|\le16b y^2 .
$$
Differentiate $\arctan(\delta'/(k\cos\delta))$ to bound $|ce'-ec'|$ by
$$
 {|\delta''|\over k\cos\delta}+
 {|\delta'||k'|\over k^2\cos\delta}+
 {|\delta'|^2|\tan\delta|\over k\cos\delta}.
$$
Using $y^2/k\le1/.46$ and adding $k|\sin\delta|$ gives the claim. The nonzero absolute principal curvature $n+\tau^2/n$ is below $1.94$ by convexity in $n$. At the terminal time $n<1.851$, giving absolute curvature below $1.87$. At the initial time $u=\pi/2$ the value exceeds $1.919$.

For horizontal displacements first take $\delta=0$. The waist is then
$$
       \sum_{j\in\mathbb Z} {(-1)^jJ_j(a)\over1+2j} e^{i(1+2j)u}.
$$
The change from the actual tilt is less than $.00001$ since the derivative error is at most $\delta^2/2$ and the horizontal positions are antiperiodic. The height has absolute value below $.005$ by the quarter-turn relation. At initial time $J_0(.46)<.949$ and $|J_1|\le.23$. The sum for $|j|\ge2$ in absolute value is below $.016$, using $(.23)^j/j!$ at positive orders and the usual reflection identity, so $|\Gamma_0|<1.273$. At $u=0$ the horizontal position is positive real at both endpoints. Orders $j=\pm1$ together change it by
$$
       \tfrac43[J_1(.460)+J_1(.425)]>.575
$$
by $J_1(x)\ge x/2-x^3/16$ on this range. At each endpoint the order-two pair has magnitude at most $2(.23)^2/(2!\,15)$ by combining denominators. Orders $|j|\ge3$ cost below $.001$ there. Thus the radius increases by more than $.56$. The two marks $0,\pi$ are horizontal opposites at equal height. Their distance change pays twice that increment, so **every** ambient rigid registration costs more than $.56$.

For a shorter material separation $d\le\pi/1.93$ the projection of the chord onto the true midpoint tangent is at least $2\sin(1.93d/2)/1.93$ by the tangent turning bound. Two normal-plane offsets of length at most $.32$ can contribute at most $2(.32)\sin(1.93d/2)$ to this projection. For $d\in[\pi/1.93,\pi]$ use the horizontal direction $i e^{iu_m}$ at the midpoint parameter. At displacement $v$ from that midpoint the projected derivative is at least $\cos(|v|+.46)-.00001$, so the chord is at least
$$
       2\{\sin(d/2+.46)-\sin(.46)\}-.00001d>.89 .
$$
Thus the normal planes of the curve have disjoint radius-$.32$ disks. The focal margin of the surface at the curve is strict as well.

## Exact two-sided continuation

There is an explicit flat development, valid uniformly on a small genuine interval about zero. Put $\alpha=\tau/n$, $q=u+s\alpha(u)$ and
$$
              F(s,q)=\Gamma(u)+s[E(u)+\alpha(u)T(u)] .
$$
The derivative of the bracket is $\alpha'T$. Consequently as long as $1+s\alpha'>0$, $F_q=T$, $F_s=E$, the full common metric is $ds^2+dq^2$, and the initial second jets are exactly those above. The surface is not a cylinder. In particular $\tau$ is nonzero at zero and vanishes somewhere by its change of sign under $u\mapsto u+\pi/2$ at the two labels $0,\pi/2$.

By compactness a sufficiently narrow entire belt has initial diameter below $2.60$ and an embedded signed normal product through $.30$. Indeed at width zero the disk estimate gives injectivity even for differing normal vectors at each label, and the surface curvature bound gives local invertibility in all three variables on the zero-width slice with offsets through $.30$. Any limiting failure at coincident labels contradicts this local invertibility and compactness in time. The two endpoint images have different curvature maxima for small width by the strict bounds above. The waist mark still gives displacement $>.56$. This proves the claims for the actual first input without using the much longer numerical return.

One can retain a **specified macroscopic width and a nonrotational common metric** by the following simultaneous parameter change. Multiply $b$ above by $\epsilon>0$ and on $|s|\le .28$ take
$$
         g=ds^2+H^2dq^2,\qquad H=1+\epsilon^2 s^4(.28^2-s^2)^4(2+\cos2q).
$$
The waist has the same Cauchy prescription with the new tilt. Here $K=-H_{ss}/H=\epsilon^2 K_*$ has both signs, and the conormal at zero still has torsion of order $\epsilon$. In the moving orthonormal frame write the shape entries as $l=\epsilon^2 L_*$, $m=\epsilon M_*$, $n_*=II(T,T)$. Solve
$$
 L_*=(K_*+M_*^2)/n_*,\quad
 (M_*)_s=\epsilon(L_*)_q/H-2(H_s/H)M_*,
 \qquad (n_*)_s=\epsilon(M_*)_q/H+(H_s/H)(\epsilon^2 L_*-n_*).
$$
Use $M_*(0,q)=-\tau/\epsilon$, $n_*(0,q)=n$. The data are analytic also at $\epsilon=0$ with the removable quotient filled in, uniformly nonsingular for $n_*$ on a common small complex neighborhood of the initial circle and time interval.

To justify the entire width, subtract the initial functions of $q,t,\epsilon$ and put $s=R x$. On a fixed polydisk at each initial label in $x$, angle and the two zero-data variables, the resulting first-order system has coefficients affine in the first angular derivatives, bounded by one for any fixed large $R$ once $\epsilon$ is small enough. The polydisk radii can be fixed before $R$ since the unscaled spatial factors are polynomials in $s$ surrounded by positive powers of $\epsilon$, and the other denominators stay separated from zero. The scalar analytic majorant in [R1714](R1714-three-nonhelical-transitions-and-the-full-exit-ruling-field.md) gives a fixed positive $x$ width independent of $R$. Choose $R$ to cover $|s|\le.28$ strictly inside that width, and then take small $\epsilon$. Analytic uniqueness gives periodic agreement. Integrating the Gauss-Weingarten frame and position from the prescribed closed waist gives the true immersion with trivial period, since (1) of R1730 holds and the initial frame already satisfies the angular equation. Symmetry under $(s,q)\mapsto(-s,-q)$ follows from the same uniqueness and the initial frame identities.

At $\epsilon=0$ the immersions are cylinders on $|s|\le .28$. The initial diameter is at most $\sqrt{(2\cdot1.273)^2+.56^2}<2.61$. Their planar chord and normal bounds above and vertical coordinate give signed normal injectivity through $.32$ with strict local margin. Uniform spatial $C^2$ convergence keeps the full product through $.30$, the initial diameter below $2.64$, material displacement above $.56$ and the separation of the two curvature maxima. These are estimates for a complete annulus, not for unknown disks.

## Joining the actual jets to two polar disks

The [six computations](../scripts/r1734-space-geodesic-half-turn.py) use the displayed Cauchy curves with $a=A(1-t)-d t$, $b=B(1-t)+P t$ and free the whole upper side from the second jet onward. There is no requirement of a flat strip or the small-metric hypothesis in this test. Replace the angular third-turn in [R1726](R1726-integrating-the-angular-tangent-on-complete-threefold-films.md) by a half-turn. For the integral reconstruction at the waist the log speed has transverse derivatives $0,-K_0$. The yaw and tilt jets follow from
$$
         T_s=-\tau N,\qquad T_{ss}=\ell' N+\ell(-nT+\tau E),
$$
where $T$ now denotes the raw angular derivative on neighboring latitudes. Denoting the yaw correction by $p$, one obtains
$$
 \begin{aligned}
 p_s&=-\tau c/\cos\delta,&\delta_s&=-\tau e,\\
 p_{ss}&=(\ell'c-\ell\tau e+2\sin\delta\,p_s\delta_s)/\cos\delta,
 &\delta_{ss}&=\ell'e+\ell\tau c-p_s^2\sin\delta\cos\delta .
 \end{aligned}
$$
Use the tilt minus its angular mean in every slot. This is valid because the raw vertical tangent and both derivatives have zero means, so the phase correction in R1726 exactly restores this jet. The height mean has first and second derivatives $\langle c\cos\delta\rangle$ and $\langle\ell e\cos\delta\rangle$. These identities force the true geometric jets of the primitive. The right end joins the paraboloid of radius $r_*$, central height $H_0+h t$, yaw $\omega t$ and shape $C$ as in R1726. The entire lower half is the rotated reversed copy, including the disk.

|index|$A$|$d$|$B$|$P$|$K_0$|$\omega$|$r_*$|$H_0$|$C$|$L$|$N$|$J$|$T$|penalty|$h$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.460|.425|.002|.003|0|0|.36|.82|.8|1.36|11|4|5|.001|.03|
|1|.455|.455|.031|.046|-.08|.1|.29|.74|1.7|1.52|12|5|6|.006|-.06|
|2|.439|.450|.010|-.013|-.04|-.16|.42|.88|.40|1.45|13|6|6|.013|.05|
|3|.460|.437|.014|.011|.035|0|.26|1.01|1.95|1.71|13|6|7|.0003|-.18|
|4|.435|.465|-.019|.028|-.19|.18|.33|.92|.20|1.49|12|5|6|.035|0|
|5|.469|.450|.023|.026|-.10|-.10|.21|.85|.63|1.61|15|6|8|.002|.07|

Use HIGHER_POWER for the index, $N$ uniform quintic cells, $J$ free harmonic pairs of frequencies $2j$ and temporal Chebyshev degree $T$. The nonpolynomial end corrections use 2048 points per half-turn to form the jets, including spectral angular differentiation. Add the nonconstant transverse yaw and tilt data directly using the first three clamped basis functions, independently of the free harmonic cutoff. Stages and regularizers are those of R1726, with the height barrier relative to the actual waist at the same label and slope $.023$. All three stages used their limits. Training uses $T+4$ times, $3N+1$ levels and 64 nodes per half-turn. Initial directional checks differed by less than $7\cdot10^{-13}$.

Audit with $4T+5$ times, $6N+1$ levels and 256 angular nodes per half-turn, against the true initial metric. Compute the diagonal relative errors and shear divided by the geometric mean of the initial diagonal. The sampled initial diameter uses 77 levels, 128 angles, 11 polar radii and both halves. The mark is the largest sampled change of horizontal circumradius of opposite waist labels. The focal ratio uses the sampled peak absolute curvature and initial diameter. The height column is the upper half minimum off the spatial waist, which no longer lies at zero height. The tilt column uses the R1726 bound only for the free layers.

|index|max $E$|max $F$|max $G$|last worst|curvature|min det|min $\lvert M\rvert$|min height|$D_0$|mark|ratio|focal|free tilt|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.06930255531628485|0.05842099273334249|1.9508353589706016e-15|0.05842099273334249|5.161533418208713|0.1296000000000006|0.36000000000000004|0.019281448865236497|2.6941750366793884|0.5848949017418414|0.21709610317774056|0.07191101996350084|0.3081775883032998|
|1|0.08740068244119897|0.04311927229177439|1.7747316641107812e-15|0.07005542568432059|8.554939216139864|0.08410000000000042|0.29|-0.0029435213731842345|2.7323996075339565|0.5925326226086749|0.21685430673277217|0.04277981060634312|0.9121243662982815|
|2|0.06602348869861722|0.054145259082878955|1.930538712346909e-15|0.06602348869861722|5.5297157009546165|0.16138519833057938|0.42|0.011767919429987672|2.873013789349116|0.5819287263613606|0.20254992458396695|0.06294474609592904|0.6598208669129915|
|3|0.043608798498558754|0.02741144568848914|1.936315410223331e-15|0.043608798498558754|5.765858356748781|0.06759999999999981|0.2599999999999999|0.014777981970076367|2.8261170186096516|0.5896998344035274|0.2086607987285815|0.06136855399598293|0.26075364192759604|
|4|0.08073718888621328|0.04958592460688244|2.1397133557909683e-15|0.06850349946475952|5.123990766656093|0.10890000000000069|0.33|0.006053359124811336|2.9398221714659765|0.5932336977719139|0.20179237490276192|0.06638509798139638|0.77305568896505|
|5|0.04808739213999612|0.03976368013968435|1.991194492578195e-15|0.03713025472064437|4.644189809944766|0.04409999999999999|0.21|0.0045877106425142155|2.741482703536768|0.6024213225341079|0.21974288648873408|0.0785424652547698|0.41729987389597417|

Independently compare 128 and 512 nodes per half-turn on 32 common angles, 19 levels and four times. The last column is instead the error in the waist identity $II_{ss}II_{uu}-II_{su}^2=K_0$ on 512 nodes and 33 times. Across those same waist grids the rotated two-jets agree to within $10^{-11}$ and the orthonormality defects are below $10^{-14}$.

|index|position|$s$|$u$|$ss$|$su$|$uu$|waist Gauss|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|2.220446049250313e-13|2.212008354263162e-12|5.551115123125783e-17|2.91896190920439e-10|4.440892098500626e-16|2.220446049250313e-16|8.8695964093298e-14|
|1|8.095951686826197e-11|6.333969945759854e-10|4.440892098500626e-16|5.9367072591243186e-08|1.5543122344752192e-15|4.440892098500626e-16|1.4632406397652176e-11|
|2|3.504974088741619e-13|2.8599900225856345e-12|2.220446049250313e-16|5.674918313047783e-10|4.440892098500626e-16|8.881784197001252e-16|6.00831884245423e-13|
|3|1.2623457834592955e-11|8.895340020131925e-11|2.220446049250313e-16|1.4380235668909336e-08|3.3306690738754696e-16|2.498001805406602e-16|1.9746565493861112e-12|
|4|2.3197399556806886e-10|2.0976447800968856e-09|2.220446049250313e-16|3.0178331122954205e-07|4.440892098500626e-16|4.996003610813204e-16|5.523970170173698e-12|
|5|4.495390726333426e-10|2.5589689811589267e-09|2.220446049250313e-16|8.079541755634523e-07|6.661338147750939e-16|2.220446049250313e-16|5.2155224583572135e-12|

[Six original jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48694864243) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3, CPU PyTorch 2.7.1 and single-threaded BLAS and torch. Untracked spatial-geodesic.npz holds the free coefficients, input selector, knots, stage history, audited metric errors, curvature, determinant, height, mean modulus, diameter, mark, angular changes, waist tests and free tilt bound.

|index|job|stage evaluation counts|bytes|SHA-256|
|---:|---:|---:|---:|---|
|0|149679290337|294/664/869|13045|b1397746c2712b71ee3e332c853b4ef4b72c8b1c28c0f39ca9914c4c01864367|
|1|149679290302|292/659/865|18149|23ae353305c4bffa8bd04a5dc0c9697a4eff2be60fb10b5a3c6b0a3c9dfa3a23|
|2|149679290289|291/661/871|22407|563e67e71b12e1306a187a86f562809f2792b6a623f7b5873b555977dfe45f96|
|3|149679290076|291/660/866|24753|4dfb68450f8ab482d431fce87c9ee1fa222f8584d042d53bcfce3af86d7c237f|
|4|149679290383|291/665/880|18111|4b56037992617b404626b31b0b9e7d39f2f23d696ac744729f2a95fc4ee3067e|
|5|149679290333|292/661/873|31090|5203f1cdc886821f11bda4f7103c9601084ad2e2adf8905d616e3f03ca6955a1|

Input 3 reaches the smallest maximum longitudinal error $.0436088$ and still has maximum shear error above $.0274$. All focal ratios are below $.079$. The largest angular-grid change occurs in the second transverse derivative on input 5, about $8.08\cdot10^{-7}$. There is no accepted closed motion here. Neither the numerical residuals nor R1730 rule out a different completion of the spatial waist.
