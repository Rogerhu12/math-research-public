# R1762. Propagating the moving waist through the true change of curvature type

Keep the whole [R1600 sphere](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md) fixed. In [R1754](R1754-the-frozen-dihedral-endpoints-and-a-pole-constraint.md) and [R1758](R1758-turning-interpolation-with-two-physical-end-conditions.md) two different global fits placed their largest errors at $2.06<x<2.24$. We test whether initial data imposed at the moving waist can propagate into this band at all. This calculation solves for the second form directly, **without** a finite time or transverse expansion at the waist. It includes the purely axial heading of R1758 and rotations of the nearly straight arcs.

## Intrinsic evolution and thickness restrictions

Write $A=\sqrt{G_*},H=F_*/A,D=\sqrt{E_*-H^2}$ for the three given entries. Use an oriented moving frame $T,U,N=T\times U$ with $Y_q=A T$, $Y_x=H T+D U$. With the outward convention,
$$
 T_q=\omega U+n N,\quad U_q=-\omega T+mN,\qquad
 T_x=\alpha U+\beta N,\quad U_x=-\alpha T+\gamma N .
$$
The connection $\omega=(H_q-A_x)/D$, $\alpha=(D_q+H\omega)/A$ is fixed. The two angular variables obey
$$
 \beta=(Hn+Dm)/A,\quad n\gamma-m\beta=KAD,
 \qquad n_x=\beta_q+\alpha m-\omega\gamma,\qquad
 m_x=\gamma_q-\alpha n+\omega\beta .                                      \tag{1}
$$
Here $K$ is the true intrinsic curvature. The equations follow by commuting mixed derivatives of position and frame. They also hold weakly for spatial $C^2$ by the frame structure equations. For smooth fields with $n\ne0$ they are sufficient on any nonsingular finite cylinder developed from a closed waist. The algebraic equations give the missing frame and position compatibilities. Integrate the frame and position in $x$ from the prescribed data. Their errors in the angular equations solve homogeneous linear equations with zero initial values and periodicity is retained by uniqueness. No choice of a terminal curve or translation can repair a bad interior second form of a given development.

The two flux eigenvalues are
$$
  H/A+D m/(An)\ \pm\ D\sqrt{-K}/n .
$$
Indeed the second flux is $Hm/A+(D/A)(m^2+KA^2)/n$. In particular a forward integration in a positive curvature region can be severely unstable. A near-zero $n$ at negative curvature requires checking the **mixed** entry as well. For a bound $C_*$ on absolute principal curvatures put $s=n/A$, $b=m/A$. For $s\ne0$ the full pointwise thickness restriction on the second form is exactly
$$
 |K|\le C_*^2,\qquad C_*|s^2+b^2+K|\le |s|(C_*^2+K).
$$
This follows by writing the trace as $(s^2+b^2+K)/s$ and testing both signs of the characteristic polynomial at $\pm C_*$ with the product bound. At $s=0$ one needs $b^2=-K$ and $|\gamma-Hm/A|/D\le C_*+K/C_*$. At a fixed meridian of a preserved spatial mirror with reversed $q$ one has $b=0$ by symmetry. Then $|s|\ge |K|/C_*$, and the sign stays fixed on every connected open segment of nonzero $K$, even for just spatial $C^2$. This curvature test alone never certifies the full tube.

## Fixed initial curves and their clocks

Write $S=\sin 2q$, $C=\cos 2q$, $c=.498$, $P=\arctan(cS)$, $Q=\arctan(cC)$ in the next formulas only. The angular unit tangent at the waist is horizontal with argument $q+\pi/2+p$, with $U=e_3$. The speed is $\sqrt{1+c^2S^2}$. Its centered primitive is closed by half-turn antisymmetry. It gives $m=0,n=-(1+p_q)$ at the waist. For $y=\cos\phi,z=\sin\phi$ choose

* Cases 0, 1, 2 use $p=yP+d z^2\sin4q$ with $d=0,.156,-.098$ respectively.
* Cases 3 and 4 use $p=yP-dzQ$ with $d=.48,.91$ respectively.
* Case 5 uses $p=\arctan(c\sin(2q-\phi))$.

