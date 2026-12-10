# Simultaneous depth, all CM rotations and rank on the ring class quotient, including integral invariants

**Proved.** Let $E/\mathbf Q$ be non-CM with an actual exceptional $p>37$, $n=p+1$, $K$ the actual nonsplit quotient and $L$ the projective field. Write $\Lambda$ for the product of all attained maximal odd nonsplit-normalizer prime powers, as in [the external support theorem, §5](R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant.md).

If even one allowed order on any of the systems of [the full-height theorem](R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md) is missing at $p$, then for every fixed $\epsilon>0$,
$$
                          \Lambda/p\ll_\epsilon p^\epsilon.             \tag{1}
$$
In particular on each curve at most one sufficiently large prime can have any such missing order, with a threshold independent of the curve. If it exists its normalizer depth is exactly one. This includes integral invariants and strengthens the denominator-only implication of [the three-pairing theorem, (3)](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md).

Here is the simultaneous rank consequence in an extension with restricted ramification. Set
$$
       T=\operatorname{Gal}(L/K),\quad H=T[6],\quad
       L_0=L^H,\qquad n_0=[L_0:K]=n/\gcd(6,n).
$$
Then $L_0$ is contained in the ring class field of $K$ of conductor $p$. This assertion does not require any missing-order or height hypothesis.

* For $p\equiv3\bmod4$, let $A_e$ denote the indicated optimal Gross quotient, $e=0$, or also $e=1$ if $p\equiv3\bmod8$. Set $h_e=2^e h(-p)$, with $h(-p)$ the ordinary class number, and $\delta$ the binary sign. If all allowed orders for this $e$ occur, then
$$
  \operatorname{rank} A_e^{\delta^e}(L_0)
       \ge h_e\left(n_0-2\mathbf1_{4\mid n_0}\right),\qquad
  \operatorname{rank} A_e^{\delta^e}(L_0^{\langle c\rangle})
       \ge h_e(n_0-4)/2,                                              \tag{2}
$$
where $c$ is complex conjugation. In particular the $e=0$ bound uses no binary or ternary twist and no field over $K$ ramified away from $p$.
* For $p\equiv1\bmod4$, let $A$ be the three-pairing quotient of dimension $h=h(-3p)$, $F_3=\mathbf Q(\zeta_3,\sqrt[3]J)$ and $a=[L_0 F_3:K F_3]\ge n_0/6$. Full support gives
$$
       \operatorname{rank} A(L_0 F_3)\ge h a,\qquad
       \operatorname{rank} A((L_0 F_3)^{\langle c\rangle})
                       \ge h(a-2)/2.                                  \tag{3}
$$
For a rational cube $J$ the only extra field is the fixed quadratic $\mathbf Q(\zeta_3)$.

Thus (2) or (3) holds unconditionally for the indicated system if $p$ is sufficiently large and $\Lambda/p\ge p^\eta$ for any fixed $\eta>0$, or if $K$ has class number one. In particular a second depth at $p$ forces these ranks even for an integral invariant. These bounds are lower bounds, not a contradiction to a general rank theorem.

## Proof

The full-height theorem gives $h(J)\ll_\alpha p^{1+\alpha}$ for every fixed $\alpha>0$ under the hypothesis of (1). The final paragraph of the external support theorem applies directly: L. Furio, [*Effective bounds for adelic Galois representations attached to elliptic curves over the rationals* (2024), Theorem 5.2](https://arxiv.org/pdf/2412.10340), bounds $\Lambda$ by
$$
         14400(h_F+22.5)(h_F+40)^{0.907\,\delta_F(h_F)}
$$
with $\delta_F(x)\to0$ at infinity (here $\delta_F$ denotes the function in that theorem). The stable Faltings height is bounded above by $O(1+h(J))$, and must tend to infinity if $\Lambda$ does. Taking $\alpha$ sufficiently small proves (1). If $p\le p'$ were two distinct sufficiently large primes with a missing order, then $\Lambda/p\ge p'\ge p$, contradicting (1) with $\epsilon=1/2$. The same applies to $p^2\mid\Lambda$. Class number one forces full support by the full-height theorem and R2065.

To check the ramification of $L_0/K$, at a potentially multiplicative place outside $p$ the projective unipotent image is trivial by the prime-to-$p$ image order. At any potentially good place outside $p$ the projective inertia is a quotient of a subgroup of the geometric elliptic automorphisms modulo sign. In residue characteristic greater than three the orders divide two or three after removing sign. In characteristic two the largest projective group is $A_4$ and in characteristic three it is $S_3$, by the standard classification of automorphisms of elliptic curves (J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, 2009, Appendix A). Each element therefore has order dividing six. The intersection over $K$ is cyclic and lies in $H$. At $p$ the extension is tame since its degree divides $p+1$ and $K$ is unramified inert there. The local norm-one quotient description, or the following idele argument, shows that rational units at $p$ are killed. The Artin map to $T/H$ kills the units at all other finite places. Rational ideles are products of rational principal ideles, the archimedean factor and finite rational units. The Artin image of a rational idele embedded in the ideles of $K$ is the transfer from the projective dihedral group to its rotation subgroup, followed by reduction modulo $H$. This transfer is trivial: a rotation multiplies by its inverse and every reflection squares to one. In particular the rational units supported at $p$ are killed. Together with the principal local units at $p$ this is exactly the containment in the ring class field of conductor $p$ by reciprocity.

Finally the [class-twist theorem](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) and [arithmetic marking argument, §3](R2119-every-individual-form-over-the-original-projective-field-with-inertia-forcing-and-no-auxiliary-attachment.md) put the distinct arithmetic rotation weights on $A_e^{\delta^e}(L)$ at each coefficient embedding. Taking $H$-invariants keeps exactly those trivial on $H$, among which there are two order-four characters precisely when $4\mid n_0$. Full allowed support gives the first bound of (2). Non-self-inverse characters form inverse pairs exchanged by $c$, giving a fixed vector from each pair, proving the second bound. Finite-group invariants on points tensored with $\mathbf Q$ descend by averaging.

For (3) the arithmetic identification in §2 of the three-pairing theorem applies on $T'=\operatorname{Gal}(L F_3/K F_3)$, identified by restriction with a subgroup of $T$. All characters there occur by full deck support. Taking the invariants of $T'\cap H$ gives the field $L_0 F_3$ over $K F_3$, and all characters of this quotient occur. Its order is at least $n_0/6$ by the degree bound on $F_3$. Count as before, omitting at most two self-inverse characters for the fixed field. This proves (3).
