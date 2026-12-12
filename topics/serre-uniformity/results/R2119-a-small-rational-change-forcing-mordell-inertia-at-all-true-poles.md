# A rational change of three labels forcing nontrivial inertia at all true poles

Use the notation of [the Mordell companion theorem](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md). All section and formula references below except (6) are to that theorem. Put $H=h(j(E))$.

**Theorem (proved).** For nonintegral $j(E)$ there is a modified companion for which the inertia on the good $j=0$ model acts by a nontrivial subgroup of $\mu_6$ at every true pole, including [the Eisenstein norm primes](R2119-an-eisenstein-norm-condition-on-almost-all-pole-mass-from-small-mordell-rank.md). It still has the original two-torsion marking over $K$, a rational discriminant of squareclass $k\delta$, the explicit rational third of the trace in (2), and both signs of nontorsion. In the presence of a true pole we give the construction separately for each fixed $g=g_r$, of which there are boundedly many. It suffices to take one most frequent $\mu$ in any subfamily. Then $g$ is fixed and the $b_r$ are distinct. In the absence of true poles no change is needed.

Write $D_J$ for the positive denominator of $j(E)$. For each prime $q\mid D_J$ put $d=-v_q(j(E))/p$ and $\epsilon_q=1$ if $6\mid gd$, zero otherwise. Choose a single nonnegative integer $a<D_J^{2/p}$ satisfying
$$
           a\equiv
           \begin{cases}2+q\bmod q^2&\epsilon_q=1,\\
                         0\bmod q&\epsilon_q=0 .
           \end{cases}
$$
This is possible by the Chinese remainder theorem since the product of moduli is at most $D_J^{2/p}$. Its logarithmic height is at most $2H/p$. Starting from the original $z_i$ put
$$
 t_i=\frac{z_i-1}{z_i+1},\qquad M=\frac{\sum_i t_i^3}{\sum_i t_i^2},
 \qquad t_i^*=\frac{t_i^2}{M}+a t_i,\qquad
 R_i^*=\frac{1+t_i^*}{1-t_i^*},\qquad
 z_i^*=\frac{(R_i^*)^3}{\prod_j R_j^*}.
$$
All denominators are nonzero by the computations below at any true pole. Over $K$ the $t_i$ are permuted, outside $K$ they are negated and permuted. The same rules hold for $t_i^*$, since $M$ acquires precisely the sign of $K$. Thus the $R_i^*$ have the original transformation law. Applying §§1–2 to $R_i^*$ gives the desired companion, provided the roots are distinct and the indicated denominators do not vanish. All heights are still $O(H)$ by the elementary height inequalities.

At a pole use $h=C_3T^b$ as in §3. We have $t_1,t_2\sim-h/2$, $t_3\sim h$, and $v_q(t_1-t_2)=(b+g/2)d$. The product identity gives
$$
              t_1+t_2+t_3=-t_1t_2t_3 .
$$
Put $U=t_1+t_2$ and $L=t_1-t_2$. Then $t_3=-U/(1+t_1t_2)$. In particular
$$
 \begin{split}
  \sum_i t_i^2&=(U^2+L^2)/2+t_3^2
                      =\tfrac32 U^2(1+\eta_2),\\
  \sum_i t_i^3&=(U^3+3UL^2)/4+t_3^3
                      =-\tfrac34 U^3(1+\eta_3),
 \end{split}
              \qquad v_q(\eta_j)\ge gd .
$$
Indeed $v_q(L/U)=gd/2$, $v_q(t_1t_2)=2bd\ge gd$, and $q>3$. Thus $M\sim h/2$ and $v_q(U/M+2)\ge gd$. In
$$
          t_i^*-t_j^*=(t_i-t_j)\left(a+(t_i+t_j)/M\right)
$$
the parenthesis for $1,2$ has order exactly $\epsilon_q$: for $\epsilon_q=1$ the error has order at least six and $v_q(a-2)=1$, while for $\epsilon_q=0$ the parenthesis reduces to $-2$. For $1,3$ and $2,3$ it reduces to $a+1$, always a unit. The $t_i^*$ have positive valuation, so passage to $R_i^*$ and then to $z_i^*$ preserves all pairwise difference orders, because the Cayley transform and cubing at one have unit derivatives. More precisely, with $h_*=3(a+1)h$, expansion to first order gives
$$
            z_1^*-1,\ z_2^*-1\sim-h_*,\qquad z_3^*-1\sim2h_*.
$$
Indeed $z_i^*-1$ has linear part $2(3t_i^*-\sum_j t_j^*)$ and $t_3^*-t_1^*\sim3(a+1)h/2$.

It follows that the leading-coordinate calculation of §3 applies with $h_*$ and
$$
         v_q(\Delta_*)=(6b+g)d+2\epsilon_q\not\equiv0\bmod6.       \tag{6}
$$
In particular $v_q(J_*)=-gd-2\epsilon_q$ and $v_q(J_*-\bar J_*)=(b-g)d-2\epsilon_q$. On the good model $\mathcal E:y^2=x^3-1728$ the formal depths of the rational third and the anti-invariant point are respectively
$$
                (b+g/6)d+\epsilon_q/3,\qquad gd/6+\epsilon_q/3 .
$$
Thus the two points remain independent. The leading coordinates of the unscaled rational third still tend $q$-adically to $(1296,-46656)$ in the sense of §3.

Finally the scaling to $\mathcal E$ uses a sixth root of $\Delta_*$. Its valuation is nonintegral by (6), so a nontrivial sixth-root automorphism occurs under inertia. In particular if a rational point on the modified Mordell curve has a $p$-multiple reducing to the origin on $\mathcal E$, it too reduces to the origin. Indeed its reduction is a $p$-torsion point fixed by this automorphism because inertia acts trivially on the residue field. The difference of the automorphism from one has degree one, three or four, hence has no nontrivial kernel on $p$-torsion.
