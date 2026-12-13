# R3278 — The first two full congruence depths on the entire Steinberg sign cube and separation of its true branches by preassigned good inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-first-two-full-congruence-depths-on-the-entire-steinberg-sign-cube-and-separation-of-its-true-branches-by-preassigned-good-inert-primes.md)。以下保留全部证明正文。

# The first two full congruence depths on the entire Steinberg sign cube and separation of its true branches by preassigned good inert primes

For $E:y^2=x^3+225$, let $p$ be a sufficiently large split prime, $a\ge1$, $R=\mathbf Z/p^a\mathbf Z$, and $K=\mathbf Q(\sqrt{-3})$. Use an even positive number $m$ of auxiliary inert primes in the [all-sign lifting construction](../notes/2026-12-13-simultaneous-rank-one-modular-visibility-over-the-rationals-of-the-entire-original-usual-sha-at-any-finite-depth.md). Write $Q=\{v_1,\ldots,v_m\}$, orient the Frobenius at each $v$ on $E[p^a]$ as $c=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, and arrange $u_v=(v+1)/p^a$ to be a $p$-unit. For every sign vector $\epsilon\in\{\pm1\}^m$ let $g_\epsilon$ be the genuine native signed form with $U_v=\epsilon_v$ and exact monodromy depth $a$ everywhere on $Q$. All systems are compared at their rational $p$-adic coefficient embeddings.

For any good prime $t\notin Q\cup\{p\}$ the function
$$
          \epsilon\longmapsto
           \frac{a_t(g_\epsilon)-a_t(E)}{p^a}\pmod {p^a}                  \tag{1}
$$
is an even polynomial in the signs of degree at most two when $t$ splits in $K$, and a homogeneous linear polynomial when $t$ is inert. The assertion is modulo **$p^{2a}$** in unscaled good Hecke traces. Consequently every Walsh coefficient of degree $\ge3$ vanishes modulo $p^{2a}$ throughout the common $Q$-depleted ordinary Hecke algebra. The same holds coefficientwise for the commonly normalized $Q$-depleted ordinary cyclotomic measures, with one canonical-period unit per branch, independent of the measure variable. The native operators $U_v=\epsilon_v$ have intentionally been removed here.

There are two independent realizations of arbitrary linear readouts.

* After the actual $Q$ is chosen, for every row $\lambda\in R^m$ one can choose a good inert prime $t$ with (1) equal to $\lambda\epsilon$ **simultaneously for all branches**. If $p^a\ge2^m$, one prime distinguishes all branches modulo $p^{2a}$. If $p\ge2^m$ they are already distinguished by the first nonconstant digit at this one prime.
* Alternatively, prescribe any $m$ distinct good inert primes $t_1,\ldots,t_m$ **before** $p,a,Q$ are chosen, excluding them from the new level and taking $p$ sufficiently large. One can choose the auxiliary $Q$ so that
$$
        \left(\frac{a_{t_i}(g_\epsilon)}{p^a}\right)_{i=1}^m
                   = A^{-1}\operatorname{diag}(u_v)\epsilon\quad\text{in }R^m,         \tag{2}
$$
for the invertible trace matrix $A$ defined below. Thus these fixed good primes separate every sign vector in the first nonconstant digit, with no requirement that $2^m\le p$. The field $F_\epsilon$ of **each** such native form satisfies the absolute degree bound
$$
         [F_\epsilon:\mathbf Q]\ \ge\
                    \frac{a\log p}{\log(2\sqrt{\max_i t_i})}.             \tag{3}
$$
For fixed $m$ and sufficiently large $p$, at least one member of a finite, preassigned family of integer linear combinations of the *fixed* $T_{t_i}$ also distinguishes every branch in the first digit.

These conclusions concern actual Fourier traces and coefficient fields. Dividing their values by $p^a$ is legitimate on the product of individual eigenvalue rings. It need not define an integral operator on the entire original Hecke lattice.

## The integral old adjoint calculation

Write $D=\operatorname{ad}^0(E[p^a])$ and $W=D^*(1)$. Let $\mathcal L$ be the local tangents around the original representation for the minimal fixed-determinant, fixed-old-inertia, finite-flat weight-two problem, unramified at all additional good places. Both the old Selmer for $D$ and the Tate-dual Selmer for $W$ vanish at depth $a$.

