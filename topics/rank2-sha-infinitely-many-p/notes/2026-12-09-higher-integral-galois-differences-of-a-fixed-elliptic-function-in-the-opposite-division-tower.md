# Higher integral Galois differences of a fixed elliptic function in the opposite division tower

Let $E/\mathbf Q$ be $y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $M=90$, and use the invariant differential $dx/(2y)$. In the purely imaginary period marking write $B_b=b\Omega/M$ on $E$. The function throughout is the original rational function
$$
 G(P)=\frac16\sum_{b\in(\mathcal O_K/M)^\times}\chi(b) Z(P+B_b),
 \qquad Z(z)=\zeta(z)-\bar z/A_\Lambda ,
 \qquad G(O)=0.
$$
The full character $\chi$, additive Fourier sign and choice of period are those of [the old Fourier transposition](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md), (3). In particular the additive transform reproduces this same $G$ with a fixed sign. Use a fixed number field $F$ containing the old marks and coefficients, for example the full old CM division field over $K$ enlarged at a fixed old level if necessary. We take an old division field, Galois over $\mathbf Q$. Let $S$ be a fixed finite set of its finite places containing the bad reductions, the divisors of $M$ and any denominators of the fixed model and old residues.

Take a sufficiently large good split prime $p=\pi\rho$ with $\rho=\bar\pi$, $\pi,\rho\equiv1\bmod M^2\mathcal O_K$, splitting completely in $F/K$ at both markings. Additional fixed old ray conditions thus give a positive-density set. We exclude the primes below $S$. In particular the scalar $\rho$ is a unit at the place marked by $\pi$ and a uniformizer at the other place. The unit $\pi$ at $\rho$ has $\pi-1$ a unit there. Indeed otherwise $a_p$ is $1\bmod p$ and for sufficiently large $p$ Hasse's bound gives $a_p=1$. This is incompatible with the nonzero rational three-division point $(0,15)$ in a group of order $p$.

Choose a primitive compatible sequence $Q_n\in E[\rho^n]$ with $[\rho]Q_{n+1}=Q_n$. For definiteness use the generator dual under the original split pairing to the connected multiplicative coordinate at $\pi$, including the inverse of $M$ on the opposite group. Compatibility follows from
$$
 e^{\pi^n}([p]P,[\rho]Q)=e^{\pi^{n+1}}(P,Q)^p.
$$
Changing the compatible generator reindexes the unit group everywhere. In this marking $E[\rho^\infty]$ is étale at $\pi$ and connected at $\rho$. Over $F$ the Galois image on $E[\rho^n]$ is $(\mathbf Z/p^n)^\times$. Already inertia at a chosen place over $\rho$ has this image by good ordinary CM and the height-one formal character, or by local CM reciprocity for this unramified old field. Write $\mathcal U=\mu_{p-1}\subset\mathbf Z_p^\times$ and set
$$
 L_n=F(E[\rho^n])^{\mathcal U},\quad
 l=p^{\,n-1},\quad
 \Gamma_n=\operatorname{Gal}(L_n/F)=\langle \sigma\rangle,\quad
 \gamma=1+p,\quad \Delta=\sigma-1 .
$$
Here $\sigma$ is induced by $Q_n\mapsto[\gamma]Q_n$. Define the element of this particular cyclic field
$$
                  A_n=\sum_{u\in\mathcal U}G([u]Q_n).
 \tag{1}
$$
We use $\mathcal O_{L_n,S}$ for the ring of integers with the places over $S$ inverted.

Let $\Theta_\pi(X)$ be the original unit measure of $G$ on the trivial tame character, pushed to the principal units and written using $X=[\gamma]$. The origin of its augmentation expansion is $X=1$. Use the entire tame sum in the finite coefficients; an alternative probability normalization multiplies all of $\Theta_\pi$ by a unit. Write
$$
                  h_p=\operatorname{ord}_{X=1}\Theta_\pi(X).
