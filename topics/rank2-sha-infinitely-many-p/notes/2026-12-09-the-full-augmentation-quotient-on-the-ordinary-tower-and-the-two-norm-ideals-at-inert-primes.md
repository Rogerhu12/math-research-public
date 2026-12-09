# The full augmentation quotient on the ordinary tower and the two norm ideals at inert primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and $R=(-6,3)$. We use the notation and the ordinary Robert units $u_n$ of [the norm-ideal calculation](2026-12-09-an-elliptic-unit-and-one-norm-ideal-for-the-ordinary-adjoint-obstruction-at-every-depth.md). Write $A_F=\mathrm{Cl}(F)[p^\infty]$, $N=p^n$, and use additive notation for ideal classes. All study primes are sufficiently large. The compact-support cohomology uses the places over $2,3,5,p$ and infinity.

## An ordinary integral normal basis

Suppose first that $p$ splits completely in $K(E[2])$. Choose $\pi\mid p$, set $V_n=K(E[\pi^n])$, $X_n=V_n(\pi^{-n}R)$, and let $\Delta$ be the tame factor in $\operatorname{Gal}(V_n/K)$. Put $\Gamma_n=\operatorname{Gal}(V_n/V_1)$, write $\alpha_n$ for the action on $E[\pi^n]$, and write $\omega$ for its tame Teichmüller character. Let $e_\theta$ denote a tame integral idempotent, and $U_n=\mathbf Z_p\otimes\mathcal O_{V_n}^{\times}$. Then
$$
           e_{\omega^2}A_{V_n}=0,\qquad
        e_{\omega^2}U_n=\mathbf Z_p[\Gamma_n]\cdot e_{\omega^2}u_n
                   \simeq\mathbf Z_p[\Gamma_n].                         \tag{1}
$$
The first layer follows from the two adjoint Selmer calculations and the Gras theorem as in the norm-ideal calculation. For $V_n/V_1$, the sole ramified prime above $\pi$ is totally ramified. All units are global norms of elements, because the norm has only one possible local obstruction and the extension is cyclic. The ambiguous class number formula gives $|A_{V_n}^{\Gamma_n}|=|A_{V_1}|$. The ideal norm is onto since the intersection with the Hilbert class field is trivial. The invariants and coinvariants of a finite cyclic module have the same order. Thus the norm identifies the coinvariants with $A_{V_1}$, and Nakayama gives the vanishing in (1).

To control the kernel of the unit norm on coinvariants, let $g$ generate $\Gamma_n$. A norm-one unit is $g b/b$ by Hilbert 90. Its fractional ideal $(b)$ is invariant. An invariant ideal is an extended ideal times a power of the unique ramified prime. After applying $e_{\omega^2}$ the latter prime disappears and the ideal downstairs is principal in the $p$-completed ideal sequence since $e_{\omega^2}A_{V_1}=0$. Therefore $e_{\omega^2}H^1(\Gamma_n,U_n)=0$. Equivalently the norm of $e_{\omega^2}U_n$ is injective on its coinvariants. This argument with completed ideals follows also by tensoring the exact unit, principal-ideal and ideal sequences with the flat module $\mathbf Z_p$ before projecting. Its image contains the generator $e_{\omega^2}u_1$, by the actual norm relation. Nakayama over $\mathbf Z_p[\Gamma_n]$ gives cyclicity. The rational character of $U_n$ is the regular representation of $\Delta\times\Gamma_n$ minus the trivial representation, by Dirichlet's theorem. Thus this cyclic quotient has full $\mathbf Z_p$-rank $|\Gamma_n|$, giving the indicated isomorphism. The norm maps in these bases are the natural group-ring projections.

## One orbit of ordinary ideal classes

Let $I_n=(\sigma_n-1)$ for the translation subgroup of $X_n/V_n$, with $\sigma_n$ of coordinate one under the Kummer character of $R$. Define $B_n=N_{X_n/V_n}A_{X_n}$ and write $d_n=e_{\omega}[\mathfrak d_{R,n}]$ using equation (1) of the norm-ideal calculation. Its class belongs to $e_\omega(B_n/N A_{V_n})$. The entire corresponding component of the first augmentation quotient has the following presentation as a module for the diagonal complement in the affine group:
$$
 e_{\omega^2}\frac{I_n A_{X_n}}{I_n^2 A_{X_n}}
 \simeq
 \left(\frac{e_\omega(B_n/N A_{V_n})}
                {(\mathbf Z/N)[\Gamma_n]\,d_n}\right)
                    \otimes_{\mathbf Z/N}(\mathbf Z/N)(\alpha_n).
                                                                         \tag{2}
