# The away-prime Hecke equations for the full boundary Cauchy kernel and its fixed CM pole divisors

Use either oriented physical vector $\phi=\phi_+$ or $\phi_-$ in the fixed quaternionic representation of $f_{144}$ constructed in [the full toric calculation](2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). It is a function on $H\backslash G$ for $H=\mathcal R^\times$ of order twelve and $G=(\mathcal R/180)^\times$, with $\mathcal R=\mathcal O_K+j\mathcal O_K$. We take $\delta^2=-3$ and $K=\mathbf Q(\delta)$. At any sufficiently large good inert $p$ its genuine boundary distributions $\mu_s=\mu_{p,s}^{\phi}$ are defined at all old states $s\in G$, using the fixed root of the tree and the circle $\mathscr T_p=\{x\in K_p:Nx=-1\}$. In particular
$$
     \int_{\mathscr T_p}\log_p x\,d\mu_1(x)
          = \begin{cases}
             (p+1)\log_p(g_p)F'(0)/(24p)&(\phi_+),\\
             -(p+1)\log_p(g_p)F'(0)/(24p)&(\phi_-),
            \end{cases}\qquad
 g_p=(1+p\delta)/(1-p\delta).
                                                                    \tag{1}
$$
This follows by taking the single linear coefficient in (7) of the toric calculation with its explicit inverse marking. Here we prove a Hecke equation for the *entire* Cauchy kernel on the complement of that circle. Its specialization supplies fixed rational functions with disjoint new CM divisor supports at all good split auxiliary primes. Their logarithmic periods are computed with exactly the same family of distributions as (1).

## An away-prime equation on every physical cylinder

