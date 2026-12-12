# Relative cubic orientations with large rotation and one cyclic shift

**Theorem (proved).** Let $E/\mathbf Q$ be an actual non-CM nonsplit normalizer pair at $p>37$. Suppose the Cartan field $K$, of absolute discriminant $D$, is also the quadratic subfield of the $S_3$ field of $E[2]$, and two is inert in $K$. On $G_K$ choose either cubic character $\beta$ of the binary lines, and a character $\psi$ of the projective $p$-rotation group $T$ of order $d\ge(p+1)/6$. Assume only the following dyadic condition on their product:
$$
                        \theta=\beta\psi\ \text{is unramified at two}.
$$
For all large $p$ its primitive ring conductor has the form $pc$, $(c,2p)=1$. Put $M=Dc^2$. Along actual pairs as $p\to\infty$,
$$
                         D^2M\ge p^{2-o(1)}.                           \tag{1}
$$
Also $M\le p^{2-\varepsilon}$ forces $J=j(E)$ integral for sufficiently large $p$ depending on $\varepsilon>0$. There is no prescribed behavior of $\beta$ at $p$.

Write $U$ for the product of $q\nmid6p$ with $v_q(J)>0$ and $3\nmid v_q(J)$. Choose $\psi$ of order $(p+1)/2$. For each $q\mid U$, exactly one of $\beta\psi,\beta^{-1}\psi$ is ramified there. Write $U_+,U_-$ for the products of the primes where the respective characters are ramified. Thus $U_+U_-=U$.

* If the binary and projective $p$-inertias at two both have order prime to three, then
$$
             D^3U_+^2,\ D^3U_-^2\ \ge p^{2-o(1)},\qquad
                              D^3U\ge p^{2-o(1)}.                     \tag{2}
$$
  In particular $DU\le p^{2-\varepsilon}$ forces integrality.
* If both inertia groups there have order divisible by three, then $D^3U_s^2\ge p^{2-o(1)}$ for the particular sign $s$ cancelling the two-adic ramification. In this case $DU_s^2\le p^{2-\varepsilon}$ forces integrality.

## 1. Character and good systems

Both factors are trivial on rational idèles by the dihedral transfer computation in [the dyadic comparison, §1](R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md). The same computation shows that the inertia of $T$ at $p$ has index at most three. Multiplication by $\beta$ loses at most another factor three in order. Thus the angular order of $\theta$ on units at $p$ is at least $d/9$. Its order is prime to $p$, it is tame at $p$ with ring exponent exactly one for large $p$, and its local index is at most $54$. All conjugates $\theta^a$ for $a$ prime to $m=\operatorname{lcm}(3,d)$ have the same conductor and satisfy these bounds.

Assume $M\le p^{2-\varepsilon}$. Take the regular principal series characters $\alpha$ retained in [the double Fourier theorem, §2](R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series.md) with parameter $d$. By [ordered poles at $p$](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md) in the Steinberg case, for every such $\alpha$ and every $a\in(\mathbf Z/m)^\times$ there are at least
$$
                t\ge p^{-o(1)}\sqrt p/M^{1/4}                          \tag{3}
$$
normalized complex new systems $F$ at $2p^2$ with regular $p$-type $V_\alpha$ and $L(F/K,\theta^a,1)\ne0$. Here $h_c\ll\sqrt M\log(2M)$ and the other cutoff $p/(2\sqrt M)$ is larger in order than $\sqrt p/M^{1/4}$.

For $L$ the compositum over $K$ of the fields of $\beta,\psi$, each such system satisfies
$$
                   e_F(J_0(2p^2)(L)\otimes\mathbf C)^{\theta^{-a}}=0. \tag{4}
$$
Indeed [the joint dihedral Selmer comparison, §§2–3](R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system.md) applies with the following local verifications. The Steinberg monodromy at two excludes CM, the absolute discriminant of $K$ is prime to $2p$, and the inner twist field is unramified outside $2p$. Thus it cannot contain $K$. Squared rotations still provide distinct eigenlines, since the order of $(\theta^a)^2$ tends to infinity, and a reflection exchanges them. The factor at two is singly bad and the two factors at $p$ are one by the coprime-except-for-two bound on the orders dividing $p+1,p-1$, since the angular order exceeds two. This is the Euler calculation of [the Steinberg cubic comparison, §1](R2119-rank-zero-with-common-ramification-in-the-actual-cubic-principal-series.md). The simultaneous image, ordinary prime, Selmer and Kummer arguments are now exactly those of the joint comparison at the specified pair of embeddings. Enlarging to $L$ just takes invariants of the kernel first.

## 2. A single label even for dependent characters