All start at the genuine R1600 data. All have strictly positive turning on $0\le\phi\le\pi/2$. For cases 3, 4 this follows from Cauchy–Schwarz and $2c<1$. In case 2 use $1-2cy-.392(1-y^2)>0$. For case 1 only $\cos4q<0$ needs a new estimate. Writing $v=|C|\le1/\sqrt2$, the lower bound is
$$
  1-.996yv-.624(1-y^2)(1-2v^2)
  \ge .376+.624 y^2-.996 y/\sqrt2>0 .
$$
The terminal waist respects the adjacent reflection $q\mapsto-q-\pi/2$ since the heading correction reverses. Exact analytic Cauchy realizations respect this reflection by local uniqueness. Indeed (1) is solved for the two $x$ derivatives with analytic coefficients and $n\ne0$ at the waist, so Cauchy–Kowalevski applies, including parameter dependence locally. By compactness of the waist and clock an analytic collar can be used in common. Full continuation would still need both caps, the tube and the reflected reverse to obtain the R1600 motion.

## Finite propagation

Run [the original program](../scripts/r1762-waist-to-elliptic-band.py) with HIGHER_POWER equal to the case number. Compute the coefficients of (1) and the reference frame using the actual first and second derivatives of $X+.332Y_2$ in the orthonormal cylindrical frame. The reference scalar ODE is integrated as in R1758. Subtract its exact solution in (1) and propagate the differences. On $M$ points per half-turn retain the Fourier indices $|j|<M/3$ (material frequencies $2j$) in the initial differences and the two differentiated fluxes and sources. Use classical fourth-order Runge–Kutta with step $1/(8M)$. The three grids vary the spatial cutoff and step together. Stop a stage on a sampled principal magnitude above $3.16$, on $\max n>-10^{-5}$, on nonfinite diagnostics or at $x=6$. The threshold is deliberately generous given the original diameter estimate $3.22287968$ from the antipodal pair at $x=3.3125,q=0$.

The actual metric audit uses step $.0025$ in $x$ to 4 and $M=384$. The first sampled positive maximum of $K$ after the negative region is at $1.695$, the first positive minimum at $1.905$. At $x=1.75$ the range is approximately $[-.369,.081]$. At $2.0675,2.1,2.2325$ the respective sampled ranges are $[.402,.645],[.482,.712],[.809,.993]$ to displayed precision. Thus the two previous error peaks lie beyond the end of the sampled change, inside the positive region.

Clock indices 0 through 5 are $\phi/(\pi/2)=.1,.25,.5,.75,.9,1$. The first three observations are the stopping abscissae. Then come the finest-grid peak principal magnitude, its angle, the largest signed $n$ on that ring and the true $K$ at the peak. Decimals are shortened toward zero.

