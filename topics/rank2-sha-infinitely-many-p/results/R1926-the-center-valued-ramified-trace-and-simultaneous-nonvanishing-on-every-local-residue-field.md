# R1926 — The center-valued ramified trace and simultaneous nonvanishing on every local residue field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-center-valued-ramified-trace-and-simultaneous-nonvanishing-on-every-local-residue-field.md)。以下保留全部证明正文。

# The center-valued ramified trace and simultaneous nonvanishing on every local residue field

Use [the full-degree trace and the exclusion of distinct principal series](../notes/2026-12-11-the-full-degree-ramified-trace-its-local-cocycle-and-exclusion-of-every-distinct-principal-series.md), especially (2), (5), (10) and Section 5 there. We keep the prime $p>11$, $k=\overline{\mathbf F}_p$, $G=\mathrm{GL}_2(\mathbf F_q)$, the nonsplit torus $T=\mathbf F_{q^2}^\times$, the additive logarithm $\ell$ modulo rational scalars, and the hypotheses on $w,q,m$. Write $F_T(t)=t^q$ on $T$, extended linearly on its group algebra. In group algebras brackets denote a group basis element. Put
$$
                    e_-=\frac{1-[-1]}2,\qquad
                    A=(e_- k[T])^{F_T}.
$$
An element of $A$ has degree $u\in\mathbf F_q^\times$ if supported on torus elements of norm $u$. We use this multiplicative grading and write $A[u]$ for each homogeneous piece. The projector $e_*$ of the preceding calculation selects the odd central subspace after deleting all distinct principal series. The center of $e_*k[G]$ identifies with $A$.

Fix $\xi_*\in T$ of trace zero and put $d_*=\mathrm N\xi_*$. When $-w$ is nonsquare at $q$, take $\xi_*^2=-w$, so that $d_*=w$ in the residue field. Set $d=wm\bmod q$. We prove the following.

* There is a matrix $\mathcal D$ over $A$, independent of $m$, and a matrix $\mathcal B_m$ over $A$ representing the old change of basis, Frobenius and the full $m$ Hecke correspondence. With $C_m=\operatorname{tr}_A(\mathcal D\mathcal B_m)$ one has $C_m\in A[d_*/d]$ and
$$
       \boxed{\quad C_m=0
            \quad\Longleftrightarrow\quad
             \mathcal T(m,\xi)-\mathcal T(m,-\xi)=0
              \quad\text{for all nonsplit }\xi\text{ of norm }d .\quad}       \tag{1}
$$
This detects the full ring element, including nilpotents. In particular any nonzero $C_m$ forces a nonzero original ramified test under the descent hypotheses of the preceding calculation.
* At **every** residue field of $A$ the rank of $\mathcal D$ is at least the number of full old basis vertices at which the $q$ list of $f$ is nonconstant. On each such vertex its block even determines the list modulo constants in that residue field.

## 1. Matrix units and the center

Let $B$ stabilize the first standard line and let $D$ be its unipotent radical. In $\mathcal A=e_*k[G]$ there are no $D$ invariants by Section 5 of the preceding calculation, applied to the regular module. The idempotents for the nontrivial characters of $D$ thus sum to $e_*$ after projection. Diagonal matrices in $B$ conjugate them transitively. Using one fixed conjugator from the first to each of the others gives matrix units in $e_*k[B]$: if $e_1$ is the first projected idempotent and $b_i$ the conjugators, use $b_i e_1 b_j^{-1}$. The corner is commutative by the antidiagonal anti-involution proved there. Hence
$$
                  \mathcal A\simeq M_{q-1}(Z(\mathcal A)).          \tag{2}
$$

Write $S$ for the Sylow $p$ subgroup of $T$. The Brauer map on elements commuting with $S$ keeps the coefficients of $T$ and discards the others. Indeed $C_G(S)=T$ and in any product the other decompositions of a given element of $T$ occur in full $S$ orbits. This proves multiplicativity. On the center of $e_-k[G]$ its image is $A$: the nonsplit class sums project to $[t]+[t^q]$, and scalars project to themselves, followed by $e_-$.

Here is a dimension and kernel check. Fix an odd character $\omega$ of the scalar group $\mathbf F_q^\times$. Its center component has dimension $q$ before deleting principal series. Indeed the scalar orbits of conjugacy classes each give one dimension unless the stabilizer acts nontrivially under $\omega$. The scalar and nonscalar repeated-root classes give one each. The distinct split classes give $(q-3)/2$ by the eigenvalue ratio up to inversion excluding $1,-1$. The nonsplit classes give $(q-1)/2$ by the norm-one ratio up to inversion with these same exclusions. In either type the ratio $-1$ has stabilizer containing $-1$ and contributes zero. These counts use the full class sums as a basis, valid also in characteristic $p$.

