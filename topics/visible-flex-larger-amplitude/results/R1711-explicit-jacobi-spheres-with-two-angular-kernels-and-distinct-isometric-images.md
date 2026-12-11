# R1711. Explicit closed spheres with two genuine angular kernels, distinguishable isometric images and an algebraic complementary spectral gap

**Status: proved.** The rotational reference below is an embedded sphere. Its two poles, including the Cartesian bending fields there, have continuous second spatial derivatives. On every open interval of the shape parameter one can realize the primary order two together with each sufficiently large prescribed angular order on one reference. Choosing the second order divisible by four distinguishes the two images of an exact isometric pair. The complementary one-dimensional angular spectra on this same reference have polynomial separation from zero. The size of any geometrically admissible stroke, the whole normal tube at that stroke, and continuation between the images are separate questions.

## The physical reference

Fix an even integer $n\ge2$ and $0<\chi<1$. Write
$$
 \mu=\sqrt{4-3\chi^2},\quad
 g_*=\frac{4n(n+1)}{8n+4+\mu-3\chi},\quad p=\chi g_*,
 \quad \nu=n-g_* .
$$
Here $g_*$ is an exponent. Set $t=\tanh v$, $v\in\mathbb R$. Define the even polynomial $P$ of degree $n$ by $a_0=1$ and
$$
 a_{i+2}=-\frac{(n-i)(n+i+1-2g_*)}{(i+1)(i+2)}a_i,
 \qquad i=0,2,\ldots,n-2,\qquad P(t)=\sum a_i t^i.
$$
Then
$$
 H=\cosh^p v,\qquad G=\cosh^{g_*}v\,P(\tanh v),\qquad
 r=H/G,\qquad z(v)=L\int_0^v G^{-2}(u)\,du
$$
with any $L>0$. Substitution of the recurrence gives
$G''+[\nu(\nu+1)\operatorname{sech}^2 v-g_*^2]G=0$ and $G(0)=1,G'(0)=0$.
The inequality $0<2g_*-n<1$ follows from
$2g_*-n=n(4-\mu+3\chi)/(8n+4+\mu-3\chi)$. In particular $0<\nu<g_*$. The full-line Schrödinger operator with added constant $g_*^2$ is
$$
 (-\partial_v+\nu\tanh v)(\partial_v+\nu\tanh v)+(g_*^2-\nu^2).
$$
If the even solution $G$ had a first zero at $c>0$, its restriction to $[-c,c]$, extended by zero, would contradict strict positivity of this quadratic form by integration by parts. The indicial exponents at infinity for the Cartesian differential equation are $\pm g_*$. If $P(1)=0$ had multiplicity $d\ge1$ then $G\asymp\exp[(g_*-2d)v]$. Substitution forces $g_*-2d=-g_*$, whereas $g_*\in(n/2,n/2+1/2)$ is not integral. Thus $P$ is positive even at both endpoints. In particular $r>0$, $r\to0$ at both ends, and the strictly increasing $z$ has two distinct finite limits. The corresponding surface $X=(r\cos q,r\sin q,z)$ is embedded.

## The full angular equation

Set $d\tau=dv/H^2$, $U=G/H=1/r$, $Q=-U_{\tau\tau}/U$. Then $z_\tau=Lr^2$ and
$$
 Q/H^4=H''/H-G''/G=-b+a\operatorname{sech}^2v,
 \quad b=g_*^2-p^2,\quad
 a=\nu(\nu+1)-p(p-1)=b+g_*(\mu+\chi)/4 .
$$
For an angular order $j\ge2$ the regular infinitesimal bending equation of [R1680](R1680-two-shared-meridian-controls-for-independent-phases.md) is $h_{\tau\tau}+j^2Qh=0$. Directly, in the moving horizontal frame $(e_r,e_q)$, a real field with the cosine phase is
$$
 Y_j=A_j\cos(jq)e_r-\frac{A_j}j\sin(jq)e_q+B_j\cos(jq)e_z,
 \quad A_j=rh,quad LB_j=(U_\tau/U)h-h_\tau/j^2.
$$
One can verify the three symmetric derivatives $dX\cdot dY_j$ vanish by differentiating these expressions and using the scalar equation. Substituting $h=y/H$ reduces it to
$$
 -y''+[K_j^2-\nu_j(\nu_j+1)\operatorname{sech}^2v]y=0,
 \quad K_j^2=j^2 b+p^2,\qquad
 \nu_j(\nu_j+1)=j^2a+p(p-1).
