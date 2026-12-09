# R1559 — Fixed boundaries and weight-two readings of the original ordinary geodesic derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-fixed-hecke-boundary-and-the-first-ordinary-weight-derivative-on-the-original-real-quadratic-cycles.md)。以下保留全部证明正文。

# A fixed Hecke boundary and the first ordinary weight derivative on the original real quadratic cycles

Keep the three indefinite quaternion algebras, real quadratic embeddings, rational old projectors and transfers $A$ of [the three signed cycle readings](../notes/2026-12-09-three-real-quadratic-cycle-pairs-and-rational-signed-roots-for-the-same-four-primitive-central-values.md). They use the four primitive central factors for $E_{225},E_{28125},E_{-1800},E_{-225000}$, with the first curve of rank two and the last three of analytic rank zero. Fix one of $D=5,6,30$. The algebra $B_D$ has discriminant $15,6,10$, respectively, and $F_D=\mathbf Q(\sqrt D)$ embeds in it. We retain the finite operators also when the old split torus at $5$ for $D=6$ requires the unit-shell Kirillov projector. Write $X$ for the resulting compact Shimura curve at a common fixed tame level, with an auxiliary neat cover and its invariant projector if needed. All the choices made in this paragraph are independent of the study prime.

Take a sufficiently large study prime $p$ split in $K=\mathbf Q(\sqrt{-3})$, inert in $F_D$, outside the fixed denominators below, and with $a_p(E_{225})\ne-1$. Let $\alpha$ be the ordinary root at $p$ for the original weight-two form. We have $\alpha\not\equiv\pm1\bmod p$: the positive trace exception is impossible by the original rational three-torsion and Hasse's bound, and the negative one was excluded. Put $\gamma=1+p$. For an ordinary weight parameter $T$, let $T_s=\gamma^s-1$ and $n=(p-1)s$ at positive integral $s$. The original signed ratio $r_D(n)$ has a bounded interpolation
$$
                  \mathscr H_D(T)\in\mathbf Z_p[[T]],
   \qquad \mathscr H_D(0)=0,\qquad
                  \mathscr H_D(T_s)=r_D((p-1)s).                    \tag{1}
$$
Compatible embeddings and finite coefficient extensions can equivalently be used in (1); the rational integer module suffices for the finite data and the split ordinary root at hand.

We construct a projective cycle $L_{p,D}$ with coefficients in continuous functions on $\mathbf P^1(\mathbf Q_p)$ such that
$$
        \mathscr H_D'(0)
           =\frac{\langle \mu_{p,0},L_{p,D}\rangle}
                        {(1-\alpha^{-2})\,\langle F_0,C_R\rangle}.
                                                                        \tag{2}
$$
Here $F_0$ is a fixed rational weight-two class on $X$, $\mu_{p,0}$ its ordinary projective measure class, and $C_R$ the reference cycle at weight two. The last pairing in the denominator is a fixed nonzero rational, with either Betti normalization specified below. In particular the denominator is a unit for every study prime just specified. Formula (2) involves the original weight-two class and fixed tame Hecke and boundary chains. It removes the derivative of a varying eigensymbol. Modulo $p$ it is a finite Fermat-quotient pairing on projective directions of level $p^2$.

## Ordinary coefficients with the original tame level

