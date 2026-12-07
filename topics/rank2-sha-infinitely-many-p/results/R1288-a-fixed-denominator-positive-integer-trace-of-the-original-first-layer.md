# R1288. A fixed-denominator positive integer from the original first anticyclotomic layer

Keep the notation of [the real quotient](../notes/2026-12-07-the-real-quotient-of-two-genuine-cubic-cups.md). Write $\theta(\gamma)=\zeta$ primitive of order $p$, take $p>5$ inert outside the fixed exceptional set, and use $M=72p^2$ in the two complete Eisenstein–Kronecker sums $S_i(\theta)$ from (3) of that note. We write $S_B^0$ for the corresponding nonzero trivial-character sum at level $72$. All these sums use the same real period and invariant differential of the fixed auxiliary curve $E_0:y^2=x^3-1$. The fixed scale class $s^d$ with $s^3=3$ is the one in the real quotient.

## The exact first-layer denominator in the Coates–Wiles map

Let $L/\Phi$, $\Phi=K_p$, be the first anticyclotomic local layer. It is totally ramified cyclic of degree $p$ and its different is $\mathfrak m_L^{2(p-1)}$. This follows from the conductor-discriminant formula since every nontrivial character has conductor $p^2$. Write $\lambda$ for the formal elliptic logarithm for a Néron differential. Then $\lambda:\widehat B(\mathfrak m_L)\longrightarrow\mathfrak m_L$ is a Galois-equivariant isomorphism of additive $\mathcal O_\Phi$-modules. Indeed the coefficient of degree $n$ of a formal logarithm has valuation at least $-v_p(n)$ by integrality of the differential. At degree $p$ it is integral because the Hasse invariant of the curve is zero mod $p$. With $v_p(p)=1$, for $n\ge2$ and $n\ne p$ one has $n/p-v_p(n)>1/p$. For $p\mid n$ this follows separately for $v_p(n)=1$, when $n\ge 2p$, and for $v_p(n)\ge2$, when $n/p\ge p^{v_p(n)-1}$. For $n=p$ use the additional integrality just proved. Thus every nonlinear term is strictly contracting relative to degree one on $\mathfrak m_L$. The formal group has no $p$-torsion here, and the inverse power series, or the contraction argument, gives surjectivity.

At $n=1$ in BKO (2.13)–(2.14) and Theorem 2.7, the elements $\omega_1^-=1$, $\omega_1^+=\gamma^p-1=0$ in the first-layer group algebra give $c_1^+=0$. The point $c=c_1^-$ generates the full $\widehat B(\mathfrak m_L)$ over $\mathcal O_\Phi[G]$ for $G=\operatorname{Gal}(L/\Phi)$. Consequently $w=\lambda(c)$ has its $p$ translates as a basis of $\mathfrak m_L$. For each character $\chi$ of $G$ put $W_\chi=\sum_{g\in G}\chi(g)g(w)$. The group determinant formula and the discriminant of the basis give
$$
 v_p\left(\prod_\chi W_\chi\right)=p .
$$
Indeed the discriminant exponent for $\mathcal O_L/\mathcal O_\Phi$ is $2(p-1)$, and replacing $\mathcal O_L$ by its index-$p^2$ sublattice $\mathfrak m_L$ adds two to that exponent over $\mathcal O_\Phi$. The resolvent matrix, up to an inversion permutation, is the embedding matrix of this basis. Since $\mathrm{Tr}_{L/\Phi}(\mathfrak m_L)=p\mathcal O_\Phi$ by the different, the trace $W_1$ of its normal generator has valuation one. The extension $L/\Phi$ of degree $p$ is disjoint from $\Phi(\zeta_p)$ of degree $p-1$. Hence the other $p-1$ resolvents are conjugate over $L$ and all have valuation one.

By BKO (2.14) the group-valued pairing of $c_1^-$ with $v_{+,1}$ is $1$. The finite Bloch–Kato logarithm and dual exponential are adjoint for trace, with dual Néron differential bases. Evaluating this pairing on $\chi$ thus multiplies $W_{\chi^{\pm1}}$ by $\delta_{\chi^{\mp1}}(v_+)$ from BKO (2.9). This identity follows also by expanding $\sum_{g}\chi(g)\operatorname{Tr}_{L/\Phi}(w\,g(\exp^*_L v_{+,1}))$. Changing generators by an Iwasawa unit multiplies the result by a first-layer unit. Therefore
$$
 v_p(\delta_\theta(v_+))=-1.
$$
The lattice sum normalization in (3) gives $L_{p\mathfrak f_B}(\overline{\varphi_B\theta},1)=\Omega_0 S_B(\theta)/(6M)$, and the Néron period ratio $\Omega_0/\Omega_B$ is a fixed algebraic number, a unit away from finitely many primes. The signed interpolation for $\mathscr L_B(\theta)$, which is a unit, now gives
$$
 v_p(S_B(\theta))=2-1=1.
 \tag{1}
