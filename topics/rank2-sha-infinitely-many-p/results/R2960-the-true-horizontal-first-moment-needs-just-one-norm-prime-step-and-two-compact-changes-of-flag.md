# R2960 — The true horizontal first moment needs just one norm-prime step and two compact changes of flag

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-true-horizontal-first-moment-needs-just-one-norm-prime-step-and-two-compact-changes-of-flag.md)。以下保留全部证明正文。

# The true horizontal first moment needs just one norm-prime step and two compact changes of flag

Retain the rank-two curve $A:y^2=x^3+225$, the definite transfer of $B:y^2=x^3+2025$, the cubic character $\Omega$ of $K=\mathbf Q(\sqrt{-3})$, and the split study primes of relative density one from R2952. Fix one good marked split prime $q$ congruent to one modulo $p$, with nonscalar residual $B$-Frobenius and the two regularity conditions on $A,C$. Avoid the fixed good Hecke support chosen below. Write $\Delta=C_n$, $n=p^b\mid q-1$, $R=O[\Delta]$, $I=(\sigma-1)$. At the prime $q$ work on the actual integral definite set with projective Iwahori ratio kernel $I'_q$. Fix the spherical old vertex $y$ so that the chosen rational old test $f_B(y)\ne0$. Choose any flag over $y$ at $q$ and any lift of its ratio marking; let $\delta_y$ be the delta function there. A projectively neat old refinement or the consistent stabilizer weights may be used.

There is a fixed rational combination $D$ of old Hecke operators, independent of $p,q,n$, such that the following *unlocalized* definite function gives the true first-moment ideal:
$$
                  V_q=D(1-S)\,W\,D(1+S)\delta_y.                            \tag{1}
$$
Here $S=[I'_q w I'_q]$ is the unnormalized compact Weyl double coset, $w=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, and $W$ is the single Atkin-Lehner translation $\left(\begin{smallmatrix}0&1\\q&0\end{smallmatrix}\right)$, acting projectively. Apply the fixed old $\Omega$-packet reading to $V_q$ with its full diamond labels as in R2952; denote the integral result by $H(V_q)$. Then
$$
             H(V_q)\equiv u H_{\{q\}}\pmod {I^2},\qquad u\in R^\times.     \tag{2}
$$
All fixed denominators are excluded from $p$. Thus the linear residue of (1) has exactly the native truncated valuation in R2956. It vanishes if the whole primary is infinite; when finite, the exact half-length is attained at arbitrarily large depths on positive-density sets of such $q$. No Hecke projector of varying support acts in (1), and no study-prime-dependent matrix inversion is used. Only $W$ has nonunit determinant at $q$. A bare rational arrow in this formula has one local norm-$q$ step and old norm from fixed support; the two compact operators can change its endpoint flags. One term permits both flags to change and still sums over the underlying norm-$q$ arrows.

## The fixed old operator and the opposite branch

At the original spherical level at $q$, the finite characteristic-zero good spectrum has a fixed rational operator $P_0$ acting as one on the $B$-system and zero on all other good eigensystems. Indeed strong multiplicity one separates the finite list by finitely many good Hecke operators. Their semisimple algebra on the fixed definite space contains the $B$ idempotent over $\mathbf Q$ since the eigenvalues of $B$ are rational. Represent it by a fixed Hecke polynomial. Add the fixed old test-line operator $h$ of R2948 and R2952 and set $D=P_0 h$. The rational old sign line and the rational old transfer allow a rational choice: old Hecke matrix combinations spanning its full endomorphism algebra after scalar extension span the rational endomorphisms on the rational old multiplicity space by descent. One may instead retain a fixed splitting coefficient ring and its finite set of denominators. On the original $B$-space take the line orthogonal projection with the positive rational old mass pairing, and at extra split good refinements keep the spherical vectors. The old representations at the bad nonsplit places do not change in the CM ratio family. Thus on the localized $B$ tower $h$ is still a projector onto this old line, and commutes with all the good, $q$-local and residual projectors. $P_0$ need only give the stated old spherical projection at coinvariants. Its actions elsewhere can vary without affecting the argument.

Let $e_B$ be the actual residual good localization at $B$ on the full ratio tower. It exists integrally as in R2944, commutes with $S,W,D$, and is used only to prove (2). R2944 and R2948 split $h e_B$ into two free rank-one refined summands $M_+,M_-$. With the diamond variable evaluated for the horizontal character $\Omega\eta$, on full support $M_+$ carries $\theta(\psi_B\eta)$ and $M_-$ carries $\theta(\psi_B\eta^{-1})$. The toric reading of the entire second summand is identically zero over $R$. In fact at every nontrivial $\eta$ the two true central factors for the second representation are
$$
                    L(\psi_A,1)L(\psi_C\eta^{-2},1).
$$
The first vanishes. Waldspurger gives zero for its toric functional on every vector. At trivial $\eta$ both stabilizations likewise have zero toric period. Fourier evaluation is injective on the torsion-free group ring, proving the assertion. This uses a single letter; a mixture of choices on several letters does not have this factorization.

