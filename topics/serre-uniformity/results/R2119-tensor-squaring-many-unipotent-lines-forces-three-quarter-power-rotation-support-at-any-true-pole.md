# Tensor squaring many unipotent lines forces three-quarter-power rotation support at any true pole

**Proved.** Let $p>37$ be exceptional for a non-CM $E/\mathbf Q$. Write $J=j(E)$, $K$ for the actual quadratic field and $T$ for the order-$p+1$ projective nonsplit torus. Use the individual marked CM systems of [the real-cusp theorem](R2119-every-large-allowed-cm-rotation-at-integral-invariants-and-a-square-root-bound-at-the-real-cusp.md), separately for every system and coefficient embedding. Count individual $T$-characters in the support, not just their orders. For $p\equiv1\bmod4$ one may moreover prescribe **either** cubic orientation or **either** eigenvalue of any transposition in the three-pairing marking and count only the $T$-characters occurring jointly with that label. For each of these counts $r$ we have, for sufficiently large $p$ depending on $\epsilon$,
$$
                         r\gg_\epsilon p^{3/4-\epsilon}.             \tag{1}
$$
In particular there is a represented order $\gg_\epsilon p^{3/4-\epsilon}$ in every indicated case, unconditionally in $J$, $K$, and the factorization of $p+1$.

For integral invariants [the joint-label theorem](R2119-simultaneous-ternary-labels-at-every-large-rotation-and-the-rank-in-each-large-ring-subextension.md) and the real-cusp theorem already give all sufficiently large orders. The point of (1) is the remaining case: **any one true pole**, even of first possible width and with no lower bound on its residue characteristic beyond the forced congruence. The method uses the whole leading row modulo that pole, then converts its tensor square to a collection of rows with a common pure quadratic phase. All the dimension estimates below work in the residue field itself.

## 1. A dimension inequality in cross-characteristic

Let $\mathbb F$ be algebraically closed of characteristic zero or prime to $2p(p^2-1)$. Write $V$ for the quartic principal series of $\mathrm{PGL}_2(\mathbf F_p)$ when $p\equiv1\bmod4$, or its quartic cuspidal representation when $p\equiv3\bmod4$, with reduction in the indicated characteristic. Fix an upper unipotent group. Its nontrivial index lines are one-dimensional. Suppose a $T$-stable subspace $W$ contains $b$ distinct nontrivial index lines. Then
$$
               (\dim W)^2\ \ge\ \frac{p-1}{8}
                                     \left(\frac b2-1\right).        \tag{2}
$$

