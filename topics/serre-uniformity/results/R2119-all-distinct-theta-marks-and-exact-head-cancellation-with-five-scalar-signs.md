# Half-power rank from the six all-distinct marks by varying five scalar signs

Use the odd scalar gluing, the period coordinates and the weight-eight normalization of the six free marks. Write $p$ for a sufficiently large actual exceptional prime of a non-CM elliptic curve $E/\mathbf Q$, $K$ for its imaginary quadratic Cartan field, $F=K\mathbf Q(E[2])$, $H=h(j(E))$ and $H_\infty=\log^+|j(E)|$. All the auxiliary levels below run over a fixed finite set independent of the curve and of $p$.

Use [the odd scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md), [the period and height comparison](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md), [the two small gluings](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md) and [the prescribed-radical theorem](R2119-marked-odd-binary-minima-with-prescribed-radical-lines-at-all-small-primes.md). The height input is [the all-height lower bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md).

**Theorem (proved).** At every sufficiently large actual exceptional prime there are $p^{1/2+o(1)}$ profiles with the six all-distinct marks (2) below. Each sign product ratio $W_\sigma$ below belongs to $K^\times$ with norm one and height $O_f(H+\log p)$ whenever the evaluations are nonzero. At every true pole all evaluations are nonzero, each $W_\sigma$ is a unit and the four products (4) have exact head cancellation. The product $U_{++}$ has the exact increasing depth (7), with a distinct positive integer $b_s\asymp_f\sqrt p$ for each profile. In particular the theorem about depths applies whenever $j(E)$ is nonintegral.

## 1. Prescribing the small graph and the short slots

The all-height lower bound gives $H\gg p$. Fix $c_0>0$ so that when $H_\infty\ge H/2$ the real Tate parameter $Q$ has $L=p^{-1}\log |Q|^{-1}\ge c_0$ for large $p$. Choose five distinct, sufficiently large fixed odd primes $\ell_1,\ldots,\ell_5$ with $f=\prod_i\ell_i$ satisfying $fp\equiv3\pmod4$ and $(2/(fp))=-(-1/f)$ in Jacobi symbols. For the four classes $p\equiv1,3,5,7\pmod8$ take $f\equiv7,1,3,5\pmod8$ respectively. This is possible by primes in fixed progressions. All lower bounds required on these primes depend at most on $c_0$. Take $c_i$ with $0<c_i<\ell_i$ and
$$
          \left|\frac{c_i}{\ell_i}-\eta_i\right|<10^{-3},\qquad
           (\eta_1,\ldots,\eta_5)=(1/8,1/4,1/2,1/8,1/4).
$$
Put $u_i=2(f/\ell_i)c_i\bmod\ell_i$, and
$$
          L_1(y,x)=x,\qquad L_2(y,x)=-y,\qquad
          L_i(y,x)=(x-y)/2\quad (i=3,4,5).
$$
Use the prescribed-radical theorem to obtain $p^{1/2+o(1)}$ matrices
$$
          B[y,x]=r y^2-2s y x+t x^2,\qquad rt-s^2=fp=n,
          \qquad B\equiv-u_i^2 L_i^2\pmod{\ell_i}.
$$
Here $\sqrt p/50<r<\sqrt p/25$, $1/5<s/r<2/5$, and $r,s,N_-=r+t+2s,N_+=r+t-2s$ are separately repetition-free. The genus check of that theorem is unchanged by the square factors $u_i^2$.

Use the original graph coordinates of the two small gluings, so $B$ is the adjugate form in its reduced basis $v_1,v_2$, with original second coordinate $l(y,x)$ on $yv_1+xv_2$. In particular $B\equiv a_0 l^2\pmod n$ with $a_0 c'\equiv1\pmod n$. For each $\sigma\in\{\pm1\}^5$ choose the scalar graph $\lambda_\sigma$ at $f$ so that the character equation $l+\lambda_\sigma z=0\pmod f$ becomes
$$
                       z\equiv\sigma_i u_i L_i(y,x)\pmod{\ell_i}.
$$
Indeed the two nonzero linear forms on the right of the two expressions for $B$ are proportional locally, and squaring gives precisely $\lambda_\sigma^2=-c'$ at $f$. Use the same trace-zero nonsplit operator $u$ with $u^2=c'$ at $p$ for all the choices. Lift the prescribed linear expression for $z$ to an integral linear form $z_\sigma(y,x)$ with even coefficients, taking $z_{-\sigma}=-z_\sigma$.

