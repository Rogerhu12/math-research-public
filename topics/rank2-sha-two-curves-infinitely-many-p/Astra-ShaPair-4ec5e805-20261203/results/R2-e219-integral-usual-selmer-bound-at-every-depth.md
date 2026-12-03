# R2 — The original 219-twist satisfies the all-depth usual Selmer bound without an extra constant

**已证明。** The curve, character, differential and local conditions below belong to $E_{219}/\mathbf Q$. The threshold is the same $4B$ as for E137. No infinite set of primes satisfying that threshold is proved here.

## 1. Statement and actual source

Set $I=\mathbf Q(i)$, $d=219$, $E_d:y^2=x^3-d^2x$, and let $\psi_d$ be its primitive Gaussian character. Fix the positive primitive period of $\omega=dx/(2y)$. For a sufficiently large inert prime $p$ let $q=p^2$, $N=q-1$. For $B\ge1$ put $m=p^{B-1}$ and $k=1+Nm$.

Let $g_d$ be the complete primitive-conductor Robert unit, with the odd projection and fixed smoothing specified below. In the logarithm coordinate $z$ tangent to $\omega$, set
$$h_k^{(d)}=[z^{k-1}]\,\frac{d\log g_d}{dz},\qquad
 A_m^{(d)}=\frac{p^{m-1}h_k^{(d)}}{\binom{qm-1}{m-1}}.$$
Then $A_m^{(d)}\ne0$, its binomial divisor is a $p$-unit, and
$$\boxed{\quad v_p(A_m^{(d)})\ge
 \log_p|\operatorname{Sel}_{p^B}(E_d/\mathbf Q)|
 =2B+\log_p|\Sha(E_d/\mathbf Q)[p^B]|.\quad}\tag{1}$$
All Selmer groups here use the usual Kummer images. In particular, at this same prime:
- $v_p(A_{p^{B-1}}^{(d)})<4B$ for one $B$ implies $\Sha(E_d/\mathbf Q)[p^\infty]$ is finite;
- $v_p(A_{p^{B-1}}^{(d)})\le2B+1$ implies $\Sha(E_d/\mathbf Q)[p^\infty]=0$.

The mother result [one complete supersingular critical value at every integral depth](../../../rank2-sha-infinitely-many-p/results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md) gives this for E137. We use its proved local formal identity, not an unexplained substitution of 219 in its global theorem.

## 2. The primitive character, including 2, 3 and both primes above 73

The character of $\mathbf Q(\sqrt{219})$ has discriminant 876. Its pullback on norms from $I$ agrees with the pullback of $\chi_{-219}$: their quotient is $\chi_{-4}$, whose norm pullback is trivial. Hence
$$\psi_d=\psi_1(\chi_{-219}\circ N_I).$$
At 2 the quadratic character $\chi_{-219}$ is unramified, since its discriminant is odd; $-219\equiv5\pmod8$. The inertia of $\psi_1$ at $1+i$ contains a primitive fourth root of unity, and its conductor exponent is three. The unramified twist leaves this inertia and exponent unchanged.

At 3 the norm $\mathbf F_9^\times\to\mathbf F_3^\times$ is onto, so the pulled-back primitive quadratic character is nontrivial on inertia and has conductor exponent one. At each of the two primes above 73 the extension is split, the local norm is the identity, and the primitive quadratic character is ramified of exponent one. Thus a conductor generator is
$$f_d=(1+i)^3\,219.$$
There are no other bad places.

On both relevant residual CM branches, and on their Tate duals, inertia at these bad places remains nontrivial: its order is 2 or 4, whereas $p$ is large and cyclotomic inertia is trivial away from $p$. Thus local $H^0$ and $H^2$ vanish. The unequal-characteristic Euler characteristic implies $H^1=0$ over the residue field. The exact sequences through powers of $p$ give the same vanishing for every $\mathcal O/p^B$, where $\mathcal O=\mathbf Z_{p^2}$. This proves, rather than discards, the original bad local conditions.

Choose a fixed integer $u>1$ with $u\equiv1\pmod{8\cdot219}$, prime to $6\cdot219$, for instance $u=1753$. Form the full primitive ray sum of the Robert units at the points labelled by $\Omega_d\psi_d(\mathfrak b)/f_d$, with their actual character weights; smooth by $(u)$ and take $G/(G\circ[-1])$. This is the same construction as the mother's [one mixed critical Hecke value and its exact supersingular polar term](../../../rank2-sha-infinitely-many-p/results/R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md), now with the conductor and character just established. The complete ray sum, not one selected torsion point, is used.

