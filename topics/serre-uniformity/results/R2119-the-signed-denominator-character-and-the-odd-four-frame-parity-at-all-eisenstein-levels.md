# The signed denominator character at all Eisenstein levels and the parity of the joint odd marking

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM. Suppose its binary permutation sign field and the nonsplit Cartan fields for a nonempty set of exceptional primes $p>37$ all equal $F=\mathbf Q(\sqrt{-3})$. Take any attained normalizer levels $P=p^{h_p}$ there. Write $J=j(E)$ and
$$
                  R=\prod_{q:\ -v_qJ>0,\ -v_qJ\equiv2\bmod4}q .
$$
Normalize $E$ by twisting it so the discriminant is $-3$ modulo rational fourth powers. Indeed if $\Delta=-3s^2$, twisting by $s$ gives $-3s^8$. Put $A_z:y^2=x^3+z^2$. Let $\lambda_P,\lambda_P^0$ be the signed linear characters of the normalized $E$ and $A_1$ on $G_F$ in the compatible orientation of [the simultaneous rational twists theorem](R2119-simultaneous-rational-twists-at-the-eisenstein-and-gaussian-cartan-primes.md). Then for one sign independent of all levels
$$
     \xi_P=\lambda_P/\lambda_P^0,\qquad
     \xi_P^6=1,\qquad \xi_P^3=\chi_{\pm R}|_{G_F}.                     \tag{1}
$$
Here $\chi_v$ denotes quadratic Kummer. In particular $E[P]$ is the rational Galois module of a quadratic twist by this same signed product of some $A_{z_P}$. This needs no class-group restriction on small line fields and permits every rational denominator.

Use the signed two-dimensional type $W$ of $\eta^6$ on the four-frame without a further cubic factor. Choose linear Cartan weights $\nu_P$ trivial on the CM subgroup $\mu_3$ with $\prod_P\nu_P(-1)=-1$. Put $b_\pm=\chi_{\pm\sqrt{-3}}$ over $F$. For either four-frame line take the character by arithmetic reciprocity of
$$
       \theta=b_\pm\prod_P(\nu_P\circ\lambda_P)
                =b_\pm\,\chi_{\pm R}|_{G_F}\prod_P(\nu_P\circ\lambda_P^0).     \tag{2}
$$
The first sign chooses the line and the second is the fixed sign of (1). If $\pi$ is a unitary cuspidal representation of weight two, spherical off $2\prod P$, containing $W$ at two and each $\nu_P$ on the compact nonsplit units of its principal-congruence invariants at $P$, then
$$
              W(\pi_F\otimes\theta)=-1,\qquad
              L(1/2,\pi_F\otimes\theta)=0 .                          \tag{3}
$$
Here $\pi_F$ is base change. Use the automorphic right-action convention of [the full-six signs, §2](R2119-the-actual-full-six-marking-preserves-negative-central-signs-for-four-fixed-cm-comparisons.md). For dual geometric types invert the angular and Rankin characters together.

## 1. Removing the fourth and quadratic phases

By §1 of the simultaneous rational twists theorem $\xi_P^{12}=1$, and at $p$ its inertia order is the geometric defect $12/\gcd(12,v_p\Delta_{\min})$. The normalized discriminant valuation is divisible by four, so this order divides three. At other potentially good $q\ge5$ the same defect formula applies to geometric inertia, while $A_1$ has good reduction. Minimalization changes valuations by multiples of twelve.

There are no poles at two and three by the exceptional-prime pole bound. At three the inertia on $G_F$ of each curve is cyclic, being detected faithfully in the Cartan. Order four is impossible. Such an element on the two-adic Tate module would have determinant one and characteristic polynomial $X^2+1$, so its difference from one has determinant of valuation one. It would give a nonidentity involution on two-torsion, an odd permutation, impossible over $F$ for either curve. Each inertia order is even since the discriminant valuations over $F$ are $2\bmod4$ for $E$ and $6$ for $A_1$, and acquiring good reduction requires scaling by a twelfth power. Since elliptic automorphisms have orders $1,2,3,4,6$, both cubed characters on inertia are the unique nontrivial quadratic there and cancel.

At two the cyclic geometric inertia of $E$ has order dividing six. When $3\nmid v_2 J$, the relation $c_4^3=J\Delta$ forces the ramification index for good reduction to be divisible by three. When $3\mid v_2 J$, apply §1 of [the dyadic-depth theorem](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md). Its local proof uses just integrality at two, the two prescribed sign fields and the latter divisibility. Indeed $J=1728-3u^2$ with $u$ two-integral and $t^3=J$ locally. Cyclic projective inertia on the four three-lines fixes the blocks of the pairing attached to $t$. The unramified block sum forces $v_2u=3$ and $4\mid t/4$ as shown there. The three block sums then all give unramified squareclasses over $F_2$, killing projective inertia. This excludes order four in this case too.

