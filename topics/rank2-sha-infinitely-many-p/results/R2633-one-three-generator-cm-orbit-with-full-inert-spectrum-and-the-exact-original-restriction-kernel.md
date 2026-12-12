# R2633 — One three-generator CM orbit with full inert spectrum and the exact original restriction kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-three-generator-cm-orbit-with-full-inert-spectrum-and-the-exact-original-restriction-kernel.md)。以下保留全部证明正文。

# One three-generator CM orbit with full inert spectrum and the exact original restriction kernel

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p$ large, $n=p^m$ and
$$
 s=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)=2k+2,\qquad
                          1\le k<p .
$$
The upper bound includes all sufficiently large split primes and a relative density-one set of inert primes by [the dimension bounds](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md). The case $k=0$ already has trivial original primary.

**Theorem.** There is a tame ring class extension $U/K$ of group $C_n^3$, with one inert conductor prime $q$ whose inertia is the first direct factor $I$. Write $D=U^{\langle c\rangle}$ for the degree-$n^3$ reflection field, $U_0=U^I$ and $D_0=U_0^{\langle c\rangle}$. Then
$$
 \begin{aligned}
 \ker\big(H^1(\mathbf Q,A)\longrightarrow H^1(D,A)\big)
                        &=\Sha(A/\mathbf Q)[n],\\
 \operatorname{rank} A(D)&=2+n^2(n-1),\qquad
 \operatorname{rank} A(D_0)=2.                                    \tag{1}
 \end{aligned}
$$
One actual marked trace on $A$ spans over the rational CM group algebra the entire new part, namely all characters nontrivial on $I$, once each in a CM slot. At such a character of total order $p^j$ its content in the specialized compact kernel is exactly $k$ in units of the uniformizer of $O[\zeta_{p^j}]$. At every nontrivial character trivial on $I$ the original usual compact complex is rationally acyclic.

The same assertions hold on the common truncations to $(C_{p^l})^3$ at every $1\le l\le m$. At the top level an elementary-divisor basis of the original primary killed by $n$ has individual cyclic projections of precisely its orders, with the exact kernels of [the cyclic comparison](../notes/2026-12-12-exact-rational-weil-chatelet-kernels-of-period-degree-and-simultaneous-classes-in-one-cm-orbit.md). The construction uses three generators independently of the number of original classes. It gives an entire character spectrum on the ramified side in one actual point orbit. The earlier [paired-axis construction](../notes/2026-12-12-optimal-capitulation-for-paired-mixed-elementary-divisors-by-frozen-tame-axes.md) at split study primes has a different rank profile.

## An odd space and an even space

Choose the inert $q\equiv-1\bmod120n$ detecting $Q=(-9,36)$ on $B:y^2=x^3+2025$ modulo $p$ and detecting $P=(-6,3)$ on $A$ modulo $p$. Such simultaneous primes exist by [the single trace prescription](../notes/2026-12-12-the-exact-minimum-and-the-law-of-the-first-nonzero-single-inert-trace-on-the-original-curve.md). One can also arrange splitting at the study and bad places in the angular extension over $K$ by taking complex conjugation on the radical field of generators of those places, as in the strict-hyperplane prescription there. This preserves the two row tests by the scalar argument. Let $S=\operatorname{Sel}_p(A/\mathbf Q)$ and $W$ its strict hyperplane at $q$, so $d=\dim W=2k+1$.

Take an elementary-divisor basis $\xi_i$ of $\Sha(A/\mathbf Q)[n]$ of respective orders $p^{m_i}$. Choose lifts $y_i$ to the usual finite Selmer groups at their own precisions. Subtract multiples of $P$ to kill the local value at $q$, possible to all precisions since $P$ generates the cyclic local quotient. The residual reductions $v_i$ are independent in $W$ since their usual images are $p^{m_i-1}\xi_i$. Complete to a basis of $W$. Use the rational invariant coordinates and alternating presentation of [the common projection theorem](../notes/2026-12-12-one-inert-conductor-with-split-variables-realizes-every-primitive-finite-selmer-vector-at-both-study-types.md). In these coordinates the $y_i$ are primitive kernel vectors at the origin at their own precisions. Choose lifts of them in the free source as the first basis vectors.

Append sufficiently many simultaneous regular split coordinates to span all alternating tangents on $S$. They can be chosen split at the study and old places over $K$ at precision $n$: in the tangent construction require the $n$-th roots of the corresponding generators, on which the prescribed linear scalar has trivial cyclotomic action, as in the common projection theorem. On $W$ the split tangents of the transverse matrix are their restrictions up to a common nonzero scalar, which can be normalized away. Indeed the two structures at $q$ are unramified and transverse, and classes in $W$ are strict for both. The split angular deformation is locally trivial at $q$ since the rational uniformizer has trivial angular image. Use identical local lifts of strict classes there with zero local cohomology value. In the paired connecting map the place contributes zero for either condition. All other terms are identical, by the compact pairing calculation of [integral alternation](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md). The rational invariant linear coordinate differs from the angular generator difference by the same CM unit on each letter. This proves the assertion in the fixed residual bases with their dual row identifications.