$$
This is the characteristic-zero order before the first-power translation that changes $G$ to $DG$. The original rank-two input gives $h_p\ge2$. Infinitude of the usual $p$-primary group implies $h_p\ge4$, as in [the native fourth-order criterion](2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md). Conjugation preserves this order at the other marking. Indeed the residues of $G$ transform by a common sign under complex conjugation: $B_b$ goes to $B_{-\bar b}$ and $\overline{\chi(b)}=\chi(\bar b)$. The constant is fixed by $G(O)=0$. An old Galois scalar acting by $b\mapsto a b$ likewise changes all residues by a common old unit. A change of generator in the multiplicative chart acts on the trivial tame group ring by translation by a group element, a unit. These checks give the same order at all the places used below.

For every fixed integer $k\ge1$ we prove the equivalence
$$
 h_p\ge k\quad\Longleftrightarrow\quad
       A_n\in\Delta^k\mathcal O_{L_n,S}\quad\hbox{for every }n .
 \tag{2}
$$
There is a stronger statement about the choice of the primitive. Write $B_{k,n}$ for the unique element of $L_n$ of total trace zero satisfying $\Delta^k B_{k,n}=A_n$. Then
$$
 \operatorname{Tr}_{L_{n+1}/L_n} B_{k,n+1}=\rho B_{k,n},\qquad
 h_p\ge k+1\ \Longrightarrow\ B_{k,n}\in\mathcal O_{L_n,S}
                       \quad\hbox{for every }n.                    \tag{3}
$$
When $h_p=k$, the canonical primitive is still integral at the connected place $\rho$, but its denominator at the étale place $\pi$ has an exact slope. With $m_k=[(X-1)^k]\Theta_\pi(X)$ we have at each chosen marked embedding, for $n-1>v_\pi(m_k)$,
$$
                       v_\pi(B_{k,n})=v_\pi(m_k)-(n-1).
 \tag{4}
$$
In particular the primes with $h_p\ge4$ give three canonical integral coherent primitives of the original $A_n$, as well as the fourth integral preimage of (2). At the first nonvanishing order, the difference between an arbitrary integral preimage and the trace-zero one matters.

## The original numbers and the rational inverse

At good places outside $S$ the poles of $G$ are the nonzero old primitive marks. At every evaluation in (1), its reduction cannot coincide with one of these marks: a point killed by $p^n$ cannot become a nonzero point of order dividing $M$ there. The old marks remain disjoint. Thus $A_n\in\mathcal O_{L_n,S}$. For fixed $p$, the absolute logarithmic heights $h(A_n)$ are bounded independently of $n$. In fact the fixed rational map $G:E\to\mathbf P^1$ has bounded height on torsion; this follows from the bounded difference between a symmetric ample height and its canonical height and the height upper bound for a fixed rational map on a projective curve. Apply the height inequality for a sum of $p-1$ algebraic numbers. The assertion allows a bound depending on $p$.

The full old distribution is
$$
               \sum_{T\in E[\rho]}G(P+T)=\rho G([\rho]P).
 \tag{5}
$$
For $Z$ itself the poles and the antiholomorphic linear term agree on both sides, and oddness fixes the constant. Summing with the original weights gives (5), since $\rho$ fixes the old labels. Consecutive unit lifts of $[a]Q_n$ in (1) exhaust its $\rho$-fiber. Consequently $\operatorname{Tr}_{L_{n+1}/L_n}A_{n+1}=\rho A_n$. The total trace of $A_n$ is $(\rho^n-\rho^{n-1})G(O)=0$, by subtracting the nonprimitive subgroup from the full division sum. In characteristic zero the cyclic difference $\Delta$ is invertible on the trace-zero part of $L_n$. This constructs $B_{k,n}$ without choosing any embedding or additive constant. Taking relative traces and using uniqueness proves the first identity of (3).