$$
Here $N A_{V_n}$ means scalar multiplication. The numerator uses the ideal norm from $X_n$, which may have proper image.

Indeed $N_{X_n/V_n}$ identifies $A_{X_n}/I_n A_{X_n}$ with $B_n$. To see this at arbitrary $n$, let $e$ be the ramification index of the unique possibly ramified base place. All units are global norms of elements as above. The ambiguous class number formula gives $|A_{X_n}^{\langle\sigma_n\rangle}|=|A_{V_n}|e/N$. The index of the ideal norm image is $N/e$, by the Hilbert class field, since the maximal unramified subextension has that degree. Comparison of sizes proves the assertion. Multiplication by $\sigma_n-1$ identifies the next augmentation quotient with $B_n/N_{X_n/V_n}(A_{X_n}^{\langle\sigma_n\rangle})$. The source of this identification must be twisted by $\alpha_n$ because $\sigma_n^a-1\equiv a(\sigma_n-1)\bmod I_n^2$. The quotient is killed by $N$.

In $e_\omega$, the norms of strongly ambiguous classes contribute precisely $e_\omega N A_{V_n}$. The additional invariant product of primes over the sole possibly ramified prime is fixed by $\Delta$. The quotient of ambiguous classes by the strongly ambiguous subgroup is identified with the quotient of $V_n$-units by norms of $X_n$-units: to $(\gamma)=\mathfrak B^{1-\sigma_n}$ attach $N_{X_n/V_n}\gamma$. The independence, surjectivity and Hilbert 90 kernel are as in the tame-layer proof. Moving $1-\sigma_n$ past $g\in\operatorname{Gal}(V_n/K)$ gives the unit factor $\alpha_n(g)^{-1}$ in the exponent-$N$ quotient. Thus the full $e_\omega$ contribution of these norms is obtained from $e_{\omega^2}U_n$. By (1) it is exactly the $\Gamma_n$ orbit in (2), with generator computed by the actual norm equation for $u_n$. There is no semisimple projection in the wild variable.

The classes $d_n$ give one element of $e_\omega\varprojlim_n A_{V_n}$, with the ideal norm transition maps. Indeed their $\Sigma$-classes modulo $p^n$ are the cups $r_n\cup\kappa_N(u_n)$. Corestriction, reduction and the two compatibilities give $N_{V_{n+1}/V_n}d_{n+1}\equiv d_n\bmod p^n$. In the tame $\omega$ component the $\Sigma$- and ordinary class groups coincide, because all the removed primes have decomposition groups on which $\omega$ is nontrivial. For finite $p$-groups $A_n$ the natural map $\varprojlim A_n\to\varprojlim (A_n/p^n A_n)$ is an isomorphism: at each fixed layer take a trace from a layer of index larger than its exponent to obtain the unique coordinate. The same reasoning with the cup gives a $\mathbf Z_p$-linear map from the norm-coherent $e_{\omega^2}$ units to the norm-coherent $e_\omega$ classes, satisfying $d_R(gu)=\alpha(g)g\,d_R(u)$. In particular (2) uses specializations of one integral cyclic orbit.

## Two cyclic norm equations for the original inert obstruction

Let now $p>5$ be inert in $K$. Write $\mathcal O=\mathbf Z_p[\delta]$, $S_n=\mathcal O/p^n$, and $V_n=K(E[p^n])$. A chosen CM basis identifies the Kummer character of the fixed point on $G_{V_n}$ with the surjective homomorphism
$$
      r_n=\chi_{1,n}+\delta\chi_{2,n}:G_{V_n}\longrightarrow S_n,
                   \qquad \chi_{i,n}:G_{V_n}\to\mathbf Z/N .
$$
Let $X_{i,n}$ be the fixed field of $\ker\chi_{i,n}$ over $V_n$. These are two specific cyclic subfields of the simultaneous torsion and division-point field. Each has degree $N$. No claim of normality of either field over $K$ is required. Put $Z_n=S_n(\alpha_n^2)$ and $Z_n'=\mu_N\otimes S_n(\alpha_n^{-2})$, using the given embedding of the CM Tate character. The original [adjoint calculation](2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md) gives $H^1(K,Z_n')\simeq S_n$ and $H_c^2(K,Z_n)\simeq S_n$. It also kills the entire tame $\alpha_1^2$ component of $A_{V_1}\otimes\mathcal O$ by equivariant unramified descent. Here and below a tame character in an integral idempotent denotes its Teichmüller lift.

