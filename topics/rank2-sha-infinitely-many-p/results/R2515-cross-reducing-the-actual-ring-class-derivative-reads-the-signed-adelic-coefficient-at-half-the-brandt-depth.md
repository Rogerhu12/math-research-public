# R2515 — Cross-reducing the actual ring class derivative reads the signed adelic coefficient at half the Brandt depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-cross-reducing-the-actual-ring-class-derivative-reads-the-signed-adelic-coefficient-at-half-the-brandt-depth.md)。以下保留全部证明正文。

# Cross-reducing the actual ring class derivative reads the signed adelic coefficient at half the Brandt depth

Put $K=\mathbf Q(\delta)$, $\delta^2=-3$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$, and use $P_1=(-6,3)$, $P_2=(6,21)$ on $A$ and $Q_B=(-9,36)$ on $B$. Choose distinct good inert rational primes $q,t\equiv-1\bmod120$. Use the normalized full old sum $W_{A,q}\in A(H_{90q})\otimes\mathbf Z[1/M]$, the original auxiliary circle generator $\sigma_q$ of order $q+1$, and the fixed nonzero CM scalar $\xi$ from [the signed adelic point identity](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). Choose one fixed integer $M$ clearing the old point denominator and fixed normalizations, and increase the fixed exceptions for the norm and denominators of $\xi$; for the stated normalization $\xi\in\mathcal O_K$. Here $H_c$ means the ring class field of the order of conductor $c$.

Let $d$ be the largest divisor of $\gcd(q+1,t+1)$ prime to those fixed exceptions and the old exceptional primes of the signed point identity. Define an actual point and its finite quotient by
$$
 \begin{split}
  D_q&=\sum_{j=0}^{q}j\sigma_q^j,\\
  S_{q,t}&=(1+\operatorname{Fr}_t)[\bar\xi]\,
         \overline{M D_qW_{A,q}}\pmod{d A(\mathbf F_t)}
                         \quad\in A(\mathbf F_t)/d A(\mathbf F_t).     \tag{1}
 \end{split}
$$
The bar on the point means reduction at a place of $H_{90q}$ over $t$; $\operatorname{Fr}_t$ acts on $\mathbf F_{t^2}$-points. The group on the right is cyclic of order $d$. In particular $\operatorname{ord}(S_{q,t})$ is an integer defined using a single old sum at conductor $90q$ and a different rational prime, with no study prime or Mordell–Weil group over a ring class field required to define its order.

For a prime power $r^a\parallel d$, let $e_{q,t}$ be the valuation truncated at $a$ of the determinant of the two reduction rows $(P_1,P_2)$ in the cyclic groups $A(\mathbf F_q)/r^a,A(\mathbf F_t)/r^a$, computed after any generators. Let $w_q$ be the truncated valuation of the reduction of $Q_B$ in the cyclic group $B(\mathbf F_q)/r^a$. Write $t_r=\log_r|\Sha(A/\mathbf Q)[r^\infty]|$, allowing $\infty$. For both splitting types of $r$ one has
$$
          v_r(\operatorname{ord} S_{q,t})=
                       (a-t_r/2-e_{q,t}-w_q)_+.                       \tag{2}
$$
The oriented scalar in the point comparison reads the actual signed adelic $c(r)$ modulo $r^{(a-e_{q,t}-w_q)_+}$, with $2v_r(c(r))=t_r$. In particular for an independent pair with primitive companion at the source, the signed reading works modulo $r^a$ and $S_{q,t}$ has nonzero $r$-part exactly when $a>t_r/2$. The [integer Brandt tensor at the same pair](../notes/2026-12-12-the-unsquared-inert-brandt-ideal-and-the-exact-order-of-the-two-logarithm-integer-tensor.md) has $r$-part of order $r^{(a-t_r)_+}$ in that case. More generally whenever $w_q=0$ one has
$$
          v_r(\operatorname{ord}W_{EE}(q,t))
                      =(2v_r(\operatorname{ord}S_{q,t})-a)_+.          \tag{3}
$$

## One square-residue field and the companion row

