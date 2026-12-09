# R1546 — 普通单边分歧除点塔上的临界值整性

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md)。以下保留全部证明正文。

# One-sided ramification and integral critical values in the ordinary division tower

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $\psi$ be its CM ideal character, normalized by $(\psi(\mathfrak l))=\mathfrak l$ at good primes. Fix $R=(-6,3)$. At a sufficiently large ordinary rational prime write $p\mathcal O_K=\mathfrak p\bar{\mathfrak p}$ and choose a generator $\pi$ of $\mathfrak p$. The valuation $v_{\mathfrak p}$ is normalized by $v_{\mathfrak p}(p)=1$.

For $n\ge1$ put
$$
 V_{\pi,n}=K(E[\pi^n]),\qquad
 Y_{\pi,n}=K(R_n),\qquad [\pi^n]R_n=R .
$$
Only the isomorphism class of $Y_{\pi,n}$ is used. A choice of compatible points gives the same fields as a tower. This is the ordinary one-sided tower of the same fixed point, rather than a change of the point with the study prime.

Choose periods $\Omega_\infty,\Omega_\infty^*$ for the good CM model as in the Eisenstein–Kronecker normalization, and set
$$
 \tau=\frac{2\pi i}{\Omega_\infty\Omega_\infty^*},\qquad
 Z_B=\tau^{[B:K]}L_B(\psi^2\circ N_{B/K},1).
                                                               \tag{1}
$$
The primitive $L$-function is used. The periods may be normalized on the original curve: changes made by a prime-to-$p$ CM isogeny or an isomorphism between good minimal CM models multiply the relevant algebraic factors by $\mathfrak p$-adic units.

We prove that the algebraic numbers in (1) satisfy
$$
 v_{\mathfrak p}(Z_{Y_{\pi,n}})\ge0,\qquad
 v_{\mathfrak p}(Z_{V_{\pi,n}})\ge-n .                            \tag{2}
$$
The assertion is a lower bound on valuations. It does not assert that either number is a unit, nor that their ratio bounds the strict adjoint group.

## The local lattice calculation behind the ramification restriction

