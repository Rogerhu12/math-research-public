# Nearly quadratic conductor barriers and cancellation of all odd quartic contacts

**Theorem (proved).** Let $E/\mathbf Q$ be an actual non-CM nonsplit normalizer pair at $p>37$, with Cartan field $K$ of absolute discriminant $D$, binary sign $\delta$, and $J=j(E)$. Define
$$
 P=\prod_{\substack{q\nmid6p\\v_q(J)<0,\ v_q(J)\ {\rm odd}}}q,\qquad
 U=\prod_{\substack{q\nmid6p\\v_q(J)>0,\ 3\nmid v_q(J)}}q,\qquad
 W=\prod_{\substack{q\nmid 2pD\\\delta\ {\rm ramified\ at}\ q}}q .
$$
Use any applicable row:

1. Two is inert in $K$, the projective $p$-inertia image at two contains an element of order three, and $\delta$ is unramified there. Take $C=UP$.
2. Two ramifies in $K$ and $\delta|_{G_K}$ is unramified at two. Take $C=W$.
3. Two ramifies in $K$. On inertia over $K$ at two, the binary sign agrees with the character that is $-1$ on the projective order-two rotation and trivial on order-three rotations. More precisely this means equality with the restriction of any character of the projective torus of order $(p+1)/\gcd(3,p+1)$. Take $C=P$.

Write $M=DC^2$. In every row, uniformly along actual pairs with $p\to\infty$,
$$
                         MD^2\ge p^{2-o(1)},\qquad
                           M\ge p^{2/3-o(1)}.                         \tag{1}
$$
For every $\varepsilon>0$, $M\le p^{2-\varepsilon}$ forces integrality for sufficiently large $p$. At fixed $K$ one has $C\ge p^{1-o(1)}$. No condition on inertia at $p$ is necessary, including in row 1. The two sign fields can be different.

## 1. Large angular orders and the local conductor

Use a character $\psi$ of the projective torus $T$ of order $d$, and set $\theta_a=\delta|_{G_K}\psi^a$ for all $(a,d)=1$. The choices of $d$ in the three rows are respectively
$$
                        p+1,\quad (p+1)/\gcd(6,p+1),\quad
                                          (p+1)/\gcd(3,p+1).
$$
In all cases $d\ge(p+1)/6$. The [dyadic comparison, §1](R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md) proves the ring class property, and shows that on inertia at $p$ the original rotation image has index at most three. Thus the restriction of each $\theta_a$ on local units has order at least $d/6$, including the possible quadratic cancellation. Its conductor exponent at $p$ is exactly one for large $p$, and its local index in the character group of $T$ is at most $36$. All character values have order prime to $p$.

At two in row 1 the inertia acts inside $T$ since $K$ is unramified. Its projective image is cyclic and contains order three, so it has precisely order three by the finite geometric inertia calculation in the dyadic comparison. A primitive character sees its nontrivial tame cubic. The sign is unramified, so the two-adic angular condition of [the sign period theorem](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) holds. In row 2 the chosen $\psi$ kills all projective inertia over $K$ away from $p$. In row 3 its kernel contains every order-three rotation, and its value on the unique order-two rotation is $-1$ since the kernel has odd size. Every primitive power has the same restriction on the inertia over $K$ at two. Thus the product is unramified there in both ramified-field rows.

Let $c_a$ be the part of the primitive ring conductor prime to $2p$. We claim
$$
                               c_a\mid 9C.                            \tag{2}
$$
Row 2 follows from the dyadic comparison. In rows 1 and 3, fix $q\nmid6p$. At a pole all projective inertia is trivial, $K$ is unramified, and the binary sign ramifies exactly at odd order by the Tate description. At a potential-good prime the cyclic inertia order is $e=12/\gcd(12,v_q(\Delta_{\min}))$. The binary sign is given by the discriminant square class and is ramified exactly at odd valuation, i.e. $e=4$. In this case the projective inertia generator is an involution. If inside $T$, both $\psi^a$ and the sign take value $-1$, and the product is trivial on inertia. If outside $T$, the inertia over $K$ consists of even powers and both restrictions are trivial there. This removes **all** these quartic contacts.

For $e=3,6$ the binary sign is unramified and the projective rotation has order three, being necessarily inside $T$. These are exactly the nontriple positive contacts counted by $U$. In row 1 this rotation survives, in row 3 it is killed. For the remaining $e=1,2$ the projective image and the sign are both unramified. At three the projective inertia over $K$ has exponent dividing six. The cubic part of its unit character has ring exponent at most two by [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md), and the quadratic part is tame with ring exponent at most one. This proves (2).

## 2. Many joint pairs over the retained frequencies

It suffices to prove (1) along any sequence with $M\le p^{2-\varepsilon}$ for fixed $\varepsilon>0$, since all other sequences satisfy the required liminf by letting $\varepsilon$ decrease. In this range $D\le p^2$. Keep precisely the principal-series characters of index $A\le L_0$ from [the double Fourier rank theorem, §2](R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series.md). They form a union of full type orbits with $A\le p^{o(1)}$, and the removed rows are fewer than $\varphi(d)/2-1$. For every primitive angle $a$, write $M_a=Dc_a^2\le81M$. Its base class number satisfies
$$
                    h_{c_a}\ll\sqrt{M_a}\log(2M_a)
                                      \ll\sqrt M\log(2M).
$$
The [ordered-pole multiplicity theorem](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md) now gives at each retained type and every such angle at least
$$
               t\ge p^{-o(1)}
                    \min\left\{\frac{\sqrt p}{M^{1/4}},
                                      \frac p{\sqrt M}\right\}
                 =p^{-o(1)}\frac{\sqrt p}{M^{1/4}}                 \tag{3}
$$
nonzero systems. Indeed the local angular index is bounded, the first cutoff uses $h_{c_a}$ rather than the discriminant, and both cutoffs tend to infinity at least by a fixed power. Each is good at the specified joint embedding by [the dihedral comparison](R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system.md).

Use [the shift operators](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) with the retained rows, justified by the double Fourier rank theorem. For even $d$ the same construction applies: $\mathbf Q(\zeta_d)$ and $\mathbf Q(\zeta_{p-1})$ are linearly disjoint since $\gcd(d,p-1)\le2$, and all projector and residue arguments were independent of parity. This proves $J$ integral and gives
$$
                 p^{-o(1)}\sqrt p/M^{1/4}
                            \le t\ll\sqrt D\log^2(2D)\log p.
$$
Take fourth powers to obtain the first part of (1), then use $D\le M$. More explicitly, a sequence with $MD^2\le p^{2-\varepsilon}$ would satisfy the initial size hypothesis and contradict this last comparison. This proves the asserted uniform quantifier.

In rows 1 and 3 a single member of $P$ is already at least $2p-1$, so in the integrality range the product $P$ is automatically one. In particular integral row 3, and row 1 with $U=1$ and integral $J$, require $D\ge p^{2/3-o(1)}$. The theorem does not control large products of odd-order true poles.
