# Bernoulli tests and the circular-unit multiplier in the CM rows

Use the assumptions and notation of [the odd angular local calculation](R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md). In its two CM rows (8), or when the good equation itself has the same CM lift modulo $p^2$, put
$$
   (D_0,\epsilon)=
    \begin{cases}
       (3,\chi_{-3})&\text{at the lift of invariant }0,\\
       (4,\chi_{-4})&\text{at the lift of invariant }1728 .
    \end{cases}
$$
Here $K_0=\mathbf Q(\sqrt{-D_0})$ is the auxiliary CM field and need not be the original sign field $K$. Write $B_s$ for the ordinary Bernoulli numbers with $B_1=-1/2$ and define
$$
     \sum_{a=1}^{D_0}\epsilon(a)\frac{Z e^{aZ}}{e^{D_0 Z}-1}
             =\sum_{n\ge0}B_{n,\epsilon}\frac{Z^n}{n!}.
$$

**Theorem (proved).** For every odd $3\le j\le p-2$, local saturation of the actual angular lattice in character $\psi^j$ in these rows is equivalent to
$$
                   B_{p-j} B_{j,\epsilon}\ne0\pmod p.                \tag{1}
$$
Both factors are integral at $p$. A nonzero product gives global saturation in this component even for a non-CM source with $K\ne K_0$. For the rational CM model we also compute the exact multiplier of the angular lattice relative to a circular unit.

## 1. The auxiliary rational CM model

The coefficient $X_{k-2}$ in the odd angular local calculation has weight $k$ by the scaling identity $X_{\rm new}(z)=u^2 X_{\rm old}(uz)$ for coefficients $(u^4 A,u^6 B)$. Changing the retained unit coefficient in a CM row just multiplies the test by a unit after taking a fourth or sixth root. Thus nonvanishing can be checked on $y^2=x^3+1$ or $y^2=x^3-x$, respectively. Both $K_{0,p}$ and $K_p$ are the unramified quadratic field. The good CM equations themselves satisfy the local proof there, which uses only the special fibre, the full local Cartan labeling and the explicit orbit products. In particular a good lift congruent modulo $p^2$ to one of them has parameter $c=0$ relative to it by §3 there.

These models have endomorphism ring $\mathcal O_{K_0}$ with the root-of-unity automorphisms defined over $K_0$ and conjugated by its outside involution. The $p$-torsion is one-dimensional over $\mathcal O_{K_0}/p$, and the Cartan labeling at $p$ agrees with this one up to multiplication and conjugation, by the full inertia in the local calculation. The orbit and logarithm identities of [the angular regulator theorem](R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md) apply to them directly, independently of its non-CM height argument. Put
$$
 L_0=K_0(\mu_p)^+,\quad G=\mathbf F_p^\times,\quad
 C=(1-\zeta_p\zeta_{D_0})(1-\zeta_p^{-1}\zeta_{D_0}^{-1})\in L_0^\times .
$$
This is a unit since $\Phi_{pD_0}(1)=1$. Use the embeddings $[b]$ sending $\zeta_p$ to $\zeta_p^b$ and fixing $K_0$. Write multiplicative groups additively for the rational group-ring calculations. Use
$$
 i(v,w)=[N(v+w)]+[N(v-w)]-2[N(v)]-2[N(w)],\qquad
 \Theta=\sum_{a=1}^{p-1}\frac{a}{p}[a^{-1}],
 \qquad e^-=\frac{1-[-1]}2 .
$$
In the CM labeling we have the identity modulo signs in the rationalized unit group
$$
        Y_{v,w}=w_0\,e^-[D_0^{-1}]\,\Theta\,i(v,w)\,C,
                 \qquad w_0=|\mathcal O_{K_0}^\times|.              \tag{2}
$$
Here $D_0^{-1}$ denotes the residue inverse, and $w_0$ is $6$ or $4$.

