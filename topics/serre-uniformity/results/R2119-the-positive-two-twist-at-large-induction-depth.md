# A locally nonzero Selmer class on the positive dyadic twist

Use the [split Steinberg notation](R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period.md). Let $R=\mathcal O_{F_\lambda}$ with $F=K_f$, $\lambda\mid2$, uniformizer $\varpi$ and ramification index $e$. Work with an abelian variety $A$ in the isogeny class of $f$ with integral coefficient action. Write $A^{(2)}$ for its quadratic twist by the field $\mathbf Q(\sqrt2)$. We assume
$$
                              1/2<s\le1 .
$$
The permutation field must then be $K=\mathbf Q(\Pi)$ with $\Pi^2=-2$ by [the quadratic refinement argument](R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md), §1.

**Theorem.** At some $k\le\lceil es/2\rceil$ the $\varpi^k$-Selmer group of $A^{(2)}$ contains a class whose restriction at two, projected to the period quotient, generates an $R$-module of length at least
$$
                             \lceil e(s-1/2)\rceil .
$$
When $s=1$ there is also a class at $k=1$ whose local period projection is a nonzero multiple of the quadratic character $[2]$. These statements hold without an Eisenstein hypothesis, without a form of the opposite Steinberg sign and without an annulus slope condition. The positive twist can have positive rank, so a nonzero Selmer class here need not yield an element of the Tate–Shafarevich group.

## 1. The off-diagonal component

Use the integral $p$-inertia basis $e_1,e_2$ normalized by the toric vector $z=e_1+e_2$. Enlarge the coefficient ring to a finite extension $S$ as necessary, write $v(2)=1$, $I_b=\{x\in S:v(x)\ge b\}$ and $S_b=S/I_b$. Fix $\eta$ of valuation $s$. For $h\in G_K$ let
$$
                b(h)=\frac{\rho_{21}(h)}{\eta\Theta(h)}
                                   \quad\text{in }S_s .
$$
The diagonal entries are congruent to $\Theta,\Theta^{-1}$ modulo $I_s$, and the off-diagonal entries lie in $I_s$. Thus
$$
              b(hh')=b(h)+\Theta(h)^{-2}b(h')
$$
by matrix multiplication. This uses the lower-left entry of the difference with the characteristic-zero induced representation in its diagonal basis on $G_K$.

Enlarge $S$ to include square roots of lifts of the finitely many values needed. Squaring from $S_{s/2}$ into $S_s$ is additive and injective. Its inverse on these values gives a cocycle with character $\Theta^{-1}$ over $S_{s/2}$. The representation on $T_\lambda A\otimes_R S_{s/2}$ is induced from this character. Indeed the lines on $G_K$ are as stated, and the complementary coset exchanges them. The same holds for the twist since the coefficients are killed by two. Shapiro's lemma, with projection on $e_2$ over $K$, therefore gives a global class $y$ on this module.

At the dyadic place of $K$ one has $\rho_{21}=\chi_{\rm cyc}-k_h-1$, using the upper-right entry $k_h$ in the basis $(z,e_2)$. In the notation of (3), (5) of the split Steinberg calculation, write $A_0\in I_s/I_{2s}$ for its diagonal parameter. We have
$$
        k_h\equiv_{2s}2[\Pi]+(2+A_0)[-1]+2[5].
$$
The restriction of $\Theta$ is unramified with value $-1$ on Frobenius, hence trivial in $S_s$. It follows that the local Shapiro image is
$$
 \boxed{\displaystyle
          y_2=\alpha\bigl([\Pi]+[5]\bigr)+r[-1],
          \qquad \alpha=\sqrt{2/\eta},\qquad r=\sqrt{A_0/\eta}.}      \tag{1}
$$
Brackets on this line denote squareclasses of $K_2=\mathbf Q_2(\Pi)$. The local period quotient in characteristic two is addition of the two coordinates. Thus on cohomology it is corestriction under Shapiro, which sends (1) to $\alpha[2]$ by the norm. In particular this projection has exact $R$-length
$$
            \left\lceil e\left(\frac s2-\frac{1-s}2\right)\right\rceil
                         =\lceil e(s-1/2)\rceil .                   \tag{2}
$$

At the odd primes other than $p$ the class is unramified by its construction, as $K$ is unramified there. At $p$ it vanishes since $b$ is zero on inertia and the module has zero inertia invariants. At infinity it vanishes by induction from the imaginary field $K$. It remains to prove the local Kummer condition at two.

## 2. A twisted torus lift

