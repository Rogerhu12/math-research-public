# A single exponential price for two phase rows at a pole with fractional radial curvature

**Proved, local theorem.** The [two phase rows](R940-two-independent-stresses-control-both-the-optical-and-geometric-rows-at-every-nonzero-even-phase-mode.md) motivate the following cost estimate for a pair of stresses at a pole. The assumptions here are local and include independence of the two tensors at the pole. Realization of the hypotheses on a particular closed sphere is a separate problem.

Use the rotational material metric $g=dr^2+R^2d\theta^2$ in geodesic polar coordinates at a pole, with $R(0)=0,\ R'(0)=1$. Put $\delta=10/3$. Assume near zero
$$
                  K=-R''/R=\Psi(r^2,r^\delta),\qquad
        \Psi(0,0)>0,\quad K_\delta=\partial_2\Psi(0,0)\ne0,               \tag{1}
$$
where $\Psi$ is real analytic. Let $B$ be a positive Codazzi tensor with $\det B=K\det g$. Take two symmetric Codazzi tensors $L_i$ with $(\operatorname{cof}_g B):L_i=0$, for $i=1,2$, and let $S_i=\operatorname{cof}_g L_i$ (indices raised, as in the [angular stress](R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md)). Require all tensors to be invariant by the half turn and $C^{2,\alpha}$ near the pole in the Cartesian chart $x=r(\cos\theta,\sin\theta)$, for some $\alpha>0$. Assume $L_1(0),L_2(0)$ independent. Write $A=B(0)$ with eigenvalues $\lambda_1>\lambda_2$ and put
$$
            \mu=\frac{\sqrt{\lambda_1}-\sqrt{\lambda_2}}
                     {\sqrt{\lambda_1}+\sqrt{\lambda_2}}.
$$

For all sufficiently small $\mu>0$, and every sufficiently large integer $m$, one can prescribe both stress pairings at phase frequency $2m$ using one static material change
$$
                    h=h_m(r)e^{-2im\theta}\,dr^2 .                       \tag{2}
$$
Here the tensors being paired with $h$ are rotated by $\theta\mapsto\theta+\tau$, and the pairings are the coefficients multiplying $e^{2im\tau}$ in $\int S_i:h\,dA_g$. The function $h_m$ is smooth, compactly supported inside the punctured polar disk. For each fixed derivative order $b$ the Cartesian $C^b$ cost of unit data is at most $C_b e^{C_b m}$. Real functions follow by conjugate pairs. This is a quantitative upper bound on the cost despite the small high harmonics. It uses only two radial tests per frequency. The smallness threshold for $\mu$ is absolute. Constants in the cost can depend on the particular fields and metric.

## Fractional terms of the two forms

We justify the expansions used below, including the two distinct fractional orders needed in the argument. One may carry the calculation out for $B+\varepsilon L_i$ with $\varepsilon^2=0$, as the equations for its real and linear parts are exactly the required equations. Write any expression so obtained as a pair. Matrix inversion and differentiation on pairs have their ordinary linearized meanings.

The Cartesian metric has smooth polynomial terms at even degrees and its first possible nonsmooth term is of degree $\delta+2$. Indeed $R/r$ is analytic in $r^2,r^\delta$ with all nonconstant terms divisible by $r^2$, by integrating $R''=-KR$ twice. More explicitly the integral for $R/r$ is one minus $r^2$ times the integral over $0<u<1$ of $u(1-u)K(ur)(R(ur)/(ur))$. This is a contraction on a small closed bidisk of the independent complex variables in (1). The angular projector in the Cartesian metric times $r^2$ is polynomial.

For $B$ and its pair extension the Cartesian entries have expansions in homogeneous terms of degrees
$$
                0,\quad 2,\quad\delta,\quad 4,\quad
                \delta+2,\quad 6,\quad 2\delta,                          \tag{3}
$$
with a remainder $O(r^{27/4})$, uniformly in angle. Integer terms are polynomials. To see this eliminate the $22$ entry by $B_{22}=(K\det g+B_{12}^2)/B_{11}$ and write $U=(B_{11},B_{12})$. In the two curl equations the principal part frozen at the pole is
$$
 \partial_1 U_2-\partial_2 U_1,\qquad
 -\frac{A_{22}}{A_{11}}\partial_1 U_1+
       \frac{2A_{12}}{A_{11}}\partial_1 U_2-\partial_2 U_2.