## 2. The archimedean Fourier ratio

Take the complex lattice $\mathcal O_{K_0}=\mathbf Z+\mathbf Z\tau$, $y=\operatorname{Im}\tau=\sqrt{D_0}/2$ and $v\in\mathcal O_{K_0}/p$ labeling $v/p$ on the torus. For an odd character $\chi$ of $G$ write $\tau_\chi=\sum_{b\ne0}\chi(b)e^{2\pi i b/p}$. The angular Siegel logarithm $\ell$ has nonconstant Fourier terms
$$
   -\frac{y}{2\pi}\frac{\exp(2\pi i\operatorname{Im}(z\bar u)/y)}
                             {|u|^2},\qquad
                    0\ne u\in\mathcal O_{K_0}.
$$
Indeed the Euclidean Laplacian of $\ell$ is $2\pi(\delta_0-1/y)$ in distributions. The zero Fourier term is immaterial. To sum at the nonzero torsion points, replace $|u|^{-2}$ by $|u|^{-2s}$ and take $s\downarrow1$. Mellin integration of the Gaussian gives the Fourier sum as the integral with kernel $t^{s-1}/\Gamma(s)$ of the sum of $\exp(-t|u|^2)$ times the Fourier phases over $u\ne0$. By Poisson summation this last sum is bounded as $t\downarrow0$ locally uniformly off the lattice, and decays exponentially as $t\to\infty$. Dominated convergence at $s=1$ gives the zero-mean Green function there with the stated Fourier coefficients.

Let $\Lambda_\chi=\sum_{v\ne0}\chi(Nv)\ell(v/p)$. In the phase at $v/p$ the additive character reads $\operatorname{Tr}(v\bar u/\sqrt{-D_0})$ modulo $p$. The finite-field sum is
$$
  \sum_v\chi(Nv)\exp\big(2\pi i\operatorname{Tr}(v\bar u/\sqrt{-D_0})/p\big)
     =-\tau_\chi^2\chi(D_0)\bar\chi(Nu),
$$
including zero when $p\mid u$. To check the sign, the number of elements of trace $t$, norm $b$ in the quadratic field is $1-\chi_2(t^2-4b)$ with $\chi_2$ the quadratic character. The corresponding number in the split algebra is $1+\chi_2(t^2-4b)$. The constant terms disappear on summation against $\chi(b)$, and the split-algebra sum is $\tau_\chi^2$. Scaling gives the indicated character factors.

Every nonzero ideal of $\mathcal O_{K_0}$ has $w_0$ generators since the two rings are norm Euclidean. The norm series gives
$$
   \Lambda_\chi=
    \frac{w_0\sqrt{D_0}}{4\pi}\chi(D_0)\tau_\chi^2
             L(1,\bar\chi)L(1,\bar\chi\epsilon).
$$
The factorization follows by the split, inert and ramified Euler factors before taking the limit. The elementary finite Fourier formula for an odd character gives
$$
      \tau_\chi L(1,\bar\chi)=-i\pi B_{1,\chi},
                    \qquad B_{1,\chi}=\frac1p\sum_{a=1}^{p-1}a\chi(a).
$$
Indeed expand $-\log(1-r\zeta_p^a)$ for $r<1$, then pass to $1$ and pair opposite residues. Likewise
$$
      \sum_{b\ne0}\chi(b)\log|[b]C|
          =-i\sqrt{D_0}\tau_\chi L(1,\bar\chi\epsilon),
$$
using $\zeta_{D_0}^r-\zeta_{D_0}^{-r}=i\sqrt{D_0}\epsilon(r)$. Consequently $\Lambda_\chi$ is the latter Fourier coefficient times $(w_0/4)\chi(D_0)B_{1,\chi}$.

