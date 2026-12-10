# R57.437. A nonzero four-row determinant on the entire tail and simultaneous ordinary order bounds

Use the primitive coordinates of R429, and put $A_e(s)=u_e(s)^2$ at $40\mid s$. Fix any four distinct positive integers $k_i\equiv1\bmod6$, for example $1,7,13,19$. Then **every square minor** of
$$
                 \mathcal A(s)=(A_e(k_i s))_{i,e\in G}
$$
is nonzero for all sufficiently large multiples of 40. Here the index of the multipliers is just a four-element row set. Write $D(s)=\det\mathcal A(s)$.

For every sufficiently large $p\in\mathcal P_\gamma$ of R429 such that $p-1\mid 2s$, put $m=2s/(p-1)$, $n=1+v_p(m)$, and $\kappa=\gamma^m$. Simultaneously at all such primes, write the columns in the order
$\kappa,73*\kappa,137*\kappa,10001*\kappa$.
Every row is congruent projectively to
$$
                         (4:1:0:0)\pmod {p^n}.                        \tag{1}
$$
In fact
$$
 v_p D(s)\ \ge\
 n+\sum_{d\in\{137,219,3,10001\}}
            \operatorname{length}_{\mathbf Z_p}\operatorname{Sel}_{p^n}
                           (E_d/\mathbf Q)
 \ \ge\
 \begin{cases}
    7n&\text{always},\\
   11n&\text{if G1 fails}.
 \end{cases}                                                         \tag{2}
$$
The added $n$ is obtained from the two unit labels. No choice of signs for rational square roots or of different shifts for different study primes is required.

## 1. Independence on a progression

Let $L_{e,t}$ denote the center at $s=40t$. The four sequences $L_{e,t}$ are linearly independent over $\mathbf C$ on **every** tail of each fixed progression $t=t_0+am$, $a>0$. Indeed use the same prime $J$ as in R433 §1 and twist by $V(J)^{-t}$ on this progression. In the proof of R433 (2) the resonance becomes $V(IJ^c)^a=1$, still equivalent to invariance of $IJ^c$ by R426 §1. On these terms the untwisted residual phase at $t_0$ after the indicated twist is one. The off-resonance bounds are exactly R426 §3 with the fixed enlarged norm $N(IJ^c)$ and fixed multiplier $a$. Thus the four twisted main terms as $J$ varies again give the full character table up to nonzero scalars. The same argument applies to any subset of labels.

## 2. A small auxiliary place forces all the minors

