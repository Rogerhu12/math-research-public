# A single matrix of fractions for the varying second-lift differences on the original fields

Use [the simultaneous splitting calculation](R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md) and [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md), with their fields $K_m$, groups $\Gamma_m,\Delta_m,U,N$, integer $k$, rings $R_m,R,B_m,B,D_R$, and primes $\mathcal T$. In particular $\Gamma_m=\operatorname{Gal}(K_m/K_1)$ and $U=\varprojlim\Gamma_m$. Use rows for left modules, and $*$ for transpose with group inversion. Put
$$
                   w=p^{h-1},\qquad s=s_m=p^{m-1},\qquad a_m=s^3/w^2
$$
at $m\ge h$. The letter $w$ here is a weight.

Use the $k$ identity generators on the left of (2) of the original projective module and their $\Gamma_m$-translates. This gives maps
$$
                    \phi_m:R_m^k\longrightarrow Y_m\subset X_m^0 .
$$
Their images of the generators are corestriction compatible. We use the part of the regular source indexed by the identity in $N$.

**Theorem.** Fix $u\in\mathcal T$. For $t\in\mathcal T$ distinct from $u$ there are skew matrices $\Theta_t\in M_k(D_R)$ in a fixed compact subset with these properties.

1. Suppose the reductions of some rows $P\in M_{d,k}(R)$ at level $m$ map by $\phi_m$ into the characters split at both $t,u$. Pull $D_{tu,m}$ back by right multiplication by $P$ followed by $\phi_m$. It is represented on $R_m^d$ by a skew matrix, via the identity coefficient of $x A y^*$. Any lift $A$ of that matrix satisfies
$$
                        \nu(A-P\Theta_t P^*)\ge s-w,                       \tag{1}
$$
where $\nu$ is the minimum entry degree for the weighted valuation below.
2. The empirical distributions of $\Theta_t$ for primes of $\mathcal T$ up to a growing bound converge weakly to a probability invariant under translation by
$$
                              C Z C^* ,                                    \tag{2}
$$
where $Z$ runs through the skew matrices of size $k$ over $B$, viewed in $N$-coordinates over $R$. The fixed rectangular $C$ over $R$ has $k$ rows independent over $D_R$.

The first assertion concerns genuine simultaneous splitting. No invariant extension of the finite-level scalar pairing to nonsplitting characters is assumed.

## 1. The weighted filtration

Use weighted degrees $1,w,w$ on the three ordered generators minus one from §1 of the original projective module, with the Cartan generator first. The associated graded of $R$ is polynomial in the three symbols with these weights. To check commutation, a commutator of the axis and a plane generator lies at level $h+1$, and a commutator of the plane generators at level $2h$. Elements of $P_b$ for $b\ge h$ have ordered expressions with the axis exponent divisible by $p^{b-1}$ and the plane exponents by $p^{b-h}$, by successive generation of the grades. Thus the two commutators minus one start at weights at least $p^h$ and $p^{2h-1}$, strictly above $w+1$ and $2w$ respectively. Equivalently use the filtration spanned by all words of weight at least a given bound. These inequalities give a commutative graded quotient, with the same truncations and dimension count as for the ordinary filtration at every finite level. Accordingly the ordered monomials give the filtration, and passing to the inverse limit proves the claim.

At level $m$ the truncating powers are $s,s/w,s/w$. Thus the kernel of $R\to R_m$ has degrees at least $s$, and contains all degrees at least $3s$. The valuation extends to $D_R$ by fractions, with commutative symbols. The involution preserves it and acts by the sign of the degree on symbols since all weights are odd. These degrees give the usual topology on $R$. The action of $N$ preserves the filtration. For $h>1$ it preserves the Cartan, the subgroup $P_h$, and acts on the weighted symbols by the axis character and the plane representation. Indeed $P_h/P_{h+1}$ is the direct sum of the axis and plane and the two chosen plane digits have no axis component. The element of weight $w$ from the axis in this grade is the $w$-th power of its degree-one symbol. For $h=1$ we have just the adjoint action.

In (2) of the original projective module modify the last map by the fixed multiplier killing $Z_m$ in §3 of the simultaneous splitting calculation. Take the composite on the $k$ rows used for $\phi_m$. It comes from a fixed rectangular matrix $C$ with independent rows over $D_R$. Indeed before modification its submatrix on the identity columns is a nonzero common scalar times the identity by §4 of the original projective module. The final multiplier is invertible over the division ring in $N$-coordinates.

## 2. Compatible cocycles and primitives

Write $G=G_{K_1}$, and $\bar g$ for the image of $g\in G$ in $U$ or its finite quotients. Use $R_m$ with Galois action $v\mapsto v\bar g^{-1}$, commuting with the left regular action. Under Shapiro, evaluation at the identity on $G_{K_m}$ identifies its first cohomology with scalar characters over $K_m$. Left multiplication corresponds to the usual conjugation action on the characters. Explicitly, for the cocycle $A$ below, $d\in G$ and $x\in G_{K_m}$ one has $A(d^{-1}xd)=A(x)\bar d$ modulo level $m$, so the coefficient at $\bar d^{-1}$ is the transported character evaluated at $x$. The projections of these modules correspond to corestriction, as is seen by summing the return values on coset orbits. Thus we may take a column of continuous compatible cocycles
$$
                            A\in Z^1(G,R)^k