We use the scalar extensions of the local Kummer conditions as in §3 of the quadratic refinement argument. In the pro-two completion of $\mathbf Q_2^\times$ tensored with $S$, write the period in additive notation
$$
                     q=c_0(-2)+c_1(-1)+c_5(5).
$$
By the period calculation,
$$
                  c_0\equiv_s1,\qquad c_1\equiv_s0,\qquad
                  c_5\equiv_{2s}2 .
$$
In particular $c_5/2$ is integral. Over $L=\mathbf Q_2(\sqrt2)$ take
$$
             t=c_0(\sqrt2)+c_1(1+\sqrt2)+(c_5/2)(5).
$$
Its norm is $q$, so it gives an anti-invariant local point and hence a point on the twist with completed coefficients.

For clarity, in the split toric uniformization over $L$ one first takes the pro-two completions of the period lattice, torus points and abelian variety points. The exact sequence is preserved since the period valuations have full rank and the torus units are compact. One can then take the coefficient component and tensor with $S$, which is flat. Invariants of the twisted action on completed abelian variety points give the completion of the twisted rational points, since the compact local group is the product of its pro-two part and a finite odd group. The equality of norms suffices because $q$ is the image of the chosen period generator. Taking Kummer classes at two and passing to $S_{s/2}$ consequently gives the local Kummer condition for $t$.

We compute the $e_2$-projection over $K_2$ of this class up to multiples of $[-1]$. The toric vector projects to one. If $g\in G_{K_2}$ and $\delta(g)$ is its sign on $\sqrt2$, a half of a lift $t$ gives the ratio
$$
                \frac{g(\sqrt t)^{\delta(g)}}{\sqrt t}
                    (\sqrt q)^{(1-\delta(g))/2}.                  \tag{3}
$$
This is the toric part, using $\sqrt q$ for the half-period. The removed half-period has coefficient $(1-\delta(g))/2$, which on $G_{K_2}$ is $[-1]$ because $-2$ is a square. Thus projecting the period part to $e_2$ or changing the choice of half-period only changes a multiple of $[-1]$. Formula (3) is read first for ordinary multiplicative generators, then extended linearly in the coefficients. Equivalently each generator with norm $q_i$ is calculated with its own square root of $q_i$, and combining the roots gives the chosen half-period up to toric two-torsion. These formulas pass to the completions by the Kummer maps at finite level.

For $t_i=\sqrt2$ choose $\sqrt{q_i}=\Pi=i\sqrt2$. On $G_{K_2}$ the sign in (3) is $[\Pi]+[-1]$. Indeed write $\sqrt\Pi=\sqrt{t_i}\,\zeta_8$ with $\zeta_8^2=i$ and $\zeta_8+\zeta_8^{-1}=\sqrt2$. Elements fixing $\sqrt2$ also fix $\zeta_8$ there. An element changing $\sqrt2$ sends $\zeta_8$ to $\zeta_8^3$. With $\epsilon=g(\sqrt{t_i})/\sqrt{t_i}=\pm i$ in this case, (3) is $i/\epsilon$ whereas $g(\sqrt\Pi)/\sqrt\Pi=i\epsilon$. For $t_i=5$ choose the half-period $5$ and (3) gives $[5]$. The term from $1+\sqrt2$ has coefficient zero in $S_{s/2}$.

Consequently the Shapiro image of the local Kummer class of $t$ is
$$
                c_0[\Pi]+(c_5/2)[5]\pmod{S_{s/2}[-1]} .
$$
Multiplication by $\alpha$ gives the nonrational part and the $[5]$ term of (1), since
$$
          v(\alpha)+v(c_5/2-1)\ \ge\ (1-s)/2+2s-1\ \ge\ s/2 .
$$
All multiples of $[-1]$ are themselves allowed. Indeed $-1$ is the norm of $1+\sqrt2$, and corestricting the toric Kummer class over $L$ gives this rational toric class for the twist. Here the twisting sign is trivial on the torsion coefficients. This proves (1) is Kummer.

## 3. Descent of the coefficient bound

As an $R$-module $S_{s/2}$ is a direct sum of cyclic modules $R/\varpi^{k_i}$ with $k_i\le\lceil es/2\rceil$. Each projection of $y$ is Selmer for the twist by the preceding calculation and the good-prime Kummer condition. The annihilator of the tuple of period projections is the intersection of their annihilators. Thus (2) is attained on some component, proving the length assertion. For $s=1$, take $\eta=2$ and reduce the construction directly to the residue field of $S$. The period projection is $[2]$ in the normalized basis. Changing back to an $R$-basis of the period line multiplies this by a nonzero residue scalar. Projecting by a linear functional over $R/\varpi$ nonzero on that scalar gives the last assertion.