Use the Katz interpolation in R425 §3, specifically Hida–Tilouine [Theorem II, pp. 192–193](https://www.numdam.org/article/ASENS_1993_4_26_2_189_0.pdf), only as interpolation at 5. The prime 5 is split in $K$ and inert in $F$, unramified in $M$. In particular the prime of $R$ over 5 splits in $M$, giving the required ordinary CM type, and the primitive dyadic conductor is prime to 5. The boundary type is critical as in R426. No residual representation or main conjecture assertion is used at 5.

The 5-adic avatar of the angular step $V$ of R426 with $B=40$ has reduction of order dividing six. Indeed on ideals prime to 10 the Gaussian angular factor to the fortieth power reduces to 1 and $b_F$ reduces to the norm-one group of $\mathbf F_{25}$. The assertion extends by density. Thus on each residue $t_0\bmod6$ there are four restricted analytic functions $f_e(x)$ on $\mathbf Z_5$ with
$$
                f_e(t)=b(t)C_e(40t)
             \quad (t>0,\ t\equiv t_0\bmod6)                          \tag{3}
$$
where $b(t)\ne0$ is independent of the label. To construct them take the base avatar times the Teichmüller part of $V$ raised to $t_0$, and raise the principal-unit part to the variable $x$ under the bounded measure. The exponential converges in the restricted series algebra uniformly in the group element.

For (3), all period, gamma and fixed normalization factors of Theorem II are common. The finite factors of the genus labels are unramified. The conductor itself is used, so the factors at its primes are trivial and there is no $5$-power ramification Gauss sum. At any prime of $M$ above 5 the relative norm to $F$ is $(5)$, on which every genus character is one. Thus all interpolation Euler factors there are identical for the four labels, and nonzero by complex absolute values. This proves (3).

For each residue the four germs $f_e$ at zero are linearly independent even over the completed coefficient field. Indeed on that progression the evaluation matrix of the $C_e(40t)$ has rank four by §1 since each row differs from the complex center vector by a common nonzero scalar. It has rational entries by R432, so any nonzero minor persists over the local field. The identity principle and (3) give the assertion. In particular every fixed nonzero rational linear form in the four squared coordinates is nonzero throughout the tail, by Strassmann separately on the six progressions.

For any chosen $d$ columns take invertible constant linear combinations of their $f_e$'s to make the orders at zero distinct, say $a_1<\cdots<a_d$, by elimination. The determinant of their evaluations at $k_i x$ for any $d$ of the rows has leading coefficient a nonzero scalar times
$\det(k_i^{a_j})$, at degree $\sum a_j$. This integer determinant is nonzero since a nonzero real polynomial with at most $d$ monomials has at most $d-1$ distinct positive roots by Descartes' rule. Thus Strassmann gives only finitely many zeros. The multipliers all preserve the given residue modulo six. At each positive integer in that residue the row factors in (3) and the nonzero common normalization relating $C_e$ to $A_e$ in R428–429 do not affect vanishing once the centers are nonzero. This proves the tail assertion without a bound for the first valid weight.

## 3. The two unit entries

At a prime of R429 one always has $(73/p)=1$. In fact take the ramified prime $\mathfrak b$ over 73 in R429 (3), using $z_{\mathfrak b}=73^{20}$. The right side is one for all four labels. For label 137 this follows from $(137/73)=(64/73)=1$, and for 73 use the complementary discriminant $-411$ and $(-3/73)=1$ as well. The left side is the desired Legendre symbol.

On the ground line the ratio of the label 73 center to the label 1 center is $1/4$. Indeed in Tunnell's normalization of R428 §3 the four coefficients for $1,30003,73,411$, with a common scalar suppressed, are $2,64,8,8$ from $2R_{32}-R_8$. For these odd twists the formula for $L(E_d,1)$ is the same constant times the squared coefficient divided by $\sqrt d$. The two products have identical square-root denominator and $(8\cdot8/(2\cdot64))^2=1/4$.

Apply the same Theorem II now at $p$ on the two unit lines in the stated order. For each $k_i s$, R429 §3 proves congruence of the two respective avatars to the ground avatars of labels $1,73$ modulo $p^n$, since $k_i$ is odd and $p^{n-1}\mid k_i m$. One can use either the angular character or its conjugate consistently, as the residual genus character has order at most two. Integrating gives the two corresponding congruences of measure values. At any one weight the two labels differ by 73. Their Euler factors at $p$ are **equal**, since $(73/p)=1$, and all other comparison factors are common as in §2. This equality also holds at zero. Thus the difference of the first measure value and four times the second is zero at the ground point, hence divisible by $p^n$ at the higher point. At the higher point both values are units by R424–426 and R429 §4, since both corresponding ground groups have trivial $p$-torsion. The primitive square entries are units too, so the common row multiplier to the measure values is a unit. This proves the ratio congruence in (1).

The other two entries are divisible respectively by $p$ to the powers
$$
   \sum_{d=137,219}\operatorname{length}\operatorname{Sel}_{p^n}(E_d),
   \qquad
   \sum_{d=3,10001}\operatorname{length}\operatorname{Sel}_{p^n}(E_d)
$$
by R429 (1) and its length equality. The second sum is at least $2n$ by R430 §2, and the first at least $4n$, or $8n$ under failure of G1. Subtracting four times the second column from the first and extracting all three divisors gives (2). This argument allows distinct permutations at distinct primes since the same nonzero integer determinant is being valued. An upper bound separating these two slopes has yet to be obtained.
