# R1402 — 多个原分裂CM射线上的同一定中心原函数与同时整性

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md)。以下保留全部证明正文。

# Simultaneous integrality of the centered primitive on products of the original split CM rays

Use the rational common degree \(d=288\) theta rows \(s_1,s_0\) and the orientations of [the exact Fourier duality](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). The fixed curves are \(D:y^2=x^3-648\) and the rank-zero reference \(D_0:y^2=x^3+81\). For each of a finite, nonempty set \(S\) of distinct rational study primes \(p\), choose the CM generator \(\pi_p\equiv1\bmod 2d\), its conjugate also congruent to 1, and the place where \(\pi_p\) is nonunit. The single-prime criterion is \(H'_{1,p}(0)\ne0\), where \(H_{1,p}\) is the physical unit measure in the trivial tame component, in the coordinate \([1+p]-1\). Such nonvanishing implies finiteness of the usual whole \(\Sha(D)[p^\infty]\). We prove an equivalence with simultaneous zero of these exact derivatives. In particular all the stated integrality consequences apply if these usual groups are infinite at every \(p\in S\). No vanishing input for a nontrivial twist at another prime in \(S\) is needed.

## Distribution on products and the Euler operators

Write \(a=\prod_{p\in S}\pi_p^{k_p}\), \(N=a\bar a=\prod p^{k_p}\), initially allowing any nonnegative exponents. The orientation never includes the conjugate of any prime ideal used in \(a\). Choose compatible cyclotomic generators \(\zeta_N\) and torsion generators \(P_a\in E[a]\) with \([N'/N]P_{a'}=P_a\) if \(a\mid a'\). These choices exist by the surjective transition maps on the cyclic groups, or by compatible generators on each local factor and the Chinese remainder theorem. They can be taken to give the frames of the single-prime criterion. A change of local generator reindexes the two unit measures by the same unit and does not change a zero derivative for a zero-mass row.

For a section \(s=S^dP_s\), denote by \(s^{[a]}(U)\) its rigidified value at \(U\in E[a]\); evaluate \(P_s\) at \(Q_0+U\). In complex coordinates \(U=\bar a v\) with \(v\in a^{-1}\Lambda\), this value is \(\exp[-d|\bar a v|^2/(2A)]s(\bar a v)\). Representative independence is exactly the even-degree multiplier calculation in the single-prime note with \(Nv\in\Lambda\). It is algebraic also for composite \(a\). For the nonvanishing half-period rigidifier choose \(\gamma\in\mathcal O_K\), \(\gamma\equiv1\bmod2\), with distinct nonzero residues in the two orientations of each \(p\mid N\). Choose an odd integer \(l\equiv\gamma\bmod a\) by CRT. The \(N^2\)-th and the \((l^2-N_K\gamma)\)-th powers of the rigidifier are prescribed by the normalized rational division functions, and these exponents are coprime. If \(a\mid a'\) and \(U\in E[a]\), the candidate constructed at level \(a'\) still has these very same two powers using \(N,\gamma,l\): one has \([N]U=O,\ [l]U=[\gamma]U\), and the normalized multiplication law at level \(a'\) holds for these endomorphisms. This proves compatibility in the union, including phases, even if \(a'/a\) and \(a\) have a common prime factor. The rational factor can subsequently vanish; no power comparison is made by dividing by that factor.

For a residue \(c\bmod N\), set
\[
   b_{s,a,c}=\frac1N\sum_{j\bmod N}\zeta_N^{-cj}s^{[a]}([j]P_a).
\]
Finite Fourier inversion and the compatibility just proved give \(\sum_{c'\equiv c\bmod N} b_{s,a',c'}=b_{s,a,c}\). The scalar in the duality proof extends multiplicatively. To check this, write its trace operator as
\([a]^*\mathcal T_a s=\sum_{u\in E[a]}T_u^{dN(a)}[\bar a]^*s\). For coprime \(a,b\) supported at distinct rational primes, pulling \(\mathcal T_a\mathcal T_b s\) all the way back under \([ab]\) gives the double sum of \(T_{u'}^{dN(ab)}T_{v'}^{dN(ab)}[\overline{ab}]^*s\) with \(u'\in E[a],v'\in E[b]\), where \([b]u'=u,\ [\bar a]v'=v\) in the two original sums. These points are uniquely defined in these subgroups. Pullback intertwines the indicated translations exactly; if representatives differ by a period the corresponding inner operator at its lower level acts identically. The full reduced cocycle is one on \(E[ab]\) by even \(d\). The two sums thus range once over \(E[ab]\), giving \(\mathcal T_{ab}=\mathcal T_a\mathcal T_b\). The single-prime \(\mathcal T_{\pi_p^{k}}=\pi_p^k\) now gives \(\mathcal T_a=a\).

Pairing conventions matter for the labels. Use \(e_N(t,u)=\exp(N(\bar t u-t\bar u)/A)\) on \(N\)-torsion and choose \(q_a\in E[\bar a]\) with \(e_N(q_a,P_a)^d=\zeta_N^{-1}\). Adjunction for the CM pairing gives
\[
      Q_{a,c}=[c a^2]q_a,\qquad
      b_{s,a,c}=\bar a^{-1}s^{[\bar a]}(Q_{a,c}).                \tag{1}
\]
Indeed \(e_{dN}(t,v)=e_N([a]^{-1}t,P_a)^d\) when \([\bar a]v=P_a\), and \(Q_{a,1}=[a]t\). All inverse endomorphisms here are restricted to their invertible axes. The same translation and Fourier proof as for one prime now gives (1). In particular these cells are globally algebraic and Galois over \(K\) reindexes them by the opposite CM character. There is one fixed \(D_*\) such that \(D_*\bar a b_{s_i,a,c}\) is an algebraic integer everywhere for both rows and all levels. The good-model argument for \(S(P)\) applies to composite torsion orders as well: away from 2 its intersection at \(O\) with \(Q_0\) is zero, and a reduction of an odd-order point cannot be a nonzero two-torsion point. At 2 nonzero odd-order points survive and remain disjoint from \(Q_0\). The normalized \(r_N\) formula therefore has the same fixed denominator as before. The affine factor at \(Q_0+P\) has a fixed denominator for the same reason. The absolute value of each \(\bar a b_{s_i,a,c}\) at any complex embedding is at most \(C\), independently of \(S\), by the metric of the same fixed section.

If \(q\) is a new rational prime, then \([q]q_{a\pi_q}=q_a\) by compatibility of the Weil pairings. Thus \([\bar\pi_q]Q_{a\pi_q,1}=[\pi_q]Q_{a,1}\). When forgetting the \(q\)-axis while retaining only its units, first forget to its first level. The single omitted residue above \(x\bmod N\) is \(c_0=q z,\ z\equiv q^{-1}x\bmod N\). By (1) its value is \(\bar\pi_q^{-1} b_{s,a,d_q x}\), where \(d_q\) is the action of \(\pi_q/\bar\pi_q\) on \(E[\bar a]\), viewed as a unit modulo \(N\). Subtracting this from the full pushforward supplies the Euler operator
\[
                      E_q=1-\bar\pi_q^{-1}[d_q^{-1}].            \tag{2}
\]
Brackets mean pushforward under multiplication of the unit label; hence its coefficient at \(x\) reads the old coefficient at \(d_qx\). In the physical coordinate at another split place the scalar \(d_q^{-1}\) is equivalently \(\pi_q/\bar\pi_q\) embedded at that physical place, since labels in (1) are on the opposite axis. Operators from several forgotten primes commute, and pushing onto principal parts just replaces each label by its principal part. In particular their augmented constants are \(1-\bar\pi_q^{-1}\), all nonzero.

## The one centered primitive and its local tests

Take \(k_p\ge2\) for \(p\in S\). Push the restriction of the two joint distributions to the units in every coordinate onto
\[
             G_{\bf k}=\prod_{p\in S}\Gamma_{p,k_p},\qquad
         \Gamma_{p,k}= (1+p\mathbf Z_p)/(1+p^k\mathbf Z_p).
\]
The pushforward sums all tame labels, without dividing by any tame group order. This point is useful when one prime in \(S\) divides another prime minus one. Write \(U_{i,{\bf k}}\) for the group-ring rows, and
\[
 W_{\bf k}=U_{1,{\bf k}}\,\iota U_{0,{\bf k}}\in K[G_{\bf k}],
 \qquad \iota(g)=g^{-1}.
\]
All Galois elements over \(K\) translate both rows by the same group element, so the translations cancel. The augmentation of \(W_{\bf k}\) is zero by (2) and the zero target value at the origin. Let \(L=\#G_{\bf k}=\prod p^{k_p-1}\). Since the factors have coprime orders there is a simultaneous cyclic generator \(\eta\), and over \(K\) a unique mean-zero \(J^\circ_{\bf k}\) satisfying \((\eta-1)J^\circ_{\bf k}=W_{\bf k}\). It uses exactly the integer-weight partial sums divided by \(L\) of the [single-prime centered-primitive formula](../notes/2026-12-08-residual-independence-and-the-centered-primitives-of-the-two-physical-theta-measures.md). No field of degree growing with \(S\) remains in its coefficients.

Fix \(p\in S\) and work at its chosen physical place. The un-divided starting rows are integral there by (1), since \(D_*\) and all \(\bar\pi_q\) are units there. Write \(G'= \prod_{q\ne p}\Gamma_{q,k_q}\). Its order is prime to \(p\), so its trivial idempotent and complement are integral. On the complement \(\eta-1\) is a unit of the local group algebra. Indeed after unramified splitting of \(G'\), the residue value of any nontrivial character at the \(G'\)-part of \(\eta\) is a nontrivial prime-to-\(p\) root of unity. The \(p\)-part is 1 in the semisimple residual quotient; invertibility lifts, or follows on each finite local summand. Thus the nontrivial \(G'\)-characters all give an integral solution for this derivative, unconditionally.

The remaining block is canonically the group algebra for \(\Gamma_{p,k_p}\): push forward and then lift the result with \(G'\)-coefficients divided by \(\#G'\). Its \(W\) is the single physical product multiplied by \(\prod_{q\ne p}E_q\,\iota E_q\). The single \(p\)-adic Iwasawa lift of this product has zero augmentation, and its derivative equals
\[
    H'_{1,p}(0)\,H_{0,p}(0)
                  \prod_{q\ne p}(1-\bar\pi_q^{-1})^2.             \tag{3}
\]
The reference constant is a \(p\)-unit. The additional nonzero constants need not be \(p\)-units. They are fixed for the chosen \(S\). As the \(p\)-depth increases, the finite centered primitive equals the image of the true bounded Iwasawa primitive minus (3) divided by the \(p\)-component generator exponent \(v\in\mathbf Z_p^\times\) and by \(p^{k_p-1}\). This follows from uniqueness after fixing augmentation; the variable \(v\) does not change valuations. Hence if (3) vanishes, all of \(J^\circ_{\bf k}\) is integral at this physical place. If it does not, in the trivial \(G'\)-block its coefficients lose exactly \(k_p-1-v_p((3))\) digits at large \(k_p\). This holds for every choice of depths at the other primes. The character argument concerns the exact given generator of \(G_{\bf k}\); a tuple which fails to generate some other factor would not justify the same unit assertion.

## The opposite places and the complete integral scale

We record the scalar at each exact conductor before combining them. For a tuple of positive conductor exponents \(m_p\ge2\) supported on \(T\subseteq S\), put \(b=\prod_{p\in T}\pi_p^{m_p}\). The projector to characters primitive at every indicated prime is the product of the individual operations \(1-p^{-1}\mathrm{Inf}\circ\mathrm{push}\) on group-ring coefficients. Here inflation repeats coefficients over all \(p\) lifts and the push sums them. Write \(W_b^*\) for this part on its own group and \(J_b^*=(\eta-1)^{-1}W_b^*\) on this subspace. Use the projection of \(\eta\) to this level. The choice \(T=\varnothing\) has zero \(W\) and is omitted.

A product of primitive wild characters has primitive Dirichlet conductor \(N(b)\), is even, and the two Gauss sums for \(\chi,\chi^{-1}\) have product \(N(b)\). Equation (1), followed by multiplicative Fourier summation as in the one-prime proof, gives at every such \(\chi\) a factor \(\bar b^{-1}\tau_{N(b)}(\chi)\chi(\nu_b)^{-1}\) in the first row and the corresponding factor at \(\chi^{-1}\) in the second row. The common label absorbs all choices of generators on the opposite product and CRT additive phases; its two character factors cancel. The rational old rows identify the opposite product with coefficient conjugation, with any simultaneous index shift again cancelling. Thus on the full new subspace
\[
     W_b^*=(b/\bar b)\,\iota\,\mathrm c W_b^*,\qquad
       \mathrm c(\bar b J_b^*)=-\eta^{-1}\iota(\bar b J_b^*).     \tag{4}
\]
Both group-ring elements have coefficients in \(K\).

At a chosen physical place \(\pi_p\), the coefficients of \(J_b^*\) have valuations at least \(-1\) if \(p\in T\), and at least zero otherwise. When there is an active \(q\ne p\), first project at that \(q\). Its projector costs no \(p\)-digit and \(\eta-1\) on its image is a unit at \(p\) by the preceding argument; all other projectors cost at most one digit altogether, from the possible \(p\)-projector. If \(T=\{p\}\), use the bounded single-prime primitive \(W_p/(\eta-1)\) before projecting. It exists because the augmentation is zero irrespective of its first derivative. Its finite image and the centered primitive differ by a constant vector removed by the new projector. These arguments prove the bounds even if none of the study primes is known to satisfy the zero-derivative condition. By (4) it follows that at the opposite place \(\bar\pi_p\) the valuation is at least \(-m_p-1\) for \(p\in T\) and at least zero for \(p\notin T\).

Reconstruct \(J^\circ_{\bf k}\) from these disjoint character subspaces. For fixed \(b\) multiply by \(\prod_{q\in S\setminus T} E_q\,\iota E_q\) on the group for \(b\), then inflate to \(G_{\bf k}\), dividing by the size of the kernel of the projection to that group. On characters primitive at \(b\) this is exactly the full required product by (2), on all others it is zero. These operations commute with multiplication by \(\eta-1\). Their sum is precisely the centered primitive, since the omitted trivial-character value is zero. At \(\bar\pi_p\) with \(p\in T\), the Euler factors so introduced are integral and inflation costs \(k_p-m_p\) digits. If \(p\notin T\), only the two \(E_p\) factors can cost digits, at most two in total, and inflation costs \(k_p-1\). In both cases the lower bound is
\[
                  v_{\bar\pi_p}((J^\circ_{\bf k})_j)
                               \ge -(k_p+1).                      \tag{5}
\]
At places outside \(S\), the only denominators are those of the two original opposite values; (1) pays them with \(D_*^2\). There the cardinalities of the varying finite groups and all the \(\bar\pi_p\) are units. Combining (3)–(5) gives the joint criterion
\[
 \boxed{\quad H'_{1,p}(0)=0\ {\rm for\ all}\ p\in S
     \quad\Longleftrightarrow\quad
   D_*^2\!\left(\prod_{p\in S}\bar\pi_p^{\,k_p+1}\right)
          J^\circ_{\bf k}\in\mathcal O_K[G_{\bf k}]
             \ {\rm for\ all}\ {\bf k},\ k_p\ge2 .\quad}           \tag{6}
\]
The generators can vary at every level. The right hand side also suffices along any sequence of depths with every \(k_p\) unbounded along that sequence. For the reverse implication take the integral trivial \(G'\)-projector at each physical place and apply (3). Its other constants are independent of the depths. In particular a single verified failure of the right hand side implies that at least one of these primes gives finiteness of the usual whole primary group for the original fixed \(D\).

Finally there is an archimedean estimate on these same algebraic primitives. Set \(P=\prod_{p\in S}p\) and \(\varphi(P)=\prod(p-1)\). For either row each physical finite coefficient in \(U_{i,\mathbf k}\) sums \(\varphi(P)\) cells of absolute value at most \(C/\sqrt N\), so the squared coefficient norm is at most \(C^2L\varphi(P)^2/N=C^2\varphi(P)^2/P\). Parseval and Cauchy--Schwarz give the same upper bound for \(L^{-1}\sum_{\chi}|\widehat W_{\mathbf k}(\chi)|\). Average over all choices \(\eta^v\), with \(v\) a unit modulo \(L\). For a nontrivial character of order \(e\mid L\), the mean of \(1/|1-\chi(\eta^v)|\) is bounded by an absolute constant times \((e/\varphi(e))(1+\log L)\), by summing over all angles and dividing by the number of primitive angles. Since \(e/\varphi(e)\le P/\varphi(P)\), Fourier inversion with zero trivial character yields
\[
   \mathbb E_v\max_j |(J_{\bf k}^{\circ,(v)})_j|
                  \ll C^2\varphi(P)(1+\log L).                   \tag{7}
\]
The constant \(C\) involves only the two original fixed rows. Thus for at least half the generators the archimedean upper bound on the possibly integral numerator in (6) is a fixed constant times
\(D_*^2\sqrt{NP}\,\varphi(P)(1+\log L)\). Here \(\sqrt{NP}\) is precisely the modulus of the product of the opposite factors. This leaves a quantitative gap in using (6) to rule out joint vanishing: the integral lattice over the fixed quadratic field still contains nonzero vectors at this archimedean scale. Equations (6) and (7) do not assert a nonzero derivative for infinitely many primes.


## Supplement: arbitrary finite orders of centered division

# Higher centered primitives of the actual split CM rays under simultaneous vanishing

Let \(D=E_{-648}\), with the common two theta rows, the physical choice of \(\pi_p\), and the finite set \(S\) of split primes of [the simultaneous integrality theorem](../notes/2026-12-08-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md). We use equations (1)–(7) of that theorem. In particular \(k_p\ge2,\ G=\prod_{p\in S}\Gamma_{p,k_p}\) has order \(L=\prod p^{k_p-1}\), \(N=\prod p^{k_p}\), and \(W=U_1\iota U_0\) belongs to \(K[G]\). Its augmentation is zero. Here \(\iota([g])=[g^{-1}]\). The two fixed-denominator constants for the source rows may both be taken to be \(D_*\). Primes dividing \(D_*\) are excluded. Write \(P=\prod_{p\in S}p\).

For a fixed integer \(r\ge2\) and \(u\ge2\) prime to \(P\), put
\[
   P_{u,r}(Y)=\prod_{j=2}^r(Y-u^j),\qquad
   \mathscr A_{u,r}=P_{u,r}(\Psi_u),\qquad
   \Psi_u[g]=[g^u].
\]
The same operation is used before and after every pushforward. Its coefficients are rational integers and it commutes with \(\iota\), field conjugation, and projection to any exact conductor. One can take the single operator \(1-\iota\) for \(r=2\). Write \(B_{u,r}=\prod_{j=2}^r(1+u^j)\), or \(B=2\) in the antisymmetric case.

Choose \(r\) generators \(\eta_1,\ldots,\eta_r\) of \(G\), with no dependence condition. There is a unique \(J_{r,G}^\circ\in K[G]\) of augmentation zero satisfying
\[
     \prod_{i=1}^r(\eta_i-1)J_{r,G}^\circ=\mathscr A_{u,r}W .          \tag{1}
\]
Indeed the operator on the left is invertible on every nontrivial character over characteristic zero. For the antisymmetric variant use \(W-\iota W\) on the right. The criterion is
\[
 \big(\forall p\in S,\ H_{1,p}'(0)=0\big)\quad\Longleftrightarrow\quad
  D_*^2\left(\prod_{p\in S}\bar\pi_p^{\,k_p+1}\right)J_{r,G}^\circ
       \in\mathcal O_K[G]\quad\text{at every depth and every choice of generators}.       \tag{2}
\]
Thus the known first-order vanishing at any bad prime gives arbitrarily high, specified centered primitives of modified original rows. The denominator in (2) is independent of \(r\).

## Taylor coefficients on the physical component

On the \(p\)-axis the pushforward of \(W\) comes from the integral series
\[
   W_p(T)=H_{1,p}(T)(\iota H_{0,p})(T)\prod_{q\ne p}E_q(T)(\iota E_q)(T).
\]
The augmented reference is a unit; the other Euler constants \(1-\bar\pi_q^{-1}\) are nonzero, with no unit requirement. Consequently \(W_p(0)=0\) and \(W_p'(0)=0\) if and only if \(H_{1,p}'(0)=0\). In characteristic zero use the formal variable \(t=\log(1+T)\): substitution \(\Psi_u\) sends a function of \(t\) to the same function of \(ut\). It multiplies its \(j\)-th homogeneous piece by \(u^j\). Thus \(\mathscr A_{u,r}\) annihilates the pieces of degrees 2 through \(r\), and on the linear piece acts by the nonzero integer \(P_{u,r}(u)\). Similarly \(1-\iota\) kills the quadratic piece and doubles the linear one. The order of vanishing is unchanged on passing between \(t\) and \(T\). The operations themselves are defined on the integral Iwasawa algebra, so when \(W_p'(0)=0\) the resulting bounded series belongs to \(T^{r+1}\mathcal O[[T]]\); no denominators from the formal logarithm have been introduced in its coefficients. The same proof works with the Euler product replaced by any series integral at the chosen place.

Suppose all the derivatives in (2) vanish. At a physical place \(p\) decompose by the trivial idempotent of \(G'=\prod_{q\ne p}\Gamma_{q,k_q}\) and its complement; these are integral since \(p\nmid\#G'\). On the complement each \(\eta_i-1\) is a unit: after an unramified extension the \(G'\)-part of any nontrivial character has nontrivial value at each generator, and the \(p\)-part reduces to 1. On the trivial block the image of each \(\eta_i\) is a generator. Lift that generator to \((1+T)^{v_i}\) with \(v_i\in\mathbf Z_p^\times\). Dividing the bounded series just constructed by the \(r\) resulting factors leaves a bounded series in \(T\mathcal O[[T]]\), since each factor is \(T\) times a unit. Its reduction to the finite group still has augmentation zero. Both blocks therefore give the unique centered solution of (1), with coefficients integral at \(p\).

Conversely fix compatible generators through the levels and push a family satisfying the right side of (2) onto the \(p\)-axis. Its coefficients are integral at the physical place since the displayed denominator is a unit there. Pushforward preserves centering and (1), so the projected centered solutions are compatible by uniqueness. In the inverse limit their product with \(r\) generator differences equals \(\mathscr A_{u,r}W_p\). This series is therefore divisible by \(T^r\). As \(r\ge2\), its linear coefficient is zero, and the nonzero characteristic-zero factor \(P_{u,r}(u)\) (or \(2\)) gives \(H_{1,p}'(0)=0\). In this direction unbounded depths with fixed compatible generators suffice.

## Other places and conductor reconstruction

For a nonempty support \(T_0\subseteq S\) and exact depths \(2\le m_q\le k_q\), write \(b=\prod_{q\in T_0}\pi_q^{m_q}\), \(G_b=\prod_{q\in T_0}\Gamma_{q,m_q}\), and \(V_b=\prod_{q\notin T_0}E_q\iota E_q\) on \(G_b\). If \(W_b^*\) is the fully primitive projector of the product on its own group as in R1402, the new block to invert is
\[
                    \mathscr A_{u,r}(V_bW_b^*) .                   \tag{3}
\]
The Adams operator in (3) acts on the Euler factors as well as the primitive row. In particular no commutation of that operator with multiplication by \(V_b\) is needed.

Exact conductor duality gives \(W_b^*=(b/\bar b)\iota\,\mathrm c W_b^*\). As the polynomial defining \(\mathscr A_{u,r}\) has rational coefficients, the opposite-to-physical comparison for (3) replaces \(V_b\) by \(\iota\,\mathrm c V_b\), and retains the same factor \(b/\bar b\). For the centered inverse of order \(r\) there is in addition the group unit \((-1)^r\prod_i\eta_i^{\pm1}\) from inverting the denominators. These factors have valuation zero in the coefficient lattice. Explicitly, with \(J_b(V)=(\prod(\eta_i-1))^{-1}\mathscr A_{u,r}(VW_b^*)\) on the fully new block, one has
\[
             \bar b J_b(V_b)=
             (-1)^r\left(\prod_i\eta_i^{-1}\right)
                       \iota\,\mathrm c\big(\bar b J_b(\iota\,\mathrm c V_b)\big).
                                                                        \tag{4}
\]
This follows by applying \(\iota\,\mathrm c\) to the defining equation and using \(\iota(\prod_i(\eta_i-1))=(-1)^r(\prod_i\eta_i^{-1})\prod_i(\eta_i-1)\).

If \(p\in T_0\), the coefficients of \(\iota\,\mathrm c V_b\) are integral at its physical place because only other primes occur. The new block with this multiplier and the centered division has valuation at least \(-1\) there. If \(T_0=\{p\}\), lift the finite multiplier to an integral series on that \(p\)-axis and apply the order-\(r+1\) argument before projecting. After projection the cost is at most one digit from \(1-p^{-1}\mathrm{Inf}\circ\mathrm{push}\). For \(\#T_0>1\), first project at any other active prime: this is integral at \(p\) and makes every \(\eta_i-1\) a unit. Only the projector at \(p\) costs a digit. These estimates allow level-dependent integral lifts of a multiplier, since only the single level being estimated is at issue. They apply equally to the rationally defined antisymmetrization.

If \(p\notin T_0\), all active group orders are prime to \(p\). The exact-conductor projectors and each inverse are integral on the new subspace at \(p\). The two possible \(p\)-Euler denominators in \(\iota\,\mathrm cV_b\) cost at most two digits. There is no additional loss from applying \(\mathscr A_{u,r}\).

Now use (4) and inflate each block from \(G_b\) to \(G\) with the usual division by the size of the kernel. For \(p\in T_0\) the three possible losses at the opposite place are \(m_p\) from \(b/\bar b\), one from the projector, and \(k_p-m_p\) from inflation. For \(p\notin T_0\) the losses are at most two from the forgotten Euler operator and \(k_p-1\) from inflation. Both give the uniform lower bound \(-(k_p+1)\). The trivial block is zero. The sum of all the nontrivial blocks is (1) by character evaluation. At every place outside \(S\), inverting the generator differences on nontrivial characters is integral after inverting \(L\): \(1-\zeta\) for an \(L\)-th root of unity has possible prime divisors only over primes dividing \(L\). The original denominators there are covered by \(D_*^2\). This completes (2).

## Complex estimates with independent generators

For a nontrivial character of order \(e\mid L\), the mean over generators of \(|1-\chi(\eta)|^{-1}\) is at most \(C(e/\varphi(e))(1+\log L)\) by the harmonic-sum estimate of R1402. Choose the \(r\) generators independently. Fourier inversion at all nontrivial characters and Cauchy–Schwarz for the two physical rows now give
\[
 \mathbb E\max_j |(J_{r,G}^\circ)_j|
 \le C_1^2\, B_{u,r}\frac{\varphi(P)^2}{P}
            \left(C\,\frac{P}{\varphi(P)}(1+\log L)\right)^r .       \tag{5}
\]
Indeed the character moments in \(\mathscr A_{u,r}W\) are integer combinations of permutations of the moments of \(W\), with coefficient \(\ell^1\)-norm at most \(B_{u,r}\). Their mean absolute value is at most \(B_{u,r}C_1^2\varphi(P)^2/P\). Independence supplies the \(r\)-th power of the first reciprocal average rather than the mean of its \(r\)-th power. The fixed \(C_1\) is the metric bound for the two old rows.

In particular, for at least half the generator tuples one has the bound (5) multiplied by 2. The integral numerator from (2) then has the additional archimedean factor \(D_*^2\sqrt{NP}\). For fixed \(r\) the new constraint supplies \(r\) integral centered divisions with the same opposite denominator as the single division. The factor \(\sqrt{NP}\) still grows with the composite level. Neither (2) nor (5) yields a contradiction of the hypothesis of vanishing on arbitrarily large finite sets \(S\).