|case|clock|96|192|384|peak|angle|max $n$|$K$|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|0.3320312|1.8209635|1.7783203|3.8973459|1.5707963|-0.035932|0.1243730|
|0|1|0.5638020|0.9427083|1.7955729|3.4380174|1.6198837|-0.059104|0.1484010|
|0|2|0.8958333|0.8951822|0.8948567|3.1609006|1.5707963|-0.073086|-0.226299|
|0|3|1.8723958|1.8684895|1.8665364|3.1603401|1.5871587|-0.099385|0.2687025|
|0|4|1.921875|1.9192708|1.90625|3.2227983|1.5871587|-0.122655|0.3380530|
|0|5|1.9856770|1.9908854|1.9707031|3.2503723|0.0163624|-0.163336|0.4559290|
|1|0|0.3710937|0.9453125|1.7994791|3.2220459|1.6607898|-0.051819|0.1471536|
|1|1|0.5833333|0.5846354|0.5843098|3.1602283|1.5707963|-0.025197|-0.079130|
|1|2|1.2278645|1.2272135|1.2268880|3.1618813|1.5707963|-0.125855|-0.379450|
|1|3|1.7994791|1.7864583|1.7861328|3.1618460|0.7690357|-0.212148|-0.281667|
|1|4|0.3541666|0.3515625|0.3512369|3.1602985|2.3398320|-0.463596|-1.316537|
|1|5|0.3320312|0.3313802|0.3313802|3.1605536|0.7853981|-0.444987|-1.258680|
|2|0|1.9518229|1.8417968|1.7832031|3.7860308|1.5871587|-0.054848|0.1316655|
|2|1|0.4609375|1.8092447|1.7734375|3.4907558|1.6035212|-0.038839|0.1152628|
|2|2|1.84375|1.8177083|1.7965494|3.2090765|1.5707963|-0.053885|0.1531780|
|2|3|1.9231770|1.8886718|1.8942057|3.4185719|0.0|-0.106150|0.3170516|
|2|4|1.9440104|1.9388020|1.9270833|3.2743535|0.0|-0.131934|0.3757284|
|2|5|1.9947916|1.9882812|1.9713541|3.1920765|0.0|-0.180004|0.4574163|
|3|0|0.375|1.8105468|1.7639973|3.4838066|1.5298901|-0.032372|0.0997731|
|3|1|0.4700520|0.8723958|1.7633463|3.5179024|1.5298901|-0.031852|0.0987685|
|3|2|0.8268229|0.8261718|0.8261718|3.1601851|1.7180584|-0.024714|-0.326993|
|3|3|1.7213541|1.7239583|1.7242838|3.1762377|1.8162332|-0.032631|-0.046669|
|3|4|1.7799479|1.7727864|1.7724609|3.1614260|2.3561944|-0.106378|-0.315068|
|3|5|1.7890625|1.7858072|1.7854817|3.1620633|2.3561944|-0.216766|-0.283780|
|4|0|0.1614583|0.3984375|0.3955078|3.1606659|1.9634954|-0.005672|-0.862356|
|4|1|0.2708333|0.265625|0.2652994|3361.0094|1.6280649|-7.648183701209135e-05|-0.030483|
|4|2|0.2018229|0.2011718|0.2008463|3.1628528|2.1107575|-0.153501|-0.570951|
|4|3|0.1484375|0.1477864|0.1477864|3.1628700|2.2498384|-0.136673|-0.394455|
|4|4|0.1302083|0.1302083|0.1298828|3.1650364|2.3152883|-0.113137|-0.321406|
|4|5|0.1263020|0.1263020|0.1263020|3.1676801|2.3561944|-0.108213|-0.306840|
|5|0|0.0911458|0.0846354|0.0797526|1.9914082|0.0572686|1.3252189398745007e-05|-0.003527|
|5|1|0.09375|0.0878906|0.0852864|6.6779422|1.7016960|-7.09018238449835e-05|-0.015365|
|5|2|0.0755208|0.0878906|0.0878906|3.1667199|2.0780326|-0.004717|-0.124774|
|5|3|0.0638020|0.0664062|0.0683593|3.1648253|2.2089323|-0.010658|-0.090590|
|5|4|0.0625|0.0631510|0.0634765|3.1679651|2.2989258|-0.011526|-0.082316|
|5|5|0.0625|0.0611979|0.0625|3.1607693|2.3561944|-0.012418|-0.080533|

No trial cleared the band. In case 0 clock 2 the principal limit is crossed at $x$ near $.895$ on all three grids, in negative curvature at a mirror. Case 1 terminal crosses near $.3314$ and case 4 terminal near $.1263$. In contrast case 2 reaches the first change of type at every sampled clock on the fine grid. This makes a negative fourth harmonic a useful direction for a two-sided solve. The nonconvergence of some coarse events, the small denominators and the instability after type change preclude interpreting these stopping abscissae as impossibility theorems. In particular the huge transient at case 4 clock 1 is not a reliable curvature value. A zero of $n$ alone need not be a geometric singularity.

[Six jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48700862810) used Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded BLAS. Untracked cauchy-waist.npz contains the case, reference band, all event records and ring histories every $1/64$ in $x$ while active.

|case|job|bytes|SHA-256|
|---:|---:|---:|---|
|0|149699810219|176694|6579d5acb40afb434a444624adc8befc5e1158a8fa24d8b9e4e7e9c710ead497|
|1|149699809882|136166|854ee383b71c366fa8eedca918f648f04270348d756161b1691958ed16af02a6|
|2|149699810410|195938|b4f27c66c0bf474d1de41ffac045c73d02d3f4e7fff34055159152f42e90f7a6|
|3|149699810232|171488|2fccb6bd88676f0af4aeb036151eba43c829e0a1031f957c341e9103c1eeac9f|
|4|149699810233|92079|9c08060877f7dd90cde5bc1bbc69d8851fab9ea9869694ab8d9d67ab16faf27e|
|5|149699810245|83903|2acb7904051a36931953a6c7f8e7c6429ba7809a1f09faa9e9dd7800b5f6c374|
