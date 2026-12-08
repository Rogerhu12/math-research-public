# One ray character on the ordinary contact factors and the actual shallow poles

**Status and scope.** Proven on the same original five-field curve, with one fixed global torsion marking and all its actual shallow poles included. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. Source 82aa369a1f041a6e2958b982b1894d8c362f66c4 was read in full by root and independently by kummer; height checked §§1–3. Root also read the complete 19576-character doubled-character mother theorem (blob f33323a917a7c56897e518e8bbf7fee49d957bbd), including the finite-flat quotient that pays the inertia comparison at twice the actual normalizer depth. The conclusions are exact constraints and the stated mass alternatives, with the remaining quantifiers specified in §5.

Let $k=\mathbf Q(\sqrt{-d})$ with $d=11,19,43,67,163$. Work in the original five-field branch with its fixed rational maximal-order CM curve $A=A_d$, the simultaneous original marking $\Phi:E[N]\to A[N]$, and the primitive binary cubic parameters $(X,Z)$. Here $E/\mathbf Q$ is non-CM, $N$ is the gcd of the positive pole orders $n_r=-v_r(j(E))$, and $p>37$ is an original nonsplit Cartan prime of field $k$, with $P=p^h\mid N$. Write $O=\mathcal O_k\otimes\mathbf Z_p=\mathbf Z_{p^2}$ and $\eta=\sqrt{-d}$, a trace-zero unit in $O$. A bar denotes conjugation of $k$ or $O$. Arithmetic Frobenius on $A$ over $k$ acts on its Tate module by the CM character $\psi$. We choose the embedding at $p$ consistently with the tangent embedding and the given marking. The two global choices are conjugate.

Put $s_r=v_p(n_r)$ at each pole and
$$
 \mathcal R=\{r:h\le s_r<2h\},\qquad e_r=2h-s_r .
$$
Each of these rational primes is unramified in $k$, different from $p$, and $P\mid r-\chi_k(r)$ by the original Tate criterion. Choose once at each such $r$ an epimorphism
$$
 L_r:\mathcal U_r=\ker\big((\mathcal O_k/r)^\times\longrightarrow
                 \mathbf F_r^\times,\ x\mapsto x\bar x\big)
                       \longrightarrow\mathbf Z/p^{e_r}.
$$
At split $r$ the target of the norm is the diagonal copy of $\mathbf F_r^\times$. The norm-one groups are cyclic of orders $r-\chi_k(r)$.

Use a split prime $q$ of ordinary contact, at which $E,A$ are good with the same geometric special invariant and that invariant is distinct from $0,1728$ in the residue field. Choose either prime $\mathfrak q$ of $k$ over $q$ and use its tangent convention for the actual CM Frobenius $\pi=\psi(\mathrm{Fr}_{\mathfrak q})\in\mathcal O_k$. Thus $\pi\bar\pi=q$ and $(\pi)=\mathfrak q$: the Frobenius on the reduction has zero differential at the chosen residue embedding, and $\pi$ has norm $q$. In particular $q\ne p$. Set
$$
 u_q=v_p(\pi-\bar\pi),\qquad
 L_{r,q}=L_r(\pi/\bar\pi\bmod r).
$$
The denominator is a unit since a good contact is distinct from a pole. Signs of generators do not affect the ratio. In the primitive quadratic value $Q^*$ of the bare parametrization we choose the prime dividing the actual $\xi$ with $\mathrm N\xi=Q^*$, so that $\xi/\bar\xi=\prod_{q\mid Q^*}(\pi_q/\bar\pi_q)^{m_q}$ with $m_q=v_q(Q^*)$. Outside the ordinary contacts define the residues for this factor using any generator of the specified prime; $k$ has class number one and units $\{\pm1\}$.

## 1. One functional for every contact column

