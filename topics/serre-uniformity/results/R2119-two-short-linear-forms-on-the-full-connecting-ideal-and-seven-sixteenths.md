# Two short linear forms on the full connecting ideal and seven sixteenths

**Theorem (proved).** With precisely the hypotheses and notation of [the enhanced product theorem](R2119-below-the-square-root-discriminant-for-the-entire-enhanced-product.md),
$$
                  P\ll_\varepsilon D^{7/16+\varepsilon},\qquad
            P_0^2\mid N\ \Longrightarrow\
                  P_0\ll_\varepsilon D^{7/32+\varepsilon}.           \tag{1}
$$
These are simultaneous estimates for all the selected actual levels of the same nonprincipal Cartan field. The second includes integral $j$. The constants are ineffective.

## 1. Discarding difference classes before choosing directions

Take $D\to\infty$, $P\ge D^{2/5}$, so $P\le D^{9/20+o(1)}$ by the enhanced product theorem. In its difference argument discard all classes represented by any integral ideal of **square** norm at most $D^{2/3}$. This loses at most $D^{1/3+o(1)}$ classes by the divisor bound. The argument of §§1–2 there still gives an integral ideal $J$ of norm $L\ll\sqrt D$ outside the discarded classes, a fixed residue of $\gamma$ modulo $P$, and $D^{1/2-o(1)}$ distinct triples
$$
        x,y\le D^{1+o(1)},\qquad x\equiv y\equiv Dr^2\bmod P,
                 \qquad \gamma\in J,\quad N\gamma=Lxy              \tag{2}
$$
with $x,y>0$, $r\le D^{o(1)}$ fixed. The chosen $J$ is primitive, so $(P,L)=1$. The common residue argument allows all prime powers of $P$, even those sharing primes with $r$.

Take a reduced integral basis of $J$ with lengths $\sqrt L\,\sigma_1,\sqrt L\,\sigma_2$ and angle bounded away from zero and $\pi$. Such a basis is obtained by taking a shortest vector and reducing a complementary vector along it. We have $1\le\sigma_1\le\sigma_2\ll\sqrt D$, $\sigma_1\sigma_2\asymp\sqrt D$. Indeed $N\gamma/L$ is a positive integer for every nonzero $\gamma\in J$, and the covolume of $J$ is $L\sqrt D/2$. Put
$$
            H_1=D/\sigma_1,\qquad H_2=D/\sigma_2.
$$
Write $F(a,b)=N\gamma/L$ in this basis, an integral binary quadratic form. Its coordinates for (2) are bounded by $D^{o(1)}H_1,D^{o(1)}H_2$ respectively, and their residues are fixed modulo $P$ as $J$ is prime to $P$.

## 2. Two simultaneous planes

For $S=x+y$, $Z=x-y$, set
$$
           U=(S,a,b),\qquad Q(U)=S^2-4F(a,b),\qquad
           Q(U)=Z^2,\qquad P\mid Z.
$$
All $U$ have common residues modulo $P$. Fix one solution $U_0=(S_0,a_0,b_0)$. Taylor expansion modulo $P^2$ gives
$$
               \nabla Q(U_0)\cdot(U-U_0)\equiv0\bmod P^2 .
$$
Use the lattice $\mathcal M=\mathbf Z\nabla Q(U_0)+P\mathbf Z^3$ of integral linear forms, each therefore constant on the list modulo $P^2$. Its index in $\mathbf Z^3$ is $P^2(P,\nabla Q(U_0))\le P^2 D^{o(1)}$ since the first derivative is $2S_0\equiv4Dr^2\bmod P$. Any two rows of $\mathcal M$ have cross product divisible by $P$.

Give a row $(u,v,w)$ the size
$$
           \max\{D|u|,H_1|v|,H_2|w|\}/P^2 .
$$
Let $R_1\le R_2\le R_3$ be the successive minima. In fact $R_1\ge1$ for large $D$. A row of smaller size has $u=0$ since $P^2=o(D)$. Its multiplier of $\nabla Q(U_0)$ must then be divisible by $P/(P,2S_0)$, so $v,w$ are multiples of that same number. Since $H_i\gg\sqrt D$ and $P\le D^{9/20+o(1)}$, any such nonzero entry would give size bigger than one. By Minkowski's second theorem for the scaled box,
$$
          R_1R_2\le (R_1R_2R_3)^{2/3}
             \ll \left(\frac{D H_1H_2}{P^4}D^{o(1)}\right)^{2/3}
             =D^{5/3+o(1)}P^{-8/3}.                               \tag{3}
$$
Choose independent rows attaining the first two minima. Each row takes at most $D^{o(1)}R_i$ distinct integer values on the list by its fixed residue modulo $P^2$ and the coordinate bounds. Thus the projected points lie on at most $D^{o(1)}R_1R_2$ parallel affine lines.

## 3. No null directions and no exceptional rays

Write $d=(d_S,d_a,d_b)$ for a primitive integral direction of these lines. Divide the cross product by its content, which is at least $P$. The row bounds imply
$$
        |d_S|,\ \sigma_1|d_a|,\ \sigma_2|d_b|
            \ll \frac{P^3R_1R_2}{H_1H_2}
            \ll D^{1/6+o(1)} P^{1/3}.                               \tag{4}
$$
For example the second estimate uses $\sigma_1/D=1/H_1$. In particular
$$
           |Q(d)|\ll D^{1/3+o(1)}P^{2/3}=o(D^{2/3}),\qquad
              \sqrt{|Q(d)|}\,r^2=o(P).
$$
If $Q(d)=0$, $F(d_a,d_b)=(d_S/2)^2$ is a positive integer square since $d$ is nonzero. For the corresponding element $\gamma_d\in J$, the ideal $(\gamma_d)J^{-1}$ then has this square norm below $D^{2/3}$ and class $[J]^{-1}$. Conjugation gives the same for $[J]$, contrary to the choice in §1.

On any line containing solutions choose one such point $U_*$, and write $U=U_*+td$ with $t\in\mathbf Z$. Let $q=Q(d)\ne0$ and $B$ be the polar bilinear form with $B(U,U)=Q(U)$. We get
$$
            (qt+B(d,U_*))^2-q Z^2=B(d,U_*)^2-q Q(U_*).             \tag{5}
$$
For nonzero right side the number of solutions is $D^{o(1)}$ by the binary norm and unit argument of [the conic count, §2](R2119-a-conic-count-for-dual-norms-in-two-different-trace-planes.md). All coordinates and coefficients have polynomial size by (2) and (4). For zero right side and $q<0$ there is at most one solution. For zero right side and $q>0$ the vector $U_*$ must be proportional to $d$: its component perpendicular to $d$ is null in the negative definite complement of this positive vector in signature $(1,2)$. Thus $U_*=j d$ for an integer $j\ne0$ by primitivity. In particular $q$ is a positive square and $P\mid j\sqrt q$. But $j\mid S_*$ and $(P,S_*)\le r^2$ by (2). This would force $P\le r^2\sqrt q$, contradicting (4).

Finally $U,Z$ recover $x,y,\gamma$. The count over all lines and (3) give
$$
               D^{1/2-o(1)}\le D^{5/3+o(1)}P^{-8/3},
$$
which is (1), since $(5/3-1/2)\cdot3/8=7/16$.
