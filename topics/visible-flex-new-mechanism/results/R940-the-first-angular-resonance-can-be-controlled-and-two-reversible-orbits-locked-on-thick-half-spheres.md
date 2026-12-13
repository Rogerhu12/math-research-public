# The first angular resonance can be controlled and two reversible orbits locked on thick half spheres

**Proved.** In the [characteristic return problem](R940-the-negative-belt-has-a-nonzero-quadratic-phase-drift-and-a-separate-control-for-the-rotation-number.md), the original values $b_0=1.65,\ q=2.20$ give a genuine fourth-order nonconstant obstruction. Even after correcting the scalar optical length to lock the rotation number near $\beta_0=\pi/8$, the whole return cannot have fourth power equal to translation by $\pi$ on the normalized small branch. The coefficient of $\cos(8\theta)$ in the fourth-order term of the one-return displacement in the coordinates below lies between $-.003879640$ and $-.003879638$.

Change to $b_0=1$ and allow $1.75\le q\le1.90$. For every $N\ge8$ and $|e|\le c N^{-11/10}$ with a sufficiently small uniform $c$, there are choices of $q$, optical length $\beta$, cone length $X$, and input coefficients through frequency $2N$ with all of the following properties.

* The full nonlinear half sphere is exactly isometric to the indicated reference half. Its first $N$ waist equations hold exactly, with $a_2=e$ and all inputs above $2N$ zero.
* The characteristic return $\mathscr R$ on the circle of length $\pi$ has two distinct four-cycles. One passes through zero and the other through a point $\xi$ near $\pi/8$ satisfying $\mathscr R(-\xi)=\xi$. The fourth iterate has derivative exactly one on both cycles.
* In the original material angle, uniformly for every fixed $C^k$ norm,
$$
                \mathscr R^4(\theta)=\theta+\pi+O_k(e^8).                 \tag{1}
$$
* The matching tail is bounded by $C_k |e|\exp(-N)$. The [same fixed equatorial repair](R940-the-full-half-sphere-exactly-matches-any-first-N-waist-modes-and-closes-with-an-exponential-tail.md) gives a $C^2$ sphere of diameter below $3.8$ and reach at least $.45$ whose angular motion has marked displacement at least $.90|e|$ and relative metric error at most $C|e|\exp(-N)$.

The two cycles and (1) concern the actual half solution before this repair. No assumption that the whole return is a finite-order map is used. The first possible remaining nonconstant resonance in the argument is the sixteenth frequency. The amplitude restriction still shrinks with $N$ and the angular motion has constant image.

## The alternative interval of reference profiles

Take the [same equations for the reference shape](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md) with the changed $b_0,q$ above, $w=10^{-5}$ and $x_a=\beta/b_0-4w/5$. Take $|\beta-\pi/8|\le\kappa/N$ with $\kappa<10^{-7}$. At mode two, the initial values at $x_a$ are now $\cos(2x_a),-2\sin(2x_a)$. The same ramp estimates there give
$$
        .7070<A_*<.7072,\qquad
        1.4140<-Y'(x_b)<1.4145,\qquad
            2q-4q^2w\le\mu_2\le2q
$$
for $Y''=4B Y,\ Y(0)=1,\ Y'(0)=0,\ A_*=Y(x_b)$. Hence $.213<X_*<.238$ for the mode-two length $A_*/(-Y'(x_b))-1/\mu_2$. Take $X$ in that same open interval. The bounds hold with a uniform positive margin for $X_*$.

Here are explicit shape bounds. At the first ramp $f=\cos x_a$, $p=-\sin x_a$, $z=\tan x_a$. During either ramp the absolute changes in $p,f$ are below $4w,w$, respectively, by $p'=Bf$, $|p|<1$, $0<f\le1$, with these last two inequalities preserved by the estimates. In the cone $p$ is constant. On that part of length $X$ the height increment is $X/(f(x_b) f(x_c))$ by exact integration. This gives
$$
   .832<f_d<.843,\qquad .382<v_d=-p_d<.384,\qquad 0<z_d<.726.
