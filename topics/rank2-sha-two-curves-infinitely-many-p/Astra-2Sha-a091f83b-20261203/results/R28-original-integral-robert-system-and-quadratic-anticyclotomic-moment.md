# A cohomological comparison with the twisted elliptic units and an integral degree-$p$ consequence

Retain the notation of the [normalized diagonal theorem](R28-two-normalized-diagonal-classes-and-the-usual-shafarevich-tate-groups.md). The elliptic-unit and integral finite-layer assertions below hold for **every sufficiently large split ordinary prime** $p\equiv1\bmod4$. Only the comparison (1) involving the BSV class requires the regular subfamily $(137/p)=(30003/p)=-1$ of that theorem. In particular $a=137,b=219,\ K=\mathbf Q(i),\ D_\infty/K$ is the anticyclotomic $\mathbf Z_p$-extension, and $\mathfrak p,\mathfrak p^*$ are ordered so that a $\mathfrak p$-Tate row $T_d=T_{\mathfrak p}E_d$ has the usual local conditions $(*,0)$. Use the parameter $1+U=\gamma$ for a generator of $\operatorname{Gal}(D_\infty/K)$; inversion or changing generator preserves the powers of its augmentation ideal. Write $R=L[[U,V]]$, $\Lambda=\mathbf Z_p[[U]]$, enlarging coefficients when taking period comparisons. Work at $\mathfrak p^*$ for the local regulators. Choose the **one fixed smoothing ideal** $\mathfrak a=(2+i)$, of norm five, for both elliptic curves and every sufficiently large study prime.

Let
$
 z_d=c_{d,\mathfrak a}(D_\infty)
       \in S_{\rm rel}(D_\infty,T_d)
$
be the actual Agboola–Howard twist of the ray elliptic-unit system at the original CM character of $E_d$. Precisely, for conductor $\mathfrak f_d$ of that character take the ray theta units $\Theta(1;\mathfrak m\mathfrak f_dp,\mathfrak a)$ and their norms of Agboola–Howard, §2.3, then twist $\mathbf Z_p(1)$ by $\psi_{d,\mathfrak p^*}^{-1}$ to $T_d$, and corestrict to the anticyclotomic layers. The norm-compatible classes at all those layers define $z_d$. The section below identifies even the full two-variable ray class with the two fixed marked functions of the original problem.

