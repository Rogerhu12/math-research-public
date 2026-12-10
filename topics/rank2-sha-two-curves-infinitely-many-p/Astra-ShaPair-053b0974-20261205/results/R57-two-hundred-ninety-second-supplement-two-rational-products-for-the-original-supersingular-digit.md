# Two rational numbers and the valuation correction at the original supersingular prime

Keep the two target/donor pairs, ray of original primes, definite algebra of discriminant two and exact old compact of the two-sphere result. Write \(d=137,219\), \(F=F_d=\mathbf Q(\sqrt{-d})\), and \(p\equiv7\bmod8,\ (137/p)=(219/p)=-1\). Thus each *target* \(F\) splits at \(p\). Work outside fixed bad primes. Write \(\ell_p:\mathbf Q_{>0}^{\times}\to\mathbf Q_p\) for the additive homomorphism
\[
             \ell_p(x)=\log_p(x)+\operatorname{ord}_p(x),
                   \qquad \log_p(p)=0 .
\]
The two summands use the usual \(p\)-adic logarithm and the normalized discrete valuation. The extra valuation term will have a specified coefficient even when a varying auxiliary prime exceeds \(p\).

For each row we construct one sequence of positive rational numbers \(C_d(n)\) for all good positive integers \(n\). It has a common normalization \(M_d\in\mathbf Z_{>0}\) independent of \(n,p\), and counts each integral Hecke branch with its original period and stabilizer weights. Put
\[
 \begin{split}
 A_d(q)&=C_d(q^2)C_d(q)^{-2q} C_d(1)^{q^3},\\
 Z_d(q)&=C_d(q)^q C_d(1)^{-2q^2}.
 \end{split}                                                               \tag{1}
\]
For each original \(p\), there is a positive-density set of common auxiliary \(q\) in the two-sphere Frobenius condition such that
\[
   -pM_d q^2 B_{d,p}(q)
            \equiv\ell_p(A_d(q))+a\,\ell_p(Z_d(q))\pmod {p^2\mathbf Z_p},
               \qquad  a=\zeta_8+\zeta_8^{-1}\in\mathbf Z_p .                 \tag{2}
\]
Here \(B_{d,p}(q)\) is precisely the original digit of the two-sphere test, with its seed and compact normalizations, in a choice of integral frame fixed below. In particular (2) detects \(w_d=2\) and hence vanishing of the whole usual original primary group when its right side has valuation one. Both rational numbers in (1), including their numerator and denominator prime to \(q\) or over \(q\), are defined before any study embedding. Their \(p\)-valuations are integer multiples of \(p\). This gives an explicit term at the very study prime, although p does not divide the Hecke degree; the auxiliary prime q may be much larger than p.

## The split endpoints on the actual Iwahori correspondence