Here are details of the finite model. Put $s=(-1/p)$, and choose a nontrivial additive character $e$ with values in $\mathbb F$. On restricting to $\mathrm{SL}_2(\mathbf F_p)$ the representation is the sum of the parity-$s$ spaces of the finite Weil representations for $e$ and for $e(d\,\cdot)$ with $d$ a nonsquare. Parity means $f(-x)=s f(x)$. We verify the description to fix all characteristic issues. For $g=\left(\begin{smallmatrix}a&b'\\c&d'\end{smallmatrix}\right)$ with determinant one, set $G=\sum_x e(x^2/2)$. The full operators are
$$
 \begin{cases}
 (c/p)G^{-1}\displaystyle\sum_y
       e\!\left((a x^2-2xy+d'y^2)/(2c)\right) f(y),&c\ne0,\\
 (a/p)e(ab'x^2/2) f(ax),&c=0.
 \end{cases}                                                        \tag{3}
$$
These are a representation by completing the intermediate square: for two nonzero lower left entries $c,c'$ its quadratic coefficient is the lower left entry $c''$ of the product divided by $2cc'$, giving $G$ times the quadratic character of $c''/(cc')$ when nonzero and the usual delta sum when zero. The remaining exponent is the displayed product kernel by determinant one; upper triangular factors act by substitution. Here $G^2=sp$. The central element $-I$ acts by $s$ times reflection.

In characteristic zero the full trace for $\operatorname{tr}g=v\ne2$ is $((v-2)/p)$ by (3). For noncentral $v=2$ the two full traces for the two additive characters are opposite Gauss sums, by conjugation to a unipotent. Projecting to parity $s$ means taking half the sum of traces at $g$ and $-g$. Thus off $v=\pm2$ the trace of the two parity pieces together is
$$
                   ((v-2)/p)+s((v+2)/p).
$$
At noncentral $v=\pm2$ it is $s$ and at the center it is $p+s$. These are precisely the stated quartic characters restricted to determinant one. Indeed in the split regular case the two symbols for $v\pm2$ agree and equal the quadratic character of an eigenvalue. In the nonsplit regular case they are opposite, and $((v+2)/p)$ is the quadratic character of the eigenvalue in the norm-one group, as follows from $v+2=(\lambda+1)^2/\lambda$ and $\lambda^p=\lambda^{-1}$. The quartic inducing character restricts on this group to that quadratic character. This verifies the claim by the principal and cuspidal character tables. All formulas can be reduced at the given characteristic. Ordinary irreducibles remain absolutely irreducible over the algebraically closed residue field since the group order is invertible (equivalently reduce the split matrix units by character orthogonality). Thus the characteristic-zero identity of representations gives the same direct sum over $\mathbb F$.

Each parity piece contains one square class of nonzero indices, because the translation in (3) acts at $x$ by the character of $x^2/2$ for the chosen additive scale. Choose the piece containing at least $b/2$ of the given lines. Its intersection with $W$ contains the vectors
$$
                     \delta_y+s\delta_{-y},\qquad y\in Y,
$$
for distinct nonzero labels up to sign, $|Y|\ge b/2$. This intersection is stable under $T^2$, which lies in the projective special linear group. Lift each of its nonidentity elements to determinant one. There are $(p-1)/2$ such elements. They have $c\ne0$ and all $a/c$ are distinct, since $T$ acts freely on the projective line. Up to nonzero scalars their translates of our vectors are therefore
$$
          f_{t,y}(x)=e(A_t x^2)\big(e(B_t y x)+s e(-B_t y x)\big),
               \quad A_t=a/(2c),\quad B_t=-1/c.                    \tag{4}
$$
Here the appropriate additive character for this piece is used throughout.

## 2. Separating one tensor coordinate

Take the squares $f_{t,y}\otimes f_{t,y}$ in the tensor square of this intersection. Under the single invertible substitution $x=(u+v)/2,\ x'=(u-v)/2$ they become
$$
               w_{t,y}\otimes u_t+s\,u_t\otimes w_{t,y},
$$
where the functions of one variable on the right are
$$
  u_t(x)=e(A_t x^2/2),\qquad
  w_{t,y}(x)=u_t(x)\big(e(B_t y x)+e(-B_t y x)\big).
$$
For each fixed $t$ the $w_{t,y}$ are linearly independent by the ordinary additive Fourier basis over $\mathbb F$.

The $u_t$ have rank at least $(p-1)/4$. Indeed, they are rows of the additive Fourier matrix restricted to the columns $x^2$ (up to the fixed factor $1/2$), with duplicate columns ignored. Let $I$ be the row set of size $(p-1)/2$ and $C$ the column set of size $(p+1)/2$. Every additive translate $I+h$ has the same restricted rank, since it just scales the columns. Choose any basis of $|C|$ rows of the full restricted matrix, of full column rank by Fourier inversion. Its intersection with a random translate has mean $|I||C|/p$, proving the claim without any nonvanishing assertion about Fourier minors.

Select $k_0\ge(p-1)/4$ independent $u_t$ and make them the initial vectors $e_1,\ldots,e_{k_0}$ of a basis of the full function space. For the corresponding $t=t_i$, project the span of the $w_{t_i,y}$ to the coordinates strictly above or strictly below the index $i$ (meaning larger or smaller index), obtaining ranks $d_i^+,d_i^-$. Their sum is at least $|Y|-1$. The symmetrized or antisymmetrized tensors have span of dimension at least $\sum_i d_i^+$. In fact for each $i$ choose $d_i^+$ vectors independent after projection to the larger indices. In any relation take the largest index $i$ occurring, and inspect the tensor entries $(i,j)$ with $j>i$. These entries see just those chosen vectors for $i$, forcing their coefficients to vanish. The reverse order gives the other bound $\sum_i d_i^-$. Consequently the tensor span has dimension at least $k_0(|Y|-1)/2$. The change of variables preserved dimension and the original tensors belong to a space of dimension at most $(\dim W)^2$. This proves (2).

## 3. Every primitive first norm gives a whole line in one reduced subspace

Assume now $q$ is any pole prime. Then $q\equiv\pm1\bmod p$ and $q\ge2p-1$, so the above cross-characteristic argument applies. Work over a sufficiently large finite extension of $\mathbf Q_q$, reducing into $\overline{\mathbf F}_q$. Fix the cusp, the local embedding and all marking conventions **once** for $q$. Write $w=p,2p,3p$ according to the system, $z$ for the local parameter and $v_q(z)=-v_q(J)/w\ge1/3$.

Use the primitive norm set of [the missing Gross rotation theorem, §§2–4](R2119-a-missing-gross-rotation-bounds-the-whole-denominator-almost-linearly-in-the-level.md) or [the three-pairing theorem, §3](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md). It consists of $p^{1/2-o(1)}$ distinct $a$ in $[\sqrt p/10,\sqrt p/5]$ prime to the low auxiliary level. For each $a$ ordinary class inversion isolates a unit coefficient at $a$ with no other term through indices less than $4a$. More precisely the assertion applies to every translate of the normalized cyclic vector $v$ that supplies the newform on this component. The coefficient at $a$ is the unit times the normalized index row $w_a$, supported on the nonzero additive index $i_q(a)$ at $p$, and on the indicated low-level index when present. The labels $i_q(a)$ are distinct by the fixed scaling at this cusp. At three the index line is one of the two cubic lines. At two the factor is one-dimensional.

We recall why the unit normalization remains valid **as a row** after reduction. Take the lattice generated by the finite deck translates of $v$ in the common finite model for the ordinary class twists, identified by their unique diagonal fixed vectors as in the cited proofs. The normalized first row is integral on that lattice by the integral expansions at the good cusp. Diagonal translation makes every normalized row at indices prime to $w$ integral, and it takes value one on $v$. Equivalently at those indices the actual coefficient of any translate is the scalar newform coefficient times this common row. The integral lattice is a full stable lattice; its reduction is the irreducible tensor of the stated types since $q$ is prime to the finite group order. In particular the normalized row survives and spans the corresponding index line on the dual. No unit assertion is needed about the remaining newform coefficients. They are integral on translates, even at indices divisible by $p$; class averaging and the group projectors have unit denominators at $q$ for large $p$. These assertions use the good-model integral cusp calculation of [the leading-functional theorem, §§1–2](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md). In the pairing case one can use the separate diagonal scalings at $p$ and three for the normalized row at any pair of nonzero indices.

Let $P$ be the sum of the projectors for the occurring characters of $T$, or for the occurring pairs on $T\times D_0$ in the ternary refinement, with $D_0$ the order-three group or a chosen order-two group. It is a union of rational orbit projectors, independent of the embedding, by the ordinary class-twist theorem and §1 of the joint-label theorem. Put $B=1-P$. The missing point projections vanish in the Mordell–Weil tensor. Since $B$ is fixed by inversion, the abelian cusp logarithm therefore vanishes on **every** differential obtained by applying $B$ to a deck translate of $v$, just as for the special test differential in the cited denominator proofs. After the class inversion for $a$, division by $z^a$ gives
$$
       \frac{\psi(\mathfrak a)}a\,w_a(Bv')+
          \sum_{j\ge4a} c_j(v')\frac{z^{j-a}}j=0
$$
for each translate $v'$, with $c_j(v')$ integral and $\psi(\mathfrak a)$ a unit. The tail has valuation at least $2a v_q(z)>0$, using $v_q(j)\le j/(q-1)$. Consequently
$$
                         \overline{w_a}\,\overline B=0              \tag{5}
$$
on the entire reduced lattice. The point here is to use all translates in the test, instead of bounding only a diagonal trace of a projector.

In the ordinary situation (5) places all these $p$-index lines in the dual occurring $T$-subspace. Its dimension is $r$, since restriction of the quartic finite type to $T$ is multiplicity free, regular in the principal case and regular minus the two quartic labels in the cuspidal case. The dual has the same finite model, by the rational character formula, and reduction preserves the ranks of the individual idempotents. With a transposition at three, project (5) on the right to either eigenvalue. The cubic row has nonzero projection to each since a transposition interchanges the two distinct cubic lines and $q\ne2,3$. Thus all $p$-lines belong to the occurring space for each chosen transposition sign. With the cubic group, at least half the $a$ have the same cubic index. Apply the argument there; the two orientation counts are equal by simultaneous inversion of the joint labels. These arguments also work with the inverse convention on the dual.

We have obtained in every case a single $T$-stable subspace of dimension $r$ containing $b\ge p^{1/2-o(1)}$ distinct nontrivial index lines in the residue characteristic. This is where the ordinary class twists, rather than parallel integral translates within one form, supply the extra power. Bound (2) proves (1). Finally, characters of order at most $X$ in $T$ number at most $X\tau(p+1)$; this gives the order assertion. As usual any fixed positive tolerance absorbs the divisor and Siegel losses. All estimates are for sufficiently large $p$ in terms of the tolerance.

The estimate does not show that order $p+1$ itself occurs at every nonintegral point. It gives support beyond the square-root scale without a bound on the number of distinct prime factors of $p+1$.