$$
The ellipsoid with $L=(f_d^2-v_d^2/q^2)^{-1/2}$, $M=L^2/q$ has
$$
       1.22<L<1.247,\quad M<.89,\quad
       z_c^*=z_d+v_d M/(q f_d)<.962 .
$$
Thus its outer distance from the origin is at most
$\sqrt{L^2+(z_c^*)^2/(1-(L/q)^2)}<1.86$.
Below it one can use $\sqrt{.832^{-2}+.726^2}$. The maximum of the absolute meridian and angular rates on the ellipsoid is $q^2/L^3<2$. Below the positive ramp both rates are at most one in absolute value, and on that ramp use $q^2(.843)^3/(1+.382^2)^{3/2}<2$ for the meridian rate and $f<1$ for the other. The strictly nested signed normal layers of the reference proof therefore give reach at least $.48$.

For the higher-mode gap, the lag proof on the square-root ramp is unchanged. In its notation $\eta(w)=4jw/5$. For $\eta(w)\ge1$ the same lower and upper bounds $.012,.278$ apply, since $1/X$ and hence the slope bound used at $\eta=1$ is smaller. For $\eta(w)\le1$ formula (10) there gives a lower bound $5\cdot10^{-6}$ at all $j\ge4$ (minimize the concave cubic on the closed interval). The upper bound from (11) is
$$
               1/6+\arctan\big(q/(1+.213j q)\big),
$$
less than $.81$ at $j\ge4$ and less than $.54$ at $j\ge10$. Use the same residues of $j\pi/8$ as in that proof, and $|j(\beta-\pi/8)|\le2\kappa$ through $2N$. This gives a uniform gap for every higher mode used in the finite equations. At the central $\beta_0$ there is no cutoff in this gap.

We spell out why the nonlinear estimates persist with changed constants. Only existence of fixed uniform small balls is needed here.

1. In the [ellipsoid solution](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md), $d,\gamma$ and $(d-d_0)/y,(\gamma-d_0)/y$ are uniformly bounded from the displayed shape bounds and their polynomial formulas, with $d_0$ bounded away from zero. The subtracted quotient estimate (8) there is $O(r^2)$ on the same type of radius $r$ ball, Lipschitz $O(r)$. The radial integral factors multiplying its $\|\cdot\|_1$ norm are uniformly bounded since the factors linear in $j$ are divided by the radial exponents after integration. In particular for the negative coefficient at $j\ge4$ the denominator is $j-3$, and the second mode and mean have separate bounded integrals. This gives the same analytic contraction after decreasing the radii.
2. In the [cone estimates](R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) the Green proof still has $\mu L_{\rm strip}=1+w/X<1.001$, $\mu=1/X>q$, and $d_j\le q+\mu/2<5$. Inequalities (5) through (7) use only these bounds, positivity and the same shape of the ramp. In (8) through (10) all coefficient bounds can be replaced by uniform finite bounds since $\mu,q$ and their reciprocals are bounded and $pf,g=1+p^2$ are bounded. The terms beyond the linear input are quadratic with Lipschitz bound $O(r)$ in that same weighted norm, including the just established pole map. Cone rescaling relative to $X_*$ handles complex $X$ as in the finite proof.
3. On the [negative belt](R940-a-whole-nonlinear-isometric-half-sphere-and-the-single-waist-equation-with-sharp-linear-order.md) the length is now below $.394$. The linear energy inequality (4) is unchanged. The bound on $D_h$ is $O(r)$ with Lipschitz constant $O(1)$ by its integral on this bounded interval. Keep $d_j=\sqrt{-B+16/j^2}$, use $\rho(t)=\rho-C_0 r t$ and choose $C_0$ large enough. In (5) there the derivative terms divided by $j$ are bounded by $C r^2$, Lipschitz $C r$, by the same angular weight inequalities and $|B|/d_j\le1$. Their integration factor is now at most $\exp(.788)/(C_0 r)$. All other terms, including the mean derivative product with opposite indices, are $O(r^2)$, Lipschitz $O(r)$ before integration. Hence with $C_0$ fixed and then $r$ small and input bounded by a sufficiently small constant times $r$, the contraction holds and at width one it leaves width above $.9$.
4. These bounds prove the two analytic estimates of the finite matching proof by taking $r=r_0/N$ and $r=r_0$ respectively. The norm ratio from the negative ramp has the same power $-1/10$ by its scalar equation, with $\lambda_j/(jb_0)\le q/b_0$ bounded. Its derivative bound under complex variation of $X$ and the real gap just proved give the third estimate there through $2N$. Mode two remains transverse by the same transfer matrix argument. Compactness of the parameter intervals permits all neighborhoods and constants to be taken uniform. Thus the finite iteration, uniform jets and tail estimates of the two preceding results apply. The repaired sphere is uniformly $C^2$ close to the reference family as $c$ decreases. The same normal layer and first-variation proofs give the stated strict geometric bounds and marked displacement, since $A_*<.7072$.

