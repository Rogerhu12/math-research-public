# Simultaneous study primes in the quadratic ring class trace of the original Robert system

Let $K=\mathbf Q(\sqrt{-3})$, let $E_C$ and $E_R$ be the curves $y^2=x^3+225$ and $y^2=x^3+5625$, and retain the integral Robert system for $T_pE_C$ with smoothing $(11)$. For an inert prime $q$, write $H_q$ for the ring class field of conductor $q$ and $J_q$ for the fixed field of its unique ring class involution. Thus $[J_q:K]=(q+1)/6$. There are constants $p_0,C>0$, depending only on this fixed input, with the following property. For each sufficiently large inert rational prime $q$ and **every** inert study prime $p>p_0$ satisfying
$$
                  C p^3\log p<\log q,                                            \tag{1}
$$
the bottom Robert class over $J_q$ is nonzero modulo $p$. At every anticyclotomic $p$-layer $D_n$, $[D_n:K]=p^n$, the two coordinates of the original first operator on this transfer at $J_qD_n$ generate degree $p^{2n}$ over $K^{\rm ab}$.

There are also simultaneous admissible primes. Given sufficiently large $Y$ and an integer $a\ge1$, there exists one prime $q\equiv-1\bmod 360$ for which these conclusions hold for all inert $p_0<p\le Y$ and all $n$, with
$$
          p^a\mid q+1 \quad (p_0<p\le Y,\ p\ \text{inert}),\qquad
          \log q\ll Y^3\log Y+aY.                                                \tag{2}
$$
In particular one may take $a=\lfloor Y^2\log Y\rfloor$ while retaining $Y\gg(\log q/\log\log q)^{1/3}$. The constants and the finite exceptional set are independent of $Y,a,n$.

## The marking needed at the bottom

Use the [rank-zero return](2026-12-10-the-ring-class-norm-of-the-robert-class-from-a-full-level-rank-zero-return.md) and its [involution trace](2026-12-10-the-quadratic-ring-class-trace-of-the-original-robert-value-at-the-rank-zero-return.md). In detecting the bottom residual class one may replace the evaluation at $90p^2$ by the evaluation at $90p$. In fact the residual coefficient $\eta_W(r)=\epsilon_W(r_{\rm old})\bar r_p^{-1}$ factors through $(\mathcal O_K/90p)^\times$. Above a fixed such $r$ the $p^2$ lifts at level $90p^2$ give precisely the translates by all points of $E[p]$. The Robert distribution for $[p]$ makes their product the original value at the $[p]$-image. It gives the same bottom vector with this choice of lower-level generator. Equivalently a constant in the divisor-normalized distribution cancels after the full $\eta_W$-weighted sum. This reasoning also applies to the transported full marking on a quotient by a cyclic $q$-subgroup. The reindexing at the old level, if a different compatible generator is used, is multiplication by a unit and changes the vector by its nonzero residual character value. The calculation of the involution uses level $270p$ to permit right division by $\sqrt{-3}$ at the prime over $3$. The subsequent group ring proof at every $D_n$ uses compatibility with this one bottom class.

## A small field for the residue prime

Put $\mathbb F=\mathcal O_K/p$ and $V=E_R[p]$. Let $k$ be the compositum of a fixed Galois extension of $\mathbf Q$ with $K(E_R[p])$. The fixed extension may be taken abelian over $K$ and may contain both old $270$-division fields, a CM isomorphism $E_C\simeq E_R$, and the roots of unity at the fixed bad places. Thus $k$ contains the needed level $270p$ points and their Weil pairings. It is abelian over $K$, Galois over $\mathbf Q$, and $[k:\mathbf Q]\ll p^2$ by the CM character on the rank-one $\mathbb F$-space $V$.

For all $p>p_0$ the rank-zero return gives
$$
      \dim_{\mathbb F} H^1(G_{K,S},V)=1,\qquad
                         0\ne z_{R,0}\bmod p\in H^1(G_{K,S},V),
$$
where $S$ consists of the primes above $2,3,5,p$ and the infinite places. Its proof uses the vanishing of the residual usual Selmer group of the reference, local invariants, the Euler characteristic and the integral rank-one specialization of the elliptic-unit main conjecture. Restriction to $k$ is injective by the nontrivial tame scalar and Sah's lemma. Its restriction $b$ is a homomorphism onto $V$, by irreducibility of the tame inertia action over $\mathbf F_p$. Let $M$ be the fixed field of its kernel inside $\overline{\mathbf Q}$. Complex conjugation $c$ acts semilinearly on the displayed one-dimensional cohomology space because $E_R$ is defined over $\mathbf Q$. Hence $c$ carries the class to a nonzero scalar multiple of itself. On the restriction to $k$ there are no coboundaries since $V$ is trivial there. Consequently its kernel is $c$-stable; it is also $G_K$-stable by the cocycle identity. We have
$$
        M/\mathbf Q\ \text{Galois},\qquad
        W=\operatorname{Gal}(M/k)\simeq V,\qquad [M:\mathbf Q]\ll p^4.           \tag{3}