Use $X=X_0(2p^2)$, $A=J_X$. Write the markings as a binary line $B$ and a pair of distinct $p$-lines $(C,bC)$, $1\ne b\in T$, on the same middle curve. Choose labels $u_B\in\mu_3$, $v_C\in\mu_d$ transforming by $\beta,\psi$ respectively as in [the binary integrality argument, §1](R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md). Define an actual point in $A^m(L)$ by
$$
          P_{b,j}=\sum_{u_Bv_C=\zeta_m^j}
                     \big([(E,B,C,bC)]-[\infty]\big),\quad
                                  j\in\mathbf Z/m .
$$
The labelling uses all pairs of markings, independently of the Galois orbit of one pair. Over $K$ each fibre is permuted into the fibre translated by the logarithm of $\theta$. The primitive $a$-coordinate of the shift is the sum with weights $u_B^a v_C^a$ and has point character $\theta^{-a}$. The constant cusp drops out. In particular the shift does not require $[L:K]=3d$ or even $[L:K]=m$.

Apply the integer box construction of [the shift theorem, §2](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) orbit by orbit to this length $m\le3(p+1)$. Use the $p$-type projector, count the two-old systems once each among the bad systems, and use the depleted Sturm matrix at level $4p^2$ from [the ordered-pair height argument, §1](R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md). For an orbit of $e$ types and $s\ll p$ systems per type, including the old ones, the independent products of the chosen away operators with the primitive shift projector and shift powers give $se\varphi(m)$ coordinates. At least $te\varphi(m)$ are good by (4). Goodness defined by (4) and newness is Galois-stable. Thus one obtains a nonzero integral operator $V$, killing all bad coordinates, of log norm $O((p/t)\log p)$, with $VP_b$ torsion for every $b$.

For a surviving coordinate its conjugates meet **every pair** consisting of a type in this orbit and a primitive exponent modulo $d$. In fact $\mathbf Q(\zeta_{p-1})$ and $\mathbf Q(\zeta_d)$ are disjoint since $\gcd(p-1,d)\le2$. Prescribe the two actions and extend the automorphism to all coefficients. Its effect modulo three need not be prescribed. Whichever binary weight results, it is one of the two nontrivial weights. This distinction is essential if $3\mid p-1$.

## 3. Detection and the two products

Every element of $\operatorname{Gal}(L/\mathbf Q)$ outside $\operatorname{Gal}(L/K)$ squares to one by projection to the two dihedral factors. As $D\le p^2$, use the two polynomial-size inert primes of [the shift theorem, §3](R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) congruent to one modulo $p^2$ to kill torsion and limiting cusps. All integral logarithms, period bounds and tail estimates there apply to $A^m$ with the level $2p^2$ estimates of the ordered-pair height argument. At a true pole the binary sign is unramified because $K$ is, so its depth is even and the common parameter $q_E^{1/(2p)}$ has positive integral valuation.

At every retained pair the binary factor of the primitive first coefficient is a difference of distinct cube roots up to the fixed normalization, by [binary integrality, §2](R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md). It is a unit at a true pole and has constant nonzero absolute value at infinity for **either** lift. Thus all retained entries of the double Fourier matrix with order $d$ must vanish at a pole, or at a complex cusp deeper than $C(p/t)\log p$ in the negative logarithm of the common parameter the same entries must be smaller than any required fixed inverse power of $p$ by increasing $C$. Both conclusions contradict the double Fourier theorem. This proves integrality and $1+h(J)\ll p^2\log p/t$. Comparing (3) with [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) proves (1) as in [the nearly quadratic barriers, §2](R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md), since a sequence violating (1) by a fixed power would satisfy the size assumption.

Finally take $d=(p+1)/2$. This kills every involution but retains elements of order three. At $q\nmid6p$ of potential good reduction the geometric inertia has cyclic order $1,2,3,4$ or $6$. Its order-three part acts faithfully also on $E[2]$ by the pro-two kernel of reduction on the two-adic Tate module. It occurs just at $q\mid U$ by the tame formula in the nearly quadratic barriers. On inertia over $K$ at all other such primes the binary rotation is trivial, and so is $\psi$. At a pole the $p$-inertia is projectively trivial and binary inertia is trivial by even depth. Hence on $U$ the two tame cubic characters cancel for exactly one choice and off $6pU$ both products are unramified. At three the ring exponent is at most two by [R66 §3](R66-cubic-conductor-nonvanishing-and-tate-primes.md) on the cubic part, with the prime-to-three part tame. Consequently $c_s\mid9U_s$ for each admissible sign. At two both images are cyclic over the unramified $K_2$, of order at most three by the geometric inertia calculation for the projective image and by $A_3$ for the binary one. This gives both signs or one as stated, since the tame cubic quotient is unique. Apply (1) to each admissible sign and take the geometric mean when both are available. In that case $D\min_s U_s^2\le DU$, which gives the asserted integrality as well.