Here is an integral justification. An old tangent class over $R$ gives the original representation on the square-zero ring $R[\delta]/(\delta^2)$, deformed by $1+\delta x$. The fixed determinant imposes trace zero and division by infinitesimal changes of frame gives exactly the corresponding $H^1$. The minimal deformation ring is $\mathbf Z_p$ by the [original minimal tangent and lifting calculation](../notes/2026-12-13-arbitrarily-deep-strong-double-level-raising-with-rational-p-adic-coefficients-exact-tame-depths-and-the-entire-original-truncated-usual-sha.md). Thus the minimal global tangent is zero at this ring as well. To see the dual assertion, the finite Poitou–Tate length formula is balanced at this depth. At an old place with smooth framed local ring of relative dimension $d$, its tangent around the specified $R$-point has size $p^{ad}$ before removing infinitesimal frames. The latter have orbit size $p^{3a}/|H^0(D)|$, so $|\mathcal L|/|H^0(D)|=p^{a(d-3)}$. The framed smooth local conditions used here are the original fixed prime-to-$p$ inertia type and the weight-two Fontaine–Laffaille condition over $\mathbf Z_p$, as in the linked lifting calculation. For finite unramified conditions the ratio is one directly by invariants and coinvariants of one endomorphism. The real-place invariant correction scales by $a$ since $p$ is odd. Both global invariant groups vanish, by residual irreducibility and the central scalar on the dual twist. Thus the cardinality ratio is the $a$th power of the balanced residual ratio, namely one. This gives the dual vanishing.

Set $J=\operatorname{diag}(1,-1)$. We have $J\rho_E J^{-1}=\kappa\rho_E$ in the CM basis, $\kappa=\chi_K$. At the oriented primes the positive inertia direction is
$$
              M_+=\tfrac12\begin{pmatrix}1&1\\-1&-1\end{pmatrix},\qquad
                          M_-=\operatorname{Ad}(J)M_+ .
$$
Fix tame generators and compatible Tate-twist identifications. Allowing arbitrary unramified trace temporarily, the vanishing just proved and Poitou–Tate give a unique $t_v\in H^1(\mathbf Q,D)$ with specified tame inertia $M_+$ at $v$ and the old conditions elsewhere, with uniqueness modulo coboundaries. The single local singular quotient fixes precisely the inertia class. For negative inertia the corresponding class is $\operatorname{Ad}(J)t_v$ by the old self-twist. For any good unramified oriented place $w$ let
$$
        d_w(x)=\operatorname{tr}(x(F_w)\rho_E(F_w))\in R.
$$
At a marked place the same expression is taken on the chosen Frobenius lift when $x$ is ramified there, using the orientation in the signed construction; the imposed trace condition is the actual Frobenius trace on a Steinberg lift. Changing a cocycle by a coboundary does not change this trace direction. Set $A_{wv}=d_w(t_v)$ for $w,v\in Q$. Its reduction is the blockwise invertible signed-menu matrix, so $A$ is invertible over $R$. At every inert row $d_w(\operatorname{Ad}(J)t_v)=-d_w(t_v)$, including at the marked rows where $\rho_E(F_w)=c$ in this formula.

## The square-zero variation through depth $2a$

Use the common lattices to write
$$
         \rho_\epsilon(\sigma)
         \equiv (1+p^a\Delta_\epsilon(\sigma))\,\rho_E(\sigma)
                                                       \pmod {p^{2a}} .
$$
Then $\Delta_\epsilon$ is an adjoint cocycle over $R$. At old places it belongs to the indicated local tangent. Formally, two lifts of the same fixed $R$-point through a square-zero ideal in a local deformation condition differ by a tangent for that condition; this applies to the given lifts over $\mathbf Z/p^{2a}\mathbf Z$ using the original lift as base point. At $v\in Q$ the common Frobenius modulo $p^a$ has distinct eigenvalues. The actual Steinberg root therefore gives inertia a scalar multiple of $M_+$ or $M_-$, according to $\epsilon_v$. Its scalar is a unit in $R$ by exact depth. Global uniqueness with all the specified inertias now gives
$$
   \Delta_\epsilon=\sum_{v\in Q}x_v^\epsilon\,t_v^{\epsilon_v},\qquad
     t_v^+=t_v,\quad t_v^-=\operatorname{Ad}(J)t_v .