Exclude the finite set dividing the fixed conductor, $6u(u-1)$ and the fixed tame indices. On either odd branch the odd projection contributes the unit 2. At weight $k$ the smoothing factor is $u^2-u^k\equiv u^2-u\pmod p$, a unit, since $k\equiv1\pmod{p-1}$. The same is true on the conjugate residual branch. Thus this smoothing is an Iwasawa unit; it changes no divisor or length comparison. The exact full coefficient is the mother's highest-critical expression, with $f_d,\psi_d,\Omega_d$ and the whole smoothing retained. Its nonzero factor times $L(\bar\psi_d^k,k)$ is nonzero by the absolutely convergent Euler product, since $k>k/2+1$. This proves the asserted nonvanishing of $A_m$.

## 3. Global complex and the physical elliptic unit

For precision, the global rank-one and torsion assertions are arithmetic inputs, not consequences of an Euler characteristic alone. Use Johnson-Leung–Kings, *On the equivariant and the non-equivariant main conjecture for imaginary quadratic fields*, Asian J. Math. 14 (2010), 1–26, [original paper](https://arxiv.org/pdf/0804.2828): Lemmas 4.3 and 4.4 give perfectness and derived specialization, and Theorem 5.2(2),(3) gives the required rank-one $H^1$ and torsion $H^2$ with the elliptic-unit characteristic identity. On a unit eigenspace $\rho$ the coefficient convention in that theorem is $\chi=\rho^{-1}$; both choices of the CM branch are made using this convention. No additional inert-prime $\mu=0$ statement is used.

The nontrivial residual inertia at $p$ eliminates degree zero, and the preceding bad-place computation eliminates the bad permutation terms. The perfect global complex therefore has a free model in degrees 1 and 2 with a $t$ by $t+1$ differential $D$ of full fraction-field rank $t$. The difference of the free ranks is the global Euler characteristic. The local module has rank two, with chain localization $U$. These are precisely the global constructions used in the mother's [highest critical value and whole residual group](../../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md).

The complete-conductor Robert distribution is the elliptic-unit element on the indicated character component. Passing to the complete tame ray and taking the prime-to-$p$ idempotent has unit denominator. The smoothing just checked multiplies this element by a unit, and the nontrivial inertia removes the unwanted conductor permutation terms. Thus the theorem gives
$$\operatorname{char}_\Lambda H^2
 =\operatorname{char}_\Lambda(H^1/\Lambda g_d),\qquad
 \Lambda=\mathcal O[[\mathbf Z_p^2]].\tag{2}$$
All these statements are on the actual primitive character, not on an auxiliary curve.

Here is the integral consequence needed at every specialization. The kernel of $D$ is rank one and reflexive: it is a kernel between free modules with torsion-free image, and satisfies the depth-two condition. A rank-one reflexive module over the regular factorial ring $\Lambda$ is free. Choose a primitive generator $v$. The signed maximal-minor vector of $D$ is $av$ and $g_d=bv$, with $a,b\in\Lambda$. At every height-one prime, Smith form says that the valuation of $a$ is the length of $H^2$ there; the valuation of $b$ is the length of $H^1/\Lambda g_d$ there. Equation (2) makes these valuations equal. Unique factorization then gives $a/b\in\Lambda^\times$. Thus the cofactor vector equals the actual $g_d$ times one common Iwasawa unit, not separately chosen units after specialization.

## 4. Local integral row and its usual Kummer kernel

At the prime over $p$ the curve is an unramified quadratic twist of E1, and this twist is trivial over $I_p$. It has Frobenius square $[-p]$. Its strict local tower is the same Lubin–Tate tower for $-p$ used in the mother local proof.

The mother all-depth identity gives, on every actual norm-coherent local column $v$,
$$A_m(v)\equiv(p+1)a_1(v)\pmod{p^B},\tag{3}$$
where $a_1$ is the weight-one Coates–Wiles row. It depends only on $[-p](w)=-pw+w^q$ and $m=p^{B-1}$. The original differential can be preserved as follows. E219 and E137 are isomorphic over $I_p$ by a quadratic-twist isomorphism with unit scale, because every element of $\mathbf F_p^\times$ is a square in $\mathbf F_{p^2}^\times$. Their primitive differentials differ by $e\in\mathcal O^\times$. The weight-$k$ row scales by $e^{-k}$ and the weight-one row by $e^{-1}$, while
$$e^{k-1}=e^{(p^2-1)p^{B-1}}\equiv1\pmod{p^B}.$$
Thus (3) holds in the original primitive differential and not merely in an unspecified period frame. The binomial in the definition of $A_m$ is a unit by the same exact local formula.

We spell out the integral Kummer step. Let $T$ be the appropriate scalar-conjugate CM Tate module and $L$ the image of the completed local point group in $H^1(I_p,T)$. The weight-one reciprocity comparison identifies
$$L\otimes\mathbf Q_p=\ker(a_1)\otimes\mathbf Q_p.$$
The row $a_1$ is onto: the mother proof uses the actual norm-fixed Coleman unit $\beta-w$, where $\beta^{p^2-1}=1+p$ and $\beta\equiv1\pmod p$, with $a_1=-1/\beta$. Alternatively, this is the weight-one case of Jonathan Dee, *Selmer Groups of Hecke Characters and Chow Groups of Self Products of CM Elliptic Curves*, [arXiv:math/9901155](https://arxiv.org/pdf/math/9901155), Proposition 4.2.4 together with Propositions 4.1.2, 4.1.4 and Theorem 4.2.2.

The inverse-limit Kummer exact sequence gives
$$H^1(I_p,T)/L\simeq T_pH^1(I_p,E_d).$$
The right side has no $p$-torsion: if a compatible sequence is killed by $p$, each term is $p$ times the next term and is therefore zero. Hence $L$ is saturated. The kernel of an onto integral row is saturated too, so equality of rational kernels gives equality of integral lattices. Residual dual invariants vanish, and local duality gives $H^2(I_p,T)=0$. Therefore
$$H^1(I_p,T)/p^B\simeq H^1(I_p,T/p^B),$$
and reduction of the onto row has precisely
$$\ker(a_1\bmod p^B)
=\operatorname{im}\big(E_d(I_p)/p^BE_d(I_p)\longrightarrow H^1(I_p,T/p^B)\big).\tag{4}$$
At good places away from $p$ the unramified condition is the usual Kummer condition. At bad places the entire cohomology is zero by §2. All usual conditions have now been retained.

## 5. Matrix comparison and descent to the original rational curve

The characters $\psi_d^k$ and $\psi_d$ agree modulo $p^B$: their tame parts agree because $N\mid k-1$, and their principal-unit values agree because the extra power is divisible by $p^{B-1}$. Consequently the entries of $D$ and $U$ at these two characters agree modulo $p^B$.

Append the actual row $A_mU$ to $D$ at $\psi_d^k$, forming a square matrix $M_k$. At $\psi_d$ append $(p+1)a_1U$, forming $M_1$. Equation (3) gives $M_k\equiv M_1\bmod p^B$. The cofactor identity of §3 makes $\det M_k$ equal to $A_m(g_d)$ times a unit. Equations (3)–(4), derived specialization and the other local conditions identify $\ker(M_1\bmod p^B)$ with the complete usual Selmer group over $I$ in the conjugate CM realization.

For odd $p$, restriction and norm identify its conjugation invariants with $\operatorname{Sel}_{p^B}(E_d/\mathbf Q)$. Multiplication by $i$ exchanges the plus and minus summands of the underlying elliptic group. Since the residue field of $\mathcal O$ has $p^2$ elements,
$$\operatorname{length}_{\mathcal O}\ker(M_1\bmod p^B)
=\log_p|\operatorname{Sel}_{p^B}(E_d/\mathbf Q)|.$$
Every Smith entry of valuation $a$ contributes $\min(a,B)$ to this kernel length and $a$ to the determinant valuation. This proves the inequality in (1). The Kummer exact sequence, the mother's exact rank-two certificate and absence of rational $p$-torsion give the equality in (1).

Finally the usual Selmer corank is even, by the $p$-parity theorem and root number $+1$, as in the mother all-depth result. If the divisible part of $\Sha[p^\infty]$ is positive, its corank is at least two, so $|\Sha[p^B]|\ge p^{2B}$. A bound $v_p(A_m)<4B$ excludes this; cofiniteness then gives finiteness. A nonzero finite usual group has a perfect alternating Cassels–Tate pairing and at least two independent order-$p$ classes. Hence the stronger bound $v_p(A_m)\le2B+1$ excludes both nonzero possibilities and gives vanishing. No additive constant or changed local condition appears.

**Remaining:** proving the displayed strict bound at infinitely many research primes, for at least one of the two fixed curves, is not part of this comparison theorem.