We use the smoothed Eisenstein–Kronecker cocycle and its integral evaluation theorem in [Flórez, arXiv:2412.11332, Theorems 4.7 and 4.8, Lemma 4.9, and proof of Corollary 4.10](https://arxiv.org/pdf/2412.11332#page=30). The cocycle theorem, the pairing identity, and the avoidance lemma precede the assumption $p\nmid D_F$ made at the beginning of §4.6; the proof below rechecks the integral lattice and scalar factors in that section. The published corollary and the interpolation theorem in §5 do impose that assumption; they are not applied to our ramified fields as stated.

Here is the extension of the integral evaluation that is needed. Let $F/K$ have degree $d$, and assume it is unramified at $\bar{\mathfrak p}$, allowing arbitrary ramification at $\mathfrak p$. Take the infinity type
$$
 \lambda_{F,k,1}(x)=N_{F/K}(x)^k\overline{N_{F/K}(x)}^{-1},
 \qquad k\ge0 .
$$
Let the conductor and smoothing ideal be prime to $p$. For the polar avoidance step, enlarge the conductor by an ideal $\mathfrak g$ of $K$, prime to $p$ and the smoothing prime, with $N\mathfrak g>d!$. We choose it also sufficiently large to kill roots of unity congruent to one in $F$. For an integral ray-class representative $\mathfrak a$ prime to $p$, the normalized smoothed partial value of this type is $\mathfrak p$-integral.

We justify the last assertion including the ramified factors. The lattice $\mathfrak b$ in the cocycle can be chosen to be a unit ideal locally at both primes over $p$. Choose a $K$-basis $m_1,\ldots,m_d$ of $F$ that is a basis of this lattice at both these primes and has the prescribed smoothing-prime form. Such simultaneous choices follow by localization and approximation for a lattice over the Dedekind domain $\mathcal O_K$. Replacing the first vector by $m_1/\beta$, with $\beta$ a unit at both primes, is allowed.

Let $M=(\sigma_i(m_j))$ be the embedding matrix for the $d$ embeddings extending the marked embedding of $K$. Write
$$
 d_{\mathfrak p}=v_{\mathfrak p}(\operatorname{disc}_{F/K}),\qquad
 d_{\bar{\mathfrak p}}=v_{\bar{\mathfrak p}}
                         (\operatorname{disc}_{F/K}) .
$$
The relative discriminant determinant and the absolute discriminant identity give
$$
 v_{\mathfrak p}(\det M)=\tfrac12d_{\mathfrak p},\qquad
 v_{\mathfrak p}\!\left(\sqrt{|\operatorname{disc}F|}\right)
       =\tfrac12(d_{\mathfrak p}+d_{\bar{\mathfrak p}}).
                                                               \tag{3}
$$
These are identities for algebraic numbers in the chosen algebraic closure; a square root does not need to belong to $K$. The fixed discriminant of $K$ is a unit at $p$.

In the functional-equation form of the cocycle formula the scalar is
$$
 C_{\mathfrak c}
 =W_{\mathfrak c}\det M\,\Omega_\infty^d
                              (\Omega_\infty^*)^{-d},\qquad
 W_{\mathfrak c}
 =\frac{\zeta}
 {i^d\,N_{F/\mathbf Q}(\mathfrak c^{-1}\mathfrak b)
                         \sqrt{|\operatorname{disc}F|}},
                                                               \tag{4}
$$
where $\zeta$ is the root of unity from the two lattice translates. The norm in (4) is a $p$-adic unit. The ratio $\Omega_\infty^*/\Omega_\infty=-2i\,\operatorname{Vol}(\mathfrak a_0)$ for the fixed CM ideal $\mathfrak a_0$ is an algebraic unit at $p$ when $\mathfrak a_0$ is prime to $p$. Equations (3) and (4) give the exact valuation
$$
                 v_{\mathfrak p}(C_{\mathfrak c})
                    =-\tfrac12d_{\bar{\mathfrak p}}=0 .           \tag{5}
$$
Thus only the different on the conjugate side remains in this scalar. Allowing ramification on both sides would not justify (5).

The first lattice condition in (4.6) is also preserved: the chosen basis identifies $\mathfrak b$ with the standard lattice locally at both primes, and its trace-dual basis identifies the codifferent lattice $\mathfrak b^*$ with the standard dual coordinate lattice. Ramification changes that basis, but does not assert that $\mathfrak b^*$ equals $\mathfrak b^{-1}$ as an ideal. Smoothing is prime to $p$, so does not change these local coordinate lattices.

It remains to check the integral cocycle's polynomial and avoidance conditions. In the notation of the cited proof its polynomial values on the relevant lattice coset are
$$
 N_{F^*/K}(-r^*+\mathfrak b^*)^{\,l-1}
                     N_{F/K}(r+\mathfrak c^{-1}\mathfrak b)^k .
                                                               \tag{6}
$$
Here $\mathfrak b^*=\mathfrak b^{-1}D_F^{-1}$, interpreted in the conjugate $K$-space. For $l=1$ the first factor is absent. The remaining factor is integral because the conductor, representative and smoothing prime are prime to $p$. No assertion that the codifferent is integral has been made.

The polar avoidance proof is unchanged. For each of the finitely many nonzero linear trace forms furnished by the unit-cycle matrices, its forbidden residue classes modulo $\mathfrak g$ have proportion $1/N\mathfrak g$. There are at most $d!$ such forms. Their union is not the whole lattice. Chinese remaindering then chooses the adjustment $\beta$ to avoid all those forms and to be one at both primes over $p$ and at the smoothing prime. This preserves the local integral bases, hence (3). It also gives the full avoidance condition after adjoining $\mathfrak p^{-1}$; the old conductor is prime to $p$. This is precisely the use of Lemma 4.9, whose hypotheses contain no different restriction.

The integral cocycle evaluation now follows from Theorem 4.7. Its pairing with the unit cycle is integral, and (5) is a unit. The index $[U_{\mathfrak f}:V_{\mathfrak f}]$ in the formula can be made one: with the large auxiliary ideal just chosen, the ray unit group is torsion-free and its norm to $K$ is one. Indeed that norm is a unit of the imaginary quadratic field and is congruent to one modulo $\mathfrak g$, and a nontrivial root of unity of $F$ cannot be congruent to one at this sufficiently large auxiliary prime. This proves the asserted integral smoothed partial value, and summing partial values with finite character weights preserves integrality.

## Application to the two actual ordinary fields

For all sufficiently large $p$ the image of the $\pi$-adic CM character on $K(E[\pi^n])/K$ is $(\mathcal O_K/\pi^n)^\times$. Local inertia at $\mathfrak p$ already supplies this image. The fixed nontorsion point is not in $\pi E(K)$ outside a finite set of primes, by finite generation over $\mathcal O_K$. Inflation-restriction, with the central scalar $-1$, and Nakayama therefore give the full affine group
$$
 \operatorname{Gal}(K(E[\pi^n],R_n)/K)
       =(\mathcal O_K/\pi^n)\rtimes
                         (\mathcal O_K/\pi^n)^\times .
                                                               \tag{7}
$$
In particular $[Y_{\pi,n}:K]=p^n$ and
$[V_{\pi,n}:K]=p^{n-1}(p-1)$.

At $\bar{\mathfrak p}$ the isogeny $[\pi]$ extends to an étale isogeny of the good abelian scheme, since its differential is a unit there. Pulling it back along the integral point $R$ gives a finite étale scheme over the local integer ring. Thus both fields in (7), and their normal closures over $K$, are unramified at $\bar{\mathfrak p}$. The preceding one-sided result applies.

Take
$$
 \chi_B=(\psi/\bar\psi)\circ N_{B/K}.
$$
Its infinity type is $(k,l)=(1,1)$ and
$L_B(\chi_B,0)=L_B(\psi^2\circ N_{B/K},1)$, since
$\psi\bar\psi=N_{K/\mathbf Q}$. The period normalization of this value is exactly (1), up to the permitted local units. Its conductor is prime to $p$, since the original CM character has good reduction at both study primes and its local finite character is unramified.

We may remove the large auxiliary conductor without a loss at $\mathfrak p$. Choose its underlying prime $\mathfrak g$ to split completely in the normal closure of $B$, and choose the opposite residual CM character at its Frobenius to be some $a\ne1$ in $\mathbf F_p^\times$. These requirements are compatible. The normal closure is unramified at $\bar{\mathfrak p}$, whereas $K(E[\bar\pi])/K$ is totally ramified there and every nontrivial subextension is ramified there. Their intersection is therefore $K$. Chebotarev supplies arbitrarily large such primes, also avoiding every prescribed finite set.

Complete splitting in the normal closure forces the original residual $\pi$-character to be one, because that closure contains $V_{\pi,n}$. At every prime of $B$ above $\mathfrak g$ the residual value of $\chi_B$ is consequently $a^{-1}\ne1$. All Euler factors introduced by this extra conductor are units. The size and torsion restrictions on $\mathfrak g$ can be met at the same time.

For the smoothing factor choose an ideal $\mathfrak c$ of $B$ with prime norm to $K$. After summing the partial values the factor to remove is
$$
 1-\chi_B(\mathfrak c)N_{B/\mathbf Q}(\mathfrak c)
           =1-\psi(N_{B/K}\mathfrak c)^2 .                         \tag{8}
$$
For $B=Y_{\pi,n}$ choose a Frobenius whose affine linear part has reduction different from $1$ and $-1$. Such an affine transformation has a fixed point, hence the prime of $K$ has a degree-one prime $\mathfrak c$ in $Y_{\pi,n}$. The factor (8) is then a unit. This gives the first bound of (2).

For $B=V_{\pi,n}$ choose Frobenius with
$$
 \psi(\mathfrak l)\equiv1+\pi^n\pmod{\pi^{n+1}} .
$$
Its action on $V_{\pi,n}$ is trivial, so it again supplies a degree-one prime $\mathfrak c$. Local surjectivity and Chebotarev give such primes outside the enlarged conductor. Since $p>2$, (8) has valuation exactly $n$. Dividing the integral smoothed value by this one factor proves the second bound in (2).

## What the new bound supplies

Both fields are actual members of the fixed-point division problem, and both are ramified at the marked ordinary prime. Formula (5), the disappearance of the first factor in (6), and the explicit choices in (8) pay the ramification and smoothing costs instead of assuming the published unramified corollary applies.

There is no upper bound on either valuation in (2). In particular one cannot divide two integral critical values and conclude that their ratio is integral. Further work must compare the normalized numerator with the specified strict adjoint classes, and control the relevant denominator, before this input can produce infinitely many usual finite primary groups.


## 补证：惰性除点域上未拆分的整 norm 张量

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-unsplit-integral-norm-tensor-for-the-adjoint-critical-values-on-the-inert-division-fields.md)。以下保留全部证明正文。

