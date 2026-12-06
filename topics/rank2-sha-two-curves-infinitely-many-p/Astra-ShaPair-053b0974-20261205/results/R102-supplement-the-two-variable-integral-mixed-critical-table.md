# A two-variable integral finite-difference table of the original mixed CM values

**Proved intermediate result.** The infinitude target remains open.

Use the zero-section construction for either original $E_d$ and its actual signed Robert element $z_d$. Put $q=p^2,\ m=q-1$ for a sufficiently large supersingular Gaussian prime $p$, and $D=\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)$. For $h,j\ge0,\ h+j<p$ take
$$
        k=(j+1)p+h m,\qquad r=k-j,\qquad
 {\cal V}_{d,j,h}=4(-1)^{j+1}A^{-j}(F/\Omega)^r
                         L(\bar\psi_d^{\,k+j},k).
$$
The same complete old unit gives all of these critical values and
$$
                         v_p({\cal V}_{d,j,h})\ge D-j-h.                 \tag{1}
$$
We also give a normalization of their leading residues on the *whole triangle*. If $D<p$, they are values of one polynomial of total degree at most $D$ over the residue field. Thus at actual residual rank two, six low entries determine the leading residues of all $p(p+1)/2$ entries for this original row. These statements are at a fixed $p$.

## Universal deformation to degree less than $p$

Use the same actual CM elliptic curve, integral local units, canonical universal Coleman lifts, Néron frame at the CM section, Gauss–Manin connection and operator $D_p$ as in the zero-section calculation. On its divided-power neighborhood use a horizontal frame $e,f_0$ extending integral CM eigenvectors, with $e$ the chosen invariant differential at the section. Their determinant is a unit. Normalize the moving Hodge generator to $\eta=e+s f_0$, by projection along the fixed horizontal complement. By Kodaira–Spencer $s$ has unit linear coefficient in an integral deformation parameter. On scalar sections written in this frame $D_p=\kappa\partial_s$ with fixed $\kappa\in\mathcal O^\times$: the projected connection of $\eta$ is zero, and the pairing of $\eta$ with $\nabla\eta$ is the constant $\langle e,f_0\rangle ds$. Horizontal series through degree $p-1$ have integral coefficients, since all divided-power denominators in that range are units. Thus the scalar coefficients through degree $p-1$ may be computed on the ordinary truncated base $S=\mathcal O[s]/(s^p)$; in particular the $j$-th horizontal derivative at zero is $\kappa^j j![s^j]$. We use only the vertical derivations *on* this truncated base. The horizontal derivatives are interpreted by that coefficient identity on the original base.

In the frame $\eta$, the Hasse scalar is $\lambda s\bmod(p,s^p)$, where $\lambda\in\mathcal O^\times$ is any lift of its nonzero slope. In fact relative Verschiebung on de Rham cohomology is horizontal. In the horizontal bases on its source and Frobenius pullback target, its coefficients have no terms of degrees $1,\ldots,p-1$ modulo $p$. At the supersingular point it has rank one, kills the Hodge generator $e$, and takes $f_0$ to a nonzero multiple of $e^{(p)}$. Here rank one follows from the Hodge–conjugate exact sequence, or the elementary divisors $1,p$ of Verschiebung on the height-two Dieudonné module. Since the pulled back Hodge generator is $e^{(p)}+s^p f_0^{(p)}$, the assertion follows. Equivalently the formal group obeys $\delta^p=\lambda s\delta$ over $S/p$ for $\delta=d/\eta$.

Let $g=\delta\widetilde f/\widetilde f$ for any integral universal unit. All following operators act on integral functions of the formal group over $S$. Choose
$$
 B=\frac{\delta^p-\lambda s\delta}{p}.
