# The degree and residue characters of the actual scalar at arbitrary marker primes

Continue R98, with all its fixed directions, $b$, and original marked forcing. No symbol in this note is substituted for the original principal Mellin product. Write $m=p-1$ or $p+1$ according to the Gaussian splitting type, and $\gamma_i=\epsilon_i g^{l_i}$ as in R98, with $\min_i v_p(l_i)=0$. On each tame character $\chi$, including characters of arbitrary order, the original local scalar over an unramified valuation ring $O$ is exactly
$$
 L_\chi(T)=\sum_{e\in{\cal E}}c_e\,\chi(\epsilon^e)(1+T)^{e\cdot l},
 \qquad {\cal E}=\{0,\pm e_i,\pm2e_i,\ \pm e_i\pm e_j:
                       (i,j)=(1,2),(3,4),(5,6),(7,8)\}.         \tag{1}
$$
Here the last $(i,j)$ condition applies only to the mixed terms. The 49 constants $c_e$ are the Laurent coefficients of R97's actual $A_b$, lie in $\mathbf Z[\sqrt{-b}]$, and are nonzero. The constant and the one-coordinate terms of each real block follow by expanding $(Z+Z^{-1}-2)^2$ and the four indicated products; all one-coordinate contributions in a block have the same sign. The two blocks have independent nonzero real and imaginary constant parts. Discard the finitely many places dividing the coefficients or the fixed old denominators. The following conclusions include the places splitting in $\mathbf Q(\sqrt{-b})$.