For any definite vector $v$, its horizontal reading is the fixed old toric sum of the Fourier vector $N_{\eta^{-1}}v$, with the corresponding $\eta$-weight on each representative. In terms of arrays this is $R$-linear up to the fixed diamond inversion convention, and preserves every $I^j$. The source $V_q$ in (1) can be arbitrary on the opposite summand.

## Killing the full complement through the first derivative

The compact Bruhat coset $S$ has $q$ terms: intersect the left ratio kernel with its Weyl conjugate and reduce the upper unipotent coordinate modulo $q$. It intertwines each compact diamond with its inverse. $W$ also inverts diamonds and normalizes the ratio kernel. Both preserve $I^j$ on the integral lattice. On coinvariants $S$ is the usual finite Iwahori simple reflection. Its sum with the identity equals $(q+1)e_K$, where $e_K$ averages to spherical vectors at $q$; here $K$ in the subscript denotes the maximal compact. In particular $1+S$ kills the Iwahori line of every $q$-new Steinberg twist. For any other Iwahori packet its spherical projection is at the original fixed level. There $D$ kills every non-$B$ system exactly. Consequently $D(1+S)$ maps the complement $(1-e_B)$ into $I(1-e_B)$, with integral coefficients. This includes old packets with the wrong eigenvalues and all $q$-new packets, regardless of their other Hecke eigenvalues.

There is a sign in passing to the next layer. For $X=\sigma-1$,
$$
             S(Xv)=(\sigma^{-1}-1)Sv\equiv-X Sv\pmod {I^2}.
$$
It follows that $D(1-S)$ sends $I(1-e_B)$ into $I^2(1-e_B)$, by exactly the preceding coinvariant calculation. $W$ preserves that first layer and the residual complement. Thus (1) has no contribution from the complement modulo $I^2$. Using $1+S$ a second time is not justified by its vanishing on the complement at coinvariants, because its action on the first layer has the opposite sign.

On the selected $B$ old test component, $(1+S)\delta_y$ projects at augmentation to a nonzero unit multiple of the spherical test $f_0$ after applying $D$. Indeed $(1+S)$ is the full sum over the flags at the fixed vertex: on the delta function it gives the spherical delta there in the unscaled permutation convention. The old test projection then has coefficient $f_B(y)$ divided by its fixed norm, with the fixed stabilizer weight if present. This is a unit for all sufficiently large $p$ and is independent of the initial flag. Let $f_1=Wf_0$. If $\alpha,\beta$ are the distinct original arithmetic roots, spherical adjacency gives $S f_1=(\alpha+\beta)f_0-f_1$. Therefore
$$
        (1-S)W f_0=2f_1-(\alpha+\beta)f_0
          =-\alpha(f_0-\alpha^{-1}f_1)-\beta(f_0-\beta^{-1}f_1).
$$
Both coefficients are units. In particular the true projection of (1) to $M_+$ is primitive at augmentation, hence is an $R$ generator by Nakayama. On $e_B$ the final $D$ keeps the selected old line; $P_0$ acts by a unit on the two refined families because its augmentation is one. The opposite summand has zero reading, and the remainder off $e_B$ is in $I^2$. This proves (2), also over $O/p^b$ in the first coefficient. Changing the initial ratio lift merely changes the allowed unit at this order.

## Finite path interpretation and the unrestricted middle term

Expand the two factors $1\pm S$. At fixed old support these give four terms with $q$-parts
$$
                          W,\qquad WS,\qquad -SW,\qquad -SWS .
$$
On directed edges of the local tree, $W$ reverses the edge and each $S$ replaces its direction by a different flag at the same vertex. For each underlying norm-$q$ arrow and specified endpoint flags there is at most one new choice at each changed end matching the arrow. The associated compact diamond can be read explicitly: choose determinant frames $F_a=(v_a,w_a)$ and $F_b=(v_b,w_b)$ for two distinct lines at that vertex. The Bruhat diagonal ratio is, up to inversion under the opposite reading convention,
$$
               \frac{\det(v_a,v_b)^2}{\det(F_a)\det(F_b)}
                             \quad\text{in the angular quotient}.
$$
Indeed if the lower-left entry of $F_a^{-1}F_b$ is $c\ne0$, its Bruhat middle representative after upper-unipotent operations has off-diagonal entries $-\det(F_a^{-1}F_b)/c$ and $c$. The ratio is $c^2/\det(F_a^{-1}F_b)$ with the displayed $w$. The isolated coordinate for $W$ is that of the marked edge reversal. The fixed old Hecke factors introduce a bounded list of norms and multiplicities independent of $p,q$.

The $SWS$ term can run over all bare norm-$q$ arrows except the two endpoint exclusions. It is not a bounded list of arrows independent of $q$. Formula (2) moves all dependence on a varying localized Hecke projector into the proof, while retaining this one radial correspondence in the actual measurement. Neither a nonzero primitive first moment nor its vanishing can in general be inferred from the two endpoint frames alone by the computation above.