There is a sequence of actual norm-compatible Robert units $v_n\in\mathcal O_{V_n}^{\times}$ for which
$$
       \operatorname{cor}_{V_n/K}
        \big(\kappa_N(v_n)\otimes 1_{\alpha_n^{-2}}\big)
              \quad\text{generates } H^1(K,Z_n') .                     \tag{3}
$$
For detail, at the first layer the group is $\Delta=\mathbf F_{p^2}^\times$. Its order is prime to $p$, and the unit representation over $\mathcal O$ has a rank-one free part on the $\alpha_1^2$ component by Dirichlet's theorem. Although $V_1$ contains $\mu_p$, its character there is $\alpha_1^{p+1}$, different from $\alpha_1^2$ for $p>3$. The tame Gras theorem therefore supplies an actual normed Robert value with nonzero projection on this line modulo $p$. In applying the theorem over $\mathbf Z_p$, use the irreducible character belonging to the Frobenius orbit of $\alpha_1^2$: vanishing of its class group follows by scalar conjugation from the adjoint result. Extend scalars and take the stated component afterwards.

As before a contributing ray modulus $\mathfrak m$ must contain $(p)$ and an old prime, because the character has the indicated nontrivial inertia at both. Fix the smoothing ideal and replace $\mathfrak m$ by $\mathfrak m(p)^{n-1}$. The $p$-Sylow subextension of $V_n/K$ has degree $p^{2(n-1)}$ and conductor dividing $(p)^n$ by Lubin–Tate theory and the prime-to-$p$ old inertia. This yields $V_n=V_1 L_{n-1}$ with $L_{n-1}$ contained in the thickened ray field. Its tame intersection remains the one at $\mathfrak m$ since thickening adds only a $p$-extension. Norming through these intersections gives $N_{V_{n+1}/V_n}v_{n+1}=v_n$ by the repeated-prime Robert relation. The mod-$p$ reduction of (3) is consequently the bottom trace, which on restriction is the nonzero $\alpha_1^2$-projection times $p^2-1$. A nonzero residual coordinate in this free rank-one cohomology proves (3) at full precision.

For each $i$ choose $\sigma_{i,n}$ with $\chi_{i,n}(\sigma_{i,n})=1$, and solve
$$
    N_{X_{i,n}/V_n}\gamma_{i,n}=v_n,\qquad
       (\gamma_{i,n})=\mathfrak B_{i,n}^{\,1-\sigma_{i,n}},\qquad
       D_{i,n}=N_{X_{i,n}/V_n}\mathfrak B_{i,n}.
$$
Both norm equations are solvable. The inert study prime has full Lubin–Tate inertia on $V_n$ and hence only one prime above it; after adjoining $V_n$, good reduction outside $p$ or potential good reduction with trivialized old inertia gives unramified Kummer fields away from $p$. A global unit of $V_n$ is a norm in each of these cyclic extensions by local and global reciprocity. The ideal equation follows as before.

For any strict $y\in H_c^1(K,T/p^n)$ the actual adjoint obstruction vanishes precisely when
$$
  (\operatorname{res}_{V_n}y)(\operatorname{Art}D_{1,n})
         +\delta\,(\operatorname{res}_{V_n}y)(\operatorname{Art}D_{2,n})
                     =0\quad\text{in }S_n .                             \tag{4}
$$
Indeed the two constant-character cups with $\kappa_N(v_n)$ are the corresponding ideal classes in $\operatorname{Pic}(\mathcal O_{V_n,\Sigma})/N$. Their indicated combination is $r_n\cup\kappa_N(v_n)$ with its original CM basis. Projection formula and global duality pair this with $\operatorname{res}y$ as in the ordinary proof. To detect the full $S_n$ coordinate one uses the $\mathcal O$-linear pairing, or tests the trace pairing against every $\mathcal O$ multiple of the generator (3). Unramifiedness of $\mathcal O$ makes its trace pairing unimodular. The coordinate in (4) has the same truncated valuation as the obstruction. This calculation uses two cyclic Hasse norm theorems. It requires no Hasse norm assertion for the full noncyclic extension. Neither the elliptic-unit generator nor the ideals in (2) and (4) have supplied the remaining upper bound as $p$ varies.
