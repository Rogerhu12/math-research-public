# The denominator determines the oriented square class on a wild Eisenstein comparison

Let $k=\mathbb Q(\sqrt{-3})$. Consider a non-CM $E_0/\mathbb Q$ and a single $A_c:y^2=x^3+c$, $c\in\mathbb Q^\times$, with actual isomorphisms

$$
                   E_0[2]\simeq A_c[2],\qquad E_0[P]\simeq A_c[P].

$$
Here $P>1$ is any product of attained prime powers $p^{h_p}$, $p>37$, with original rotation field $k$. Use the notation of the [oriented discriminant theorem](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md). Thus

$$
 J=1728(1-y^2)=1728-3(M/N)^2,\qquad y=M/(24N),\qquad (M,N)=1,\ N>0.

$$
The matched two-division image is $S_3$. Put $W=(1+y)/(1-y)$, and take the unique $s=\pm1$ such that $[c]=[W^s]$ in $\mathbb Q^\times/\mathbb Q^{\times3}$. A contact $q$ is a prime $q\ge5$ with $v_qJ>0$ not a multiple of three. The direct contacts have $s\,v_qW>0$, the opposite contacts $s\,v_qW<0$. These are exactly the two sides $q\mid M-24N$ and $q\mid M+24N$, in some order. With $B$ the constant coefficient of the short comparison model for $E_0$, the oriented square root of the discriminant ratio is $D_*=-s B/(cy)$. It uses the unique original labeling of the two-torsion.

**Theorem.** One can make a single choice between $A_c$ and its rational degree-three isogenous companion $A_{-27c}$ so that, simultaneously for the entire given product $P$,

$$
 \begin{split}
       [D_*]&=[\delta N]\in\mathbb Q^\times/\mathbb Q^{\times2},
                                    \qquad\delta\in\{1,-1\},\\
       \Delta(E_0)/\Delta(A_c)&=N^2\,z^4,\qquad z\in\mathbb Q^\times,\\
       E_0[2P]&\simeq A_c[2P]\qquad\text{with the Weil pairing preserved}.
 \end{split}                                                               \tag{1}

$$
The square and fourth-power classes are independent of rational coordinate changes. The pairing assertion means there exists one strictly symplectic isomorphism, including the specified two-marking. The choice is uniquely determined among the two isogenous square roots by the condition $v_3(D_*)=0\bmod2$.

If $W\notin\mathbb Q_3^{\times3}$, the sign in (1) is fixed:

$$
                  \boxed{[D_*]=[\chi_{-3}(N)\,N]},\qquad
                 \chi_{-3}(N)=(N/3)\in\{1,-1\}.                            \tag{2}

$$
In particular $D_*$ is a rational square if $N$ is square in this case, including $N=1$. The fourth-level scalar first-difference character is determined even when there is no given fourth-level module isomorphism.

For the companion in (1) put $D=\delta N$, with the explicit $\delta$ of (2) when available. At a direct split contact, $(D/q)=1$. At every direct inert contact the same holds if $P$ has any $p=1\bmod4$. For an opposite contact $q$ one has, for **each** $p\mid P$,

$$
             \left(\frac{-p}{q}\right)=
                \begin{cases}
                    1 &p=3\bmod4,\\
                    (D/q) &p=1\bmod4 .
                \end{cases}                                                 \tag{3}

$$
All these symbols in $q$ are at units. In particular if $W\notin\mathbb Q_3^{\times3}$ and $N$ is square, every opposite contact splits in every $\mathbb Q(\sqrt{-p})$. None of (1)–(3) requires a four-torsion marking. Pole orders of exact two-adic valuation one are allowed throughout the general theorem.

There is a direct exclusion of original points on this simultaneous comparison branch, independent of $p$. Suppose $W\notin\mathbb Q_3^{\times3}$. If each of $M-24N$ and $M+24N$ has a split contact $q=1\bmod3$ with

$$
                             (\chi_{-3}(N) N/q)=-1,                          \tag{4}

