# A homogeneous determinant for all actual levels over a moving rotation field

**Proved.** Let $E/\mathbf Q$ be non-CM and $K$ an actual rotation field of ordinary class number greater than one. Set $D=|\operatorname{disc}K|$, $H=\log(2D)$. For any nonempty finite set $S$ of actual exceptional primes $p>37$ of $E$ with this field, take attained normalizer depths $h_p$ and write
$$
 k_p=\max(h_p,\min(2h_p,v_p(d_E))),\quad P=\prod_{p\in S}p^{k_p},
$$
where $d_E$ is the gcd of the pole orders of $j(E)$, zero for integral $j$, and $v_p(0)=\infty$. Use the intrinsic finite inertia exponent $e=e(E,K)$ of the [common sign theorem](R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field.md), and $b=e/\gcd(2,e)$. Thus $e$ divides $G=\gcd(12,\{p+1:p\in S\})$ and $b\in\{1,2,3,6\}$. Uniformly and effectively, for every $\epsilon>0$,
$$
              P\ll_\epsilon D^{b+\epsilon}\ll_\epsilon D^{G/2+\epsilon}.       \tag{1}
$$
The worst exponent for the whole enhanced product drops from $9+\epsilon$ to $6+\epsilon$. For $G=4,6$ the exponents are $2+\epsilon,3+\epsilon$ respectively. For $b=1$ the stronger $P\ll D H^6$ is already the [trace-plane theorem](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md); we assume $b\ge2$. For integral $j$ or pole orders all divisible by $(\prod p^{h_p})^2$, take square roots for the actual product, giving worst exponent $3+\epsilon$. There is no imposed restriction on the denominator for (1).

## The sample and the two kinds of rows

By [the same-class supply (3)](R2119-archimedean-grouping-of-same-class-primes-at-all-actual-depths.md) and the common sign theorem, we may work with $m$ distinct split primes $5\le q_i\le 2T$ oriented in a single nonprincipal class, with
$$
       T\ll DH^6,\qquad R=T/\sqrt D,\qquad m\gg R/H^3.                    \tag{2}
$$
Take the starting minimum count 144. If at least half the sample are poles, the split Tate congruences at two poles at distance $O(T/t)$ in the initial sample of size $t$ give $P\ll (T/t)^2\ll DH^6$ as in the trace-plane theorem, finishing the proof. Otherwise discard the poles and take one common $b$-th power sign as in the common sign theorem, losing at most another factor two. The retained $m$ is at least 36.

Use that theorem's common good Frobenius lifts with integral traces $a_i$, $|a_i|\le2\sqrt{q_i}$. Take $\mathfrak b$ integral in the inverse class, of norm $B$ prime to $P$, for example the conjugate of one sample ideal. Let
$$
  \mathfrak b\mathfrak q_i=(\gamma_i),\qquad z_i=\gamma_i/\sqrt B,\qquad
  \Lambda=\mathfrak b/\sqrt B.
$$
Write $u_i=(x_i,y_i)^t$ for the coordinates of $z_i$ in a reduced basis of $\Lambda$, with twice Gram matrix $G_0$ of determinant $D$. Put $z=z(x,y)$ and $Q(x,y)=|z|^2$, an integer quadratic form. Thus $Q(u_i)=q_i$. Any two $z_i$ have nonreal ratio, and in fact
$$
  \delta_{ij}=z_i\bar z_j\in\mathcal O_K,\qquad
  (\delta_{ij})=\mathfrak q_i\bar{\mathfrak q}_j\quad(i\ne j).
$$
Every positive power of $\delta_{ij}$ is nonreal, by unequal valuations above $q_i$. In particular $R\gg1$ by the area of two independent $z_i$.

If the ordered basis lengths are $s_1,s_2$, then $s_1\ge1$, $s_1s_2\asymp\sqrt D$ and their angle has sine bounded below by an absolute constant. Independence of sampled pairs implies $s_2\ll\sqrt T$. Thus all distinct, primitive triples $(x_i,y_i,a_i)$ are in a box with sides
$$
 X\asymp\sqrt T/s_1,\quad Y\asymp\sqrt T/s_2,\quad A\asymp\sqrt T,
 \qquad XY\asymp R,\quad V=XYA\asymp R\sqrt T.                         \tag{3}
$$
Choose the constants so $A\ge X,Y\ge1$. Primitivity follows already from prime norm, and the projective points are distinct.

For each $p$, write $c_{p,i}$ for the actual enhanced values at the chosen lifts, with trace $a_i$ and norm $q_i$ modulo $p^{k_p}$. The ratios $c_{p,i}/\gamma_i$ have at most $b$ values (colors), with a **single** $b$-th power $\mu_p$, of norm $B^{-b}$. The reductions use the orientation for that $p$. On any one color the trace is a linear form in $u_i$ with coefficient vector $l_p$ satisfying
$$
                 l_p^t G_0^{-1}l_p=2\pmod {p^{k_p}}.                    \tag{4}
