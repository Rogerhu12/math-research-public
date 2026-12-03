# R374. A closed physical oscillator reference and its complete resonant jets

**An independent actual closed reference, not a finite flexible solution.** The Liouville oscillator here is realized by an explicit embedded closed $C^2$ surface and a $C^2$ physical rotational metric, including both poles. All planar-waist resonant angular modes are computed on that complete surface. Their infinite sum has actual constant curvature-radius variation on open waist arcs. The lowest mode $n=2$ is allowed in this first-order result. A separate second-order construction below removes that one mode to obtain a convenient stronger polar decay; it is stated only for that modified variant.

Neither the linear bending nor the quadratic jet satisfies the full nonlinear isometry equations at a nonzero amplitude. This route must construct a complete nonlinear stationary object and prove its own finite held, grip and reach estimates; it does not inherit the geometry of R351 or of the macroscopic belt.


Put $q(t)=1/2-t^2$ and let $w_0''+q w_0=0$, $w_0(0)=1$, $w_0'(0)=0$. Define the physical radius and height by
$$
 r(t)=1/w_0(t),\qquad y(t)=\int_0^t w_0(s)^{-2}\,ds .
$$
Revolve $(r(t),y(t))$ about the height axis, closing at the two limits $t=\pm\infty$. This is an embedded $C^2$ sphere with a $C^2$ rotational metric, smooth away from its two flat points. On this *actual* reference every global mode with planar-waist even meridian symmetry and angular frequency $n=8j+2$, $j\ge0$, has an exact infinitesimal isometric displacement. In fact these are all nonrigid frequencies $n\ge2$ with that symmetry. The linear equations apply at every meridian radius and at both poles. There is a real sum with precisely prescribed constant curvature-radius variations on two open waist arcs and explicit polynomial upper and lower Fourier bounds on its full resonant tail. This is an infinitesimal theorem.

## Physical geometry of the two poles

An integral representation useful without a choice of a special-function normalization is
$$
 w_0(t)=c e^{-t^2/2}\int_0^1 e^{t^2 x}x^{-7/8}(1-x)^{-5/8}\,dx ,
$$
where $c$ makes $w_0(0)=1$. Indeed setting $z=t^2$, substitution in the ODE gives Kummer's equation $zU''+(1/2-z)U'-(1/8)U=0$ for $w_0=e^{-z/2}U(z)$; integration by parts verifies this beta integral. Hence $w_0>0$ and, as $t\to+\infty$,
$$
 w_0=C e^{t^2/2}t^{-3/4}(1+O(t^{-2})),\qquad
 w_0'/w_0=t-3/(4t)+O(t^{-3}).
