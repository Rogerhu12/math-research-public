# Linear finite common mass, including two and the coefficient prime

Use two free theta labels $m,m'$ with different rows and different columns in the [common valuation theorem](R2119-a-linear-common-mass-bound-for-free-marks-with-different-repeated-and-singleton-labels.md). As there put $A_q=\min(v_q(W_m)^+,v_q(W_{m'})^+)$ at any embedding, $v_q(q)=1$.

**Theorem (proved).** One has
$$
          A_2\log 2+A_p\log p\ll\log(2p),\qquad
        \sum_{q\ {\rm finite}}\log q\sum_{v\mid q}d_v A_{q,v}\ll p,
$$
where the two embeddings in the first bound are arbitrary, $F=K\mathbf Q(E[2])$ and $d_v=[F_v:\mathbf Q_q]/[F:\mathbf Q]$. These bounds have absolute constants independent of the original height and the retained profile. Primes $2,p$ are potentially good for the original source by the true-pole congruence and the coefficient-prime classification.

## 1. Reading the primitive values

In good reduction let $w_m$ denote the coefficient of the weight-eight form $s_m$ in a primitive top Hodge differential, after extension. By [the individual evaluation calculation, §1](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md),
$$
                v_q(W_m)=v_q(w_m)+8v_q(d),\qquad
                0\le v_q(d)\le 3v_q(2p),
$$
since the elliptic discriminant is a unit. At $p$, if $A_p>24$, the primitive theta evaluations before taking sixteenth powers both have valuation at least $(A_p-24)/16$. The marked product-chart argument in §1 of the common valuation theorem uses only the principally polarized abelian scheme, not an étale graph. It gives an elliptic projection modulo valuation $(A_p-24)/32$, odd for both marks on its image plane. The two-frame is étale here, so this statement about the plane is preserved on the original two-torsion. Taking the integer part of that depth and applying the [transport theorem](R2119-transporting-a-deep-elliptic-projector-to-a-complex-graph-at-the-degree-primes.md) gives $A_p=O(1)$.

## 2. Closed product charts in residue characteristic two

Use the fixed fine moduli space of principally polarized threefolds with a full symplectic level three over $\mathbf Z_{(2)}[\zeta_3]$. For each symplectic plane $L$ in the standard ternary space, fix symplectic bases on $L,L^\perp$. The product map from the spaces of elliptic curves and polarized surfaces with these frames is a closed immersion. Its image carries the corresponding symmetric projection $e_L$.

Here are details. It is a finite type separated map on the fine spaces. The factor, if present, is unique geometrically for the specified $L$: distinct elliptic direct factors of a principal polarization are orthogonal by uniqueness of the decomposition into indecomposable principally polarized factors, and their ternary planes are distinct. Once the projected factor is fixed its complement and both frames are prescribed. The map is unramified since a projection as an endomorphism has at most one lift through a square-zero thickening by rigidity, and the two factors of a lifted projection are its image and complementary image. It is proper by the valuative criterion over discrete valuation rings. The generic projection extends on the given abelian scheme by the Néron mapping property for good reduction, and the idempotent and symmetry identities extend as well. The images of complementary idempotents split the abelian scheme into its product factors: they are the kernels of the complementary projections, proper smooth retracts with connected fibres, and addition is inverse to the pair of projections. Symmetry makes the polarization block diagonal and the restrictions are principal. The frame on each summand extends by the specified ternary subspace, since three is invertible. This supplies the extension, including when the surface becomes decomposable. A proper unramified universally injective morphism here is a closed immersion (it is finite, and fibrewise the algebra is zero or the residue field, so use Nakayama).

Let $Z$ be the normalization of the fine space in the characteristic-zero cover with an ordered symplectic two-frame, taking all components. It is finite by excellence. Over $Z$ the geometric two-torsion sections $P_i$ of the frame extend as sections: the torsion scheme is finite and a rational section over a normal base extends by integrality. The sections need not be a frame in the closed fibre. For each even characteristic on the standard binary symplectic space, $2^C s_m$ extends as an integral section for an absolute $C$, by clearing denominators on a finite cover of this fixed space. All data here are independent of $p$.

For each $L$ and each symplectic binary plane $B$ on which both refinements are odd, take the closed subscheme $Z_{L,B}$ of the pullback of the corresponding product chart defined by
$$
                    e_L P_i=\sum_j (b_B)_{ji}P_j
                         \quad\text{for every }i ,
$$
where $b_B$ denotes the binary projection onto $B$ along $B^\perp$. These are equations on actual sections of a separated group scheme. In particular, satisfying them modulo a high power does not require that the six sections remain independent in the closed fibre.

## 3. Uniform depth on one of the charts

Write $\mathcal I$ for the ideal generated in local Hodge frames by $2^C s_m,2^C s_{m'}$, and $\mathcal J_{L,B}$ for the ideal of $Z_{L,B}$ in $Z$. In characteristic zero every common zero of the two sections belongs to some $Z_{L,B}$. Indeed an indecomposable threefold has at most one vanishing even characteristic. In a product of dimensions one and two with indecomposable surface the two vanishing marks are odd on the same elliptic factor. At a triple each is odd on two factors, so they share one.

Consequently there are absolute positive integers $a,b$ with
$$
              2^a\left(\prod_{L,B}\mathcal J_{L,B}\right)^b
                       \subseteq\mathcal I .
$$
This is the radical inclusion after inverting two, followed by taking a power of a finitely generated ideal and clearing denominators on a finite affine cover. There are only finitely many pairs of binary characteristics. If the indexing set were empty the product ideal would be the unit ideal.

After a finite local extension the actual point extends to $Z$ by good reduction, the prime-to-two level and finiteness. Write $d_{L,B}$ for the minimum valuation of the chart ideal at this point, allowing infinity. From the inclusion and §1,
$$
            A_2-24\le a+b\sum_{L,B}d_{L,B}
$$
when $A_2>24$. The harmless factor $2^C$ only increases the valuation on the left before the lower estimate. If $d_{L,B}\ge N$ for a positive integer $N$, the point modulo valuation $N$ factors through $Z_{L,B}$. It gives the elliptic projection with the displayed action on the reductions of the **original** binary torsion sections. By §1 of the transport theorem this is the action read on the original geometric two-torsion once $N>4$. Its image plane would be odd for both marks. Thus the transport theorem gives $d_{L,B}\ll 1+\log_2(2p)$ for every pair. This proves the dyadic bound. The other primes have total mass $O(p)$ by the common valuation theorem, proving the result.
