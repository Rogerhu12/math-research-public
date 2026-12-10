# The centered two-prime Dirichlet sum and its physical odd character lattice

Use the degree-ninety target $C=s_{225}$ and the reference $V=a_{5625}/a_{5625}(0)$. For a sufficiently large good inert prime $p$, let $w_p(t)$ be the coefficient at $t\in\mathbf F_p$ of the actual target-reference signed polynomial $a_p$ at the first layer, with the inverse wild label $t=-j$. Each coefficient includes all $p+1$ tame directions of the original sphere and the original old tensor. Its origin sum is zero. Let $b_p$ be the reference-reference polynomial, of mass $p+1$. The two polynomials have coefficients in the fixed old localized integer ring in $K=\mathbf Q(\sqrt{-3})$. Their ratio on primitive roots is the bounded angular ratio $F_p$. We use the normalizations of [the axial interpolant, equations (1) and (3)](2026-12-10-a-short-degree-projective-interpolant-for-all-the-physical-one-prime-faces.md).

## An exact two-prime sum in the original spatial coefficients

For a finite set of distinct study primes, all at depth one, put $D=\prod_p\Phi_p$, $N=\prod_p p$ and $d=\deg D=\sum_p(p-1)$. Change the rigid projective representative at every primitive face by the same multiplier $X^{d/2}$, on *both* target and reference. Concretely use $a_p^*=X^{d/2}a_p$ and $b_p^*=X^{d/2}b_p-\Phi_p$. Their masses are zero and one. Form the degree-$\le d$ interpolant $G=A/B$ from the two integral Chinese remainders of $a_p^*/(X-1)$ and $(b_p^*-1)/(X-1)$, as in the linked construction. It has $A(1)=0$, $B(1)=1$ and $G(1+Y)-F_p(Y)\in Y\Phi_p(1+Y)\mathcal O_{K,p}[[Y]]$ at every study prime. It uses precisely the same physical quotients in every prescribed face.

