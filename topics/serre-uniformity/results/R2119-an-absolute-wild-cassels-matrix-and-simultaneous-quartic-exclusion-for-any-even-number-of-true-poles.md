# An absolute wild Cassels matrix and simultaneous quartic exclusion for any even number of true poles

**Scope on the original locus.** By [the actual binary root-number theorem](R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point.md), R2097 already excludes this entire dyadic type for an actual point. The matrix and its realizability statements below concern the indicated modular twists with the displayed subset of local conditions.

**Proved.** Use the notation of [the strict dyadic descent](R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md). In particular $g$ is the signed level-$4p$ system, $D=pd$, and $F=\mathbf Q(\sqrt p)$ with fundamental unit $\epsilon$ of norm $-1$. Let $d=-8q_1\cdots q_m$, where $m$ is positive and even, the $q_i$ are distinct odd primes congruent to $3\bmod4$, and every $q_i$ is a true pole of the original point. The original prime is still $p\equiv5\bmod8$. The [original Cartan-field identity](R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md) gives $K=\mathbf Q(\sqrt{-2})$. For
$$
 t_i=[q_i\equiv3\bmod8],\qquad x_i=p^{t_i}q_i
$$
the original pole signs give $q_i\equiv(-1)^{1-t_i}\bmod p$. Indeed $\chi_K(q_i)=(-2/q_i)$ is positive for residue $3\bmod8$ and negative for residue $7\bmod8$. Each $x_i\equiv7\bmod8$. The calculation below applies to the modular twist for every support satisfying these displayed congruences, independently of existence of an original point.

Let $h$ be the odd narrow class number of $F$. Write $\mathfrak p$ for its prime above $p$. For each $i$ select a prime $\mathfrak q_i\mid q_i$ of $F$ and a totally positive generator $\xi_i$ of $\mathfrak q_i^h$. Its norm is $q_i^h$. For each unordered pair, name the indices $i,j$ in the unique order satisfying $(q_i/q_j)=+1$. This order exists by quadratic reciprocity since both primes are $3\bmod4$. Define an alternating binary matrix $C$ with zero diagonal and off-diagonal signs
$$
 (-1)^{C_{ij}}=
 \left(\frac{\xi_i}{\mathfrak q_j}\right)
 \left(\frac{\xi_i}{\mathfrak p}\right)^{t_j}
 (-1)^{\sum_{k\ne i,j}
          [(q_i/q_k)=-1][(q_j/q_k)=+1]} .                       \tag{4}
$$
Here and below a bracket has value zero or one. Changing the generator by a totally positive unit changes it by a square, because the fundamental unit has norm $-1$. Conjugating either chosen prime does not change the symbols: at $q_j$ this follows from $(q_i/q_j)=1$, and at $p$ the two residue maps agree. Then
$$
 \dim\operatorname{Sel}_{2,\lambda}(g\otimes\chi_{pd})=
                  1+\dim_{\mathbf F_2}\ker C.                    \tag{5}
$$
In particular every original signed projection point of this type forces $\det C=0$. In the two-pole case its necessary condition is the single quartic residue identity $(\xi_i/\mathfrak q_j)(\xi_i/\mathfrak p)^{t_j}=+1$. For $m=0$ the conventional empty determinant is one and the computation gives rank zero.

To prove the formula, note that $D_2$ is $6$ or $14$ since $p\prod_iq_i\equiv1\bmod4$. Thus at two $L_\phi=\langle 2,p\rangle,\ L_\psi=\langle-1\rangle$. At all $q_i$ the odd ramified twist of the good system has split source two-torsion and nonsplit target two-torsion, so $L_\phi=0,\ L_\psi$ is full. At $p$ both conditions are $\langle p\rangle$, and at infinity the first condition is zero and the second full. All other finite conditions are unramified. It follows that
$$
 S_\phi=\langle p\rangle,\qquad S_\psi=\langle-1,x_1,\ldots,x_m\rangle.
$$
Indeed on the first side $2$ is a unit nonsquare at $p$. On the second side the dyadic condition forbids odd dyadic valuation and uniquely determines the exponent of $p$ from the odd prime exponents. Both $-1$ and all $q_i$ are squares modulo $p$.

Compute the Cassels pairing on $x_i,-x_j$. The rational connecting class $-1$ is in its radical, so this is its entry on $x_i,x_j$. A global Shapiro lift of $x_i$ is
$$
                \alpha_i=\xi_i(\epsilon\sqrt p)^{t_i}q_i^u2^b.
