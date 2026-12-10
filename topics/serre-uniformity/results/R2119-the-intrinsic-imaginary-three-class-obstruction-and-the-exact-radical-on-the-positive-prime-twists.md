# The intrinsic imaginary three-class obstruction and the exact radical on the positive prime twists

**Proved.** Suppose $E/\mathbf Q$ is an actual non-CM nonsplit-normalizer point with rotation field $M=\mathbf Q(\sqrt{-3})$ and sufficiently large $p\equiv5\bmod12$. Use $J=j(E)$, $H=h(J)$, $X=\log^+|J|_\infty$, and the oriented $b$ and $z$ of [the rational regulator theorem](R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation.md). One may take $z=J$, and also $z=U,V$ if the two-division sign field is $M$. Set
$$
 m=(p+1)/3,\quad x=[zb],\qquad y=[4^m p b^{-m}],\qquad j\in\{0,1,-1\}.
$$
For each $j$ let $u$ be the positive cube-free integer in $xy^j$, put $S=\operatorname{rad}(6u)$ and
$$
 C:\ Y^2=X_0^3+k,\qquad C':\ Y^2=X_0^3-27k,\qquad k=p^3u^2 .
$$
These are the actual targets $A_u^{(p)}$ and their standard quotients by the isogeny $\phi$. The regulator theorem gives each $C$ positive rational rank.

Assume for the index under consideration
$$
 v_2 u=2,\qquad
 q\ge5,\quad q\ne p,\quad q\mid u
       \quad\Longrightarrow\quad q\equiv1\bmod3,\quad (q/p)=-1.              \tag{1}
$$
Thus every true pole prime cancels in $u$, as its residue is $\pm1\bmod p$ and $p\equiv1\bmod4$. The quadratic fields now are $F=\mathbf Q(\sqrt p)$ and $F'=\mathbf Q(\sqrt{-3p})$. Let $r,r'$ be their ordinary three-class ranks. Set $\eta=1$ if $v_3(u)=2$ or if $v_3(u)=0$ and $u\equiv\pm2\bmod9$, and zero otherwise.

* The two isogeny Selmer dimensions are $(r,r+1)$ if $\eta=0$ and $(r',r')$ if $\eta=1$. The sign is $(-1)^{\eta-1}$. On all unramified lines of both sides §2 gives the exact radical test including $3\mid u$. In particular $\eta=1$ forces $r'>0$.
* If $r'=0$ then $C$ has analytic and rational rank one. Both three-primary Tate–Shafarevich groups vanish. There are absolute $A,c,\delta>0$ such that
$$
 p>S^A\quad\Longrightarrow\quad
 \operatorname{Reg} C\ll_\epsilon S^A p^{7/8+\epsilon},\qquad
 X\ll_\epsilon S^A p^{15/8+\epsilon}\log(2p(1+H)).
$$
At integral $J$ one has $S\ge c p^\delta$. This controls external support at the indices with $v_p(x)+j(1-m v_p(b))=0\bmod3$, where the coefficient prime itself cancels. In particular there is exactly one such index when $v_p(y)\ne0\bmod3$.
* Even $r=0,\eta=0$ suffices for rational rank one and vanishing three-primary groups. This weaker hypothesis does not by the same argument give analytic rank one.

## 1. The two isogenies