$$
This real operator is elliptic by positivity of $A$ and reduces by constant invertible changes to a Cauchy–Riemann system. For instance solve for both components of $\partial_2 U$ in terms of $\partial_1 U$ and the sources. The resulting matrix has nonreal conjugate eigenvalues. Diagonalize and shear and scale the two coordinates. On pairs solve first for the real part, then for the linear variation with the differentiated constant matrix term on the right.

Here are details of the expansion argument. Use order $d$ for a field whose rescaling on a fixed annulus at radius $r$ is bounded by $C r^d$ in $C^{1,\alpha}$, and order $d-1$ on a source using $C^{0,\alpha}$ there, reducing $\alpha$ if necessary. For a constant Cauchy–Riemann operator, a source of order $d-1$ with positive noninteger $d$ gives a solution equal to a polynomial through $\lfloor d\rfloor$ plus order $d$ if bounded at zero. Indeed take the Cauchy potential after a cutoff and subtract the Taylor coefficients of the kernel at the origin through that degree. These integrals converge at zero. On $|y|\le 2|x|$ the kernel and the subtracted powers cost $O(|x|^d)$ by scaling, splitting off a small ball about $x$ to integrate its singularity. Outside, the Taylor remainder is bounded by $C|x|^{\lfloor d\rfloor+1}|y|^{-2-\lfloor d\rfloor}$ and yields the same bound by integration. The homogeneous remainder of the equation is holomorphic across zero by removability. The scaled first derivative Hölder bound follows locally from the Cauchy potential on larger annuli. In detail, with the source cut off on such an annulus after rescaling, the derivative kernel of degree $-2$ has zero circle mean. Subtract the value at the center of integration on each small disk. For two centers distance $h$ apart the disks of radius $3h$ cost $C h^\alpha$ by the subtractions, and the outside kernel difference costs $C h\int_{2h}^{O(1)} s^{\alpha-2}\,ds$. The difference in the subtracted constants costs $C h^\alpha$ by zero circle mean except on the shifted disk boundaries where the kernel has bounded integral. The local holomorphic part has the usual interior derivative estimates. The argument is unchanged after a fixed invertible linear transformation. For a homogeneous source of degree $d-1$ with smooth angle and noninteger $d$, there is a homogeneous particular solution of degree $d$, by Fourier series for $\partial_{\bar z}$ in polar coordinates with divisors $(d-j)/2$ on $e^{ij\theta}$. For a polynomial source use termwise polynomial integration in $z,\bar z$.

Initially $U=U(0)+O(r^2)$ in the stated sense by half-turn invariance. If $U$ is expanded through a remainder of order $d\ge2$, substituting the expansion on the right of the frozen system gives the sources up to order $d+1$. Indeed the unfrozen derivative coefficients differ from their constants by order two, and errors in those coefficients multiply $\partial U=O(r)$. The other terms contain Christoffel symbols or derivatives of $K\det g$, at least of order one. The possible solution degrees below seven arise by adding twos and $\delta$, with smooth polynomial terms when the degree is an integer. Thus apply the preceding constant-operator statement successively with target orders $7/2,21/4,27/4$, retaining homogeneous particular solutions below the target each time and using parity. For the linear variation at each step, use the already improved real expansion for the term involving the differentiated frozen matrix. This proves (3), also on reconstructing the eliminated entry.

At degrees $\delta,2\delta$ the Codazzi equation gives ordinary Cartesian curl zero in both rows. A product with a Christoffel symbol cannot have degree $\delta-1$ or $2\delta-1$ here. Consequently these two parts of $B$ are Hessians of homogeneous functions $H_1,H_2$ of degrees $p=2+\delta$ and $q=2+2\delta$. Integration follows by contracting the homogeneous tensors twice with $x$ and dividing by the product of the two resulting degrees. In the determinant equation neither degree receives any contribution from the metric multiplier $\det g$ beyond its value one. Thus, writing $K_{2\delta}$ for the coefficient of $r^{2\delta}$ in (1),
$$
   (\operatorname{cof} A):D^2H_1=K_\delta r^\delta,\qquad
   (\operatorname{cof} A):D^2H_2=K_{2\delta}r^{2\delta}-\det D^2H_1.      \tag{4}