There are units $c_r\in(\mathbf Z/p^{e_r})^\times$, one for each actual $r\in\mathcal R$, such that the functional
$$
 \mathscr L_q=\sum_{r\in\mathcal R}p^{h-e_r}c_r L_{r,q}
                   \ \in\mathbf Z/P                                                \tag{1}
$$
has the following properties. At every indicated ordinary split contact with $u_q\ge h$ one has
$$
 \mathscr L_q=
   \frac{24}{P\eta}\left(1-\frac{\bar\pi}{\pi}\right)
                    \frac{\mathrm N(b_q)}{\delta}
                  \pmod P.                                                        \tag{2}
$$
Here $a_q+b_q\sigma$ is the relative marking on $A[P]$ obtained by transporting $E[P]$ to $A[P]$ via the geometric special-fibre isomorphism and comparing with $\Phi$; $\sigma$ acts by conjugation. Its determinant $\delta=\mathrm N(a_q)-\mathrm N(b_q)$ is a unit. Division by $P$ in (2) takes place in $O$ before reduction. The remaining coefficient lies in $\mathbf Z/P$, since conjugation fixes $(1-\bar\pi/\pi)/(P\eta)$ to that precision whenever $u_q\ge h$. Replacing a geometric marking by its negative preserves the coefficient norms. In particular $u_q\ge2h$ implies $\mathscr L_q=0$. If $h\le u_q<2h$, the vanishing of $\mathscr L_q$, respectively its equality with $-24(1-\bar\pi/\pi)/(P\eta)$, forces $b_q\equiv0$, respectively $a_q\equiv0$, modulo $p$. If $u_q<h$, the relative marking is automatically linear or conjugate-linear modulo $p$.

Use [R2118, the doubled character and its exact shallow-pole conductor](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), in particular its construction (1)–(3), the basis-independence of its diagonal coefficient, and its local assertions at $p$ and at the poles. Lift $\Phi\bmod P$ to a $\mathbf Z_p$-linear isomorphism of Tate lattices. In this frame denote by $d_E(g)$ the linear coefficient of the original $E$-matrix $z\mapsto d_E(g)z+b_E(g)\bar z$ modulo $P^2$, for $g\in G_k$. This is a character because $P\mid b_E(g)$ for all such $g$. Its reduction modulo $P$ is $\psi\bmod P$, its norm is cyclotomic, and outer conjugation carries it to $\bar d_E$. Set
$$
               \theta=(d_E/\psi)^{12}:G_k\longrightarrow(1+PO)/(1+P^2O).
$$
The image has norm one. Its inertia at $p$ is trivial. Indeed R2118 realizes $d_E$ on the finite flat quotient $[P]^{-1}G_+/G_-$ over the tame good-reduction extension of ramification index $12$ and identifies the Frobenius arrows there with those of the chosen Lubin–Tate group. The same comparison for the genuine CM lattice gives the twelfth power of that same local Lubin–Tate character for $\psi$; equivalently apply the diagonal-coefficient construction to the CM curve, whose character already exists on the full Tate lattice. The positions of the arrows agree from the marked residual inertia, since the two fundamental characters remain distinct on the index-$12$ inertia subgroup for $p+1>12$. At each prime above $r\in\mathcal R$ the inertia order is exactly $p^{e_r}$: the original diagonal coefficient on the primitive Tate unipotent has nonzero trace-zero first term, and the CM character to the twelfth power is unramified there. At every other prime away from $p$ the quotient is unramified. The inertia at a shallow prime is tame. Conjugation acts on $\theta$ by inversion.