$$
then no such comparison exists at any $p>37$. Neither of the two primes is bounded in terms of $p$. Other contacts, the two-adic depth of the poles, and the archimedean size are unrestricted.

## Denominator and the two small valuations

The quadratic field of the two-division sign of $E_0$ is $k$, so its discriminant is $-3$ times a rational square, just as for $A_c$. A prime dividing $N$ is a genuine pole, also at 2 or 3 if one of them were to divide it: at 3 the possible cancellation from the coefficient 3 gives valuation $1-2v_3N<0$, and at 2 the valuation is $-2v_2N$. The original Tate eigenvalue ratio test gives $q=\chi_{-3}(q)\bmod p^{h_p}$ at each true pole $q\ne p$: in the split case the Tate ratio in a nonsplit Cartan must be scalar, and in the inert case an exterior element with the two Tate eigenvalues has trace zero. Equivalently use the actual full-depth pole congruence in [R2118](R2118-full-depth-inertia-and-principal-ideals.md). The primes $2,3,p$ are not poles, by the original local criterion; for $p$ use potential good reduction. Thus $(6P,N)=1$, the reduced denominator of $J$ is $N^2$, and

$$
              N=\chi_{-3}(N)\bmod P,\qquad (N/p)=1
                               \quad\text{if }p=1\bmod4,\ p\mid P.           \tag{5}

$$

At every prime other than two and three the oriented theorem already identifies the parity of $v_q(D_*)$ with the indicator of a pole whose order is $2\bmod4$. This is exactly $v_q(N)\bmod2$. Its proof includes the residual prime itself and allows all contact primes. It is unchanged by simultaneous quadratic twists, which multiply both discriminants by the same sixth power and all labeled two-division differences by the same scalar in both models.

At 2, take first a simultaneous quadratic twist by $c$, so the reference coefficient is $c^4$ and the reference is a cubic twist of $A_1:Y^2=X^3+1$. Its two-division marking, the relative discriminant class, and the entire $P$-comparison are retained. Over the strict unramified base at 2 the reference obtains good reduction on its tame extension of degree three. Indeed $A_1$ obtains the equation $Y^2+Y=X^3$ over the extension by $\sqrt[3]2$; a cubic twist is trivialized by the same degree-three tame extension over that base. The curve on the other side is potentially good at 2. Its finite inertia image on a $p$-adic Tate module is read faithfully modulo any $p\mid P$ since the principal congruence kernel is torsion free. Therefore it too has good reduction on that extension by Néron–Ogg–Shafarevich. On each model the discriminant valuation multiplied by three is divisible by twelve. It follows that $v_2(D_*)$ is even, since both valuations are multiples of four and $D_*^2$ is their ratio. This is the dyadic argument of [R2052, Part III §4](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md), applied to the one reference for all $P$.

We are left with $[D_*]=[\pm3^b N]$. Replacing the companion by $A_{-27c}$ multiplies its oriented $D_*$ by $(-27)^{-1}$, with square class $-3$. In fact $[c]\bmod\mathbb Q^{\times3}$, its global orientation $s$, and $B,y$ are unchanged, and the fixed degree-three isogeny induces the exact new marking at 2 and at every $p\mid P$. Precisely one choice removes the factor 3. This proves the first two assertions of (1). For $p=1\bmod4$ the oriented theorem (2) identifies the Legendre type of the actual Weil multiplier with $(D_*/p)$, which is now $(\delta N/p)=1$ by (5). For $p=3\bmod4$ the same local supersingular computation already gives type one. The centralizer of the full original representation modulo $p$ is scalar, so when needed this statement holds for each actual isomorphism. A unit square modulo an odd $p$ is a square modulo $p^{h_p}$; multiply the $P$-marking by one CRT scalar to make its multiplier exactly one. Its joint isomorphism at two is already symplectic. This proves (1).

The direct and opposite equations of the old oriented theorem at level two are respectively

