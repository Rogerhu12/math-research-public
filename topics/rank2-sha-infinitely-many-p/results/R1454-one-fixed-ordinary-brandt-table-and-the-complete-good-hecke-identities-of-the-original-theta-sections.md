# R1454 — 跨研究素数的同一Brandt表、完整Hecke恒等式与真旧轨非零质量

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md)。以下保留全部证明正文。

# One ordinary Brandt table at every study prime and the complete good Hecke identities of the original theta sections

Take $d=72,360$, or any fixed positive multiple of six in [the full unitary covariance](../notes/2026-12-08-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-the-three-original-logarithmic-periods.md). Use its algebraic equianharmonic model $E:y^2=x^3+1$, lattice $L=\Lambda^2$ and product line $\mathcal L$. Use the same trivialization at zero for all study primes. Write $V=H^0(E^2,\mathcal L)$, and take $\pi\equiv\bar\pi\equiv1\bmod 2d$ on the split study ray. As before $\alpha=\bar\pi$, $\rho=\pi/\bar\pi$ and $\pi$ is primary at 3. Let $E_0$ be a fixed finite Galois extension of $\mathbf Q$ containing $K$, the normal closure of its $2d$-ray class field and the normal closure of the field of the finite part of the CM character of $E$. Every sufficiently large rational prime splitting completely in $E_0$ then satisfies the ray condition.

## Removing the scalar across all study primes

Let $W_p(g)$ be the actual operator of the unitary covariance proof for $g\in U_2(\mathcal O_K[1/p])$, normalized on measures by $\alpha^{v_p(\det g)}$. For $g_\pi$ integral this is $\pi^{-m}P_g$, with $m=v_p(\det g)$ and (10) the sum on $J_g=(g^{-t}L+L)/L$. Compare all these operators in one complex realization of $V$. Their conjugation on the two primitive Heisenberg pairs depends only on $g\bmod 2d$: multiplying a lift of a $d$-torsion label by a deep power of $p$ congruent to one modulo $2d$ gives exactly the new label, including its half multiplier, as in (10). Consequently two operators with the same residue $h$ at possibly different primes differ by a scalar. Both have finite order by the exact composition law $W_p(g)W_p(g')=W_p(g'g)$ and the trivial action of the old congruence kernel, so that scalar is a root of unity.

Use the same algebraic section $D_*=s_*\boxtimes s_*$, where $s_*=(-y\sigma^3)^{d/3}$, and put all its reduced division values in a single algebraic closure, at one place over 3. For every $g$ as above,
$$
                      (W_p(g)D_*)(0)\in1+3\overline{\mathbf Z}_3 .
\tag{19}
$$
Indeed the center contributes one to $P_gD_*(0)$, the other reduced values are 3-integral as in (10), and the simultaneous $\mu_6$ preserves $J_g$, with six-element orbits on its nonzero points. The values of $D_*$ are constant on each orbit. None of these facts requires $g$ to be the identity modulo $2d$. The normalizing factor $\pi^{-m}$ is one modulo 3. Clearing a general $g$ by a central $\rho^j I$ changes neither its residue nor its operator. All values used in (19) are algebraic by the original coprime-power rigidification, in the same algebraic Weierstrass frame with $D_*(0)=1$. The scalar between two operators is their quotient of values in (19). A nontrivial root of unity with a nontrivial prime-to-3 part has a nontrivial reduction, and a primitive $3^a$-th root has $v_3(\zeta-1)=1/(2\cdot3^{a-1})<1$. Thus the scalar is one. This identifies the actual operators, including the action on every old translate.

## A fixed definite quaternionic table

