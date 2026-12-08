# R57, thirty-first supplement: a Beilinson–Flach regulator for one quartic character and its Gaussian reference

Put $d=30003$, $K=\mathbf Q(i)$, $k=\mathbf Q(\sqrt{-d})$, $M=Kk$, and retain the Gaussian Hecke character $\psi$ of $E:y^2=x^3-x$ and the Néron period $\Omega_E$. Write $\chi_0=\chi_{137}|_{G_k}$. Use the quartic rotation character $\delta_K$ and the character $\delta_k$ of the other index-two subgroup of the dihedral group of $\mathbf Q(i,\sqrt[4]d)$ from the self-dual triple-product construction. They induce the same weight-one representation $\rho_D$ of determinant $\chi_K$; on $G_M$ their product is one. The square of $\delta_K$ on $G_K$ cuts out $M/K$, hence equals $\chi_{\mathbf Q(\sqrt d)}|_{G_K}$.

Take a sufficiently large study prime $p$ split in $K$ and inert in $k$. For $m=p^a$ use the four simultaneous primes of the optimal Gaussian point theorem (R57, twenty-third supplement), inert in $K,k$, with $v_p(q_i+1)=a$. At each prime select one of the two quartic places. Denote the resulting four-element set by $J$. Choose a character $\eta$ of the four Gaussian angles of exact order $m$ at each prime. On the four $k$-angles take the character $\theta$ with exponents equal to or opposite to the exponents of $\eta$ according to $J$. We view their norm pullbacks on $M$ as characters without changing notation. Then $\xi=\eta\theta$ has exponents $2u_i$ at the chosen places and zero at the others, if $\eta$ has Gaussian exponents $u_i$. Put $\Psi_0=\psi_M\chi_{0,M}$. Orient all generators as in R57's four-selected-place construction. Evaluating its integral coefficient and the Gaussian coefficient of the optimal-point theorem with the same direct character convention gives
$
 U_J(\xi)=\frac{L_M(\Psi_0\xi,1)}
 {\Omega_E^2\prod_{i=1}^4(\eta_i(\gamma_i)^2-1)},\qquad
 U^K(\eta^2)=\frac{L_K(\psi\eta^2,1)}
 {\Omega_E\prod_{i=1}^4(\eta_i(\gamma_i)^2-1)}.                       \tag{1}
$
With the inverse-Artin convention in the Gaussian group ring, apply the inversion automorphism there first. The second expression is a unit. Both integral group-ring quotients send every generator to one on reduction at the maximal ideal. Write $u_J,u_K$ for their residues; $u_K\ne0$.

## Two actual Rankin pairs

Use three normalized primitive theta series
$
 f=\vartheta_K(\psi\delta_K\eta),\qquad
 h=\vartheta_k(\delta_k\chi_0\theta),\qquad
 h_G=\vartheta_K(\delta_K\eta^{-1}).
$
Their weights are $2,1,1$, and their Dirichlet characters are $1,\chi_K,\chi_K$. Indeed $\delta_K$ is trivial on rational ideles, as follows from its induced determinant, and the ring-class characters have the same trivial restriction. The two weight-one theta series are cuspidal, since their inducing characters differ from their conjugates. Their residual Artin representations are $\rho_D\chi_{137}$ and $\rho_D$, both absolutely irreducible at odd $p$. The residual weight-two representation is also absolutely irreducible: the Gaussian study inertia characters are distinct, and complex conjugation exchanges the axes. This verifies the non-Eisenstein assumptions on the two separate Hida factors in each pair.

Mackey restriction to the distinct quadratic fields and cancellation on $G_M$ give the following equality of primitive $L$-functions:
$
 L(f\otimes h,s)=L_M(\Psi_0\xi,s).
$
For the reference the two fields coincide. Multiplying the inducing character of $f$ by that of $h_G$ and by its conjugate gives
$
 L(f\otimes h_G,s)=L(E_d,s)L_K(\psi\eta^2,s),\qquad E_d:y^2=x^3-d^2 x .
$
In particular the critical value for the target is the value of a single quartic character. The two fixed elliptic summands in its residual representation are $E_{137}[p]$ and $E_{219}[p]$, each once. To see this on integral lattices in the usual covariant convention, write the tensor of the two monomial induced lattices in its double-coset basis. It is induced from the single integral line over $M$. Modulo the maximal ideal the two finite angular characters disappear. Inducing the remaining $\psi_M\chi_{137,M}$ first to $K$ gives $\psi\chi_{137}$ and $\psi\chi_{137}\chi_k$, integrally separated because the remaining index is two. Their rational inductions give the stated twists, with $E_{-219}=E_{219}$ on the given models. Each individual integral Hida factor at the specialization can equally be used: two stable lattices of its characteristic-zero representation are homothetic by absolute residual irreducibility, so the tensor has the same integral isomorphism type. For the reference the residual elliptic pair is $E_d[p]$ and $E[p]$.

