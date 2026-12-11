# The two separate arithmetic height identities on the original graph surfaces

**Proved.** Put $H=h(J)$ and $B=\operatorname{den}J$ at an actual sufficiently large exceptional prime $p$. For each marked norm-minus-one graph slope $\alpha$, use the splitting depths $t_{\alpha,q}$ of [the truncated projector theorem](R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings.md), at all potentially good primes $q$. At $q\ne2$ label a positive depth by the parity of $\operatorname{Tr}F$ of the splitting projector, including at $p$. There are nonnegative numbers $d^{\mathrm{ev}}_{\alpha,2}, d^{\mathrm{odd}}_{\alpha,2}$ with
$$
       d^{\mathrm{ev}}_{\alpha,2}+d^{\mathrm{odd}}_{\alpha,2}
                                      =t_{\alpha,2}+O(1)
$$
such that, for $\sigma=\mathrm{ev},\mathrm{odd}$, respectively $w=32,48$, $S_\alpha=F_\alpha,T_\alpha$ in the [archimedean calculation](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md),
$$
 \begin{aligned}
 8\left(d^\sigma_{\alpha,2}\log 2+
         \sum_{\substack{q\ne2,\ v_q(J)\ge0\\\text{parity }\sigma}}
                             t_{\alpha,q}\log q\right)
     =\frac{w}{12}H-\frac4p\log B-\frac w2\log p
                      +\log|S_\alpha(\tau)|+O(1).                   \tag{1}
 \end{aligned}
$$
The constants are absolute. In particular outside $O_\nu(p^{2/3+\nu})$ slopes the two parenthesized expressions are $(1/3+o(1))H$ and $(1/2+o(1))H$. This assigns positive total weight separately to each parity before removal of the dyadic contribution.

## 1. The product divisor as an integral deformation condition

On the moduli stack of principally polarized abelian surfaces over $\mathbf Z$ the product locus is a smooth relative divisor in the stack sense, with the unordered pair of factors. We give details to identify its local equation with the precision being measured. One may work in étale charts with an auxiliary neat level prime to the residue characteristic. The unordered product map from the quotient of the square of the elliptic stack by exchange is representable and has at most one geometric point in any fibre, with no stabilizer relative to its image. Indeed the two elliptic factors are the only elliptic subvarieties of polarization degree one, by addition of the two projection degrees. Endomorphisms lift uniquely if they lift across a nilpotent thickening, by rigidity. Thus the map is unramified, using the factor projectors after ordering étale locally. It is proper by the valuation criterion: over a discrete valuation ring with abelian scheme target the generic polarized projectors extend by the Néron property, their identities extend, and complementary projectors split the scheme. For an unordered decomposition the possible ordering cover is unramified: over the strict henselization, after a finite extension giving the factors, inertia fixes the ambient special fibre and hence each specialized projector. Two generic projectors specializing to the same one agree, by rigidity or by prime-to-residue-characteristic Tate modules with good reduction. Thus inertia cannot interchange them, and extension descends. The map is consequently a closed immersion (proper, unramified and universally injective). The source and target are smooth of relative dimensions two and three. Here we use the standard smoothness of the moduli stack of principally polarized abelian varieties, equivalently the smooth polarized deformation space with tangent space of symmetric forms, as in G. Faltings and C.-L. Chai, *Degeneration of Abelian Varieties*, 1990, Chapter I. In particular a local equation $u$ of this divisor over a strict local chart measures exactly the splitting condition modulo every power of the uniformizer. On a strictly henselian Artinian base the ordering presents no obstruction. Thus its normalized valuation on the good surface is $t_{\alpha,q}$. The same remains true on extending the base. It is finite since the generic surface is not a product.

Let $\chi_{10}$ denote the level-one genus-two form proportional to the product of the squares of the ten even theta constants, with fixed rational Fourier normalization. In characteristic zero its divisor in the interior is twice the product locus. Indeed the product of elliptic curves has the single vanishing odd-odd constant, simple in the off-diagonal period by the nonzero derivatives of both odd elliptic theta functions. Away from the product, an even theta null on a smooth genus-two Jacobian would give a degree-one theta characteristic with at least two sections, which is impossible. We use here the classical genus-two Torelli description and theta-null criterion, e.g. J.-I. Igusa, *Theta Functions*, 1972. It follows on the integral stack that the normalized valuation of $\chi_{10}$ in a good Hodge frame is
$$
                             2t_{\alpha,q}+O_q(1).
