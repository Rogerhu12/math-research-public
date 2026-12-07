# The odd dyadic unit at valuations four and eight and the mixed coefficient four

Let $E/\mathbf Q$ be non-CM, with $J=j(E)$, and let $p>37$ be an original nonsplit-normalizer prime. If $v=v_2(J)$ is $4$ or $8$, then
$$
 2^{-v}J\equiv3\pmod4. \tag{1}
$$
In particular $v_2(J)=4$ forces the local quadratic discriminant character of $E[2]$ to be ramified. This applies to rational $J$ and every Cartan field.

In the genuinely mixed plane over $M=\mathbf Q(\sqrt{-3})$ of the [two residual fields theorem](2026-12-07-only-two-residual-cubic-fields-on-the-original-mixed-six-division-plane.md), the entire row $U=4x^3$ is impossible. Thus its four-coefficient conclusion becomes
$$
 J=27z(16-z),\qquad z=Cx^3,\quad C\in\{2,p,p^2\}
$$
for all sufficiently large original $p$. On $3\parallel p+1$, the only remaining fixed fourth-field row is $U=2x^3$. The distinction between a fourth field and the rotation field in the other rows is as in that theorem.

## The same original inertia and its minimal discriminant

Since $3\nmid v$ and $v_2(J)=3v_2(c_4)-v_2(\Delta)$, any good-reduction extension has ramification degree divisible by three. Potential good reduction here is supersingular. Its projective inertia sits both in the geometric special-fibre group $A_4$ and in the actual dihedral normalizer quotient. The finite inertia is read faithfully on prime-to-two Tate modules, with only the central signs killed projectively at $p$. The projective inertia therefore has order three: the only subgroup of $A_4$ properly containing a subgroup of order three is $A_4$ itself, which does not embed into a dihedral group. This is the argument of [R1986, (4.5)–(4.6)](../results/R1986-original-CM-local-baselines-low-conductor-reciprocity-and-two-negative-branches.md).

The actual semistability defect is $3$ or $6$. It has a quadratic twist of defect $3$ in the latter case by Freitas–Kraus, Lemma 2. One can also extend the invariant quadratic projection of the cyclic inertia group of order six to the decomposition group, since its unramified quotient is procyclic of cohomological dimension one. Use a minimal integral model of the resulting twist, which still has the original $J$ and the same discriminant square class. [Freitas–Kraus, Proposition 6 and Table 5, PDF pp. 30–31](https://arxiv.org/pdf/1607.01218#page=30).

For $v=4$, the sole compatible row in that table is $\mathrm C_{3,\mathrm{iii}}$, with minimal invariant valuations $(4,6,8)$ and $\widetilde\Delta\equiv-1\bmod4$. Here and below tildes denote the odd unit parts. The identity $c_6^2=(J-1728)\Delta$ gives $\operatorname{unit}_2(J-1728)\equiv\widetilde\Delta\bmod4$. Since $1728/16=108$, the left side is $J/16\bmod4$. An odd unit $3\bmod4$ gives a ramified quadratic extension of $\mathbf Q_2$. This proves both assertions at $v=4$.

For $v=8$, only row $\mathrm C_{3,\mathrm{i}}$ remains. It gives valuations $(4,5,4)$ and $\widetilde c_4\equiv-1\bmod4$. Dividing $1728\Delta=c_4^3-c_6^2$ by $2^{10}$ gives $27\widetilde\Delta=4\widetilde c_4^3-\widetilde c_6^2$, so $\widetilde\Delta\equiv1\bmod4$. Now $J/256=\widetilde c_4^3/\widetilde\Delta\equiv3\bmod4$. This derivation uses the four rows $\mathrm C_{3,\mathrm{i}}$ through $\mathrm C_{3,\mathrm{iv}}$ of the displayed table for residue characteristic two.

## The entire fourth-field row

Use the original markings from the linked mixed-plane theorem, where $U+V=16$, $J=27UV$, $J-1728=-3v_0^2$, and the actual lowest rotation cube has Kummer class $[V]^{-b}$ with $b=\pm1$. Suppose $U=4x^3$. For odd $x$, $U,V$ both have dyadic valuation two, so $v_2J=4$. The discriminant class $[-3]$ has odd unit $1\bmod4$, contradicting (1).

For even $x$, $v_2U=2+3v_2x\ge5$ and $v_2V=4$. In particular $3\mid v_2J$. The rational number $J$ is a cube over $\mathbf Q_2$ since cubing is bijective on its units. Its three-partition field $M(\sqrt[3]J)$ is unramified at $2$. The actual rotation cube $[V]^{-b}$ is ramified there, since $M_2/\mathbf Q_2$ is unramified and $3\nmid v_2V$. Thus some element of the finite geometric inertia has order three on the original elliptic curve. Such an element gives a nontrivial projective order-three element on $E[3]$: on $T_3E$ it acts faithfully, the kernel of reduction of $\mathrm{GL}_2(\mathbf Z_3)$ modulo three is torsion free, and the residual scalars have order at most two. Its image on the three partitions is still nontrivial, as the kernel of $S_4\longrightarrow S_3$ is the Klein four group. The actual partition field is precisely the splitting field of $T^3-J$, a contradiction. This disposes of both parities without evaluating a single new original prime.