The corresponding component of $A$ has dimension $(q+1)/2$: among the $q+1$ torus cosets modulo scalars, Frobenius pairs all but two, fixes the identity line, and acts by the sign $\omega(-1)$ on the trace-zero line. Equivalently, decompose $T=S\times T'$ with $T'$ of order prime to $p$. The characters of $T'$ extending $\omega$ are paired by Frobenius without fixed points, since a fixed character would be trivial on the prime-to-$p$ norm-one subgroup, which contains $-1$. Each pair gives a factor $k[S]$ of $A$, by reading either one of the two coordinates. In particular $A$ has no simple direct summand of dimension one, as $k[S]\simeq k[z]/z^{|S|}$ with $|S|\ge p$.

There are $(q-1)/2$ distinct principal series with this central character, all simple direct blocks from the preceding calculation. Their central idempotents must map to zero under the surjection to $A$, since each would otherwise give a one-dimensional direct summand. The dimensions now show that the remaining center maps isomorphically to $A$.

Use determinant degrees on $k[G]$. The projector $e_*$ has degree one, since it is invariant under all determinant twists, which permute the excluded odd principal series. The diagonal matrix units of (2) also have degree one, and opposite off-diagonal units have reciprocal degrees. Thus matrix trace in (2) preserves the grading: summing diagonal entries as central elements uses only projections and conjugation by these matrix units. The center isomorphism respects the grading because determinant on $T$ is norm.

## 2. The exact variation of the angular operator

Use $R_\xi(U,V)$ for (2) of the preceding calculation in the group algebra itself. For a nonsplit $\xi$ define
$$
                a_\xi=e_-\,\frac{[\xi]-[\xi^q]}{2[\xi_*]}
                                     \ \in A[d/d_*],
                     \qquad d=\mathrm N\xi .                        \tag{3}
$$
Here division by $[\xi_*]$ means group inversion. The numerator changes sign under Frobenius and $e_-[\xi_*^q]=-e_-[\xi_*]$. We claim the group algebra identity
$$
                     e_*R_\xi(U,V)=
                            a_\xi\,e_*R_{\xi_*}(U,V) .              \tag{4}
$$
The action on the right uses the center isomorphism just proved.

Fix one line $U_0$ stabilized by $B$. The assignment
$$
              \partial_\xi([h])=R_\xi(hU_0,U_0)[h]
$$
defines a derivation on $k[G]$ by the cocycle law. It kills $k[B]$, and it kills central idempotents by the product rule. Hence on (2) it acts entry by entry via its restriction to the center. To calculate this restriction put $\nabla([t])=\ell(t)[t]$ on $k[T]$. We show on the center that
$$
                \mathrm{Br}(\partial_\xi z)
                   =([\xi]-[\xi^q])\,\nabla(\mathrm{Br}(z)).        \tag{5}
$$

Let $s$ generate $S$ and set $a=\ell(s)([\xi]-[\xi^q])$. Outside $T$ the coefficients of $\partial_\xi([s])[s]^{-1}$ sum to zero on each $S$ conjugacy orbit by the telescoping in (4) of the preceding calculation. On $T$ they give $a$. The vectors of sum zero on each cyclic orbit are the image of one minus conjugation by $s$. Subtracting an inner derivation therefore gives $\partial_1$ with $\partial_1([s])=a[s]$. For $u\in T'$ the relation $us=su$ shows $\partial_1([u])$ commutes with $s$. Averaging the cocycle $\partial_1([u])[u]^{-1}$ over $T'$ gives an inner correction also commuting with $s$, since $|T'|$ is a unit. After this correction $\partial_2$ kills $k[T']$, keeps $\partial_2([s])=a[s]$, and on $k[T]$ equals $([\xi]-[\xi^q])\nabla$.

Neither correction changes the action on central elements. For an orbit sum outside $T$, represented by $g\notin T$, its derivative under $\partial_2$ is
$$
          \sum_{j=0}^{|S|-1}[s]^j
               \big(\partial_2([g])+j(a[g]-[g]a)\big)[s]^{-j}.
$$
The first term has zero projection to $T$ since each retained coefficient is repeated $|S|$ times. The commutator term has no support in $T$. This proves (5). On the odd center the reference multiplier is $2e_-[\xi_*]$, a unit of $e_-k[T]$. Thus (5) gives $\partial_\xi=a_\xi\partial_{\xi_*}$ on the retained center and hence on (2). Apply it to $e_*[h]$ and use additivity on pairs of lines to obtain (4).

## 3. Reading the full trace without a denominator divisible by $p$

Take one representative of each full old basis vertex $r=(X,e)$ and one reference $q$ basis $h_r$. The frame module $\mathcal V$ is free over $k[G]$ on $v_r=[X,e,h_r]$, since the full old bases remove all automorphisms. Write
$$
                Wv_r=\sum_s W_{rs}v_s,\qquad
                W=A_0 F T_m,\qquad W_{rs}\in k[G].