**Proposition.** With $d=a,d'=b$ on $h_+$, $d=b,d'=a$ on $h_-$, the actual BSV class $\kappa_d$, its $f$-regulator $\mathscr L_d$ and the global elliptic-unit class satisfy in $M_d\otimes_A R$
$
       \mathscr L_d(U,V)\ \kappa_d(U,V)
            =u_d(U,V)\,F_{d'}(V)\, z_d(U),
              \qquad u_d\in R^\times.                                  \tag{1}
$
For every sufficiently large split ordinary prime, regardless of the two quadratic symbols, the order of $z_d$ in the integral relaxed module for the augmentation ideal $(U)$ equals $t_d+\tau_d$, in the notation of the normalized diagonal theorem. In particular it is one if $\Sha(E_d/\mathbf Q)[p^\infty]$ is finite, and at least three if the latter group is infinite. There are no $p$-power denominators in the divisibility by $U^3$.

**Proof.** Agboola–Howard, Proposition 2.3.4, applies to $q=\mathfrak p^*$ without a non-anomalous hypothesis. At $F=D_\infty$ its map is an isomorphism of the local line with the group ring after the coefficient extension specified there. It sends $\operatorname{loc}_{\mathfrak p^*}z_d$ to the anticyclotomic Katz measure multiplied by the smoothing factor of §2.1, namely the image of $\operatorname{Tw}_{\psi_{d,\mathfrak p^*}}(\sigma_{\mathfrak a}-5)$. Its constant coefficient is $\psi_{d,\mathfrak p^*}(\sigma_{\mathfrak a})-5\ne0$ since the complex absolute value of the CM Frobenius eigenvalue is $\sqrt5$. At the augmentation the measure is therefore a unit times $F_d(U)$, allowing reversal of the group generator: in a one-variable DVR a nonzero series and its composition with inversion differ by a unit. The Katz convention agrees with the characteristic ideal in Agboola–Howard Theorem 2.4.17(1)(c) and with the one used for $e_d$ in the normalized diagonal theorem. In particular the exact local divisor of $z_d$ is $(U^{e_d})$.

We first extend the one-variable computation of R28 to every sufficiently large split ordinary prime. The only use of BSV in establishing the hypotheses of the two Selmer triangles there was to produce a nonzero reversed compact class. At any such ordinary prime Agboola–Howard, Proposition 2.4.3, gives $\operatorname{loc}_{\mathfrak p} z_d=0$ since the functional-equation sign is $+1$; the preceding fixed-smoothing reciprocity calculation gives $\operatorname{loc}_{\mathfrak p^*} z_d\ne0$. Thus $M_d\ne0$ in the relaxed compact group, and equality of their ranks and torsion-freeness of the local quotient imply $M_d=S_{\rm rel}$ after passage to $A$. Applying exactly the two triangles, transposition and derived specialization of R28 now gives $e_d=2t_d+\tau_d$ and $\dim_L H^2(C_{\rm rev})[U]=\delta_d$ at every such $p$. In particular $\tau_d\ge\delta_d$. The evenness of $\delta_d$ at these ordinary primes is the unconditional theorem of T. and V. Dokchitser for every elliptic curve over $\mathbf Q$ and every prime (Theorems 1.4 and 4.19 in the source below): both fixed curves have root number $+1$ and rational rank two. This extension needs no weight-one Hida specialization.

Restrict temporarily to the regular subfamily for the comparison with the geometric class. The local Agboola–Howard and BSV functionals are isomorphisms on the very same free line after extension to $R$. For BSV this is checked at the regular $(2,1,1)$ point in the normalized diagonal theorem. Hence there are units $v,w$ with $\operatorname{Col}_{\rm AH}(\operatorname{loc}\kappa_d)=v\mathscr L_d$ and $\operatorname{Col}_{\rm AH}(\operatorname{loc}z_d)=wF_d(U)$. The Katz factorization gives $\mathscr L_d^2=z F_d(U)F_{d'}(V)$ for a unit $z$; the two omitted rank-zero Katz factors are units. Apply the local functional to (1), using $u_d=vz/w$. Its localization is injective on the free global module $M_d\otimes_A R$ since $M_d\to L_{\mathfrak p^*}$ is injective of index $U^{t_d}$. This proves the *global-class* identity. At any split ordinary prime the same one-variable Coleman calculation and (7) of R28 give $\operatorname{ord}_{U}z_d=e_d-t_d=t_d+\tau_d$. At the base, the actual relaxed space equals the ordinary one, by the nonzero Kummer localization of a rational point and finite-level Poitou–Tate as in R28. Thus the constant term of $\operatorname{loc}_{\mathfrak p^*}m_d$ is zero and $t_d\ge1$. If $\delta_d>0$, then $\tau_d\ge\delta_d\ge2$ by the preceding argument, giving $t_d+\tau_d\ge3$. If $\delta_d=0$, $\tau_d=0$ and $e_d=2$ by the original alternating Mordell–Weil height result and its [ordinary Katz consequence](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md). Equation $e_d=2t_d+\tau_d$ gives $t_d=1$.

To pass to the *integral* module, Agboola–Howard, Lemma 1.1.9 and Proposition 2.4.4, give $S_{\rm rel}=\operatorname{Hom}_\Lambda(X_{\rm rel},\Lambda)$ of rank one. The finite module $X_{\rm rel}$ here means finitely generated over $\Lambda$, without a finiteness assertion for its underlying abelian group. For clarity, the dual of any such module is reflexive over this two-dimensional regular local ring. A finite free presentation realizes the dual as a kernel $M\subset \Lambda^n$ with torsion-free quotient embedded in $\Lambda^m$. Its nonzero quotient has depth at least one, so the depth lemma gives $\mathrm{depth}(M)=2$ (and if that quotient is zero the assertion is immediate). By Auslander–Buchsbaum $M$ is free. Thus the integral $S_{\rm rel}$ is free of rank one. The chosen $z_d$ belongs to it by construction. The image of any integral generator generates the characteristic-zero completed module $M_d=S_{\rm rel}\otimes_\Lambda A$. For a coefficient $f(U)\in\mathbf Z_p[[U]]$ its $U$-order does not change under $\mathbf Z_p[[U]]\to L[[U]]$; a nonzero coefficient remains nonzero. This proves the integral assertion.

### Exact recognition of the two original marked functions in the two-variable ray tower

Use the original function $R_d$ of [the marked Coleman units, (2)–(4)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md), on $E_1=\mathbf C/(\beta\mathcal O_K)$. Here $\beta$ is the specified real period and $\lambda=(1+i)^3$. Let $\alpha=-1+2i=i(2+i)$, a primary generator of $\mathfrak a$. The conductor of $\psi_1\chi_d$ is $\mathfrak f_d=d\bar\lambda\mathcal O_K$. To see this, $\psi_1$ has exact conductor $(1+i)^3$, with value the primary generator on odd ideals in its covariant arithmetic-Frobenius convention. At 2 the quadratic twist is unramified over $K$: $137\equiv1\bmod8$, whereas $\chi_{219}|_K=\chi_{-219}|_K$ and $-219\equiv5\bmod8$. At each odd prime dividing $d$, the twist is ramified quadratic of exponent one at all places above it, including the norm character on the unramified quadratic field at 3. It is unramified elsewhere.

Put $T=\beta/(d\bar\lambda)$ modulo the period lattice and $G_d=(\mathcal O_K/d)^\times$. Write $gT$ for the action on $T$ by the CRT scalar which is $g\bmod d$ and $1\bmod\bar\lambda$, and $\chi(g)=(N(g)/d)$. The full marked divisor is
$
       D_d=\operatorname{div}(R_d)=2\sum_{g\in G_d}\chi(g)
                                      \big([gT]-[-gT]\big).             \tag{4}
$
Indeed each nonzero Jacobi term in the original formula is indexed once by a unit modulo $d$, with residue $1\bmod\bar\lambda$. The fiber of $y/x$ at its value is $P,T_0-P$, $T_0=(0,0)$. In the numerator coordinates modulo $d\bar\lambda$, $T_0$ has residue 0 modulo $d$ and residue $2\bmod\bar\lambda$ (the sole nonzero point of $E[1+i]$). Hence $P\mapsto T_0-P$ permutes the marked positive terms with $g\mapsto-g$, preserving $\chi(g)$. The negative fibers give their negatives with opposite divisor multiplicity. None is a branch point since the annihilators include the odd factor $d$. This proves the factor 2 and the signs in (4). In particular $[\alpha]_*D_d=\chi_d(5)D_d$ since the residue of $\alpha$ at $\bar\lambda$ is 1 and $N\alpha=5$.

Let $\Theta_{\mathfrak a}(Z)=\Theta(Z;\beta\mathcal O_K,\mathfrak a)$ in the normalization of Agboola–Howard, §2.2, printed p. 1022. This is their normalized twelfth power in the following precise sense: its displayed product runs over all the nonzero $u\in E[\mathfrak a]$, with factors $(\wp(Z)-\wp(u))^{-6}$. Thus it is even and
$
 \operatorname{div}\Theta_{\mathfrak a}
       =12\big(5[O]-\sum_{u\in E[\mathfrak a]}[u]\big).
$
The discriminants in that definition cancel from every degree-zero marked product. Therefore equality of divisors, followed by evaluation at $O$, gives the exact rational function identity
$
 \prod_{X} \Theta_{\mathfrak a}(Z-X)^{n_X}
           =R_d(Z)^{60}\,R_d([\alpha]Z)^{-12\chi_d(5)},
        \qquad D_d=\sum_X n_X[X].                                    \tag{5}
$
In fact the left divisor is $12(5D_d-[\alpha]^*[\alpha]_*D_d)$. No support point of $D_d$ is in $E[\mathfrak a]$, and (4) and evenness give value 1 at $O$, as also on the right. This removes the constant ambiguity.

Here is the comparison at every finite level, including its tame character. Let $L_m=K(\mathfrak f_dp^m)$, $m\ge1$. Ray class reciprocity gives
$
 \operatorname{Gal}(L_m/K)\simeq G_d\times G_{p,m},\qquad
 G_{p,m}=(\mathcal O_K/p^m)^\times .
$
Indeed $K$ has class number one and $\mu_4\to(\mathcal O_K/\bar\lambda)^\times$ is bijective, so each ray class has a unique residue representative primary at $\bar\lambda$. These are exactly the CM multipliers on $E_1[d p^m]$, by the formula for $\psi_1$ on odd ideals. Choose $Q_m$ to be the $p$-component of $\beta/(\bar\lambda d p^m)$ under the coprime CRT decomposition of the torsion. Then $pQ_{m+1}=Q_m$; its two split-prime coordinates are primitive. The other component of this point is $[p^{-m}]T$, where the inverse is taken modulo $\mathfrak f_d$. Since $p\equiv1\bmod4$, its residue at $\bar\lambda$ is 1, and its $G_d$-component has $\chi$-value $(p^{-2m}/d)=1$. Simultaneous homothety of lattice and argument in Agboola–Howard's displayed product identifies their ray unit $\Theta(1;\mathfrak f_dp^m,\mathfrak a)$ with $\Theta_{\mathfrak a}(Q_m+[p^{-m}]T)$. After the $\chi$-weighted orbital sum this is exactly the same as using $Q_m+T$. Galois action on these values can be seen either from ray reciprocity or directly from their rational functions: the product of $\wp$-differences is expressed by the $x$-coordinates of $E_1[\mathfrak a]$, and the discriminant normalization belongs to $K$ (in these coordinates $\mathfrak a=(\alpha)$, with $\Delta(\alpha^{-1}\beta\mathcal O_K)=\alpha^{12}\Delta(\beta\mathcal O_K)$). Thus geometric Galois acts by its indicated multiplication on the inputs.

For a finite quotient $J$ in the full two-variable pro-$p$ ray tower and $k\ge1$, take $m$ large enough that $J\subset L_m$ and the mod-$p^k$ twist line $\mathbf Z/p^k(\psi_{d,\mathfrak p^*}^{-1})$ trivializes on $G_{L_m}$. Fix its basis $t^*$ coherently in $k$. With $\partial$ the Kummer map put
$
 Z_{d,J,k}=\frac{1}{|G_d|}\operatorname{cor}_{L_m/J}
                     (\partial R_d(Q_m)\otimes t^*) .
$
The fixed integer $|G_d|$ is a unit after omitting finitely many study primes. The $R_d(Q_m)$ are truly norm compatible as $m$ increases: the kernel of $G_{p,m+1}\to G_{p,m}$ gives precisely the translates by $E[p]$ of $Q_{m+1}$, and the original distribution law $\operatorname{Norm}_{[p]}R_d=R_d$ follows from its primary multiplier $p$ and $\chi_d(p^2)=1$. It also follows directly by taking the norm of (4) and evaluating at $O$ by the odd order of the kernel and $R_d(-Z)=R_d(Z)^{-1}$. Thus $Z_{d,J,k}$ is independent of $m$ and compatible in $J,k$; denote the resulting actual marked system by $Z_d^R$.

For the signs and constants in the comparison, write multiplicative source units additively when taking group-ring sums. Set
$
     B(Q_m)=\sum_{g\in G_d}\chi(g)\Theta_{\mathfrak a}(Q_m+gT),
$
with this notation denoting a product with integer exponents. Let $s=(1,-1)\in G_d\times G_{p,m}$, acting by $-1$ in **both** $p$-coordinates. By evenness and (4), the left side of (5) is $2(s-1)B(Q_m)$ in additive notation. The right side is $12(5-\chi_d(5)h_\alpha)R_d(Q_m)$, with $h_\alpha=(1,\alpha\bmod p^m)$. Now apply $|G_d|^{-1}\operatorname{cor}_{L_m/J}(\partial(\,\cdot\,)\otimes t^*)$ to both sides. Under this map $B(Q_m)$ goes to the unsummed single $\Theta_{\mathfrak a}(Q_m+T)$ corestriction: $g$ fixes $J$, acts on $t^*$ by $\chi(g)$, and $\chi(g)^2=1$. This is precisely the smoothed ray class $z_{d,\mathfrak a}(J)\bmod p^k$ of Agboola–Howard, Proposition 2.3.1. More generally an automorphism $h$ on the *unit input* acts on the twisted output by $\psi_{d,\mathfrak p^*}(h)[h|_J]$, by equivariance and the action on $t^*$. For $s$ this is $-1$, since $J/K$ is pro-$p$. For $h_\alpha$ one has
$\chi_d(5)\psi_{d,\mathfrak p^*}(h_\alpha)=\psi_{d,\mathfrak p^*}(\sigma_{\mathfrak a})$ and $h_\alpha|_J=\sigma_{\mathfrak a}|_J$, since the full ray class of $\mathfrak a$ has residues $(\alpha\bmod d,\alpha\bmod p^m)$. Thus (5) gives at all finite levels, and therefore on the full two-variable tower,
$
   z_{d,\mathfrak a}
       =3\big(\psi_{d,\mathfrak p^*}(\sigma_{\mathfrak a})
                     [\sigma_{\mathfrak a}]-5\big)\,Z_d^R .             \tag{6}
$
All corestrictions here are in Galois cohomology. This argument does not infer finite-level descent from restriction to a field of $p$-divisible degree. If restriction is used to verify the displayed weighted products, it is injective on these coefficients: $s$ is central in the abelian finite relative Galois group and acts by $-1$ on $T_d/p^k$ (it acts trivially on $\mu_{p^k}$ for $m\ge k$); the elementary central-scalar cohomology lemma kills $H^1$ of that finite group with these coefficients.

In fact the coefficient in (6) is an **integral Iwasawa unit** for $p>5$. For the primary generator of norm 5 the possible complex values of $\psi_{d,\mathfrak p^*}(\sigma_{\mathfrak a})$ are $\chi_d(5)\alpha$ and its complex conjugate. The norms of their differences from 5 are either 20 or 40, because $\alpha+\bar\alpha=-2$. Thus the augmentation is a $p$-unit, and the same holds in the complete local two-variable group ring. Replacing $z_d$ in (1) and in all augmentation divisibility statements by the **actual original** $Z_d^R$ is consequently legitimate even integrally. Equation (6) specifies the original tame and CM marking. It is stronger than matching a one-variable Mellin divisor.

**Finite layer.** Let $D_1/K$ be the subextension of degree $p$ and $\gamma$ also its generator. Let $\xi_{d,p}\in H^1(D_1,T_d/p)$ be the reduction of the actual elliptic-unit class at that level. Equivariance of corestriction and projection shows that if $\delta_d>0$, $\xi_{d,p}$ belongs to $(\gamma-1)^3H^1(D_1,T_d/p)$. Since $(\gamma-1)^p=0$ on this module, one obtains
$
       \sum_{j=0}^{p-1}\binom{j+2}{2}\,\gamma^j\xi_{d,p}=0.             \tag{2}
$
Indeed for odd $p>3$, $(X-1)^{p-3}=\sum_{j=0}^{p-1}\binom{j+2}{2}X^j\bmod p$, including the two terminal zero coefficients. Multiplication once or twice more by $\gamma-1$ also gives the affine-linear and constant moment relations. In particular, nonzero (2) for either of the two actual classes at a study prime already implies the finiteness sought at that prime. No converse for this mod-$p$ expression follows from (1).

Here is a Kummer description of the marking in (2). Put $J=K(E_d[p])D_1$, and choose a nonzero basis $t^*$ of the twist line $\mathbf F_p(\psi_{d,\mathfrak p^*}^{-1})$. Choose a finite ray layer $H\supset J$ in the defining tower at which the mod-$p$ twist and the $D_1$-projection factor. Write $u_H$ for the defining norm-compatible elliptic unit of that layer (or the corestriction of the higher defining unit). These choices are permitted by the finite-coefficient twisting construction of Agboola–Howard, Proposition 2.3.1; corestricting from a higher layer gives the same cohomology class. Let $u_J=N_{H/J}u_H$. Up to the scalar choice of $t^*$, the restriction of $\xi_{d,p}$ to $J$ corresponds to the Kummer class of
$
    \prod_{\sigma\in\operatorname{Gal}(J/D_1)}
          (\sigma u_J)^{\,\bar\psi_{d,\mathfrak p^*}^{-1}(\sigma)}
       \quad\text{in }J^\times/(J^\times)^p.                            \tag{3}
$
This is restriction after corestriction of $\delta(u_H)\otimes t^*$, by the norm identity for the Kummer map and the action on $t^*$. The degree of $K(E_d[p])/K$ is prime to $p$ at these split CM primes: its Galois group acts through $(\mathbf F_p^\times)^2$. Hence $J$ is the product of disjoint extensions of coprime degrees over $K$, restriction in (3) is injective, and $\gamma$ has a unique lift fixing $K(E_d[p])$. It fixes $t^*$. Thus (2) says that the product of the $\gamma^j$-translates of (3) with exactly the quadratic weights displayed is a $p$-th power **in this number field**. Simultaneous infinite ordinary Shafarevich–Tate groups impose this constraint for each $d=a,b$. The auxiliary norm, the twist character in (3), and the degree-$p$ anticyclotomic orbit are all retained. Raw multiplicative independence before the character projection does not decide this product. Nor does pairing with a $\gamma$-fixed scalar unit: the sum of the weights is $\binom{p+2}{3}=0\bmod p$.

The unresolved task is to prevent simultaneous vanishing of these cohomological derivatives for infinitely many study primes. This note supplies the comparison and an integral consequence, without proving that prevention.

[Agboola–Howard, Ann. Inst. Fourier 56 (2006), Lemma 1.1.9, Propositions 2.3.1, 2.3.4, 2.4.4, Theorem 2.4.17](https://doi.org/10.5802/aif.2206)


[Dokchitser–Dokchitser, Ann. of Math. 172 (2010), Theorems 1.4, 4.19](https://annals.math.princeton.edu/2010/172-1/p11)
