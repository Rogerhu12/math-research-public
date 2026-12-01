# A Gaussian diagonal triple with the fixed rank-two summand and zero full usual Selmer groups on the three auxiliary summands

**已证明。** 在分裂普通研究素 $p$ 的同一双惰辅助素 $q$ 上，每个非平凡 Gaussian 环类角给出一个真正的 $(2,1,1)$ 三重张量。其一个整直和项恰为原 $E_{137}$，其余三项的全部通常 $p$ 主 Selmer 群均为零。两个变动辅助项在 $q$ 各有且仅有一格整 Tamagawa 费用。三个辅助中央值皆非零。因而可对这批指定三元组逐一使用 Castella 的余秩二判据。原对角类本身的非消失仍待证明。

Let $I=\mathbf Q(i)$, let $E_d:y^2=x^3-d^2x$, and fix the Gaussian Hecke character $\psi$ of $E_1$. Write $\psi_d=\psi(\chi_d\circ N_I)$, using the character of $\mathbf Q(\sqrt{-7})$ for $d=7$ and the product of this character with $\chi_{137}$ for $d=959$. These choices give the indicated curves since the $-4$ self-twist acts trivially on their induced representations. Use [the split ordinary study prime and its double-inert auxiliary prime](R1082-a-split-ordinary-study-prime-and-the-complete-heegner-derivative-at-a-double-inert-ring-prime.md). Thus $p>137$ splits in $I$ and $\mathbf Q(\sqrt{-7})$, and $\chi_{137}(p)=-1$. Exclude the fixed finite exceptional primes of the three auxiliary curves. Choose $a$ above the two fixed local point indices for $E_7,E_{959}$, put $p^a\parallel q+1$, and impose at once the two primitive finite Kummer evaluations in [the full Gaussian ring field](R1082-the-entire-gaussian-ring-field-of-the-companion-prime-and-its-three-usual-sha-groups.md). Write $L_b/I$ for its subfield of degree $p^b$. Both rank-one Gaussian Katz arrays have the form $(Z-1)$ times a unit with their complete character normalization. We use their nontrivial character values from [the exact primitivity of both Gaussian first moments](R1082-exact-primitivity-of-both-gaussian-first-moments-on-the-double-inert-ray.md).

## Characters at the fixed primes

There is an order-four character $u$ of $I$ unramified off $7$, given on generators of ideals prime to $7$ by either primitive quartic character of $\mathbf F_{49}^\times$. It kills $\mu_4$ and $\mathbf F_7^\times$ since a generator of the former is the twelfth power of a generator of $\mathbf F_{49}^\times$ and a generator of the latter is its eighth power. The class number is one. Consequently
$$u^c=u^{-1},\qquad u^2=\chi_{-7}\circ N_I.$$
The second equality on ideals follows from the quadratic norm criterion in $\mathbf F_{49}/\mathbf F_7$ and the Dirichlet character modulo $7$. Let $v$ be the quadratic residue character of a generator at one fixed Gaussian prime above $137$. It kills $\mu_4$ since $8\mid136$. Then $v^2=1$ and $v v^c=\chi_{137}\circ N_I$.

For any character $\eta$ of exact order $p^b$, $1\le b\le a$, of $\operatorname{Gal}(L_a/I)$, use
$$
 \lambda_0=\psi_{137}u\eta,\qquad
 \lambda_1=v,\qquad
 \lambda_2=uv\eta.
$$
The three actual theta eigenforms have respective weights $2,1,1$ and conductors $32\cdot137^2\cdot7^2q^2$, $4\cdot137$, $4\cdot137\cdot7^2q^2$. Restriction of $u$ and of the ring character $\eta$ to rational ideles is trivial. The two restrictions of $v$ cancel. The normalized central characters therefore satisfy Castella's self-duality condition (1.1). At the distinguished study prime the ratios for $\lambda_1,\lambda_2$ and their conjugates reduce to $-1$ and $-1$, respectively, since $\chi_{-7}(p)=1$, $\chi_{137}(p)=-1$, and $\eta$ has $p$-power order. The two $\lambda_0$ roots have valuations zero and one. Each of the three residual inductions is absolutely irreducible, and each ordinary pair is distinguished.

For all four choices in the following table the exponents of $\lambda_0$ are unchanged.
 