The logarithm of $\theta$ divided by $P\eta$ is an additive character into $\mathbf Z/P$: $\log(1+Px)=Px\bmod P^2$, and norm one puts the result on the trace-zero line. For a principal ideal $(v)$ prime to the ray, principal idèle reciprocity expresses its value as the signed sum of its local unit characters at the primes of the ray. Negative valuations away from the ray are allowed by taking quotients of integral ideals. There is no local $p$-unit contribution. For $v\bar v=1$ the local terms at a rational $r$ factor through $\mathcal U_r$. Their combined order is $p^{e_r}$. At split $r$ the two characters are opposite under conjugation and on $(x,x^{-1})$ they add twice the same value. At inert $r$, $p\nmid r-1$, so the norm-one subgroup contains the full $p$-Sylow of the residue multiplicative group. Since $p$ is odd this gives a primitive character on the indicated quotient in both cases. Absorb the idèle convention and the choice of $L_r$ into $c_r$. Applying the identity at $v=\pi/\bar\pi$ proves
$$
     \mathscr L_q=\frac{\log\theta((\pi/\bar\pi))}{P\eta}
                 =\frac{2\log\theta(\mathrm{Fr}_{\mathfrak q})}{P\eta}.            \tag{3}
$$
It applies to every product with the same $c_r$. The genuine diagonal coefficient supplies the comparison at doubled level in (3).

## 2. Computing the local value at the true relative marking

Write $\widetilde\Phi:T_pE\to T_pA$ for the lattice lift already fixed. For an ordinary split contact as above let $\widetilde F:T_pE\to T_pA$ be the geometric reduction isomorphism at $q$, transporting each Tate module by smooth proper base change or by the equivalence on prime-to-$q$ finite étale torsion. This is a full integral lift of the same action as the close-model isomorphism used in the directional budget at every prime outside the fixed exceptional set. In fact the two special-fibre choices differ by the automorphism $-1$, and an action on $p$-power torsion is unique once the geometric special-fibre map is selected. Since the two good special curves have automorphism group $\{\pm1\}$, the descent of this geometric isomorphism to the finite residue field has a quadratic sign $\epsilon_q$. Thus with $\widetilde X_q=\widetilde F\widetilde\Phi^{-1}=a+b\sigma$ the true matrix in the global frame is
$$
 M_q=\widetilde X_q^{-1}(\epsilon_q\pi)\widetilde X_q,\qquad
 \widetilde X_q^{-1}=(\bar a-b\sigma)/\widetilde\delta,\qquad
 \widetilde\delta=a\bar a-b\bar b\in\mathbf Z_p^\times .                         \tag{4}
$$
The non-CM curve and its CM comparison have been reduced at the same place. A congruence of characteristic polynomials over a finite ring alone would not give (4).

Multiplication in $O+O\sigma$ gives the linear entry of $M_q$ exactly:
$$
 d_E(\mathrm{Fr}_{\mathfrak q})=
 \epsilon_q\,\frac{\mathrm N(a)\pi-\mathrm N(b)\bar\pi}{\widetilde\delta}
 =\epsilon_q\left(\pi+
           \frac{\mathrm N(b)}{\widetilde\delta}(\pi-\bar\pi)\right)
 \pmod {P^2}.                                                                    \tag{5}
$$
The entries of (4) satisfy $M_q\equiv\pi\bmod P$ by the **original** marking. Equating the two entries in $(\epsilon_q\pi)\widetilde X_q=\widetilde X_q\pi\bmod P$ yields
$$
       a(\epsilon_q\pi-\pi)\equiv b(\epsilon_q\pi-\bar\pi)\equiv0\bmod P.         \tag{6}
$$
For $\epsilon_q=-1$ this gives $a=0\bmod P$, $b$ a unit, and $\pi+\bar\pi=0\bmod P$. In particular $u_q=0$ as $p$ is odd and $\pi$ is a unit. For the plus sign and $u_q<h$, (6) gives $p^{h-u_q}\mid b$, so the reduction is linear modulo $p$. These calculations prove the semilinearity assertion, even if the residual trace of a regular Frobenius is zero.

