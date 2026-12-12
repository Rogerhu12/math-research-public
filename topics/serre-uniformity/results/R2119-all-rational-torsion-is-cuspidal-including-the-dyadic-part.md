# All rational torsion on the nonsplit normalizer, including at two

Let $p>73$ be prime, $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}X$. Write $e_c=(p-1)/2$, $d_c=12/\gcd(12,p+1)$ and let $\theta$ denote Carlucci's element with the conventions of [the rational cuspidal invariants theorem](R2119-the-rational-cusp-invariants-including-two-and-three.md). Write
$$
             m_c=\gcd(e_c/d_c,d_c\theta'(1)),\qquad
             m_2=2^{v_2(m_c)} .
$$

**Theorem (proved).** The rational torsion $J(\mathbf Q)_{\rm tors}$ is exactly the rational subgroup of the geometric cuspidal group. It is cyclic of order $m_c$. If $p\not\equiv1\bmod8$, its dyadic part is zero. If $p\equiv1\bmod8$, the dyadic part maps isomorphically, by specialization, to
$$
             C_E[t],\qquad t=T_\ell-1-\ell,
$$
where $C_E$ is the dyadic Eisenstein component module and $\ell$ is any odd split prime of $\mathbf Q(\sqrt{-p})$ whose ideal class generates the 2-Sylow subgroup with trivial odd part. The order of $C_E/tC_E$ is also $m_2$.

The [odd torsion theorem](R2119-the-three-primary-eisenstein-exponent-and-all-odd-rational-torsion.md) and the cuspidal invariants theorem already give the assertion away from two. We prove the upper bound at two by comparing the kernel and cokernel of the same operator on a finite geometric component group.

## 1. The specialization upper bound

The entire geometric component group $\Phi_p$ of $J$ at $p$ is the image $C_p$ in [the component calculation](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md). Indeed that calculation embeds
$$
          C_p=(B^0/(p-1)B^0)/\langle u\rangle
                   \hookrightarrow\Phi_p .
$$
Here $B^0$ is free of rank $g_0=g(X_0(p))$ and $u$ has order $(p-1)/\gcd(12,p-1)$. The resulting source order
$$
                  \gcd(12,p-1)(p-1)^{g_0-1}
$$
agrees in all four classes modulo 12 with B. Edixhoven and P. Parent, [*Regular models of modular curves in prime level over the integers of the maximal unramified extension of the $p$-adics* (2024), Proposition 3.13](https://arxiv.org/pdf/2211.01690). The identification intertwines the full good Hecke algebra by the CM target argument of [the dyadic parity theorem](R2119-parity-of-dyadic-lift-multiplicities-and-the-gross-factor.md). In fact the target differences realize all supersingular differences, and the Abel map on the smooth locus computes their components using the original Néron model.

The geometric identity component is unipotent. For instance all the components of the regular model in Theorem 3.8 of the same paper have genus zero and the dual graph is a tree. Equivalently, by the conductor-$p^2$ newform description in [the dyadic type theorem](R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md), the rational 2-adic Tate module has zero inertia invariants at $p$. Indeed the conductor is two, wild inertia is trivial, and there are no invariants. Any nonzero torus or abelian quotient in the connected special fibre would supply nonzero prime-to-$p$ Tate invariants by lifting compatible torsion over the strict henselization. For that lift use smoothness and invertibility of multiplication by two on the formal kernel. In particular rational 2-primary torsion specializes injectively to $C_p$, since neither the formal kernel nor a unipotent group in odd characteristic has nontrivial dyadic torsion.

For every odd prime $q\ne p$, $T_q-1-q$ kills rational dyadic torsion by good reduction and Eichler–Shimura. Thus any nonzero localization in the prime-level cuspidal Hecke action on $C_p$ would have residual traces zero at every prime outside $2p$. This gives the trivial semisimplified residual representation of dimension two, by Chebotarev and Brauer–Nesbitt (the determinants are one). Here any residual system of the prime-level order lifts to characteristic zero by finite flatness. Necessarily $T_2$ has residual eigenvalue one. To spell this out, a supersingular residual system at two would be locally absolutely irreducible, and for an ordinary system the unramified quotient has Frobenius eigenvalue the reduction of $a_2$. See F. Calegari and M. Emerton, [*Elliptic curves of odd modular degree* (2009), Remark 1.9](https://www.math.uchicago.edu/~fcale/papers/moddeg2.pdf) for the finite-flat criterion. In this case the local constituents are both trivial. Also $U_p$ has eigenvalue one modulo two since every prime-level cusp form has sign eigenvalue $\pm1$ there. Thus the localization is precisely the full prime-level Eisenstein ideal at two. By Mazur, *Modular curves and the Eisenstein ideal* (1977), II, §9 and §16, its residue characteristic divides the numerator of $(p-1)/12$. This proves the vanishing unless $p\equiv1\bmod8$.

Suppose henceforth $p\equiv1\bmod8$ and write $C_E$ for that local summand of $C_p\otimes\mathbf Z_2$. Choose $\ell$ as in the statement, possible by Chebotarev. Its two genus signs are both negative, since the genus field over $\mathbf Q$ is $\mathbf Q(i,\sqrt p)$ and the class is nonsquare. In particular $\ell\equiv3\bmod4$ and $(\frac{\ell}p)=-1$. By Calegari–Emerton, [*On the ramification of Hecke algebras at Eisenstein primes* (2005), Proposition 3.18](https://www.math.uchicago.edu/~fcale/papers/Deformation.pdf), $t$ generates the Eisenstein ideal of the completed prime-level cuspidal order. Since $C_E$ is cyclic over that order by [the component image theorem](R2119-the-integral-good-hecke-image-on-the-full-component-quotient.md), its quotient $C_E/tC_E$ is cyclic as an additive group. We have
$$
       m_2\le |J(\mathbf Q)[2^\infty]|\le |C_E[t]|=|C_E/tC_E|.          \tag{1}
$$
The first inequality uses the known cuspidal invariants.

## 2. The reverse inequality from cuspidal coinvariants

Let $G=\operatorname{Gal}(\mathbf Q(\zeta_p)^+/\mathbf Q)=\langle\tau\rangle$ and $U$ the finite geometric cuspidal group. The equality
$$
                 |U/(\tau-1)U|=|U^G|=m_c
$$
follows by counting kernel and cokernel. For any cusp $c$ the class $(\tau-1)c$ belongs to $U$, so there is a $u_0\in U$ with
$$
             m_c[(\tau-1)c]=(\tau-1)u_0 .
$$
In particular the class $m_c c-u_0$ of degree $m_c$ is rational. For a rational divisor $D$ of degree $h$ it follows that
$$
          m_c x_D\in J(\mathbf Q)/{\rm tors},\qquad
          x_D=[D-hc]\ \bmod {\rm tors}.
$$
Indeed $m_c[D-hc]+h u_0$ is fixed by $G$ and is defined over the real cyclotomic field.

Choose $D=Z_L$ for any imaginary quadratic field $L$ inert at $p$ with odd class number, whose existence is noted in [the exact torsion removal theorem](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md). The image of $b_\ell(D)=[(T_\ell-1-\ell)D]$ in $C_E$ generates the latter over the prime-level order by that theorem. For a rational point $R$ of $J$ representing $m_c x_D$, the same exact removal gives
$$
                           m_c b_\ell(D)=tR
                       \quad\text{in }J(\mathbf Q).
$$
Indeed $m_c[D-hc]-R$ is torsion over the real cyclotomic field and $T_\ell-\sigma_\ell-\ell\sigma_\ell^{-1}$ kills it, where $\sigma_\ell$ is arithmetic Frobenius. Specializing the equality shows that $m_c$ kills the generator of $C_E/tC_E$. This cyclic 2-group therefore has order at most $m_2$. Equality throughout (1) proves the theorem, including the assertion on the specialization image. No existence of a non-CM rational point is required.