$$
It is a relative integral, translation-invariant operator commuting with $\delta$. Its $p$-th power satisfies a stronger estimate. The product rule for $B$ has, in addition to its two derivation terms, the terms
$\sum_{i=1}^{p-1}c_i\,\delta^i\otimes\delta^{p-i}$, $c_i=\binom pi/p$. Taking $p$-th powers modulo $p$ in these commuting operators shows that $B^p-(\lambda s)^p B$ is a derivation: the extra terms are exactly $(\lambda s)^p$ times the previous ones. On the truncated base $(\lambda s)^p=0$. Thus $B^p$ is an invariant derivation modulo $p$, of the form $u(s)\delta$. Moreover $u(s)$ is constant in $S/p$. For the $\mu_m$ deformation action the two horizontal eigenlines have characters $\gamma,\bar\gamma$, and $s$ transforms by their ratio or its inverse according to the left convention. Its effective character has order $p+1$. The scalar $\lambda s$ has the Hasse weight, so $B$, defined integrally in the truncated eigenframe, has the weight of $\delta^p$. These characters are exact Teichmüller characters and can be read before reduction. The weights of $B^p$ and $\delta$ agree because $\gamma^{p^2}=\gamma$. Consequently $u(s)$ is invariant, and only constants in $k[s]/s^p$ are invariant. This tame action is the usual action on the deformation of the marked height-two formal group, with the determinant similitude retained; it need not be a global elliptic automorphism of the original complex curve.

One can determine the constant in the chosen strict Honda coordinate at the CM section. There $B_0^p=\delta^{q}/p^p$. The inverse of the strict logarithm begins $y(z)=z+z^q/p+O(z^{q+1})$. Therefore for any integral function $G$, evaluated at the identity,
$$
 (B_0^pG)(0)=\frac{q!}{p^p}\left([y^q]G+\frac{[y]G}{p}\right)
         \equiv u\,(\delta G)(0)\pmod p,\qquad u=q!/p^{p+1}\in\mathcal O^\times .
$$
The same check applies to $G(X+_{\widehat E}Y)$ instead of $G(X)$, giving the operator at every point of the formal disc. A different unit scaling of the CM frame rescales this coefficient by its $(q-1)$-st power; on $\mathcal O=\mathbf Z_{p^2}$ this is unchanged modulo $p$. Use this lift $u$, or the corresponding lift for a rescaled coefficient field. Thus the commuting operator
$$
                         C=\frac{B^p-u\delta}{p}
$$
is integral on the truncated base. The proof imposes no congruence on the coefficient of $s^{p+1}$ in an untruncated deformation.

## The exact table on every local input

For the indicated $k,j,h$, let ${\cal L}_{j,h}$ denote the functional (2) of the zero-section proof with this $k$. It is still $\gamma^k/\bar\gamma^j$-equivariant by precisely the same primitive trace, with $r=k-j$. Normalize it by
$$
 S_{j,h}(f)=\frac{(k-1)!{\cal L}_{j,h}(f)}
       {\kappa^j j!\,\lambda^j u^h\,p^{hp}\binom{hp+j}{j}}.
                                                                        \tag{2}
$$
All frame factors in this formula are fixed for this prime. For $a+c<p$ define the additive integral functionals
$$
 T_{a,c}(f)=(\lambda^{-a}u^{-c})[s^a]\,
       0^*\left(C^c B^a\delta^{p-1-a-c}g\right).
$$
Then there is an identity on the full local module
$$
 S_{j,h}(f)=\sum_{\substack{0\le a\le j\\0\le c\le h}}
    p^{a+c}\binom ja\binom hc
       \prod_{\ell=1}^a(1+hp/\ell)^{-1}\,T_{a,c}(f).                    \tag{3}
$$
In particular every $S_{j,h}$ is integral. To verify (3), write
$$
 \delta^{r-1}=(pB+\lambda s\delta)^{hp+j}\delta^{p-1-h-j}.