$$
representing the generators of $\phi_m$. Inductively any discrepancy of representatives is a coboundary, adjustable by lifting its zero-cochain.

For two rows of this column use the invariant contraction $(v,z)\mapsto vz^*$, with values in the group ring given trivial Galois action. Take a matrix of continuous global cochains $H$ on $G$ such that
$$
                      dH(g,g')=A(g)\bar g A(g')^* .                         \tag{3}
$$
At every finite level the cup is locally zero in cohomology. At $p$ this follows by local duality and absence of $\mu_p$ over $K_1$. Elsewhere the classes in the regular representation are unramified, even at primes where the representation itself is ramified. Indeed restriction to inertia is zero by the local Shapiro decomposition on inertia and unramifiedness of the scalar characters upstairs. We may therefore change locally to inflated cocycles on the unramified quotient with values in inertia invariants. Their contracted cup is inflated and has a primitive there. The global vanishing follows entrywise and coefficientwise by restriction to $K_1(\mu_p)$ and the Brauer injection as in §1 of the simultaneous splitting calculation. We may choose compatible $H$ since scalar characters with coefficients in a trivial module lift through every surjection of finite vector spaces by a linear section.

At each $v\nmid p,\infty$ use an unramified local primitive $H_v^0$ of (3) in the following sense. After changing each cocycle to an unramified one take an inflated primitive and undo the coboundary changes. Concretely for a bilinear contraction use the rules $a\mapsto a+dv$, $h\mapsto h+v\cup b$ and $b\mapsto b+dz$, $h\mapsto h-a\cup z$ successively when $dh=a\cup b$. Any ambiguity of the resulting primitive is an unramified scalar character. Indeed two choices making a cocycle unramified differ by an inertia-invariant zero-cochain, and the rules commute up to a scalar coboundary by the product rule. At places where both action and cocycles are unramified we require the inflated primitive to have value zero on arithmetic Frobenius. This is possible and unique by adding an unramified character. In particular we use this convention at all receivers, which split in $K_1$.

Put $\theta=\Lambda_p([t]/q_p(t)-[u]/q_p(u))$, with normalization $\epsilon$ as in (3) of the simultaneous splitting calculation. Form
$$
             L_t=\epsilon\sum_{v\nmid p,\infty}
                       \operatorname{inv}_v(\theta_v\cup(H_v-H_v^0))
                              \in M_k(R).                                  \tag{4}
$$
The sum is coefficientwise, finite at every level. It is compatible since the receiver convention commutes with projection, and elsewhere unramified ambiguities pair trivially with $\theta_v$. At receiver places for this intermediate expression fix embeddings using one rational Frobenius representative for each prime and a fixed lift of each element of $N$.

## 3. The rational correction

For a place $v$ over $t$ or $u$, let $\sigma_v$ represent its arithmetic Frobenius. Define
$$
 T_v=\bar\sigma_v^{-1}-1,\qquad b_v=A(\sigma_v),\qquad
 \lambda_v=\epsilon\,\operatorname{inv}_v(\theta_v\cup\chi_v)
$$
with $\chi_v$ the unramified scalar character taking value one there. The scalars $\lambda_v$ are nonzero, constant over each rational prime and opposite between the two by local reciprocity. The first principal digit gives $1\le\nu(T_v)\le w$. Indeed for $h>1$ the nonzero first digit is on the axis, and for $h=1$ all generators have weight one. Write
$$
                   \Theta_t=\operatorname{skew}
                   \left(L_t-\sum_{v\mid tu}\lambda_v b_v T_v^{-1} b_v^*\right),
                \qquad \operatorname{skew}(J)=(J-J^*)/2 .                 \tag{5}
$$
The possible data in this formula lie in fixed compact sets, with inversion continuous on the indicated denominator set. Thus the matrices also lie in a fixed compact set.

For a matrix $P$ as in (1), the cocycles $P A$ are locally coboundaries at these places modulo level $m$ by Shapiro, since their scalar classes split. Thus there are columns $V_v$ over $R$ with
$$
                           P b_v=V_v T_v\quad\text{in } R_m .
$$
Use $V_v\cup P A$ with the contraction of §2 as local primitive there. Its value at Frobenius is $V_v b_v^*P^*$. The matrix for the required pairing at level $m$ is the skew part of the reduction of
$$
                      P L_t P^*-\sum_{v\mid tu}\lambda_v V_v b_v^* P^* .    \tag{6}
$$

Here are the cochain details for this last identification. For any two coefficient rows $x,y$ the identity coefficient of the contraction of $xP A,yP A$ is the permutation dot product. For this contraction the primitive formula over $K_1$ with the special local choices is the transfer of the scalar formula over $K_m$. To see this, for a cocycle $a$ in the permutation representation use the extension of that representation by a scalar line with action
$$
                      g(c,z)=(c+(a(g),gz),gz).