# The unsplit integral norm tensor for the adjoint critical values on the inert division fields

Let $K=\mathbf Q(\sqrt{-3})$, let $E:y^2=x^3+225$ with its differential $dx/(2y)$, and denote its CM ideal character by $\psi$. Take the same fixed $R=(-6,3)$, compatible $p$-divisions $R_n$, and fields
$$
              Y_n=K(R_n),\qquad V_n=K(E[p^n])
$$
as in [the affine Artin comparison](../notes/2026-12-09-the-affine-artin-quotient-of-the-fixed-division-point-and-its-two-rational-critical-values.md). Here $p$ is sufficiently large and **inert** in $K$. Write $\mathfrak P=(p)$ and normalize $v_p(p)=1$. At the critical integer $1$ choose the CM type restricting to the conjugate embedding of $K$, and choose the periods $\Omega,\Omega^\vee$ for the elliptic curve and its dual from Kings–Sprang, Definitions 4.3 and 4.5. Put
$$
    \tau=\frac{2\pi i}{\Omega\Omega^\vee},\qquad
    Z_L=\tau^{[L:K]}L_L(\psi^2\circ N_{L/K},1),\qquad
    d_L=v_{\mathfrak P}(\operatorname{disc}_{L/K}).
$$
The periods are attached to this fixed elliptic curve. Changing a fixed elliptic CM basis changes the normalizing factor by an algebraic $p$-adic unit outside a finite set. The $L$-values here are primitive. We prove
$$
            v_p Z_{Y_n}\ge-\frac{d_{Y_n}}2,\qquad
            v_p Z_{V_n}\ge-\frac{d_{V_n}}2-2n.                    \tag{1}
$$
The half-discriminant loss comes from an exterior power of the original differential lattice. The two additional terms $n$ in the torsion field have separate sources. At an inert prime the conjugate of a CM Frobenius that is one modulo $p^n$ is again one modulo $p^n$.

## An integral specialization before splitting the restriction of scalars

