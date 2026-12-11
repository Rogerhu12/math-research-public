# Exact third digit law at every residual scalar prime with independent lift matrices

Retain the hypotheses and notation of
[the simultaneous second-digit theorem](R2119-all-finite-lists-of-second-hecke-digits-jointly-with-the-actual-alternating-obstructions.md), including any finite list of away-from-$p$ primes, the admissible receiving primes $t$ and the conditioning on a compatible Frobenius class in $H K_p$. For each listed scalar prime $\ell$ the residual matrix is $I$ and $\ell=1\bmod p$. Fix a decomposition group at each such $\ell$. Put
$$
       D_\ell(t)=(\rho_t(\mathrm{Frob}_\ell)-I)/p\bmod p,\qquad
       a=(\ell-1)/(2p)\bmod p .
$$
The choice of lift basis inducing the fixed residual identification makes no difference to this matrix. Different choices of decomposition group conjugate it by the corresponding residual action.

**Theorem.** The matrices $D_\ell(t)$ for the scalar primes are independently uniform on their affine spaces of trace $2a$. They are independent of all the nonscalar second digits and of all the alternating lift matrices of the cited theorem. In particular
$$
              m_\ell(t)=\frac{a_\ell(f_t)-1-\ell}{p^2}+a^2\bmod p
$$
has relative probability
$$
                  \Pr(m_\ell(t)=b)=\frac{p^2+p(\frac b p)}{p^3}
                   \qquad(b\in\mathbf F_p),                     \tag{1}
$$
including $b=0$. Here probabilities are relative natural densities of primes. With probability $p^{-3}$ the matrix itself is scalar, in which case $a_\ell(f_t)=2\sqrt\ell\bmod p^4$, using the square root congruent to one. The last implication does not assert a converse.

## 1. All three coordinates by reciprocity

Let $A=\operatorname{ad}^0 M$ and $T=A^\vee(1)=\operatorname{Sym}^2 M$ as in
[the lift comparison](R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md).
We have $H^2(G_{\mathbf Q,p},T)=0$ by §1 there applied with base field $\mathbf Q$ (the three filtered characters are $0,1,2$ in cyclotomic notation). Here the subscript allows ramification at infinity as well. By localization at $\ell$ the map
$$
       H^1(G_{\mathbf Q,\{p,\ell\}},T)
                    \longrightarrow H^0(\mathbf F_\ell,T(-1))
$$
is onto. This is the tame residue map with cokernel mapping injectively into that degree-two group. The target is the entire three-space since the residual action is trivial there. Choose cocycles $Z_{\ell,j}$ for $1\le j\le3$ giving a basis of these residues.

For two allowed receiving primes $t,u$ take the difference cocycle $x$ with $x_p=0$ as in the second-digit proof. At $\ell$ it is unramified and
$$
               x(\mathrm{Frob}_\ell)=D_\ell(t)-D_\ell(u).
$$
Pair $x$ by cup-evaluation with each $Z_{\ell,j}$. The local invariants at $\ell$ are the three independent linear coordinates obtained by evaluating the residue basis on this trace-zero matrix. Indeed the unramified character of Frobenius value one paired with the Kummer uniformizer gives invariant one, so this pairing is perfect on the indicated quotient. There is no term at $p$ or away from $\ell,t,u$.

At a receiving prime $t$ let $C_{\ell,j}(t)$ denote the projection of $Z_{\ell,j}(\mathrm{Frob}_t)$ to $\mathbf F_p e^2$ along the other two eigenspaces of $T$, with $e$ generating the fixed rational line of $M$. These other eigenvalues are $d,d^2$, both different from one. As $Z_{\ell,j}$ is unramified here, this coordinate is intrinsic. Only the lower-left entry of $x$ pairs with $e^2$, and its Kummer valuation is $\Lambda_p/q_p(t)$. Consequently the local contribution is a fixed nonzero multiple of $C_{\ell,j}(t)/q_p(t)$, and at $u$ the negative of that expression with $u$ in place of $t$. This proves that the three coordinates of the difference matrix are the differences of the three projected values divided by the common fixed Fermat quotient, up to a fixed invertible linear change. The determinant $\ell$ fixes the trace of $D_\ell(t)$ to $2a$.

## 2. Independent residue translations

Work over the field $K=H\mathbf Q(M,\zeta_{p^2})$ of the second-digit proof. Fix Frobenius in the finite data from its §§1–3, before adjoining the new cocycles. At a scalar prime $\ell$, all those data have inertia of order prime to $p$: $H$ has such degree, the other second-digit fields are unramified there, and there is no degree $p$ cyclotomic field of conductor this $\ell$ used for a nonscalar digit. Take an inertia element over $K$ trivial on all those data with nonzero mod-$p$ tame parameter. This is possible by taking a prime-to-$p$ power of a tame generator in the indicated finite quotients. The values of the three new cocycles there are a basis of $T$, up to the common choice of tame generator, while all the other new triples vanish.

Conjugate this inertia element by lifts of unipotents on $M$. Its three values are transformed by the simultaneous symmetric-square action, as the element acts trivially on the coefficient module. The old data and the other triples are still unchanged. In an eigenbasis $e,f$ for the fixed receiving Frobenius on $M$, the unipotents $f\mapsto f+z e$, $z\in\mathbf F_p$, are all available by the nonsplit residual extension with full cyclotomic quotient. The row projecting to $e^2$ after this action in the basis $e^2,ef,f^2$ is
$$
                              (1,z,z^2).
$$
These rows span the three-dimensional dual by Vandermonde. Applying them to the fixed residue basis therefore spans all triples of projected values. Products of these elements add the shifts since they act trivially on $T$. Left translating a receiving Frobenius by them gives every shift of the triple independently, for each $\ell$. Counting on the finite quotient gives joint uniformity by Chebotarev, with the preceding digit data fixed.

Finally the commutators producing independent alternating matrices in [the uniform matrix theorem](R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md) remain trivial on every $Z_{\ell,j}$, since each is additive over the kernel of the action on $M$. The same independent translations of all the alternating entries apply after conditioning on the enlarged digit data. This proves the full independence assertion.

## 3. Reading the trace

Write $D_\ell(t)=\left(\begin{smallmatrix}a+h&v\\w&a-h\end{smallmatrix}\right)$. The determinant identity for $I-\rho_t(\mathrm{Frob}_\ell)$ gives
$$
                    m_\ell(t)=a^2-\det D_\ell(t)=h^2+vw .
$$
For each $h$, the number of pairs $(v,w)$ is $p-1$ unless $h^2=b$, in which case it is $2p-1$. Summing over $h$ gives (1). The scalar condition fixes all three parameters to zero. In that case the actual matrix is $\sqrt\ell\,I$ modulo $p^2$. Writing it as $\sqrt\ell\,I+p^2B$ over $\mathbf Z_p$ and expanding the determinant gives $\operatorname{tr} B=0\bmod p^2$, proving the final trace congruence.
