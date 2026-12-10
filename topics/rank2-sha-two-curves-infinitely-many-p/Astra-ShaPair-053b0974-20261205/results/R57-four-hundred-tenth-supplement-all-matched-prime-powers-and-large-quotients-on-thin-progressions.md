# R57.410. Separation on the very progressions forcing many simultaneous prime powers

Use R392, R398 and R408. For either pair $(d,b)=(137,1),(219,3)$, write
$$
 L_a(j)=L_K(\psi_a^{8j+1},4j+1),\qquad
 R_d(j)=A(j)/B(j),\qquad
 R_d(j)^2=\sqrt{d/b}\,L_d(j)/L_b(j)
$$
in lowest terms with $B>0$. Put $h_p=(p-\chi_{-4}(p))/4$ and
$$
 D(j)=\prod_{p>p_0,\ h_p\mid j}p^{1+v_p(j)},\qquad
 U_d(j)=\prod_{p>p_0,\ h_p\mid j}p^{m_{d,p}(1+v_p(j))}.
$$
Here the exponents are those for the original usual primary groups in R398. Take $p_0$ sufficiently large. Throughout, $D(j)\mid U_d(j)\mid A(j)$, and under failure of G1 enlarge $p_0$ once to get $D(j)^2\mid U_d(j)$ **in both rows**.

Let $J\to\infty$, $j=Ln+t$, $J\le n<2J$, $0\le t<L$, with positive integral $L,J$. There are absolute small constants $c,c'>0$ such that, uniformly when
$$
 \log(2L)\le c\sqrt{\log J},\qquad Y=c'\log J/\log(2L),
 \qquad F=\sqrt Y/\log Y,
$$
the following hold (angle brackets denote the average over these $n$):
$$
 \begin{split}
 \langle \sqrt{L_d(j)L_b(j)}\rangle &\ll(\log Y)^{-1/4},\\
 \langle L_b(j)\,1_{B(j)\le f U_d(j)}\rangle+
 \langle L_d(j)\,1_{|A(j)|\le f B(j)}\rangle
 &\ll f\,(\log Y)^{-1/4}\qquad(f>0).                         \tag{1}
 \end{split}
$$
Both unrestricted first moments tend to positive constants. Moreover for any fixed $0<\eta<1/2$ there are $J^{1-o(1)}$ indices in each of the following two sets separately:
$$
 \begin{array}{ll}
 B(j)\ \ge\ |A(j)|\,e^{(1/2-\eta)F}
          \ \ge\ U_d(j)\,e^{(1/2-\eta)F},\\
 |A(j)|\ \ge\ B(j)\,e^{(1/2-\eta)F}.
 \end{array}                                                    \tag{2}
$$
No common choice of indices for the two different curves is asserted. In particular on the thin progressions of R395 the factor tending to infinity **multiplies the entire matched-prime product** in the first line; no negative power of the weight is lost.

## Uniform angular moments

Use the directions $\lambda(z),w_a(z)$ and the constant $C_a$ of R408. For every odd primitive Gaussian direction $v$, including $1$, of length at most $e^{2Y}$,
$$
       \langle L_a(j)\lambda(v)^{-j}\rangle
                    =C_a w_a(v)+O(e^{-2Y}).                         \tag{3}
$$
To see this, first choose $c'$ small, then $c$ small enough that $\log(2L)\le Y$. Take $c'$ also so small that $e^{6Y}\le J^{1/16}$. Truncate the R408 sum at $k^2Nz\le C LJ$, with $C$ a large fixed constant; the cost is exponentially small in $LJ$ by R395. For the single resonant direction $z=v$, the radial sum after multiplication by $2w_a(v)$ differs from $C_aw_a(v)$ by $O((LJ)^{-1/2})$. Indeed up to $k\le c_0\sqrt{LJ}/|v|$ the weights equal 1 with exponentially small error for a sufficiently small fixed $c_0>0$ (the cutoff is the probability that a Poisson variable of mean $c_a k^2Nv$ is at most $4j$; apply the exponential moment bound). Both tails are $O_a(|v|/\sqrt{LJ})$ before multiplication, by the bounded partial sums of the deleted rational character.

Write $B_0=e^{6Y}$. For $z\ne v$ modulo units with $|z|<B_0$, apply the Baker–Wüstholz estimate cited and stated in R395 to $\lambda(z)/\lambda(v)$ and $-1$. The former is not a root of unity by R408, its logarithmic height is $O(\log(2|zv|))$ by the displayed Gaussian formula there, and the coefficients are $L$ and minus twice the nearest integer to $L\arg(\lambda(z)/\lambda(v))/(2\pi)$. Thus
$$
 \left\|L\arg(\lambda(z)/\lambda(v))/(2\pi)\right\|
 \ge \exp(-C_1\log(2L)\log(2|zv|))\ge J^{-1/4}