$$
A primitive $dh=a\cup b$ gives the lift $(-h,b)$. Start instead with the scalar extension of §1 of the simultaneous splitting calculation over $K_m$ for the character corresponding to $a$. Induce to $K_1$ and push out its kernel by summation on the permutation module. The resulting extension is exactly the displayed one up to equivalence. Indeed the off-diagonal term before summing acts separately on each transported coordinate by the character of the return element, giving after summation the dot product with its Shapiro cocycle. Replacing that cocycle by the representative $a$ is a change of splitting. The induced global lift projects to a lift of $b$ up to coboundary, adjustable by lifting a zero-cochain.

Over each local group the construction is a sum over the places upstairs by coset decomposition. The prescribed lift at a receiver is the zero class, since there $a=dv$ and $b$ is a coboundary, and $z\mapsto (-(v,z),z)$ splits the extension. The ambiguity from invariant $z$ in the scalar difference is zero since $a$ is a coboundary there. Elsewhere away from $p$ the local lifts are unramified classes and stay so under induction by Shapiro on inertia. The ambiguity in their scalar difference is unramified, by the same inertia restriction and vanishing of the class of $a$ on inertia. Thus the scalar differences are summed by local corestriction up to terms pairing trivially with $\theta_v$. Changing global lifts contributes zero by reciprocity as $\theta$ is locally zero over $p$. The projection formula for $\theta$ and Brauer invariants gives the asserted equality for $x,y$. This verifies (6) by the nondegenerate regular permutation pairing.

Finally $\nu(P b_v T_v^{-1}-V_v)\ge s-w$ since $P b_v-V_v T_v$ dies at level $m$. This gives (1) after skew projection. It also shows that $\Theta_t$ is independent of the auxiliary embeddings. Indeed there is a nonzero $c\in R$ with $c b_v\in R T_v$ entrywise for all these finitely many places, by common left multiples. The rows $P=c I_k$ therefore give split classes at every level. Applying (1) for two choices of embeddings to these same rows gives equality after multiplication by $c,c^*$, hence equality over $D_R$.

## 4. Distribution under Frobenius variation

Average the joint data $(L_t,(b_v,\bar\sigma_v)_{v\mid t})$ over primes up to a bound and over conjugates of their chosen rational Frobenius, keeping the choices at $u$ fixed. At every fixed finite level $i\ge\max(h,2)$ these data are determined, up to finitely many excluded primes, by the rational Frobenius element on a finite Galois extension. Include the data of $A,H$ modulo level $i$ by normal cores, the fields for the initial conditions and the extra cyclotomic congruences of §2 of the simultaneous splitting calculation at the finitely many ramified primes and at $u$. Fixing the latter data fixes the contributions away from $t$ in (4), including at $u$. At the varying prime only the values of $H$ on the conjugate Frobenius elements enter, since the chosen local primitive has value zero and these data are unramified at the varying prime. Chebotarev with uniform conjugates gives the finite distributions, hence weak convergence on the compact product by approximation by finite-coordinate functions.

We verify that at this height the distribution is invariant, holding $(b_v,\bar\sigma_v)_{v\mid t}$ fixed, under adding $C_i Z_i C_i^*$ to $L_t$ for any skew matrix $Z_i$ over $B_i$. As in §2 of the simultaneous splitting calculation, translate the rational Frobenius by a product of commutators on the subgroup fixing $K_i$ and the comparison field. The extra cyclotomic data are unchanged. The $A$ values of all these commutators and their conjugates are zero at this level. In (3) the commutator $[\alpha,\beta]$ changes the $H$ value by
$$
                       -A(\alpha) A(\beta)^*+A(\beta) A(\alpha)^*
$$
at the identity place, with transported arguments at the other places. Multiply by the common nonzero $\lambda_v$ and sum over the $N$-places.

Explicitly, on two arbitrary rows $x,y$ the identity coefficient of the increment at one place is the corresponding antisymmetrized sum of products of the coordinates of $xA(\alpha)$ and $yA(\beta)$. Each coordinate is evaluation of the scalar character $\phi_i(x)$ or $\phi_i(y)$ on the matching conjugate by $\Gamma_i$, by the cocycle law on $G_{K_i}$. Together with the $N$-places this gives the entire $\Delta_i$ trace. On the subgroup used for $\alpha,\beta$ the character evaluations realize all linear functionals on $X_i^0/Z_i^{\rm ker}$, where $Z_i^{\rm ker}$ denotes the bounded restriction kernel of §2 there. Thus these increments realize all traces of alternating forms on that quotient pulled back by $\phi_i$. No splitting is needed here since these are the increments of the intermediate cochain matrix (4).

The modified right arrow in §1 kills $Z_i^{\rm ker}$, and every invariant alternating form on its regular target is a trace by §2 of [the density calculation](R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md). Its pullbacks include all $C_i Z_i C_i^*$. Products of commutators add increments, giving the claimed invariance by counting finite group elements. This holds simultaneously at lower levels by projection. Passing to the compact limit preserves invariance under the fixed translations (2). Formula (5) is continuous on the data and the correction is unchanged by these translations. Since the resulting $\Theta_t$ is independent of the embeddings, this proves the theorem for the primes themselves.
