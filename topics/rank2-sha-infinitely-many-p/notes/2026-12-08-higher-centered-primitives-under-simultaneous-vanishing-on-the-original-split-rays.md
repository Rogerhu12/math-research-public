# Higher centered primitives of the actual split CM rays under simultaneous vanishing

Let \(D=E_{-648}\), with the common two theta rows, the physical choice of \(\pi_p\), and the finite set \(S\) of split primes of [the simultaneous integrality theorem](2026-12-08-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md). We use equations (1)–(7) of that theorem. In particular \(k_p\ge2,\ G=\prod_{p\in S}\Gamma_{p,k_p}\) has order \(L=\prod p^{k_p-1}\), \(N=\prod p^{k_p}\), and \(W=U_1\iota U_0\) belongs to \(K[G]\). Its augmentation is zero. Here \(\iota([g])=[g^{-1}]\). The two fixed-denominator constants for the source rows may both be taken to be \(D_*\). Primes dividing \(D_*\) are excluded. Write \(P=\prod_{p\in S}p\).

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
