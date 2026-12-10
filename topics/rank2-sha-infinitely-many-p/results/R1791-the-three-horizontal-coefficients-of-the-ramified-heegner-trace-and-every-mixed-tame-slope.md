# R1791 — The three horizontal coefficients of the ramified Heegner trace and every mixed tame slope

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md)。以下保留全部证明正文。

# The three horizontal coefficients of the ramified Heegner trace and every mixed tame slope

Use the fixed curve $E:y^2=x^3+225$, $N=24300$ and one rational modular parametrization $\phi:X_0(N)\to E$ normalized at infinity. Let $p$ be sufficiently large with $p\equiv2\bmod3$. Let $F$ be imaginary quadratic of fundamental discriminant $-pb$ with $p\nmid b$, in which $2,3,5$ split. Mark by a fixed choice of ideal of norm $N$ with cyclic quotient. In particular $b=1$ is permitted for $p\equiv71\bmod120$. Write $F[c]$ for the ring class field, $\Gamma_c=\operatorname{Pic}(\mathcal O_c)$ and use compatible CM points $x[c]$ of conductor $c$ with $Y[c]=\phi(x[c])$.

First suppose $p\nmid h_F$, which holds for $b<p/(\log p)^3$ at sufficiently large $p$. One may take **no tame conductor** in the formula below. More generally let $m$ be a squarefree product of good primes $q$ split in $F$ with $p\mid q-1$ and $p\nmid a_q(E)-2$, prime to $pN$, allowing $m=1$. There is an exact sequence
$$
             0\longrightarrow C\longrightarrow\Gamma_{pm}
                          \longrightarrow\Gamma_m\longrightarrow0,
                            \qquad |C|=p .
$$
Here $C$ is wild inertia at $p$. Choose a generator $\sigma$ and a character $\chi_0:\Gamma_{pm}\to k=\mathbf F_p$ with $\chi_0(\sigma)=1$. In the prime-to-$p$ class number case we can take the character from $\Gamma_p$. In general the results hold for **any** choice of $\chi_0$ as above, and we prove below that adding one tame prime always suffices for its existence.

For each $h\in\Gamma_m$ let $\widetilde h$ be its unique lift in $\ker\chi_0$. Write
$$
                        y_h=\widetilde h\, x[pm],\qquad
                        \bar y_h=\operatorname{red}_p y_h .
$$
All reductions use a single fixed place in an algebraic closure. The points $\bar y_h$ are the reductions of the horizontal $p$-neighbors of the preceding conductor-$m$ orbit. They are supersingular. Use the projective coordinates $Z_h$ on their old-level deformation disks specified below, transporting one frame from $\bar y_1$ by the prime-to-$p$ isogenies for $\widetilde h$. In characteristic $p$ define $H_{j,h}$ by
$$
           \phi^*\omega_E=(H_{1,h}+2H_{2,h}Z_h+3H_{3,h}Z_h^2)
                                      \,dZ_h\bmod Z_h^3\,dZ_h,        \tag{1}
$$
where $\omega_E$ is the invariant differential normalized to have leading coefficient one at $t=-x/y$. We distinguish labels even if two special points coincide.

For **every** $s\in\operatorname{Hom}(\Gamma_m,k)$ take the field $D_s/F$ of $\chi_0+s$, and put $P_s=\operatorname{Tr}_{F[pm]/D_s}Y[pm]$. There is a single uniformizer coordinate $Z$ and a scalar $c\ne0$ in $\bar k$, independent of $s$, such that
$$
 \begin{split}
 t([p+1]P_s)\equiv\sum_{h\in\Gamma_m}\big\{
       & H_{1,h} Z+(H_{2,h}-c\,s(h)H_{1,h})Z^2 \\
       & +(H_{3,h}-2c\,s(h)H_{2,h}+c^2 s(h)^2H_{1,h})Z^3\big\}
                                                         \pmod{Z^4}. \tag{2}
 \end{split}
$$
The first two summed coefficients are always zero. Consequently
$$
 \boxed{\quad
   \dim_k\operatorname{Sel}_p(E/\mathbf Q)\ge3
       \ \Longrightarrow\
        \sum_h H_{3,h}=0,\qquad
        \sum_h s(h)H_{2,h}=0,\qquad
        \sum_h s(h)s'(h)H_{1,h}=0
       \quad}                                                       \tag{3}