At a place outside $S$ of residue characteristic different from $p$, the group order $l$ is a unit. The augmentation-zero projector and the inverse of $\Delta$ on its image preserve the integral lattice: one can use $l^{-1}\sum_{t=0}^{l-1} t\,\sigma^t$, whose product with $\Delta$ is $1-l^{-1}\sum\sigma^t$. Thus $B_{k,n}$ is integral at all these places, unconditionally.

## The étale marked place and its exact denominator

Let $W$ be a complete unramified coefficient ring at $\pi$ containing the Igusa frame; it is harmless to take the completed maximal unramified integers. At this place the cyclic field $L_n$ is unramified, possibly split locally. After extending the semilocal integers to $W$, the $l$ conjugate coordinates form $W^l$. The finite additive Fourier comparison with the canonical dual marking says exactly
$$
          \Theta_\pi(X)\bmod(X^l-1)
              = c\rho^{-n}\sum_{t=0}^{l-1}\sigma^t A_n\,X^t ,
                     \qquad c=\pm1.                                \tag{6}
$$
Indeed the coefficient of an individual nonzero additive residue $a\bmod p^n$ before the tame sum is $c\chi(\pi^n)^{-1}\rho^{-n}G([a]Q_n)$. The fixed ray makes $\chi(\pi^n)=1$. Grouping precisely $a=u\gamma^t$ gives (6); this also explains the omission of nonunits. The pushforward relation across levels follows from (5).

In the vector polynomial $\sum_t\sigma^t b\,X^t$, applying $\Delta$ to $b$ multiplies the polynomial by $X^{-1}-1$. If $h_p\ge k$, the bounded integral series
$$
               U_k(X)=\Theta_\pi(X)/(X^{-1}-1)^k
$$
therefore supplies an integral preimage in $W^l$ after multiplying the finite coefficients by $c^{-1}\rho^n$. If an equality in the finite semilocal module with right side in its base field has an integral solution over $W$, it has one locally before extension: the obstruction is its class in the cokernel of the integral linear map, and $W$ is faithfully flat over the old unramified valuation ring. This proves the required local integral image for (2).

Subtracting the common mean gives the actual rational inverse, by the same trace-zero uniqueness as above. More explicitly, let $u_{t,n}$ be the finite coefficients of $U_k$; they are all integral. In the chosen embeddings
$$
             \sigma^t B_{k,n}
                =c^{-1}\rho^n\left(u_{t,n}-U_k(1)/l\right).
 \tag{7}
$$
If $h_p\ge k+1$ the mean is zero. If $h_p=k$ it equals $(-1)^k m_k/l$. This proves (4) since $\rho$ is a unit at $\pi$ and a negative valuation cannot cancel an integral coefficient.

Conversely, an integral preimage as in (2) gives divisibility of (6) by $(X-1)^k$ in every finite integral cyclic group ring. Put $Y=X-1$. Modulo $Y^k$, the coefficients of $(1+Y)^l-1$ are in $p^{n-1-C_k}W$ for a constant $C_k$ independent of $n$, by $\binom li=(l/i)\binom{l-1}{i-1}$. Thus all coefficients of degrees below $k$ of the fixed $\Theta_\pi(1+Y)$ must vanish in characteristic zero. Even an unbounded subsequence of depths suffices in this direction.

## The connected marking and descent of the analytic primitive

Work now at $\rho$. We give the argument for any fixed $k$ with $h_p\ge k$. On the connected formal group write
$$
   H(P)=\sum_{u\in\mathcal U}G([u]P),\qquad
   H_U(P)=H(P)-\pi^{-1}H([\rho]P).
 \tag{8}
$$
In a height-one Igusa coordinate these are bounded integral power series over the complete unramified integers. The formula for $H_U$ is the restriction of the Amice measure to units. Indeed projecting to the nonunits is the average over the connected $p$-division translations, which gives $\rho/p=\pi^{-1}$ by (5). The formula extends from the individual rational $G$ to the tame sum since the automorphisms $[u]$ commute with this average. The average over the finite Teichmüller group here uses its full $p-1$ elements. In particular it agrees with (1) on the chosen connected division points.