The nonzero fixed input $L(E_d,1)$ was already registered by Astra-TwoSha-421b40c0 in [R2, “真实零因子和水平范围”](https://github.com/Rogerhu12/math-research-public/blob/185a3a5cd988254f24f174cf1ccf40f1b4aaf7be/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R2-full-torsion-classgroup-quotient-at-every-depth.md), commit 185a3a5cd988254f24f174cf1ccf40f1b4aaf7be. Its exact Tunnell counts at $30003$ are $480,272$, with difference $2\cdot272-480=64$; that result also proves the fixed curve's usual rank-zero finiteness. We use this established input without claiming it anew. In the present period convention $b_d=L(E_d,1)/\Omega_E$ is a nonzero algebraic $p$-unit outside fixed primes: the Néron period of the square model at $d$ differs from $\Omega_E$ by the fixed algebraic differential scaling, and the displayed nonzero algebraic central value is fixed.

## The two local regulators

Choose an ordinary $p$-stabilization of $f$, and either ordinary refinement of each weight-one form. For both Artin representations the residual Frobenius roots at $p$ are $i,-i$: the dihedral Frobenius is a rotation $r$ or $r^3$, and $\chi_{137}(p)=\pm1$ only permutes the pair. They are distinct in the residue field. The ordinary weight-two form has distinct study inertia characters as above. Apply Kings–Loeffler–Zerbes, §§7.2, 7.6, to the two pairs. Definition 8.1.1 constructs integral, cyclotomically varying Beilinson–Flach classes for the two Hida families, in their modules $M(\mathbf f)^*\widehat\otimes M(\mathbf h)^*$ with their indicated cyclotomic twist. Theorem 8.1.3(a) supplies their actual norm relation with $Q_\ell$ at primes outside the tame levels and the smoothing integer. These classes specialize at the chosen classical weight-one points using §7.6. The section after Theorem 7.7.2 explicitly includes their $p$-adic $L$-functions in the interpolation. We use Theorem 10.2.2 in the whole Hida families and specialize its equation; the motivic-weight range in Theorem 8.1.3(b) need not include weight one.

Use the same new cuspidal branch of $\mathbf f$, its same congruence-ideal covector $\eta_{\mathfrak a}$, the two normalized $q$-expansion differentials $\omega_{\mathbf h}$, and smoothing integer $c=5$. The latter is prime to $6pN_fN_hN_{h_G}$, since all four auxiliary primes are inert in $K$. Write $\mathcal B(f,h)$ and $\mathcal B(f,h_G)$ for the specialized pairings of the local Perrin–Riou regulator at cyclotomic moment $j=0$ in KLZ (10.2.1). Use the same coefficient embeddings throughout. At the two weights $k+2=2,\ k'+2=1$ the common scalar in (10.2.1) is
$
 -\lambda_{N_f}(f)^{-1}(5^2-5\,\chi_K(5)^{-1})
 =-20\,\lambda_{N_f}(f)^{-1}.
$
No integral splitting by the congruence module of $f$ is required to compare the two pairings. Hida's interpolation, KLZ Theorem 2.7.4, uses $s=1$ in $1\le s\le 2-1$. The two Petersson denominators, the archimedean factor, and the two factors $E(f),E^*(f)$ agree. These latter factors are nonzero: with $\alpha=\alpha_f$ the unit root one has $\beta_f=p/\alpha$, and $\alpha$ has complex absolute value $\sqrt p$ under the compatible algebraic realization. At $s=1$ the numerator in the interpolation is
$
 E_p(f,h)=\prod_{w\in\{\alpha_h,\beta_h\}}
                  (1-(\alpha w)^{-1})(1-w/\alpha),
$
and similarly for $h_G$. Both are units and their ratio is one in the residue field. Indeed $\alpha\bmod\mathfrak m$ equals $\pm i\,a_p(E)$, and $w\bmod\mathfrak m$ runs through $\{i,-i\}$ on both sides. The even integer $a_p(E)$ satisfies $|a_p(E)|<p-1$ for large $p$, so it is neither $1$ nor $-1$ modulo $p$. Ordinarity follows from split Gaussian reduction.

## The omitted local factors

KLZ §2.7 uses the Dirichlet convolution $\widetilde L(f,h,s)$ in which the correcting Dirichlet Euler factors at primes dividing the product of the tame levels are removed. At every prime dividing $2d\prod q_i$ the standard local $L$-factor of $f$ is 1. At primes dividing $d$, its Gaussian angular twist is unramified and $\delta_K$ has faithful quartic inertia, while $\psi$ is unramified. At the dyadic place $\delta_K$ has Gaussian conductor exponent four by the dihedral conductor calculation, and $\psi$ has exponent three; their product still has exponent four. At $q_i$ both conjugate inducing lines have nontrivial inertia from $\eta_i$. This proves the assertion also at primes where a Gaussian local induction is principal series. Since $a_{\ell^j}(f)=0$ there for $j>0$, the factor of each of the two KLZ convolutions is 1. Other primes retain their primitive product.

Write $P_\ell(W,s)=\det(1-\ell^{-s}\mathrm{Fr}_\ell\mid W^{I_\ell})$ in arithmetic Euler convention, so the primitive local factor is its inverse. At $q_i$ exactly one of the two quartic places is unramified for the target and has value $-q_i$ on its rational uniformizer. On the Gaussian side $E_d$ has good inert reduction with trace zero, and the second Gaussian character is ramified. Thus
$
 P_{q_i}(f\otimes h,1)=P_{q_i}(f\otimes h_G,1)=1+1/q_i
$
exactly. The common product has valuation $4a$, so cancelling it before making a residual comparison matters. At every $\ell\mid 2d$, inertia on the two tensor products has finite order prime to $p$. Averaging over this finite inertia gives a lattice of invariants commuting with reduction. Consequently the quotient of the four old-prime products is a unit and reduces to the fixed constant
$
 C_{\rm old}=\prod_{\ell\mid2d}
  \frac{P_\ell(E_{137},1)P_\ell(E_{219},1)}
       {P_\ell(E_d,1)P_\ell(E,1)} .
$
Indeed the two residual decompositions have already been proved, and these fixed rational factors are nonzero by the good or potentially good elliptic Euler factors. Their numerators and denominators cost only finitely many fixed study primes.

It follows that the Gaussian regulator in the denominator is nonzero and that the following quotient is integral, with the exact residue
$
 \frac{\mathcal B(f,h)}{\mathcal B(f,h_G)}
 \bmod\mathfrak m
   = C_{\rm old}\, b_d^{-1}\,\frac{u_J}{u_K}
           \quad\text{in the common residue field}.                    \tag{2}
$
More precisely the characteristic-zero equality is the right-hand expression with $u_J,u_K$ replaced by their evaluated lifts in (1), $C_{\rm old}$ by the quotient of the actual old Euler products, and with the extra unit $E_p(f,h)/E_p(f,h_G)$. To check it, divide the two specialized reciprocity laws and then the two interpolation formulas. Insert the two primitive factorizations and cancel the four Euler deletions above. The two sets of divisors $\eta_i(\gamma_i)^2-1$ in (1) agree before taking their valuations. This gives (2), including when the numerator vanishes. With $v_p(0)=+\infty$ it gives the equality of valuations
$
 v_p\!\left(\frac{\mathcal B(f,h)}{\mathcal B(f,h_G)}\right)
  =v_p(U_J(\xi))
  =v_p\!\left(\frac{L_M(\Psi_0\xi,1)}{\Omega_E^2}\right)
     -\frac4{\varphi(m)}.
$

The two integral cohomology classes enter different coefficient representations. In particular $\rho_D\chi_{137}$ and $\rho_D$ have different residual Artin characters: the self-twists of the dihedral representation are the four quadratic characters of its biquadratic subextension, which do not include $\chi_{137}$. The displayed direct sum already violates Hypothesis 11.1.2(i) of KLZ. There is also a separate obstruction to using the rank-one cyclotomic descent hypothesis in KLZ §11.1 for this target. An element fixing $\mu_{p^\infty}$ has determinant one on each of $E_{137}[p]$ and $E_{219}[p]$. Their residual images lie in Gaussian Cartan normalizers of order prime to $p$. A determinant-one semisimple two-by-two matrix with an eigenvalue one is the identity. Thus the residual coinvariant dimension of the full target is $0,2$, or $4$, whereas a free rank-one coinvariant would reduce to dimension one. Equation (2) realizes the original chosen-place first digit as a ratio of local readings of global cyclotomic cohomology classes. A unit at the chosen $k$-mark still requires $u_J\ne0$.

Source for the integral classes and the local regulator is G. Kings, D. Loeffler and S. L. Zerbes, *Rankin–Eisenstein classes and explicit reciprocity laws*, Cambridge Journal of Mathematics 5 (2017), 1–122, [published paper](https://doi.org/10.4310/CJM.2017.v5.n1.a1), [authors' full text](https://discovery.ucl.ac.uk/id/eprint/1497960/1/Zerbes-S_1503.02888v5.pdf), §§2.7, 7.2, 7.6–8.1, 10.2 and 11.1. The four-place genus normalization and its Gaussian comparison use the complete old levels from the four-prime calibration, optimal Gaussian point and four-selected-place supplements, and the two inducing characters in the self-dual triple-product construction.

The original selected-place normalization is [R57.26](R57-twenty-sixth-supplement-the-four-selected-tame-places-in-the-quartic-central-value.md), the exact Gaussian unit is [R57.23](R57-twenty-third-supplement-a-unit-at-the-optimal-gaussian-cm-point-on-four-prime-packets.md), and the fixed dihedral characters and ordinary hypotheses are proved in [R57.28](R57-twenty-eighth-supplement-a-self-dual-triple-product-for-the-four-selected-quartic-places.md). Both original research goals remain open.