$$
This is exactly the trace pairing computation of the trace-plane theorem. The coloring can change with $p$.

Define $C_0=2,C_1=a,C_{j+1}=aC_j-QC_{j-1}$ and $w_i=C_b(a_i,q_i)$. In the powered lattice $\Lambda_b=\mathfrak b^b/B^{b/2}$, the coordinates of $z^b$ are homogeneous integer forms of degree $b$ in $x,y$, by ideal multiplication. This lattice also has covolume $\sqrt D/2$ and an integral norm form. For every $p$ the traces $w_i$ are given by **one** linear form on the powered lattice, namely $\operatorname{Tr}(\mu_p\gamma_i^b)$, satisfying (4) with the new Gram matrix. By CRT there is a homogeneous polynomial
$$
 F(x,y,a)= C_b(a,Q(x,y))-L_*(z(x,y)^b)\in\mathbf Z[x,y,a]               \tag{5}
$$
of degree $b$, monic in $a$, vanishing on the sample modulo $P$. Here $L_*$ denotes any integral lift in lattice coordinates. We do not bound its coefficients.

## Small $T$: use the powered lattice

We use D. R. Heath-Brown, [*The density of rational points on curves and surfaces* (2002), Theorem 3, (1.8)](https://arxiv.org/pdf/math/0405392), also stated in T. D. Browning and D. R. Heath-Brown, [*Plane curves in boxes and equal sums of two powers* (2005 preprint), (2)](https://arxiv.org/pdf/math/0506497). For a degree $d$ irreducible ternary form over $\mathbf Q$, the count of primitive projective representatives in (3) is
$$
 \ll_{d,\eta} V^{1/d+\eta}\mathcal M^{-1/d^2}
 \quad(\eta>0),                                                        \tag{6}
$$
where $\mathcal M$ is the largest box weight $X^iY^jA^k$ of an occurring monomial. This uniform bound is independent of coefficient heights.

Suppose $T\le D^{3/4}$. Consider the Euclidean rows $(z_i^b,w_i)$ of length $O_b(T^{b/2})$. They project onto a spanning set by the nonreality above. If their rank is three, the congruence (5) makes the generated lattice have covolume at least $P\sqrt D/2$. Its covering radius is $O_b(T^{b/2})$ by rounding in three independent rows. The $m$ disjoint-interior Voronoi cells about the rows therefore give
$$
              P\ll T^{3b/2}/(m\sqrt D)
                \ll T^{3b/2-1}H^3\ll D^b H^3,                          \tag{7}
$$
since $3(3b/2-1)/4\le b$ for $b\le6$.

Otherwise $w_i=L(z_i^b)$ for one rational linear form in lattice coordinates. Its Euclidean norm cannot equal two. Indeed if $L(Z)=2\operatorname{Re}(\lambda Z)$ with $|\lambda|=1$, then $\lambda z_i^b$ equals the $b$-th power of a root of $X^2-a_iX+q_i$. Pairing two of these values with one conjugated puts the nonreal $\delta_{ij}^b$ in the compositum of the two imaginary quadratic Weil fields. An imaginary quadratic subfield of this compositum must be one of the two, since the third field in the biquadratic case is real. One Weil field is therefore $K$, making a norm-$q_i$ or norm-$q_j$ prime principal, impossible.

If $L=0$, each $c_{p,i}^b$ has trace zero. Its product with the conjugate of $c_{p,j}^b$ is fixed by conjugation and equals $\delta_{ij}^b$ modulo $p^{k_p}$, by the common $\mu_p$ and its norm. Hence $P$ divides the nonzero integer $(\delta_{ij}^b-\bar\delta_{ij}^b)/\sqrt{-D}$, of size $O_b(T^b/\sqrt D)$.

In the remaining case the exact equation
$$
                   C_b(a,Q(x,y))=L(z(x,y)^b)                            \tag{8}
$$
is a smooth plane curve. To verify this over $\mathbf C$, use independent variables $Z=z$, $W=\bar z$ and write the right side as $\lambda Z^b+\bar\lambda W^b$, with $\lambda\ne0$, $|\lambda|\ne1$. Where $ZW=0$ the equation forces $a\ne0$ and the $a$-derivative does not vanish. Else locally scale to $ZW=1$ (the two choices give an étale chart). The critical values of $C_b(a,1)$ belong to $\{\pm2\}$, by $C_b(t+t^{-1},1)=t^b+t^{-b}$; at $t=\pm1$ the values already lie in that set. At a critical point of $\lambda Z^b+\bar\lambda Z^{-b}$ the two terms are equal and its value is $\pm2|\lambda|$. These values cannot agree. This proves smoothness, hence geometric irreducibility by Bézout.

As (8) is monic in $a$, (6) gives $m\ll R^{1/b}V^\eta$. By (2), (3), $R\ll_\delta D^\delta$ for every $\delta>0$, choosing $\eta$ sufficiently small. The graph-lattice argument of the trace-plane theorem applies literally to $\Lambda_b$: if the projected index is $r$ then
$$
 r\sqrt D\sqrt{1+\|L\|^2}\ll T^b/m,\qquad
 P\mid \tfrac12 Dr^2(\|L\|^2-4)\ne0 .
$$
Indeed the first estimate follows by covering in the graph plane, and $rL$ has integral lattice coefficients congruent to $r$ times the modular form of (4) on that lattice, since $r\Lambda_b$ is contained in the projected span over $\mathbf Z$. Evaluation of the adjugate norm gives the indicated integer even if $p\mid r$. Thus $P\ll T^{2b}/m^2\ll D^b R^{2b-2}H^6$, proving (1) here.

## Large $T$: a determinant in the original coordinates

Now $T>D^{3/4}$, so $R>D^{1/4}$, $A\ll R^{3/2}$ and $V\ll R^{5/2}$. Fix a sufficiently large integer $n$ in terms of $\epsilon$, and write $N_j=(j+1)(j+2)/2$. Evaluate all $N_n$ monomials of degree $n$ on the sample. In any square maximal minor with $N_n$ rows, replace the column of $x^iy^ja^k$ by
$$
              x^i y^j a^{k-b\lfloor k/b\rfloor} F^{\lfloor k/b\rfloor}.
$$
This is a triangular column transformation with diagonal one by (5). Each minor is divisible by $P^{W_n}$, where
$$
 W_n=\sum_{i+j+k=n}\lfloor k/b\rfloor
     =\sum_{s=1}^{\lfloor n/b\rfloor}N_{n-bs}
     \ge nN_n/(3b)-N_n.
$$
In the **original** columns its absolute value is at most $N_n!\,V^{nN_n/3}$ by symmetry in the three exponents. One nonzero minor therefore gives
$$
                P\ll_n V^{b/(1-3b/n)}\ll_\epsilon D^{b+\epsilon},
$$
by $V\ll DH^9$ and the choice of $n$.

If there is no such minor, all points lie on a nonzero homogeneous rational form of degree $n$. Factor it over $\mathbf Q$. Each irreducible factor of degree $d\ge3$ contains $O_{n,\eta}(V^{1/3+\eta})$ points by (6). For an irreducible quadratic involving $a$, $\mathcal M\ge A$, so (6) gives
$$
                \ll_\eta R^{1/2} A^{1/4}V^\eta
                   \ll_\eta R^{7/8+(5/2)\eta}
$$
points. A binary factor in $x,y$ alone contains at most its degree in sampled directions. With $\eta=1/100$ all nonlinear factors together contain $o(m)$ points by (2). Thus, for effectively sufficiently large $D$, some rational line contains $M\gg_n m$ rows. For bounded $D$ the previous common sign theorem suffices, with an effective constant. As any two $u_i$ are independent, the line is the graph $a=l^tu$ for a fixed rational $l$.

## A line without a common coloring

Use all $M$ rows of this line. As in the trace-plane theorem, let $r$ be their projected lattice index and put $v=rl\in\mathbf Z^2$. The same covering and nonprincipality arguments, now for the original $z_i$, give
$$
 0<|C|=\big|v^t\operatorname{adj}(G_0)v-2Dr^2\big|
         \ll (T/M)^2\ll_n D H^6.                                      \tag{9}
$$
Nonvanishing here uses the Weil-field argument above with power one. No color was used to define $C$.

For a given $p$, if two rows have the same color then (4) holds for them with one $l_p$. Write $\Delta_{ij}=\det(u_i,u_j)\ne0$. The two congruences give
$$
             \Delta_{ij}(v-r l_p)\equiv0\pmod {p^{k_p}}
$$
by the adjugate of the two-row matrix. Pair this difference with $v+r l_p$ under $\operatorname{adj}(G_0)$ and use (4). We obtain $p^{k_p}\mid C\Delta_{ij}$: **only one** determinant is lost. Thus the residual factor $p^{\max(0,k_p-v_p(C))}$ divides each same-color determinant. There are at least $M(M-b)/(2b)$ same-color pairs for each $p$ by Cauchy's inequality, and uniformly $|\Delta_{ij}|\ll T/\sqrt D=R$ by area. Taking the product over all pairs gives
$$
 \frac P{\gcd(P,C)}
      \le (C_1 R)^{b(M-1)/(M-b)}
      \ll_n R^b,
$$
where $C_1$ is absolute; $M\gg_n R/H^3$ and $R>D^{1/4}$ absorb the excess in the exponent. By (9),
$$
                       P\ll_n DH^6 R^b\ll_n D^{1+b/2} H^{6+6b}.
$$
Since $1+b/2\le b$ for $b\ge2$, this finishes (1). The proof controls simultaneous levels at a moving discriminant. It neither bounds that discriminant nor forces the existence of more than one exceptional prime.