$$
Use the nonnegative root $\nu_j$. An even square-integrable solution exists precisely when $\nu_j-K_j$ is a nonnegative even integer. In that case
$y_j=\operatorname{sech}^{K_j}v\,P_{\nu_j-K_j}^{(K_j,K_j)}(\tanh v)$ up to scalar. This follows by the Jacobi equation on $-1<t<1$ after removing the factor $(1-t^2)^{K_j/2}$. The allowed eigenvalues can also be recovered by successively factoring the one-dimensional Pöschl–Teller operator with $\partial_v+\ell\tanh v$: the bound eigenvalues are $K_j^2-(\nu_j-i)^2$, $0\le i<\nu_j$, and the essential spectrum starts at $K_j^2$. For completeness, descending from the ground state removes one bound state at each step. The remaining parameter eventually belongs to $(-1,0]$, where the potential $-\ell(\ell+1)\operatorname{sech}^2v$ is nonnegative, so there are no omitted eigenvalues below threshold.

The definition of $g_*$ gives $\nu_2=K_2=\mu g_*$ and $y_2=\operatorname{sech}^{\mu g_*}v$. At high $m$ one has, uniformly on compact parameter intervals,
$$
 \nu_m-K_m=m(\sqrt a-\sqrt b)-\tfrac12+O(m^{-1}).
$$
The real analytic function $\sqrt a-\sqrt b$ is nonconstant. At $\chi=0$ its limit is $\sqrt{g_*^2+g_*/2}-g_*<1/4$, while at $\chi=1$ its limit is $\sqrt{g_*/2}>1/2$. Any open interval thus contains two parameters with distinct actions. For each sufficiently large $m$ the intermediate value theorem gives a parameter strictly between them at which $\nu_m-K_m$ is a nonnegative even integer. All expressions are algebraic functions with rational coefficients. Each of these roots can be taken real algebraic: the covering equalities and sign selections are semialgebraic over the real algebraic numbers, and the solutions are isolated unless the analytic function is constant, excluded by the two different endpoint values. In particular $m$ may be required to be divisible by four.

For any such fixed algebraic parameter, let $E$ be a fixed number field containing $a,b,p$. A common denominator clears the coefficients of $K_j^2$ and $(2\nu_j+1)^2$ into its ring of integers for every $j$. For $i<\nu_j$ the number
$2\nu_j+1-2K_j-(2i+1)$ belongs to the extension obtained by adjoining just these two square roots. Its degree over $\mathbb Q$ is at most $4[E:\mathbb Q]$. A fixed integer times this number is an algebraic integer, and each of its conjugates has modulus at most $C(1+j)$ because $0\le i\le Cj$. For a nonzero value its algebraic norm is a nonzero integer. This gives a lower bound $c(1+j)^{-C_E}$ for its absolute value, with constants independent of $i,j$. Multiplication by $(K_j+\nu_j-i)/2$ bounds the distance of every nonzero bound eigenvalue from zero. The essential threshold $K_j^2$ grows quadratically. Exceptional exact zeros must be retained as kernels. This estimate concerns these conjugated scalar spectra and alone supplies no nonlinear right inverse at a moving immersion.

## Cartesian poles and the two images