Put $\mathcal D=K+jK$, $j^2=-1$, $jz=\bar z j$. The maximal order $\mathcal O=\mathcal O_K+j\mathcal O_K$ has reduced discriminant 3 and one right ideal class: the determinant of the trace pairing in the two Eisenstein coordinate bases has absolute value 9; the algebra is ramified at 3 and infinity. For the Euclidean division choose the nearest Eisenstein integer in each coordinate, with total squared error at most $2/3<1$. Its 12 units have norm one. Represent $x+jy$ by $C=\left(\begin{smallmatrix}x&-\bar y\\y&\bar x\end{smallmatrix}\right)$, of norm $x\bar x+y\bar y=\det C$. Write $H=(\mathcal O/2d\mathcal O)^\times$, and $H^1$ for the image therein of the product of norm-one maximal order groups at the primes dividing $2d$. Strong approximation for $\mathcal D^1$ away from $\{\infty,p\}$ makes $H^1$ the old image of $\mathcal O[1/p]^1$ for every split study prime. Prescribe the required open residues at the old primes and maximal integral groups at every other finite place away from $p$. The group is split at $p$, so this is the $S$-indefinite case of [Voight, Main Theorem 28.5.3](https://jvoight.github.io/quat-book.pdf). Only the norm-one image is needed.

For $h\in H^1$ write $W(h)=W_p(g)$ using any such representative. For $s\in V$ and $k\ge0$ even define
$$
 A_{s,k}(h)=\nabla^k(W(h)s)(0)
 \quad (h\in H^1),\qquad A_{s,k}(h)=0\quad(h\notin H^1),
\tag{20}
$$
where the gradient tensor uses the two fixed invariant vector fields. Evaluation in direction $z$ means pairing with $z^{\otimes k}$. For $\epsilon\in\mathcal O^\times$,
$$
 A_{s,k}(h\epsilon)=\operatorname{Sym}^k(\epsilon^{-1}) A_{s,k}(h).
\tag{21}
$$
In fact $W(h\epsilon)=W(\epsilon)W(h)$, and $W(\epsilon)$ is substitution by $\epsilon^{-t}$. This gives a definite algebraic modular form in the usual finite-table realization of weight $\operatorname{Sym}^k$ at principal level $2d$; the right quotient by the twelve units pays its multiplication convention. The full table is extended by zero, rather than treating the norm-one image as the full group.

## Recovering the true global CM systems and the unaveraged Hecke sums

For a good prime $p$ splitting completely in $E_0$, the $p+1$ neighbors of the standard lattice can be represented by the $C$ of norm $p$ in $\mathcal O$, modulo its twelve right units. Indeed $g=C/\bar\pi$ is unitary, has determinant $\rho$, and is integral of determinant valuation one at the physical place. Conversely choose an element carrying the standard lattice to any of its $p+1$ neighbors by unitary lattice transitivity from (11). Its determinant has the form $\epsilon\rho$, $\epsilon\in\mu_6$, since it is a norm-one $S$-unit with physical valuation one. Correct $\epsilon$ on the right by a diagonal unit; multiplication by $\bar\pi$ now gives an integral matrix at both primes over $p$, by unitary duality and the Smith invariants $(1,p)$. It gives a quaternion of norm $p$. Two such models of the same lattice differ on the right by an everywhere integral norm-one unit. Each $C$ reduces into $H^1$ at level $2d$: divide by $\bar\pi$ and then correct the determinant by $\operatorname{diag}(\rho^{-1},1)$, both without changing the old matrix. Thus every neighbor of $h\notin H^1$ also stays outside the support in (20).

In the standard arithmetic normalization put
$$
 T_p A(h)=\sum_{N C=p\,/\,\mathcal O^\times}\operatorname{Sym}^k(C) A(h C).
$$
The summands respect (21). For $h\in H^1$ represent it by $g\in\mathcal O[1/p]^1$. The actual moment of $\widetilde\mu_s$ on $g\mathbf Z_p^2$ equals $\operatorname{Sym}^k(g) A_{s,k}(h)$ times the common ordinary period to the power $k$, by the exact definition of $W_p$. On $gC\mathbf Z_p^2/\bar\pi$ it is instead $\alpha^{-1}\operatorname{Sym}^k(g C/\bar\pi)A_{s,k}(hC)$ times this period. The sum of these latter moments counts each vector outside $pg\mathbf Z_p^2$ once, with excess multiplicity $p$ on $pg\mathbf Z_p^2$. On the smaller lattice the central covariance contributes $\alpha^{-2}\rho^k$ to the first moment. Consequently, including $k=0$ and both marked input tables,
$$
       T_p A_{s,k}=(\pi^{k+1}+\bar\pi^{k+1})A_{s,k}.
\tag{22}
$$
The factors are $\alpha\bar\pi^k(1+p\alpha^{-2}\rho^k)$. The derivation preserves every individual lattice, and obtains (22) also on the unsupported cosets.

Decompose the fixed-level table into simultaneous good Hecke systems by the definite Jacquet--Langlands correspondence. Equivalently use the arithmetic algebraic modular forms on the maximal order at principal level $2d$, with their finite-dimensional unitary Hecke decomposition. The only possible one-dimensional norm characters would have $k=0$ and eigenvalues of absolute value $p+1$, excluded by (22) and $|\pi+\bar\pi|\le2\sqrt p<p+1$. At $k>0$ their infinity type is already excluded. Every occurring eigenpacket is therefore cuspidal of classical weight $k+2$. Its two-dimensional semisimple Galois representation and that of the CM form induced by $\psi^{k+1}$, $\psi$ the algebraic Hecke character of $E$, have identical traces at all large rational primes completely split in $E_0$. For any element of $G_{E_0}$ and any finite normal quotient over $\mathbf Q$ through which an approximation to the traces factors, the image conjugacy class consists of elements restricting trivially to $E_0$. Chebotarev then tests precisely at such rational primes. By continuity and Brauer--Nesbitt the restrictions to $G_{E_0}$ have the same semisimplification.

More explicitly the two constituents there are $\psi^{k+1}$ and $(\psi^c)^{k+1}$, distinct by their Hodge--Tate weights at a place over the chosen place of $K$. The restriction of an irreducible characteristic-zero representation to an open normal subgroup is semisimple: take an irreducible subrepresentation of the restriction and span all its finitely many conjugates. Hence the two character lines exist in the original representation. The subgroup $G_K$ preserves them, while complex conjugation exchanges them, since these statements hold for the two distinct restricted CM characters. On one line its character is $\psi^{k+1}\chi$ with $\chi$ finite, trivial on $G_{E_0}$. This proves that each occurring packet is an actual dihedral CM packet $\operatorname{AI}_K(\psi^{k+1}\chi)$. Conversely this argument does not assert that every available $\chi$ occurs. The possible finite characters lie in a single finite list independent of $p$ and $k$. In particular the support on the norm-one image and the ray information have not been used to claim a unique determinant twist.

There are now complete good Hecke identities on the original sections themselves. Put $s^+(z)=(s(z)+s(-z))/2$. If $\ell\nmid 6d$ is inert in $K$, every occurring packet has $T_\ell=0$, including the possibility of an identically zero table. Choose $C_0\in\mathcal O$ of norm $\ell$. For every $C$ of norm $\ell$ the old residue $C_0^{-1}C$ belongs to $H^1$ by the local norm-one definition. Read $T_\ell A_{s,k}=0$ at $h_0=C_0^{-1}\bmod 2d$ for all even $k$. This gives
$$
 \sum_{N C=\ell\,/\,\mathcal O^\times}
         (W(h C_0^{-1} C)s)^+(C^t z)=0 \qquad (h\in H^1).
\tag{23}
$$
Here each term is an entire reduced theta function of the same degree $d\ell$ on each factor, and transposition is required since $C$ acts on the gradient. Formula (23) uses the nonempty coset $h C_0^{-1}$ as output, not a zero contribution obtained merely by extending the table by zero. All even derivatives agree by the full good eigenpacket statement; all odd derivatives vanish by the projection. This proves the entire identity, with no interchange of primes inside a $p$-adic field.

If $\ell$ instead splits completely in $E_0$, write $\ell=\lambda\bar\lambda$ with the original primary generator. Directly by (22), the corresponding identity is
$$
 \sum_{NC=\ell\,/\,\mathcal O^\times}
         (W(h C)s)^+(C^t z)=
       \lambda(W(h)s)^+(\lambda z)+
        \bar\lambda(W(h)s)^+(\bar\lambda z),\qquad h\in H^1 .
\tag{24}
$$
Both formulas use fixed old residues and a fixed finite list of actual integral matrices for each fixed $\ell$. They can be tested on all fibers at an independent ordinary study prime. For instance $C^t z$ gives $C_*$ on the additive measure. At a conjugate archimedean CM embedding the old classes and labels have to be conjugated together.

## A nonzero central value on the old orbit of the first raw graph

Here is a proof for the actual $H_X$, independent of higher derivatives of its Brandt table. At one sufficiently large split study prime on the ray consider its projective distribution $\eta_X$ and the original matrix $B$. For a unit character trivial on $\mu_{p-1}$ the projective test is separately invariant under the two copies of $\mu_6$. Thus the *entire* unit Mellin transform on the unit part of the $B$-rotated projective line is, in the multiplicative parameter $u$,
$$
     \int_{t\in\mathbf Z_p^\times}\langle t\rangle^u\,d(B_*\eta_X)
          =k_X M_b(u)M_{j_0}(-u).
\tag{25}
$$
The notation on the right means the one-variable unit Mellin germs, with the same ordinary parameter, not full additive moments with the nonunit locus retained. This follows by the actual independently projected section $k_X b\boxtimes j_0$, where $b$ and $j_0$ are the original rows for $E_{-200}$ and $E_{5625}$. The second germ is nonzero at the origin: $M_{j_0}(0)=(1-\alpha^{-1})j_0(0)\ne0$. The first germ is not the zero series. Indeed the fixed auxiliary computation at 13 in R1380 proves the characteristic-zero nonvanishing of the actual central values $H_{-200}(n)$ for every positive multiple of six. The true scalar-five angular square comparison of R1403 identifies these, for $12\mid n$, with nonzero fixed factors times the square of the original Hermite coefficient $J_b(n)$. In particular choose a positive $n$ divisible by $12(p-1)$. Its unit Mellin specialization is the nonzero ordinary period to that power times $J_b(n)$ and the unit factor $1-\alpha^{-1}\rho^n$. Thus the first germ is nonzero, irrespective of its order at augmentation. The two bounded Mellin series have nonzero product; (25) implies $B_*\eta_X\ne0$. Because $B\in\operatorname{GL}_2(\mathbf Z_p)$ the unrotated distribution is nonzero too.

If all $F_{H_X}(v)$ vanished, (14) would now imply that $\eta_X$ vanished on every projective ball, which is impossible. Choose a vertex with nonzero $F$, an exact lattice lift and its unitary representative $g$. Right multiplication by a diagonal sixth root changes the determinant to $\rho^m$ without changing the lattice. Old reduction agrees with that of a norm-one quaternion after correction by $\operatorname{diag}(\rho^{-m},1)$. By (11) the nonzero vertex value is exactly $e(W(h)H_X)$ for the resulting $h\in H^1$. This proves the existence of one fixed nonzero algebraic value
$$
                         m_X=e(W(h)H_X)\ne0.
\tag{26}
$$
The proof required one prime to find a vertex. Equation (19) proves that the same chosen $h$ and the same value work on the rest of the split ray. In particular this is a central value in the actual old orbit of the original first graph, whose own center vanishes.

To spell out what (24) now detects, fix this $h$, put $s=H_X$, and fix one auxiliary $\ell$ completely split in $E_0$. Let $\mathcal I_p(\mu)=\int_{x\in\mathbf Z_p^\times,\ y\in\mathbf Z_p}\log_p(x)\,d\mu(x,y)$, and use the ordinary measures of the sections in (24). This test is even under the simultaneous minus sign. Since $\operatorname{diag}(\rho,1)$ lies in $\Gamma_d$ on the ray, the mass for the same set is $(1-\alpha^{-1})e(W(h)s)$, with no condition on the second variable. At every such study prime $p\ne\ell$, (24) gives
$$
\begin{split}
 &\sum_{NC=\ell\,/\,\mathcal O^\times}
       \mathcal I_p\big(C_* \mu_{W(hC)s}\big)
    -(\lambda+\bar\lambda)\mathcal I_p\big(\mu_{W(h)s}\big)\\
 &\hspace{14mm}=(1-\alpha^{-1})m_X
             \big(\lambda\log_p\lambda+\bar\lambda\log_p\bar\lambda\big)
        \ne0 .
\end{split}
\tag{27}
$$
The two nonzero numbers $\lambda,\bar\lambda$ are $p$-units with distinct prime divisors in $K$; no nontrivial integral combination of their $p$-adic logarithms vanishes. Indeed its exponentiated product would then be a root of unity. Taking a common power first puts both in the logarithm's elementary disk if necessary. [Brumer's linear independence theorem](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784) gives nonvanishing also with the displayed algebraic coefficients. As $\ell$ ranges through distinct such split auxiliary primes these normalized right sides are even linearly independent over the algebraic numbers at a fixed study prime, by the same disjoint-prime argument.

Equation (27) gives a fixed finite collection of ordinary logarithmic integrals in the old orbit of the actual rank-two graph with a nonzero specified linear combination, at every sufficiently large study prime on the ray. It uses the absolute first coordinate. Taking $\log(x/y)$ cancels the two scalar homotheties separately and loses precisely the term on the right. The identified original bad conditions control the native axes in (15) and the complementary fibers of the specified graphs. They do not yet control all of the $hC$ terms or the translated base term in (27); their projections on rank-zero and ramified toric rows must be tracked before concluding nonvanishing for one of the named curves.