$$
Throughout this proof $O_q(1)$ means bounded by an absolute constant vanishing outside a **fixed finite set** of primes. Indeed the horizontal divisor is the stated multiple of the relative product divisor, and any difference is vertical on a smooth stack of finite type over $\mathbf Z$. At each point the special fibre is locally irreducible and has equation $q$, so the remaining local order is an integer from a fixed finite list. This argument does not need a primitive Fourier normalization at two.

## 2. Separating the factors away from two

On the finite étale level-two cover away from two use the good Hodge frame of the surface. The two products of theta eighth powers are sections of determinant weights $w/2$. At a product exactly one has a zero, of order eight. The two alternatives on the product divisor are open and closed, since they depend only on how the two factor planes sit in the marked binary space. The distinguished even refinement associated to the product is the sum of the two odd refinements on its factors. In the original marking it is diagonal precisely when the binary exchange interchanges the factors, which is precisely the even-trace condition by [the adjacent-graph argument](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md). This identification of the binary labels specializes since all binary torsion is étale. The same projector argument at $p$ was given in [the level-prime theorem](R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts.md). Thus for $q\ne2$ the good frame valuation $s_{\alpha,q}$ of the indicated product is
$$
                  8t_{\alpha,q}\mathbf 1_{\text{parity }\sigma}+O_q(1).
$$
As before the vertical term is independent of $p$ in the stated bounded sense: the sections under discussion are the two fixed products on the moduli space of marked surfaces, before restriction to any graph locus.

At two the individual valuations are bounded below by an absolute constant. To see this take a finite type smooth scheme atlas of the integral stack, and normalize in the finite cover giving the generic binary marking. This normalization is finite by excellence. On it each theta product in its Hodge line has no horizontal poles and multiplication by a fixed power of two clears all poles above two locally over $\mathbf Z_{(2)}$, by normality and finite type. A good model with generic marking lifts to this normalization after base extension, by the valuative criterion. The sum of the two valuations is $8t_{\alpha,2}+O(1)$ since the product is a fixed multiple of $\chi_{10}^4$. Taking their positive parts divided by eight gives the asserted dyadic quantities. Good models for the distinct embeddings give the same products under the marked graph identifications: simultaneous binary change of basis and the quarter turn for Cartan conjugation preserve each product.

## 3. The rational scalar and the local corrections

Put
$$
                V_\alpha=\frac{S_\alpha^3}{\Delta_E^{w/4}},
$$
where the numerator is pulled back under the graph quotient using the determinant of differentials on $E^2$. The weights cancel and $V_\alpha$ is rational and nonzero by the descent of the theta products in [the even calculation](R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md) and [the odd calculation](R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale.md). In a good frame at an integral prime of $J$, the discriminant is a unit and
$$
                 v_q(V_\alpha)=3s_{\alpha,q}
                                  +\tfrac{3w}{2}\mathbf1_{q=p}.        \tag{2}
$$
Indeed away from $p$ the isogeny has invertible differential. At $p$ its finite flat kernel is a graph isomorphic to $E[p]$. In the conormal sequence of invariant differentials the cokernel of pullback is therefore $\omega_E/p\omega_E$ by the multiplication isogeny. This gives determinant valuation one with $v_p(p)=1$, hence the indicated correction.

At a true pole $q$ one has $q\nmid 2p$ for sufficiently large $p$. The prime $p$ is potentially good, while at a pole away from $p$ the twisted Tate representation is unramified as in [the radical bound](R2119-a-five-sixths-radical-bound-at-heights-above-p-log-p.md). Its Frobenius has eigenvalue ratio $q\bmod p$, so is scalar or has projective order two in the nonsplit normalizer, giving $q\equiv\pm1\bmod p$. The leading terms in the two cited cusp expansions are units there, including the nonzero cyclotomic sine factors. The period differential frame agrees with the pullback frame since the real periods of the quotient chart are unchanged. Thus the common order four in the $p$-th root of the Tate parameter gives
$$
                   v_q(V_\alpha)=(12/p-w/4)v_q(B).
$$
At infinity in the fundamental domain $\log|\Delta(\tau)|=-\log^+|J|+O(1)$, hence
$$
          \log|V_\alpha|=3\log|S_\alpha(\tau)|+
                                      (w/4)\log^+|J|+O(1).
$$
In the product formula use $H=\log B+\log^+|J|$, (2) and the estimates of §§1–2, then divide by three. This proves (1). Finally $\log p=o(H)$ and the absolute logarithms of the products are $o(H)$ on the asserted set by the archimedean bound, proving both asymptotics.