$$
 (D_*/q)=1\text{ on direct split contacts},\qquad
 (D_*/q)=(D_*/p)\text{ on direct inert contacts for }p=1\bmod4,

$$
and

$$
 (-p/q)=1\text{ for }p=3\bmod4,\qquad
 (-p/q)=(D_*/q)(D_*/p)^{[q=2\bmod3]}\text{ for }p=1\bmod4

$$
on opposite contacts. The same theorem excludes $q=p$ from the opposite side and includes $q=p$ in the specified direct row. Substitution of (1) and (5) proves (3) and the stated direct rows.

## The wild three-adic comparison

If $W$ is not a cube over $\mathbb Q_3$, then $[c]=[W]^{\pm1}$ implies the same for $c$. The splitting field of $T^3+c$ over $\mathbb Q_3$ has inertia image $S_3$. Indeed the pure cubic subfield is degree three and nonnormal (its normal closure also contains $\sqrt{-3}$), so is not unramified and must be totally ramified. The sign extension $\mathbb Q_3(\sqrt{-3})$ is ramified as well. Thus inertia has order divisible by both three and two. In particular the common two-torsion representation restricted even to inertia is absolutely irreducible and its $G_{\mathbb Q_3}$-centralizer is trivial. For absolute irreducibility in characteristic two, diagonalize a three-cycle over $\overline{\mathbb F}_2$; a transposition exchanges its two distinct eigenlines.

We claim the *prescribed* two-torsion marking lifts to an integral $G_{\mathbb Q_3}$-isomorphism of the two-adic Tate modules. Here $p\ne3$ can be any single prime divisor of $P$. Both curves have potentially good supersingular reduction at 3: the reduced $J=1728-3(M/N)^2$ is zero because $N$ is prime to three, and the other invariant is zero. Identify each good geometric fiber over $\overline{\mathbb F}_3$ with $C:Y^2=X^3-X$. For an inertia element, its action on any prime-to-three Tate module has the same integral trace, of absolute value at most two, since it comes from a geometric elliptic automorphism of $C$. For an arithmetic degree-one Frobenius lift times an inertia element, the trace again is an integer independent of the Tate prime, of absolute value at most $2\sqrt3$. Indeed in the chosen identification the operator on torsion is $\alpha\pi_C$, where $\pi_C$ is the degree-three Frobenius of the curve defined over $\mathbb F_3$, and $\alpha$ the geometric isomorphism coming from descent between the Frobenius-conjugate fiber and the fiber. This can be seen on reduction of torsion points: first apply cubing to their coordinates, then the change between the good models and their conjugates; the latter extends uniquely to the good models and reduces to an origin-preserving isomorphism. The degree-three endomorphism on the supersingular curve is integral in its definite quaternion algebra with reduced norm three, giving the asserted trace bound. No trace-zero hypothesis on a chosen lift at this potentially bad prime enters.

For all these elements the two traces are congruent modulo $p$ by the actual marking; their stated bounds and $p>37$ make the traces equal in $\mathbb Z$. On the rational two-adic Tate modules the finite inertia representations therefore have the same characters and are equivalent. They are absolutely irreducible: an invariant line over a finite extension of $\mathbb Q_2$ would reduce, on intersecting the integral lattice and choosing a primitive vector, to an invariant line modulo its maximal ideal, contrary to the absolute irreducibility just proved. Character comparison for the finite common inertia quotient gives an intertwiner over $\overline{\mathbb Q}_2$, hence over $\mathbb Q_2$ by the linear Hom equations and irreducibility. In this common inertia representation the two matrices of the same Frobenius lift differ by a scalar since they induce the same conjugation of inertia. The scalar is $+1$ or $-1$ by their equal determinant three. If it were $-1$, equality of traces on the whole Frobenius coset would give $\operatorname{tr}(F\rho(h))=0$ for every inertia element $h$. The absolutely irreducible inertia matrices span the full matrix algebra over $\overline{\mathbb Q}_2$ by Burnside, and its trace pairing is nondegenerate. This would give $F=0$, impossible. Hence the rational Galois representations are isomorphic, first on the Weil group and then on its closure.