If $u_q\ge h$, the sign must be plus. Divide (5) by $\pi$, raise to the twelfth power, and take the logarithm. Modulo $P^2$ the linear term suffices. In this term $\mathrm N(b)/\widetilde\delta$ can be replaced by $\mathrm N(b_q)/\delta\bmod P$ since $P\mid(1-\bar\pi/\pi)$. Substitution in (3) proves (2). If $h\le u_q<2h$, the coefficient in (2) has valuation exactly $u_q-h$ before reduction, with $24$ and $\eta$ units. Thus $\mathscr L_q=0$ forces $p^{2h-u_q}\mid\mathrm N(b)$, hence $p\mid b$. Likewise $\mathscr L_q=-24(1-\bar\pi/\pi)/(P\eta)$ forces the same divisibility on $\mathrm N(a)$ because $\mathrm N(a)=\widetilde\delta+\mathrm N(b)$. The unramified quadratic residue field is essential in passing from the norm to the element. If $u_q\ge2h$, (5) is simply $d_E=\pi\bmod P^2$.

For completeness, the full row value is also determined in two cases even with $u_q=0$. In the plus case $P\mid b$, so $\mathrm N(b)=0\bmod P^2$ and $\mathscr L_q=0$. In the minus case $P\mid a$ and (5) gives $d_E=-\bar\pi\bmod P^2$, whence
$$
      \mathscr L_q=\frac{2\log((\bar\pi/\pi)^{12})}{P\eta}\pmod P .              \tag{7}
$$
The logarithm here is legitimate because $\bar\pi/\pi\equiv-1\bmod P$. In particular an ordinary contact with $u_q=0$ and $\pi+\bar\pi\not\equiv0\bmod P$ always supplies a zero column *value*. If $0<u_q<h$, the sign is plus, and (5),(6) even give $\mathscr L_q\in p^{h-u_q}\mathbf Z/P$. Changing the prime $\mathfrak q$ reverses the signs of all additive ray values, and conjugates their matching Frobenius computations at the transported place. No separate choice of character is made for any prime, root, or block.

## 3. An obstruction involving arbitrary numbers of poles and numerator primes

Take $h=1$ first. Let $V=\mathbf F_p^{\mathcal R}$; in particular $\mathcal R$ is the set of all poles with $p\parallel n_r$. For every ordinary contact in any of the three blocks form the column $v(q)=(L_{r,q})_r$. Consider the subspace $W\subset V$ generated by the following columns (any subset of them can be used):

* those with $\pi\equiv\bar\pi\bmod p^2$;
* those with $\pi\not\equiv\bar\pi\bmod p$ and $\pi+\bar\pi\not\equiv0\bmod p$;
* those with $\pi\not\equiv\bar\pi\bmod p$ and $\epsilon_q=+1$.

Then
$$
            W^\perp\ \cap\ (\mathbf F_p^\times)^{\mathcal R}
                         \ne\varnothing.                                         \tag{8}
$$
Indeed the same vector $(c_r)$ in (1) annihilates every column in this list. Thus, if $\mathcal R$ is nonempty and the columns span $V$, that $p$ is excluded. More generally if any coordinate vector $e_r$ belongs to $W$, (8) is already impossible. This condition uses any number of true poles, including additional poles of any higher $p$-depth, which never appear as rows. Prescribing some shallow poles without accounting for additional shallow rows gives instead the conclusion that another such pole must occur, provided the tested columns give this obstruction on the prescribed set. With a unique shallow pole each individual column in the list is forced to have zero residue logarithm there.

For any $h$ reduce (1) modulo $p$. Only poles with $s_r=h$ remain, with their coefficients units modulo $p$. The projections of the columns with $u_q\ge2h$, or with $0<u_q<h$, or with $u_q=0$ in the two plus-sign cases above, satisfy (8) on **these rows**, after reducing their local order-$p^{e_r}$ logarithms modulo $p$. At the top actual $p$-depth $v_p(N)=h$ there is at least one such row, including when $E$ has many deeper poles. For the cut $h\le u_q<2h$, every column is constrained by the full equation (2), not just by its reduction modulo $p$.

