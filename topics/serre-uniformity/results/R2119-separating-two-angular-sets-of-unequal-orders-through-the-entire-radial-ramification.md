# Separating two angular sets of unequal orders through the entire radial ramification

**Theorem (proved).** Use the notation $R,N,D,L_i,\ell$ of [the truncated cyclotomic theorem](R2119-averaging-the-full-radial-character-in-a-truncated-cyclotomic-ring.md), in particular $N=\ell^{v_\ell(p-1)-1}$. Let $d\asymp p$ be prime to $\ell$. Use a bounded number of projectivities $g$ of the nonsplit quadratic plane, all outside the normalizer of its multiplication torus $T_0$. Make a list of edges for $x\in T_0$ with labels
$$
     z=c_g\kappa(x),\qquad y=c'_g\kappa(gx),\qquad
     r=\mathrm{Nm}(gx)/(\det(g)\mathrm{Nm}(x))\bmod\mu_\ell ,
$$
where $\kappa:T_0\to\mu_d(k)$ has bounded kernel, $c_g,c'_g\in\mu_d(k)$. One may invert all radial labels. Use arbitrary weights in $R$ independent of the angular and radial indices. Group by identical $(z,r,y)$, adding the weights, and suppose $\gg p$ entries remain nonzero modulo $t$. Write $E$ for the grouped left nodes $(z,r)$, $C$ for the matrix from $y$ to $E$, $D$ for the radial diagonal, and
$$
        M_s(U,V)=(z^u)_{u\in U,(z,r)\in E}\ D^s C\
                                     (y^{-v})_{y,v\in V}.
$$
The last matrix uses all $d$ label rows, padding absent ones by zero columns in $C$.

Let $W=\exp(c_0 L_2 L_3)$ with a sufficiently small absolute $c_0>0$. Take all $s\bmod p-1$ with $(s,p-1)\le W^{1/128}$. For each such $s$, suppose there is a finite set of systems with the following incidence data.

* At every angular position $u\bmod d$ with $(u,d)\le W^6$, at most $O(\log p)$ systems are incident. There is a finite group acting on the systems and surjecting onto $\Gamma=(\mathbf Z/d)^\times$, acting by multiplication on positions and preserving incidence. The incidence patterns are identical up to permutation for all $s$ of the same gcd with $p-1$.
* For any two subsets $U,V$ of these positions satisfying $u\not\equiv\pm v\bmod d_0$ across the sets, with a fixed divisor $d_0$ of $d$ of bounded index, one has
$$
    \operatorname{length}_R \operatorname{im} M_s(U,V)
                \le N(e_s+\#\{\text{systems incident on both sides}\}),
                                                                    \tag{1}
$$
where $e_s\ge0$.

Then the retained indices satisfy
$$
                        \sum_s e_s\gg p^2 W^{-1/4}.                  \tag{2}
$$
All bounded multiplicities and implied constants may be fixed independently of $p$. No estimate on the proportion of $p-1$ supported at $\ell$ is needed.

## 1. Geometric coincidences within a radial cluster

The angular coordinate occurs boundedly often among $E$ by the kernel bound, and the radial coordinate occurs boundedly often by the nonconstant quadratic ratio, including the identification modulo $\mu_\ell$. Each row and column of $C$ has bounded degree by bijectivity of every graph. The cluster construction of the truncated cyclotomic theorem uses a constant $A$ which we fix large enough for $r_{\rm in}\ge p W^{-1/5}$ there. Its choice is independent of any angular shift modulus. Each cluster allows ratios of radial arguments in a subgroup of size $O(L_1L_2L_3)$ in $\mathbf F_p^\times$, by its defining congruences.

Choose $q_0\mid d$ either a prime $>W^2$ or a divisor between $W^2$ and $W^4$. Indeed in the absence of such a prime multiply prime factors with repetition to reach the lower threshold. Put $D'=d/q_0$. In the same radial cluster a collision of $z^{D'}$ on graphs $g,g'$ requires an input $s_0x$ on the latter with $s_0$ in a specified coset of $\ker\kappa^{D'}$. There are $O(d/q_0)$ such choices. For each radial ratio $\gamma$ we have
$$
                     r_{g'}(s_0x)=\gamma r_g(x)
$$
before quotienting by $\mu_\ell$. Both sides have the same norm denominator up to scalars. Thus there are at most two directions unless the equation is an identity. Deleting every node in a nonidentity collision costs
$$
                    O(p L_1 L_2 L_3/q_0)=o(p W^{-1/2})              \tag{3}
$$
nodes. In an identity $g's_0g^{-1}$ is a norm similitude, hence a multiplication or a conjugate multiplication and $\gamma=\pm1$. There are at most two possible $s_0$ for any pair of graphs, since two in the same component would give a nontrivial intersection of $T_0$ and $g^{-1}T_0g$. Thus the multiplicity of $z^{D'}$ in each cluster is bounded by a fixed $b$. If $z$ itself agrees, then for $\ell=2$ both radial values are already identified, and for $\ell=3$ the allowed ratio subgroup has odd order, excluding $-1$. In either case the grouped nodes are identical. This proves both local angular hypotheses on the remaining nodes. At the end the rank-length loss from the deletion is at most $N$ times (3), by factorization through the deleted coordinates.

## 2. Retaining a thin right input

Continue with the truncated matrix. Its residue rank is $\gg p$: there are $\gg p$ nonzero rows and a column basis must cover all of them. Right multiplication by the full cyclic Fourier matrix preserves that rank. For uniform $v\bmod d$,
$$
           \mathbf E\log(v,d)\le\sum_{q\mid d}\frac{\log q}{q-1}
                          \ll L_2 ,