The same Fourier sum of the logarithm of $Y_{v,w}$ is $4\chi^{-1}(i(v,w))\Lambda_\chi$ by the conjugate pair and the difference at norm $-1$. An operator $[a]$ acts on this Fourier sum by $\chi(a)^{-1}$. Thus the computed factor is exactly the one in (2), and the even Fourier components vanish on both sides. Fourier inversion and injectivity of the archimedean logarithm modulo signs prove (2).

## 3. The two local factors

In the group-ring component where $[a]$ acts by $\omega(a)^j$, $\Theta$ acts by $B_{1,\rho}$ with $\rho=\omega^{-j}$. For $s=p-j$ we have $2\le s\le p-3$ even and
$$
                     B_{1,\rho}\equiv B_s/s\pmod p.               \tag{3}
$$
Here is a direct proof. Choose a positive integer $b$ generating $\mathbf F_p^\times$. Let $r_a=ba-p q_a\in\{1,\ldots,p-1\}$. Permuting by $a\mapsto r_a$ gives
$$
          (b-\rho(b)^{-1})B_{1,\rho}=\sum_a q_a\rho(a).
$$
The factor on the left is a $p$-unit since $j\ne1$, so the Bernoulli value is integral at $p$. Likewise expand $\sum r_a^s=\sum a^s$ modulo $p^2$ and use the power-sum identity $\sum_{a=1}^{p-1}a^s\equiv p B_s\bmod p^2$. All Bernoulli numbers through this index are $p$-integral by the coefficient recursion. This gives
$$
        (b^s-1)B_s\equiv s b^{s-1}\sum_a q_a a^{s-1}\pmod p .
$$
Since $\rho(a)\equiv a^{s-1}$ and $b-\rho(b)^{-1}\equiv(b^s-1)/b^{s-1}$, (3) follows.

The circular unit $C$ is computed in the unramified quadratic field adjoined $\zeta_p$. Modulo $p$ write $Z=\log(1+(\zeta_p-1))$ in the truncated polynomial ring of degree below $p-1$. This notation means the truncated formal logarithm, not the convergent $p$-adic logarithm of a torsion point. We have $\zeta_p=e^Z$ in this quotient and $[a]Z=a Z$. Normalize $C$ by its constant value and take the same truncated logarithm. For odd $j$,
$$
 [Z^j]\log
  \frac{(1-\zeta_{D_0}e^Z)(1-\zeta_{D_0}^{-1}e^{-Z})}
       {(1-\zeta_{D_0})(1-\zeta_{D_0}^{-1})}
        =\sqrt{-D_0}\frac{B_{j,\epsilon}}{j\,j!}.                 \tag{4}
$$
Indeed the derivative of the logarithm is
$$
  -\frac{\zeta_{D_0}e^Z}{1-\zeta_{D_0}e^Z}
    +\frac{\zeta_{D_0}^{-1}e^{-Z}}{1-\zeta_{D_0}^{-1}e^{-Z}}.
$$
For its even-degree coefficients replace $e^{-Z}$ by $e^Z$ and combine the two rational functions by grouping residues modulo $D_0$. Their difference is $\sqrt{-D_0}\sum_{a=1}^{D_0}\epsilon(a)e^{aZ}/(e^{D_0 Z}-1)$ with the square root chosen as $\zeta_{D_0}-\zeta_{D_0}^{-1}$. This gives (4). The original denominators are units at $Z=0$ and all factorials involved are units at $p$, proving the required integrality. Truncated principal-unit logarithms detect nontrivial inertia components as in §2 of the odd angular local calculation.

For the chosen $j$, the ideal generated by the $i(v,w)$ on this component is the unit ideal over $\mathbf Z_p$, by the four-term angular lattice calculation. The factors $w_0$ and $[D_0^{-1}]$ are units. Therefore (2)–(4) give exactly (1). In passing from the rational identity to this component, local and global pro-$p$ units have no $p$-power torsion in the real field or its completion. Thus the rational identity with the integral multiplier (3) determines the lattice without torsion ambiguity.
