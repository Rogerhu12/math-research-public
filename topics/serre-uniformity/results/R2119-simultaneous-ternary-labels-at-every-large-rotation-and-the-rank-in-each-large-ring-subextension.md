# Simultaneous ternary labels at every large rotation and the rank in each large ring subextension

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $p>37$ exceptional, $K$ its actual nonsplit quotient and $L$ its projective field. Put $n=p+1$, $T=\operatorname{Gal}(L/K)$, $M=\mathbf Q(\sqrt{-3})$ and $F=M(\sqrt[3]J)$. Use the [three-pairing quotient](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md) $A$ of dimension $h=h(-3p)$ when $p\equiv1\bmod4$. The three-pairing deck group is $S_3$, with standard representation $V_3$.

For fixed $\epsilon,\eta>0$, at any $p$-deck rotation $\nu$ of order $m\ge p^{1/2+\epsilon}$ the following holds for sufficiently large $p$:
if **either** nontrivial character of the order-three subgroup of $S_3$, or **either** eigenvalue of **any** transposition, paired with this $\nu$, is missing at even one coefficient embedding of the centered marked point, then
$$
               \log^+|J|\ll_{\epsilon,\eta}p^{1/2+\eta},\qquad
               \log\operatorname{den}(J)\ll_{\epsilon} p^{1+\epsilon}. \tag{1}
$$
The first conclusion is independent of the second. In particular all these joint labels occur for integral $J$ as $p$ grows. The coprimality of $m$ with three is **not** assumed. In the noncube case this tests each orientation, including when its character is tied to the $p$-rotation over the arithmetic field. The denominator conclusion for these joint projectors will be proved separately below.

## 1. Joint rational projectors

Use a fixed order-three subgroup or one chosen transposition subgroup $D_0$ and an indicated character $\xi$ of it. Let $B$ be the sum of the character projectors for the Galois orbit of $(\nu,\xi)$ on $T\times D_0$. This is rational, fixed by inversion, and $n|D_0|B$ has integral coefficients of polynomial size. Its complement on the two local factors is understood via the finite types. The coefficient field of $A$ has maximal abelian subfield $\mathbf Q(\sqrt p)$, by §1 of the three-pairing theorem. It is disjoint from $\mathbf Q(\zeta_{3n})$ since $p$ is prime to $3n$. Hence omission at one embedding annihilates the whole joint orbit at every embedding, by independent conjugation in the rational Mordell–Weil tensor. This uses the deck group on the marked cover even when the two *arithmetic* fields intersect.

