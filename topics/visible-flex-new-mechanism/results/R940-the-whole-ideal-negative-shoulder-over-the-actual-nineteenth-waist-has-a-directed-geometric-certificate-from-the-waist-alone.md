# Full geometric bounds on the ideal negative shoulder from a single closed waist

Let $\Gamma(x)$ be a closed strictly convex horizontal curve parametrized by arclength. Use the [whole periodic Gauss–Codazzi development](R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md) above the open product waist $X(0,x)=\Gamma(x)+h_0e_y$, $X_\ell(0,x)=e_y$. Its metric is $J(\ell)^2dx^2+d\ell^2$, where $z_\ell=J$ and $J^2=1+\lambda^2 z^4/6$. Choose $d=\lambda z$. All estimates below hold throughout the full circle and full interval $0\le z\le Z$.

Use the oriented frame $T=X_x/J$, $V=X_\ell$, and $N$ with signed longitudinal curvature positive at the waist. The earlier positive curvature variables $r,s$ satisfy $1/\kappa_{\max}\le r,s\le M$ as soon as
$$
\kappa_{\min}>J_\ell(Z),\qquad
 M^2[\kappa_{\min}^2-J_\ell(Z)^2]\ge J(Z)^2,\qquad J_\ell=\lambda^2 z^3/3 .
$$
The mixed and meridional second-form entries then satisfy
$$
 m=d(r-s)/(r+s),\qquad n=-2d^2rs/(r+s),\qquad |m|\le d,\qquad |n|\le d^2M .
$$
The two principal curvatures have positive maximum at most $\kappa_{\max}$ and negative magnitude at most $d^2 M$ by the same source. These inequalities apply without knowing any point values of the developed shoulder away from the initial waist.

Put $\beta=\lambda^2 M Z^3/3$ and $\tau=\lambda Z^2/2$. Along a fixed material meridian the intrinsic frame is parallel, so $T_\ell=mN$, $V_\ell=nN$, and $N_\ell=-mT-nV$. Initially $V$ is vertical and $T,N$ are horizontal. Write the horizontal projection as a subscript $h$. Integrating first $|V_h|\le\beta(z)$ and $|T_y|\le\tau(z)$, and then the normal equation, gives
$$
 |N_h-N_{0,h}|\le\delta_N=\tau+\tfrac12\beta^2,\qquad
 |N_y|\le\delta_y=\beta+\tfrac12\tau^2 .
$$
Here $\beta(z)$ and $\tau(z)$ denote the same polynomials evaluated at the current depth. The factors $1/2$ follow by integrating the products of the increasing majorants and their derivatives, using $d\ell=dz/J\le dz$. One more integration of $V_h$ gives
$$
 |X_h-\Gamma_h|\le\delta_X=\lambda^2 M Z^4/12,\qquad
 |X_y|\le |h_0|+Z .
$$
Reversing the sign of the entire normal field gives the same error bounds for the physical outward normal $\nu$ and initial outward normal $\nu_0$.

Fix a diagonal $A=\operatorname{diag}(a_x,a_y,a_z)>0$ and test tube radius $r_0$. Write $A_h=\operatorname{diag}(a_x,a_z)$ and $S_0=\nu_0\cdot A_h(\Gamma_h-r_0\nu_0)$. The exact inward-offset ray support at every developed point over $x$ satisfies
$$
\begin{aligned}
 \nu\cdot A(X-r_0\nu)\ge {}& S_0-\delta_N |A_h(\Gamma_h-2r_0\nu_0)|
       -\delta_X|A_h\nu_0|\\
 &-\|A_h\|\delta_N(\delta_X+r_0\delta_N)
       -a_y\delta_y(|h_0|+Z+r_0\delta_y).
\end{aligned}
$$
This is the exact quadratic expansion in the horizontal normal error followed by the Euclidean triangle inequality. Also $|X|^2\le (|\Gamma_h|+\delta_X)^2+(|h_0|+Z)^2$. Hence a one-dimensional interval cover of $\Gamma$ can certify both signed focal pencils, a centered diameter bound and the complete inner-offset ray support on this two-dimensional strip. Reflection in the waist plane gives the lower shoulder with the same inequalities. For a complete sphere, the free closing caps must pass these tests with the same $A,r_0$ before the global ray theorem applies. This result concerns the mathematical Cauchy solution. A single interpolated position used in a numerical cap has separate derivatives and separate error obligations.


## The actual nineteenth waist

The computation restores the original directed quarter-curve primitive table from run **48111746142**, artifact **16190903387**, archived member SHA-256 **06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98**. Its two horizontal coordinates are outward interval Taylor polynomials with separate remainder bounds for each derivative. For the positive quarter the exact outward unit normal is $(z',-x')$, and the exact signed curvature is $x'z''-z'x''$. Reflections give the other quarters. In each cell the normalized parameter $0\le t\le1$ multiplies the enclosed difference of the true exact endpoints. The archive's polynomial coefficients, endpoint intervals and signed Taylor-jet error budgets enter the inequality without replacing their centers by a nominal curve.

At 192-bit precision the test uses the rational values $\lambda=12/100$, $r_0=952905/1000000$, $\kappa_{\min}\ge3332/10^6$, $M=303$, $|h_0|\le1093/1000$, and $A=2^{-20}\operatorname{diag}(30545,148552,2966631)$. The computed signs are strict on **all 1637 original primitive cells** at both depths, with zero remaining cells. For the larger interval the uniform proof uses $\beta=.1325322$, $\tau=.01215$, $\delta_N<.020933$, $\delta_X<.014910$, and $\delta_y<.132607$. Outward rounding gives the following lower bounds.

| Complete depth interval | Positive focal margin | Negative focal margin | Inner-offset ray support | $(8.9/2)^2-|X|^2$ |
| --- | ---: | ---: | ---: | ---: |
| $0\le z\le.02$ | .00154852597 | .99833691396 | .09266508518 | 1.4386797524 |
| $0\le z\le.45$ | .00154852597 | .15806269305 | .02249183742 | .1729765943 |

The same test proves $\kappa_\Gamma-3332/10^6>1.33243\,10^{-6}$ everywhere. Radius $.952905$ exceeds the construction's $.9529041832074551$. The ideal shoulder's three geometric requirements therefore hold at that latter radius as well. The normal transversality and both focal signs pertain to this open subset of the closed candidate. Global embeddedness, reach and the physical cap connection require the complete closed sphere.

Run **48170127923**, job **147845544091**, trigger **e0855cfe51b19b558cfdaf00c115dbf5615303bb**, finished the original-table test in .491 seconds. The certificate source is commit **05adce81d49e11356bf99a0bf29e4dee1e0c9c52**, blob **b928e8c68e9ee2feccf56c27515961ed0b75804b**. Parameter hash **1d8a44ea4732242a94836508223702fe59a7f6831c0f1abd35a945ec606b6a16**. Artifact **16221653378**, 920 bytes, archive SHA-256 **397085dd3e089ba84801ad8c6d43514537cedc19627e86ebae508568ee735527**. The numerical Gauss–Codazzi grids and Hermite positions enter none of these interval tests.