$$
The ramification set is contained in a fixed set of rational primes together with $p$. This follows for $k$ from its construction and for $M/k$ by restriction of the global class in $H^1(G_{K,S},V)$.

The conjugation action of $c$ on $W$ is a semilinear involution for the nontrivial automorphism of $\mathbb F/\mathbf F_p$. Indeed conjugating an element of the CM residual tame group with eigenvalue $a$ gives eigenvalue $\bar a$. The action on $W$ transported by $b$ therefore intertwines $a$ and $\bar a$, and $a$ ranges over $\mathbb F^\times$. There exists $v\in W$ with $v+cvc^{-1}\ne0$ since this involution cannot be $-1$ on all of $W$. Then $\sigma=vc$ has order exactly $2p$ and $\sigma^2$ evaluates nontrivially under $b$.

Apply Thorner–Zaman to the conjugacy class of $\sigma$ using the cyclic subgroup $\langle\sigma\rangle$. Its fixed field has degree $d\ll p^3$, the relative degree is $2p$, and $\operatorname{rad}(D_M)\ll p$ with a bounded number of prime factors. In Theorem 12.1 the quantity $[M:M^{\langle\sigma\rangle}]^{3/2}d^{\omega(D_M)}\operatorname{rad}(D_M)^{5/2}$ is thus polynomial in $p$. The bound in that theorem gives an unramified rational prime $l$ of the prescribed class with
$$
                             \log l\ll p^3\log p .                                \tag{4}
$$
Fixed bad primes may be included in the ramification of the fixed field in $k$ by adjoining their cyclotomic fields (including fourth roots of unity at $2$). This preserves (3) and its other properties. With the place chosen to have Frobenius $\sigma$, restriction to $k$ is precisely $c$, and $b(\sigma^2)\ne0$. Thus $l$ is the residue prime detecting the marked rank-zero value over $\mathbf F_{l^2}$ required in the two preceding results. [Thorner and Zaman, Theorems 1.1 and 12.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf)

## Simultaneous return and admissibility

At full level $270p$ the number $d_l$ of supersingular vertices in a given Weil-pairing fiber satisfies $d_l\ll l(270p)^3$. Indeed there are $O(l)$ supersingular geometric classes and at most $|\operatorname{SL}_2(\mathbf Z/(270p))|\le (270p)^3$ full symplectic markings per class. The full-level adjacency bound of Codogni–Lido makes the number of edges to the specified rank-zero target at least $(q+1)/d_l-2\sqrt q$. In particular $q>4d_l^2$ suffices. Equations (1) and (4), after increasing $C$, ensure this inequality and $q>l$. [Codogni and Lido, Theorem 1.6 and Proposition 2.2.2](https://arxiv.org/pdf/2308.13913)

The old congruence and its conjugate by $\sqrt{-3}$ in the involution calculation are at the same fixed levels $90,270$. They give respectively the detected nonzero rank-zero value and a zero complete $\mu_6$-orbit sum. All full rational residues have already been multiplied on the quotient isogeny. The further trace to $J_q$ therefore survives modulo $p$. The all-level first-operator and Kummer-image calculation in the involution trace applies unchanged.

For (2), put $M_0=360\prod_{p_0<p\le Y,\ p\ {\rm inert}}p^a$. The elementary Chebyshev bound gives $\log M_0\ll aY+1$. Multiply $M_0$ by a power of $2$, taking the smallest nonnegative exponent for which the resulting $M_1$ exceeds $2\exp(CY^3\log Y)$. Thus $\log M_1\ll Y^3\log Y+aY$. The cyclotomic case of Thorner–Zaman Theorem 1.1 gives a rational prime $q\equiv-1\bmod M_1$ with $q\ll M_1^{521}$. Since $q\ge M_1-1$, (1) holds simultaneously for the indicated $p$. This proves (2). For $a=\lfloor Y^2\log Y\rfloor$ the upper and lower bounds give $\log q\asymp Y^3\log Y$.

The transfer left from $J_q$ to the original fixed base has group of order $(q+1)/6$. Equations (1) and (2) strengthen the quantifier over the study primes after the quadratic trace. At an admissible $q$ passage to the fixed base still requires its prime-to-$p$ toric trace and the appropriate first Kolyvagin operator on the $p$-part.