$$
after shrinking $c'$; a zero second coefficient can alternatively be handled by the elementary Gaussian denominator. Monotonicity of the gamma weights in $n$, the geometric sum and absolute summation over $k$ bound the total by $O(B_0 J^{-3/4}\log(2LJ))$, since the sum of $1/|z|$ is $O(B_0)$.

On a dyadic shell $B\le |z|<2B$, $B\ge B_0$, partition as in R408 into $O(L)$ angular sectors, so the powered angle travels at most half a circle on each. The nearest term on each sector costs $O(1/B)$ by boundedness of its radial sum. The others have reciprocals of circle distances summing to $O(B^2\log(2B))$ per sector, by wedge spacing (even discarding the factor $L$ in the spacing). The total shell bound is
$$
              O\left(L/B+ LB\log^2(2LJ)/J\right).
$$
The dyadic sum through $\sqrt{CLJ}$ costs $O(L/B_0+L^{3/2}J^{-1/2}\log^2(2LJ))$. This proves (3).

## Positive tests of opposite sign

Let $S$ consist of split primes $l\le Y$ away from $2bd$ with $(l/(d/b))=-1$. The prime number theorem for fixed arithmetic progressions and partial summation give
$$
 \sum_{l\in S}\log l\sim Y/4,\qquad
 \sum_{l\in S}1/l=\tfrac14\log\log Y+O(1),\qquad
 \sum_{l\in S}1/\sqrt l\sim F/2 .
$$
Use $x_l=\lambda(\pi_l)^{-j}$, $z_l=w_b(\pi_l)$, so $|z_l|=l^{-1/2}$ and $w_d(\pi_l)=-z_l$. By (3), for a product $\prod_{l\in S} P_l(x_l)$ of Laurent polynomials of degrees between $-2$ and $2$ with uniformly bounded coefficients,
$$
 \left\langle L_a(j)\prod_l P_l(x_l)\right\rangle
        = C_a\prod_l E_a(P_l)+ O(e^{-Y}).                         \tag{4}
$$
Here $E_b(x_l^r)=z_l^r,\ E_d(x_l^r)=(-z_l)^r$ for $r\ge0$, with conjugate values for negative powers. Indeed the associated direction is the product of the corresponding powers of $\pi_l$ or $\bar\pi_l$ according to the sign. Its length is at most $\exp(\sum_{l\in S}\log l)\le e^{2Y}$; the total absolute coefficient cost is $\exp(O(|S|))=\exp(o(Y))$. Disjoint-support multiplicativity from R408 proves (4).

Put $X_l=2\Re(\bar z_l x_l)$. The two polynomials $P_l^\pm=1\pm X_l+X_l^2/2$ are positive and satisfy $P_l^+P_l^-=1+X_l^4/4\ge1$. Direct expansion gives
$$
 E_b(P_l^-)=E_d(P_l^+)=1-1/l+1/l^2.
$$
Therefore Cauchy–Schwarz applied with $L_b\prod P_l^-$ and $L_d\prod P_l^+$ bounds the first average of (1) by $O((\log Y)^{-1/4})$. Positivity is from R391–392, R399. On $B\le fU_d$, one has $1/|R_d|\le f$, so $L_b\ll f\sqrt{L_b L_d}$; the other restriction treats $L_d$ in the same way. This proves (1).

## Many extreme samples

Instead take $T_\pm=\prod_{l\in S}(1\pm X_l/(2|z_l|))$. These weights are nonnegative and at most $2^{|S|}$. Formula (4) gives
$$
 \langle L_b T_\pm\rangle=\exp((\pm1/2+o(1))F),\qquad
 \langle L_d T_\pm\rangle=\exp((\mp1/2+o(1))F)
$$
by evaluating $\prod_{l\in S}(1\pm l^{-1/2})$ and its sign reversal. Where $|R_d|>e^{-(1/2-\eta)F}$, the contribution to $\langle L_b T_+\rangle$ is at most
$O(e^{(1-2\eta)F}\langle L_d T_+\rangle)=o(\langle L_b T_+\rangle)$.
Thus on the first set in (2) the sum of $L_b$ is $\ge J^{1-o(1)}$, as $|S|=o(\log J)$. The full second moment up to $3LJ$ is $O(LJ\log^5(2LJ))=J^{1+o(1)}$ by R377 and R395. Cauchy–Schwarz proves the first count. Use $T_-$ and interchange the two rows of central values to obtain the second count.

Finally take $L=t_1/4$, $4\mid t_1$, $t=0$, $J=\lceil e^{C_0\log^2 t_1}\rceil$ with $C_0$ large enough. Then $Y\asymp\log t_1$, and $U_d(j)$ contains at least all powers for the full R395 list for $t_1$, including both unbounded lists of R354 when $t_1$ runs through those choices. Thus even a bound by a constant times the whole forced divisor cannot hold uniformly for the reduced denominator. The result does not supply an upper bound distinguishing $D$ from $D^2$.