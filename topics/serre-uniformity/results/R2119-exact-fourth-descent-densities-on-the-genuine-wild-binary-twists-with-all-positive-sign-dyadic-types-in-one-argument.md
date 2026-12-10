# Exact fourth-descent densities on the genuine wild binary twists, with all positive-sign dyadic types in one argument

**Proved.** Fix $p>37,\ p\equiv5\bmod8$, an odd number of distinct primes $q_j\equiv3\bmod4$ with $q_j\equiv\sigma_j\bmod p,\ \sigma_j=\pm1$, and $Q=\prod_j q_j$. Fix $\eta=0$ or $1$, and a squarefree product $R_0$ of primes $r'\equiv3\bmod4,\ (r'/p)=-1$ with $\omega(R_0)\equiv\eta\bmod2$. An empty product is allowed. Vary one additional odd prime $r\ge5$ outside the fixed support, imposing
$$
 r\equiv3\bmod4,\quad (r/p)=-1,\qquad
       (q_j/r)=\kappa_j,\quad
     \kappa_j=\sigma_j(2^\eta R_0/q_j).
$$
Write $R=R_0r$. Choose one of the following fundamental binary discriminants, using the indicated sign $s=\operatorname{sgn}(d)$.

| $\eta$ | Actual binary discriminant parameter | Dyadic squareclasses of $pd$ |
|---|---|---|
| $0$ | $d=QR$ | $1,5$ |
| $0$ | $d=-4QR$ | $3,7$ |
| $1$ | $d=-8QR$ | $2,10$ |

In these three positive-sign families the prospective original Cartan field is $\mathbf Q(\sqrt{-2^\eta R})$, and the condition on $(q_j/r)$ is precisely its required value $\sigma_j$ at the pole $q_j$, by reciprocity for $q_j,r\equiv3\bmod4$. The third row has the true dyadic sign field $2$ or $10$ and Cartan field $-2$ or $-10$ locally, exactly as required by [the original dyadic calculation](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md). All three rows have positive standard sign by [the odd-pole sign theorem](R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point.md). In particular this includes the previously surviving wild quadratic types even when the only moving prime changes the actual Cartan field.

In each row compute the full two-Selmer dimension $1+2h$ of the signed system $g\otimes\chi_{pd}$ for any one admissible $r$, using [the absolute dyadic planes](R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md). This dimension is the same for every admissible $r$; $2h\ge2$. There is a fixed complement to rational torsion on which every alternating $2h$-square binary fourth-descent matrix occurs with exact relative natural prime density $2^{-h(2h-1)}$. Thus the proportion excluded from the original binary discriminants by the nonsingular fourth pairing is precisely
$$
                           \prod_{j=1}^{h}(1-2^{\,1-2j}).
$$
When $Q$ is a single pole, this is exactly half in all three rows. We count exclusions by this particular test. Nonsingular cases have rank zero with the two primary groups given in the [one-moving-prime theorem](R2119-an-exact-fourth-descent-density-for-every-fixed-list-of-signed-true-poles-with-one-moving-cartan-ramification-prime.md) at the corresponding $m=\omega(Q)$ and $2h$. As there, the original signed projection requires positive rank because the original point would have a true pole.

## A fixed complement, determined by a norm squareclass

Put $F=\mathbf Q(\sqrt p)$, $D=pd$, and $u_j=\kappa_j q_j$. The adjacent isogeny groups have the same dimensions $1,m+2$ in every row, with $S_\phi=\langle p\rangle,\ S_\psi=\langle-1,p,u_j\rangle$. Indeed in the odd unit row the dyadic isogeny images are the usual unramified line on the $\phi$-side and all unit squareclasses on the $\psi$-side. In the other two rows the full dyadic Kummer plane is $\langle\epsilon D,\sqrt p\rangle$ by the absolute theorem. Its two norm images are $-1,-p$, generating precisely all the rational unit squareclasses at two. Its Hilbert orthogonal for the opposite isogeny is $\langle p\rangle$. At every $q_j$ the first isogeny image is zero and the second is full, at every $r'\mid R$ both are unramified, at $p$ both are $\langle p\rangle$ since $(d/p)=-1$, and at infinity the first is positive and the second full. These give exactly the displayed global groups. In particular the full Selmer projection to its isogeny norm is injective, since the opposite rational kernel point accounts for $p$.