On the actual quadratic factor these are the same columns as the pole equations of [the fixed cubic units and full power-residue tests at every original pole](R2119-fixed-cubic-units-and-full-power-residue-tests-at-every-original-pole.md), §§2–3. More explicitly at $h=1$ take $m_q=v_q(Q^*)$ and let $w_r$ denote the element selected by the actual reduction of $\xi/\bar\xi$ at the pole, the negative of the actual selected cubic-field unit; the sign has zero odd-order logarithm. That source identifies
$$
       \sum_{q\mid Q^*}m_q L_{r,q}=L_r(w_r)
                            \qquad(r\in\mathcal R).                              \tag{9}
$$
The orientation is the prime over $q$ dividing $\xi$, exactly the one stipulated above. Therefore the same actual coefficients also give
$$
          \sum_r c_r L_r(w_r)
                   =\sum_{q\mid Q^*}m_q\mathscr L_q .                            \tag{10}
$$
At good ordinary columns the right side can be evaluated by (2), (7), or the $u_q=0$ plus case. At an omitted fixed prime the definition (1) remains in force. Equations (8)–(10) use the original three choices of local labels as they occur. A linear system for the unknown multiplicities (9) alone could have independent rows. The new necessity is a primitive character in the *left* kernel on the indicated columns, which can contradict independence even when (9) is solvable for the actual multiplicities. The proof of (8) also works on ordinary split columns of the other factors regardless of whether those primes divide $Q^*$.

## 4. A mass bound on the entire subset and an effective alternative

Let $H=h(j(E))$, $j_0=j(A)$, and for $1\le j\le h$ put $T_j=\min(p^j,\sqrt{(1+H)/\log(2p^j)})$. In particular $T_j\gg p^{j/2}$, since $H\ge N\log(N-1)$ in this branch. Discard the fixed finite exceptional contact set of the simultaneous directional estimate (containing $2,3,d$, the primes dividing $j_0(j_0-1728)$, and the fixed resultants and contents). Among the split ordinary contacts of any of the three true factors, the *total* contact mass, weighted by $v_q(j(E)-j_0)\log q$, with
$$
         \mathscr L_q=0,\qquad u_q\le2h-2j+1
$$
is $O((1+H)/T_j)$ with an effective absolute constant. This statement includes primes dividing the full pole gcd other than $p$ only when the markings at modulus $p^j$ are defined there; in the five fields all such primes are inert, whereas the displayed contacts are split. No sum over possible shallow-pole characters is taken.

Indeed $\mathscr L_q=0$ and (3) imply $\theta(\mathrm{Fr}_{\mathfrak q})=1$: $2$ and $12$ are prime to $p$ and $d_E/\psi\equiv1\bmod P$. Consequently $d_E=\pi\bmod P^2$. When the sign in (4) is plus, formula (5), *including at $u_q<h$*, forces $2v_p(b)+u_q\ge2h$. The stated cutoff gives $v_p(b)\ge j$. When the sign is minus, (6) already gives $P\mid a$. In both cases the actual relative marking lies in the normalizer modulo $p^j$. Conversely no implication from mere equality of the mod-$p$ trace to the ray character value was needed.

Here we use the simultaneous directional determinant for one stable set of graphs, [the simultaneous contact budget](R2119-simultaneous-contact-budgets-and-distinct-local-cartan-identifications.md), §1, with the actual sublevel $p^j$ in the two factors of the product. To specify the normalization: for any fixed set of determinant-$\delta$ maps stable under signs and the actual global conjugation, its total mass is at most its cardinality times $C(1+H)/(p^j T_j)$. The proof only uses an actual torsion identification at the modulus under consideration, not its maximality, and the height lower bound needed at this sublevel follows from the one for $N$. There are at most $2p^{j-1}(p+1)$ linear or conjugate-linear maps of the specified determinant, from the cyclic unit norm fibres in the unramified quadratic ring. This proves the bound. The fixed omitted primes on $Q^*$ contribute $O((1+H)/T_j)$ in all, using the companion single-prime estimate of [the original directional jet theorem](R2119-directional-jets-and-many-primes-in-the-original-quadratic-factor.md) at the same sublevel: its finite-place comparison includes the fixed residue characteristics and pays $O_q(1)$ there. All implied constants can be made uniform over the five fields.

