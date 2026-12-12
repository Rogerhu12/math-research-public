# Below the square-root discriminant for the entire enhanced product

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM. Let $K$ be an actual nonsplit Cartan quotient field of ordinary class number greater than one and absolute discriminant $D$. Take any nonempty set of its actual exceptional primes $p>37$ with quotient $K$, and any attained normalizer depths $h_p\ge1$. With $N$ the gcd of all positive pole orders of $j(E)$, put $N=0$ if there are no poles and $v_p(0)=\infty$. Then uniformly for every $\varepsilon>0$,
$$
     P:=\prod_p p^{\min(2h_p,v_p(N))}
                      \ll_\varepsilon D^{9/20+\varepsilon}.           \tag{1}
$$
In particular $P_0=\prod_p p^{h_p}\le P$, and
$$
          P_0^2\mid N\quad\Longrightarrow\quad
                     P_0\ll_\varepsilon D^{9/40+\varepsilon}.        \tag{2}
$$
This includes integral $j(E)$. For a single attained prime it gives $D\gg_\varepsilon p^{(20/9-\varepsilon)h_p}$ in general and $D\gg_\varepsilon p^{(40/9-\varepsilon)h_p}$ in the double-depth case. The constants are ineffective. No fixed bound on $D$ follows.

## 1. A repeated difference of ordinary classes

For bounded $D$ use [many trace planes](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md). Work with $D\to\infty$. We may restrict to
$$
                      D^{2/5}\le P\le D^{1/2+o(1)}
$$
by the same theorem. Take a set $\mathcal S$ of $D^{1/2-o(1)}$ classes with one integral ideal $I_C$ per class from [the common enhanced value theorem](R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md). In particular their norms are at most $D^{1+o(1)}$, congruent to $Dr^2\bmod P$ for one $r\le D^{o(1)}$, and their extended twelfth-power ideal values are all $(r\sqrt{-D})^{12}$.

In each difference class choose an integral representative $J$ of minimal norm $L\ll\sqrt D$ by Minkowski. It is primitive. As every $p\mid P$ is inert, $(P,L)=1$. The number of classes with chosen norm a square is $O(D^{1/4+o(1)})$ by the divisor bound for the number of ideals of each norm. Discard these differences. Each lost difference accounts for at most $|\mathcal S|$ pairs. There remain $D^{1-o(1)}$ ordered pairs and at most $D^{1/2+o(1)}$ differences by the class number bound. Thus for one fixed $J$ of nonsquare norm there are at least $D^{1/2-o(1)}$ pairs $C,C'$ with $[J]=C'/C$.

## 2. The residue of the connecting generator

For every such pair take a generator
$$
                  (\gamma)=J I_C\overline{I_{C'}} .
$$
It lies in $J$ and has norm $Lxy$ with $x=NI_C$, $y=NI_{C'}$. The extended reading (2) of the common enhanced value theorem is multiplicative on integral ideals. It commutes with conjugation since the local diagonal coefficients do, and the chosen principal factors also conjugate. Thus
$$
                  \gamma^{12}\equiv
                     \Phi(J)(Dr^2)^{12}\pmod{P\mathcal O_K}.         \tag{3}
$$
This equality uses no cancellation of nonunits.

There are at most $D^{o(1)}$ choices of the residue of $\gamma$. In detail, for $p^a\Vert P$ put $b=v_p(Dr^2)=2v_p(r)$. If $12b\ge a$, the trivial count $p^{2a}\le p^{24b}$ suffices. Otherwise the valuation of $\gamma$ must be $b$, and after division by $p^{12b}$ the unit equation modulo $p^{a-12b}$ has at most twelve roots by simple lifting, since $p>37$ and $K_p$ is unramified. Each has at most $p^{22b}$ lifts after restoring the factor $p^b$. Hence the total is bounded by $12^{\omega(P)}r^{48}=D^{o(1)}$. Fixing a single residue still leaves $D^{1/2-o(1)}$ pairs. For any fixed triple $x,y,\gamma$ the number of pairs is at most $D^{o(1)}$ since there are at most $\tau(x)\tau(y)$ choices of the two integral ideals.

## 3. Counting instead of summing over the norm progression

Apply [the conic count for two trace planes](R2119-a-conic-count-for-dual-norms-in-two-different-trace-planes.md) with $s=r$. Its hypotheses include possible common factors of $r$ and $P$. We obtain
$$
         D^{1/2-o(1)}
           \le\left(1+\frac{\sqrt{DL}}{P}\right)
              \left(1+\frac{D}{P^{3/2} L^{1/4}}\right).
$$
The first fraction is at least $D^{-o(1)}$ and the second at least $D^{1/8-o(1)}$. Absorb the ones into subpower factors. This gives the more precise estimate
$$
                       P\le D^{2/5+o(1)}L^{1/10},                    \tag{4}
$$
valid for **any** primitive nonsquare difference of norm $L\ll\sqrt D$ occurring for $D^{1/2-o(1)}$ pairs of these classes. Using the minimal representative above proves (1). If $P_0^2\mid N$, then $P=P_0^2$, giving (2).