At the north pole write $s=e^{-v}$. Then $r=c s^{g_*-p}(1+O(s^2))$ and $z_N-z=c' s^{2g_*}(1+O(s^2))$, with positive $c,c'$. The displayed factors multiplying the powers extend real analytically in $s^2$. The same holds after changing to the radial material coordinate $r$, with analytic factors in $r^{2/(g_*-p)}$. For every exact regular mode,
$$
 A_j=y_j/G,\qquad
 LB_j=H[(G'/G)y_j-y_j'/j^2]-(1-j^{-2})H'y_j.
$$
The leading coefficient of $B_j$ at the north pole is nonzero: the endpoint Jacobi value is nonzero and the limiting factor after division by $Hy_j$ is $g_*-p+(K_j+p)/j^2>0$. Thus $B_j$ has leading power
$$
 d_j=(K_j-p)/(g_*-p)>j
$$
as a function of $r$. The inequality follows by squaring $\sqrt{j^2(1-\chi^2)+\chi^2}>j-(j-1)\chi$, whose squared difference is $2j(j-1)\chi(1-\chi)$. The leading exponent of $A_j$ is $(K_j+g_*)/(g_*-p)>d_j+1$. The axis height has exponent $2g_*/(g_*-p)>2$. All these power estimates can be differentiated twice, using their analytic factors. In the Cartesian material disk $(r\cos q,r\sin q)$, derivatives of each angular factor cost at most one power of $r$ per derivative. All perturbed entries therefore have continuous second derivatives at both poles. The horizontal projection has identity differential at each pole.

For fixed nonzero constants $e$ and $\delta$ set
$$
 F_\pm=X\pm e(Y_2+\delta Y_m),\qquad 4\mid m.
$$
Their metrics are identical because the first variation at $X$ is zero. For all sufficiently small $|e|$ they are embedded and have positive reach by $C^2$ openness about the compact embedded reference. The following distinction applies for every amplitude for which both are embedded.

Away from the poles the two images are real analytic. In the actual horizontal polar coordinates $(\rho,\theta)$ about the north pole, their heights have first nonconstant term $\pm c_2\rho^{d_2}\cos(2\theta)$ with $c_2\ne0$. Indeed $\rho/r\to1$, $\theta-q\to0$, the original height exponent $2g_*/(g_*-p)>d_2$, and $d_m>d_2$. One has $2<d_2<4$: the upper inequality follows by squaring $\mu<4-3\chi$ for $0<\chi<1$. This first term cannot occur in a smooth Taylor expansion, including $d_2=3$ since a homogeneous cubic has odd parity. The same applies at the south pole. Thus any putative rigid congruence preserves the unordered pair of poles, which are exactly the nonsmooth image points. Both even profiles have equatorial reflection symmetry. Composing if necessary fixes each pole. The remaining horizontal orthogonal map has $\theta\mapsto\pm\theta+\pi/2$ modulo $\pi$, forced by the leading term just proved.

Every such map takes the entire pure-$2$ surface $X+eY_2$ to $X-eY_2$, by the cosine and sine laws in its explicit frame formula. Compare each full graph to its own pure-$2$ graph at the same horizontal point. The first difference is $\pm c_m\rho^{d_m}\cos(m\theta)$ with $c_m\ne0$. To see this, the extra horizontal shift is $O(r^{(K_m+g_*)/(g_*-p)})$; the pure graph has bounded gradient and invertible horizontal projection near the pole, so its contribution is $o(r^{d_m})$. The explicit vertical term supplies the stated coefficient. For $4\mid m$ all the permitted horizontal maps preserve $\cos(m\theta)$, contradicting the opposite signs. Hence the images are noncongruent. Since the action of rigid motions on two nonempty compact images attains the minimum Hausdorff distance after restricting translations to a bounded set, their image distance modulo the full Euclidean group is positive.

## Physical measurements on this reference

On any symmetric latitude pair $\pm v$, place equal weights on the eight labeled points with $q=0,\pi/2,\pi,3\pi/2$. For the pure primary pair the means vanish, and the centered cross-covariance is diagonal with horizontal entries $(r^2-e^2A_2^2)/2$ and vertical entry $z^2-e^2B_2^2$. The singular-value formula for full orthogonal Procrustes gives the verified lower bound
$$
 2\sqrt{\min(r^2,e^2A_2^2)+\min(z^2,e^2B_2^2)}
$$
for the supremum displacement of all the material. Any strict mark and reach margins on the primary survive a sufficiently small secondary field. For the primary image $D=2\max_{v,C=\pm1}|F_+(v,C)|$: its reflection symmetries give the antipode of each point, and for fixed $v$ its squared distance from the origin is convex quadratic in $C=\cos(2q)$. A positive diagonal $M$ with $(F-\tau N)\cdot MN>0$ and $\tau\sup|S|<1$ gives a sufficient global rolling test. Each offset remains transverse to the expanding flow of $M$, so projects locally diffeomorphically along that flow to a round sphere. Compactness and simple connectivity make each projection one-to-one. Each offset is an outward oriented sphere, and the positive-Jacobian normal map from the open offset slab has degree at most one, hence is injective there. The nearest-point characterization gives reach at least $\tau$.

Numerical angular and meridional grids can screen these last inequalities. Uniform strict margins require bounds on the entire continuum. Even a strict geometry certificate for the pair would leave open the continuous fixed-metric motion between its two images.