$$
Its norm represents $x_i$. At $\mathfrak p$, the true local Kummer line is $\langle\sqrt p\rangle$. The reductions of $2$ and $\epsilon$ are nonsquares, the latter because its square is $-1\bmod\mathfrak p$ and $p\equiv5\bmod8$. The reduction of $q_i$ is a square. Consequently the choice
$$
                     b=[(\xi_i/\mathfrak p)=-1]+t_i\pmod2
$$
makes $\alpha_i$ a true lift at $p$. At $q_i$ the valuation pair consists of one odd and one even entry. The true lift is unique since $L_\phi=0$, and must have valuations of opposite parity since its norm has odd valuation. Multiplying by $q_i$ changes both parities, so choose $u$ to match the ordered valuation pair there. The resulting diagonal local correction is a unit. Its Hilbert symbol against the unit $-x_j$ at $q_i$ is trivial. The lift is totally positive at infinity, and $-x_j$ is square at two.

At $q_j$, the input $x_i$ is locally square, since both $p$ and $q_i$ are squares there. Its unique true lift is therefore zero. The two coordinates of $\alpha_i$ are units with equal squareclass, and pairing against the odd valuation of $-x_j$ gives the residue of $\alpha_i$ at $\mathfrak q_j$. At split primes of $F$ the quadratic residue symbol of $\epsilon\sqrt p$ is $\chi_{-4}\chi_{p,4}$, with $\chi_{p,4}$ either quartic character of conductor $p$, as in [the absolute pole matrix](R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes.md). In the two pole congruences it gives $(-1)^{t_j}$, and $(2/q_j)=(-1)^{t_j}$ as well. Using the expression for $b$ gives exactly the first two symbols in (4).

At a third $q_k$ the global lift has unit coordinates. A square $x_i$ has true lift zero; a nonsquare unit has the same squareclass as $-1$, whose true lift is $\epsilon D$, of odd valuation in each coordinate. Thus the valuation parity of the diagonal correction is $[(q_i/q_k)=-1]$. The unit $-x_j$ is nonsquare there exactly when $(q_j/q_k)=+1$. This yields the last factor in (4). At all other places the unramified calculation contributes one. The pairing is alternating and the isogeny kernel correction has dimension $\dim S_\phi-1=0$, so its radical has dimension precisely the right side of (5). The original point requires positive Mordell–Weil rank by the original signed projection theorem, while the rational two-primary torsion already contributes one Selmer dimension. This proves the determinant condition.

### Independence subject to all the displayed original pole congruences

For any fixed $p$, any positive even $m$, and any prescribed list of the $t_i$, the above congruence family realizes every alternating binary matrix. This assertion concerns the modular twist and the listed necessary original local conditions. Establishing existence of original exceptional points is a separate question.

Choose primes inductively, imposing $(q_i/q_j)=+1$ for every $i<j$. The extra sum in (4) then vanishes: an index $k$ giving $(q_i/q_k)=-1$ must be less than $i$, in which case $(q_j/q_k)=-1$ too. Having chosen the primes up to $j-1$, put
$$
 L=F(\sqrt{\xi_i},\sqrt{\xi_i^\tau}:i<j),\quad
 H=\mathbf Q(\zeta_{8p\prod_{i<j}q_i}),
$$
where $\tau$ is the nontrivial conjugation of $F$. Valuations at the separate conjugate primes above the $q_i$ prove independence of all $2(j-1)$ indicated squareclasses. The group over $F$ is the full elementary abelian sign group. Conjugation by a lift of $\tau$ exchanges the two signs in each pair, so the commutator subgroup over $\mathbf Q$ is the full diagonal sign subgroup with one independent simultaneous flip per pair. Its fixed field is $F(\sqrt{q_i}:i<j)$ by the norm identities and degrees. This field lies in $H$, so is exactly $L\cap H$.

By the Chinese remainder theorem choose a cyclotomic Frobenius class imposing the prescribed residues of $q_j\bmod 8p$ and $(q_i/q_j)=1$ for all earlier $i$. The latter can be imposed as $(q_j/q_i)=-1$ by reciprocity. This Frobenius fixes $F(\sqrt{q_i}:i<j)$. It can therefore be combined with any diagonal sign vector in $\operatorname{Gal}(L/F)$. Chebotarev gives infinitely many $q_j$ for each choice. Those signs give all values of the first symbols in (4), independently, and the factors at $\mathfrak p$ were already fixed. This constructs every matrix in (4), including nonsingular matrices of all even sizes. Each nonsingular support excludes the original point at that $p,d$.