$$
for every $s,s'\in\operatorname{Hom}(\Gamma_m,k)$. In particular with $m=1$ and $p\nmid h_F$, **one nonzero sum of the third coefficients over the Hilbert classes proves $\Sha(E/\mathbf Q)[p^\infty]=0$**. The only map needed for those coefficients is the fixed old map in (1).

When $p\nmid h_F$, write $h$ by its Hilbert class index $i$ and its local split coordinates $u_q$ with cyclic label modulo $q-1$, using the same coordinate sections as the characters. Then $s(h)$ ranges through all linear combinations of the $u_q$ modulo $p$. In particular a single $q$ gives the tests $\sum_{i,u}uH_{2,i,u}$ and $\sum_{i,u}u^2 H_{1,i,u}$. Two primes give the mixed test with weight $u_q u_r$ on the first coefficients. The choice of index origins at each Hilbert class is governed by the characters. One can take representatives of the Hilbert classes killed by all the chosen tame characters since the tame inertia product maps onto their target. We do not establish nonvanishing on an infinite sequence.

## Wild descent with the tame coordinates present

The argument of [the cubic local test](../notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md) applies to each $D_s$. We spell out the changes. The conductor subgroup at the wild prime is unchanged by the tame support, by the ring class exact sequence. Since its image has order $p$, the degree-$p$ local extension is totally ramified with break one. The prime above $p$ in $F$ still splits in every inert auxiliary degree-$p$ field by the order-two bound on its ideal class. The new tame ramification of $D_s$ is at acyclic primes where $H^1(F_v,E[p])=0$ by the assumptions on $a_q$. At an auxiliary inert prime the ideal is principal generated by a rational integer, so the prime still splits over $F$ in $D_s$.

Write $n$ for the product of the inert auxiliary primes and $D_n$ for their product field as in the cubic test. Use the actual traces to $D_s D_n$ of the conductor-$pmn$ points and the traces $R_n$ of conductor $n$ to $D_n$. The norm down to $D_n$ is
$$
              -\prod_{q\mid m}(a_q-\Phi_q-\Phi_q^{-1}) R_n,
$$
where $\Phi_q$ is an Artin element in $\operatorname{Gal}(D_n/F)$ at a prime above $q$. Indeed the one horizontal $p$-neighbor contributes the minus sign and its Artin element restricts trivially on $D_n$. Each split prime has two horizontal neighbors. These are full traces, so the formula includes tame coordinates omitted by a particular slope. Applying the auxiliary derivative product still gives zero modulo $p$ whenever the first row of the triangular argument vanishes, because the displayed operators commute with the derivatives. This is exactly what the first descent needs, and the second descent uses the same vanishing together with the vanished first wild derivative. The inert specialization comparison retains the factor $(v+1)/p$ since its separate inertia still surjects to the new auxiliary quotient. Thus the argument with the positive test class vanishing at up to two inert places is unchanged, including for arbitrary class number by the last section of the cubic test. For every $s$, $P_s$ has zero trace in the completion. Its local order after clearing the residue is always at least three, and at least five under the hypothesis in (3).

## Valuation one before the class sum