$$
These expansions may be differentiated to any fixed order: split the integral at $x=1/2$, expand the smooth factor at $x=1$, and use $v=t^2(1-x)$ with its exponential tail (or apply the exact ODE to the differentiated initial asymptotics). By evenness the lower end is the reflection. The finite height $y_\infty-y\sim r^2/(2t)$ and $dy/dr=-r/(w_0'/w_0)$ show that the graph at the pole is regular. Its radial first derivative is $O(r/t)$ and its radial second derivative is $O(1/t)$, so its Hessian tends to zero. More explicitly $(dy/dr)^2/r^2=L(r)=O(t^{-2})$, with $rL'=O(t^{-4})$, $r^2L''=O(t^{-4})$ by the expansions. The Cartesian metric $\delta_{ij}+x_i x_j L(r)$ extends $C^2$. The strictly increasing height and positive radius away from the poles prove embedding. In world height the exact coefficient $r_{yy}/r=(1/2-t^2)w_0^4$ changes sign at the two simple turns $t=\pm1/\sqrt2$.

## The full global linear operator

Use the cylindrical basis $e_r,e_\theta,e_z$ and write a variation $u e_r+v e_\theta+w e_z$ of $(r(y)e_r,y)$. Its three strain rows vanish if and only if
$$
 u+v_\theta=0,\qquad r_y u_y+w_y=0,\qquad
 r v_y+r_y(u_\theta-v)+w_\theta=0 .
$$
For one positive Fourier coefficient $v=V_n(y)e^{in\theta}$ these give
$$
 u=-in V_ne^{in\theta},\qquad
 w=-[r(V_n)_y+(n^2-1)r_y V_n]e^{in\theta}/(in),\qquad
 r(V_n)_{yy}+(n^2-1)r_{yy}V_n=0 .
$$
Write $V_n=W_n/w_0$. The physical derivative is $(V_n)_y=w_0W_n'-w_0'W_n$, while $r_y=-w_0'$. Thus the scalar equation becomes exactly
$$
 W_n''+n^2(1/2-t^2)W_n=0 .
$$
To keep the waist planar under the infinitesimal motion, choose $W_n'(0)=0$ for $n\ge2$. Any growing solution at a pole would make $V_n$ unbounded there for $n>1$. Scaling $x=\sqrt n\,t$ identifies the two-sided decaying eigenfunctions with the usual oscillator $-D_x^2+x^2$, whose eigenvalues are $2l+1$; $W_n'(0)=0$ selects even $l$. Consequently $n/2=4j+1$, precisely $n=8j+2$. Normalizing the waist value to one gives
$$
 W_n=e^{-nt^2/2}H_{2j}(\sqrt n\,t)/H_{2j}(0).
$$
For completeness, the oscillator spectrum used here follows from the factorization $-D_x^2+x^2=(-D_x+x)(D_x+x)+1$. Its quadratic form has compact inclusion into $L^2$: Rellich handles a bounded interval and the $x^2$ term bounds both tails. Thus its self-adjoint realization has discrete spectrum. Applying $D_x+x$ lowers a nonzero eigenstate by two until its squared norm, equal to the previous energy minus one, forces termination at the Gaussian ground state. The raising operator generates the Hermite states with energies $2l+1$ and parity $(-1)^l$. This proves the complete frequency list and the gap used below, rather than checking only selected explicit modes.

The real field is the conjugate Fourier sum. $W_n$ is even, $w$ is odd in $t$, as required for the reflected planar waist.

At $t=0$ the reference waist is the unit circle and its material angular speed is one. A planar strain-free variation has tangent variation $-(v_{\theta\theta}+v)e_r$, so its normal angle variation is $v_{\theta\theta}+v$. Thus the waist curvature variation is $v_{\theta\theta\theta}+v_\theta$, and the curvature-radius variation has the opposite sign. To prescribe its nonzero Fourier coefficients $f_n$ take $V_n(0)=-f_n/[in(1-n^2)]$.

## Pole and sum regularity, including the first resonance

Write $w$ for the vertical variation. The above expression simplifies to
$$
 w=-[W_n'-n^2(w_0'/w_0)W_n]e^{in\theta}/(in).
