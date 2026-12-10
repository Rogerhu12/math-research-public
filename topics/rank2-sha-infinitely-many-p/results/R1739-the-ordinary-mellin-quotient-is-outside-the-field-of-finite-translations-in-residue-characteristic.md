# R1739 — The ordinary Mellin quotient is outside the field of finite translations in residue characteristic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-ordinary-mellin-quotient-is-outside-the-field-of-finite-translations-in-residue-characteristic.md)。以下保留全部证明正文。

# The ordinary Mellin quotient is outside the field of finite translations in residue characteristic

Let $q=\pi a$ be a sufficiently large good ordinary prime for the physical sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ of degree $d=90$ on $E_1:y^2=x^3+1$. Work at $\pi$. Write $k=\overline{\mathbf F}_q$, $G=1+q\mathbf Z_q$, and let $c,v\in k[[G]]$ be the reductions of the two actual unit measures pushed forward by $x\mapsto\langle x\rangle$. The original quotient on this branch has reduction $f=c/v$, since the reference has unit augmentation. Use the group algebra $k[G]_{\mathrm{fin}}$, consisting of all finite linear combinations of Dirac measures at elements of $G$. Write $D_{h,b}=b(1+q^h\mathbf Z_q)$.

For any $P,Q\in k[G]_{\mathrm{fin}}$, at least one nonzero, there is $h_0(q,P,Q)$ such that
$$
              (P*c+Q*v)(D_{h,b})\ne0
                  \qquad(h\ge h_0,\ b\in G).                         \tag{1}
$$
Consequently the genuine convolution quotient satisfies
$$
                   f\notin\operatorname{Frac}(k[G]_{\mathrm{fin}}).   \tag{2}
$$
The coefficients of $P,Q$ and the shift parameters in $G$ are fixed while $h$ varies. They may be chosen after $q$.

## Separating the isogenies that preserve the polarization

Take all labels $\alpha=t/u$ that occur on expanding the cylinder of a Dirac shift by $u$, for $t\in\mu_{q-1}$. Retaining one representative per $\mu_6$ and the common factor six gives the same sum, by the original order-six invariance. The labels act on $E_1[a^\infty]$ through the completion $K_a$, $K=\mathbf Q(\sqrt{-3})$. Partition them by the equivalence relation
$$
        \alpha\sim\beta\quad\Longleftrightarrow\quad
             \alpha/\beta\in K^\times,\qquad
             N_{K/\mathbf Q}(\alpha/\beta)=1.