Take first a pair $p,q$. For $x\in\mathbf F_p$ let $[x]_p$ denote its representative between $-(p-1)/2$ and $(p-1)/2$. The following is an identity in $K$:
$$
 \frac{G'(1)}{pq}=\mathcal T_p(q)+\mathcal T_q(p),\qquad
 \mathcal T_p(q)=\frac1p\sum_{t\in\mathbf F_p}[t/q]_p\,w_p(t).
 \tag{1}
$$
No new lift of the toric test vector appears here. The multiplier centers the interpolation kernel, and the same choice on the two members of each projective pair keeps the reference quotient exact. In the Lagrange expression divided by $pq$, the coefficient of $a_p(z)$ at $z^p=1$, $z\ne1$, is
$$
 \frac1p \frac{z^{1+d/2}}{1-z^q}
                  =\frac1p\frac{z^{q/2}}{1-z^q}.
$$
Here half an exponent at a $p$th root denotes the inverse of two modulo $p$. For primitive $\zeta$ the sum $\sum_{a=1}^{p-1}\zeta^{a\ell}/(1-\zeta^a)$ is $\ell-(p+1)/2$ for $1\le\ell\le p$. Pairing $a$ and $-a$ gives the result at $\ell=p$, and taking successive differences proves the formula throughout. Substitute $a_p(z)=\sum_t w_p(t)z^t$ and replace $z^q$ by $z$. This gives (1), including its sign.

Only the odd part $(w_p(t)-w_p(-t))/2$ occurs. Reality of the two rigidified sections gives $\overline{w_p(t)}=w_p(-t)$, by conjugating the norm-one direction and absorbing the change of the Teichmüller base in the full tame sum. In particular each summand $\mathcal T_p(q)$ is in $\sqrt{-3}\,\mathbf Q$. Its exact fractional part at $p$ satisfies
$$
                   p\mathcal T_p(q)\equiv q^{-1} F_p'(0)\pmod p .
 \tag{2}
$$
Indeed $(a_p/b_p)'(1)=a_p'(1)/(p+1)$, congruent to $F_p'(0)$ modulo $p$ by distinguished division at $1$ and the primitive roots. Reduction of the centered representatives in (1) gives the result. This keeps the whole original signed row before extracting the residue.

## The auxiliary prime operator and its integral cost

As $q$ ranges over inert primes prime to the old level and $p$, every $q\bmod p$ occurs, by Dirichlet's theorem in simultaneous prime-to-$p$ and mod-$p$ classes. The action on the $p$ component of (1) is consequently the full rational operator on functions on $\mathbf F_p^\times$ with matrix $[t/q]_p/p$. The $q$ component in (1) remains present. This action concerns the auxiliary prime residues, independently of the norm-one tame group of order $p+1$ already summed in $w_p$.

For a multiplicative character $\chi$ the eigenvalue on the vector $w(t)=\chi(t)$ is zero when $\chi$ is even. For an odd character it is exactly
$$
      \lambda_\chi=(\chi(2)^{-1}-1)B_{1,\chi},\qquad
      B_{1,\chi}=\frac1p\sum_{a=1}^{p-1}a\chi(a).                 \tag{3}
$$
To verify (3), use $[a]_p=a-p\,1_{a>p/2}$. The permutation by two gives $\chi(2)^{-1}\sum a\chi(a)=2\sum a\chi(a)-p\sum_{a>p/2}\chi(a)$. This proves the formula without choosing a compatible root for any Gauss sum. Kummer's class number formula $h_p^-=2p\prod_{\chi\ {\rm odd}}(-B_{1,\chi}/2)$ shows that all these Bernoulli factors are nonzero. Here $h_p^-$ is the class number of the prime cyclotomic field divided by the class number of its maximal real subfield. [Agoh, equation (1.2)](https://doi.org/10.13164/ma.2012.01).

The kernel on the odd subspace thus consists exactly of the characters trivial on $2$. When $-1\in\langle2\rangle$ the auxiliary operator recovers the complete odd spatial row in characteristic zero. This includes all sufficiently large study primes $p\equiv5,11\bmod24$, since two is a quadratic nonresidue there. Its integral cost is also explicit. At $p$, all the $(p-1)$st roots of unity exist in $\mathbf Z_p$, and the character and inverse character tables are integral inverse bases because $p-1$ is a unit. In this basis every odd nonzero channel has lattice exponent $v_p(B_{1,\chi})$. For the Teichmüller character $\omega$ the single exceptional exponent is $-1$ at $\chi=\omega^{-1}$. In fact the reduction of $p B_{1,\omega^j}$ is the finite sum of $(j+1)$st powers of all nonzero residues. It is $-1$ at $j=-1$ and zero otherwise. If $-1\in\langle2\rangle$, the total length of the positive elementary divisors on this square odd lattice is exactly $v_p(h_p^-)$, by (3) and the same class number formula. In particular, at a regular prime in these residue classes the complete list consists of one $p^{-1}$ and $(p-3)/2$ units. The table is a lattice calculation for the actual operator applied to $w_p$ and does not require the actual row to have a nonzero projection in every channel. Equation (2) reads its one possible denominator. The other odd components can remain nonzero when that denominator cancels.

## A dense window with critical leading height

For study primes $P\subset [Y,2Y]$ put $r=|P|$. The centered representative satisfies, at either archimedean embedding,
$$
  \log\max(1,|G'(1)|)
      \le \log N+O_{C,V}\big(\log(2Y)+r\log(2+Y/r)\big).           \tag{4}
$$
To prove this, in the Lagrange formula for $G'(1)/N$ fix $z=\exp(2\pi i a/p)$, $p\in P$, and put $R=r-1$. Apart from $p^{-1}z\,a_p(z)/(1-z)$ and phases of absolute value one, the weight is $\prod_{q\ne p}(1-z)/(1-z^q)$. The residue $aq\bmod p$ takes each value at most twice because the distinct $q$ belong to an interval of length at most $p$. Hence any positive centered absolute residue occurs at most four times. Its $k$th smallest value is at least $k/4$, and $|1-z^q|\ge 4|[aq]_p|/p$. The product of the cross-factor absolute values is therefore at most $(2p)^R/R!$. The original coefficient norm is $O_{C,V}(p(p+1))$, and $|1-z|^{-1}\le p/4$. Sum over the roots and over $p$, and use the elementary factorial lower bound to obtain (4). For $r\asymp Y/\log Y$ the additive error in (4) is $o(\log N)$. The same bound holds with the uncentered phases.

Each derivative in (4) has the fixed physical old denominator, since it equals $A'(1)$ with $B(1)=1$. At bad primes (2), or the all-prime congruence before (1), requires divisibility by the study primes themselves. Bound (4) still carries the full $\log N$ leading term. The separate two summands of (1) and the exact positive elementary divisors in (3) describe what the auxiliary averaging can retain without forcing a nonzero augmentation derivative as $p$ varies.