We project each split generator to a product of powers of the three generators, keeping the generator at $q$ as the first one. Write $r=(r_0,r_1,r_2)$ for a character direction. The transverse linear matrix on $W$ is the fixed first-letter term times $r_0$ plus the restriction of freely variable split terms linear in $r$. The ordinary matrix on $S$ for $r_0=0$ has just the corresponding split terms, since in this case we work over $U_0$ with $q$ omitted. We first choose the projections residually.

## Three simultaneous alternating directions

Let $L=\mathbf F_{p^d}$ and choose $b$ of degree $d$. Identify $W$ with $L$, initially with an unspecified identification. For
$$
           a=r_0 b^2+r_1+r_2 b,\qquad
       B_a(x,y)=\operatorname{Tr}_{L/\mathbf F_p}
                           \big(a(xy^p-yx^p)\big),
$$
each nonzero residual direction has radical generated by
$$
                  w(a)=\prod_{j=0}^{k-1}a^{p^{2j+1}} .
$$
Indeed the radical equation is $ax=a^p x^{p^2}$, and $w(a)^{p+1}=\operatorname{Norm}(a)/a$. The nonzero solutions are one rational line since $d$ is odd.

We need two span properties. The vectors $w(a)$ with $r_0=1$ span all of $L$. On the plane $r_0=0$ the $k+1$ coefficient vectors of the homogeneous binary polynomial $w(r_1+r_2 b)$ are independent. To prove both assertions, extend scalars to an algebraic closure and use the $d$ embeddings. In these coordinates the products are blocks of $k$ consecutive factors
$$
           r_0\beta^2+r_1+r_2\beta
$$
on the cycle of conjugates $\beta=b^{p^i}$ ordered by steps of two. To isolate any given block, take the monic quadratic with roots the two neighboring conjugates immediately outside the block. The other complementary run has length $k-1$, hence every other block hits a root. This proves polynomial independence of the $d$ components at $r_0=1$. Since each variable degree is at most $k<p$, the rational evaluations span too. For the binary assertion take $k+1$ consecutive starting positions. At the root of the linear factor at the last starting position all products except the first vanish. Then proceed with the next factor to the right to eliminate the second product, and so on. More explicitly, numbering the positions from zero, the factor at $k+j$ occurs in all remaining blocks starting at $j+1,\ldots,k$ but not the block starting at $j$, for $0\le j<k$. Thus these binary products are independent.

Select $d$ affine directions with independent radicals and identify $L$ with $W$ so these radicals give the chosen basis in order. Use the desired matrices $B_a$ on $W$ for all directions, subtracting the fixed first-letter contribution in the prescription of the split terms. Extend the two matrices at $r_0=0$ to $S$ by one border, with row $r_1 u+r_2 v$ on $W$. The binary span just proved gives arbitrary homogeneous forms of degree $k$ by applying a linear functional to $w(r_1+r_2 b)$. Thus
$$
                     (r_1u+r_2v)w(r_1+r_2b)
$$
may be any binary form of degree $k+1$. Choose one without a rational projective zero, for example the homogenization of an irreducible polynomial of degree $k+1$. Hence every nonzero direction on this plane is nonsingular on $S$. The split tangent span realizes all these prescriptions. The projection onto three factors is surjective already modulo $p$: the two split columns in the plane are independent by nonsingularity and the first coordinate has the additional inert generator.

## Correcting all prescribed columns together

Lift the affine directions to $r_i=(1,t_i,u_i)$ over $\mathbf Z_p$. We will adjust the three exponents on each split variable while preserving the entire residual prescription. For each $\xi_i$ evaluate the transverse linear coefficient at $r_i$ and take its column at $v_i$ in the chosen lifted bases, omitting the zero diagonal entry. The map from the split exponents to this list of columns is affine with a surjective linear part over $\mathbf Z_p$. To verify it reduce modulo $p$. There the three alternating coefficient matrices on $W$ are free. At a pair of distinct indices the single corresponding linear form in three variables has at most two prescribed values, at the directions indexed by those endpoints. They are independent constraints, since the directions are distinct projectively. Different pairs use distinct entries. This proves surjectivity and gives an integral linear right inverse.

Prescribe the columns to be $\gamma_i\in p\mathbf Z_p^{d-1}$ and choose exponent lifts depending affinely and integrally on the full list $\gamma$, fixed modulo $p$. Along each individual direction substitute the generator powers in the formal alternating lift, so that the inert generator maps to a generator. Take the coordinate of $y_i$ last on this axis. Its constant column is divisible by $p^{m_i}$. Subtract the corresponding multiples of the order-$p^{m_i}$ norm in this particular axis lift, with the transpose adjustment. This modifies neither the actual matrix at that order nor the linear term, since the symmetric norm lift is even. The lift on different axes need not be the same, only the chosen exponents must agree.