$$
For each class $j$, choose a representative $\alpha_j$ and a positive rational integer $l_j$ such that $r_\alpha=l_j\alpha/\alpha_j\in\mathcal O_K$ in that class. We can require $q\nmid l_j$: a norm-one quotient that is a unit at $a$ is also a unit at $\pi$. Every $r_\alpha$ of this class has norm $l_j^2$. Put $w_j=\alpha_j/l_j$. At any level the corresponding physical points have the form $[r_\alpha]X_j$ with $X_j=[w_j]bP_{h,1}$, in the notation of the [opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

Use the original symmetric rigidified line $L=\mathcal O([O])$, with the opposite sigma frame. On raising to degree $d$ each $[r_\alpha]^*S$ is canonically a section of $L^{d l_j^2}$. Evaluation on the marked vector above $X_j$ equals the original marked value of $S$ above $[r_\alpha]X_j$. Indeed $\sigma_a(rz)=\psi_r(z)\sigma_a(z)^{Nr}$ on the opposite formal group, and the equality at its torsion points passes to the specified reduction by algebraic descent. In the original rational frame the isogeny degree is $Nr=r\bar r$, and the cubical composite formula is
$$
     \psi_{sr}=(\psi_s\circ[r])\psi_r^{Ns}
                =(\psi_r\circ[s])\psi_s^{Nr}.
$$
The old even degree also removes all order-two choices of symmetric linearization. Finitely many coefficient conjugates and all scalar coefficients of the chosen filters are defined over a finite field.

Suppose there are zeros at unbounded depths. The prefactors of the two cylinder formulas are $(\eta_C/a)^h,(\eta_V/a)^h$. After reduction and passage to a subsequence their ratio is a fixed nonzero constant. The expression for each of these cylinders is therefore a sum, over $j$, of evaluations of fixed sections
$$
                 Z_j=U_{j,C}+U_{j,V}\ \in H^0(E_1,L^{d l_j^2}).
$$
Here $U_{j,S}$ is the weighted sum of the actual $[r_\alpha]^*S$ from the corresponding filter, with the constant normalizations just described.

Apply the marked-orbit argument of [the complete tame projection](../notes/2026-12-10-eventual-units-on-every-wild-cylinder-after-the-full-trivial-tame-projection.md) to the finitely many coordinates $w_j$. To record precisely what is used, the base is the connected Zariski closure $A$ of $\{([w_j]X)_j:X\in E_1[a^\infty]\}$, with projections $p_j$. The common Frobenius orbit through each chosen tuple contains, on the base, a coset of the subgroup of depth $h-s$ for a fixed $s$. Its action on the fiber vectors agrees with their actual Galois transport. The stabilized tail therefore has an invariant component $W$ dominating $A$. On the connected fiber torus stabilizing $W$, equality of the characters $d l_i^2 e_i$, $d l_j^2 e_j$ implies
$$
                  l_i^2 p_i^*c_1(L)=l_j^2 p_j^*c_1(L)
                                 \quad\text{in }\operatorname{NS}(A)_{\mathbf Q}. \tag{3}
$$
The cited argument applies to arbitrary fixed $q$-adic unit coordinates: it uses divisibility of the subgroup, the cyclic action of Frobenius on the étale Tate module, and the cubical power map on each dual line.

Equation (3) forces $i=j$. Indeed, restricting to the connected kernel of $p_i$ makes $p_j$ constant there by ampleness on the elliptic curve. Factoring through the elliptic quotient up to isogeny yields $p_j=\theta p_i$ in $\operatorname{Hom}^0(A,E_1)$, where $\theta\in\operatorname{End}^0(E_1)=K$ by ordinary reduction. Evaluating on the étale Tate module gives $w_j/w_i=\theta$ in $K_a$, and (3) then gives $l_j^2 N\theta=l_i^2$. Hence $\alpha_j/\alpha_i=(l_j/l_i)\theta$ is a norm-one element of $K^\times$, which puts the two labels in the very same class.

Distinct characters on a torus are linearly independent. The sum vanishes on $W$, so every $Z_j$ vanishes on its own. Since $W$ dominates the base and $p_j$ is surjective, these are identities of sections on $E_1$.

## Separating the two original old characters within a class

Choose a split auxiliary prime of norm $\ell$ prime to $30q\prod_j l_j$ in an old ray class where the original norm-one eigenvalues of $C$ and $V$ differ by a nontrivial cube root. The availability of this class for the actual two sections, with infinitely many such primes, is the [ordinary Euler separation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). The eigenvalues are distinct also in $k$. On a line of degree $D$ use the isogeny correspondence given by the pullback along the conjugate prime and the trace along its mate, identifying the two equal-norm lines by the rigidification, with the common scalar normalization used on the old line. It intertwines
$$
             W_{d l_j^2}(\lambda)\,[r_\alpha]^*
                         =[r_\alpha]^* W_d(\lambda)
                       \qquad(\alpha\text{ in class }j).
$$
For the trace, multiplication by $r_\alpha$ permutes the geometric fiber of $[\lambda]$ bijectively onto the fiber over the multiplied base point, because $r_\alpha$ is prime to $\ell$. The pullbacks and the identification of their equal-norm lines commute by the cubical composite identity above. Thus no individual lift on an auxiliary fiber or extra factor of $\ell$ enters. A normalization common to both eigenvalues on the raised line gives the same separation. Applying this operator to $Z_j=0$ shows $U_{j,C}=U_{j,V}=0$.

These are global identities for every class, so they annihilate **all** the marked tuples at the chosen depths, separately in the two sections. In each separated sum the normalization depending on depth is a common nonzero factor. Thus $P*c=Q*v=0$ at cofinally many entire finite levels, and therefore as measures. Both $c$ and $v$ are nonzero by the full tame projection, and $k[[G]]\simeq k[[T]]$ is a domain. Finite sums of distinct Dirac measures embed in it, as can be seen by separating their supports on one finite level. This contradicts the choice of $P,Q$, proving (1) and (2).

## Consequences for actual finite levels

For any finite subfield $k_0\subset k$, prescribe any finite list of distinct $G$-translates of $c$, and a second such list for $v$. Their values on **each** sufficiently deep cylinder are jointly linearly independent over $k_0$. There are only finitely many nonzero scalar relations to exclude by (1). In particular the residue degree of $c(D_{h,b})/v(D_{h,b})$ tends uniformly to infinity with $h$, in the sense that it eventually avoids every specified finite subfield.

For $P\ne0$, the number of nonzero cylinders of the actual quotient measure $P*f+Q$ tends to infinity. Indeed supports on the finite levels have nondecreasing cardinality. Bounded cardinality would eventually make every nonzero parent have one nonzero child, with no new support above zero parents. This yields a finite sum of Dirac measures in the limit, contrary to (2). Also the ordinary power series of $f$ in $T=[1+q]-1$ has infinite Hankel rank over $k$ by the rationality criterion. These conclusions concern the quotient itself. A rate of growth on each prescribed proper disk, and the value of its augmentation derivative in characteristic zero, require further information.