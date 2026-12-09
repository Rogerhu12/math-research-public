# The unsplit integral norm tensor for the adjoint critical values on the inert division fields

Let $K=\mathbf Q(\sqrt{-3})$, let $E:y^2=x^3+225$ with its differential $dx/(2y)$, and denote its CM ideal character by $\psi$. Take the same fixed $R=(-6,3)$, compatible $p$-divisions $R_n$, and fields
$$
              Y_n=K(R_n),\qquad V_n=K(E[p^n])
$$
as in [the affine Artin comparison](2026-12-09-the-affine-artin-quotient-of-the-fixed-division-point-and-its-two-rational-critical-values.md). Here $p$ is sufficiently large and **inert** in $K$. Write $\mathfrak P=(p)$ and normalize $v_p(p)=1$. At the critical integer $1$ choose the CM type restricting to the conjugate embedding of $K$, and choose the periods $\Omega,\Omega^\vee$ for the elliptic curve and its dual from Kings–Sprang, Definitions 4.3 and 4.5. Put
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

We use [Kings–Sprang, Theorem 2.20, Definition 2.24, Proposition 3.27, and §§4.1–4.4](https://arxiv.org/pdf/1912.03657). Their general integral class in §2 is defined on an abelian scheme over a noetherian base. The splitting of the torus for the full field $L$, used in the statement of their Theorem 4.10, inverts the discriminant. We use the earlier integral class and contract a symmetric tensor with an integral norm polynomial before dividing by any period. Proposition 3.27 is used over $\mathbf C$ to compute the result of this contraction.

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

Proposition 3.27 of Kings–Sprang now computes the contraction. In the first product factor the lattice rescales by $\Omega$, giving $(\bar\Omega/\Omega)^d$ from the Eisenstein series of type $(\beta,\alpha)$. In a single elliptic factor the remaining moment scalar is the inverse of the de Rham pairing of the two chosen differentials, by their Corollary 3.28. Their Proposition 4.6 gives this pairing as $\bar\Omega\Omega^\vee/(2\pi i)$. Consequently the full scalar from the elliptic model is $\tau^d$. The exterior factor supplies $\det M$ from above. The gamma factor in Proposition 3.27 is one at this multiweight, and the orientation sign is a unit. These calculations also apply on the fractional lattice $\Lambda$. One directly uses its product realization; equivalently the isogenies for $\mathfrak f,\mathfrak b,\mathfrak c$ in §§4.2–4.4 are all étale at $p$.

The resulting integral number is therefore $\det M\,\tau^d$ times the smoothed partial ray value, up to the chosen orientation and the factor $\chi(\mathfrak b)$ when attaching the ideal-class label. That factor is a $p$-unit since $\mathfrak b$ is prime to $p$. This identification is the analytic identity of Proposition 3.27 followed by (4.1.3) and the smoothing distribution of Proposition 4.12; all three are applied in characteristic zero. For each representative, $(\det M)^2$ generates the local relative discriminant in this CM embedding. At an inert $p$ its valuation is $d_L$, independently of the representative. Summing the finitely many partials gives the integral inequality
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

Thus both the affine and the linear adjoint values have integral representatives in their natural determinant-period lattices with explicit Euler losses. The linear field also admits the separate [normal-basis index formula at the right critical integer](2026-12-09-the-two-elliptic-resolvent-matrices-on-the-fixed-division-fiber-and-the-integral-period-of-the-artin-quotient.md). Inequality (1) is one-sided; an upper estimate for the relevant period index or the strict adjoint Selmer image would require another input.
