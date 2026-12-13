# R2813 — Each Artin period generates the native integral ideal at both types of study prime by a generic Pfaffian

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-each-artin-period-generates-the-native-integral-ideal-at-both-types-of-study-prime-by-a-generic-pfaffian.md)。以下保留全部证明正文。

# Each Artin period generates the native integral ideal at both types of study prime by a generic Pfaffian

Take $A:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Use the two weight-one Artin readings $P_\Sigma,P_\Sigma^*$ of [R2964](../notes/2026-12-13-a-classical-one-sided-artin-theta-series-at-fixed-cm-elliptic-curves-gives-the-exact-native-central-value-product-on-every-tame-face.md), with the same orientations and fixed old operations. For every sufficiently large study prime $p$, **split or inert**, take any marked finite product of split angular quotients $\Delta_\Sigma=\prod C_{p^{b_q}}$ at the regular primes of [R2968](../notes/2026-12-13-one-local-artin-period-detects-the-usual-primary-at-a-positive-density-set-of-inert-study-primes-with-arbitrarily-long-unchanged-fourier-prefixes.md), including regularity for $A,C$. Let $O$ be a finite unramified coefficient DVR at any one place realizing the readings and the fixed old data, enlarged if needed. Put $R=O[\Delta_\Sigma]$, write $T_\Sigma$ for the bounded cubic period and $[2]$ for squaring group labels. Then
$$
 \boxed{\qquad (P_\Sigma)=(P_\Sigma^*)=([2]T_\Sigma)
                =([2]\operatorname{Pf} N_\Sigma)\qquad\text{in }R .\qquad}       \tag{1}
$$
Here $N_\Sigma$ is the usual alternating presentation of R2421 and R2684. The two separate equalities hold even when the coefficient-field conjugation interchanges places. There is no requirement that Frobenius be complex conjugation on the old data. No square root is taken in a finite cyclic normalization alone.

In particular at a single regular split $q$ with $p^b\mid q-1$, put $h_q=[X]P_{\{q\}}\bmod p^b$, $X=\sigma_q-1$. Then
$$
 \Sha(A/\mathbf Q)[p^\infty]\text{ is finite}
       \quad\Longleftrightarrow\quad
                 h_q\ne0\quad\text{for some such }(q,b).                 \tag{2}
$$
When finite of order $p^{t_p}$, the minimum truncated valuation at depth $b$ is $\min(b,t_p/2)$ and is attained at positive density. In the infinite case the single reading vanishes at **every** depth, including the upper half of the precision left undecided by the product alone. The same statements hold for the other period. These are conclusions about the original usual primary.

## Removing an added letter and holding the coefficient ring fixed

Let $v$ be a fresh regular letter. Specialization of its angular coordinate to one gives
$$
            P_{\Sigma\cup v}|_{X_v=0}=u_{\Sigma,v}P_\Sigma
$$
with a unit in the smaller angular group ring after coefficient extension, and similarly for the dual. Here are details for the linear period. At an arbitrary character of the smaller support the new one-sided series deletes the marked Euler factor, by $1-\xi(\mathfrak v)V_v$ with $\xi=\Omega\lambda_\eta^2$ as in R2964. Its spherical diagonal Whittaker series had both roots and its new series retains just the unmarked root. Thus the ratio of the linear split Mellin functionals is
$$
                         1-v^{-1/2}\xi(\mathfrak v)\chi'(v).
$$
Indeed the original generating series is the product of the two reciprocal linear factors, and the retained factor is the one in R2964. Equivalently apply split toric equivariance to the translated vector. This last identity holds even at a zero global period. The moved toric character is $\chi'=\mu_B\eta/(\nu\circ N)$. Its product with the deleted root is the unitary parameter of $\psi_A\eta^2$ in the chosen slot, since the one-sided twist cancels its inverse. Thus the displayed expression is the specialization of $1-\psi_A(\mathfrak r)[g]/v$ for a place $\mathfrak r\mid v$ and a group label on the remaining support, with conjugate slot in the reverse convention. Its augmentation is a unit by regularity. The old packet measure and the normalized Fourier coefficient at one are unchanged. Compatible markings give this identity at every old character, including partial conductors, and a common diamond change only contributes a unit. Fourier inversion over the fraction field proves the asserted deletion in the torsion-free ring. The dual computation uses the conjugate factor. The downward deletion is a unit by [R2912](../notes/2026-12-12-a-single-scalar-for-all-initial-cubic-brandt-moments-and-their-genuine-cm-poincare-pfaffians-at-arbitrary-tame-depth.md).