For \(g=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\in\mathrm{GL}_2(\mathbf F_p)\), set \(r=AD/\det(g)\), \(n_0(g)=\#\{E\in\{A,B,C,D\}:E=0\}\), with entries counted by position. Write
\[
        L_p(r)=-\sum_{j=1}^{p-1}r^j/j .
\]
Formula (5) of the two-sphere test is exactly \(k_p(g)=L_p(r)-2+n_0(g)\): in the interior all four entries are units; for \(r=0\), \(BC\) is a unit and the displayed correction reduces to minus the number of unit entries among \(A,D\); for \(r=1\) interchange the two pairs. On the permutation module of \(G=\mathrm{PGL}_2(\mathbf F_p)\) on \(\mathbf P^1(\mathbf F_p)\), put \(e=[0]+[\infty]\). With the orthonormal coordinate pairing,
\[
                    n_0(g)=\langle ge,e\rangle .
\]
Indeed each vanishing entry gives exactly one occurrence of an image endpoint in \(\{0,\infty\}\); an invertible matrix cannot have a zero column. This identity also holds for integral lifts with incidence taken in the special fiber.

Replace the high binary coefficient module at the study place, just for this incidence sum, by the integral permutation lattice on these lines. At a representative label use \(v_i e\), averaged over its **same** finite stabilizer, then apply the same Hecke operators and evaluate at the two target endpoints exactly as before. This gives the full sum of the \(n_0(g)\)'s with the original weights. The resulting weight-two definite space is the level with the existing old compact away from \(p\) and Iwahori compact \(I_p\) at \(p\): the local permutation representation consists of functions on the finite cosets of \(I_p\) in the maximal compact. Distinct endpoints may be viewed as the two functions on the corresponding oriented edges; no division by the number of lines or by \(p\) is made.

Add the characteristic-zero eigenpackets of these two Iwahori spaces to the simultaneous approximation of the tame element \(t\) used in the two-sphere proof. This is still a finite list for each \(p\). At \(p\) a weight-two \(p\)-new constituent of trivial central character at Iwahori level is special, with unramified twist, and its study Galois representation is ordinary. Its semisimple inertia characters are \(1,\chi_{\mathrm{cyc}}\). For example the semistable representation of a special weight-two newform is the extension with lines an unramified character times \(1,\chi_{\mathrm{cyc}}\); these two characters suffice on every element of inertia. Thus the norm-one \(t\) has two eigenvalues one on this packet. Adjoining these representations to the common inertia image preserves the order-eight lift: their residual semisimple characters factor through niveau one, with pro-\(p\) successive kernels as in the original construction. The corresponding characteristic-zero trace is 2. The weight-two \(p\)-old cuspidal packets are precisely the two degeneracies of the original \(E_1\) at each old compact. Any reduced-norm character also has trace 2 at \(t\). Consequently the integral operator interpolating \((\operatorname{tr}t-2)(\operatorname{tr}t+a)\) on the Iwahori spaces has image in the \(E_1\) old degeneracies. Choose common good Frobenius primes \(q\equiv1\bmod p^2\) approximating on these lattices as well. This narrows the permitted set by a fixed-precision condition for each *fixed* \(p\); Chebotarev gives positive density. The approximating operator is exactly the weight-two \(T_{q^2}+(a-2)T_q+(q-2a)\) modulo \(p^2\), by the entire spherical Hecke recursion at \(q\).

For either splitting orientation the two old degeneracies evaluate on the starting or the other endpoint of the oriented edge at \(p\). The first endpoint yields the original zero \(F_d\) class sum. The second is one of the two horizontal neighbors in the \(F_d\) apartment. In the \(F_d\)-eigenframe it is obtained by the idele at \(p\) of one of the split prime ideals over \(p\), up to the maximal compact and the center. It therefore permutes the same full \(F_d\) ideal-class sum, of trivial class character. Each transported weight-two target period is again zero. Equivalently the two full toric periods vanish on the whole \(E_1\)-packet by its zero \(L(E_d,1)\). This is a statement for both endpoint evaluations of the original toric covector. It proves that their full weighted incidence in the above combination vanishes modulo \(p\). The constant \(-2\) already contributes zero separately at every index by the weight-two eigenfunction and the same target period. It follows that \(L_p(r)\) alone in place of \(k_p(g)\) gives the exact original \(B_{d,p}(q)\) after applying the stated combination of the three Hecke operators.

## A global frame and a rational number for every sphere

Fix the global embedding \(F\hookrightarrow D\) of the target toric sum. Write \(D=F+Fj\), \(j z=\bar z j,\ j^2=-c,\ c\in\mathbf Q_{>0}\); such a trace-zero orthogonal generator exists since \(D\) is definite. In the splitting over \(F\) use
\[
        x=X+Yj\longmapsto
       \begin{pmatrix} X&-cY\\\bar Y&\bar X\end{pmatrix}.
\]
Away from a finite set of primes this identifies the maximal order at a split prime of \(F\) with the integral matrix order. For the fixed two-sphere construction, choose this frame both for its Dickson seed and for the target \(F\) eigenbasis at every such \(p\), by choosing either place over \(p\). The two target/donor pairs can use separate splitting frames. The proofs of the two-sphere projection and the nonzero donor reduction apply in every such frame. Fix the original ideal-class representatives, dyadic toric transport and representatives of the definite labels once for each row. One can choose finite ideles for them supported in a fixed finite set. Thus outside this set these initial \(p\)-components are all identities. Right stabilizer matrices are the same rational quaternions at every study prime. Reducing a term of any \(n\)-sphere with \((n,p)=1\) to its definite label uses a rational quaternion, and changes of that quaternion by the finite label stabilizer are absorbed in the original average. The resulting \(p\)-matrix for the term is, up to central scaling, the displayed matrix of one rational quaternion, or its inverse according to the convention of substitution. Inversion or a central scalar leaves its diagonal-entry product divided by determinant unchanged.

In particular the number before study reduction on a branch is the fixed rational
\[
              R_x=\frac{N_{F/\mathbf Q}X}{N_{F/\mathbf Q}X+cN_{F/\mathbf Q}Y}
                    \in [0,1].
\]
This is unchanged by reversing the chosen place of the target field at \(p\). For \(n\) prime to the fixed exclusions there is a common integer \(M=M_d>0\) such that both \(Mn\,w_xR_x\) and \(Mn\,w_x(1-R_x)\) are integers for every branch. Here \(w_x\) is its old \(v_i\) and normalized stabilizer weight, retaining repetitions with multiplicity. To check the uniform assertion, realize a norm-\(n\) branch as a subideal of index \(n^2\) in one of finitely many fixed right ideal representatives. When compared with its output representative it has a rational generator in one of the finitely many lattices \(\operatorname{Hom}_{\mathcal O}(I_j,I_i)\). The generator has reduced norm \(nN(I_i)/N(I_j)\) up to reversing the orientation; choose the generator of the inclusion, since inverting preserves \(R_x\). If an old level is present, first forget it to these maximal-order ideals and retain the finite labels of the return map. Old toric transport and stabilizer multipliers take these rational quaternions into a finite list of fixed rational multiples of lattices on either side with norm scaled by a fixed positive rational. The projections \(x\mapsto X,Y\) are rational linear and their norm forms have bounded denominators on all such fixed lattices. Together with the fixed denominators in \(w_x,c\) and the finitely many ideal-norm ratios this proves the claim. It also proves \(R_x,1-R_x\in\mathbf Z_p\) termwise when \(p\nmid Mn\), on enlarging \(M\) for the coordinates before any zero weights.

Use these same branches at all good \(n\) and put
\[
 C_d(n)=\prod_{x}\,
 R_x^{Mn w_xR_x}(1-R_x)^{Mn w_x(1-R_x)}\in\mathbf Q_{>0}^{\times}.        \tag{3}
\]
An occurrence of zero in a base contributes one, as its exponent there is zero. The product on all branches, with their actual stabilizer averages, is insensitive to how the same representatives are permuted. A change of the fixed initial frames is not asserted to preserve (3); the frames above work simultaneously in the indicated split-target ray. The rational numbers can have support at primes varying with \(n\). At every \(p\nmid Mn\), the valuation of (3) is a multiple of \(p\), since any nonunit factor \(x=R_x\) or \(1-R_x\) has its integer exponent \(Mn w_x x\) divisible by \(p\) when the weights are \(p\)-integral. This statement does not assert divisibility of the valuation by \(p^2\).

## The two logarithms, including at a zero entry

For a rational \(p\)-integral \(x\), put \(\delta(x)=(x^p-x)/p\). At a unit, \(\delta(x)\equiv-x\log_p(x)/p\bmod p\), by writing the unit as its Teichmüller representative times a principal unit. For \(v_p(x)=1\), one instead has \(\delta(x)\equiv-x/p\), and for \(v_p(x)\ge2\) it reduces to zero. Therefore in all cases
\[
           \delta(x)\equiv -\,x\ell_p(x)/p \pmod p                         \tag{4}
\]
with the zero-input convention just specified. Since \(L_p(R\bmod p)\equiv\delta(R)+\delta(1-R)\), (4) gives
\[
  \sum_x w_x L_p(R_x\bmod p)
               \equiv-\frac{1}{pMn}\ell_p(C_d(n))\pmod p .                  \tag{5}
\]
Thus one can keep the nonunit numerator at every moving degree without deleting any branch. Using (5) at \(n=q^2,q,1\) in the incidence-free projected sum gives exactly (1),(2). If \(U^\circ=U p^{-\operatorname{ord}_p U}\) and \(Q_p(u)=(u^{p-1}-1)/p\) for a rational \(p\)-unit \(u\), the vanishing alternative in (2) is equivalently
\[
 Q_p(A_d(q)^\circ)+a Q_p(Z_d(q)^\circ)
   =\frac{\operatorname{ord}_p A_d(q)+a\operatorname{ord}_p Z_d(q)}p
      \quad\bmod p .                                                       \tag{6}
\]
The right side exhibits an explicit, potentially nonzero correction. No lower bound for it or independent exclusion of (6) has been established.

A fixed \(q\) permits only finitely many original \(p\) in this test, since \(p^2\mid q-1\). For fixed \(n\) and all sufficiently large \(p\), the valuation term in (5) is zero and one is simply evaluating the ordinary Fermat quotient of a fixed rational number. In the three-index test \(q\) depends on \(p\) and (6) involves *two* rational numbers and the particular square root of two determined by \(t\). The theorem for a fixed rational base in the congruence-class adèle ring of Evans, arXiv:2607.27774v2, Theorem 1.2, treats \(p=1\bmod m\) and has an unconditional conclusion excluding a fixed nonzero rational value. Its zero-value result assumes \(abc\). Neither conclusion provides a contradiction to (6) for the actual moving pair on the ray used here. In particular the formula on these rational numbers does not yet supply any new original prime with trivial primary group.


## Registration and verification scope

Registered as R57 Supplement 292, following [the actual two-sphere projector of Supplement 291](R57-two-hundred-ninety-first-supplement-a-finite-logarithm-on-the-first-two-hecke-spheres.md). The root and independent global reviewer read the complete 13,385-byte draft. The nonunit calculation in (4), the full old weights, the fixed denominator \(M\), and the simultaneous weight-two Iwahori projector were checked explicitly. The displayed products retain the contributions over the study prime rather than deleting them as if every numerator were a unit.

Evans's preprint is used only to identify the precise scope of a proposed external input, not as an unproved premise of this result. The root read its stated Theorems 1.2 and 1.3 in the primary v2 source. The moving rational bases and the zero condition in the present problem are not covered by the unconditional fixed nonzero-value statement. The proof here is the explicit algebraic identity and has no new infinite-prime nonvanishing conclusion.