The quadratic part of dyadic inertia can be killed by a rational local quadratic twist $d$. Indeed it acts by central signs and is invariant under Frobenius, so extends to the local Galois group by choosing the value one on a Frobenius generator of a section of the unramified quotient. The twist acquires good reduction over the maximal unramified base after an extension of odd degree dividing three. Thus $4\mid v_2\Delta_{E^{(d)}}$. Since $4\mid v_2\Delta_E$, the twisting law gives $2\mid v_2 d$. Consequently the original quadratic part is trivial on inertia or equals $\chi_{-1}$ there, as the unit squareclasses of $\mathbf Q_2$ are represented by $1,5,-1,-5$ and $5$ gives the unramified quadratic. For $A_1$ dyadic inertia already has order dividing three by comparison with $A_4$ (isomorphic to $Y^2+Y=X^3$) over a cubic radical.

Finally at a true pole of order $m$ write $e=1$ for a ramified splitting twist of the Tate curve and zero otherwise. Then $v_q\Delta_{\min}=m+6e$ since $q\ge5$. Thus $m$ is even and $e\equiv m/2\bmod2$. The upper unipotent inertia vanishes in the actual normalizer at every attained level, by the simultaneous twists theorem. Hence the cubed ratio detects precisely the ramification of this splitting sign. In particular the dyadic quadratic restriction and every pole sign are the same at all coefficient primes.

It follows that $\xi_P^6$ is unramified everywhere and therefore trivial by class number one. For $\xi_P^3$ choose the sign of $R$ so that $\chi_{\pm R}$ has the prescribed dyadic inertia, possible since $R$ is odd. This matches inertia also at every odd place of $F$ by the preceding calculation. Class number one again proves (1). By §2 of the simultaneous twists theorem, the remaining cubic cocycle $\xi_P^4$ is realized by a rational cubic twist of $A_1$ and complex conjugation can be matched by a scalar basis change at the whole $P$. This proves the rational module assertion. The product formula (2) follows since the $\nu_P$ kill cubic units and their total sign is odd.

## 2. Local matching and the global sign

The two actual four-frame lines follow from [the signed fourth-level theorem, §1](R2119-a-true-fourth-level-quadratic-twist-of-the-eisenstein-invariant-rows-at-a-bad-dyadic-target.md). The action on a fourth root of $\Delta$ and its conjugate gives the dihedral representation for the splitting field of $X^4+3$, induced from either $b_\pm$. The identification uses just the discriminant. Its determinant is $\chi_{-4}$ and $-I$ acts by $-1$. Taking one line over $F$ and one angular line at each $P$ gives exactly (2), inducing together with its conjugate on passage to the rational group. These conjugates are distinct already on dyadic inertia.

Put $\alpha=\prod_P\nu_P|_{(\mathbf Z/P)^\times}$, and write $\widetilde\alpha$ for its composition with the cyclotomic character via arithmetic reciprocity. Transfer gives $b_\pm|_{\mathbf A_\mathbf Q^\times}=\chi_{-4}\epsilon_F$, with $\epsilon_F$ the field character. The transfer for $\lambda_P$ is $\epsilon_F$ times the cyclotomic character modulo $P$, by the determinant on the two cosets as in the full-six signs. Thus
$$
               \theta|_{\mathbf A_\mathbf Q^\times}
                         =\chi_{-4}\widetilde\alpha=\omega_\pi^{-1}.
$$
The last equality follows from the compact scalar action and triviality on positive reals in the finite-central-character normalization. This includes uniformizers.

At the inert $p$, CM reciprocity gives inverse unit reduction modulo $P$ for $\lambda_P^0$. All other factors of (2) are unramified there, so $\theta_p^{-1}$ on units is the compact weight in the hypothesis. At two the extra quadratic inertia merely permutes the pair $b_\pm$ on units.
Both of these characters occur on $\mathcal O_{F_2}^\times$ in $W$. The order-three lifts are killed, and on $1+2\mathcal O_{F_2}$ the two trace-one parameters are $\zeta_3,\zeta_3^2$ by [the four-frame orientation calculation](R2119-the-deeper-original-cardano-side-at-two-and-its-own-conductor-bound.md). The radicals $\pm\sqrt{-3}$ give precisely these characters. They have conductor exponent two since each radicand differs from one by valuation one, so translating the square root gives an Eisenstein generator of the maximal order with discriminant exponent two. Their ratio $\chi_{-4}\circ N$ is ramified and their restriction to rational units is nontrivial modulo four. This determines the two trace-one parameters.

Consequently $\operatorname{Hom}_{F_v^\times}(\pi_v,\theta_v^{-1})\ne0$ at each marked prime, since units and the rational center generate the local multiplicative group, and a unitary pairing gives the functional. Elsewhere at finite places this Hom is nonzero by the principal-series case of the toric criterion, even at all the ramified poles. At infinity weight two has no weight zero on the compact circle while the definite transfer does. By the Tunnell–Saito criterion in L. Cai, J. Shu and Y. Tian, [*Explicit Gross–Zagier and Waldspurger formulae* (2014), §3A, Lemma 3.1 and the preceding paragraph](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), the local signs multiply to $-1$. Indeed the local evaluations of $\theta$ and $\epsilon_F$ on $-1$ each have product one, and only infinity prescribes division. Central compatibility gives the self-dual functional equation. This proves (3).