As in equation (3) of the common projection theorem the block is now
$$
            \begin{pmatrix}A_i+z C_i(z)& z b_i(z)\\
                       -z b_i(z)^t&0\end{pmatrix},
 \quad A_i\equiv0\bmod p,\quad b_i(0)=\gamma_i,\quad
                                 \det C_i(0)\in\mathbf Z_p^\times .
$$
The last unit follows from the prescribed radical. Here $C_i(0)$ can vary with the inputs, and $A_i$ is fixed. For each list solve
$$
           Z_i=-C_i^{-1}D_z b_i-C_i^{-1}A_i D_z Z_i,\qquad
                       D_z f=(f-f(0))/z .
$$
This integral iteration converges since $A_i$ is divisible by $p$. The simultaneous map $\gamma\mapsto(-A_i Z_i(0))_i$ is a strict contraction. Indeed agreement modulo $p^l$ of all inputs gives that agreement of all exponents, hence agreement to at least $l-\lfloor\log_p(j+1)\rfloor$ digits in coefficient $j$ of $b_i,C_i$ or $C_i^{-1}$. The fixed norm corrections are independent of the inputs. The summand of the constant solution with $h$ shifts accompanied by $A_i$ has $h$ such factors and uses coefficients only through $h+1$. Thus the estimate $h+\max(0,l-\lfloor\log_p(h+2)\rfloor)\ge l$ still applies, with a final gain of one digit from the outside $A_i$. At the fixed point the kernel vector $(zZ_i,1)^t$ has precisely the required augmentation at the required depth. This supplies the cyclic projections for all $\xi_i$ by the common projection theorem and the cyclic comparison, which needs only strictness of the chosen vector. At a lower common depth $l$ these projections give $p^{\max(m_i-l,0)}\xi_i$. They generate the entire subgroup killed by $p^l$.

## Spectrum and the upper bound for the restriction kernel

Let $U$ be the resulting quotient. At a character nontrivial on $I$ of total order $p^j$, write its three labels as powers of $\zeta_{p^j}$ with a primitive exponent row. The projection of the norm at $q$ is zero even when the inert label has smaller order. The quotient local model at $q$ is the transverse one: the generator difference there is regular in the character DVR and the ratio $(-q-1)/(\chi(\sigma_q)-1)$ is unchanged by projection. Every split auxiliary is regular. The full matrix divided by the common uniformizer has residue, up to scale, $B_a$ for the reduction of the exponent row. In particular this works when $r_0=0$ residually but the inert label is nonidentity. The corank is exactly one and the other $2k$ Smith lengths are all one. The projected actual vector is nonzero with content $k$ by the full product version of [the integral vector theorem](../notes/2026-12-12-the-actual-odd-single-inert-trace-is-a-unit-times-the-entire-pfaffian-vector.md) in the common projection proof. At a nontrivial character of $U_0$ use instead [the regular matrix](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md) for $S$. After division by the uniformizer its residue is the nonsingular bordered matrix. Hence this character contributes no compact rank. This proves the spectrum assertions. Quadratic descent using $\sqrt{-3}$ to exchange signs gives the ranks in (1).

It remains to exclude extra classes in the full restriction kernel. Over $K$, write $M_L=A(L)\otimes\mathbf Z_p$. The spectrum on $U_0$ gives $M_{U_0}=M_K$ integrally: there is no residual torsion over the $p$-extension and the action is trivial rationally, hence integrally, with invariants equal to $M_K$. Consequently $H^1(\operatorname{Gal}(U_0/K),M_{U_0})=0$. Inflation–restriction embeds the relative Weil–Châtelet kernel over $K$ into $H^1(I,M_U)$, killed by $n$. Here completion is legitimate since relative cohomology is killed by the group order and the point groups are finitely generated. Thus the rational kernel is killed by $n$, by restriction across the quadratic extension.

Every class in the rational kernel is locally trivial away from $q$. For a good unramified place the norm on local points is onto, by the finite-field norm and unramified formal group filtration (or equivalently use unramified cohomology and Lang's theorem). At the study and fixed bad places we may use the splitting over $K$ imposed above. At a ramified split auxiliary residual local cohomology is zero by regularity, so the local Weil–Châtelet group has no $p$-part. Quadratic restriction detects local $p$-primary classes. At $q$ the group $A(\mathbf Q_q)/n$ is generated by $P$, by good reduction and the two distinct residual Frobenius eigenvalues $1,-1$. Reciprocity of the local Tate pairings with the global point $P$ makes the class orthogonal to this generator. Perfect local duality gives local triviality there too. This proves the reverse inclusion of (1), and the proof works unchanged on every common truncation.

The degree-$n^3$ fields recover the entire truncated original group through a single orbit for each $m$. They do not bound its growth with $m$, which is needed to exclude a divisible part at infinitely many different primes.