We will append letters of unbounded angular order. Their values may require larger unramified coefficient extensions. Fix the old $O$ containing the local realization of the field $H$ in R2968 as well as the data on $\Sigma$. For an enlarged support write $O'/O$ for a finite unramified extension containing all its coefficient values. By the common-diamond law (3) of R2968, conjugation over $O$ sends the enlarged period $P$ to $[d_\gamma]P$ for a group label. Take $a\in O'$ with trace one, possible by surjectivity of residue trace and lifting followed by unit scaling. Then
$$
       \operatorname{Tr}_{O'/O}(aP)
                =P\sum_\gamma\gamma(a)[d_\gamma]
$$
is defined over $O$ and the multiplier is a unit by augmentation one. Do this separately for the dual. For the traced generators the product-ideal identity of R2968 and the deletion-ideal identities descend to $O$ by faithful flatness. Consequently all generators and all units in the ideal comparisons can now be taken over $O$. We use that two generators of the same principal ideal in a local ring are associates, including when the ideal is zero. The two traced generators vanish at total augmentation: the original complex product there is the absolute square up to the fixed nonzero scale, with the zero $A$ value. Thus each vanishing is an algebraic identity before tracing.

## Fresh variables with an irreducible initial form

Write $\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)=2k$ with $k\ge1$. For each integer $j$ growing to infinity append $s=\binom{2k}{2}$ distinct fresh regular letters of angular order $p^j$. Use the split first-obstruction prescription of R2820 and R2912 to make their first matrices the elementary alternating matrices in the fixed basis, up to nonzero factors. The choices use the scalar $-1$ elliptic baseline, with fixed old splitting and arbitrarily deep cyclotomic condition. Each fresh prime can avoid all previously specified primes. Only the fixed $p$ is used in this construction.

Represent the two traced readings and $[2]T$ by polynomials in the new variables $Y_1,\ldots,Y_s$ over $R$. The product of the first two is the square of the third times a unit modulo the new relations $(1+Y_i)^{p^j}-1$. Lift that unit too, and retain the units realizing the three deletions to the old support. By coefficientwise compact extraction as in R2956, including the deletion units, we obtain
$$
            x y = v z^2,\qquad v\in R[[Y_1,\ldots,Y_s]]^\times ,
                    \qquad x,y,z\in R[[Y_1,\ldots,Y_s]] .              \tag{3}
$$
Indeed the relations tend to zero in the maximal-ideal topology. Their multiples by arbitrary integral polynomials do too. All three constant-in-$Y$ terms are associates respectively of $P_\Sigma,P_\Sigma^*,[2]T_\Sigma$. Each is zero at old augmentation. Modulo the maximal ideal of $R$ the initial homogeneous form of $z$ has degree $k$ and is a nonzero scalar times
$$
                    \operatorname{Pf}((c_{ab}Y_{ab})_{a<b}),\qquad
                            c_{ab}\ne0,                                \tag{4}
$$
where the matrix is completed by skew symmetry. This is R2912 after setting the old variables to zero and using unit deletions. The squaring of labels multiplies the linear entries by two. For $p^j>k$ no truncation affects (4), and the nonzero factors can be fixed along the subsequence over the finite residue field.

The form (4) is geometrically irreducible. For $k=1$ it is linear. Otherwise its zero set over an algebraic closure is the alternating matrices of rank at most $2k-2$, the closure of the single congruence orbit of rank $2k-2$ by the alternating normal form and degeneration of blocks. This closure is irreducible. The Pfaffian has no repeated power since it has degree one in each separate upper entry. The nonzero coordinate rescalings do not change the conclusion.

## Descent through the nonnormal old group ring

Let $\widetilde R$ be the normalization of $R$ in its rational algebra. It is a finite product of finite-extension DVRs and $\widetilde R/R$ has finite length. In every DVR component the reduction of $z$ still has initial form (4), since the old group elements reduce to one. Thus $z$ is irreducible in the power series ring over that DVR: a product of nonunits would reduce to a product of nonunits with nonzero product, factoring its initial form. This regular local power series ring is factorial. Both $x$ and $y$ are nonunits in every such component, since they vanish at the total augmentation and all old characters reduce to the identity. By (3) they are therefore each associates of $z$ in every component.

For completeness, $z$ is a non-zero-divisor on $(\widetilde R/R)[[Y]]$. Filter the finite-length module by a composition series and take formal series coefficientwise. On each successive quotient the action is multiplication by the nonzero residue series in a power series ring over the residue field. It is injective there, hence on the full module. Therefore the unit $x/z$ in $\widetilde R[[Y]]$ lies in $R[[Y]]$, since its class in the quotient is killed by $z$. Its constant term is a unit there as well, by reduction at any component. The same holds for $y/z$. Setting all $Y$ equal to zero and using the three tracked deletion units gives (1), including specializations that are zero-divisors or zero.

## The full primary and the single linear reading

In the cyclic ring of depth $b$, $I/I^2$ is free of rank one over $O/p^b$ for the augmentation ideal $I$. Thus (1) identifies the valuations of the first terms of the two readings with that of the original Pfaffian: an associate contributes a unit and the square of labels contributes two. At augmentation the alternating presentation has free nullity two plus the divisible corank of the usual primary. If this corank is positive the nullity is at least four by parity and every Pfaffian term uses at least two nonconstant entries in skew elementary-divisor coordinates. If the primary is finite, the coefficient is the product of one entry per nonzero skew block, of total valuation $t_p/2$, times the linear alternating entry on the free two-plane, up to a unit. The two free vectors reduce to independent Selmer classes by saturation of the kernel. As in the last section of R2956, the split first-obstruction prescription can be made nonsingular on this plane at positive density for any given depth. The prescription with scalar $-1$ works in both CM types by R2912. This proves (2) and the exact valuation assertion.

This identifies each classical Artin period separately at every coefficient place. Nonzero evaluation for infinitely many different study primes still has to be proved.