Let $\delta_\gamma F(P)=F([\gamma]P)-F(P)$ on integral formal germs. On the unit measure this is the cyclic Iwasawa difference. The tame-invariant unit measures form a free module of rank one over the measures on the principal units, because multiplication decomposes $\mathbf Z_p^\times$ into the product of its tame and principal groups. Thus $h_p\ge k$ at this marking gives bounded tame-invariant unit-supported Amice germs $J_i$, $0\le i\le k$, with $J_0=H_U$ and $\delta_\gamma J_i=J_{i-1}$. These are identities of integral germs. Their mass $J_i(O)$ is zero for $i<h_p$, and it can be nonzero for $i=h_p$.

The nonunit part must be restored before evaluation on (1). For any such $J$ define
$$
 \mathcal E(J)(P)=\frac{J(O)}{1-\pi^{-1}}+
       \sum_{a\ge0}\pi^{-a}\big(J([\rho]^aP)-J(O)\big).
 \tag{9}
$$
This converges integrally in the formal $(p,T)$-adic topology, where $T$ is any integral parameter. The power series $[\rho](T)$ has constant zero and linear coefficient divisible by $p$. Iteration therefore takes the ideal $(T)$ into successively higher powers of $(p,T)$. The constants in (9) are integral by the unit condition on $\pi-1$. The resulting bounded germ solves
$$
       (1-\pi^{-1}[\rho]^*)\mathcal E(J)=J .
$$
The solution is unique among integral formal germs by first comparing the constant and then iterating on zero-constant series. The construction commutes with $[\gamma]^*$ and with all tame rotations.

Put $K_i=\mathcal E(J_i)$. Then $K_0=H$, $\delta_\gamma K_i=K_{i-1}$ and $K_i(O)=J_i(O)/(1-\pi^{-1})$. There is a complete trace formula, including when the last constant is nonzero:
$$
              \sum_{D\in E[\rho]}K_i(P+D)=\rho K_i([\rho]P).
 \tag{10}
$$
Indeed the trace of the unit-supported $J_i$ is zero in an additive multiplicative coordinate, since the $p$ translates give the sum of a nontrivial $p$th-root character on every unit. The $[\rho]^*K_i$ term on the right of the defining equation for $K_i$ has $p$ identical translates. This proves (10) inside the open formal group, where all the substitutions converge.

The value $K_k(Q_n)$ belongs to the integers of the connected division field composed with the complete unramified coefficient field. The local Galois generator $\sigma$ acts on this compositum as $\gamma$ on the connected torsion and trivially on the unramified coefficients. All $K_i$ are tame invariant. Hence
$$
             \Delta^k K_k(Q_n)=A_n
$$
in the unramified scalar extension of the wild field. The following computation identifies the trace-zero element in the *actual finite field*. The sum of all the wild conjugates of $K_k(Q_n)$ is $(p-1)^{-1}$ times the sum over all the units. Subtracting the nonprimitive subgroup in (10) gives
$$
 \frac1l\sum_{t=0}^{l-1}K_k([\gamma]^tQ_n)
     =\frac{\rho-1}{p-1}\,\pi^{\,1-n} K_k(O).                       \tag{11}
$$
This lies in the unramified integer ring because $\pi$ is the unit at this marking. Subtract (11) from $K_k(Q_n)$. The result is integral and has the prescribed difference and total trace zero. After base change the trace-zero solution is still unique in characteristic zero, as $\sigma$ has order $l$ and the averaging projector still exists. The result is consequently exactly the image of the algebraic number $B_{k,n}$. The wild local extension is totally ramified and its base change to the complete unramified integers is integral (a uniformizer still has its Eisenstein equation). Equivalently any element of the original local field with an integral image has nonnegative valuation. This proves that $B_{k,n}$ itself is integral at $\rho$. The individual formal coefficients of $J_i$ and $K_i$ were never required to be algebraic numbers.