Scale a rational intertwiner by a power of two until it sends the source lattice into the target with nonzero reduction. Its residual image is inertia-stable and consequently the whole target modulo two. It is an integral lattice isomorphism. The resulting two-torsion map is the given one since the centralizer of the full local $S_3$-action is trivial. In particular there is a genuine fourth-level *local* isomorphism reducing to the prescribed global two-marking.

Its multiplier is either one or three modulo four. In the first case the relative discriminant character $\chi_{D_*}$ from [the oriented theorem, §1](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md) is trivial over $\mathbb Q_3$. To recall why, use the functorial torsor of fourth roots of the discriminant on the four-module with Weil pairing. A symplectic lift of the prescribed two-marking produces a square root of its oriented discriminant ratio fixed by every element of the local group when the lift is equivariant. Thus $D_*$ is a local square. The argument is valid after restricting the original group since the two-marking was kept fixed. [Fukuda–Yoshikawa, Theorem 5.1](https://arxiv.org/pdf/1503.06449).

If the multiplier were three, compose the local isomorphism with the rational degree-three isogeny on the companion. The composite is strictly symplectic at four and its two-marking is the prescribed one for that new companion, so $-3D_*$ would be a local square. Its valuation at three is odd for the choice in (1). This contradiction proves that the local lift is direct and $D_*$ is a square at three. Thus $\delta N=1\bmod3$ as a quadratic residue and $\delta=(N/3)$, proving (2).

Condition (4) now excludes both possible global orientations of the true cubic contact. One side is direct and its selected split contact would have $(D_*/q)=-1$, contradicting the direct split row. If there is also a $p=1\bmod4$ in $P$, the same reasoning allows either or both selected contact primes to be inert in $k$, by the direct inert row; if one equals that $p$, its symbol is already $+1$ by (5).

For an explicit form of the wild condition, $3\nmid M$ gives $v_3(y)=-1$ and $v_3(W+1)=1$; hence $W$ is a unit congruent to $-1$, but not $-1\bmod9$, and is not a cube. Similarly $v_3(M)=2$ gives $v_3(y)=1,\ v_3(W-1)=1$. Neither sufficient test is required in the theorem.

## Range of the exclusion

The two tests in (4) are compatible with true-pole residues and unbounded sizes in every slot. For example, for any proposed original $p>37,\ p=2\bmod3$, choose two distinct arbitrarily large primes $q_1,q_2=1\bmod3$ away from $6p$; one may take them $19\bmod24$ so both are $3\bmod4$. Choose an arbitrarily large prime $r=1\bmod3p$ which is a quadratic nonresidue at each $q_i$, and take $N=r^{p h}$ with $h$ positive odd. Then $(N/3)=1$, $(N/q_i)=-1$; the only pole is split and its depth is $2ph$, which is exactly two modulo four. Impose $M=24N\bmod q_1,\ M=-24N\bmod q_2$, with the respective contact valuations exactly one modulo $q_i^2$, and $M$ prime to $6pN$ by CRT. The signs and both endpoint alternatives are then tested by the actual rational inputs. Taking $q_i>P^2$ for a prescribed $P=p$ avoids any reliance on the previous small opposite-prime norm bound. This construction asserts compatibility with the listed congruences, not existence of a marked exceptional comparison. In fact (4) excludes that comparison at every prime, with no proposed prime needed in applying the result.

The earlier oriented theorem already identifies $D_*$, its support away from six, the individual comparison of $D_*/p$ with $D_*/q$, and the split-coordinate bound at an opposite prime. The [Eisenstein numerator theorem](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) already gives the residual quartic formula and the dyadic unramified parity argument for one coefficient. Here the choice of one companion for the whole original group, the strict $2P$-marking with arbitrary pole depths, and the forced orientation at wild three turn the signed denominator itself into the character in the contact equations. No unrestricted bound for the remaining denominator and contact configurations is claimed.