The characters of the kernels are $\chi_p,\chi_{-3p}$. At two the model before the quadratic twist has good reduction, since for $u=4w$ with $w$ odd the model $Y^2+Y=X_0^3+(w^2-1)/4$ has odd discriminant. The twist is unramified there. Outside three all bad primes are additive, with both characters nontrivial locally by (1) and quadratic reciprocity, or both ramified at $p$. Their local cohomology in degree one is zero by duality and Euler characteristic. Good primes outside three have unramified Kummer condition. At three the two characters are nontrivial, have no invariants and are dual. Each local first cohomology has dimension one. The local Kummer images are exact annihilators. [Bhargava–Elkies–Shnidman (2020), Proposition 28, (17)](https://arxiv.org/pdf/1610.05759#page=13) gives the local ratio $3^\eta$. Indeed $v_3(k)=0,2,4$ and its normalized unit is $-1\bmod3$. At valuation zero use $k\equiv-u^2\bmod9$. The first Kummer dimension is therefore $\eta$.

As in [the width-six dimension proof, §§2–3](R2119-the-original-two-division-cubic-in-the-three-isogeny-descent-of-the-width-six-mordell-curves.md), each Selmer group contains the ordinary class characters of its field. These vanish locally at three by nonsplitting. The side with zero condition there is exactly its ordinary character space. The real ratio is $1/3$, so Cassels gives the difference $\eta-1$ and the claimed dimensions. The sign follows by the three-isogeny parity formula. Neither group of rational points has three-torsion. The sum of isogeny dimensions bounds the full three-Selmer dimension on each curve, giving the algebraic conclusions by positivity of the rank.

## 2. An exact test without a class-number hypothesis

For each line $l$ of ordinary three-class characters of $A=F$ or $F'$ let $L$ be the cubic subfield of its $S_3$ closure as in [the two radical tests](R2119-exact-cassels-tate-radicals-on-the-unramified-cubic-lines-from-one-class-and-its-two-translates.md). Take $h=\eta$ on $F$ and $1-\eta$ on $F'$. For $q=3$ and for every odd prime $q\mid u$ there is a decomposition $L_q=\mathbf Q_q\times A_q$ by (1), nonsplitting and inversion. Let $\lambda_q$ be its linear prime. Denote by $\mu$ the other prime at 3. Use the quotient of the group of fractional ideals prime to $\mu$ by cubes and by principal ideals $(a)$ prime to $\mu$, requiring for $h=1$ that the generator have
$$
                    a_\mu\in\mathbf Q_3^\times A_3^{\times3}.
$$
Write $c_q(l)$ for the class of $\lambda_q$ in this group. In particular $c_3(l)$ is now defined. This is the ordinary class quotient for $h=0$ and a quotient of the ray class group with modulus the $\mu$-part of $9O_L$ for $h=1$. Then
$$
       l\text{ belongs to the first pairing radical on its side}
       \quad\Longleftrightarrow\quad
       \sum_{\substack{q\mid u\\ q\ {\rm odd}}} v_q(u)c_q(l)=0.              \tag{2}
$$
Here the first pairing means the Cassels–Tate pairing on the corresponding isogeny Selmer group.

Indeed the [diagonal covering argument, §§2–3](R2119-a-finite-ordinary-class-obstruction-to-lifting-the-original-two-division-line-through-full-three-descent.md) only uses the nontrivial kernel characters and the standard quotient. Use it with norm $2u$ on both sides. At two the norm exponent is three and the algebra is unramified, so the scalar valuation condition is necessary and sufficient, by the valuation argument and smooth reduction. At the other primes away from three the proof of the two radical tests applies verbatim with the two current fields. At three the norm $2u$ may be nonunit. The local count uses only its cube class, and the soluble scalar-quadratic choice is represented by the coefficient $(2u,1)$. Its ideal has valuation $v_3(2u)$ at the linear factor and zero at $\mu$. For any coefficient of norm $2u$ the pair of valuations agrees with this vector up to scalar valuations and ideal cubes, by $ef=2$ as in the ordinary-class test. Removing the scalar and making the $\mu$ valuation zero by a global cube gives exactly the ideal test (2), allowing arbitrary powers of $\lambda_3$. Conversely a class equality gives a generator of the indicated ideal times a cube, with the quadratic local condition if needed. Rational scaling adjusts the norm to $2u$ and preserves the projective cubic. This proves both directions, including when three divides $u$.

For example suppose $\eta=0$ and $r$ is even. Suppose none of the lines on $F$ passes (2), and that at most $r'-r$ independent unramified radical directions occur on $F'$ (equivalently at most $(3^{r'-r}-1)/2$ lines there pass). Then $C$ has rational rank one. Indeed the first radical is zero and the second has dimension at most
$$
                 (r'-r)+(r+1-r')=1.
$$
Both rational Kummer images lie in their radicals, and rank is positive. The dual radical must therefore have dimension one. In this case the full three-Selmer groups on $C,C'$ both have dimension $r+1$. On $C$ the first isogeny kernel of $\mathrm{Sha}$ has dimension $r$ with nondegenerate pairing. On $C'$ the dual isogeny kernel has dimension $r$ and nondegenerate pairing since the one-dimensional radical is rational. These kernels exhaust $\mathrm{Sha}[3]$ on their respective curves by the rank calculation. They exhaust the three-primary groups as well: an element of order nine would have a nonzero triple pairing trivially with every element killed by three. Thus in this class test the two three-primary groups are exactly $(\mathbf Z/3)^r$, with no hypothesis about finiteness.
 
## 3. The central derivative and support

Suppose $r'=0$. We give the choice of the auxiliary field explicitly at the level of congruences, to distinguish the varying condition from the fixed condition at the actual prime. Use D. Kriz and C. Li, [*Goldfeld's conjecture and congruences between Heegner points* (2019)](https://doi.org/10.1017/fms.2019.9), in the form of [*Heegner points at Eisenstein primes and twists of elliptic curves*, Theorem 1.12 and §4.1](https://arxiv.org/pdf/1609.06687#page=3). The Eisenstein prime is three, the even character is $\psi=\chi_p$, and $\psi^{-1}\omega=\chi_{-3p}$. At three the first is inert and the second ramified. At every other bad prime both have value different from one by §1. There is no multiplicative prime.

Choose a negative fundamental discriminant $d_0$ congruent to $p$ modulo
$$
                  8p^2\prod_{\ell\mid 3u,\ \ell\nmid 2p}\ell
$$
with trivial three-class group. Such discriminants exist by the Nakagawa–Horie theorem and its class-number consequence in [Kriz–Li, Definition 4.1, Theorem 4.2 and Proposition 4.3](https://arxiv.org/pdf/1609.06687#page=18). The common odd divisor of residue and modulus is just $p$, occurring to the first power in the residue and to the second in the modulus, and the residue is one modulo four. Then $d_0/p$ is a negative fundamental discriminant, a square unit at $p$ and congruent to one at every other required odd prime. It is also one modulo eight. Thus every prime of the conductor and three split in the auxiliary field of discriminant $d_0/p$.

The two odd quadratic Bernoulli factors of Theorem 1.12 are those of $\chi_{d_0}$ and $\chi_{-3p}$. Both are three-adic units by the imaginary quadratic class-number formula, the choice of $d_0$ (taken arbitrarily large in absolute value) and the hypothesis $r'=0$. In particular the latter is an intrinsic factor at $p$. The theorem makes the order over the auxiliary field exactly one, so the order over $\mathbf Q$ is at most one by factorization. It is one by the sign since $\eta=0$.

Finally use [the polynomial coprime central witness](R2119-a-polynomial-coprime-central-witness-and-the-fifth-target-without-any-base-rank-hypothesis.md). Its regulator upper bound for $A_x^{(p^*)}$ uses only the base $A_x$, its radical parameter, $p$ coprime to the base, and analytic rank one. Replace $x$ there by $u$. For $p>S^A$ the coprimality is automatic, and $p^*=p$ here. The same bound follows for this $C$ at every index. The regulator theorem at the start of the proof gives the bound on $X$, and for integral $J$ also $\operatorname{Reg} C\gg p/\log(2p)$. Taking $\epsilon=1/32$ in the upper bound gives the asserted absolute positive power of $p$ in the lower bound on $S$. For $p\le S^A$ this already follows by definition.