Let $E_i$ and $E'_j$ denote nontrivial unipotent index projectors in the two factors at the chosen cusp. At three the unipotent image is the unique order-three subgroup. For any nonzero indices consider
$$
                   Z_{i,j}=\operatorname{tr}((E_i\otimes E'_j)B).
$$
For a transposition $Z_{i,j}$ equals half the ordinary $p$-projector trace at order $m$: the transposition swaps the two orthogonal cubic lines, so either eigenprojector has diagonal entries $1/2$. When $D_0$ is cubic and $3\nmid m$, $Z_{i,j}$ is the full ordinary trace since both cubic characters are in the orbit independently. When $3\mid m$, it is the trace against $E_i$ of the sum of $p$-projectors for powers $\nu^u$ with $u\in(\mathbf Z/m)^\times$ in one prescribed residue class modulo three, determined by $j$ and the original pair. In particular there are $\varphi(m)/2$ of them.

For this last projector the mean absolute value of the Fourier sums of the selected powers on $T$ is $\ll\tau(m)$. In fact impose coprimality by $\sum_{d\mid(m,u)}\mu(d)$, keeping only $3\nmid d$. For each such $d$ the indices with $d\mid u$ and $u$ in the prescribed class form one progression modulo $3d$. Its Fourier sum has modulus $m/(3d)$ on a fraction $3d/m$ of the dual group and is zero elsewhere. By the uniform bound on each nonidentity torus matrix coefficient in [the real-cusp theorem, §2](R2119-every-large-allowed-cm-rotation-at-integral-invariants-and-a-square-root-bound-at-the-real-cusp.md), each of the three cases therefore gives
$$
                 1\ge Z_{i,j}\ge\frac{\varphi(m)}{4n}>0               \tag{2}
$$
for large $p$. Indeed the main term is at least $\varphi(m)/(2n)$, and the error $O(\tau(m)/\sqrt p)$ is smaller than half this for the specified orders. The upper bound is the rank-one projector estimate. This holds uniformly in the cusp and its scalings.

## 2. Actual cusp estimates

For the complex bound repeat §1 of the real-cusp theorem with the integral combination $n|D_0|B$ instead of $n A_m$. More precisely, the combination still sends the centered marked point to zero on all conjugate forms, and maps componentwise cusp differences to torsion. The cyclic steps and the polynomial torsion bound in [the full-height proof](R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md) apply to each translate. The new operator is a polynomially bounded sum of deck maps, so for each ordinary class $C$ the resulting periods satisfy exactly the same bound $p^{O(1)}e^{-b_C t}$ with $b_C$ the minimum of $p$ and the first ideal norm of $C$, and $t=-\log|z|$ for the parameter of width $3p$. Consequently (2) of the real-cusp theorem would force all path integrals to vanish by class-by-class reciprocity. On taking a primitive norm $a$ prime to six as in its §3 and both additive projectors before applying $B$, the single leading coefficient becomes $\psi(\mathfrak a) Z_{i,j}$ with the cusp labels of $a$. This follows by the two rank-one index lines, using the common normalized coefficients of §3 of the three-pairing theorem. Bound (2) contradicts the integrated gap through $4a$ just as in the real-cusp theorem.

At a pole $q$ the same rank-one argument and the local abelian logarithm of the three-pairing theorem give
$$
       v_q(Z_{i_q(a),j_q(a)})\ \ge\ 2a\,(-v_q(J))/(3p)
$$
for all the distinct primitive norms $a$ there, after choosing one embedding at $q$. Indeed the leading coefficient apart from the trace is a unit, $q\ge2p-1$ is prime to the projector denominators and the terms of index $s\ge4a$ after division by $z^a$ have valuation at least $(s-a)v_q(z)-s/(q-1)\ge2a v_q(z)$. The local $T$-conjugation normalizing the cusp changes $i_q(a)$ to a common nonzero scaling of $a\bmod p$. At three any conjugation preserves the cubic subgroup; it can interchange its characters, and a change of transposition has no effect on the half-diagonal formula. Thus just the two choices of $j$ at a fixed orientation suffice, independently of the pole.

For each such $j$ the traces $Z_{i,j}$ over all $i\ne0$ are the Galois conjugates of $Z_{1,j}$ over $\mathbf Q(\zeta_3)$ counted with multiplicity: $B$ is rational, the finite characters are rational, and the roots defining $E_i$ are independently conjugated. Multiplication by $3p n |D_0|$ clears all denominators. Taking the absolute norm over $\mathbf Q(\zeta_{3p})$ accounts for both $j$ and every $i$. Its logarithm is $O(p\log p)$ by (2), while the lower bound from the displayed valuations is $(2/(3p))(\sum a)\log\operatorname{den}(J)$. For each fixed $q$ the required embeddings are distinct. Now $\sum a\gg_\alpha p^{1-\alpha}$ for each $\alpha>0$ by the same primitive ideal count. This proves (1).

## 3. Arithmetic ranks with bounded or no auxiliary fields

For this section assume $J$ is integral, or more generally
$\log\operatorname{den}(J)\le(1-\delta)h(J)$ for fixed $\delta>0$. Here $h(J)$ denotes logarithmic height, not the class number. Then $\log^+|J|\ge\delta h(J)\ge p^{1-o(1)}$ by the height lower bound used in the real-cusp theorem, so the above joint labels all occur. Put
$$
       L_0=L^{T[6]},\qquad n_0=n/(6,n).
$$
For each divisor $d\mid n_0$ write $L_d$ for the subfield of degree $d$ over $K$ (the subscript $0$ always denotes the full indicated quotient). These are all in the ring class field of $K$ of conductor $p$ by [the restricted ramification theorem](R2119-simultaneous-depth-all-cm-rotations-and-one-curve-relative-rank-including-integral-invariants.md). Fix $\gamma>0$ and write $B_p=O_\gamma(p^{1/2+\gamma})$ for a common nonnegative error bound, also allowed to depend on $\delta$.

* For $p\equiv3\bmod4$, with the indicated Gross factors of the restricted ramification theorem, put $A^*=A_e^{\delta_2^e}$, where $\delta_2$ denotes the original binary sign and $h_e=2^e h(-p)$. Then
$$
  \operatorname{rank}A^*(L_d)\ge h_e(d-B_p),\qquad
  \operatorname{rank}A^*(L_d^{\langle c\rangle})\ge h_e(d-B_p)/2.    \tag{3}
$$
Here and below $c$ is complex conjugation. This follows directly from the real-cusp theorem. In particular $e=0$ uses only $L_d$.
* For $p\equiv1\bmod4$, let $A,h$ be as above. If $F\subset L$, (3) holds for $A,h$ in place of $A^*,h_e$, **without adjoining $F$** to $L_d$, even when the three-pairing characters are entangled with rotations.
* For $p\equiv1\bmod4$ and $F\not\subset L$ one has
$$
    \operatorname{rank}A(L_d F)\ge 2h(d-B_p),\qquad
    \operatorname{rank}A((L_d F)^{\langle c\rangle})\ge h(d-B_p).
                                                                    \tag{4}
$$
If $K\ne M$, the sharper descent is as follows. When $J$ is a rational cube, each of $A,A^{\chi_M}$ separately satisfies (3) over $L_d$ with dimension $h$. When $J$ is a noncube, (3) holds for $A,h$ with $L_d$ replaced by $L_d(\sqrt[3]J)$ and with the real cube root used in the fixed-field bound.

To prove these assertions work in each complex coefficient embedding of the Mordell–Weil tensor. The cyclic maps to the rational factor separate the points on the full isotypic space up to torsion, as explained in §2 of the three-pairing theorem. On the centered marked point, elements of $\operatorname{Gal}(LF/K)$ act by the pair of corresponding deck changes. The operations on the marked curve commute with arithmetic. Equivalently the map from the dual finite type to the point space, given by applying the corresponding translated cyclic maps, intertwines the restricted action, up to the inverse convention for characters. Explicitly, the full space is the tensor of the finite deck representation with the point space of $A$ at this embedding; evaluating its first factor against a linear functional gives the separating maps. Arithmetic acts on the second factor. Thus any nonzero projected component for a one-dimensional joint deck label gives the corresponding arithmetic weight whenever the group acts through that pair of abelian groups. In a direct product with $S_3$, a nonzero component for the given rotation supplies the entire irreducible standard representation on the other factor by the same map.

The only quadratic subfields of $L$ are $K$, $\mathbf Q(\sqrt p)$ and their third quadratic partner for $p\equiv1\bmod4$: the dihedral abelianization has order four, and the determinant squareclass gives the second field. Both the latter two ramify at $p$ while $K$ does not. Therefore for $K\ne M$ the intersection $F\cap L$ is trivial, since every nontrivial Galois quotient defining a subfield of $F$ contains $M$ in its field. When $J$ is a cube both eigenvalues of the transposition in $\operatorname{Gal}(F/\mathbf Q)$ now give the two rational twists separately. For a noncube use the standard representation just described. It has a one-dimensional invariant subspace under the transposition fixing the real cube root, proving the sharper descent.

When $K=M$ and $F\not\subset L$, the extension $F/K$ is cyclic cubic and disjoint from $L/K$, so both cubic weights give different characters for each rotation. When $K=M$ and $F\subset L$, either $F=K$ or the action on the marking is a fixed cubic quotient of $T$. In the latter case, to obtain any prescribed character $\lambda$ of $T$ inflated from $\operatorname{Gal}(L_d/K)$, choose one of the two cubic characters and divide $\lambda$ by its pullback to $T$ (or multiply, according to the convention). The resulting rotation has order at least $\operatorname{ord}(\lambda)/3$. The simultaneous theorem realizes it with that very cubic label; the arithmetic character is now $\lambda$. Taking invariants gives the field $L_d$ even when it does not contain $F$.

Finally, take the rotation threshold $p^{1/2+\gamma/2}$ throughout. The number of characters of a cyclic quotient of degree $d$ with order at most three times this threshold is bounded by $3\tau(d)p^{1/2+\gamma/2}=O_\gamma(p^{1/2+\gamma})$. This includes all self-inverse characters. All remaining rotation labels pair off under $c$, which inverts $T$; on either auxiliary factor the chosen subspaces in the real descent are stable under $c$. Each pair contributes half its dimension to the fixed space. Finite-group invariants descend after tensoring with $\mathbf Q$, and summing the coefficient embeddings proves (3)–(4).

In particular these are simultaneous asymptotic bounds at **every** $d\mid n_0$ of size at least $p^{1/2+\beta}$ for fixed $\beta>0$, by taking $\gamma<\beta$. They impose no external conductor window and require no full-support hypothesis. A uniform contradiction to these ranks for a single large original prime remains open.