When $i<h_p$, (11) vanishes and $B_{i,n}=K_i(Q_n)$ at the connected marking. This yields explicit formulas for the finite ordinary moments, including their boundary. Let $s_j(a)=\mathbf1_{a\ {\rm unit}}\binom{t_n(a)}j$, using the actual representatives $0\le t_n(a)<l$ of the principal exponent. Set
$$
 W_{j,n}=\frac1l\sum_{a\bmod p^n}s_j(a)G([a]Q_n).
$$
When $h_p\ge4$, summation by parts on the circle gives the exact evaluations
$$
 \begin{aligned}
 W_{1,n}&=B_{1,n},\\
 W_{2,n}&=(l-3)B_{1,n}/2-B_{2,n},\\
 W_{3,n}&=(l^2-6l+11)B_{1,n}/6+(5-l)B_{2,n}/2+B_{3,n}.
 \end{aligned}                                                       \tag{12}
$$
For detail, writing $\mathscr M_j(F)=l^{-1}\sum_{t=0}^{l-1}\binom tj F([\gamma]^tQ_n)$, the boundary on moving one difference off $F$ is
$$
 \mathscr M_j(\delta_\gamma F)=
    \frac{\binom{l-1}j-\binom{-1}j}{l}F(Q_n)
      -\sum_{i=0}^{j-1}(-1)^{j-1-i}\mathscr M_i(F).
$$
Apply this successively to $K_i$, using $\mathscr M_0(K_i)=0$ for $1\le i\le3$. This proves (12). It is precisely the evaluation at $O$ of the original moment sums in [the fixed integral trace space](2026-12-09-the-integral-trace-of-the-original-ordinary-moments-in-a-fixed-space-of-old-elliptic-functions.md), after dividing their unnormalized values by $l$. The comparisons at both markings now show that these three actual algebraic numbers are $S$-integers. The entire trace functions in that earlier comparison have additional old residues and a boundary which can fail integrality. Equation (12) concerns the original evaluation functional.

Finally the local image conditions combine globally. The cokernel of $\Delta^k$ on $\mathcal O_{L_n,S}$ is a finite-type module over $\mathcal O_{F,S}$. A given element represents zero if its image does so after localization at all maximal ideals. Indeed any nonzero class has a proper annihilator contained in a maximal ideal; completion at each such prime is faithfully flat over the corresponding local ring. We proved local integral solvability at $\pi$, at $\rho$, and away from $Sp$, also for each conjugate old marking. This proves the forward direction of (2). Equation (7) and the connected integrality of the canonical inverse complete (3) and (4). The same computations show that, if $h_p\ge k$, integrality of $B_{k,n}$ at all depths is equivalent to $h_p\ge k+1$.

The original numbers (1) are nonzero at all sufficiently deep levels for fixed $p$. The primitive inverse calculation proves that the reduced first physical multiplier on the compatible inverse tame branch is nonzero. Multiplication by the unit variable on unit measures and its inverse are integral and transport this statement to the reduced trivial-tame $G$ branch. Its additive Amice transform $H_U$ therefore has nonzero reduction. Equation (8) then forces the reduction of $H$ to be nonzero. If its first nonzero residual coefficient has index $v$, a primitive connected parameter of exact order $p^n$ has valuation $1/\varphi(p^n)$. For large $n$ the term of index $v$ strictly dominates the earlier terms with coefficients divisible by $p$ and the higher integral ones. This proves the assertion with $v_\rho(A_n)=v/\varphi(p^n)$, in a strict or unit-linear-term ordinary parameter.

The new global divisibility condition involves the true traces of a single rational function on the fixed rank-two curve, together with the exact unnormalized transition $\rho$ in (3). Bounded torsion height and nonvanishing of these inputs alone do not bound the number of times the difference is integrally invertible. To conclude finiteness of the usual primary group at infinitely many study primes still requires a failure of the fourth difference condition, or of its implied lower canonical integrality, on infinitely many of the prime towers.