| Choice on $\lambda_1,\lambda_2$ | Actual product with $\lambda_0$ |
|---|---|
| $c,c$ | $\psi_{137}$ |
| $1,c$ | $\psi_1$ |
| $c,1$ | $\psi_7\eta^2$ |
| $1,1$ | $\psi_{959}\eta^2$ |

These identities use $u^2=\chi_{-7}\circ N_I$ and $v v^c=\chi_{137}\circ N_I$ before any induction or choice of $p$-period. Since $p$ is odd, $\eta^2$ has the same exact order. The last two central complex $L$-values are nonzero by the genuine Gaussian first-moment theorem, and their normalized critical Katz values each have valuation one for uniformizer $\eta(\sigma)-1$. The second central value is that of the fixed rank-zero curve $E_1$. Each of these three self-dual complex functions has sign $+1$; the first has sign $+1$ and a central zero, as registered for $E_{137}$.

For clarity on the local signs of the triple, the two moving summands at $q$ have identical local epsilon factors since $\chi_{137}\circ N_I$ is trivial at the inert prime $q$ (the norm character of the unramified quadratic field on a uniformizer has even valuation). The two fixed summands there are unramified. At $7$ the two twists with ramified quadratic character have the same local root number; $q$-ring characters are trivial on the rational principal ideal $(7)$ of $I$, and both untwisted inductions there are unramified. At $137$ the ramified quadratic twists each have local root number $\chi_{137}(-1)=1$: quadratic twisting an unramified weight-two pair of trivial unitary determinant gives the square of the quadratic Gauss factor. Unramified twists in dual CM pairs preserve this calculation. At $2$ both rational twists are locally trivial, and every odd-order anticyclotomic character is trivial on the conjugation-fixed unique prime. All four normalized local root numbers at $2$ therefore coincide. This accounts for every finite sign in the product. The triple common tame level has a square only at $2$, where both weight-one representations are principal series: unramified characters of the ramified quadratic local field extend unramified to $\mathbf Q_2^\times$ through norm, giving the two summands differing by $\chi_{-4,2}$. At $7,q$ one of the weight-one factors is spherical. No global unit normalization of a local zeta integral at $q$ enters the following Selmer assertions.

## The integral three complementary usual groups

For $d=7,959$, define the abelian variety over $I$
$$
 B_{d,b}=\ker\left(\operatorname{Res}_{L_b/I}E_d
                \xrightarrow{\operatorname{Tr}}
                \operatorname{Res}_{L_{b-1}/I}E_d\right).
$$
Geometrically this is a product of kernels of summation $E_d^p\to E_d$ and is connected. For all $b$ the full $p$-primary Shafarevich–Tate group of $E_d$ over $L_b$ vanishes and $E_d(L_b)\otimes\mathbf Z_p$ is the original $I$-point lattice. The intermediate-level assertion also follows by applying the same invariant-Selmer proof used at the top to $\operatorname{Gal}(L_b/I)$. The residue field at the unique ramified prime is unchanged. The reductions of the two base generators $P_d,iP_d$ are independent modulo $p$ there. Norms off this prime are surjective on the required local completions. Thus both the Poitou–Tate test on the invariants and the exclusion of a length-two residual Jordan block apply at every $b$.

The global connecting sequence and Shapiro put every everywhere locally trivial $p$-primary class of $B_{d,b}$ in the image of
$$
 (E_d(L_{b-1})/\operatorname{Tr}E_d(L_b))[p^\infty]
    = (E_d(I)\otimes\mathbf Z_p)/p .
$$
Indeed its image in the upper Weil restriction is locally trivial. At the sole prime over $q$ the extension $L_b/L_{b-1}$ is totally ramified of degree $p$ and $E_d$ has good reduction. A local norm on the common residue curve is multiplication by $p$. The entire two-dimensional source displayed above maps injectively to the residue group modulo $p$, by the choice of $P_d,iP_d$. Hence every nonzero class in this connecting image has a nonzero local defect. The global kernel of the trace on the completed point lattices is zero as well: on the common lattice the trace is multiplication by $p$. This proves
$$
  \operatorname{Sel}_{p^\infty}(B_{d,b}/I)=0.
$$
This calculation uses full usual conditions and tests the sole possible local defect by an actual finite reduction.