$$
The operator $W$ commutes with $G$. Under this convention a closing term $[g]$ of $W_{rr}$ corresponds to action $g^{-1}$ on the reference $q$ basis, so $W_{rr}$ is homogeneous of degree $d^{-1}$, $d=wm\bmod q$.

For $C_e$ the old marking define $f_r(L)=f((X,C_e)/h_r L)$. Use any reference line $V_r$ and put
$$
             F_{r,\xi}=\sum_L f_r(L)R_\xi(L,V_r)\in k[G].
$$
This is independent of the choice by (1) of the preceding calculation. In particular $F_{r,\xi}$ has degree $\mathrm N\xi$. Let $\tau$ be the identity coefficient on $k[G]$. For any central projector $e'$ the counting in the preceding trace gives
$$
 \operatorname{tr}_{\mathcal V}
      (e'R_\xi(U,V)W J_V D_U)
                  =(q-1)^2\sum_r\tau(e' F_{r,\xi}W_{rr}).           \tag{6}
$$
In fact the frame $[x]v_r$ uses basis $h_r x^{-1}$. The closing coefficient is read after conjugating the angular operator by $x^{-1}$, which replaces $U,V$ by $x^{-1}U,x^{-1}V$. The second of these is fixed by $J_V$, and for each other choice of the first there are $(q-1)^2$ frames. This proves (6) with no averaging over the whole group.

Now define
$$
             \mathcal D=\operatorname{diag}_r(e_* F_{r,\xi_*}),
                    \qquad \mathcal B_m=(e_* W_{rs})_{r,s}
$$
using (2) over $A$. On the retained algebra $\tau$ has the form $\Lambda\circ\operatorname{tr}_A$ for a linear form $\Lambda$ on $A$: it vanishes on off-diagonal units times the center and takes the same value on each diagonal unit times a given central element by cyclicity. Its multiplication pairing is perfect since the identity-coefficient pairing on the group algebra is perfect and distinct central summands are orthogonal. Hence $\Lambda$ also has perfect multiplication pairing on $A$, by matrix units. It is zero outside degree one. It follows that $A[u]$ and $A[u^{-1}]$ pair perfectly for every $u$.

The odd part of the scalar trace is obtained by taking half the difference for $\xi,-\xi$, since $R_{-\xi}=[-1]R_\xi$. Every excluded principal term vanishes by (10) of the preceding calculation. Therefore (4), (6), and the normalization there yield
$$
         \frac{\mathcal T(m,\xi)-\mathcal T(m,-\xi)}2
                   =\frac{2}{c_0}\Lambda(a_\xi C_m),
               \qquad C_m=\operatorname{tr}_A(\mathcal D\mathcal B_m).
                                                                    \tag{7}
$$
The determinant grading on the two diagonal factors shows $C_m\in A[d_*/d]$.

Finally the $a_\xi$ for $\mathrm N\xi=d$ span **all** of $A[d/d_*]$. Indeed multiplication by $2e_-[\xi_*]$ carries this space isomorphically to the odd part of the Frobenius-anti-invariants of degree $d$ in $k[T]$. The latter is spanned by $e_-([\xi]-[\xi^q])$ of that degree by the two involution projections. Rational scalars contribute zero, so exactly the nonsplit choices suffice. The perfect pairing just proved gives (1).

## 4. No local residue field loses a nonconstant terminal list

Fix any maximal ideal of $A$ and read a diagonal block of $\mathcal D$ modulo this ideal. By (2) this is the matrix of $F_{r,\xi_*}$ on a retained simple representation $\sigma$. The map on the line module
$$
     (u_L)_L\longmapsto\sum_L u_L R_\sigma(L,V_r),
                           \qquad \sum_L u_L=0
$$
is equivariant for conjugation and independent of $V_r$. It kills constants because the sum of the logarithms on a full torus is zero in characteristic $p>2$. It is nonzero by Section 5 of the preceding calculation, applied to differences of two line indicators. By simplicity of the sum-zero line module modulo constants, proved in [the prime-fiber calculation](../notes/2026-12-11-full-difference-rank-on-the-prime-logarithm-fibers-and-the-one-missing-total.md), it is injective on that quotient. This proves the asserted recovery and the rank bound by adding the diagonal blocks.

For instance one can take $w$ with $f$ nonconstant by Section 2 of the complete positive moments calculation, including $\mu_{4N}$ in its initial fixed field to obtain $w\equiv-1\bmod 4N$. For fixed such $w$ one may take $q$ sufficiently large in the required progressions with $-w$ nonsquare modulo $q$. This last condition is independent by quadratic reciprocity and the choice of residue at $w$. The fixed-level graph bound in Section 3 there gives a nonconstant $q$ list at every vertex. Thus the rank bound can include every full old basis vertex simultaneously on all local residue fields.

These results isolate the remaining global question. Formula (7) pairs a matrix that is nonzero in every local residue field with the specified Hecke and Frobenius matrix. The rank bound alone does not prove nonvanishing of that matrix trace.