$$
The desired trace at row $w$ is $\epsilon_w(w+1)$ and the original trace is zero. Thus the column-sign change gives the linear system
$$
       A\,\operatorname{diag}(\epsilon_v)\,x^\epsilon
                     =\operatorname{diag}(u_v)\epsilon,\qquad
       x_v^\epsilon=\epsilon_v
                   (A^{-1}\operatorname{diag}(u_w)\epsilon)_v.             \tag{4}
$$
These are identities over $R$, not only on the first residual tangent.

If $t$ is inert, its original trace is zero and $J$ negates its Frobenius; hence $d_t(t_v^{\epsilon_v})=\epsilon_v d_t(t_v)$. The two sign factors at $v$ in (4) cancel and the exact formula is
$$
      \frac{a_t(g_\epsilon)}{p^a}
              = (d_t(t_v))_{v\in Q}\ A^{-1}\operatorname{diag}(u_w)\epsilon
                           \pmod {p^a}.                                    \tag{5}
$$
If $t$ splits, $J$ commutes with its original Frobenius and the reading is instead the sum of $d_t(t_v)\epsilon_v(A^{-1}\operatorname{diag}(u_w)\epsilon)_v$. This proves (1).

For the ordinary Hecke system one also needs the unit root at $p$. Since $p$ splits in $K$, the old local matrices are diagonal in the CM basis. Pick an inertia element $\tau$ with $\chi_p(\tau)\not\equiv1\bmod p$. For an ordinary lift the trace
$$
       \operatorname{tr}\left(
          \frac{\rho_\epsilon(\tau)-\chi_p(\tau)}{1-\chi_p(\tau)}
                                         \rho_\epsilon(F_p)\right)
$$
reads its unramified quotient eigenvalue (choose arithmetic Frobenius). This holds in a triangular ordinary basis and hence in any basis. Its difference through the square-zero ideal is linear in the values of $\Delta_\epsilon$ on $\tau,F_p$. The linear functional is unchanged under $\operatorname{Ad}(J)$ since the old matrices are diagonal. Formula (4) consequently gives degree at most two here as well.