## Isolating the first missing equation for the angle changes

Use $\epsilon=e/A_*$ and the two lifts $C_\pm$ of the preceding characteristic proof. For $|\beta-\beta_0|$ small normalize the positive map by two odd diffeomorphisms as follows, with all remainders uniform in (say) $C^2$ and also in any fixed angular $C^k$ norm:
$$
    \psi(C_+(\theta))=\phi(\theta)+L_0+J\cos(8\theta)+O(e^8).              \tag{2}
$$
Here $L_0$ and $J$ are real scalars. The changes are the identity plus sine polynomials at degrees one through seven, and $L_0$ and $J$ are polynomials through degree seven in $e$. At each degree cancel both coefficients of harmonic $j$ by the two new sine corrections, using the determinant $\pm\sin(j\beta)$, except that at $j=8$ use only the correction in $\phi$ to cancel the sine and keep the cosine in $J$. The other even harmonics through 14 have determinants bounded away from zero. There is no higher frequency at these orders, and the parity from the previous proof persists under this procedure. In particular
$$
      L_0=\beta+d(\beta,q)e^2+O(e^4),\qquad
      J=\tfrac12 D(q)e^4+O(e^6)
                   \quad\text{if }|\beta-\beta_0|\le C e^2.              \tag{3}
$$
Here $d$ comes from the second-order formula (8) of the characteristic proof. We suppress $b_0$ in the notation. The smoothness of individual finite Taylor coefficients in $\beta,q$ suffices for the second expansion. The scalar $D$ is the leading coefficient of twice $J$ at $\beta=\beta_0$.

Odd reflection of (2) gives, for $z=\phi(\theta)$,
$$
   \phi(\mathscr R\theta)-z
        =2L_0+J\{\cos(8\theta)+\cos(8\mathscr R\theta)\}+O(e^8).           \tag{4}
$$
As $\mathscr R\theta=\theta+\pi/4+O(e)$, the first fourth-order cosine in this displacement as a function of $z$ has coefficient $D(q)$. The fourth power has a fourth-order nonconstant term $4D(q)e^4\cos(8z)$ if $L_0=\beta_0+O(e^4)$. More generally a small uniform displacement of that fourth power from translation by $\pi$ would already force $L_0-\beta_0=O(e^4)$ if the discrepancy is $O(e^4)$ or less, by summing (4). These arguments also apply to any normalized smooth exact branch at the original $b_0,q$ with the same symmetry and finite jets. In particular, equality of the fourth power with that translation requires the fourth-order coefficient $D$ to vanish.

## Highest harmonics can be computed on a finite strip

We compute $D$ at $\beta=\beta_0$. Keep only the coefficient of $\epsilon^n e^{2in\theta}$ at each order $n=1,\ldots,4$ in material coordinates. Products of such coefficients obey ordinary one-sided convolution. This is exact for these coefficients because attaining the highest angular frequency at a given order requires attaining the corresponding highest positive frequency in each factor. Thus positive-order changes of the profile constants, including the cone length, cannot enter. Across changing intervals one may first rescale to the reference intervals. This places all the changes of length and profile data in scalar coefficients of positive order. The material fields $u,v$ vanish at order zero.