$$
where the sum is over primes, by splitting at $\log^2p$ and using the Chebyshev bound. Hence discarding $(v,d)>L_1^{C_1}$ for a sufficiently large fixed $C_1$ loses less than half the rank. By subadditivity one remaining order class $\Omega_{m_0}=m_0(\mathbf Z/(d/m_0))^\times$ has rank $\gg|\Omega_{m_0}|$.

The Carmichael bound of [the cyclic quotient proof, §1](R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md) gives $\lambda(d/m_0)\ge W^3$ for $c_0$ sufficiently small. Use a cyclic quotient of $(\mathbf Z/(d/m_0))^\times$ of order between $W$ and $W^2$ or prime order $>W^2$ as there. In this quotient choose a subset $Z$ of density at least $W^{-1/8}$ whose product with any subgroup of order $<W^{1/2}$ has density at most $W^{-1/32+o(1)}$. This is the digit construction of [the stacked proof, §2](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md) with parameter $1/16$, or an arbitrary set of density about $W^{-1/16}$ in the large prime case. Regard the quotient as a quotient of $\Gamma$ via reduction modulo $d/m_0$.

Take the preimage of a translate of $Z$ on $\Omega_{m_0}$ using the unit coordinate there. A uniform translate hits a fixed column basis in expectation in proportion to its density. Fix a translate achieving at least that many, and keep only those independent columns as $V$. They give an input $B$ which is free and split over $R$ by a unit minor. Its rank $r_{\rm in}=|V|$ is $\gg\varphi(d/m_0)W^{-1/8}\ge p W^{-1/5}$ for large $p$ (absorbing constants), by the elementary totient lower bound. Every lift of a position in $V$ to $\Gamma$ projects into the same translate.

## 3. The dense side at different orders

We need only left gcd classes $m_1$ which divide $g q_0$ for some $g\le L_1^{C_2}$ if $q_0\le W^4$, or divide $g$ alone if the chosen prime exceeds $W^4$. Here $C_2$ is fixed sufficiently large in terms of $b$. These indices are $\le W^6$, and their number is $W^{o(1)}$ by the divisor bound in the first case, and immediately in the second.

For each principal index choose one of the groups in the hypotheses. For a system $F$ write $H_F$ for the image in $\Gamma$ of its group stabilizer. The set of lifts $u'\in\Gamma$ for which $F$ is incident at $m_1u'$ is a union of $H_F$-cosets, at most $O(\log p)$ of them: applying inverses of lifts of different cosets to $F$ gives different systems incident at $m_1$. The same holds on the right. If a system occurs on both sides, translating its right lift to one gives a system through $m_0$. Its stabilizer image is unchanged since $\Gamma$ is abelian. Thus for fixed $m_1$ and principal index, all possible ratios of left to right lifts coming from systems with $|H_F|<W^{1/2}$ lie in $O(\log^2p)$ cosets of such subgroups. This argument does not require the action on systems to factor through $\Gamma$.

We also forbid lifted ratios $x$ with $m_1 x\equiv\pm m_0\bmod d_0$. There are $O(m_0)$ of them since solubility implies $(m_1,d_0)\mid m_0$ and $d/d_0$ is bounded. For each $m_1$ delete every left position with **any** lift in a forbidden coset times a lift of $V$, taking the union over all principal indices. By §2 and the count of gcd classes the total number of deleted positions is at most
$$
        d W^{1/128-1/32+o(1)}\le d W^{-1/64}.
$$
Indeed each lifted set has this proportion bound in $\Gamma$ after summation, and projecting to positions can only decrease its absolute size. Call the union of the retained left positions $U$. Every common system of (1) has $|H_F|\ge W^{1/2}$, thus accounts for at least $W^{1/2}$ incidences among the **lifted** right positions on the whole order class. There are $O(d\log p)$ such incidences in all. This bounds the common count by $O(d\log p/W^{1/2})$.

It remains to verify the start condition. Choose starts $u$ uniform in $\Gamma$. For each fixed $0\le j<b$,
$$
       \mathbf E\log(u+j,D')\le
           \sum_{q\mid d}\frac{q\log q}{(q-1)^2}\ll L_2
$$
by counting invertible residues modulo prime powers. At least half the starts satisfy $(u+j,D')\le L_1^{C_2}$ for all $j$. Consequently each $(u+j+a_iD',d)$ divides $(u+j,D')q_0$, as required in the first case. For a prime $q_0>W^4$ exclude additionally divisibility by $q_0$ at every shifted position; the proportion lost is $O_b(L\log(2L)/(q_0-1))=o(1)$. The other deletions cost at most $O_b(L\log(2L)d W^{-1/64})=o(\varphi(d))$ by translation, since $L\ll L_1 L_2 L_3$. This leaves $\gg d/L_2$ starts for any specified list.

## 4. Comparison

The truncated cyclotomic theorem gives average length $\gg N r_{\rm in}/L_2^3$, still true on restoring (3). On discarded radial exponents the trivial cost is $N r_{\rm in}$ per exponent. The gcd moment estimate of [the cyclic quotient proof, §2](R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md) at $W^{1/128}$ bounds their proportion by $\exp(-c' L_3 L_4)=o(L_2^{-3})$. The common count of §3 is $o(r_{\rm in}/L_2^3)$. Applying (1) to the remaining exponents and multiplying by $p-1$ proves (2).