For example, write $\mu_q^*=m_q\log q$ on $Q^*$. The equality $\log Q^*=H/3+O(1)$ and $m_q\le v_q(j(E)-j_0)$ from the compulsory-factor result give
$$
 \sum_{\substack{q\mid Q^*,\ q\text{ outside the fixed set}\\
          u_q\ge 2h-2j+2\ {\rm or}\ \mathscr L_q\ne0}}\mu_q^*
                  \ \ge\ H/3-O((1+H)/T_j).                                      \tag{11}
$$
Whenever $\mathscr L_q\ne0$, at least one of the **actual** shallow poles satisfies $L_{r,q}\ne0$. Hence (11) still holds with this weaker alternative, which needs no knowledge of $c_r$. In the first alternative one has
$$
               q=\pi\bar\pi\ge \tfrac14|\pi-\bar\pi|^2
                    \ge\tfrac d4\,p^{\,2(2h-2j+2)} .                             \tag{12}
$$
Indeed $(\pi-\bar\pi)/\sqrt{-d}$ is an ordinary integer and is nonzero for this split ordinary Frobenius of prime norm. Formula (11) tests arbitrary distributions of prime sizes and multiplicities. In particular if the total mass on the two explicit alternatives (using all nonzero residues as the second alternative) is at most $(1/3-\alpha)H$ for a fixed $\alpha>0$, then $T_j\ll1+1/\alpha$ effectively and $p^j\ll(1+1/\alpha)^2$. For $j=1$ the first threshold involves $p^{4h}$. For $j=h$ it instead involves $p^4$, and failure of the indicated mass then bounds the whole level $P$.

At $h=j=1$ there is a sharper check of the calculated values. Outside mass $O((1+H)/T_1)$, a prime of $Q^*$ either has $u_q\ge2$, or has $u_q=1$ and
$$
       \mathscr L_q\ \notin\
          \left\{0,-\frac{24(1-\bar\pi/\pi)}{p\eta}\right\}
                       \quad\text{in }\mathbf F_p .                             \tag{13}
$$
The cases $u_q=0$ all give a semilinear marking by (6); for $u_q=1$ and either prohibited value this follows from (2). Each conclusion discards the entire set of semilinear maps at once. Conversely every $u_q\ge2$ column must still pass (8). Thus opening the first alternative in (11) by choosing very large primes does not remove the left-kernel test on them. For the other two contact factors the same mass *upper* bound applies on their external split parts; there is no need for an assertion that all their prime divisors split in $k$.

## 5. A local prescription forcing another shallow pole

Here is a formulation requiring no estimate on the number or size of future factors of $Q^*$, and no assumed uniform distribution for the support of a solution. Fix $p>37$ inert in $k$, and a finite nonempty list of rational primes $r_1,\ldots,r_t$ eligible to be shallow poles at $h=1$ (in particular $r_i\equiv\chi_k(r_i)\bmod p$). There are infinitely many rational split primes $q$ with a generator $\pi$ above them satisfying
$$
    \pi\equiv z\bmod p^2,\quad z\in\mathbf Z,\quad
    z\bmod p\notin\{0,1,-1\},\qquad
    L_{r_1,q}\ne0,\quad L_{r_i,q}=0\quad(2\le i\le t).                           \tag{14}
