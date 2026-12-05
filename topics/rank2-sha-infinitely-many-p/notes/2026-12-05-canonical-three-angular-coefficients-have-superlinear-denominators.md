# A superlinear denominator subsequence for the complete first angular coefficient

Let $p$ vary over sufficiently large good split primes of $E:y^2=x^3+17$. Put $e=p-1$, $g_n=[w^n]g(w)$ and $C_n=[w^n]t(w)$ in the Abelian parameter $w$, with $C_1=1$. The positive linearizer satisfies $W(w)=\sum_{d\ge0}C_{1+de}w^{1+de}$. Define the rational number
$$
 I_p=[W^{3e}]\big(g(w(W))\,dw/dW\big).
$$
The two-Hermite-centres calculation identifies its reduction at $p$ with $C_2^{\rm tr}/(2\pi^3)\bmod\mathfrak p$, the true first valuation digit, where $C_2^{\rm tr}$ denotes the second derivative trace. For a rational number $x$, let $\operatorname{den}(x)$ be its positive reduced denominator. Then
$$
 \limsup_{\substack{p\to\infty\\p\ {\rm split}}}
 \frac{\log\operatorname{den}(I_p)}{p}=+\infty .
$$
This is a statement about this characteristic-zero representative of the complete first coefficient.

The substitution in the formal residue gives $I_p=\operatorname{Res}_{w=0} g(w)W(w)^{-3e-1}dw$. Since $g_0=0$,
$$
 I_p=g_{3e}-(3e+1)C_p g_{2e}
 +\left(\binom{-3e-1}{2}C_p^2-(3e+1)C_{2e+1}\right)g_e .
$$
Write $G_n=D^ng(O)$ and $T_n=D^nt(O)$. All these values are integral at every good prime outside a fixed finite set, since the two functions and $D$ are integral on the formal disk. Multiplication by $(3e)!$ gives $G_{3e}$ plus three correction terms. Each contains $\binom{3e}{e}$. After removing this common factor the respective factorial multipliers, prior to the displayed integer coefficients, are $1/p$, $\binom{2e}{e}/p^2$ and $1/(2e+1)$. This uses $p=e+1$, and all remaining factors are $G_e,G_{2e},T_p,T_{2e+1}$ or their products.

Fix finitely many sufficiently large good split primes $q>3$ with no $q$ dividing another $q'-1$. For each $q$ fix its ordinary CM place. By R1142 the actual tame-trivial Mellin value $\mathcal M_q(-1)$ is nonzero. The function $\mathcal M_q(k)=\int\langle x\rangle^k d\mu_q^\times$ is continuous for $k\in\mathbb Z_q$, by boundedness of the measure and the uniformly convergent exponential expansion on the unit group. There exist an integer $a_q\ge1$ and a finite integer $b_q=v_q\mathcal M_q(-1)$ such that $k\equiv-1\bmod q^{a_q}$ gives $v_q\mathcal M_q(k)=b_q$. When $q-1\mid e$, the original integral comparison of R1142 gives
$$
 \mathcal M_q(3e)=\mathfrak b_q^{-3e}(1-\pi_q^{3e+1}/q)\,G_{3e},
$$
where $\mathfrak b_q$ is the unit formal period at $q$, and the Euler factor is a unit since $3e>0$. Thus $v_q G_{3e}=b_q$ whenever also $3e\equiv-1\bmod q^{a_q}$.

Impose that last congruence for each selected $q$, and choose the next $L_q>b_q$ base-$q$ digits of $e$ all equal to $q-1$. Each such digit of $2e$ is at least $q-2$, regardless of the incoming carry. In adding $e$ and $2e$, every one of these positions contributes a carry. Kummer's carry formula follows here by subtracting the three instances of Legendre's factorial valuation formula, equivalently by summing the carries. Hence $v_q\binom{3e}{e}\ge L_q$. The low congruence makes $p=e+1$ and $2e+1$ units at $q$. All three factorial-scaled correction terms are therefore divisible by $q^{b_q+1}$, while the leading term has valuation exactly $b_q$. Hence
$$
 v_q(I_p)=b_q-v_q((3e)!)
$$
at every selected $q$.

All these digit conditions are compatible with $e\equiv0\bmod\operatorname{lcm}(6,\{q-1\})$. Indeed no selected $q$ divides that lower modulus. The combined class for $p=e+1$ is a reduced residue class: it equals one at primes dividing the lower modulus and is a unit at each selected $q$. Dirichlet's theorem gives arbitrarily large primes $p$ in the class, all split in $K$. For this fixed finite set of $q$, the factorial valuation then gives
$$
 \liminf_{\substack{p\to\infty\\ p\ {\rm in\ this\ class}}}
 \frac{\log\operatorname{den}(I_p)}{p}
 \ge 3\sum_q\frac{\log q}{q-1}.
$$

These compatible sets have arbitrarily large weight. Take all allowed split primes in $[Y^{2/3},Y]$ and join $q<q'$ if $q\mid q'-1$. No vertex has two smaller neighbours, since their product would exceed $Y$. The resulting graph is a forest (the largest vertex in any cycle would have two smaller neighbours). One of the two colour classes has at least half the total weight and is independent. Partial summation of the prime number theorem in the class $1\bmod6$ gives total weight asymptotic to $(\log Y)/6$. Letting $Y$ tend to infinity proves the asserted limsup. No lower bound on all possible congruent representatives or on the denominator of an arbitrary horizontal determinant follows.

## Sources

- [R1142, The original fourth digit is a ramified elliptic-unit logarithm](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md), for the nonzero Mellin value, the actual measure and the Euler normalization.
- [Two positive weights and the four blocks of the positive tame coordinate](2026-12-05-positive-mellin-weights-and-four-tame-blocks.md), for the exact positive angular linearizer.
- [The two Hermite centres for the original derivative traces](2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md), for the first-digit identification of $I_p$.