$$
This holds at every conjugate character and for $\theta^{-1}$.

## Bounded denominators away from the varying prime

There is a fixed positive integer $C_0$ such that $C_0S_i(\theta)$ is an algebraic integer for both sources and all these $p,\theta$. For $F_5(P)=\tfrac15D\log\psi_5(P)$ the multiplication identity for the completed zeta gives $F_5(P)=Z^*(5P)-5Z^*(P)$. The weighted sum over the primitive marks in (3) equals $(\gamma_i(5)-5)S_i(\theta)$, since $\theta((5))=1$. These scalars are fixed and nonzero. All poles of the fixed rational $F_5$ are on the $5$-division subscheme. At good places of residue characteristic $\ell$ a primitive $M$-division mark cannot reduce to any of its points. Indeed the prime-to-$\ell$ part of its order is divisible by one of $2,3$ and exceeds five with a prime factor other than five. Prime-to-$\ell$ torsion specializes injectively. After a fixed potential-good-reduction extension the same statement applies at $2,3$. On the fixed smooth model a fixed multiple of $F_5$ is integral off the closures of its poles, after clearing the finitely many vertical valuations. This proves the assertion uniformly for all marks, also at $5$.

Define
$$
 U_p(\theta)=\frac{S_B(\theta)S_B(\theta^{-1})}{p^2 (S_B^0)^2},\qquad
 P_p(\theta)=\frac{S_E(\theta)S_B(\theta^{-1})}
                    {p^2s^d (S_B^0)^2}
             = s^{-d}R(\theta)U_p(\theta).
 \tag{2}
$$
Both are in $H_1=(K(\mu_p))^+$ and their conjugates are obtained by raising $\theta$ to all powers prime to $p$. For $U_p$, apply the substitution in (3). The opposite wild characters cancel and the remaining factor $\gamma_B(b)^2$ is precisely that of $(S_B^0)^2$. The real period for $E_0$ makes all these sums real, and the fixed scaling $s>0$ preserves the signs. The same facts for $P_p$ follow from the real quotient. The only prime above $p$ in $H_1$ is totally ramified. In fact the decomposition group in $K(\mu_p)$ is $C_2\times(\mathbf Z/p)^\times$, and its inertia meets $\langle c\rangle$ trivially because complex conjugation acts nontrivially on $K$. Thus all conjugates of the $p$-unit $U_p(\theta)$, a unit by (1), have the same nonzero residue $u_p\in\mathbf F_p^\times$.

Set $Z(\zeta)=2-\zeta-\zeta^{-1}$. There is a single positive integer $C$, independent of $p$, such that
$$
 N_p=C\,\operatorname{Tr}_{H_1/\mathbf Q}\!\left(\frac{P_p(\theta)}{Z(\zeta)}\right)
 \in\mathbf Z_{\ge0},\qquad
 N_p\equiv C s^{-d}u_pr_p\pmod p
 \tag{3}
$$
for all sufficiently large inert $p$. To prove integrality away from $p$, use the smoothing bound, clear the fixed denominators of $s^{-d}(S_B^0)^{-2}$, and observe that $1-\zeta$ is a unit away from $p$. At $p$ the quotient $s^{-d}R(\theta)/Z(\zeta)$ is integral with residue $-s^{-d}r_p$ by (5) of the real quotient. Multiply by $U_p(\theta)$ and sum over the $p-1$ embeddings to obtain (3). Nonnegativity follows from the central positivity for both sources and all embeddings. The algebraic denominator $C$ in this integer is fixed, in contrast to taking a trace of the ratio of central values.

Finally the analytic source is one Rankin central value of a fixed rational curve. Writing $\varphi_E=\varphi_A\eta^{-1}$ and $\varphi_B=\varphi_A\eta$, the product of the two Hecke central values in the numerator of $P_p$ is the base-change central value for $A/K$ twisted by $\eta^{-1}\theta$, up to replacing all characters by their consistent complex conjugates. Indeed $L(\bar\varphi_A\kappa,1)=L(\varphi_A\kappa^{-1},1)$ for anticyclotomic $\kappa$, by changing ideals by conjugation. Its finite ramified factors at $2,3,p$ are exactly the omitted ones. The two factors of $M$ in (3) of the real quotient and the $p^2$ in (2) leave a fixed positive multiple of $p^2L(A/K,\eta^{-1}\theta,1)$, with fixed periods.

Thus a single fixed-denominator positive integral trace of the complete Rankin values has nonzero residue exactly when $r_p$ is a unit. Proving this at infinitely many inert $p$ would imply the original usual Tate–Shafarevich assertion. The denominator bound and positivity do not currently bound the divisibility of the numerator.

[BKO, §§2.2–2.3 and §3.3](https://doi.org/10.1017/S147474802300021X).