$$
The Frobenius generator can differ from the generator in the construction by a sign; use the rational residue $z$ up to this sign. Conjugating it reverses all the indicated logarithms and preserves (14), with the same nonzero test. At any such sufficiently large $q$, an original five-field curve with a positive contact at $q$ and with precisely the $r_i$ as its shallow poles is impossible. Indeed $u_q\ge2$ gives $\mathscr L_q=0$, whereas (1) has exactly one nonzero term. If all the $r_i$ occur as true shallow poles, the same contact forces **another** prime $r\notin\{r_i\}$ with $p\parallel n_r$ and with $L_{r,q}\ne0$. Arbitrarily many other poles with $p^2\mid n_r$ are allowed. A version with one such test prime for each $r_i$ gives a full-rank block of columns by the same argument.

To produce the test primes, the map $v\mapsto v/\bar v$ on $(\mathcal O_k/r_i)^\times$ is onto the cyclic norm-one group: it is $(a,b)\mapsto(a/b,b/a)$ in the split ring and follows by counting the kernel $\mathbf F_{r_i}^\times$ in the inert field. Prescribe a unit $v_i$ with any specified value of $L_{r_i}(v_i/\bar v_i)$; for a single-column test use $1,0,\ldots,0$. The Chinese remainder theorem combines these choices with $z\bmod p^2$. In the ray class of the resulting principal ideal, the prime ideal theorem in ray classes supplies infinitely many prime ideals of degree one, avoiding the finite bad set. For clarity the ray class theorem gives a positive density among prime ideals of $k$, and the degree-two primes have counting function $O(\sqrt x)$ up to norm $x$. Every selected degree-one prime is generated by the prescribed residue since its quotient by the original principal ideal has a generator congruent to one modulo the ray. The actual prime above $q$ dividing $\xi$, when $q\mid Q^*$, can be either orientation; replacing it by the other one negates the column. The choices also give $q\equiv z^2\ne1\bmod p$.

The positive contact and prescribed pole valuations used in this test are genuine local conditions on the binary parameters. For example take $r_i$ split completely in the bare cubic splitting field and $r_i\equiv1\bmod p$, outside the finite exceptional set. At each choose a simple root of $G_d(X,1)$ and impose $v_{r_i}(G_d(X,1))=p$ by lifting once past that root modulo $r_i^{p+1}$. At the new split $q$ choose a simple root of $(AX+B)^2+d$ with $G_d(X,1)$ a unit; these conditions hold after excluding the fixed resultant and $2Ad$. Lift off that root modulo $q^2$ if precisely valuation one is desired. They can all be imposed by the integer Chinese remainder theorem on $X$ with $Z=1$, and any fixed congruences at disjoint primes can be imposed at the same time. In the stated normalization $n_{r_i}=2v_{r_i}(G_d(X,1))$, so these local conditions give $p\parallel n_{r_i}$. Any solution satisfying the original five-field hypotheses in these local classes must acquire a further shallow pole. This last argument claims simultaneous local consistency, not a solution of $|G_d|=Y^{N/2}$. The residue rows for $\xi/\bar\xi$ at the imposed roots follow from the actual identity with the three cusp units; the independent obstruction (14) uses the globally fixed doubled character and the same positive contact. Without control over additional shallow poles or over the two alternatives in (11), this gives no absolute bound for the entire original branch.


## Dependencies on the actual original representation

The doubled-character construction used above is specifically [R2118, *A character at twice the actual Cartan level and its exact tame conductor*](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), §§1–3. Its local proof constructs the finite flat group $([P]^{-1}G_+)/G_-$ and uses Raynaud full faithfulness and the Breuil–Kisin comparison; an action of a Cartan on the original $E[P^2]$ is not a premise. The relative maps and their stable subsets are those of [the simultaneous contact theorem](R2119-simultaneous-contact-budgets-and-distinct-local-cartan-identifications.md). All local logarithms on $Q^*$ use the prime selected by its actual primitive generator $\xi$, as in [the coupled residue theorem](R2119-coupled-power-residues-at-all-primes-of-the-original-quadratic-factor.md). The positive quadratic-factor mass is [the compulsory-factor theorem](R2119-a-compulsory-positive-quadratic-factor-and-nearly-full-scalar-cm-frobenius.md).