$$
Both equations have unique homogeneous solutions at the indicated degrees since a bounded homogeneous harmonic function of positive noninteger degree for a constant elliptic operator vanishes. The degree $\delta,2\delta$ terms of $L_i$ follow by differentiating these solutions in $A$ along $L_i(0)$. No other jets at the pole need to be varied.

For the pairings in (2) the stress density relative to $r\,dr\,d\theta$ is
$$
                  (r/R)L_i(e_\theta,e_\theta),
                     \qquad e_\theta=(-\sin\theta,\cos\theta).
$$
The multiplier $r/R$ again has no effect on these two fractional orders. On a Hessian of a homogeneous function of degree $d$ the angular projection at frequency $2m$ multiplies its coefficient by $d-4m^2$ and lowers its radial degree by two.

## Angular computation of the homogeneous solutions

Rotate first so that $A=\operatorname{diag}(\lambda_1,\lambda_2)$. Put
$$
  a=(\lambda_1+\lambda_2)/2,\quad b=(\lambda_1-\lambda_2)/2,\quad
  D=\det A,\qquad
  c_j(d)=(-1)^{|j|}
       \prod_{\nu=0}^{|j|-1}\frac{\nu+1+d/2}{\nu-d/2}
$$
for noninteger $d$. The angular index $j$ refers to $e^{2ij\theta}$. If $(\operatorname{cof} A):D^2(r^d h)=r^{d-2}g_*$, then
$$
             h_m=\frac{\sum_j c_j(d-2)(g_*)_j\mu^{|m-j|}}
                              {d^2\sqrt D\,c_m(d)} .                     \tag{5}
$$
Indeed multiplying the output coefficients by $c_m(d-2)$ and dividing by $d^2$ gives convolution of $c_j(d)h_j$ with $a-b\cos(2\theta)$. The diagonal identity uses $d^2-4m^2$ from the Laplacian. For a shift up one index use $(d-2j)(d-2j-2)$ from $(\partial_1+i\partial_2)^2$ and the successive factors in $c_j$. The downward shift follows by reflection. The reciprocal multiplier has coefficients $\mu^{|j|}/\sqrt D$ by summing the geometric series. We will use
$$
                   c_j(d)\sim C_d(-1)^j j^{d+1}\quad(j\to+\infty)
$$
with a nonzero real $C_d$, directly by taking logarithms of the product after its finitely many sign changes. The difference of each logarithm from $(d+1)\log(1+1/\nu)$ is summable at infinity.

Write the coefficients of $r^{-p}H_1$ as $u_j\mu^{|j|}$ with
$$
                   u_j=K_\delta/(p^2\sqrt D\,c_j(p)).
$$
Here $u_1\ne0$. The determinant of its Hessian, divided by $r^{2\delta}$, has contributions at $j=k+n$ equal to
$$
      P(k,n)u_k u_n\mu^{|k|+|n|},\qquad
      P(k,n)=(p-1)\{p^2-2p(k^2+n^2)+4(p-1)kn\}.
$$
Use the polar entries $p(p-1)h,(p-1)h',p h+h''$ and symmetrize in $k,n$. Thus for $m>0$ (5) gives
$$
    (r^{-q}H_2)_m=\frac{\mu^m}{q^2\sqrt D\,c_m(q)}
                             \big[K_{2\delta}-T_m(\mu^2)\big],
$$
where
$$
 \begin{aligned}
    T_m(\xi)&=\sum_{s\ge0}A_{m,s}\xi^s,\\
    A_{m,s}&=\sum_{|k|+|n|+|m-k-n|=m+2s}
                c_{k+n}(2\delta)P(k,n)u_k u_n.                         \tag{6}
 \end{aligned}
$$
These formulas show why a single fractional term does not suffice for two independent tests. Both angular responses at the first order only differentiate a complex power of one anisotropy parameter.