**No common $p$-factor.** For different $e$, the exponents $e\cdot l$ are distinct in $\mathbf Z_p$. Equality would force $\gamma^{e-e'}$ to be a root of unity in a completion and hence globally, contradicting the eight distinct Gaussian prime supports. Some finite quotient $\mathbf Z_p/p^h$ therefore separates all the exponents. Its group ring receives a nonzero reduction of (1), since each Dirac coefficient is a unit. Consequently $\mu(L_\chi)=0$ for every $\chi$. Write $\lambda_\chi$ for the degree of its distinguished Weierstrass polynomial in the variable $T=g-1$.

**A bound independent of $p$ on the principal branch.** For the principal character,
$$
                         4\le\lambda_1\le48.                   \tag{2}
$$
The lower bound follows from the exact fourth-difference identity. For the upper bound, divide the eight-dimensional unit cube into $\lfloor(p-1)^{1/8}\rfloor^8<p$ boxes. Two of the $p$ points $v(l_i\bmod p)/p$ on the real torus, $0\le v<p$, lie in one box. Their difference gives $k\in\mathbf F_p^\times$ and signed integers $a_i\equiv k l_i\bmod p$ of size $O(p^{7/8})$, not all zero. Use an integer representative of $k$ prime to $p$. The substitution $T\mapsto(1+T)^k-1$ is an automorphism preserving $\lambda$. Modulo $(p,T^p)$, (1) after this substitution is the Laurent polynomial
$$
                 P(Z)=A_b(\chi(\epsilon_i) Z^{a_i}:1\le i\le8),
                 \qquad Z=1+T .
$$
Over characteristic zero, if the phases have finite order $d$, $P\ne0$: on $|Z|=1$ each of its eight symmetric second differences is real nonpositive. Choose $Z$ with at least one nonzero difference, possible since some $a_i\ne0$. The two real nonnegative blocks and the phase $\sqrt{-b}$ then prevent their sum from vanishing. Each coefficient after equal Laurent exponents are collected is an algebraic integer in $\mathbf Q(\mu_d,\sqrt{-b})$, with complex conjugates of size at most a single fixed bound $C_b>1$ (the sum of the absolute values of the 49 constants and their conjugates is sufficient). If
$$
                                 p>C_b^{\,2\varphi(d)},          \tag{3}
$$
some coefficient remains a local unit, by taking its absolute norm. For $P$, all exponents lie between $-2\max |a_i|$ and $2\max |a_i|$, so distinct collected exponents are distinct modulo $p$ once $p$ is sufficiently large. A nonzero Laurent polynomial on at most 49 such exponents cannot vanish to order 49 at $Z=1$: its first 49 logarithmic derivatives give a Vandermonde system over the residue field. This argument proves (2) and more generally gives $\lambda_\chi\le48$ under (3). In fact if $\chi$ is nontrivial on some $\epsilon_i$ then at $Z=1$ the same positivity and norm proof gives $\lambda_\chi=0$ under (3). If all $\chi(\epsilon_i)=1$, its entire symbol equals $L_1$ even while the original source measure on that character is different. The large-$p$ thresholds in the box and Vandermonde estimates depend only on the fixed eight directions and $b$.

At an ordinary prime change back to the original wild Mellin parameter $T_0$, whose generator has depth one. Substitution $T=(1+T_0)^{p^t c}-1,\ c\in\mathbf Z_p^\times$, multiplies $\lambda_\chi$ by $p^t$. In particular at $t=0$ the actual principal scalar has at most 44 additional interior zeros after the four mandatory zeros are removed, counted with multiplicity. They need not be nonzero: the zero at the origin may itself have higher multiplicity.

For the original measure this statement has a finite-precision consequence. On any ordinary branch the condition for the unit-annulus equation of R98 at precision $p^v$ is divisibility of
$$
 (\chi(\epsilon_j)(1+T_0)^{p^t c l_j}-1)\,M_{137,\chi} M_{219,\chi}
$$
by its actual $L_\chi$ modulo $p^v$, up to simultaneous character inversion in the Mellin convention. Since $\mu=0$, this is equivalent to the vanishing of the remainder modulo the distinguished polynomial. In the quotient by a distinguished polynomial of degree $D_\chi=\lambda_\chi p^t>0$, $T_0^{D_\chi}$ is divisible by $p$; thus the numerator modulo $T_0^{vD_\chi}$ is enough modulo $p^v$. A unit symbol is automatically solved. The original nonunit annuli are still reconstructed by R65's bounded multipliers as in R98. This uses the actual marked Mellin coefficients; it is not an evaluation of their zeros. Character orders or depths for which (3) fails do not inherit the low-order estimate from (2).

**How many tame branches can fail.** Uniformly at every sufficiently large study prime,
$$
 \begin{aligned}
 \#\{\chi:\lambda_\chi>0\}&\ll m/(\log p)^{1/8},\\
 \#\{\chi:\lambda_\chi>48\}&\ll m/(\log p)^{1/7}.              \tag{4}
 \end{aligned}
$$
Here and below the constants may depend on the fixed directions and $b$. Choose a primitive residue character so that $\chi$ has exponent $a\bmod m$, and let $u_e$ be the corresponding residue of $\epsilon^e$ in the finite field. All lie in $\mathbf F_{p^2}^\times$. Ratios have the same orders as the reductions of the fixed $\gamma^{e-e'}$. All the $u_e$ are distinct for large $p$, and the minimum order $L$ of $u_e/u_{e'}$ satisfies $L\gg\log p$. Indeed, if a fixed nontorsion Gaussian ratio has order $d$ at $p$, the nonzero numerator of its $d$-th power minus one has absolute norm at least $p$ and at most $C^d$. There are only finitely many ratios.

For comparison, Z. Kelley, *Roots of sparse polynomials over a finite field*, LMS J. Comput. Math. 19 (Special issue A) (2016), 196–204, Theorems 2.2–2.3, [published text](https://doi.org/10.1112/S1461157016000334), gives a general bound implying zero density at most $2L^{-1/(s-1)}$ for a sum on $s\ge2$ atoms. The subgroup reduction is explicit: take $Q=p^2$, $h=(Q-1)/m$, write $u_e=\zeta^{a_e}$ in $\mu_m$, and apply the full-field theorem to $\sum c_eX^{ha_e}$. Its root count is $h$ times the required one; its largest vanishing coset has size at most $(Q-1)/L$. Dividing the published bound by $h$ yields the stated density. The proof below improves the exponent for the actual fixed support and is independent of that general bound.

For the actual sparse scalar one can improve these general estimates using its exponent lattice. For any fixed support subset ${\cal S}\subseteq{\cal E}$ whose affine lattice span has rank $d>0$, choose a basis for the integral lattice generated by $e-e_0$, $e\in{\cal S}$, with $e_0$ one atom. All coordinates in these bases are bounded by a fixed constant, since there are finitely many subsets. The associated $d$ multiplicative characters of the exponent parameter have values in $\mu_m$. Write them as $\zeta^{b_i}$. Use $L$ multiples of the point $(b_i/m)_i$ and fewer than $L$ boxes in the real $d$-torus to choose $1\le k<L$ with $|kb_i\bmod m|\ll mL^{-1/d}$, using signed representatives. For $c=\gcd(k,m)$, parametrize each of the $c$ cosets of $k(\mathbf Z/m)$ by $a=a_0+kv$, $v\bmod m$, with multiplicity $c$. After removing the nonvanishing starting monomial, the resulting Laurent polynomial in $\zeta^v$ has exponent span $O(mL^{-1/d})$. Its distinct atoms remain distinct modulo $m$: an equality would say $(u_e/u_{e'})^k=1$, whereas all ratio orders are at least $L>k$. Each coefficient is a nonzero constant times $u_e^{a_0}$. The polynomial is therefore nonzero, so its root count in that coset is at most its span divided by $c$. Sum over the $c$ cosets. The zero density is $O(L^{-1/d})$. A single atom has no zeros.

Use all 49 terms for the first estimate in (4): the reduction of $L_\chi(0)$ is this exponential sum, and the support has lattice rank eight. For the second estimate partition the atoms by $e\cdot l\bmod p$. There are at least five nonempty bins from $0,\pm e_i,\pm2e_i$ for some unit $l_i$, so the smallest nonempty bin has at most nine atoms. Modulo $(p,T^p)$, the sums of coefficients in the bins are the weights of distinct exponents. If any bin has nonzero sum then the Vandermonde argument gives $\lambda_\chi\le48$. Thus the exceptional $a$'s must annihilate the exponential sum of the particular chosen bin. Its affine rank over $\mathbf Q$ is at most seven for every sufficiently large $p$. Indeed all its differences lie in the hyperplane orthogonal to the nonzero vector $l\bmod p$, and every nonzero rational-rank eight determinant that can occur belongs to a fixed finite list of nonzero integers. The lattice argument proves the second bound. It also follows that $\lambda_\chi\le48$ or $\lambda_\chi\ge p$.

For any fixed $0<\eta<1/2$, apart from $O_\eta(X^{1-2\eta}/\log X)$ study primes in $[X,2X]$, one can replace $\log p$ in (4) by $X^{1/2-\eta}$. Indeed the product of the cleared numerators of the $d$-th powers minus one for all the fixed ratios and $d\le X^{1/2-\eta}$ has logarithmic norm $O(X^{1-2\eta})$. Each exceptional prime in this interval contributes at least $\log X$.

These uniform bounds describe the actual local operators at general marker-split and nongenerating places. The density in (4) is taken over tame characters separately at a given study prime. It supplies no prescribed value on the principal character and no estimate for the actual marked numerator at an extra root.


## Registered sources and exact scope

The original scalar and field are [R97](R97-supplement-one-fixed-fourth-order-scalar-and-its-uncovered-cost.md), commit `295330a26fd71d5a42b435b6d23d7da185287eff`; the actual once-differenced target and annular comparison are [R98](R98-one-true-difference-of-the-original-fourth-order-inverse.md), commit `25ca599beab703fb6be0a9f9541f21dcda3c5836`. The original measures and their nonunit annuli remain those of R65. All counts here range over characters at a fixed prime, or over exceptions to a residue-order bound. They prove no nonvanishing statement for the two prescribed principal derivatives.