$$
The exponent after the last $\delta$ is nonnegative precisely in the stated triangle. Only terms with at most $j$ factors $\lambda s\delta$ can contribute to $[s^j]$. Taking $j-a$ such factors gives, after dividing by the normalization in (2), the coefficient
$p^a\lambda^{-a}u^{-h}\binom ja\prod_{\ell=1}^a(1+hp/\ell)^{-1}$
times $[s^a]0^*(B^{hp+a}\delta^{p-1-h-a}g)$.
Now $B^{hp+a}=(u\delta+pC)^hB^a$. Its binomial expansion gives exactly the remaining $c$-sum. All index ranges, including the edge $h+j=p-1$, have integral operations. The row $T_{0,0}\bmod p$ is $\delta^{p-1}g(0)\bmod p$, the finite local weight-$p$ row up to the unit $(p-1)!$. Formula (3) in particular proves on each actual local column, for all $j,h$,
$$
                   \overline{S_{j,h}(f)}=\overline{T_{0,0}(f)} .          \tag{4}
$$

## The original elements and the leading polynomial

The exact marked-lattice formula (5) of the zero-section proof continues to hold for these $k,j,r$. In particular $r=1+(j+1)(p-1)+h(p^2-1)$ is odd and $v^2-v^r$ is the same kind of smoothing unit. The multiplier between ${\cal L}_{j,h}(z_d)$ and ${\cal V}_{d,j,h}$ is explicitly
$6(-1)^{j+1}(v^2-v^r)d^{(k+j)/2} f_d^k/(F^r\bar f_d^{\,j})$.
The good Euler factor remains in the sum. The character in (2) restricts to $\omega^p$ on the tame group and sends the branch maximal ideal into $(p)$. The two-variable signed maximal minors of the actual $z_d$, together with (4) in the $G=D$ case, give $p^D\mid S_{j,h}(z_d)$ just as in the zero-section proof. The factorial has valuation $hp+j+h$ and $\binom{hp+j}{j}$ is a $p$-unit. Formula (2) therefore proves (1). The two genuine infinitesimal characters are visible in this array: for $\gamma=1+p w$, $(\rho_{j,h}(\gamma)-1)/p\equiv-hw-j\bar w\bmod p$.

More precisely, for $0\le b<p$ the right side of (3), reduced modulo $p^{b+1}$, agrees throughout the triangle with one polynomial in $(j,h)$ over $\mathcal O$ of total degree at most $b$. Terms with $a+c>b$ drop out. For each remaining term, expand $\prod_{\ell\le a}(1+hp/\ell)^{-1}$ to degree $b-a-c$ in $hp$; all its denominators are $p$-units. The factorials in both binomial polynomials are also units. The resulting expression can be summed over all $a+c\le b$, since the added terms have a zero binomial on the original triangle. In particular when $D<p$, the polynomial for $b=D,\ f=z_d$ is divisible coefficientwise by $p^D$. Indeed its values at every $j+h\le D$ are so divisible, and the integer binomial basis $\binom ja\binom hc,\ a+c\le D$, has a unitriangular evaluation matrix there. The change back to monomials is integral in these degrees. Consequently
$$
       \overline{p^{-D}S_{j,h}(z_d)}=P_{d,p}(j,h),\qquad
                     \deg P_{d,p}\le D .
$$
This represents the leading entries of the actual old input at each prime with their stated units. It permits the zero polynomial; proving nonzero entries for infinitely many primes remains open.

## Source and scope

The canonical integral universal lift, its precise two-embedding character and the full old Robert normalization are proved in [the mixed Coleman row](R102-supplement-the-integral-mixed-coleman-row-and-critical-carry.md), using Tsuji’s published reciprocity and the author’s explicit account. The usual finite local row and the actual signed-minor presentation are the registered mother and second-curve results linked there. The present table keeps the same inputs for every $(j,h)$. Its polynomial can vanish identically, and it supplies no comparison between different study primes. The current infinite-prime gaps remain those in [GAPS](../GAPS.md).