Write the retained coefficients of $u,v$ as $u_n,i r_n$, respectively, with $u_n,r_n$ real. In particular $u_1(0)=-1/2$. By (1) of the disk equations they obey
$$
 \begin{aligned}
 W_n&=\sum_{j=1}^{n-1}
         (B u_j u_{n-j}-r_j r_{n-j}-g u_j W_{n-j}),\\
 u_n'&=-2n r_n-p f W_n,\qquad
 r_n'=2n(-B u_n+gW_n),\\
 r_n(0)&=0,\qquad r_n(x_d)=q u_n(x_d).                                   \tag{5}
 \end{aligned}
$$
The first boundary condition holds because the exact first $N$ waist equations and the angular support imply $v=0$ through degree four on the waist. For the **last** boundary condition observe that on the entire ellipsoid $B=q^2$. If $r_j=q u_j$ there for lower indices, then $W_n=0$ there. The homogeneous decaying solution at frequency $2n$ has precisely $r_n=q u_n$; the growing one is excluded since $u,v$ are $O(y^2)$ in the pole variables, also coefficientwise. This proves the claim by induction from $n=1$. Thus no numerical integration or truncation near the pole is needed.

At $n=1$ the defect $r_1(x_d)-q u_1(x_d)$ is affine in the conical length and determines $X_*$. At each subsequent order integrate with $u_n(0)=0$ and add the homogeneous pair with initial data $(1,0)$ times the required correction of $u_n(0)$. The slope of the defect in this operation is nonzero by the real mode gap. This determines the highest coefficients without any other fourth-order data.

On the negative interval, write $c_n$ for the highest coefficient of the positive characteristic displacement from $\theta+\tau(x)$ and use a dummy variable $z$. Set
$$
    E_{jl}=[z^l]\exp\Big(2ij\big(\tau+\textstyle\sum_{k=1}^4 c_k z^k\big)\Big),
             \qquad j\ge1,\quad j+l\le4 .
$$
The angular speed in (3) of the previous result at fixed material angle has highest coefficients
$$
        H_0=b,\qquad H_n=g\left(-i r_n-\sum_{j=1}^n u_j H_{n-j}\right).
$$
Composing with the evolving angle gives the polynomial system
$$
 \begin{aligned}
      F_0&=b,\qquad F_n=\sum_{j=1}^n H_j E_{j,n-j},\\
      c_n'&=F_n,\qquad E_{jl}'=2ij\sum_{k=0}^l F_k E_{j,l-k},\\
      c_n(0)&=0,\qquad E_{jl}(0)=1_{\{l=0\}}.                             \tag{6}
 \end{aligned}
$$
In (2) let $s_j$ be the coefficient of $\epsilon^j\sin(2j\theta)$ in $\psi$. At the terminal edge $x_b$ form successively
$$
   \alpha_n=\operatorname{Re}c_n+\tfrac12\sum_{j=1}^{n-1}
                                    s_j\operatorname{Im} E_{j,n-j},
   \qquad s_n=-2\alpha_n/\sin(2n\beta_0)\quad(n<4).
$$
The cosine at the fourth order in (2) has coefficient $2\alpha_4$ in the $\epsilon$ normalization. Thus
$$
                            D=4\alpha_4/A_*^4 .                           \tag{7}
$$

## Directed certificates

Run [the integer Taylor script](../scripts/r940_certify_the_first_nonconstant_characteristic_resonance_and_its_change_of_sign.js) with Node, without dependencies. The enclosures from (5) through (7) give

| $b_0$ | $q$ | $X_*$ | $10^9 D$ |
|---|---|---|---|
| $1.65$ | $2.20$ | $(.07575190916,.07575190917)$ | $(-3879640,-3879638)$ |
| $1$ | $1.75$ | $(.21428004767,.21428004768)$ | $(-15412,-15411)$ |
| $1$ | $1.90$ | $(.23683643865,.23683643866)$ | $(12791,12792)$ |