We use [Kings–Sprang, Theorem 2.20, Definition 2.24, Theorem 3.27, and §§4.1–4.4](https://arxiv.org/pdf/1912.03657). Their general integral class in §2 is defined on an abelian scheme over a noetherian base. The splitting of the torus for the full field $L$, used in the statement of their Theorem 4.10, inverts the discriminant. We use the earlier integral class and contract a symmetric tensor with an integral norm polynomial before dividing by any period. Theorem 3.27 is used over $\mathbf C$ to compute the result of this contraction.

Let $L/K$ have degree $d$, let $\mathfrak f$ be a nontrivial integral modulus prime to $p$ through which the finite part of
$$
          \chi=(\psi^2\circ N_{L/K})\,N_{L/\mathbf Q}^{-1}
$$
factors, and choose an integral prime-to-$p$ smoothing ideal $\mathfrak c$ prime to $\mathfrak f$. We may use any nontrivial multiple of the conductor with these properties. In the unit group $\Gamma=U(\mathfrak f)$ take a torsion-free subgroup $\Gamma_0$ on which $N_{L/K}$ is one, of index prime to $p$. This is possible in the applications below: the norm image lies in $\mu_6$ and the ray units contain no $p$-power roots of unity because $\mathfrak f$ is nontrivial and prime to $p$. Killing the remaining finite torsion costs a $p$-unit. Its top homology has the integral oriented generator of the rank $d-1$ lattice. The trace from $\Gamma_0$ to the full ray-unit orbit and any resulting division by the index preserve integrality at $p$.

Choose a ray-class representative $\mathfrak b$ prime to $p\mathfrak f\mathfrak c$. The period lattice, apart from the fixed elliptic period, is $\Lambda=\mathfrak f\mathfrak b^{-1}$. Choose an $\mathcal O_K$-basis $e_1,\ldots,e_d$ of this fractional ideal, using $h_K=1$. It is a local integral basis of $\mathcal O_L$ at $\mathfrak P$. Use the Serre tensor abelian scheme associated to $\Lambda$ and the fixed elliptic curve with the conjugate $K$-embedding on its tangent. In the chosen basis this is a product of $d$ copies of the good elliptic scheme. Its $\mathcal O_L$-action, and the action of the ray units by automorphisms, are integral since they preserve $\Lambda$. The section represented by $1$ modulo $\Lambda$ is prime-to-$p$ torsion and is defined over a finite extension on which we may work; indeed the ideal $\mathfrak f$ annihilates it as $\mathfrak f\subset\Lambda$. Its annihilator is exactly $\mathfrak f$ as $\mathfrak b$ is prime to $\mathfrak f$. It is disjoint from the $\mathfrak c$-torsion. Thus the specialization in Definition 2.24 is integral, including its divided-power moment map. The degree-zero smoothing function on the finite étale $\mathfrak c$-torsion is the integral function of their (4.4.1).

In their notation the critical type has $\alpha=(1,\ldots,1)$ on the conjugate $K$-type and $\beta=(1,\ldots,1)$ on its conjugate. The required class therefore has derivative degree zero and moment degree $d$. Cap it with the oriented generator for $\Gamma_0$. It takes values in the coinvariants of
$$
                     \operatorname{TSym}^d(\mathcal H)
                               \otimes\bigwedge^d\omega_A.
$$
Here $\mathcal H$ is the dual de Rham module from Definition 2.24. Project each factor of $\mathcal H$ onto $\omega_{A^\vee}$ using just the two idempotents for $\mathcal O_K$. Indeed $p\nmid\operatorname{disc}K$, so these idempotents are integral over the chosen unramified quadratic coefficient ring, even when $p$ is inert. The Hodge exact sequence and the opposite $K$-actions on its submodule and quotient identify the required component with $\omega_{A^\vee}$, as already seen on each elliptic factor. This step does not split $\mathcal O_L\otimes\mathcal O_{\overline{\mathbf Q}_p}$.

Let $\sigma_1,\ldots,\sigma_d$ be the embeddings restricting to the chosen conjugate embedding of $K$. In the physical product coordinates $t_1,\ldots,t_d$, the split complex coordinates of the analytic period lattice are
$$
          z=M t,\qquad M=(\sigma_i(e_j))_{i,j}.
$$
In particular $\bigwedge_i dz_i=\det M\bigwedge_jdt_j$. On the moment factor the vectors corresponding to $\partial/\partial\bar z_i$ have as their physical coordinate columns $(\bar M)^{-1}\mathbf e_i$, times the single fixed elliptic comparison scalar between $\partial/\partial\bar t$ and a basis of $\omega_{E^\vee}$. On that integral physical basis use the symmetric functional given by the polynomial
$$
                    \mathcal N(X)=\prod_{i=1}^d
                                         \left(\sum_j\bar M_{ij}X_j\right).
                                                                    \tag{2}
$$
It is the conjugate norm polynomial on the local integral lattice. Its coefficients are integral at $p$. It is $\Gamma_0$-invariant since regular multiplication by a ray unit has norm one; the exterior determinant also has trivial action. Thus it contracts the coinvariants over the integral coefficient ring.

Over $\mathbf C$ it extracts precisely the multiweight having a single factor in each moment direction. Indeed substituting $X=\sum_i T_i(\bar M)^{-1}\mathbf e_i$ in (2) gives $\prod_i T_i$. All other multiweights evaluate to zero. The pairing here is $\operatorname{TSym}^d$ against $\operatorname{Sym}^d$ of the dual. The coefficient of $\prod_i T_i$ is one, also when $p\mid d!$. Hence this extraction has no factorial or codifferent denominator. Formula (2) is used on the integral tensor; the individual columns of $(\bar M)^{-1}$ are only used to compute it in characteristic zero.

Theorem 3.27 of Kings–Sprang now computes the contraction. In the first product factor the lattice rescales by $\Omega$, giving $(\bar\Omega/\Omega)^d$ from the Eisenstein series of type $(\beta,\alpha)$. In a single elliptic factor the remaining moment scalar is the inverse of the de Rham pairing of the two chosen differentials, by their Corollary 3.28. Their Proposition 4.6 gives this pairing as $\bar\Omega\Omega^\vee/(2\pi i)$. Consequently the full scalar from the elliptic model is $\tau^d$. The exterior factor supplies $\det M$ from above. The gamma factor in Theorem 3.27 is one at this multiweight, and the orientation sign is a unit. These calculations also apply on the fractional lattice $\Lambda$. One directly uses its product realization; equivalently the isogenies for $\mathfrak f,\mathfrak b,\mathfrak c$ in §§4.2–4.4 are all étale at $p$.

The resulting integral number is therefore $\det M\,\tau^d$ times the smoothed partial ray value, up to the chosen orientation and the factor $\chi(\mathfrak b)$ when attaching the ideal-class label. That factor is a $p$-unit since $\mathfrak b$ is prime to $p$. This identification is the analytic identity of Theorem 3.27 followed by (4.1.3) and the smoothing distribution of Proposition 4.12; all three are applied in characteristic zero. For each representative, $(\det M)^2$ generates the local relative discriminant in this CM embedding. At an inert $p$ its valuation is $d_L$, independently of the representative. Summing the finitely many partials gives the integral inequality
$$
 v_p\!\left((\chi(\mathfrak c)N\mathfrak c-1)\,
             \tau^d L_{\mathfrak f}(\chi,0)\right)
                                \ge -\frac{d_L}{2}.                  \tag{3}
$$
In (3) the Euler factors at all primes dividing $\mathfrak f$ are omitted. The only possible division at the ramified field comparison is the explicitly computed $\det M$. No ordinarity or condition on $\operatorname{disc}_{L/K}$ is required here.

## The two original fields and their Euler factors

The character $\chi$ is unramified at the study prime in both fields, since the finite-order local factor there is unramified before base change. In $Y_n$ its conductor is nontrivial. For example at the place of $K$ above $5$, the cubic part of the $15^2$ twist has nontrivial tame inertia even after squaring, whereas the good curve of coefficient one has trivial inertia there. For all sufficiently large $p$, $R$ has a $p^n$-division over this fixed local field for every $n$, by the finite residue and component groups and the pro-$5$ identity neighborhood. The degree-$q^n$ fiber is transitive over $K$ and contains this local point, so $Y_n$ has a completion equal to that original local field. The squared character retains nontrivial inertia at that completion. Use its actual conductor as $\mathfrak f$ in (3). Choose a good degree-one prime $\mathfrak l$ of $K$ whose Frobenius in the affine division group has linear coefficient $a$ with $a^2\ne1\bmod p$. The affine transformation has a fixed point as $1-a$ is invertible. Thus $\mathfrak l$ has a degree-one prime $\mathfrak c$ above it in $Y_n$. The smoothing factor is $\psi(\mathfrak l)^2-1$, a unit. Such primes exist by Chebotarev and the full CM image. This proves the first inequality in (1).

In $V_n$ the character has trivial conductor. Indeed outside the study prime the inertia image of the CM character at every bad prime is finite, and its reduction modulo $p^n$ is faithful there for large $p$. The field $V_n$ kills all these images. At $p$ the complex Hecke character of the good curve was unramified. Fix $t\in\mathcal O_K/p$ with $t\ne t^p$ and take a good degree-one prime $\mathfrak l$ having
$$
                          \psi(\mathfrak l)\equiv1+p^nt
                                                  \pmod {p^{n+1}}.
$$
For this congruence take any lift of $t$. Such primes split in $V_n/K$ and exist by the full image at level $n+1$. Let $\mathfrak g$ be one prime over $\mathfrak l$ in $V_n$, of residue degree one over $K$, and use the single ideal $\mathfrak f=\mathfrak g$ in (3). Its imprimitive Euler factor is
$$
            1-\chi(\mathfrak g)
              =1-\frac{\psi(\mathfrak l)}{\bar\psi(\mathfrak l)},
              \qquad v_p(1-\chi(\mathfrak g))=n.                   \tag{4}
$$
Only one prime of $V_n$ was deleted. Choose another such split degree-one prime with its Frobenius coefficient $1+p^nt'$ for $t'\ne0\bmod p$ and use any one prime above it for smoothing. Its factor $\psi(\mathfrak l')^2-1$ has valuation exactly $n$. Using the primitive function in (3) now costs precisely $2n$, as asserted.

Thus both the affine and the linear adjoint values have integral representatives in their natural determinant-period lattices with explicit Euler losses. The linear field also admits the separate [normal-basis index formula at the right critical integer](../notes/2026-12-09-the-two-elliptic-resolvent-matrices-on-the-fixed-division-fiber-and-the-integral-period-of-the-artin-quotient.md). Inequality (1) is one-sided; an upper estimate for the relevant period index or the strict adjoint Selmer image would require another input.


## 补证：正密度普通素数的单侧严格伴随像

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-strict-adjoint-image-on-the-one-sided-ordinary-division-tower.md)。以下保留全部证明正文。

# The strict adjoint image on the one-sided ordinary division tower

Keep \(E/\mathbf Q:y^2=x^3+225\), \(K=\mathbf Q(\sqrt{-3})\), and the single rational point \(R=(-6,3)\). Let \(\mathcal P\) be the rational primes which split completely in \(K(E[2])\), with the finitely many primes specified below removed. This is a positive-density set independent of any Selmer group. At every \(p\in\mathcal P\), choose either factor \(p=\pi\bar\pi\), a compatible system \([\pi]R_{n+1}=R_n\), and put
\[
 V_{\pi,n}=K(E[\pi^n]),\qquad
 Y_{\pi,n}=K(R_n),\qquad
 X_{\pi,n}=V_{\pi,n}(R_n).
\]
Write \(T_\pi=\mathbf Z_p(\alpha)\), \(Z_\pi=\mathbf Z_p(\alpha^2)\), \(S_n=\mathbf Z_p/p^n\), and normalize \(v_\pi(p)=1\). The element \(\pi\) generates the same local ideals as \(p\); a CM basis identifies their finite coefficient modules. Let \(b_p\) be the corank of the entire usual group \(\Sha(E/\mathbf Q)[p^\infty]\). The fields in this note are generated by one fixed point of the same fixed curve.

There is a specified strict submodule
\[
 \mathcal I_{\pi,n}\ \subset\
 H^1_{\mathrm{str}}(Y_{\pi,n},Z_\pi/p^n)
\]
such that
\[
 [Y_{\pi,n}:K]=p^n,\qquad
 \operatorname{length}_{\mathbf Z_p}\mathcal I_{\pi,n}
       \ \ge\ b_p n-\min(e_\pi(R),n).                         \tag{1}
\]
Here strict means unramified outside the places above \(2,3,5,p\) and zero at each of those finite places; \(e_\pi(R)\) is the finite divisibility depth of the local \(\pi\)-adic Kummer class of \(R\) at \(K_\pi\). The map producing the image is the same marked upper triangular construction as [the one-point inert comparison](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md), now with its ordinary local conditions proved below. In particular the first-layer image is at least \(b_p-1\). Its vanishing implies finiteness of the whole usual primary group, since a positive \(b_p\) is even.

These fields are unramified above \(\bar\pi\). Consequently the positive integrality theorem [for this one-sided division tower](../notes/2026-12-09-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md) applies to exactly the fields carrying (1):
\[
 v_\pi\!\left(\tau^{p^n}L_{Y_{\pi,n}}(\psi^2\circ N,1)\right)\ge0,
 \qquad
 v_\pi\!\left(\tau^{(p-1)p^{n-1}}
               L_{V_{\pi,n}}(\psi^2\circ N,1)\right)\ge-n.     \tag{2}
\]
Here \(\psi\), the original CM differential, and \(\tau=2\pi i/(\Omega\Omega^*)\) retain the normalizations of that theorem. Formula (2) is an integrality bound for these actual critical values; it is not an upper bound for \(\mathcal I_{\pi,n}\).

## A fixed positive-density set with both local gates

The splitting field \(K(E[2])/\mathbf Q\) is finite Galois. Chebotarev makes its completely split primes a set of density \(1/[K(E[2]):\mathbf Q]>0\). Such a prime is ordinary, and all four two-torsion points reduce over \(\mathbf F_p\). Thus
\[
 4\mid\#E(\mathbf F_p),\qquad a_p=p+1-\#E(\mathbf F_p)\text{ is even}.
\]
For \(p>7\), Hasse's bound gives \(|a_p|<p-1\). Ordinarity gives \(a_p\ne0\), and evenness excludes \(a_p=\pm1\). Hence \(a_p\not\equiv0,\pm1\pmod p\). The unit root of the local Frobenius polynomial is congruent to \(a_p\pmod p\).

At \(\pi\), the tame inertia character on \(T_\pi/p\) is the nontrivial cyclotomic character \(\omega\); on \(Z_\pi/p\) it is \(\omega^2\). At \(\bar\pi\), both are unramified, with Frobenius eigenvalues congruent to \(a_p\) and \(a_p^2\). They therefore have no invariants at either place. The Tate dual of \(Z_\pi\) is
\[
 Z_\pi'=\mathbf Z_p(\bar\alpha/\alpha),
 \qquad \alpha\bar\alpha=\chi_{\mathrm{cyc}}.
\]
It has a nontrivial \(\omega^{-1}\) inertia factor at \(\pi\) and a nontrivial \(\omega\) factor at \(\bar\pi\), so its residual local invariants vanish as well. The Tate dual of \(T_\pi\), of character \(\bar\alpha\), has no invariants by the same two local tests. At \(2,3,5\), the original nontrivial cubic inertia on the CM character remains nontrivial on these four modules. Removing the fixed old reduction primes and \(p\le7\) therefore gives all of the local \(H^0\) vanishings used below, integrally at every depth.

This choice also removes the possible ordinary anomaly at the opposite place. At \(K_{\bar\pi}\), the \(\pi\)-power torsion is the étale summand. The reduction has no \(\pi\)-primary point because its Frobenius minus one is a unit. Multiplication by \(\pi\) is an automorphism on the connected formal group there and on the required finite reduction quotient. Hence
\[
 \varprojlim_n E(K_{\bar\pi})/\pi^nE(K_{\bar\pi})=0.            \tag{3}
\]
At \(K_\pi\), in contrast, this local completion has rank one. A nonzero multiple of \(R\) in the formal neighborhood has nonzero formal logarithm: the logarithm is injective on a sufficiently small neighborhood, and \(R\) is nontorsion. Thus its \(\pi\)-adic Kummer class is nonzero.

## The integral adjoint input at split primes

The integral CM splitting for \(p>3\) embeds the induction of \(Z_\pi\) as the two-dimensional summand of \(\operatorname{ad}^0(T_pE)(1)=\operatorname{Sym}^2T_pE\); the induction of \(Z_\pi'\) is the corresponding summand of \(\operatorname{ad}^0(T_pE)\). The two projectors over \(K\) are the integral idempotents of \(\mathcal O_K\otimes\mathbf Z_p\), and passage between \(K\) and \(\mathbf Q\) divides only by \(2\).

The residual irreducibility hypothesis of Diamond--Flach--Guo holds at all sufficiently large split primes as well. The images of inertia at the two primes over \(p\) contain respectively \(\operatorname{diag}(a,1)\) and \(\operatorname{diag}(1,b)\) for \(a,b\in\mathbf F_p^\times\). Their products include the norm-one diagonal subgroup \(\operatorname{diag}(t,t^{-1})\) in the kernel of the cyclotomic character. For \(p>3\) its two characters are distinct. If \(F_p\) is the quadratic subfield of \(\mathbf Q(\mu_p)\), then \(F_p\ne K\); the group \(G_{F_p}\) contains an element outside \(G_K\) interchanging the two CM characters. A line invariant under that whole group would have to be one of the two distinct diagonal eigenspaces and also be interchanged with the other. This is impossible, including after extending the residual field.

Apply [Diamond--Flach--Guo, Theorems 2.7 and 3.7 and duality (56)](https://www.numdam.org/article/ASENS_2004_4_37_5_663_0.pdf) to this one fixed weight-two form. Its congruence ideal and old-level exclusions remove only finitely many rational primes. The rational adjoint finite Selmer groups vanish; the discrete untwisted group is zero once that fixed congruence ideal is a \(p\)-unit, and finite duality gives zero for the Tate-twisted group. Induction and the integral summands just described give
\[
 H_f^1(K,Z_\pi[1/p]/Z_\pi)
 =H_f^1(K,Z_\pi'[1/p]/Z_\pi')=0.                         \tag{4}
\]
Both discrete groups, not just rational vanishing of one summand, are used here.

Take \(\Sigma\) over \(2,3,5,p\) and infinity, with Tate-modified compact support. The vanishing (4) kills the strict groups with coefficients \(Z_\pi/p^n\) and \(Z_\pi'/p^n\) at every depth: the map into the corresponding discrete cohomology is injective because the discrete global invariants vanish, and a locally zero class satisfies the finite Selmer conditions. The local \(H^0\) computations also kill the dual local \(H^2\). Global duality and the imaginary-quadratic Euler characteristic, followed by integral reduction, give
\[
 H_c^1(K,Z_\pi)=0,\quad H_c^2(K,Z_\pi)=\mathbf Z_p,\quad
 H_c^3(K,Z_\pi)=0.                                             \tag{5}
\]
For example the dual of the middle module is the unrestricted degree-one group for \(Z_\pi'[1/p]/Z_\pi'\), of corank one and with no finite summand. These are the same compact-support conventions as in [the marked Heisenberg proof](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md); the ordinary local gates above supply its only changed hypothesis. Thus at depth \(n\) the first compact group is zero and the second is \(S_n\).

Put \(M_\pi=H_c^1(K,T_\pi)\). Its rank is \(1+b_p\). Indeed the global compact finite Selmer lattice for \(T_\pi\) has rank \(2+b_p\): over \(K\) the rational quadratic decomposition is \(E\) and its \(-3\) twist, and that twist is rationally \(3\)-isogenous to \(E\). The \(\pi\) and \(\bar\pi\) summands consequently each have the asserted rank; complex conjugation interchanges them. Strict localization subtracts exactly one rank at \(\pi\), because of the nonzero local logarithm of \(R\), while (3) contributes zero at \(\bar\pi\). The old local ranks are zero. Vanishing of residual invariants makes \(M_\pi\) free and identifies compact degree one with the strict subgroup of ordinary degree one. In particular
\[
 M_\pi/p^n\hookrightarrow M_{\pi,n}:=H_c^1(K,T_\pi/p^n).
                                                                    \tag{6}
\]

## The same marked map over a degree-\(p^n\) field

For all sufficiently large \(p\), \(R\) is not in \(\pi E(K)\): in the finitely generated \(\mathcal O_K\)-module \(E(K)\), the content ideal of the fixed nontorsion vector has only finitely many prime divisors. The local Lubin--Tate image at \(\pi\) gives
\[
 \operatorname{Gal}(V_{\pi,n}/K)=S_n^\times .
\]
Restriction of the residual Kummer class to \(G_{V_{\pi,n}}\) is injective by the central scalar \(-1\) in this group. The image of the integral cocycle \(r_n(g)=gR_n-R_n\) on \(G_{V_{\pi,n}}\), as a stable \(S_n\)-submodule, is therefore all of \(S_n\) by Nakayama. It follows that
\[
 \operatorname{Gal}(X_{\pi,n}/K)=S_n^+\rtimes S_n^\times .
\]
The stabilizer of the chosen \(R_n\) is its linear complement. This proves both the degree in (1) and independence of the \(K\)-isomorphism class from the division branch.

Use the actual extension
\[
 0\longrightarrow Z_{\pi,n}\longrightarrow U_{r,n}
       \longrightarrow T_{\pi,n}\longrightarrow0,\qquad
 g\longmapsto
 \begin{pmatrix}\alpha(g)^2&\alpha(g)r_n(g)\\0&\alpha(g)\end{pmatrix}.
\]
Its connecting map on compact cohomology is
\(\partial_{R,n}:M_{\pi,n}\to S_n\), by (5). Each \(y\) in its kernel has a unique compact lift \((z,y)\). On \(G_{Y_{\pi,n}}\) the chosen \(r_n\) is identically zero. Restriction and first-coordinate projection therefore give the strict class
\[
 F_{\pi,R,n}(y)\in H^1_{\mathrm{str}}(Y_{\pi,n},Z_{\pi,n}).
\]
Changing a representative adds an ordinary coboundary after projection, and the strict local trivializations transport with the lift.

The kernel is exactly
\[
 \ker F_{\pi,R,n}=M_{\pi,n}\cap S_n[r_n].                    \tag{7}
\]
For one inclusion, take \(u\in G_{V_{\pi,n}}\) with \(r_n(u)=1\) and \(v\) with \(r_n(v)=0\). The central commutator of the associated three-by-three representation reads \(y(v)\) on \(G_{X_{\pi,n}}\). A zero projected class makes this zero, so the restriction of \(y\) factors through \(r_n\). Equivariance under \(S_n^\times\) makes the resulting additive map multiplication by \(a\in S_n\); Sah's lemma descends \(y=a[r_n]\) to \(K\).

Conversely, if \(a[r_n]\) is strict, the column \((a r_n^2/2,a r_n)\) is a global lift vanishing on \(G_{Y_{\pi,n}}\). Locally write \(ar_n=(\alpha-1)t'\). If \(a=p^j u\ne0\), the local invariant vanishing modulo \(p^j\) implies \(t'=at\). The column is then the coboundary of \((-at^2/2,at)\). This proves its strictness even when \(r_n\) itself is not strict, and proves (7).

The kernel of \(\partial_{R,n}\) on the embedded lattice (6) has length at least \(b_p n\). The local integral module \(H^1(K_\pi,T_\pi)\) is free, its reduction injects into finite-coefficient cohomology, and the integral Kummer lattice is saturated. The nonzero class of \(R\) has finite depth \(e_\pi(R)\). Local vanishing of \(a[r_n]\) forces
\[
 a\in p^{\max(0,n-e_\pi(R))}S_n .
\]
Subtracting the resulting loss of at most \(\min(e_\pi(R),n)\) in (7) proves (1) for the image of the embedded kernel. It also proves its first-layer consequence.

## Ramification and the remaining arithmetic comparison

At \(\bar\pi\), the morphism \([\pi^n]\) on the good elliptic model is finite étale and the section \(R\) is integral by properness. Its fiber, and the kernel fiber defining \(V_{\pi,n}\), are finite étale over the local integer ring. Both fields are unramified there; their normal closures have the same property. The degrees are \(p^n\) and \((p-1)p^{n-1}\), respectively. Thus all the ramification hypotheses and the exact period normalizations of the one-sided critical-value theorem apply, giving (2).

The construction has reduced the necessary marked strict image from the inert degree \(p^{2n}\) tower to a degree \(p^n\) tower on a fixed positive-density set, and put it on the same fields as the stronger critical-value integrality. It has not bounded this image above. In particular (4) is a statement over \(K\) and cannot be reapplied to \(Y_{\pi,n}\) without further arithmetic input. The still required step is an upper bound for the actual image in (1), for infinitely many of these study primes, strong enough to exclude positive even \(b_p\).