The class $\alpha=\epsilon\sqrt p\,2^\eta R$ belongs to full two-Selmer directly on the modular parameters. It is totally positive, and at $p$ the factor $\epsilon2^\eta R$ is a square unit since $(2^\eta R/p)=-1$. At every inert shifted support prime its odd valuation and nonsquare norm give the local Kummer generator. At every $q_j$ its two coordinates are square: the quartic character of $\epsilon\sqrt p$ is $(-1/q_j)(q_j/p)_4=-\sigma_j$, and $(2^\eta R/q_j)=-\sigma_j$ by the prescribed pole sign. At two in the first row the factor $R\equiv3\bmod4$ cancels the dyadic unit restriction of the quartic character as in the odd-pole sign theorem, giving an unramified class. In the other rows the ratio $\alpha/(\epsilon D\sqrt p)$ has the rational unit squareclass $sQ$ over $F_2$, which is square since $s=-1,\ Q\equiv3\bmod4$ and $F_2/\mathbf Q_2$ is unramified quadratic. This proves full membership outside the original-point assumption. Adding the rational torsion class gives the fixed element
$$
                            a=sQ\sqrt p,\qquad \mathrm N a=-pQ^2 .
$$

In full two-Selmer take the subspace on which the norm is square locally at the moving $r$. It complements the rational torsion, whose norm $-1$ is nonsquare at $r$. The rational norm squareclasses meeting this condition lie in the fixed space $\langle-p,u_j\rangle$, because every $(u_j/r)=1$. This complement is literally the same subspace of $F^\times/F^{\times2}$ for every admissible $r$. In fact its local condition at its old moving prime is zero, since the nonzero line there has nonsquare norm. At any new moving prime the old class is unramified with square norm, and therefore is square in the unramified quadratic completion at this odd prime. At every fixed inert support prime $r'\mid R_0$, the ratio of two allowed moving primes is a rational unit, hence square in $F_{r'}$. At $p,q_j$ the ratio is locally square by their prescribed symbols. At two it belongs to a rational unit squareclass $1$ or $5$, hence becomes square in $F_2$, preserving each row's explicit full Kummer plane. The real sign is constant and the remaining good places give the unramified condition. This proves inclusion in either direction, hence equality.

The complement has even dimension by the positive-sign Selmer parity and contains $a$; thus it has dimension $2h\ge2$. By injectivity of the norm projection it has a basis $a,\beta_c$ with the remaining norms $n_c=\prod_j u_j^{c_j}$ for independent binary columns $c$. This follows by using the $-p$ coordinate supplied by $a$ to remove that coordinate from the other basis elements. For $m=1$ the complement is bounded by the two-dimensional norm space $\langle-p,u_1\rangle$, so $2h=2$.

## Applying the governing cochains

Over $G_F$ the two scalar records for each fixed class and its conjugate are jointly independent just as in the one-moving-prime density proof. Equivalently use the squareclasses $a,-1,\beta_c,n_c$. The pairwise valuation differences above $q_j$ detect the independent columns $c$; next the odd valuation at $p$ detects $a$, the pole exponents detect the $n_c$, and the real field detects $-1$. Both inputs of every fourth pairing vanish at any new or old moving prime. Thus the comparison of cup-product trivializations and the independent central commutators in the one-moving-prime theorem apply without change. Partition by the finitely many local squareclasses needed for that comparison, including those at $R_0$; on each partition the two twists agree locally at all fixed bad places. Chebotarev yields the uniform matrices and the density stated above.

The auxiliary Frobenius refinement in that theorem also applies: it suffices that the unramified pole primes of the auxiliary field have coordinate functionals spanning the dual of the space of columns $c$. This is a genuine wild twist result for the $2,10$ row; the dyadic squareclasses $6,14$ excluded from original inputs are not used.