The script uses outward integer endpoints with denominator $2^{128}$. The interval for $\pi$ is verified by Machin's identity and alternating series, and that for $1/\sqrt2$ by squaring the endpoints. All arithmetic in the inequalities is on integers. On each strip take a parameter $t\in[0,1]$. The first strip and the cone are affine, the positive ramp has $B=q^2t$, and on the negative ramp take $x=x_b-w(1-t)^4$, $b=b_0(1-t)$. These substitutions make all the right sides polynomial. For the length solve the script evaluates at zero cone length and propagates the derivative $(-2r_1,0)$ from the entry to the positive ramp. All subsequent orders use the certified length.

Each step of size $h$ encloses the starting box $Y$ in a larger box $V$ satisfying
$$
                        Y+[0,h]\,G(V)\subset V
$$
for the autonomous polynomial system with $t'=1$ included. Here $G(V)$ denotes interval evaluation and the step parameter itself starts at the exact subdivision point enclosed by integer bounds. The integral Picard iterates stay in $V$ and converge there by the factorial estimate for a bounded Lipschitz field on a box. Taylor coefficients through degree 15 are evaluated recursively at $Y$ by convolution, and the coefficient at degree 16 is evaluated with initial value in $V$. By Taylor's theorem component by component, the latter times $h^{16}$ bounds the remainder. The four strips use $32,4,16,4$ equal steps. The whole calculation of the three signs uses just these fixed steps and no floating point trigonometric evaluation.

## Why two cycles remove the entire fourth through seventh order discrepancy

Take $b_0=1$ and $e\ne0$. Use the two starting points $\theta_0=0$, $\theta_1=\xi$, where $\mathscr R(-\xi)=\xi$. The latter equation has a unique solution near $\pi/8$ by strict monotonicity and closeness to the reference return, and it depends continuously on the input. Put
$$
            B_i=\phi(\mathscr R^4(\theta_i))-\phi(\theta_i)-\pi .
$$
Sum (4) on the four steps of each path. Since $\theta_i=i\pi/8+O(e)$ and each step differs from $\pi/4$ by $O(e)$, all eight cosines on that path equal $(-1)^i+O(e^2)$. Thus
$$
     B_i=8(L_0-\beta_0)+\big(8(-1)^i+O(e^2)\big)J+O(e^8).                \tag{8}
$$
Choose
$$
           \beta=\beta_0-d(\beta_0,q)e^2+\Lambda e^4,\qquad
              -L\le\Lambda\le L,\qquad 1.75\le q\le1.90 .
$$
For a sufficiently large fixed $L$ and then sufficiently small $c$, these tests are inside $|\beta-\beta_0|\le\kappa/N$ for every permitted input. On the two $\Lambda$ faces $B_0+B_1$ has the respective strict signs of $\Lambda$, by (3) and (8). In detail, $L_0-\beta_0=(\Lambda+O(1))e^4$ with a uniform bound independent of $L$ if $L e^2\le1$. On the two $q$ faces $B_0-B_1$ has the respective strict signs of $D$ by (3), (8) and the certificates. Continuity yields a simultaneous zero. Indeed if the pair never vanished, its normalization to the unit circle on the boundary of this rectangle would extend to the disk. Its boundary is homotopic by straight interpolation and normalization to the normalized pair $(\Lambda,q-1.825)$ by the face signs, giving winding one and a contradiction.

At that zero, subtraction and addition of (8) imply $J=O(e^8)$ and $L_0-\beta_0=O(e^8)$. Equation (4) gives (1), including the angular derivatives by the uniform expansions. The zeros of $B_i$ give actual closed orbits since $\phi$ is increasing and commutes with translation by $\pi$. They remain distinct and of period four by their proximity to the two reference cycles. The involutions $I(\theta)=-\theta$ and $\mathscr R I$ reverse the return and fix the respective starting points. On the circle each conjugates the fourth iterate to its inverse, so differentiation at the fixed point of the involution forces the positive derivative of the fourth iterate there to be one. It is then one on that whole cycle by conjugating with the return. For $e=0$ both cycles are immediate.

This result controls the first resonant angular component together with the constant component on the actual finite waist matches. It leaves open whether the higher resonances can all be controlled and whether the full waist equation has a solution with amplitude bounded away from zero.