$$
For $n=2$, $W_2=e^{-t^2}$; in the Cartesian radial coordinate $w$ and its first two radial derivatives are $O(r^{2-j}t^{-1/2})$ for $j=0,1,2$, respectively. Indeed $e^{-t^2}=O(r^2t^{-3/2})$, the coefficient in brackets is $O(t e^{-t^2})$, and $d/dr=-(r(w_0'/w_0))^{-1}d/dt$. The extra angular factors in Cartesian differentiation cost only $r^{-1}$ or $r^{-2}$. The horizontal variation has order $r^3t^{-3/2}$ and its first two radial derivatives cost at most the same corresponding powers of $r^{-1}$. The entire first-resonance vector field is $C^2$ at the poles with vanishing two-jet of displacement there.

There are uniform bounds polynomial in $n$ for every fixed finite number of $t$ and angular derivatives on $|t|\le4$. For example normalize the Hermite function in $L^2(dx)$, use that its value at zero for degree $2j$ has absolute value bounded below by $c(j+1)^{-1/4}$ (the exact value is $\pi^{-1/4}\sqrt{(2j)!}/(2^j j!)$), and use the oscillator creation/annihilation relations. Each derivative in $x$ costs $O(\sqrt{j+1})$ in $L^2$, and a one-dimensional $H^1$ bound gives the sup norm for each such derivative. Scaling $x=\sqrt n\,t$ and the normalizing value adds only powers of $n$. In this compact part the radial-height coordinates are regular and the smooth-frame physical multipliers are bounded.

For $n\ge10$, $|t|\ge4$ there is a direct estimate uniform through each actual pole. The normalized Hermite polynomial has the coefficient bound
$$
 |H_{2j}(x)/H_{2j}(0)|\le
 \sum_{l=0}^j\frac{j!}{(j-l)!}\frac{(2|x|)^{2l}}{(2l)!}
 \le\exp(2\sqrt j\,|x|).
$$
Differentiating this polynomial bound termwise at $x=\sqrt n t$ costs at most $(2\sqrt{jn})^k$ for $k$ derivatives in $t$. Combined with the Gaussian, $W_n$ and its first $k$ derivatives are bounded by $C_k n^{k}(1+|t|)^k e^{-nt^2/4}$ since $2\sqrt{jn}\le n/\sqrt2$ and $|t|\ge4$. The finitely many Cartesian derivatives needed for the full two-jet of the vertical component cost at most $C n^{k'}(1+|t|)^{k'} r^{-2}$ in the physical reconstruction and differentiation, for some fixed $k'$; the horizontal components have the extra factor $r$. As $r^{-2}=O(e^{t^2}(1+|t|)^{-3/2})$ and $n\ge10$, the resulting $C^2$ tails decay uniformly at the poles and have at most polynomial $n$-growth on the closed surface. For instance one may bound all second derivatives by $C(1+n)^8$ globally using the Hermite $H^1$ estimates on $|t|\le4$ (only three $t$ derivatives of $W_n$ are needed). Any coefficient sequence with $\sum (1+n)^8|V_n(0)|<\infty$ gives an actual $C^2$ vector field on the closed surface with zero linearized metric in every chart, including the poles by continuity. Arbitrarily many additional angular derivatives can be bought by additional powers in the coefficient summability.

## A real full resonant tail with exact constant arcs and polynomial bounds

Take the Schwarz–Christoffel primitive
$$
 B(z)=\int_0^z(1-\zeta^4)^{-1/2}\,d\zeta
     =\sum_{j\ge0}\frac{\binom{2j}{j}}{4^j(4j+1)}z^{4j+1}
$$
on the unit disk. The boundary is a square with vertices $B(1),iB(1),-B(1),-iB(1)$: on the open first quadrant arc $z=e^{it}$ the argument of $izB'(z)$ is $3\pi/4$, and the other arcs follow by multiplication by $i$. The finite endpoints follow from the square-root singularity. The scalar
$$
 f_0(\theta)=\Re[e^{-i\pi/4}B(e^{i(2\theta+\pi/4)})]
$$
is real, even, of period $\pi$. It is constant with opposite signs on two open normal-angle arcs per half-period, each of width $\pi/4$, with the other two arcs interpolating. Its positive Fourier support is exactly $n=8j+2$ and $|(f_0)_n|\asymp (1+n)^{-3/2}$ there by the displayed binomial coefficient. The complex conjugates furnish its negative frequencies.

Convolve $m$ times with the even circle box of integral one and halfwidth $d=\pi/2^k$, where $m$ is any sufficiently large fixed integer, $k$ is chosen so $2md<\pi/4$, and $k\ge3$. The known Fourier multiplier is $(\sin(nd)/(nd))^m$. For every resonant $n=8j+2$ one has $|\sin(nd)|\ge\sin(2d)>0$, because $n$ is twice an odd integer whereas $2^k$ is divisible by eight. The resulting $f$ has actual constant arcs of width at least $\pi/4-2md$ and
$$
 c_{k,m}(1+n)^{-m-3/2}\le |f_n|\le C_{k,m}(1+n)^{-m-3/2}
 \quad(n=8j+2).
$$
It has any required *fixed* finite smoothness by choosing $m$, and its exact displacement obtained above has the requisite full $C^2$ sum bound, e.g. for $m=12$. One can alternatively remove only the lowest resonance by replacing $f$ with $(1+\partial_\theta^2/4)f$: the two constant arcs and their values persist, $f_2=0$, and the remaining resonant coefficients again have polynomial two-sided bounds, with two fewer powers of decay. With this choice all first-order polar shape perturbations decay more rapidly than the rotational reference curvature.

The constructed object is an actual closed *reference* and a global infinitesimal deformation with constant curvature-radius variations on open arcs of its material waist. It does not establish a finite isometry, finite-amplitude welding, a finite gripped path, or the target held displacement. In particular choosing the size of the infinitesimal vector field does not turn its finite linear extrapolation into an exact isometry.


## A separate full quadratic jet after removing the lowest resonance

Use the actual reference $F=(r(y)e_r,y)$ of the oscillator theorem, $r=1/w_0(t)$, $dy/dt=r^2$, $q=1/2-t^2$, and its actual real infinitesimal bending $Z$. Choose a sufficiently high fixed box-smoothing order, for example $m=100$, and apply $1+\partial_\theta^2/4$ to the prescribed curvature-radius variation. Thus the lowest nonzero positive frequency is at least ten, the higher resonances are $8j+2$, and the exact two open constant-curvature-variation arcs remain intact. There is a global real $C^3$ field $Z_2$ on the reference such that
$$
 X_\epsilon=F+\epsilon Z+\epsilon^2 Z_2
$$
has a rotationally invariant first fundamental form through order two on the whole closed sphere. The angularly varying coefficient at order two vanishes exactly, including at the poles. This is a finite jet of static candidates. The metric at higher orders and a finite stationary sector are unproved.

In complex Fourier coefficients the equations for an inhomogeneous displacement $(u,v,w)$ in the cylindrical frame with required rows $(A,B,D)$ are
$$
 r_yu_y+w_y=A,\quad r v_y+r_y(u_\theta-v)+w_\theta=B,\quad
 u+v_\theta=D .
$$
Set $A=-|Z_y|^2/2$, $B=-Z_y\cdot Z_\theta$, $D=-|Z_\theta|^2/(2r)$ and take only their nonmean angular parts in these equations. The mean tensor is allowed as the second variation of the freely chosen radial metric. All nonmean input frequencies are divisible by four, by the resonant support and cancellation of rotating-frame factors in dot products. The reflected angular parity of the real displacement ($u,w$ even and $v$ odd) makes the mixed mean strain zero. For every positive active frequency $n$ elimination gives
$$
 u_n=D_n-in V_n,\quad
 w_n=[B_n-r(V_n)_y-r_y(inD_n+(n^2-1)V_n)]/(in),
$$
$$
 r(V_n)_{yy}+(n^2-1)r_{yy}V_n=(B_n)_y-in(A_n+r_{yy}D_n).
$$
Write $V_n=W_n/w_0$ and $P_n=[(B_n)_y-in(A_n+r_{yy}D_n)]/w_0^2$. The full equation is $W_n''+n^2 q W_n=P_n$ on the real line. Its forcing is even by the waist reflection. For $n$ divisible by four, $n/2$ is an even integer at distance at least one from every harmonic oscillator eigenvalue $2l+1$. After the change $x=\sqrt n\,t$, the self-adjoint $L^2$ inverse on the line therefore exists and has norm at most $1/n$. It yields an even, two-sided decaying solution. Take the negative angular coefficients by conjugacy and the mean displacement zero. This is a full solution of all nonmean rows to second order.

Here are bounds justifying curvature regularity and closure of the infinite sum. On compact $|t|\le4$ all needed derivatives of $Z$ in the physical smooth coordinates are uniformly bounded, with many angular derivatives to spare because the box smoothing order is fixed at 100. In particular one can take twenty angular derivatives and five $t$ derivatives of $Z$ with an absolutely convergent series, using the polynomial compact Hermite bounds. On $|t|\ge4$, $Z$ and its $t,\theta$ derivatives of those same orders are bounded by $C(1+|t|)^k e^{-5t^2/2}$. This follows from the uniform normalized Hermite coefficient estimate of the reference theorem with $n\ge10$ and the exponentially summable higher frequencies there. The constants may depend on the finitely specified derivative orders. In physical $y$ a differentiation costs the operator $r^{-2}\partial_t$; $r^{-1}=O(e^{t^2/2}(1+t)^{-3/4})$ and $r_{yy}=q w_0^3$. Thus $A$ costs at most a polynomial times $e^{-3t^2}$, $B$ a polynomial times $e^{-4t^2}$, and $D$ a polynomial times $e^{-9t^2/2}$. After forming $P$ the resulting bound is a polynomial times $e^{-4t^2}$, with the same Gaussian exponent for several $t$ derivatives or fixed angular derivatives, lowering the available orders accordingly. In particular $|\partial_t^j P_n|\le C(1+n)^{-15} e^{-3t^2}$ on the tails for $0\le j\le2$. Similar $n$ decay holds on the compact middle interval. These powers are chosen well below the available smoothness.

The $L^2$ inverse estimate and its energy identity bound $\|W_n'\|_2$ by $C\|P_n\|_2$. One-dimensional Sobolev embedding bounds $|W_n(\pm4)|$ uniformly by $C(1+n)^{-15}$. For $|t|\ge4$ compare the real and imaginary parts with multiples of $\Psi=e^{-1.7(t^2-16)}$. Indeed
$$
 [-\partial_t^2+n^2(t^2-1/2)]\Psi
 =[(n^2-4(1.7)^2)t^2+3.4-n^2/2]\Psi\ge \Psi
$$
for $n\ge4$. Since $W_n\in H^1(\mathbb R)$ tends to zero at infinity, the scalar maximum principle gives $|W_n|\le C(1+n)^{-15}\Psi$ on both tails. The ODE bounds its second derivative there by the same Gaussian times a polynomial in $t,n$. The first derivative can be integrated from infinity as $W_n''$ is integrable and $W_n'$ then has limit zero. Differentiate the ODE to fourth order using the previous source bounds. On the compact middle interval the same derivative orders cost at most the corresponding polynomial powers of $n$ by Sobolev embedding and the ODE.

In the physical reconstruction,
$$
 w_n=(B_n-in r_yD_n)/(in)-[W_n'-n^2(w_0'/w_0)W_n]/(in).
$$
On each polar graph three Cartesian differentiations cost at most $r^{-3}$ times fixed polynomial powers in $1+|t|$ and $n$, since $r\partial_r=-(w_0'/w_0)^{-1}\partial_t$ there. Even this weight is $O(e^{1.5t^2}(1+|t|)^k)$, leaving exponential decay of the physical three-jet; the directly known $B,D$ terms decay faster. The $n^{-15}$ envelope absorbs the at-most-four ODE-derivative powers, three angular derivative powers, and the finite frame and reconstruction powers (one may also take a larger envelope from the chosen $m=100$). All resulting Cartesian series converge uniformly through the poles with zero three-jet limits for $Z_2$. The first-order field with $n_\min\ge10$ likewise is $C^3$. Thus the mean correction of the first fundamental form is $C^2$ in ordinary polar Cartesian coordinates: the quadratic $dZ\cdot dZ$ is $C^2$, and all terms involving the less regular reference graph derivative have an extra uniformly exponentially decaying pole jet as just established. Alternatively its mean equals the rotational average of the known $C^2$ quadratic coefficient, computed in the full charts and pulled back by the smooth material rotations. On the compact domain $X_\epsilon$ remains embedded for sufficiently small $\epsilon$ by $C^1$ openness. Exact radiality has only been established through coefficient two, so this does not establish a finite exact flex.