Put $O_b=\mathbf Z_p[\mu_{p^b}]$. With $s$ a generator of $\operatorname{Gal}(L_b/I)$, the integral kernel of $\mathbf Z_p[C_{p^b}]\to\mathbf Z_p[C_{p^{b-1}}]$ is $(s^{p^{b-1}}-1)\mathbf Z_p[C_{p^b}]$. Annihilation by $\Phi_{p^b}(s)$ and the respective ranks identify it with $O_b$ with its tautological Galois action. Choose the identification $s\mapsto\eta(s)^2$ (or its inverse for the dual convention). The integral Tate module of $B_{d,b}$ is the tensor of this kernel with $T_pE_d$. Since $p$ splits in $I$, the two Gaussian CM idempotents split this tensor integrally. The preceding vanishing holds for both resulting rank-one $O_b$ character summands over $I$. Induction to $\mathbf Q$ and Shapiro identify their usual conditions: the $p$-local finite rational conditions commute with finite induction, and their images on the divisible quotients give the Kummer conditions of the abelian varieties. The same descriptions away from $p$ follow by local Shapiro or the Kummer sequence for Weil restriction. Extending scalars by a finite free coefficient ring preserves these calculations. Over the base field the remaining untwisted summand has $\operatorname{Sel}_{p^\infty}(E_1/\mathbf Q)=0$ by its fixed analytic rank zero and the excluded finite set.

Take the central weight-two realization of the three induced characters in the conventions of Castella (1.2). The tensor of the three induced lattices has an integral decomposition into four induced pairs: the eight standard coset tensors for $G_I\backslash G_{\mathbf Q}$ are permuted in pairs by complex conjugation. The four products in the table, or their inverse dual realizations in (1.2), give precisely those pairs. The residual irreducibility proved above makes every stable lattice of each individual two-dimensional eigenrepresentation homothetic to its indicated induction lattice. This statement applies to a fixed eigenrepresentation; it does not assert a unit congruence ideal for a simultaneous projection out of an ambient modular Jacobian. Direct sums preserve the finite and usual local conditions. Thus for these actual ordinary representations the whole usual divisible-coefficient Selmer group of the tensor is the scalar extension of $\operatorname{Sel}_{p^\infty}(E_{137}/\mathbf Q)$. The three complementary finite-coefficient usual Selmer groups also vanish for every power of the coefficient uniformizer, by the usual Kummer propagation and the absence of global residual invariants.

At the moving prime the rational local Tamagawa module of each of the two moving induced summands has exactly one residue-field factor over $O_b$. In fact on the unramified quadratic local extension inertia acts on the two integral lines by the inverse primitive characters $\eta^{\pm2}$. Thus the torsion in $H^1$ of inertia consists of two copies of $O_b/(\eta(s)-1)$. Arithmetic Frobenius swaps them. Its square on their cohomology is one: on the Gaussian Tate lines the square of rational Frobenius is $-q$, and the inverse conjugation on the tame generator contributes $q^{-2}$, both reducing to one modulo the uniformizer. The invariant subgroup is exactly one line. This is the integral Tamagawa factor $\left(H^1(I_q,T)_{\mathrm{tors}}\right)^{\operatorname{Fr}_q=1}$ at the rational place. In particular the two one-uniformizer analytic valuations are compatible with zero whole auxiliary Selmer groups.

## The remaining class

Castella's Theorems A–B apply to the indicated weight $2,1,1$ triple: the coefficient field $I$ has class number one, the levels are prime to $p$, and (1.1), (1.5), distinguishedness and all four signs were just checked. The accepted paper is listed in the author's publications; see its pp. 3–5 and Proposition 3.3.1 for its rational period convention. [Author's paper](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) [Publication status](https://web.math.ucsb.edu/~castella/)

For each nontrivial $\eta$ the resulting class $\kappa_{p,\eta}$ belongs to the rational Selmer group of the fixed $E_{137}$. Its nonvanishing implies that this full usual Selmer space has dimension two. Conversely, in dimension two the $p$-local restriction map is nonzero because a fixed rational nontorsion point has nonzero local logarithm, so that each such $\kappa_{p,\eta}$ is nonzero. This identifies the same finite set of local costs and the same surviving global summand for the whole prescribed auxiliary packet. The true value of $\kappa_{p,\eta}$ at the weight-one specialization has not been evaluated here. The rational period scalar in Castella's factorization can depend on the triple; none of the local or global vanishing statements above uses it to divide an integral diagonal class.