Write $v_+=(1,1)$ and $v_-=(-1,1)$ in the reduced basis. The centered odd representatives of the two residues $z_\sigma(v_-),z_\sigma(v_+)$ modulo $f$ are denoted $t_\sigma,d_{ij}$ respectively, where $i=\sigma_1,j=\sigma_2$. Thus
$$
 \frac{t_\sigma}f\equiv1+2\sum_{h=1}^5\sigma_h c_h/\ell_h\pmod2,
 \qquad
 \frac{d_{ij}}f\equiv1+2(i c_1/\ell_1-j c_2/\ell_2)\pmod2 .          \tag{1}
$$
The values lie strictly between $-1$ and $1$. In particular $|d_{ij}|/f$ is within $.004$ of $3/4$ for $i=j$ and of $1/4$ otherwise. For a row $(a,b)\in\{\pm1\}^2$ consider the four columns $(i,j)$ of $t_{i,j,+,a,b}$. Its matching column $(-a,-b)$ has absolute value at most $.01 f$, and the others have absolute value at least $.49 f$. This follows directly from (1), since the four combinations $\pm1/8\pm1/4$ are distinct and spaced by $1/4$ modulo one. In the row $(+,+)$ the unique minimum of $t_{i,j,+,+,+}^2-d_{ij}^2$ occurs at $(-,-)$. Put
$$
               t_*=t_{-,-,+,+,+},\qquad d_*=d_{-,-},\qquad
               b_s=\frac{4s+t_*^2-d_*^2}{4f}\asymp_f\sqrt p .
$$
This depth is integral by the odd squares and $N_-+t_*^2\equiv N_++d_*^2\equiv0\pmod f$.

## 2. The six marks and cancellation of the heads

