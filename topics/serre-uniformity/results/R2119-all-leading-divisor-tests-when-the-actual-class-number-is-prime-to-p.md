# The class-number-prime-to-p case with every possible pole depth

**Theorem (proved).** Let $K$ be imaginary quadratic with $p>37$ inert and $p\nmid h_K$. Fix $h\ge1$, $N=p^h$, $m=p^{h-1}$, and a surjective anticyclotomic reciprocity character on the norm-one principal units at $p$ with values in $\mathbf Z/(mN)$. Fix a finite set $S$ of primes unramified in $K$ and different from $p$, satisfying $q\equiv\epsilon_K(q)\bmod N$, and integers $s_q\ge h$. Write
$$
                 u_q=s_q-h,\qquad t_q=\max(0,2h-s_q).
$$
Let $M_i^0$ be the anticyclotomic degree-$p^i$ field unramified away from $p$ defined by the normalized local character truncated to degree $p^i$, $0\le i\le2h-1$. Set $F=K(\mu_N)$ and $L=F M_{h-1}^0$.

Require the pole splitting in [the full weighted test](R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count.md): each prime of $K$ above $S$ must split completely in $M_{h-1}^0$. If this fails there are no actual sources of this depth and pole data. If it holds, the number of normalized anticyclotomic fields of degree $mN$ unramified off $pS$, with local inertia order $p^{t_q}$ at each $q$ and passing the entire leading-divisor test (1) there, is exactly
$$
                         \prod_{q\in S}\varphi(p^{t_q}).                \tag{1}
$$
Here $\varphi(1)=1$. In fact every field with these inertia prescriptions passes the test. With no poles the full two-ratio unit presentation and mixed tower conclusions already hold for these abstract fields, without assuming an elliptic curve. Formula (1) counts fields, not elliptic realizations.

## 1. The ray characters

By the ray class exact sequence the $p$-primary part of a ray class group of $K$ is provided exactly by the $p$-primary local unit quotients: $p\nmid h_K$ and the global units have order prime to $p$. Taking the minus part for conjugation preserves this assertion since $p$ is odd. At $p$ this gives the independent norm-one principal unit direction, hence the fields $M_i^0$ exist and are unique. A modulus $p^{2h}$ suffices. At a split $q$ the two residue groups are interchanged, so the minus part is cyclic of order the $p$-part of $q-1$. At an inert $q$ it is cyclic of order the $p$-part of $q+1$. In both cases this order is divisible by $p^h$. Higher unit groups there give no $p$-part. Thus order $p^{t_q}$ can be prescribed in exactly $\varphi(p^{t_q})$ ways at each pole. The normalized characters generate distinct fields by surjectivity on inertia at $p$.

All these characters agree modulo $m$ since $t_q\le h$, so the intermediate field is the same. It is totally ramified over $K$ at $p$ in the product with $F$, by the two independent local directions. It is unramified elsewhere over $K$.

## 2. Vanishing of the class obstruction

With $D=\mu_{p-1}$ and its tame character $\omega$ as in the full weighted test,
$$
                    (\operatorname{Cl}(L)\otimes\mathbf Z_p)^\omega=0.       \tag{2}
$$
We first prove this for $F_1=K(\mu_p)$. The plus part under the $K$-involution is zero by the rational radical argument of [the integral reflection theorem, §2](R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module.md), which at $F_1$ needs no elliptic assumption. For the minus part the $\omega\epsilon_K$ virtual radicals have dimension one plus the corresponding class rank, by the divisor sequence and the unit theorem as in [the first reflection calculation](R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line.md). Their local space has dimension one, and the kernel of localization gives everywhere-unramified radicals. These have dimension at most the $\epsilon_K$ class rank of $F_1$, which equals the $p$-rank of $\operatorname{Cl}(K)$ by prime-to-$p$ descent. This is zero. Thus the minus class rank too is zero.

Pass up any cyclic degree-$p$ step in $L/F_1$. If the class component were nonzero upstairs, it would admit a one-dimensional quotient of character $\omega$ with the step group acting trivially (take coinvariants modulo $p$). The corresponding unramified cyclic degree-$p$ extension upstairs is Galois over the lower field and stable under $D$. Over the lower field the group has order $p^2$ and is abelian. Inertia at the sole ramified prime maps isomorphically to the step group since the top extension is unramified. This inertia subgroup is stable under $D$ since the prime below is unique and the extension abelian. Quotienting by it leaves an unramified degree-$p$ extension of the lower field on which $D$ acts by $\omega$, contradicting the previous vanishing. Induction proves (2).

## 3. Every leading vector required by ramification can be lifted

Let $\eta$ be any of the characters of §1. Over $L$ choose the tame-projected $N$-Kummer class of $\eta|_{G_L}/m$, with representative $x$ in the completed multiplicative group. At each $q$ the valuation modulo $N$ has exact additive order $p^{t_q}$, since this is the order of inertia in the cyclic Kummer extension and $L/K$ is unramified there. To see the Kummer assertion, after passing to the strict unramified local field every unit is an $N$th power. At primes away from $pS$ the valuation is zero modulo $N$, and the $p$-prime is killed by the tame projector.

The Kummer pairing gives the character $\chi_{\rm cyc,N}\epsilon_K$ on the radical. Thus, using the notation $C_q$ of the full weighted test, the divisor of $x$ agrees modulo $N$ with
$$
                        \sum_{q\in S} p^{u_q} z_q C_q
$$
for some $z_q\in\mathbf Z_p^\times$. Indeed the coefficient of $C_q$ at the chosen prime is a unit and its translations have precisely the required inverse character. For $u_q\ge h$ one may take any unit $z_q$. The divisor difference divided by $N$ is principal in the projected completed sequence by (2). Adjusting by an $N$th power gives equality of the divisors in that sequence, stronger than the required congruence modulo $N D_u$. This verifies (1).

When $S$ is empty the same argument gives an ordinary unit realizing the divided character on $L$. Consequently the norm, two ratios, presentation and localization in [the full doubled field argument](R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source.md), [the unit presentation](R2119-two-explicit-ratios-present-the-whole-middle-unit-module.md) and [the localization theorem](R2119-the-global-to-local-unit-quotient-is-free-on-the-entire-mixed-tower.md) apply to these abstract fields. The middle-depth input follows here by taking the norm of this very unit to $F$ and applying the integral multiplicity calculation. Thus for $p\nmid h_K$ one must use additional information tying the radical to the actual elliptic curve, or other constraints such as its Frobenius traces.