The ideal $(t)$ of $K$, prime to $90q$, is generated in $\mathbf Z+90q\mathcal O_K$ by the rational integer $t$. Its Artin element in $H_{90q}/K$ is trivial by ring class reciprocity. Thus all points and translates used in (1) specialize at $t$ in $\mathbf F_{t^2}$ irrespective of the sizes of $q,t$. The trace in (1) then lands in $\mathbf F_t$. At a good inert prime the elliptic Frobenius polynomial is $Z^2+t$, so the square is $[-t]$ on the two CM curves. For every $r^a\mid d$ the full $r^a$-torsion over $\mathbf F_{t^2}$ is rational, and Frobenius on it is an involution of determinant $-1\bmod r^a$. Its two eigensummands are rank one. Equivalently the odd primary part of $A(\mathbf F_t)$ is cyclic at the primes dividing $t+1$, by the two distinct eigenvalues in the Tate module modulo $r$. The same facts hold at $q$ and for $B$. Restricting a finite Kummer class from $\mathbf F_q$ to $\mathbf F_{q^2}$ gives twice its positive Frobenius coordinate, hence a unit multiple of the coordinate of the rational point in the cyclic quotient.

Define the companion functional $\mathcal L_{q,d}$ on rational points by the same full local pairing as at prime-power precision in the signed point identity. More precisely use the chosen place above $q$ where the marked real cube root of three reduces to $\mathbf F_q$, the old Frobenius and twist isomorphism $J_{A\to B,q}$, the full auxiliary generator for the singular tame direction, and the arithmetic $q^2$-Frobenius Kummer evaluations $a_{q,d}(P)$, $b_{q,d}(Q_B)$. Let
$$
 \mathcal L_{q,d}(P)=
       \big\langle J_{A\to B,q}a_{q,d}(P),[\delta]b_{q,d}(Q_B)
                   \big\rangle_{q,d}\quad\in\mathbf Z/d.              \tag{4}
$$
The pairing takes the singular coordinate first, uses the Weil pairing on $B[d]$ and multiplies the local Brauer invariant by $d$. Its tame character sends the chosen local generator to one. Thus (4) only requires point reductions and finite local pairings. For example the unramified Kummer evaluation on the square is $-[(q+1)/d]\bar P$ in $A[d]$. This explicit factor is used even when $q+1$ has larger valuation than $d$.

The data in (4) commute with passage from $d$ to any divisor $n$. Under the map $[d/n]$ the finite point Kummer evaluations reduce to those at $n$, the tame generator character reduces, and
$$
 e_n([d/n]U,[d/n]V)=e_d(U,V)^{d/n}.
$$
The induced map on the local invariant multiplies by $d/n$ before the depth-$n$ normalization, precisely reduction of the normalized invariant modulo $n$. Thus for $n=r^a$ we recover the original $L_{q,a}$. In a positive cyclic coordinate for $A(\mathbf F_q)/r^a$ write the two $P$ readings as $y_{q,1},y_{q,2}$. If the $Q_B$ reading in its own positive coordinate is $z_q$, then
$$
        L_{q,a}(P_i)=\epsilon_q z_q y_{q,i}\pmod{r^a}
$$
for one common unit $\epsilon_q$. Indeed $J_{A\to B,q}$ identifies the positive lines, $[\delta]$ exchanges positive and negative lines at the inert prime $q$, and the singular-first pairing between the opposite lines is perfect. All identifications use only prime-to-$r$ units. This argument applies to either splitting behavior of the study prime in $K$.

## The integral signed coordinate and the order

Put in the same cyclic group as (1)
$$
 R_{q,t}=2MN_{K/\mathbf Q}(\xi)\,
       \big(\mathcal L_{q,d}(P_1)\bar P_2-
                     \mathcal L_{q,d}(P_2)\bar P_1\big).              \tag{5}
$$
Here both bars on the right are the usual rational reductions at $t$. At every $r^a\parallel d$, the exact signed point identity at auxiliary $q$ is
$$
 D_qW_{A,q}=[\xi]c(r)\big(L_{q,a}(P_1)P_2-L_{q,a}(P_2)P_1\big)
                          \pmod{r^a A(H_{90q})},
$$
with the old denominators inverted. Reduction at a place above $t$ preserves this congruence. Applying $M[\bar\xi]$ and the two-element trace multiplies the right-hand side by $2MN(\xi)$ after removal of $[\xi]$, since the two rational points are fixed by $\operatorname{Fr}_t$. Thus
$$
                 S_{q,t}=[c(r)\bmod r^a]R_{q,t}
                            \quad\text{in } A(\mathbf F_t)/r^a.        \tag{6}
$$
In particular the image (1) in the composite quotient is unchanged on changing the reduction place at $t$, since the right sides at all its prime factors are rational reductions of the same fixed pair. The dependence on the chosen singular generator at $q$ is the one in both $D_q$ and (4).