On the common depleted algebra the new bad operators have value zero, the fixed old bad coefficients are zero, and weight and diamond characters are common. On other good generators (1) applies. Functions of the form constant plus $p^a$ times a polynomial of degree at most two in the signs form a ring modulo $p^{2a}$: the product of two nonconstant deviations is zero, since all reductions modulo $p^a$ are constant. Localization at elements invertible on the residual system and continuous completion preserve this property. Thus every specialization from this common algebra has zero Walsh coefficient modulo $p^{2a}$ at each subset of at least three signs. A Walsh coefficient here uses the product of those signs and normalized summation over the cube; $2$ is a unit. For the measures use the common imprimitive ordinary Hecke-algebra-valued measure of [Emerton–Pollack–Weston, §§3.4–3.6](https://www.math.uchicago.edu/~emerton/pdffiles/iwasawa.pdf) with the hypotheses checked in the [ordinary transfer theorem](../notes/2026-12-13-deep-congruences-transfer-the-integral-cyclotomic-main-conjecture-from-the-original-cm-curve-to-every-simultaneously-raised-ordinary-form.md). Each coefficient is a specialization of a common element. Comparing with individual canonical periods introduces one scalar unit per branch, which may be fixed once for all coefficients. The assertion does not identify the unscaled primitive measures across opposite native signs.

## A good readout chosen after the level

The row $(d_t(t_v))$ in (5) can be prescribed arbitrarily at a good inert $t$. Choose its old Frobenius to be $c$ modulo $p^a$ and work over the full old division field through $p^{a+1}$. For each $v$ its own inertia gives the translation $M_+$ for $t_v$, while every other coordinate is unramified there. Conjugation by a lift of a diagonal $\operatorname{diag}(d,1)$ with $d^2\not\equiv1\bmod p$ gives a matrix whose trace after multiplication by $c$ is a unit, a unit multiple of $d-d^{-1}$. Its powers run over all $R$-values, separately on each private coordinate. The choice of lift of the prescribed old Frobenius can therefore have any desired row. Finite Chebotarev gives the requested prime outside any fixed finite set. In (5) the matrix and the $u_v$ are invertible. For a single separating prime take $\lambda_v=2^{v-1}$ after numbering the slots from $1$ to $m$: after subtracting the constant offset and multiplying by $2^{-1}$, the possible values are the distinct integers from $0$ to $2^m-1$ modulo $p^a$ when $p^a\ge2^m$.

## Fixing the good primes first

For each preassigned inert $t_i$ form the dual class $h_i\in H^1(\mathbf Q,W)$ with the old dual local conditions elsewhere and singular part at $t_i$ pairing with unramified adjoint classes by the functional $d_{t_i}$. It exists uniquely by the integral old vanishing and Poitou–Tate. No congruence $t_i\equiv-1\bmod p^a$ is required. In the original CM basis $F=\rho_E(F_{t_i})$ is invertible antidiagonal, with $F^2=-t_i$ and trace zero. The functional on unramified adjoint cohomology is primitive, since $\operatorname{tr}(F^2)=-2t_i$ is a unit. Identifying the dual trace-zero adjoint by trace, its tame inertia in $W(-1)$ is the antidiagonal direction $F$, up to the chosen unit orientation. This is precisely the local duality of unramified Frobenius evaluation with the corresponding tame centralizer.

For a new candidate $v$, global reciprocity of $t_v$ and $h_i$ gives $d_{t_i}(t_v)$ as minus the local pairing at $v$ of its prescribed inertia $M_+$ with the unramified $h_i(F_v)$, with the same fixed normalization for that $i$ at the two places. Thus it suffices to prescribe these readings at candidate Frobenius. Over the old division field, private inertia at $t_i$ gives a primitive antidiagonal translation of $h_i$ and zero on $h_j$ for $j\ne i$. Conjugating by diagonal old matrices spreads its two unit antidiagonal entries through the two distinct root weights (up to the common determinant twist); choose a diagonal with those weights distinct modulo $p$. Their span pairs primitively with $M_+$, at every coefficient depth. Powers allow an arbitrary element of $R$ on the $i$th reading and zero on the other preassigned prime rows.

This private inertia fixes every earlier candidate's primal and dual tangent field, since those classes were chosen with the old unramified conditions at the $t_i$. Conversely the earlier candidate inertias and their conjugates used to prescribe both directed tangent entries fix all the new $h_i$ fields. Any original Selmer markings unramified at $t_i$ are likewise unchanged by that private inertia; the distinct scalar weights separate the adjoint and point data in the usual construction. Therefore the two-candidate menus and their disjoint forbidden diagonal sets remain available. Assign the same specified column for both first-position candidates in a menu; after selection the retained candidate has exactly that column. In this way the full matrix $B=(d_{t_i}(t_v))$ can be any prescribed matrix over $R$, in particular the identity. This proves (2).

Its reduction is an invertible matrix on the sign vectors. For any fixed branch at least one $a_{t_i}(g_\epsilon)$ has valuation exactly $a$ and is nonzero. It is an algebraic integer all of whose absolute conjugates are at most $2\sqrt{t_i}$ by the weight-two bound, and its absolute norm is divisible by $p^a$ at the selected degree-one place. This proves (3). For the single fixed-combination family, take $\sum_{i=1}^m j^{i-1}T_{t_i}$ for $j=0,\ldots,(m-1)\binom{2^m}{2}$. Any difference of two distinct output vectors in (2) is nonzero modulo $p$. Its scalar product with $(1,j,\ldots,j^{m-1})$ vanishes at at most $m-1$ residues. For sufficiently large $p$ relative to this fixed list, some listed combination avoids all these zeros. This last operator distinguishes the selected branches at their first new digit. An integral projector in the unnormalized classical lattice, or the required horizontal finiteness on $E$, does not follow merely from separation of the eigenvalues.