Work over the completed maximal unramified base and normalize $v_p(p)=1$ here. The old conductor-$m$ points have local ramification index at most two, since the ring class field of this conductor is unramified over $F$ at $p$. The marked supersingular node of $X_0(Np)$ has local equation $u v=p$ by the Deligne–Rapoport model, VI §6, with the two degeneracy maps on the branches given by identity and Frobenius in opposite orders. See also [Ribet, §§2–3](https://math.berkeley.edu/~ribet/Articles/invent_100.pdf). The level $N$ excludes elliptic stabilizers, so no extra thickness occurs here. The CM reduction is supersingular since $p$ ramifies in the CM field. All adjacent $p$-isogenies reduce to the same node over the fixed source because the special supersingular curve has just one subgroup of order $p$.

In parameters on the two smooth old disks vanishing at the corresponding residual points, the source map has the shape
$$
           u U(u)+v^p V(v^p)+p W(u,v)                               \tag{4}
$$
with $U,V$ units and integral series. The target has the same shape with $u,v$ interchanged and possibly different units. This follows by lifting the two branch series and using $uv=p$. On the horizontal CM isogeny both node parameters have strictly positive valuation and lie in ramification index at most two, since the horizontal subgroup is defined by the ramified CM ideal at the preceding conductor. Thus both have valuation $1/2$ and so does the source parameter by (4).

For that same source this is the unique solution with $v_p(u)\le1/2$. Indeed (4) forces $v_p(u)=1/2$ in this range, and if $u,u'$ are two such solutions, then $v=p/u$ and $v'=p/u'$ satisfy $v_p(v-v')=v_p(u-u')$. In the difference of (4) the term $uU(u)$ has difference of valuation exactly $v_p(u-u')$, while the other two terms have strictly higher difference valuation. Thus no distinct pair exists. For every downward line $v_p(u)>1/2$, so (4) forces $v_p(v)=1/(2p)$. The target parameter then has valuation $1/(2p)$. In particular every $y_h$ has a parameter of integral order one in the common wild completion.

## One transported projective coordinate

Extend the unramified residue field to $\bar k$. The completion of $F[pm]$ here has ramification index $2p$ and inertia the same dihedral group as on any $D_s$, since the kernel of restriction to the preceding conductor has order $p$ and is the entire inertia over $F$. Thus reduction modulo the fourth power of the maximal ideal takes place in characteristic $p$. It contains the constant subfield $\bar k$, fixed by inertia.

At $\bar y_1$ choose a basis of the de Rham space of the marked elliptic curve with first vector spanning the Hodge line. Extend it horizontally by the Gauss–Manin connection over the disk through order three. This requires only division by $1,2,3$. In the resulting basis write the Hodge line as the span of $e_1+Z_1 e_2$. This is a parameter by Kodaira–Spencer. The projective construction is insensitive to the scalar automorphisms of the elliptic curve, and may equivalently be made on an étale fine-level chart. Use the corresponding basis at $\bar y_h$ by transport along an isogeny representing $\widetilde h$, using ideals prime to $pmN$. Such isogenies induce étale disk correspondences at $p$ and their de Rham maps preserve the connection and the Hodge filtration. Consequently the corresponding projective coordinate satisfies
$$
                              Z_h(y_h)=Z_1(y_1)=:Z\bmod Z^4 .         \tag{5}
$$
Here the notation on the right means the image of the characteristic-$p$ coordinate under the actual specialization into the length-four local ring. Its order is one by the node calculation. Even if several compatible isogenies are available, (5) determines the coordinate through degree three, since evaluation at a uniformizer identifies the two truncated parameter rings. In particular the coefficients in (1) can be taken using transported residual isogenies.

To compute the rotation in this parameter choose first a uniformizer $\varpi$ on which a reflection acts by negation, by taking the odd part of any uniformizer. The lower break one gives
$$
                      \sigma\varpi=\varpi+a\varpi^2+d\varpi^3
                                                   \pmod{\varpi^4},
                          \qquad a\ne0 .
$$
In the inertia group reflection conjugates $\sigma$ to its inverse, so comparison with the inverse series gives $d=2a^2-d$, hence $d=a^2$. A change to any parameter $Z=A\varpi+B\varpi^2+C'\varpi^3$ with $A\ne0$ gives
$$
                        \sigma^j Z= Z+jcZ^2+j^2c^2Z^3
                                              \pmod{Z^4},\qquad c=a/A . \tag{6}
$$
Thus for one line written in an arbitrary fixed coordinate with coefficients $A,B,C'$ the other lines really can change the second and third coefficients. The changes are $B\mapsto B+jaA$ and $C'\mapsto C'+2jaB+j^2a^2 A$. In particular $C'-B^2/A$ is invariant. Treating the individual second or third coefficient as line-independent would lose precisely the mixed terms in (2).

## Substitution and the cubic sum