Let $\ell\nmid180p$ be prime and let $\mathcal Q_\ell$ denote all integral norm-$\ell$ quaternions, viewed as the matrices $\left(\begin{smallmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{smallmatrix}\right)$. The projective action on the circle is $x\mapsto(\alpha x-\bar\beta)/(\beta x+\bar\alpha)$. All these transformations preserve both the circle and its root, since their determinant is an $\ell$-unit at $p$ in the sense $v_p(\ell)=0$. For any circle cylinder $B$ one has
$$
 \frac1{12}\sum_{R\in\mathcal Q_\ell}\mu_{Rs}(RB)
                                      =a_\ell(f_{144})\mu_s(B).      \tag{2}
$$
In old-state subscripts the rational integer matrices of old-invertible determinant are reduced modulo $180$. For a proof take $B$ of even depth $2h$, represented by the primitive norm-$p^{2h}$ quaternion $M$ with local kernel equal to this cylinder. Its mass is $(-p)^{-h}\phi(p^{-h}Ms)$ by [the single-step boundary formula](2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md). Apply the genuine left Brandt eigenrelation at $\ell$ to the old state $p^{-h}Ms$. We reindex the matrices $R_1M$ up to left $H$ by the kernel of $R_1M$ at $\ell$. Since $M$ is invertible at $\ell$, this gives all $\ell+1$ kernels, exactly once. For such a kernel fix the left-unit class of $R\in\mathcal Q_\ell$ whose kernel it is. Then $M'=R_1MR^\dagger/\ell$ is integral: locally at $\ell$ the columns of $R^\dagger$ lie in the common kernel, and everywhere else $\ell$ is a unit. It has norm $p^{2h}$, is primitive at $p$ and its kernel there is $R$ applied to the kernel of $M$. From $R_1 M=M'R$ we obtain precisely the summand on the left of (2). Changing $R$ by a left unit $u$ changes $M'$ by right multiplication by $u^{-1}$ and leaves this mass unchanged. Restoring all twelve representatives gives the factor in (2). At the root the assertion is the ordinary Hecke equation times $(p+1)/p$, and at odd depth it follows by subdivision into the next even cylinders.

For locally analytic functions the corresponding integral identity follows by Riemann sums. The order bound $O(p^{k/2})$ on depth-$k$ cylinder masses pays for the $O(p^{-k})$ error in each tag, also after applying one of the finitely many root-preserving fractional transformations. In particular an equivalent form of (2), valid for each such test $H$, is
$$
 12a_\ell(f_{144})\int H(x)\,d\mu_s(x)
        =\sum_{R\in\mathcal Q_\ell}\int H(R^{-1}x)\,d\mu_{Rs}(x).
                                                                    \tag{3}
$$

## A Cauchy differential at the two CM endpoints

Let $\Omega_p=\mathbf P^1(\mathbf C_p)\setminus\mathscr T_p$ in the chosen geometrically split conic coordinate. On its affine chart put
$$
   \omega_s(z)=\int_{\mathscr T_p}\frac{dz}{z-x}\,d\mu_s(x),
   \qquad m_s=\mu_s(\mathscr T_p)=\frac{p+1}{p}\phi(s).
$$
On any affinoid positively separated from the circle the finite tagged Cauchy sums converge uniformly, by the same mass and first-difference estimates with a constant depending on the separation. They define a rigid differential there. At infinity it has residue $-m_s$ as follows by expanding $(z-x)^{-1}$ in $1/z$. For a boundary disk separated by an edge, its residue facing the disk is $\mu_s$ of the corresponding cylinder, by uniform convergence on an adjacent annulus and the simple poles of the finite tagged Cauchy sums. In particular $m_1=0$ and $\omega_1$ is regular at both $0$ and $\infty$.

For $R=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ the complete Hecke equation is
$$
    12a_\ell(f_{144})\omega_s(z)=
       \sum_{R\in\mathcal Q_\ell}
        \left(R^*\omega_{Rs}(z)+m_{Rs}\frac{c\,dz}{cz+d}\right).
                                                                    \tag{4}
$$
Indeed $Rz-x=(a-cx)(z-R^{-1}x)/(cz+d)$. Apply $d_z\log$ to this rational identity and integrate (3). At the possible zero of $cz+d$ the meromorphic terms on the right cancel as prescribed by the identity. Formula (4) retains the mass at every old state. Dropping the correction on states other than the physical root could change the differential.

There is a direct interpretation of (1) as the integral of this actual Cauchy differential between the two CM points. For $a,b$ in the affine part away from the circle use the chosen branch of $\log_p$ and take
$$
 I_s(a,b)=\int_{\mathscr T_p}\log_p((b-x)/(a-x))\,d\mu_s(x).
$$
The integrand is locally analytic on the compact circle. Its endpoint differential in $b$ is $\omega_s(b)$, it is additive under adjoining an intermediate endpoint, and its definition is the limit of integrals of the finite rational logarithmic differentials. When $m_s=0$, letting $b$ tend to infinity replaces $\log_p(b-x)$ in the integral by zero: its constant $\log_p b$ multiplies zero and the remaining analytic test tends to zero in a Lipschitz norm. Thus $I_1(\infty,0)=\int\log_p x\,d\mu_1(x)$, since $\log_p(-1)=0$. This is a marked analytic open-curve integral; no identification with an algebraic point on a Jacobian is needed for (1) or (4).

## Split CM divisors in a fixed finite set of old copies of the conic

For every good auxiliary prime $\ell$ define, independently of $p$, a tuple in $\prod_{t\in G}K(z)^\times$ by
$$
           H_{\ell,t}(z)=
                  \prod_{\substack{R\in\mathcal Q_\ell\\R=t\bmod180}}
                        R^{-1}z,\qquad
           R^{-1}z=\frac{\bar\alpha z+\bar\beta}{-\beta z+\alpha}.
                                                                    \tag{5}
$$
An empty component is one. Each factor takes the norm-minus-one circle into itself at a different good study prime, and so neither vanishes nor has a pole there. Equations (1) and (3) give the exact value
$$
       \sum_{t\in G}\int\log_p H_{\ell,t}(x)\,d\mu_t(x)
                       =12\,a_\ell(f_{144})\int\log_p x\,d\mu_1(x).
                                                                    \tag{6}
$$
All factors in the products, including the scalar in each fractional transformation, occur in this equality. The coefficients are fixed rational functions on the split conic over $K$.

For distinct good split $\ell$ the tuples in (5) are multiplicatively independent even modulo tuples of constants. Here is the divisor check. The axial matrices with $\alpha\beta=0$ account for $24$ of the $12(\ell+1)$ norm generators: there are two split prime factors and six units on either nonzero coordinate. All other matrices give zeros and poles at the two distinct CM points $R0,R\infty$, neither of which is an axis point. For these matrices $(\alpha,\beta)=\mathcal O_K$, since a common prime factor must have norm $\ell$, and after division the sum of the two remaining integral norms would be one, forcing an axis. The same holds with either coordinate conjugated. If two zeros coincide, their right quotient in the projective group fixes zero. In the positive unitary quaternion model this forces the quotient to be diagonal $D_u$, $u\in K^\times$. Right multiplication by $D_u$ multiplies both first-column entries by $u$. Primitivity of both columns' first-coordinate pairs shows $u$ is a global unit; the two quaternion norms are consequently equal. If a zero equals a pole the right quotient instead exchanges the two axis points and has the form $jD_u$, again with $u$ a unit by the same primitivity for the interchanged column. Within one old component $t$ this would give $jD_u=1\bmod180$, which is impossible. This argument works with the actual quaternion quotient $R^{-1}R'$; no projective rescaling of either integral representative is necessary. Thus at least one new divisor point survives for each split prime, and none of its non-axis points reappears at another such prime. This proves independence. The CM property of $f_{144}$ also gives $a_\ell(f_{144})\ne0$ at each good split $\ell$: a vanishing trace of a generator times a unit would make the generator and its conjugate associates despite their distinct prime ideals.

Consequently infinitude of the usual primary group at one of the retained inert study primes forces (6) to vanish on this entire family with distinct algebraic divisor supports. For every split auxiliary $\ell\ne p$ the converse follows as well. The period values on the family obey the exact single-eigensystem relation (6), so the independence of its divisors supplies no extra independent scalar values. The remaining question is nonvanishing of the marked integral (1) as the study prime varies.