We give the integral control needed for (1) and (2). This matters because the marked levels at the ramified quaternion primes can be deeper than a maximal-order level. The argument uses the local contractions at $p$ and keeps the fixed finite tame level. For background on the primitive-column construction and the Shapiro and specialization maps at Eichler levels see [Longo–Vigni, §§2.4–2.6](https://arxiv.org/pdf/1110.1977). We spell out the closed-point and comparison arguments for the present level.

Use the weight ring $\Lambda=\mathbf Z_p[[T]]$. For a unit $u$ define
$$
     e_p(u)=\frac{\log_p(u^{p-1})}{\log_p\gamma}\in\mathbf Z_p,
                 \qquad [u](T)=(1+T)^{e_p(u)}.
$$
Then $[u](T_s)=u^{(p-1)s}$. In particular all finite scalar-unit characters have been removed, as appropriate to $n=(p-1)s$. The scalar homogeneity of the weight-$2n$ coefficient is $[u]^2$. On matrices of determinant valuation zero the determinant normalization for the algebraic coefficient system is $[\det]^{-1}$, i.e. $\operatorname{Sym}^{2n}\det^{-n}$ at classical weights. At the $p$-Hecke operator one uses the integral arithmetic normalization for the ordinary root; for determinant of positive $p$-valuation the unit part of the determinant can be used for the unit-character normalization. This keeps the positive powers of $p$ in the classical Hecke polynomial $X^2-a_p(f_{2n})X+p^{2n+1}$.

In one Iwahori chart, primitive directions reducing to the first coordinate line have representatives $(1,pz)$, $z\in\mathbf Z_p$. The weight coefficient module consists of bounded $\Lambda$-valued measures on this disc, acting on functions in its chosen homogeneous frame. A change of primitive representative multiplies the test by the corresponding scalar character $[u]^2$. Iwahori coordinate changes preserve the disc, with unit denominator in the fractional action. The $p$ forward correspondences can be represented locally by the matrices
$$
             \begin{pmatrix}1&0\\pb&p\end{pmatrix},
                 \quad z\longmapsto b+pz,\quad 0\le b<p.
$$
This is the outward orientation on the tree; conjugating the usual Iwahori and its operator simultaneously gives the same construction. With Iwahori changes of coordinates inserted, each product of $h$ such steps maps the entire starting disc inside a disc modulo $p^h$. Changes of coordinates in the Iwahori are isometries. At the closed weight $(p,T)$ all scalar factors are one. At an integral classical weight $2n$ the pullback of a constant test on an image disc is a constant times the degree-at-most-$2n$ polynomial supplied by the linear denominator to the power $2n$. Unit parts of determinants contribute only scalar factors. These assertions follow directly from composing the homogeneous column maps.

Here are details on taking the ordinary part integrally. With the fixed tame level, choose a finite cell resolution for the torsion-free arithmetic groups at Iwahori level, or their finite disjoint union of components. The cochain terms with these measure coefficients are finite sums of profree modules of the form $\Lambda[[\mathbf Z_p]]$, with the underlying $\Lambda$-module a product of copies of $\Lambda$. Hecke correspondences can be represented on this finite resolution by restriction, a finite coset sum and transfer, using cellular chain lifts. Their matrix entries are finite sums of the indicated local maps with arithmetic group elements inserted. In particular the contraction estimate for $h$ successive forward steps is unaffected by cell changes. These maps act continuously on the finite quotients obtained by reducing the weight coefficients modulo open ideals and testing on sufficiently fine residue discs. More precisely, for each open weight ideal choose the disc depth so the unit character multiplier is constant on that depth modulo the ideal for the finitely many matrix entries. Deeper depths then work as well, since the maps are nonexpanding. The resulting inverse system is cofinal.

On each finite quotient the powers $U_p^{j!}$ stabilize to its ordinary idempotent, and the inverse-limit idempotent commutes with differential and base change to the closed point. At that point the kernel of the mass map on the disc has zero ordinary part *on cochains*: after $h$ steps a test constant modulo $p^h$ pulls back on each branch to a constant. Each component of a mass-zero cochain integrates all such pullbacks to zero. The mass map is onto on cochain terms, and an ordinary idempotent preserves such surjections. The ordinary complex modulo $(p,T)$ is therefore exactly the ordinary weight-two complex at the same Iwahori and fixed tame level. Each ordinary term over $\Lambda$ is flat, as a direct summand of a product of copies of the Noetherian ring $\Lambda$ (products of flat modules over a Noetherian ring are flat). Its quotient by $(p,T)$ is finite-dimensional by the preceding mass identification. The topological Nakayama lemma on a compact module gives finite generation; one can lift a basis of the finite quotient and induct through the open ideals, or apply Nakayama on all finite continuous quotients and compactness. Thus these terms are finite free over $\Lambda$.

Use the rational signed reference projector at the old places. Its denominators are fixed and have been excluded. At weight two the old space at $p$ consists of the two degeneracy copies of the fixed tame space. On the original eigenspace their inclusion and adjoint trace give the Gram matrix with diagonal $p+1$ and off-diagonal $a_p(E_{225})$ in weight-two normalization. Counting the two forgetful correspondences gives the diagonal covering degree and the off-diagonal $T_p$. Its determinant is a $p$-unit under the trace condition. Hence on the selected fixed tame system the old inclusion is split over $\mathbf Z_p$. All different fixed tame systems are separated by finitely many prime-to-level Hecke operators outside fixed congruence primes. A $p$-new cuspidal weight-two system with trivial scalar character at this Iwahori has $U_p^2=1$, by its Steinberg local factor, so it cannot have the required residual ordinary eigenvalue $\bar\alpha\ne\pm1$. These are the only possible characteristic-zero unramified-level or Iwahori-new local types with Iwahori invariants. Integral weight-two $H^1$ on the neat compact curves is torsion-free. The corresponding $H^2$ is torsion-free as well, component by component by orientation, so the reduction of this $H^1$ computes degree one with residue-field coefficients. Any residual Hecke support in it is a reduction of characteristic-zero Hecke support, by finiteness and torsion-freeness of the Hecke image on that lattice. The split Gram computation prevents an added generalized multiplicity of the marked old line. Within it the two roots of the old polynomial are distinct modulo $p$ and only $\bar\alpha$ is ordinary. In degrees zero and two the determinant characters cannot supply the chosen cuspidal residual system: their tame components here are fixed, and separation from the weight-two cuspidal system uses a good Hecke operator outside finitely many primes. The finite tame projector and the common Betti sign leave the marked residual $H^1$ one-dimensional.

It follows that the ordinary complex on this component reduces at the closed point to a complex with just this one cohomology dimension in degree one. One precise way to take the component is to use the commuting Hecke and sign operations in the homotopy category of the finite ordinary complex. At the closed point choose a polynomial in good Hecke operators separating the fixed tame system, include the signed old projector, and use a polynomial in $U_p$ killing the $p$-new eigenvalues and selecting $\bar\alpha$ on the ordinary old space. A composite representing this residual cohomology idempotent can be lifted as a chain endomorphism; lift its generalized $1$-primary summand over the complete local ring by Hensel factorization on the finite terms. Differentials preserve the summand. Contractible terms, including any with this chain eigenvalue and zero cohomology, are harmless. Equivalently this is the direct summand localized at the marked residual eigensystem; commuting endomorphisms in the homotopy category preserve the localization. The minimal finite free complex on this summand has one copy of $\Lambda$ in degree one: split unit differential entries and reduce the remaining complex at the closed point. In particular the ordinary signed eigensymbol line and its specialization at weight two may be taken integral, with primitive weight-two generator. This argument used no maximal tame-level assertion at a division prime.

For completeness, at any classical weight specialization the map from the disc measures to the dual polynomials of degree $\le2n$ is onto after tensoring with $\mathbf Q_p$, by evaluating at $2n+1$ distinct points. Over the integers its image is a full lattice. The ordinary kernel is zero on cochains: after sufficiently many steps a locally constant test pulls back, including its weight multiplier, to a polynomial of degree $\le2n$ on each branch, and all those moments vanish in the kernel. Locally constant tests determine a bounded measure. This proves the classical ordinary comparison over $\mathbf Q_p$ without claiming that high-weight polynomial interpolation has unit determinant. Base change of the finite ordinary complex commutes with the ordinary projection, by the idempotent construction. At $n=(p-1)s$ the actual $\Pi_n^B$ with its ordinary refinement has the same residual good eigenvalues as the original weight-two form, since the unit CM generators are raised to $2n+1\equiv1\bmod p-1$ in a split residue field. Its ordinary root is $\alpha_n=\alpha^{2n+1}$, and its fixed tame reference projection has dimension one. It thus gives the designated characteristic-zero specialization of the rank-one component. Only this old signed line is used.

Induce the Iwahori coefficient to the full vertex at $p$, equivalently apply finite-index Shapiro with the $p+1$ projective residue discs. This gives the root-level cohomological description by homogeneous measures on the full primitive columns. In weight zero it is a measure class on $\mathbf P^1(\mathbf Q_p)$. It has the following explicit normalization. For a path $v_0=o,v_1,\ldots,v_h$ without backtracking, let $B(v_h)$ be its boundary disc. Write $F_0(v)$ for the pullback of the original spherical signed class to the lattice vertex $v$, with common stabilizer level when two vertices occur. Then
$$
 \mu_{p,0}(B(v_h))=
        \alpha^{-h}\bigl(F_0(v_h)-\alpha^{-1}F_0(v_{h-1})\bigr)
                   \quad(h\ge1),\qquad
 \mu_{p,0}(\mathbf P^1)=(1-\alpha^{-2})F_0(o).                    \tag{3}
$$
The disc values in this formula are cohomology classes at their stabilizer, so a sum over children uses transfer back to the parent level. The spherical neighbor sum is $a_p F_0(v_h)$; for the forward sum subtract the preceding vertex. This proves compatibility at positive depth since $a_p=\alpha+p/\alpha$. At depth zero all $p+1$ children contribute, giving the second formula. At the first edge the class $\alpha^{-1}(F_0(v_1)-\alpha^{-1}F_0(o))$ has the true forward eigenvalue $\alpha$ by the same neighbor sum. Thus it is the ordinary specialization in the chosen orientation. Taking $F_0$ primitive away from fixed primes, the unit scalar in the total mass and the split Gram formula show this normalization is also primitive for the integral lift. Normalize the $\Lambda$-generator accordingly. Formula (3) can equivalently be verified by pulling back the first-edge class under the $h-1$ outward steps and dividing by $\alpha^{h-1}$, using Shapiro at the given depth; it does not replace the cohomology classes by point values.

Pairing a global homogeneous polynomial with the full induced coefficient at a positive weight traces the refined vector from the oriented edge back to the spherical vertex. This trace is nonzero in all the weights here. In unitary spherical normalization the outward adjacency has roots $\lambda=\alpha_n/p^n$ and $p/\lambda$. The outward eigenvector on an edge is proportional to $F(v_1)-\lambda^{-1}F(o)$. Summing all first edges gives $(\lambda-\lambda^{-1})F(o)$. This is nonzero by valuation for $n>0$ and by the root condition for $n=0$. Multiplying the adjacency by $p^n$ gives the arithmetic normalization used in the integral operator. This trace, and any change of generator in the one-dimensional eigensymbol, are common to the two old cycle evaluations. They cancel in the ratio. In particular (3) uses the forward eigenvector, which need not have the trace of the opposite edge stabilization.

## The fixed tame boundary and its analytic lift

Use the reference eigensymbol line for both evaluations. On finite homology chains replace the target cycle by the adjoint of the fixed old transfer applied to its marked toric cycle, as in the rational signed comparison. Call the corresponding rational weight-zero cycles $C_T$ and $C_R$, including the common sign and old projectors and all narrow-class segments. They can be realized on the chosen fixed-level curve by Hecke chains and finite transfers. Normalize the pairing with $F_0$ using the same rational cycle convention. The reference satisfies $\langle F_0,C_R\rangle\ne0$ by the two rank-zero central values. The target pairs to zero because the original central value is zero. The cycles are already in the reference finite old line and common Betti sign after restriction to the marked good Hecke eigensystem.

Choose a rational polynomial $e$ in good tame Hecke operators inducing the projector onto the original weight-two eigensystem on fixed tame $H_1(X,\mathbf Q)$. The finitely many different systems can be separated by a finite collection of operators, using semisimplicity in characteristic zero and rationality of the original system. Use that polynomial also as an actual finite chain correspondence. Since the projected signed old part is one-dimensional and the target pairs to zero, $[e C_T]=0$. Therefore there is a finite rational two-chain $K_D$ with
$$
                              \partial K_D=eC_T.                    \tag{4}
$$
The equality is an equality of chains after choosing common subdivisions or a common finite resolution. It has fixed rational denominators independent of $p$. Galois conjugates of another eigenform are treated together in $e$. The polynomial is determined at weight two: its scalar $e(T)$ on the marked $\Lambda$-line has $e(0)=1$ and hence is a unit. No idempotence of this same polynomial at higher weight is required.

To lift the toric cycle, parallel transport its true torus quadratic $Q$ in each segment, in the column model of the local coefficient. A pure trace-zero torus generator gives $Q(v)$ proportional to $\det(v,iv)$ in a splitting, and conjugation by $g$ transforms it by the determinant-normalized change of variables. At every inert $p$ under consideration the integral norm form is anisotropic modulo $p$. Thus it takes unit values on all primitive columns, including after the finite list of rational transports in the chains away from their fixed denominators. In particular $Q$ has no missing residue disc. Use $[Q(v)](T)$ on each segment. Its scalar homogeneity is $[u]^2$, and its cycle is closed since the norm-one stabilizing unit fixes the torus polynomial. When an adelic class sum or finite old Hecke projector is present, apply it to this entire lifted cycle. The two endpoints and the coefficient transform together. Denote the resulting cycles by $C_T(T),C_R(T)$. At positive integral $s$ their homogeneous polynomial specializations are the actual marked classical cycles of weight $2n$, with the determinant normalization included. At zero they give the rational scalar cycles already used.

On each simplex of $K_D$ choose, in its chosen lifted trivialization, a fixed torus norm form of the same nonsplit square class for the parallel coefficient. Lift its scalar coefficient by multiplying by $[Q_*(v)](T)$. For instance use the original trace-zero generator in each chosen lift and then transport on the faces. This gives $K_D(T)$ with $K_D(0)=K_D$; it is not required to be closed. Form the actual twisted one-chain
$$
                  Z_D(T)=eC_T(T)-\partial K_D(T).                   \tag{5}
$$
It is a cycle because $C_T(T)$ is closed and the twisted differential squares to zero. The original determinant factors apply to all Hecke transports. Equation (4) says that its coefficient on *each* common simplex at $T=0$ is zero as a test function on the full primitive columns, not just after an eigensymbol evaluation.

The coefficients of (5) are bounded $\Lambda$-valued continuous functions on the primitive columns. Division by $T$ is therefore legitimate in every coefficient. For instance on each simplex combine a sum of the form $\sum_i b_i[u_i(v)](T)$ with $\sum_i b_i=0$; the $b_i$ are fixed rational numbers, and each transported $u_i(v)$ is a unit quadratic form including any determinant scale. This yields a new twisted cycle by (5) and the absence of $T$-torsion. Its specialization
$$
                        L_{p,D}=(Z_D(T)/T)|_{T=0}                   \tag{6}
$$
has weight zero. Concretely its coefficient is $\sum_i b_i e_p(u_i(v))$. On multiplying $v$ by a unit $t$, all $e_p(u_i)$ change by $2e_p(t)$, which cancels. This gives the promised projective functions. In particular changing the two-chain lift can alter the projective representative by a boundary in its pairing; keeping all transformed boundary terms in (5) is what makes the formula independent of that lift.

Pair with the integral ordinary generator over $\Lambda$. Evaluation of the induced disc measures on the continuous coefficient functions commutes with specialization. One way to implement the pairing is to use the universal Iwahori chart and finite-index Shapiro, representing a homogeneous test on a chart by its value in the chosen primitive frame; the weight multiplier in the measure action is precisely the multiplier in the coordinate change for this value. In particular no additional weight multiplier is applied at a second integration step. Denote this pairing by $\langle\Phi(T),\cdot\rangle$. The reference denominator $\langle\Phi(T),C_R(T)\rangle$ has augmentation exactly $(1-\alpha^{-2})\langle F_0,C_R\rangle$ by (3), a unit upon removing the fixed finitely many primes. Hence the ratio with $C_T(T)$ is an element of $\Lambda$. The two classical traces to the spherical vector coincide, so this ratio specializes to (1). It has zero constant term. Finally
$$
 e(T)\langle\Phi(T),C_T(T)\rangle
         =T\langle\Phi(T),Z_D(T)/T\rangle .
$$
Specializing after division by $T$ gives (2) because $e(0)=1$. Neither a derivative of a varying basis of eigensymbols nor a derivative of the reference period remains. This conclusion depends on (4) holding on the original finite tame space and on the anisotropic norm values allowing the entire chain to specialize on every primitive column.

## Finite reduction and the actual primary criterion

For any $p$-adic unit $u$,
$$
           e_p(u)\equiv (u^{p-1}-1)/p\pmod p .
$$
Consequently each coefficient of $L_{p,D}\bmod p$ depends only on the projective direction modulo $p^2$. Its complete value is $\sum_i b_i q_p(u_i(v))$ with the very same finite transfers and boundary coefficients used in (5). With $\gamma=1+p$ no unspecified factor of $p$ or $p-1$ occurs in this residue. To compute its pairing, lift the finite cycle to the depth-two direction cover and use the cohomology class
$$
           \alpha^{-2}\bigl(F_0(v_2)-\alpha^{-1}F_0(v_1)\bigr)
$$
on each first-two-edge stabilizer. This is (3), so the parent contribution must be retained. The zero-boundary condition on the projective chain makes the sum a pairing with cohomology, independent of choices of cocycle representative. Higher digits use the same construction on finer discs, by the continuity of $e_p$ and boundedness of the measure.

The original signed ratio satisfies $2v_p(r_D((p-1)p^m))=v_p(A_{225}((p-1)p^m))$ away from the fixed overlap primes. By the ordinary mixed-height comparison the latter valuation has growth $2m+O_p(1)$ if the usual $p$-primary group is finite. If that group is infinite, the Smith comparison in the preceding source gives valuation at least $4(m+1)$. A bounded power series of zero mass has values of valuation $m+1+v_p(\mathscr H_D'(0))$ at $T=\gamma^{p^m}-1$ for all large $m$ when its first coefficient is nonzero. If the coefficient vanishes, all these values are divisible by $p^{2(m+1)}$. Therefore
$$
  \Sha(E_{225}/\mathbf Q)[p^\infty]\text{ is finite}
       \quad\Longleftrightarrow\quad
                    \langle\mu_{p,0},L_{p,D}\rangle\ne0.             \tag{7}
$$
If the displayed finite depth-two reduction is nonzero, the same comparison and the full Smith bound imply $\Sha(E_{225}/\mathbf Q)[p^\infty]=0$. In particular this tests the usual group, including its possible divisible part. The calculation identifies its exact first-derivative functional on the fixed weight-two input; it does not prove that the functional is nonzero for infinitely many $p$.

## 补证：A definite CM point and the original ordinary quadratic coefficient

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md)。以下保留全部证明正文。

# A definite CM point and the quadratic ordinary coefficient on its two marked sphere sectors

Put $K=\mathbf Q(\sqrt{-3})$, let $\chi=\epsilon_{-2}$, and use the primitive character $\psi=\psi_{225}$ of the original curve $y^2=x^3+225$. For $6\mid n$, the form $f_{2n}$ is induced by $\bar\psi^{2n+1}$ and the classical central argument is $n+1$. Use the notation $L_1(n),L_6(n)$ for the untwisted central value and the value twisted by $\epsilon_6$. The self-twist by $\epsilon_{-3}$ identifies the latter with the twist by $\chi$. In particular $L_6(0)$ is the nonzero central value of $E_{-1800}$. We use the signed ordinary functions and the outward orientation of [the fixed-boundary calculation](../notes/2026-12-09-a-fixed-hecke-boundary-and-the-first-ordinary-weight-derivative-on-the-original-real-quadratic-cycles.md).

There is also a **definite** signed reading $r_K(n)\in\mathbf Q$ at a single CM class, with two finite markings, for which
$$
          r_K(n)^2=\frac16\,\frac{L_1(n)^2}{L_6(n)^2}                  \tag{1}
$$
whenever the denominator is nonzero. At every sufficiently large good split study prime $p$ with $a_p(E_{225})\ne-1$, the complete unit sectors of this CM point give a bounded function $\mathscr D_p(T)$ of ordinary weight. Its constant and linear terms vanish. We give an integral weight-two finite test for $[T^2]\mathscr D_p\bmod p$. Its only coefficient functions on projective residue discs are explicit binomial polynomials in Fermat quotients of the transported quadratic norms. The construction uses two finite Hecke operators to eliminate the derivative of the eigensymbol. It works on all the indicated split study primes without imposing inertness in a real quadratic field.

## The two actual finite vectors and the Hermitian comparison

Use the torus $K^\times$ itself, with characters $1$ and $\chi\circ N_{K/\mathbf Q}$. Work throughout with trivial rational central character, including in the finite Iwahori modules below. At each place the Rankin root number for either toric test is the square of the root number of the corresponding self-dual $\mathrm{GL}_2$ representation: automorphic induction of a norm character gives a pair of characters differing by $\epsilon_{-3}$, and $\pi_n$ has this self-twist. The central character is trivial, so that this square is one. In the Tunnell–Saito criterion the remaining sign is $\epsilon_{-3,v}(-1)$. It is negative precisely at $3$ and infinity: at $3$ the ramified quadratic evaluates on $-1$ by the residue Legendre symbol, at infinity the extension is imaginary, and at $2$ and all other finite places the character is unramified or trivial on units. Thus both tests are distinguished on the definite $B$ of discriminant $3$, for example $B=(-3,-1)_{\mathbf Q}$. This uses the norm characters with trivial archimedean component. It differs from the real-torus geodesic construction.

Here are all the factors of the vectors. Away from $2,3,5$ use the spherical vector with the integral unramified torus embedding. At $3$ there is a unique trivial toric line on the division representation and it is the same in both tests, since $-2$ is a square in $\mathbf Q_3$. At $5$ the torus is the unramified quadratic field and the unramified character $\chi_5$ is trivial on its norms. Take the unique trivial toric line there. These one-dimensional compact-torus lines follow from the above sign and local multiplicity one; their projectors are actual Haar averages on a fixed open-level realization. The unitary bad representations are constant as $6\mid n$ varies: the unit characters have exponent dividing six, the inert uniformizers can be chosen rational, and at $3$ the ratio of a chosen $\sqrt{-3}$ to its conjugate has order two.

At $2$ this is exactly the unramified quadratic torus in the depth-zero compact induction of the sign character of $\mathrm{GL}_2(\mathbf F_2)$. Its trivial line is at the fixed vertex. Its $\chi_2\circ N$ line has conductor three and is on the six vertices of distance two. These are one torus orbit. At a vertex of that sphere the sign of the permutation of the two outgoing edges equals the character of its stabilizer: the quotient of the principal unit stabilizers of depths two and three has order two and acts by switching these edges, and the residue trace makes the pullback of $\chi_2$ nontrivial on this same quotient. Hence a normalized reference vector has absolute coefficient $1/\sqrt6$ at each of the six vertices. Move a chosen one of them to the center by a fixed dyadic matrix, apply the trivial-line projector and take the identity at $3,5$. This gives a rational operator $A=P_T R(g_2)P_R$ with $A^*A=1/6$ on the reference line. Both old Haar projectors are normalized to mass one. One can take a common fixed open subgroup and its translates to express them by rational finite correspondences, as in [the original dyadic geodesic calculation](../notes/2026-12-09-a-single-real-quadratic-geodesic-and-a-rank-zero-normalization-for-the-native-ordinary-central-row.md).

At infinity the definite representation is the degree-$2n$ representation of $\mathrm{SU}_2$ with central determinant normalization. The compact torus has a unique zero-weight line; in split complex eigen-coordinates its invariant polynomial is proportional to $(XY)^n$. Use the same invariant vector and its Hermitian norm for both readings. It has a rational coefficient realization via the trace-zero generator $\sqrt{-3}$ in the harmonic tensors of $B^0$, or equivalently the polynomial $Q(v)^n$, $Q(v)=\det(v,\sqrt{-3}\,v)$ in a split column model. The change between this polynomial and the unit vector may depend on $n$ and is common to the two evaluations.

For the normalized Waldspurger formula, the spherical normalized factors are one. At each bad finite place the raw compact torus integrals on the selected eigenvectors equal the same torus volume, with Hermitian norms divided out. All the corresponding local base-change $L$-factors at $2,3,5$ are one: the two inducing characters over $K$ are ramified there, and for the $-2$ twist the new wild part at $2$ cannot cancel the original nontrivial tame cubic part; at $3,5$ the torus twist is trivial. The adjoint and quadratic-extension normalizations are identical. The compact archimedean integrals with the invariant vector agree. The global ratio of normalized Hermitian periods is thus $L_1(n)^2/L_6(n)^2$, including its cross-multiplied sense if a central value vanishes. See [Cai–Shu–Tian, §2, (2.1)](https://arxiv.org/pdf/1408.1733#page=13).

The field $K$ has class number one. On both vectors torus-unit integration at all finite places is exactly compensated by the specified character. The archimedean integrand is constant on its torus. Representatives for the remaining ideal classes consequently reduce to the identity. Thus the periods in the rational polynomial frame are the evaluations at the original CM class after the prescribed old projections, times the same nonzero Haar and infinity scalar. If a smaller fixed level is used these evaluations can be written as the finite sums of translates at the points above that class, with their rational stabilizer multiplicities. In particular the reference old character is retained when reducing to this class. Use the reference form for both functionals, applying $A$ to it for the target, or equivalently transferring the target evaluation by $A^*$. The definite quaternionic multiplicity-one line with the reference finite projectors is rational: the simultaneous kernels of the rational Hecke eigen-equations and finite projectors in the harmonic polynomial model give it over $\mathbf Q$. This proves (1) as an identity for signed ratios of actual rational evaluations. As a scale check, the modular-symbol formula in [the three real cycle pairs](../notes/2026-12-09-three-real-quadratic-cycle-pairs-and-rational-signed-roots-for-the-same-four-primitive-central-values.md) gives $L_1/L_6=24^{n+1/2}S_1/S_{24}$. Thus $L_1/(\sqrt6 L_6)=2\cdot24^n S_1/S_{24}$ is rational in precisely the orientation-free scale of (1).

## The two removed axes at the study prime

Write $\alpha$ for the ordinary weight-two root, $\alpha_n=\alpha^{2n+1}$, $\ell_n=\alpha_n/p^n$, and $s=n/(p-1)$ for the positive weights in the ordinary identity component. Let $\gamma=1+p$, $T_s=\gamma^s-1$ and $[u](T)=(1+T)^{e_p(u)}$ with $e_p(u)=\log_p(u^{p-1})/\log_p\gamma$. At the split torus $K_p$ choose integral eigen-coordinates, so that $Q$ is a unit times $XY$. Use $[Q(v)]$ on the primitive directions for which both coordinates are units, and zero elsewhere. The two excluded sets are the full residue discs about the original two axes. This is a bounded homogeneous test, with scalar change $[u]^2$ on $v\mapsto uv$. At the central CM point it is transported along with the point; its invariance under stabilizing old units uses the determinant-normalized coefficient system. The finite stabilizers can also be removed by a fixed neat cover and rational averaging. Apply the two actual finite projectors and $A^*$ as above. Call the resulting integral test columns $C_T(T)$ and $C_R(T)$, with the fixed finitely many old denominators excluded.

The integral ordinary generator $\Phi(T)$ exists on the definite algebra with this tame marking. Here the argument of the fixed-boundary calculation takes place entirely on a finite double-coset set, with no positive-dimensional chains. At Iwahori level its coefficient terms are finite sums, or finite stabilizer invariants, of disc measures over $\mathbf Z_p[[T]]$. The forward local maps on the Iwahori coordinate $(1,pz)$ have the form $z\mapsto b+pz$ with changes of integral Iwahori coordinates, and homogeneous unit multipliers. Their $h$-fold products map each disc to a single residue class modulo $p^h$. At the closed weight the scalar multipliers are one. Consequently the ordinary idempotent identifies the closed ordinary measure module with the ordinary part of the finite weight-two class functions by mass, since it kills every mass-zero measure on each chart. The integral ordinary module is a flat summand of the compact profree measure module and is finite by compact Nakayama. At algebraic weights, after inverting $p$ the moment map is onto the polynomial dual by Vandermonde and its ordinary kernel is zero by the same disc contraction with the degree-$2n$ denominator polynomial. This is the elementary definite-level comparison; the general definite control theorem at Eichler levels is [Longo–Vigni, §3](https://arxiv.org/pdf/1110.1977).

The fixed good tame Hecke operators separate the finitely many other original tame systems, including determinant characters, outside fixed congruence primes. The old Gram on the original system has diagonal $p+1$ and off-diagonal $a_p$, with unit determinant under $\alpha\not\equiv\pm1\bmod p$. The latter follows for large $p$ from the trace exclusion, the Hasse bound and rational three-torsion. At Iwahori level all $p$-new systems of weight two have $U_p^2=1$, so have disjoint residual support from $\bar\alpha$. The two $p$-old roots are distinct modulo $p$, and the marked ordinary component after the tame projector is therefore free of rank one over the weight ring. To see integral multiplicity here, the old inclusion splits on the selected tame system by its Gram, and the $p$-new direct factor on this residual support is empty; the finite module of class functions is torsion-free. The specialization of this line is the designated CM family, whose good eigenvalues have the residual weight-two traces. Normalize its weight-two measure by the outward rule $\mu_0(B(v_h))=\alpha^{-h}(F_0(v_h)-\alpha^{-1}F_0(v_{h-1}))$, using a fixed rational primitive spherical $F_0$ with the reference old marking. All operators on tests below are the transposes for this measure pairing; in particular the eigenvalue of the forward transpose $U$ is the same $\alpha$ at the closed weight.

At a classical weight the Iwahori ordinary edge, in determinant-normalized spherical coordinates, is proportional to $F(v_1)-\ell_n^{-1}F(o)$. The full root trace against the polynomial $Q^n$ is $(\ell_n-\ell_n^{-1})$ times the spherical period. For each of the two axial edges, translation is by a split torus uniformizer in one factor or the other. The determinant-normalized torus polynomial is fixed by it, including the factor $p^n$ in its unnormalized homogeneous action. Translation inside the *full* torus period thus multiplies by $\eta$ or $\eta^{-1}$, where $\eta=1$ in the target and $\eta=\chi(p)$ in the reference. Equivalently the two adjacent CM classes are obtained by the two principal primes above $p$; their old and infinite factors together give exactly these torus-character values. Subtracting the two axial edge readings from the complete root gives
$$
  \ell_n-\ell_n^{-1}-(\eta+\eta^{-1}-2\ell_n^{-1})
                   =\ell_n(1-\eta/\ell_n)(1-\eta^{-1}/\ell_n).       \tag{2}
$$
The edge normalization before this subtraction is the same for target and reference, since both are read on one finite eigenform line. At weight two the outward prescription multiplies the displayed edge vector by $\alpha^{-1}$. In particular, if $P_R=\langle F_0,C_R^{\rm sph}\rangle$ denotes the original fixed rational reference reading with the spherical CM class, the exact bottom denominator is
$$
           M_R=\langle\Phi(0),C_R(0)\rangle
                   =(1-\chi(p)/\alpha)^2 P_R.                       \tag{3}
$$
It is a unit after the fixed old exclusions. The target spherical reading $P_T$ is zero by (1) and the original central zero. With the two axial discs retained in (2) before subtraction, the resulting analytic ratio is
$$
 \mathscr D_p(T)=\frac{\langle\Phi(T),C_T(T)\rangle}
                      {\langle\Phi(T),C_R(T)\rangle}\in\mathbf Z_p[[T]],
 \qquad
 \mathscr D_p(T_s)=r_K(n)\,
           \frac{(1-p^n/\alpha_n)^2}{(1-\chi(p)p^n/\alpha_n)^2}.     \tag{4}
$$
The positive-weight Euler ratio in (4) and the weight-zero scalar (3) were calculated separately. Substituting $n=0$ in an analytic function $p^n$ is not part of the argument.

On $n=(p-1)p^m$, both positive-weight Euler factors are units. The ordinary CM comparison in the three-cycle source gives $v_p(L_1(n)/L_6(n))=v_p(A_{225}(n))$: equivalently multiply its two Hermitian comparisons with labels $5,30$ and take half the valuation. Their rank-zero comparison values are units in the common original frame. This valuation has growth $2m+O_p(1)$ exactly for finite usual $p$-primary group, and otherwise is at least $4(m+1)$ by the full Smith bound. In all cases the valuation is at least $2(m+1)$. Since $v_p(T_{p^m})=m+1$, a bounded power series with these values has
$$
 \mathscr D_p(0)=\mathscr D_p'(0)=0,\qquad
 [T^2]\mathscr D_p\ne0
    \quad\Longleftrightarrow\quad
        \Sha(E_{225}/\mathbf Q)[p^\infty]\ \text{is finite}.          \tag{5}
$$
A unit quadratic coefficient implies trivial usual primary group. These assertions concern the same original $p$ at both marks.

## Finite cancellation on the definite set modulo the study prime

Choose a rational polynomial $e$ in good, fixed, tame Hecke operators which acts as one on the original weight-two eigensystem and zero on the other systems in the fixed spherical-at-$p$ tame module. This polynomial is chosen before varying $p$, which avoids its Hecke indices and denominators. Include the fixed reference old projector throughout. At a weight other than zero the operator $e$ acts on the ordinary line by a power series whose augmentation is one. Write
$$
                  V=e(U^2-1),\qquad W=e(U^2-1)U^2.                  \tag{6}
$$
The actions in (6) retain the homogeneous unit-determinant-part factor for every correspondence, including the forward operator in its integral arithmetic normalization. On the CM line their constant eigenvalues are $v_0=\alpha^2-1$ and $w_0=(\alpha^2-1)\alpha^2$.

In each Iwahori chart, $C_T(0)$ is constant: the nonaxis mask either contains or excludes that full chart. Thus it belongs to the full finite-level space of scalar test functions at Iwahori level, before selecting an eigenvalue. We claim as an *exact vector identity*
$$
                              V(0)C_T(0)=0.                          \tag{7}
$$
Indeed $U^2-1$ kills the entire $p$-new part at weight two. On the old part, $e$ discards the other tame systems. The two degeneracies of the original spherical class pair with $C_T(0)$ by $(p-1)P_T$ and $(a_p-\eta-\eta^{-1})P_T$, respectively: for the first count all nonaxial directions, for the second sum the neighbor values and subtract the two torus directions. Here $\eta=1$ and $P_T=0$. The two degeneracies span that old space after the reference tame projector, so the test has zero projection there. This proves (7) over $\mathbf Q_p$ and hence on the integral finite test module.

Put $Z_1(T)=V(T)C_T(T)/T$. By (7) its coefficients on every chart are integral continuous power-series tests. At weight zero each is a finite sum of the shape $\sum_i b_i e_p(u_i(v))$ with rational $p$-integral coefficients, where $u_i$ is the unit value of a transported quadratic norm together with the determinant scale. A branch outside the original mask makes no contribution. Multiplication of the primitive representative $v$ by a scalar unit changes all terms by the same logarithm multiplied by their coefficient sum, which is zero on that chart by (7). In particular $Z_1(0)$ has weight zero and modulo $p$ depends only on $v\bmod p^2$, or $z\bmod p$ in the chart. Pairing with the ordinary generator and using (5) gives $\langle\Phi(0),Z_1(0)\rangle=0$.

The forward transpose on tests pulls back along the branch maps $z\mapsto b+pz$ with integral Iwahori changes of variables. Consequently $U(0)Z_1(0)$ modulo $p$ is **constant on every Iwahori chart**. On this finite scalar test space $e(U^2-1)U$ modulo $p$ has image in the original ordinary residual line. To verify the integral assertion, the other $p$-old systems and the $p$-new part are killed exactly over $\mathbf Q_p$ by the first two factors. The two degeneracies of the remaining tame system span a saturated summand by the unit Gram determinant; other residual tame systems were excluded. Inside it the nonordinary root $p/\alpha$ reduces to zero under the remaining $U$. The residual pairing on the ordinary test line with the normalized primitive $\Phi(0)$ is nonzero by the same saturated decomposition and duality of finite class functions and tests; stabilizer orders are fixed units. Since the actual pairing with $Z_1(0)$ is zero, the pairing remains zero after all three operations and the first forward step. This proves the second coefficientwise cancellation
$$
                              W(0)Z_1(0)\equiv0\bmod p.              \tag{8}
$$
Only (7) is asserted to be a characteristic-zero identity of full test columns.

Bars now denote reduction modulo $p$ with the full variable $T$ retained. Equations (7) and (8) make
$$
                  \mathcal L_{p,2}
       =\left.\frac{\overline{W(T)V(T)C_T(T)}}{T^2}\right|_{T=0}    \tag{9}
$$
an actual test on the finite set with projective functions on its local charts, independent of a weight derivative of any eigenform. Its finite expression is particularly simple. Expand the indicated fixed tame and forward correspondences in the order (6), keeping their entire matrices and the original mask. In a chart sum over every surviving branch, with its rational correspondence coefficient $b_i$ and its transported unit $u_i(v)$ as above. Its contribution to (9) is
$$
                  b_i {q_p(u_i(v))\choose 2},\qquad
                  q_p(u)=(u^{p-1}-1)/p\bmod p.                     \tag{10}
$$
This follows by taking the second coefficient of $[u_i]$. The scalar and linear coefficients of the full sum vanish modulo $p$, giving the scalar-unit invariance of (9) even though the individual terms in (10) depend on the chosen representative. For $v=v_*+pz\,v_*'$ in a standard chart and an integral unit quadratic $u_i(v)$, the linear coefficient in $z$ of $q_p(u_i(v))$ is $-\,d u_i(v_*)[v_*']/u_i(v_*)$. This is the binomial expansion modulo $p^2$; unit parts of determinant factors are kept in the constant coefficient. Thus on each chart (10) is a polynomial of degree at most two in its first digit. Applying one further forward transpose makes it constant modulo $p$, if desired, at the cost of multiplying the ordinary evaluation by $\bar\alpha$.

Pairing (9) with the outward weight-two measure gives the original second coefficient:
$$
             [T^2]\mathscr D_p\pmod p
                    =\frac{\langle\bar\mu_0,\mathcal L_{p,2}\rangle}
                            {\bar v_0\,\bar w_0\,\bar M_R}.          \tag{11}
$$
Indeed the original numerator is already divisible by $T^2$ by (5), so only the constant eigenvalues in (6) and the constant denominator (3) enter. The finite-depth pairing in (11) uses $\alpha^{-2}(F_0(v_2)-\alpha^{-1}F_0(v_1))$ on every depth-two direction with its actual fixed tame class. All projectors and every parent occur before pairing. Formula (11) does not identify the second coefficient with a square of an individual local Fermat quotient.

## The common pair of inert real readings

There is a compatibility beyond valuations on those good split study primes for which both $\mathbf Q(\sqrt5)$ and $\mathbf Q(\sqrt{30})$ are inert. Here $\epsilon_6(p)=+1$, so $\chi(p)=+1$ because $\epsilon_{-3}(p)=+1$. The quotient of positive-weight Euler factors in (4) is exactly one. Let $\mathscr H_5,\mathscr H_{30}$ be the signed integral real-geodesic ratios, with their actual fixed rational transfer scalars $\lambda_5,\lambda_{30}$. The two Hermitian identities for these ratios and (1) imply, on all common classical weights with nonzero reference readings,
$$
            \mathscr D_p(T_s)^2
              =\frac{(\mathscr H_5(T_s)\mathscr H_{30}(T_s))^2}
                             {6\lambda_5\lambda_{30}} .
$$
In particular this holds along the entire sequence $s=p^m$, on which the references are nonzero. The bounded power series are therefore equal after squaring, by accumulation at zero. The original principal ordinary CM factor is not identically zero, by the common integral-weight calibration in the [two-variable comparison](R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md) (or the nonvanishing on multiples of any given sixfold progression used there). Thus the product on the right is not identically zero. At any nonzero specialization in the sequence the signed ratio of these actual values is rational and has square $1/(6\lambda_5\lambda_{30})$. Fixing its sign by such a specialization gives a rational $c$; the integral-domain identity of the analytic functions gives
$$
    \mathscr D_p=c\,\mathscr H_5\mathscr H_{30},\qquad
    [T^2]\mathscr D_p=c\,\mathscr H_5'(0)\mathscr H_{30}'(0).        \tag{12}
$$
In fact the sign is common across these study primes for fixed choices of the three old transfers. For two such primes $p,p'$ take a classical index divisible by both $p-1$ and $p'-1$ with $L_1(n)\ne0$. The same inert calibration supplies it by taking the input multiplicity to be a multiple of both integers before multiplying by powers of the auxiliary inert prime. All three reference evaluations are nonzero there, since their ordinary denominators have unit augmentation and their classical trace factors are nonzero. The three classical signed evaluations at this one index are rational with the fixed orientations, so the two constants are equal. The sign here refers to the chosen real and definite old transfers. In particular one cannot choose the orientations separately at each weight in (12). This identifies one genuine finite-set quadratic test with the product of the two genuine projective real-cycle first derivatives at the same study prime. No separate nonzero residue in either of those cycles has been established across infinitely many study primes.

## 补证：Rotary symmetry and the original horizontal quadratic sphere

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md)。以下保留全部证明正文。

# The rotary symmetry and the single horizontal sphere for the definite quadratic coefficient

Let $B=K+jK$ with $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$ and $jz=\bar z j$. Use the signed definite target and reference of [the two marked CM sectors](../notes/2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md). In weight two these give fixed rational class functions $f_T=A f_R$ and $f_R$, with actual torus characters $\Omega_T=1$, $\Omega_R=\epsilon_{-2}\circ N_{K/\mathbf Q}$. Thus the norm square of the transfer on the reference is $1/6$. Write $\eta=\epsilon_{-2}$, $P_C=f_C(1)$ for the two fixed rational spherical CM-class readings in their shared Haar frame, and choose integral scalings outside a fixed finite set. Then $P_T=0$, $P_R\ne0$. Let $p$ be any sufficiently large split prime of $K$ with $a_p(E_{225})\ne-1$, and $\alpha$ its original ordinary unit root. All cohomology in the present horizontal calculation is degree zero on this definite algebra.

Take $\gamma=1+p$ and $e_p(t)=\log_p(t^{p-1})/\log_p\gamma$ for $t\in\mathbf Z_p^\times$. Use the variable $Y$ in which the local unit $t$ contributes $(1+Y)^{e_p(t)}$. This is an integral coordinate on the trivial tame component: on $1+p\mathbf Z_p$ the discrete index is multiplied by $p-1$, a unit. Put $\iota Y=(1+Y)^{-1}-1$. There are two actual weight-two theta measures $\Theta_T(Y),\Theta_R(Y)$. Write $\mathscr T_p=\Theta_T/\Theta_R$ and let $\mathscr D_p$ denote the varying-weight definite ratio of the source above, in the same numerical parameter. We prove the exact common-frame identity
$$
          \mathscr T_p(Y)^2=\mathscr D_p(Y)\mathscr D_p(\iota Y).      \tag{1}
$$
In particular
$$
    \big([Y^2]\mathscr T_p\big)^2=\big([Y^2]\mathscr D_p\big)^2 .
                                                                        \tag{2}
$$
The horizontal residue uses only one sphere, the fixed marked function $f_T$, and a square of the single Fermat quotient of its slope. There is no undetermined nonzero multiplier in (1) or (2).

## The two fixed class functions and the horizontal edges

At $p$ identify $K_p$ with the diagonal algebra. Choose the integral eigenbasis of the spherical lattice by taking one axis generator and its image under $j$. Then $j$ acts on slopes by $t\mapsto-1/t$ and fixes the root $o$. The good maximal orders can be chosen to contain both $\mathcal O_K$ and $j$: the order $\mathcal O_K+j\mathcal O_K$ has reduced discriminant three, by its trace pairing, and is maximal. At each good place $j$ preserves the chosen maximal-order spherical vector. At $2,3,5$ it normalizes the specified compact torus. The characters $1$ and $\Omega_R$, being norm characters, are conjugation-invariant. Consequently $R(j)$ at the three old places acts on each product of toric lines by a sign $s_C$: $j^2$ is rational central. These finite lines and these signs are fixed as $6\mid n$ varies in the unitary automorphic normalization.

Both signs are $+1$. For the reference use the nonzero untwisted-in-the-wild-variable torus period at weight two. Rational left translation by $j$, torus conjugation and the unchanged character require the product of its old and archimedean signs to be $+1$. At weight two the archimedean factor is trivial. For the target use a positive sixfold weight at which $L(f_{2n},n+1)\ne0$. Such a weight exists by the original inert calibration for the common central sequence in [the full two-variable comparison](R1553-the-full-augmentation-index-and-the-two-variable-native-condition.md). Its untwisted torus period on the designated target line is nonzero by the same compact-local Waldspurger formula as for the definite ratio. The archimedean polynomial $(XY)^n$ acquires $(-1)^n=1$ under $j$ in the determinant-normalized frame. This proves $s_T=+1$ on the same finite lines, independently of the central zero at weight two. The argument needs only the sign on the full product of the three old places.

Let $v_{h,c}$ represent $\mathbf Z_p(c,1)+p^h\mathbf Z_p^2$, with $c\in(\mathbf Z/p^h)^\times$, and take the actual old class at its other finite components. Define the mass on each such ball by
$$
     \mu_C(c+p^h\mathbf Z_p)=
       \alpha^{-h}\big(f_C(v_{h,c})-\alpha^{-1}f_C(v_{h-1,c})\big)
       \quad(h\ge1),\qquad v_{0,c}=o.                              \tag{3}
$$
The spherical adjacency and $a_p=\alpha+p/\alpha$ give the measure relation. Integrate $(1+Y)^{e_p(t)}$ on the units to define $\Theta_C$; it is a bounded integral power series. Each axial neighbor of $o$ acts on the marked CM class by $\Omega_{C,p}(p,1)^{\pm1}$: a principal generator of the corresponding prime above $p$ transports the neighbor to the same CM class and the full old toric eigencharacter supplies this scalar. Equivalently integrate the spherical vector over the class-number-one torus. Subtract the two axial balls from the full root mass $(1-\alpha^{-2})P_C$. This gives
$$
      \Theta_T(0)=0,\qquad
      \Theta_R(0)=(1-\eta(p)/\alpha)^2P_R=M_R\in\mathbf Z_p^\times. \tag{4}
$$
In particular the denominator for $\mathscr T_p$ is a unit on the ordinary disc. The congruence $\alpha\not\equiv\pm1\bmod p$ follows from the trace exclusion, splitness, rational three-torsion and Hasse's bound. The fixed exceptions also exclude divisors of $P_R$ and of the old rational normalizations.

Rational left translation by $j$ now acts on each ball of (3) with the sign $s_C=+1$ computed above, taking the parent along with it. Since $e_p(-1)=0$, both resulting measures are individually invariant under $\iota$. This includes the reference even when $\eta(p)=-1$. The target's constant and linear coefficients both vanish in characteristic zero. A change of eigenbasis scaling the slope by a unit translates the two measures by the same group-like factor, which cancels from their quotient.

## A common primitive Katz ratio in both comparisons

Here are the period and Artin conventions needed to compare a horizontal finite character with the vertical algebraic weights. Use one primitive Katz measure on $K$, on a single prime-to-$p$ modulus divisible by the two fixed conductors of $\psi=\psi_{225}$ and $\psi(\eta\circ N)$. No extra prime divisors are needed beyond $2,3,5$; in both characters the primitive local $L$-factors at these primes are one. At $2$ the reference's nontrivial wild twist retains the tame cubic part, and at $3,5$ its norm twist is trivial. A choice of smoothing is removed for both restrictions. Use the same CM elliptic curve, differential, additive character, complex period and ordinary formal parameter for this single Katz measure; only its input finite Hecke character is changed. Let $A_T$ and $A_R$ be its two restrictions to the anticyclotomic principal direction, with the respective two base CM characters. The ratio $a=A_T/A_R$ exists near augmentation with $A_R$ a unit for the primes considered. Indeed its bottom is a fixed nonzero algebraic central value in the common period frame times a unit ordinary formal period and $(1-\eta(p)/\alpha)^2$. The ramified-character specializations below can equivalently be compared by cross multiplication. On the integral Tate algebra the bottom unit gives the ratio on the full bounded disc. Periods may live in the usual extension of the unramified coefficient ring.

We give the two interpolation checks separately. For crystalline characters with the same infinity type the common-modulus formula has the same two period powers, gamma factor and discriminant factor; see [Bertolini–Darmon–Prasanna, Theorem 3.1.1 and (3.1.1)](https://dept.math.lsa.umich.edu/~kartikp/research/BDP5-hl.pdf#page=12). At $n=(p-1)s>0$ twisting the character by its anticyclotomic ratio to the $n$-th power gives the primitive classical central value $L(f_{2n}\otimes\eta_C,n+1)$, where $\eta_T=1,\eta_R=\eta$. In the CM normalization this is $L_K(\bar\psi(\bar\psi/\psi)^n(\eta_C\circ N),1)$; the conjugate ideal convention gives the same classical value. Via the inverse character at zero in Katz's formula, conjugate the ideals as needed. Both twists have the identical infinity type and the identical varying angular character. Their two unramified interpolation factors are precisely $(1-\eta_C(p)p^n/\alpha^{2n+1})^2$, as in the definite unit-sector calculation. The remaining terms cancel *exactly* in this quotient because the measure and both periods are common.

More explicitly, the class-number-one quotient of the two split local unit groups by rational units is parametrized by the ratio of their two coordinates. On a principal ideal generated by $b$ prime to the full modulus this records $b/\bar b$ or its inverse according to the Artin convention. The finite original unit factor of $\psi$ has order dividing six and is killed in its angle raised to $n$. Thus the arithmetic specialization uses the character $t^{(p-1)s}$ of this ratio or its inverse. There is no extra factor two from using a redundant norm-one representative. Choose this Artin direction in $a$ once; interchanging it throughout leaves (1) unchanged. With $Y_s=\gamma^s-1$, the preceding interpolation and the signed algebraic identity with squared overlap $1/6$ prove
$$
                   \mathscr D_p(Y_s)^2=\tfrac16 a(Y_s)^2.           \tag{5}
$$
The nonzero reference and the equality at $s=p^m\to0$ give the bounded series identity (5), with $Y_s$ replaced by $Y$. In the coefficient field extended by $\sqrt6$, the integral-domain identity says $\mathscr D_p=\pm a/\sqrt6$ with a single sign. The sign need not be fixed to take the inversion product. Choosing independent Néron periods for the two Katz restrictions without transporting them to this common CM frame would not give (5).

For a primitive wild character $\xi$ of conductor $p^h$, $h\ge2$, use the same coordinate $t$ in (3). The sum of $\xi$ over the children of any parent is zero. Thus its moment is $\alpha^{-h}\sum_c\xi(c) f_C(v_{h,c})$. The counting sum divided by $\varphi(p^h)$ is the toric period of the vector translated to $v_{h,1}$, in the same Haar normalization for target and reference. Class number one identifies the finite quotient with its local unit quotient. The wild character is trivial on the diagonal $\mu_6$; its old components are unramified, trivial on rational uniformizers, and also trivial on the ramified ternary uniformizer $\sqrt{-3}$ because its square is rational and the character has odd order. Thus the actual compact old toric integrals are unchanged at both markings.

Apply the bilinearized Waldspurger formula with one fixed weight-two automorphic vector $f_R$ and its translate-projection $f_T=A f_R$. The ratio of their Hermitian norms is $1/6$. At $p$ the full split-torus integral and its dual have product $p^h/\varphi(p^h)^2$, with the $\Omega_{C,p}$ values on the two inverse uniformizers cancelling. This follows directly on writing the translated spherical Whittaker function as $\psi_p(u)W^0(\operatorname{diag}(p^h u,1))$: only $v_p(u)=-h$ contributes and there $W^0$ is one. The two counting measures remove the two denominators and the two outward factors multiply by $\alpha^{-2h}$. The resulting factor $p^h\alpha^{-2h}$ is the same at the two markings. Away from $p$ and the three old places all the normalized unramified factors are one. The period, Haar and norm factors in this comparison are therefore exactly those already paid in the fixed-weight spherical comparison. The complex product at $C$ is $L_K(\bar\psi(\eta_C\circ N)\xi,1)L_K(\bar\psi(\eta_C\circ N)\xi^{-1},1)$ after conjugation of ideals in the second base-change constituent.

For the Katz values at these primitive twists, the formula with its local epsilon factor is [Ferrara, Theorem 5.3, (11)](https://mathweb.ucsd.edu/~jferrara/pAdicStarkRankOne.pdf#page=23). At each of the two inverse characters the unramified change from the base target to reference contributes $\eta(p)^{\pm h}$ to the local Gauss factor; their product is one since $\eta(p)^2=1$. The same fixed local additive character is used throughout. Changes by a unit in that character cancel between the character and its inverse or between the two markings. All other constants, including the common period powers at fixed weight, cancel exactly as before. For the full conductor-counting check see also [the original split sphere computation, (5)–(7)](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). This proves
$$
  \mathscr T_p(\xi)\mathscr T_p(\xi^{-1})
                     =\tfrac16 a(\xi)a(\xi^{-1})                    \tag{6}
$$
in the coordinate of these characters. One may first cross multiply the reference transforms in this identity. Both measures are bounded and the reference denominators have unit augmentation. Agreement at every sufficiently deep finite character implies agreement of the full bounded series: Fourier inversion gives on a fixed ancestor ball equal masses on all of its descendants after all high-conductor coefficients vanish, and boundedness forces that ancestor mass to be zero. This argument applies to the difference of the cross products. It does not require accumulation of the finite characters inside the open disc.

Finally $\mathscr T_p=\mathscr T_p\circ\iota$ by the rational normalizer. Multiplying the two versions of (5) at $Y$ and $\iota Y$ with their common sign, then using (6), proves (1). Taking the fourth coefficient proves (2), since $\mathscr D_p(0)=\mathscr D_p'(0)=0$ and $\iota Y=-Y+O(Y^2)$. In particular the unit status of the second coefficient is identical for these two definite readings with their original rational normalizations. This comparison also works when the second coefficients vanish in characteristic zero.

## A single finite sphere in the original weight-two class function

Write $q_p(u)=(u^{p-1}-1)/p\bmod p$ for a $p$-adic unit. Since the reference mass is (4) and the target has zero mass and first coefficient, the second coefficient of $\mathscr T_p$ modulo $p$ is $1/M_R$ times that of $\Theta_T$. In $\Theta_T$ this last coefficient is the integral of $\binom{e_p(t)}2$. The exact vanishing of the first moment allows its replacement by $e_p(t)^2/2$. Modulo $p$ this test depends only on $t\bmod p^2$. Substituting (3) gives
$$
     [Y^2]\mathscr T_p\equiv
       \frac{1}{2\alpha^2 M_R}
          \sum_{c\in(\mathbf Z/p^2)^\times}
                        q_p(c)^2 f_T(v_{2,c})\pmod p.                \tag{7}
$$
Indeed on the children $c=a+pb$ of a fixed $a\bmod p$, the Fermat quotients are $q_p(a)-b/a$ modulo $p$. Their squares sum to zero in $\mathbf F_p$ for $p>3$. Hence the parent term cancels **after** summation in this reduction; it was present in the original measure and need not cancel at higher precision. No weight derivative of $f_T$ or residual evaluation of any other tame eigenform enters (7).

A nonzero residue in (7) implies $\Sha(E_{225}/\mathbf Q)[p^\infty]=0$ by (2) and the original integral Smith bound. Its characteristic-zero version, the full integral of $e_p(t)^2$ with the normalization above, is nonzero exactly when the usual primary group is finite. On the simultaneous inert-real class of $\mathbf Q(\sqrt5),\mathbf Q(\sqrt{30})$, (2) and the definite-real factorization also identify the square of this horizontal normalized integral with the square of the fixed rational constant times the product of the two projective real-cycle first derivatives. These consequences leave open a lower bound on the number of primes for which the signed finite sum, or its full integral, is nonzero.

## The ordinary elliptic Stark determinant for the four specified twists

There is a representation-theoretic restriction on seeking an independent nonzero logarithm from the elementary elliptic Stark determinant here. Suppose irreducible two-dimensional finite-image representations belonging to odd weight-one forms realize these *four one-dimensional quadratic constituents* in their tensor product, allowing any constituent to be multiplied by the quadratic self-twist $\epsilon_{-3}$ of the weight-two CM form. A one-dimensional constituent forces the second representation to be the dual of the first, up to that character. Dividing out the common twist, the tensor is an endomorphism representation. Its four distinct characters form the group of quadratic self-twists of the two-dimensional representation, including the trivial character: each gives a nonzero intertwiner, and their products do likewise. Modulo $\epsilon_{-3}$ the three nonidentity characters must represent $5,6,30$. They cannot include $\epsilon_{-3}$ itself, since these are three distinct nontrivial cosets. The product condition and oddness leave the triples of quadratic parameters $(5,-2,-10)$, $(-15,6,-10)$ and $(-15,-2,30)$, up to squareclasses. Taking all three even would make complex conjugation act trivially on the endomorphism algebra and hence by a scalar on the odd representation. In particular the imaginary quadratic self-twists available in these three triples are $-2,-10,-15$, all ramified at some prime of $24300$.

The Mordell–Weil multiplicity two of this four-constituent tensor is entirely on the constituent giving $E_{225}$, up to that same self-twist. The other three constituent curves have rank zero. Each equivariant Mordell–Weil map therefore factors through the *same one-dimensional Artin quotient*. For any pair of such maps the matrix of their elliptic logarithms on the two local test vectors has rows proportional: evaluation on both vectors factors through the same linear form. Its determinant is zero even for two independent points in the rank-two constituent. This is the rank $(2,0)$ vanishing described explicitly in [Darmon–Lauder–Rotger, introduction and §5.5](https://web.mat.upc.edu/victor.rotger/docs/DLR1.pdf). It does not provide a nonzero multiple of (7). The generalized Kato class in the strict line is a different object; giving its proportionality to a prescribed Mordell–Weil generator would require additional arithmetic input.

## 补证：Three fixed horizontal shells and the actual holomorphic sphere reading

完整补证原稿见 [来源笔记](../notes/2026-12-09-three-fixed-horizontal-shells-and-a-two-coefficient-holomorphic-reading-of-the-original-definite-sphere.md)。以下保留全部证明正文。

# Three fixed horizontal shells and a two-coefficient holomorphic reading of the original definite sphere

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O_K=\mathbf Z[\omega]$, and $B=K+jK$ with $j^2=-1$, $ja=\bar a j$. Take the rational weight-two target vector $f=f_T$ of the [definite CM comparison](../notes/2026-12-09-a-definite-cm-point-and-the-quadratic-ordinary-coefficient-on-its-two-marked-sphere-sectors.md). Its character on the indicated $K^\times$ line is trivial at all old places $2,3,5$. For a split study prime $p$ use the marking $\pi\mid p$ and $\log_p p=0$. In the [rotary symmetry calculation](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md), the original degree-two horizontal coefficient reduces, after multiplication by the unit $2\alpha^2 M_R$, to
$$
 S_{p,2}=\sum_{u\in(\mathbf Z/p^2)^\times}q_p(u)^2 f(v_{2,u}),
 \qquad q_p(u)=(u^{p-1}-1)/p\bmod p .
$$
Here $\alpha$ is the ordinary root and $M_R$ the complete rank-zero reference mass. This applies at every sufficiently large split prime with $a_p(E_{225})\ne-1$. A nonzero $S_{p,2}$ implies finiteness of the usual $p$-primary Tate–Shafarevich group of $E_{225}:y^2=x^3+225$.

On a fixed full old ray $S_{p,2}$ is the sum of two ordinary-prime Fourier coefficients of a holomorphic cusp form of weight $4p-2$ at fixed level. Both come from the same finite table. For this table there are also three fixed good shell indices and three fixed finite readings whose second difference is a nonzero multiple of $\log_p(2)^2$ for every sufficiently large split prime. We construct them using fixed polynomial insertions and, separately, two line markings at one auxiliary prime. We compute the effect of forgetting the markings.

## The finite function on a maximal order

The order $\mathcal O=\mathcal O_K+j\mathcal O_K$ has reduced discriminant three: the two trace-pairing blocks are orthogonal and have determinants of absolute value three. The algebra is ramified at three and infinity, so this order is maximal. It is norm Euclidean on both sides: approximate each complex coordinate by its nearest hexagonal lattice point, with squared error at most $1/3$ per coordinate. Division of a rational quaternion on either side gives a remainder of smaller norm. Thus every right ideal is principal. The norm is $Na+Nb$ for $q=a+jb$, and the twelve units are $\mu_6$ and $j\mu_6$.

Define $W(a,b)=f(q_{\rm old}^{-1})$ if the reduced norm is a unit at two, three and five, and put $W=0$ otherwise. Only the three old components are inserted. This is a function on the residues of $a,b$ modulo one fixed integer $D$ supported on $2,3,5$: the unit locus is clopen, inversion there is continuous and fixed normal congruences preserve the evaluation. The finitely many rational values have fixed denominators. At two the centered target transforms on the maximal compact by the sign of reduction in $\mathrm{GL}_2(\mathbf F_2)$. Thus the dependence on a unit matrix there is already through its reduction modulo two.

The table is invariant under independent rotations $(a,b)\mapsto(ua,vb)$, $u,v\in\mu_6$, simultaneous conjugation, and interchange. Left and right multiplication by a rational unit of $K$ give rotations $(u,\bar u)$ and $(u,u)$. In the old argument one action uses the trivial right target character, and the other uses rational left invariance, sphericality at the other finite places and the weight-two trivial infinity component. These rotations generate the subgroup $u/v\in\mu_3$. Conjugation by the rational $\delta$ gives $(a,b)\mapsto(a,-b)$. Its right torus character is one also on the ramified uniformizer at three, and it is a unit away from the old places. Thus it supplies the missing coset. Conjugation and multiplication by $j$ give the other symmetries: the global right old normalizer eigenvalue of $f$ is $+1$ by the rotary symmetry calculation.

At the split study prime identify $\mathcal O_p=M_2(\mathbf Z_p)$ in torus coordinates by
$$
             q\longmapsto\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix}.
$$
Every primitive cyclic lattice of index $p^h$ in $\mathbf Z_p^2$ is the image of one such generator of reduced norm $p^h$, unique up to a right unit. Indeed, take the right ideal prescribed by the image lattice at $p$ and the full order elsewhere, then apply principality. Rational left invariance evaluates the original $f$ on its lattice by $W(a,b)$. This fixes the direction of the matrix and the factor twelve below.

## The holomorphic reading at the study prime

For this formula take a split prime $p=\pi\bar\pi$ with generator $\pi\equiv1\bmod D$, increased to cover all old normal congruences if necessary. These degree-one prime ideals form a positive-density ray; one can also include the CM conductor so that the rational Frobenius trace is $2$ modulo a fixed old divisor larger than three, ensuring $a_p\ne-1$. Set $k=p-1$. For $l\ge0$ put
$$
 \begin{split}
 P_k(a,b)&=a^k b^k(a^k-b^k)^2,\\
 F_{p,l}(Q)&=p^{-2}\sum_{a,b\in\mathcal O_K}
                W(a,b)(ab)^{6l}P_k(a,b)Q^{Na+Nb}.
 \end{split}                                                        \tag{1}
$$
The degree-one coefficient is zero. These are holomorphic harmonic polynomials in two complex coordinates of degree $4k+12l$. Their quaternary theta series are cusp forms of weight $2+4k+12l$ on a congruence group of fixed level. Indeed, separate the residue classes of the fixed lattice. Poisson summation at inversion transforms the Gaussian times a harmonic polynomial into the Gaussian times that polynomial with the factor of its degree. Translation acts by the quadratic form on the finite dual lattice quotient. The resulting discriminant-form action is trivial on a fixed principal group, independently of $k,l$. Every transformed coset combination has zero constant term since the harmonic polynomial has positive degree. See the [weighted theta transformation](https://people.math.harvard.edu/~elkies/M272.19/oct16.pdf). Equivalently, use the product of two binary CM theta series with exponents $(3k+6l,k+6l),(2k+6l,2k+6l),(k+6l,3k+6l)$, coefficients $1,-2,1$, and exactly the same residue matrix $W$ in all three products.

The coefficients of (1) are integral at both markings above $p$. At the chosen marking, if $a,b$ are units then each $k$th power is one modulo $p$, and the difference square supplies the two factors. If either is a nonunit its prefactor supplies at least $k$ factors. The other marking follows by conjugation. On two units, $P_k/p^2$ reduces to $(q_p(a)-q_p(b))^2$.

The original sphere satisfies
$$
             12 S_{p,2}\equiv [Q^{p^2}]F_{p,0}+[Q^p]F_{p,0}\pmod p .   \tag{2}
$$
In the norm-$p^2$ shell a multiple of the rational $p$ contributes zero. If the first column is primitive, it generates the image line modulo $p^2$. The divided polynomial evaluates its squared logarithmic residue on a unit slope and gives zero on either axial reduction. The missing case has first column zero modulo $p$. These generators are precisely $q=q'\pi$ with $q'\in\mathcal O$ of norm $p$, since the same $\pi$ divides both $a,b$. The second column is now $\bar\pi(-\bar b',\bar a')$; the common factor is a unit. Its squared logarithmic residue, including the mask, is $P_k(\bar a',\bar b')/p^2\bmod p$. If both columns had vanished, this lower reading is zero as required. The full ray ensures $W(q'\pi)=W(q')$. Simultaneous conjugation of the lower shell gives the second Fourier coefficient of (2). If desired take $p$ trivial on the finite coefficient level as well. In the usual good Hecke normalization, the right side is $[Q^1]T_p(T_p+1)F_{p,0}$, since the extra $p^{4k+1}[Q^1]F_{p,0}$ vanishes.

## Isolating a primitive coordinate product on three fixed shells

There is an old unit residue pair with $W\ne0$. To see this for the target even though $f(1)=0$, fix one sufficiently large ordinary prime of the preceding ray. The horizontal ratio squared is the product of two nonzero vertical measures in opposite directions by the rotary symmetry comparison. The vertical nonvanishing follows from positive arithmetic specialization there. Hence $f$ has a nonzero value on some finite unit-sphere vertex or a parent. Its generator has old-unit norm. Exactly one of its coordinates is even, as the norm of a nonzero residue in $\mathbf F_4$ equals one in $\mathbf F_2$. After interchange choose the first coordinate even.

Fix a nonzero element $b$ realizing the second old residue. Prescribe a finite valuation of the first coordinate at each old place consistent with its residue. Put $A=2^{d_2}\delta^{d_3}5^{d_5}$ with these valuations, $d_2>0$. Choose $a=A\lambda$ with $\lambda$ a principal generator of arbitrarily large prime norm so as to attain the prescribed first residue. Indeed, wherever it is nonzero modulo the relevant prime power, dividing the congruence by $A$ prescribes an invertible class of $\lambda$ at the remaining precision. In a zero class choose the valuation of $A$ at least the required depth. Apply the prime theorem in ray classes with class number one, excluding divisors of $2A b$. Degree-two primes have density zero. Every element of norm $NA$ is associated to $A$, because two, three and five have only one prime above them in $K$.

Take $h>0$ with $2^h\equiv1$ on the old congruences at three and five. Set
$$
 a_i=2^{hi}a,\qquad n_i=Na_i+Nb,\qquad w_*=W(a,b)\ne0,\qquad 0\le i\le2.
$$
All first coordinates remain even, so the three dyadic reductions are identical. It follows that $W(a_i,b)=w_*$ and the $n_i$ are prime to $30$. Take $N\lambda>Nb$ and $Na_i>Nb$ for all $i$.

On the shell of reduced norm $n_i$ the equation
$$
                      (a'b')^6=(a_i b)^6                             \tag{3}
$$
has precisely 72 solutions: the independent unit rotations of $(a_i,b)$ and their interchanges. Indeed (3) fixes $Na'Nb'$ and the shell fixes $Na'+Nb'$, so the two norms are the given unordered pair. Order them with the larger one first. The prime $\lambda$ dividing $a'b'$ cannot divide $b'$ of norm $Nb<N\lambda$. Then $a'/\lambda$ has norm $N(2^{hi}A)$ and is associated to $2^{hi}A$. Equation (3) implies that $b'$ is associated to $b$. All 72 solutions have the same $W$ and the two large-coordinate choices are disjoint.

Choose the fixed Lagrange polynomial $U_i(X)\in K[X]$ equal to one at $(a_i b)^6$ and zero at all other distinct values of $(a'b')^6$ on that shell. Write $F_{p,U}=\sum_l u_l F_{p,l}$ for $U=\sum_l u_l X^l$. Its terms have the explicit weights $2+4k+12l$ and fixed level. For all sufficiently large split primes, away from the fixed denominators, (3) gives
$$
   [Q^{n_i}]F_{p,U_i}=72w_* P_k(a_i,b)/p^2
                         \equiv72w_* q_p(a_i/b)^2\pmod p .             \tag{4}
$$
The equality is exact in characteristic zero by $6\mid k$ and interchange symmetry. With $\Delta_i^2 c_i=c_2-2c_1+c_0$ this gives
$$
      (72w_*)^{-1}\Delta_i^2[Q^{n_i}]F_{p,U_i}
                  \equiv2h^2q_p(2)^2\bmod p .                        \tag{5}
$$
The ray restriction was needed in (2) and is unnecessary in (4) and (5).

There is an exact logarithmic reading at every sufficiently large split $p$. In the $n_i$ shell take the second derivative at zero in $s$ of the finite sum of $\langle a'/b'\rangle^s$ on the two $\pi$-unit coordinates with weight $W(a',b')U_i((a'b')^6)$. Denote it by $L_{p,i}$. This uses the physical split embedding; changing the order of the two entries negates their logarithm and therefore fixes its square. The rotations have zero logarithm. Thus
$$
  L_{p,i}=72w_*\log_p(a_i/b)^2,\qquad
     (72w_*)^{-1}\Delta_i^2 L_{p,i}=2h^2\log_p(2)^2\ne0 .             \tag{6}
$$
The exact nonzero assertion uses that two is a $p$-adic unit of infinite multiplicative order. The residue of $(p-1)\log_p(t)/p$ is $q_p(t)$ on units. No assertion about the simultaneous residue of (5) and the splitting of $p$ is needed in (6).

## Fixed auxiliary markings in weight two

One can also extract the terms of (6) at weight two without any radial polynomial insertion. Choose a sufficiently large good auxiliary rational prime $\ell$ outside $n_0 n_1 n_2$, with an integral splitting $\mathcal O_\ell=M_2(\mathbf Z_\ell)$. Two matrices on the same shell acting identically in the projective group in characteristic zero differ only by sign: their ratio is central and rational, with reduced norm one. Exclude finitely many primes so that projectively distinct matrices on each shell remain distinct modulo $\ell$. Any pair then agrees at at most two points of $\mathbf P^1(\mathbf F_\ell)$. Choose one $x$ outside all these finite sets on the three shells, taking $\ell$ sufficiently large in advance. With $q_i=a_i+jb$ and $y_i=q_i x$, the incidence function
$$
       M_i(q)=\mathbf1_{q x=y_i\ {\rm in}\ \mathbf P^1(\mathbf F_\ell)}
$$
equals one precisely on the two generators $\pm q_i$ of its shell. Thus the complete shell sum with weight $W M_i$ has second principal logarithmic derivative $2w_*\log_p(a_i/b)^2$. Its second difference divided by $2w_*$ gives the right side of (6). These evaluations count generators, retaining the markings on both sides; division by twelve appropriate for the unmarked vertex sum of (2) is not used.

The masks occur in the actual unramified local representation $\pi_{225,\ell}$. In the compact model of its unitary principal series the level-one principal-congruence invariants on the maximal compact form the permutation space on $\mathbf P^1(\mathbf F_\ell)$. Use the probability inner product. For characteristic vectors $e_x,e_y$ of the two lines and $q$ of $\ell$-unit determinant,
$$
          (\ell+1)\langle\pi_{225,\ell}(q)e_x,e_y\rangle
                  =\mathbf1_{q x=y}.
$$
Use the permutation action in the same direction as the lattice image above, or equivalently the dual coefficient in the right-function convention. On forgetting either flag, decompose $e_x=(\ell+1)^{-1}\mathbf1+e_x^0$. Orthogonality gives the exact identity
$$
         \mathbf1_{q x=y}=(\ell+1)^{-1}
                 +(\ell+1)\langle\pi_{225,\ell}(q)e_x^0,e_y^0\rangle .
$$
The latter term belongs to the finite Steinberg summand and its mean in either flag is zero. Thus the independent nonzero (6) is now obtained at the cost of just one fixed auxiliary level and two markings. Its forgetful projection, and the original unmarked Fourier evaluation (2), retain different information. In particular membership of a kernel in a local representation does not assert that multiplying the complete quaternion sum by that kernel preserves its global $\pi_{225}$-isotypic projection. A nonvanishing transfer through that projection and the two moving indices in (2) remains open.


## 补证：The complete weight-two Hecke output and two split-axis markings

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-full-weight-two-projection-of-the-definite-theta-row-and-two-split-axis-markings.md)。以下保留全部证明正文。

# The full weight-two projection of the two Fourier coefficients and two split axis markings

Keep the rational target vector $f=f_T$ for $E:y^2=x^3+225$ on the definite algebra $B=K+jK$ of discriminant three, $K=\mathbf Q(\sqrt{-3})$, $j^2=-1$. We use the order $\mathcal O=\mathcal O_K+j\mathcal O_K$, the actual finite table $W(a,b)$, and $F=F_{p,0}$ of [the three fixed horizontal shells](../notes/2026-12-09-three-fixed-horizontal-shells-and-a-two-coefficient-holomorphic-reading-of-the-original-definite-sphere.md). Write $f_E(Q)=\sum a_n Q^n$ for the normalized weight-two newform. The measured scalar $S_{p,2}$ is the squared-Fermat-quotient sum of $f$ on the nonaxial depth-two sphere at $p$. The comparison with the original ordinary derivative, including its rank-zero reference unit, is in [the single horizontal sphere](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md).

We first identify the complete weight-two eigenform that occurs after the two study-prime Hecke operations. Then we isolate the nonzero fixed-shell logarithmic square using just split axes at two fixed auxiliary primes. Both markings preserve the compact torus characters. We compute their full local toric factors on the original unramified representation, including the action of a torus uniformizer.

## The complete Fourier expansion

Take $p=\pi\bar\pi$ sufficiently large on the full old ray of the preceding paper. Enlarge the fixed ray so that $p$ acts trivially on the principal level of the theta series. Put $k=p-1$,
$$
     F=p^{-2}\sum_{a,b}W(a,b)a^k b^k(a^k-b^k)^2 Q^{Na+Nb}.
$$
It is integral at $p$ and has weight $2+4k$. Its full $q$-expansion satisfies
$$
               T_p(T_p+1)\bar F
                 =12 S_{p,2}\,{\rm Ha}^4\, \bar f_E^{(30)} .          \tag{1}
$$
The bar means reduction at the marked prime, $\mathrm{Ha}$ is the Hasse invariant of weight $p-1$ with $q$-expansion one, and the superscript removes coefficients of index divisible by $2,3,5$. The formula only needs the specified old-depleted form. In fact all three primitive Euler factors of $f_E$ at these bad primes are one. We compare forms on one common fixed level prime to $p$.

For $m$ coprime to $30p$ and $r\ge2$ consider all integral right ideals of norm $mp^r$ whose local quotient at $p$ is cyclic. Holding fixed the local vertex $v_r$, the sum of all other local choices acts on $f$ by $T_m$ at $v_r$. Indeed for $\ell^a\parallel m$ the allowed choices are all index-$\ell^a$ lattices, including central multiples. Their double cosets give the usual unramified $T_{\ell^a}$ in the arithmetic weight-two normalization. In particular at $a=2$ the classes are the primitive sphere and one central sublattice; the scalar action is $a_{\ell^2}=a_\ell^2-\ell$. The operators commute at distinct primes, and $T_m f=a_m f$. Each ideal has exactly twelve generators, by principality and the twelve right units. The resulting sum of their weights is $12 a_m f(v_r)$.

Let $S_r$ be the sum of $f(v_r)$ over unit-slope vertices of depth $r$, weighted by the square of $q_p$ of the slope modulo $p^2$. Thus $S_2=S_{p,2}$ in the residue field. The polynomial on the first column counts precisely the matrices with unit-slope primitive first column, evaluating the indicated weight mod $p$. The missing first columns have both coordinates divisible by $\pi$. Write their generators $q=q'\pi$, now of norm $mp^{r-1}$. The second column gives the same weight from the conjugate coordinates of $q'$, with its unit mask. The factor $\pi$ leaves the old table unchanged and simultaneous conjugation preserves $W$. If the matrix had been nonprimitive, no primitive unit-slope column contributes even in the lower term. This argument tracks the slope modulo $p^2$ since each primitive matrix with determinant divisible by $p^2$ has a unique cyclic image line modulo $p^2$. We obtain
$$
 [Q^{mp^r}]F+[Q^{mp^{r-1}}]F=12a_m S_r\quad\bmod p .               \tag{2}
$$

For the first outward step each depth-two vertex contributes $a_p f(v_2)-f(v_1)$ from its children. At a fixed first-sphere unit parent the values $q_p(u+pj)=q_p(u)-j/u$ run through the full residue field; their squares sum to zero. Hence $S_3=a_pS_2$ in that field. For later steps the weight is constant on all children of each vertex, so the incoming parent contribution, summed with its multiplicity, is $pS_{r-1}$. Consequently $S_{r+1}=a_pS_r-pS_{r-1}$ for $r\ge3$ before reduction with lifted residue weights, and $S_r=a_p^{r-2}S_2\bmod p$. Also $a_{p^d}\equiv a_p^d\bmod p$ in weight two. In weight $2+4k$ the terms with a divisible-index parent in the good $T_p$ Fourier formula contain $p^{1+4k}$ and disappear modulo $p$. Substituting $r=d+2$ in (2) proves (1) at every $mp^d$. At indices sharing a prime with $30$, both operands on the left vanish by the old support and the right vanishes by depletion. This proves the complete expansion. In particular, when the original usual primary group is infinite the whole integral reduction $\bar F$ is killed by $T_p(T_p+1)$ on this ray. This assertion concerns the divided form whose Fourier coefficients use $W$; omitting $p^{-2}$ changes the test.

## Three fixed coefficients with compact torus character unchanged

At every old place the local $j_v$ preserves the one-dimensional target torus-invariant line, since it normalizes $K_v$ and the character is trivial. Its square is central, so the scalar is $+1$ or $-1$. It follows that, starting with any old-unit class with nonzero $W$, one may interchange the two coordinates separately at each old place, up to units, signs or simultaneous conjugation as dictated by left multiplication by $j_v$. Its old argument then changes by right action on that local line and stays nonzero. The norm is a unit, so at least one coordinate is a unit at each old place. Take the first coordinate to be a unit at all three. Locally multiplying the quaternion on the left by its first coordinate's inverse in $K_v^\times$ then sets that coordinate to one without changing the new nonzero value. At two the second coordinate is even. This gives an old residue prescription $(1,b_0)$ of nonzero value.

Choose an ideal-power product $B_0=2^{d_2}\delta^{d_3}5^{d_5}$ with valuations consistent with this prescription for $b_0$ and $d_2>0$. Take $b=B_0\beta$, where $\beta$ is a principal prime generator in the ray class that realizes the prescribed residues, exactly as for the large-coordinate prime in the preceding proof. Let $\ell_2=N\beta$ be good and split. Choose $h>0$ with $2^h\equiv1$ at the two odd old congruences, and set $b_i=2^{hi}b$ for $0\le i\le2$. Choose a second degree-one principal prime $\lambda$ on the full old ray, with $\ell_1=N\lambda>\max_i N b_i$. The three shells
$$
             q_i=\lambda+jb_i,\qquad n_i=\ell_1+N b_i
$$
are coprime to $30\ell_1\ell_2$. Their common old value $w_*=W(\lambda,b_i)\ne0$: at two they have the same reduction as $(1,b_0)$, and the other old markings were preserved.

Use the chosen split matrix
$$
     \begin{pmatrix}a'&-\bar b'\\b'&\bar a'\end{pmatrix}
$$
at both $\lambda$ and $\beta$, with $\infty$ the first column axis and zero the second. For $q'=a'+jb'$ insert the same two masks on the three shells:
$$
      M(q')=\mathbf1_{q'\infty=0\ (\bmod\lambda)}
                         \mathbf1_{q'\infty=\infty\ (\bmod\beta)} .    \tag{3}
$$
They are respectively the conditions $\lambda\mid a'$ and $\beta\mid b'$, as the determinant is a unit at both places. On the nonaxis part of $n_i$ the first condition gives $Na'=\ell_1$, because $\ell_1\mid Na'$ and $\ell_1<n_i<2\ell_1$. Thus $a'=u\lambda$ and $Nb'=Nb_i$. The second condition gives $N(b'/\beta)=N(2^{hi} B_0)$, whose rational prime factors have unique primes above them in $K$. Therefore $b'=v b_i$, $u,v\in\mu_6$. All 36 possibilities occur with the same $w_*$. Terms with zero quaternion coordinate have no unit angular read; they also have zero target old value.

For every sufficiently large good split study prime, form the finite sum on the $i$th shell with joint weight $WM$ and insert $\langle a'/b'\rangle^s$ on the two $\pi$-unit coordinates. Its second derivative $L_i$ at zero then satisfies
$$
 L_i=36w_*\log_p(\lambda/b_i)^2,\qquad
     (L_2-2L_1+L_0)/(36w_*)=2h^2\log_p(2)^2\ne0 .                   \tag{4}
$$
This is a generator sum, as opposed to the unmarked vertex sum in (1). The two axes in (3) are fixed by both compact copies of the split torus. In particular their insertion introduces no nontrivial compact toric character, no increasing auxiliary level as $p$ varies, and no change in the weight-two logarithmic read. The mod-$p$ version after converting the divided logarithms to Fermat quotients reads $2h^2q_p(2)^2$.

## The full split toric functional at either marking

Here is the valuation-direction calculation at either $\ell=\ell_1,\ell_2$. Let $A,B$ denote the unitary Satake parameters of $\pi_{225,\ell}$, with $AB=1$ and $(A+B)\sqrt\ell=a_\ell$. Use its normalized unitary principal series, spherical vector $v=1$ in the compact model, and probability inner product on the maximal compact. Its invariants of principal level one form the permutation representation on $\mathbf P^1(\mathbf F_\ell)$. Write $e_x$ for the characteristic vector at an axis, so the $\ell$-integral automorphism $q$ has $(\ell+1)\langle\pi(q)e_x,e_y\rangle=\mathbf1_{qx=y}$. The dual model may be used to identify column lines from the row realization of the induced representation.

Associate to the two special vectors the two diagonal uniformizers $t_x$, interchanged by the integral Weyl element; the naming of $t_x$ follows the action on the chosen compact model. Then
$$
 R(t_x)v=\frac A{\sqrt\ell}\,v+
             \left(B\sqrt\ell-\frac A{\sqrt\ell}\right)e_x .          \tag{5}
$$
For example with $t_x=\operatorname{diag}(\ell,1)$ in the bottom-row realization, the bottom row of $k t_x$ has unit content except when the second entry of the bottom row of $k$ is zero modulo $\ell$. On that single line it has content $\ell$. Normalized induction gives the two displayed values by the diagonal part of the Iwasawa decomposition. Integral Weyl conjugation handles the other axis. Temperedness ensures the denominator in (5) is nonzero.

Let a full local toric functional have eigenvalue $\theta(t_x)$ on $R(t_x)$. For an unramified character the values at the two axes are mutual inverses. On the dual functional the eigenvalues are reciprocal. Evaluating (5) gives the ratio
$$
       \frac{L_\theta(e_x)}{L_\theta(v)}
           =\frac{\theta(t_x)-A/\sqrt\ell}{B\sqrt\ell-A/\sqrt\ell}.    \tag{6}
$$
Equivalently this is an identity without division after cross-multiplication. In particular it does not use invariance of $e_x$ under a uniformizer. At the trivial full character the spherical toric integral is nonzero: the unramified local Waldspurger factor has nonzero local Euler factors; equivalently summing the absolutely convergent spherical diagonal matrix coefficient along the apartment gives the same value. Pairing (6) with its contragredient, interchanging $A,B$, shows that the complete normalized local bilinear factor of **either** choice of input and output axes is
$$
 \frac{(\ell+1)(1-A/\sqrt\ell)(1-B/\sqrt\ell)}
 {(B\sqrt\ell-A/\sqrt\ell)(A\sqrt\ell-B/\sqrt\ell)}
               =\frac{\ell+1}{\ell+1+a_\ell}.                        \tag{7}
$$
It is a fixed positive rational number by Hasse's bound and a unit outside finitely many study primes. At a pure study-prime character, the unramified eigenvalues in (6) are retained. These formulas give the local toric contribution after passage to the original global representation. The finite products of local incidence functions in (3), inserted in a complete raw shell, still require the global isotypic projection. Formula (1) determines that projection after the stated two Hecke operations for the unmarked form. An implication from (4) at the three fixed indices to a nonzero unmarked scalar in (1) has not been established.