The kernel of $\chi_0+s$ consists of the elements $\sigma^{-s(h)}\widetilde h$ for $h\in\Gamma_m$. Thus the individual parameters for $P_s$ are given by (6) with $j=-s(h)$, in the frames (5). Subtract each summand's value at its residual point in the constant subfield of the length-four ring. The sum of these residual values belongs to $E(\mathbf F_p)$ since the local field of $P_s$ is totally ramified over $\mathbf Q_p$. Multiplication by $p+1$ kills this constant sum and acts as the identity on the formal increments to this order. The integral of (1) gives the logarithm of each formal increment through degree three. This truncated logarithm is additive and has leading coefficient one, so substitution gives (2) for the logarithm. The sum starts at order at least three by the wild trace calculation, so replacing its logarithm by $t$ has no effect through degree three.

The first two summed coefficients of (2) consequently vanish at every slope. Under the hypothesis of (3), its cubic coefficient vanishes at every slope as well. Taking $s=0$, then subtracting and adding the values at $s$ and $-s$, gives the constant, linear and square assertions. Polarization gives the displayed product assertion for $s,s'$. Changing the initial downward point translates the full trace by a rotation, which does not change its order-three coefficient since the lower terms vanish.

## Nonfundamental preceding orders

For an arbitrary integer $r\ge1$ prime to $pmN$, use the preceding conductor $mr$ and replace the point of conductor $pm$ by the one of conductor $pmr$. Use the same fields $D_s$, pulling $\chi_0$ back from $\Gamma_{pm}$ and $s$ from $\Gamma_m$. Then (1), (2) and (3) hold with the sums over $\Gamma_{mr}$ and these pulled-back weights. In particular for $m=1$ this covers every preceding discriminant $-pbr^2$ with $(r,pN)=1$ whenever the original wild character exists. There are no restrictions on splitting, Hecke eigenvalues or multiplicities of the prime divisors of $r$.

Indeed the full trace of $Y[pmr]$ to $D_s$ belongs to the $\mathbf Z_p[\operatorname{Gal}(D_s/F)]$-span of $P_s$ in the completion. For the first occurrence of a prime $t\mid r$ the Hecke relation for the downward trace gives $a_t$ times the old point minus the horizontal neighbors, each an Artin translate. For a further occurrence the trace gives $a_t$ times the old point minus the unique upward neighbor. That neighbor still has conductor divisible by $pm$, so its trace to $D_s$ from the previous level is the trace from its own field multiplied by the intervening degree, up to translation. Induction gives the stated containment. It preserves both the zero trace and the inclusion in $z^2 L$ under the hypothesis of (3). Conjugation of the actual new trace still gives the negative of a translate in the completion. This proves the same local order bounds. The wild kernel still has order $p$, the preceding order is maximal at $p$, and its ring class field is unramified over $F$ there. The node calculation, frame transport and substitution therefore apply with the enlarged index set.

## One extra prime removes the class group obstruction

For completeness, suppose the wild conductor subgroup does not split off at $m=1$. Choose ideals $\mathfrak a_i$ prime to $pN$ representing a basis of $\operatorname{Cl}(F)[p]$, with $\mathfrak a_i^p=(\alpha_i)$. The obstruction to extending a functional on the local conductor groups to $\Gamma_{pq}$ is its evaluation on the simultaneous local residues of the $\alpha_i$, as in the connecting-map calculation at the end of the cubic test. Fix the desired nonzero wild functional.

The ratios $\beta_i=\alpha_i/\bar\alpha_i$ are independent in $F^\times/F^{\times p}$. Indeed a $p$-th power relation implies by taking ideals that the corresponding product of $\mathfrak a_i/\bar{\mathfrak a}_i$ is principal. These ideal classes are the squares of the basis classes, so all coefficients vanish modulo $p$. The ratios stay independent over $F(E[p])$ by the prime-to-$p$ degree of this extension. Choose a good prime $q$ split in $F$, acting by $-1$ on $E[p]$. This action over $F$ exists by the Cartan squares since $p$ is inert in $K$, and it fixes $\mu_p$. A lift of this Frobenius can have arbitrary power-residue values on the ratios by Kummer theory and Chebotarev. Thus we can choose the normalized tame character at $q$ so that its evaluations on the $\alpha_i$ cancel the prescribed wild values. Here the split local quotient uses the ratio of the two components, giving precisely the power residues of $\beta_i$. Then the combined character extends to $\Gamma_{pq}$. This prime satisfies $p\mid q-1$ and $a_q(E)-2\equiv-4\bmod p$, as required. This proves existence of the mixed directions without a class number hypothesis.