The second term distinguishes them. In fact when $m$ is large and $0\le\xi\le \xi_0$ for a small absolute $\xi_0$,
$$
                  |T'_m(\xi)|\ \asymp\
                         (K_\delta^2/D)m^{1+\delta}.                     \tag{7}
$$
For an upper bound put $j=k+n$. At fixed $j$ the sum of absolute values of $P(k,n)u_k u_n$ is at most $C(K_\delta^2/D)(1+|j|)^{-p+1}$. This follows by bounding $|P|$ by the square of the larger index plus one, then summing the smaller-index factor. Multiplication by $|c_j(2\delta)|$ costs at most $C(1+|j|)^{1+2\delta}$. Since $|j|\le m+s$ in (6), the resulting bound for $|A_{m,s}|$ is $C(K_\delta^2/D)(1+m+s)^{1+\delta}$.

For $s=1$ the three integers $k,n,m-k-n$ sum to $m$ and have total negative part one. If the third is $-1$ the contribution is $O((K_\delta^2/D)(1+m)^\delta)$ by the fixed-$j$ bound. Otherwise one of the first two equals $-1$, and their combined contribution is
$$
               2\sum_{j=-1}^m c_j(2\delta)P(-1,j+1)u_1u_{j+1}.
$$
Each summand for large $j$, divided by $K_\delta^2/D$, is asymptotic to a **nonzero fixed real constant** times $j^\delta$. The signs $(-1)^j$ and $(-1)^{j+1}$ cancel to a fixed sign and the quadratic coefficient of $P(-1,j+1)$ is $-2p(p-1)$. Thus $A_{m,1}$ has a nonzero leading constant times $(K_\delta^2/D)m^{1+\delta}$. By the upper bound, the other terms in $T'_m$ are at most $C\xi(K_\delta^2/D)m^{1+\delta}$ for $\xi\le1/2$. This proves (7).

## Two radial tests with an explicit order of cost

Along fixed determinant the quantities $\mu$ and $\omega$, the direction angle of the larger eigenvalue, give regular coordinates at the chosen $A$. The two variations $L_i(0)$ give a real invertible matrix of these coordinate changes. Rotating the coefficients in (5) introduces the common factor $e^{-2im\omega}$. In the angular density the scalar pair to be differentiated is therefore
$$
  e^{-2im\omega}\mu^m
   \left((p-4m^2)u_m,\
     \frac{q-4m^2}{q^2\sqrt D\,c_m(q)}[K_{2\delta}-T_m(\mu^2)]\right).
$$
The absolute complex determinant of the derivatives with respect to $\mu,\omega$ is
$$
  4m\mu^{2m+1}
     \left|(p-4m^2)u_m\frac{q-4m^2}{q^2\sqrt D\,c_m(q)}
                                                   T'_m(\mu^2)\right|.
$$
By (7) this is bounded above and below by positive constants for the fixed pole times $\mu^{2m}m^{-2\delta}$. All four entries are bounded by $C\mu^m(1+m)^C$ using the upper bounds in (6). It follows that the two rows of fractional coefficients paired with the two actual tensors have a smallest singular value at least $c\mu^m(1+m)^{-C}$.

Choose two smooth weights supported in $(1,2)$ which pick out respectively powers $\delta$ and $2\delta$ among (3) against $s\,ds$. They exist by inverting the Gram matrix of these distinct powers against a smooth nonnegative weight positive on a subinterval. For a weight picking out degree $d$, test at scale $h_*=e^{-H m}$ by multiplying it at argument $r/h_*$ by $(2\pi)^{-1}h_*^{-2-d}$. With the indicated angular frequency this returns the desired coefficient with an error bounded by $C h_*^{27/4-2\delta}$ uniformly in $m$. Choose $H$ so that $H(27/4-2\delta)>-\log\mu$. These errors are smaller than half the singular value for all sufficiently large $m$. Inverting the actual matrix costs at most $C\mu^{-m}(1+m)^C$. The tests and their first $b$ Cartesian derivatives cost at most $C_b h_*^{-2-2\delta-b}(1+m)^b$ on their supports, including the radial tensor. This gives precisely the single exponential bound stated above.

The proof allows the disks for different frequencies to shrink exponentially. It does not assert a uniform subexponential cost or convergence of nonlinear corrections with these tests.