Use coordinates $(k,y,x)$ with $z=fk+z_\sigma(y,x)$. As in the two small gluings, the multiplicity pairing and its inverse modulo two are $1$ on the pure vertical slot $e_0$ and alternating with off-diagonal entries one on $e_1,e_2$. The characteristics of the six all-distinct labels are exactly
$$
             [e_0+w,e_0+w'],\qquad
       w,w'\in\{e_1,e_2,e_1+e_2\},\qquad w\cdot w'=1.              \tag{2}
$$
Indeed in a dot-product basis the sum of the three labels is zero, so the translation from the canonical odd refinement is in the alternating multiplicity plane. The pure vertical bits stay equal to one, and evenness is $w\cdot w'=1$. Conversely an even label has one or three nonzero entries, by the sum of the three odd elliptic refinements. If their sum is zero the entries must all be distinct and nonzero. This also proves that the orbit is canonical and every stabilizer in the binary permutation group is trivial.

Write $T=Q^{1/p}$ in the Tate chart, using a real root at infinity. The plus theta series has slots $(k,y,x)\in\mathbf Z^3+(e_0+w)/2$, sign $(-1)^{k+w'\cdot(y,x)}$, and remaining factor
$$
        T^{(B[y,x]+z^2)/(2f)}
        \zeta_p^{\{\alpha(a_0 l^2+z^2)+2 l z\}/(2 f\gamma)} .       \tag{3}
$$
The minus series reverses the mixed term. This is the period formula of the two small gluings with the even lifts of both coefficients. By $k\mapsto-k$ the minus series equals the negative of the plus series for $-\sigma$. The sign disappears in the sixteenth powers. Write $D_\sigma$ for the product of the six plus theta sixteenth powers in this chart, so $W_\sigma=D_\sigma/D_{-\sigma}$. This equality uses only the common pullback normalization within each ratio. These are norm-one values in $K$ by the canonical orbit and the two graph signs. Their heights are $O_f(H+\log p)$ by the same individual evaluation estimate as for the two small gluings, as soon as nonvanishing holds.

For each of the four rows take the norm-one product
$$
             U_{ab}=\prod_{i,j=\pm1} W_{i,j,+,a,b}^{ij}
               =\prod_{i,j=\pm1}
                    (D_{i,j,+,a,b}/D_{i,j,-,-a,-b})^{ij}.          \tag{4}
$$
For the three upper binary bits $e_1,e_2,e_1+e_2$ the shortest slots up to sign are $v_1/2,v_2/2,v_+/2$. Keep the complete vertical sum on each. The two opposite slots give equal summands by evenness. A shift in the even lift of $z_\sigma$ by $2f$ times an integral linear form only changes the vertical slot sum by a sign, removed by the sixteenth power. The head at $v_1/2$ is independent of $i$, that at $v_2/2$ independent of $j$, and that at $v_+/2$ independent of the last three signs. Thus all heads cancel exactly in (4).

For each upper bit the two lower bits split the theta pair into the sum and difference of two series. Indeed their signs differ by the parity of $x$, of $y$, or of $y-x$, respectively, up to a constant sign. Here $w\cdot w'$ in (2) and all sign pairings are the ordinary coordinate dot products of an upper with a lower vector. The product is the square of the head-parity series minus the square of the opposite-parity series, up to sign. For the upper bit $e_1+e_2$, the next slot is $v_-/2$ up to sign, of opposite parity and of binary cost higher by $s$. Its relative square therefore has depth $s/f+O_f(1)$ in (4). All other corrections have a further gap $\gg_f\sqrt p$.

For detail, with $x=1/2$ and $y$ half-integral the next possibility after $y=\pm1/2$ costs at least $2r-s$ more than the head. With $x=1/2$ and $y$ integral the head is $y=0$, the nearest opposite-parity slot has additional cost $r-s$, and the next slot of head parity has additional cost at least $4r-2s$. For the first upper bit at $x=0$ the next slot costs $2r$ more than the head and all $x\ne0$ cost at least $n/r$ before subtracting the head. For either of the half-integral $x$ cases, $|x|\ge3/2$ costs at least $9n/(4r)$ by square completion. These bounds, $s/r\in(1/5,2/5)$ and the square for opposite parity give the claimed gap. The vertical costs at every leading choice are bounded in terms of $f$ only.

## 3. The distinguished contribution and finite poles

For an odd $d$ with $|d|<f$ set
$$
        P_d(Z)=\left(\sum_{h\in\mathbf Z}(-1)^h
                   T^{(d+2fh)^2/(8f)} Z^{d+2fh}\right)^2 .
$$
Write $Z=\zeta_p^{l(v_-)/(4f\gamma)}$, $Y=\zeta_p^{l(v_+)/(4f\gamma)}$. When $\alpha=0$, the relative square of the two indicated slot sums for $e_1+e_2$ equals
$$
                  T^{s/f} P_{t_\sigma}(Z)/P_{d_{ij}}(Y).            \tag{5}
$$
Indeed $2z$ in each slot ranges over the appropriate odd class modulo $2f$, its sign alternates with the step, and $l$ on the half vector is half its indicated value. The constant sign of each slot disappears on squaring. For general $\alpha$ each individual term of (3) has the additional phase indicated there.

At a true pole $v_q(T)=d_q=-v_q(j(E))/p$. In each head the centered odd lift has strictly smaller square than any other lift, also for $v_1,v_2$ because the corresponding residues are nonzero at some prime of $f$. Thus all six values are nonzero and the two signs of a given gluing have identical leading valuations. In (4) for $(a,b)=(+,+)$ the unique least correction in the numerator part comes from $i=j=-1$, with the corresponding opposite signs in the denominator part. Their coefficient after extracting $T^{b_s}$ is
$$
            -16\zeta_p^{\alpha b_s/\gamma}
                     \big(Z^{2t_*}Y^{-2d_*}-Z^{-2t_*}Y^{2d_*}\big).  \tag{6}
$$
The factor $-16$ comes from the difference of squares and the sixteenth power. The common pure phase uses $a_0 l(v_\pm)^2\equiv N_\pm\pmod p$. The two roots in (6) differ, since equality would force
$$
                  t_*^2 N_-\equiv d_*^2 N_+\pmod p.
$$
Both sides are $O_f(\sqrt p)$ and the left side is strictly smaller by §1 and $N_-/N_+<2$. Thus (6) is a unit at every true pole since $q\equiv\pm1\bmod p$, $q>3$, and reduction preserves the order of the roots. It follows that
$$
                         v_q(U_{++}-1)=b_s d_q .                      \tag{7}
$$