Using (4) and (5), the coordinate of $R_{q,t}$ is the determinant of the two rational rows times $z_q$ and a unit. Its truncated valuation is $\min(a,e_{q,t}+w_q)$. Therefore (6) reads $c(r)$ modulo $r^{(a-e_{q,t}-w_q)_+}$, by division in a cyclic group. Equivalently $S_{q,t}$ belongs to the cyclic subgroup generated by $R_{q,t}$ in $A(\mathbf F_t)/d$ and its unique scalar modulo the order of $R_{q,t}$ is an actual simultaneous residue of the signed adelic coefficient. The first assertion follows prime by prime and the second by the Chinese remainder theorem. The identity $2v_r(c(r))=t_r$, including infinity, of the signed adelic comparison now proves (2). Substitution into the Brandt order $(a-t_r-2e_{q,t})_+$ when $w_q=0$ proves (3).

Without a primitivity condition, the two orientations use the same $e_{q,t}$ but possibly different companion valuations $w_q,w_t$. The larger of their two order valuations is
$$
          (a-t_r/2-e_{q,t}-\min(w_q,w_t))_+ .
$$
Over all ordered pairs, the union of the prime supports of the integers $\operatorname{ord}S_{q,t}$ is exactly the set of sufficiently large study primes with finite usual primary. For the forward inclusion use (2). Conversely for finite $t_r$ take depth $a>t_r/2$ and prescribe two independent positive rational rows with a primitive companion at the first place. The [integral inert row realization, Section 1](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) supplies the primes for either study-prime type: one can prescribe a primitive companion and the two old rows, and require both depths at least $a$. Reading at the specified precision suffices if an actual depth is larger.

## Simultaneous ordinary angular and signed residual readings

On the strong ordinary ray the same auxiliaries can also read the genuine ordinary numerator and reference. At any $a\ge n+1$ there is one pair with exact auxiliary depths $a$, primitive companions at both places, and a unit old determinant, giving (6) in both directions at full depth, together with
$$
   D_r=\frac{x_{C,1}(t)-x_{C,1}(q)}
              {x_{V,0}(t)-x_{V,0}(q)}\pmod{r^n},
                  \qquad D_r=I_C'(0)/I_V(0).                          \tag{7}
$$
Here the denominator is a unit and the $x$'s are the actual ordinary finite point sums in a fixed torsion basis. With three auxiliaries one can select them independently of the angular readings. Every ordered pair gives (6) at full depth, and the triple gives the entire physical ordinary quotient in $(\mathbf Z/r^a)[X]/((1+X)^{r^{a-1}}-1)$ by the previously proved second-difference formula.

For completeness, the [optimal inert pair and three-prime prescriptions](../notes/2026-12-12-optimal-inert-brandt-pairs-read-the-genuine-ordinary-central-derivative-at-every-finite-precision.md) allow this extra companion condition. On the subgroup fixing the old abelian closure, the positive square readings of the rational points of $A$ and of $Q_B$ on $B$ jointly have full image at precision $r^a$. Modulo $r$ the two orientations have distinct residual Cartan characters, and the characters on the two curves over $K$ differ by a nontrivial cubic character. Restriction from $K$ keeps the conjugation action on the underlying old subgroup, separating the two rational systems even after fixing the old twist field. The nonzero companion class survives outside its finite index; the two rational classes on $A$ are independent. Thus each orientation has the full old image modulo $r$ and the integral statement follows by Nakayama, as in [the old and companion inert prescription](../notes/2026-12-12-inert-auxiliaries-prescribe-the-original-ordinary-angular-row-and-detect-the-complete-cubic-derivatives.md). The tame-weight-zero marked commutator used to calibrate the angular readings has zero companion just as it has zero old rational rows: at the connected place the old component has tame weight one and the opposite primary completion is zero by nonanomaly and the fixed twist identification.

For (7) first take the two elements giving the old standard basis in the construction of the primitive kernel there to have zero companion. Subtraction of multiples of the marked commutator preserves that condition. The resulting difference element has primitive $A$ row, zero companion, and retains the required angular calibrations. At the first baseline specify a transverse $A$ row and companion one; the latter stays one on the second square. For the three-prime version choose both baselines with companion one. The entire progression then has companion one since its marked second-difference element has companion zero. All the old determinants and genuine angular formulas are as before. The abelian positive ray quotient and absolute degree-one size bound in the optimal inert comparison apply upon also including the old $Q_B$ division translations; these have the same exponent, good-reduction support, and ray conductor bound over its torsion base. Finite lists of strong study primes can use the same pair or triple by separating the primary pieces of the joint abelian translation image.

The finite-field signed point uses the old ring class sum at the actual source prime and its reduction at a different prime. Its half-length loss in (2) does not follow by extracting a square root from the Brandt tensor. The construction still leaves open the infinitude of different primes appearing in these orders.