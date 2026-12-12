# A nonsplit normalizer at nine and two primitive equations from the true poles

Suppose $E/\mathbf Q$ is non-CM, one sufficiently large prime is nonsurjective, and the representation on $E[9]$ is in the nonsplit normalizer. Let $P=\prod s^{h_s}$ be the product over the nonsurjective primes $s>37$ with their actual normalizer exponents. Write $J=j(E)=t^3$. The following statements concern this same invariant.

**Theorem (proved).** There are coprime integers $a,b$ with $b\ne0$, $e\in\{0,1\}$ and an odd integer $z$ prime to three such that
$$
       D=a^3-3ab^2+b^3=3^e z^P,
       \qquad \operatorname{den}(J)=|z|^{9P}.                         \tag{1}
$$
Every prime $q\mid z$ satisfies $q\equiv\pm1\bmod9$ and is a true pole, so also $q\equiv\pm1\bmod s^{h_s}$ at every large attained power (with signs allowed to vary). For a sufficiently large nonsurjective prime one has $|z|>1$.

Set
$$
 H=a^2-ab+b^2,\qquad G=a^3-6a^2b+3ab^2+b^3.
$$
The integers $x=G/9^e,y=H/3^e,z$ are odd, pairwise coprime, and prime to three. They satisfy
$$
              3^e x^2+3^{1-e} z^{2P}=4y^3 .                         \tag{2}
$$
In either branch $v_3(t)=1$, $t\equiv12\bmod27$, and the actual ternary Cartan field is unramified inert at three. More precisely
$$
  v_3(J-1728)=
    \begin{cases}
       6,&e=0,\\
       7+v_3(a+b)\ge8,&e=1.
    \end{cases}                                                     \tag{3}
$$

## 1. The denominator and the local residues

Use Baran's parametrization as in [R1948 §1](R1948-original-four-nine-finiteness-and-anti-invariant-cubic-class.md). In homogeneous coordinates put
$$
 A_1=a^3+3a^2b-6ab^2+4b^3,\quad
 A_2=a^3+3a^2b+3ab^2+4b^3,\quad
 A_3=5a^3-3a^2b-3ab^2+2b^3.
$$
Then
$$
 t=-3A_1A_2A_3/D^3,\qquad
 t-12=-27(a+b)H^2(a^2+2ab-2b^2)^2/D^3 .                           \tag{4}
$$
The second equality follows by expansion. We may assume $b\ne0$ and $a+b\ne0$ since the respective values $t=-15,12$ give CM invariants. The three resultants $\operatorname{Res}(A_i(X,1),D(X,1))$ all have absolute value $243$. Indeed reducing $A_1,A_2,A_3$ modulo $D$ at $b=1$ gives $3(X^2-X+1),3(X+1)^2,-3(X^2-4X+1)$, respectively. The norms of all three monic quadratic factors in the cubic algebra are $9$ by substitution. As $D$ is prime to $b$, every prime $q\ne3$ of $D$ occurs to order exactly $9v_q(D)$ in the reduced denominator of $J$. Also $D$ is odd: modulo two it equals one at all three nonzero pairs.

Write $r=a+b$. Since
$$
        D=r^3-3br^2+3b^3,\qquad
        H=r^2-3ab,\qquad a^2+2ab-2b^2=r^2-3b^2,
$$
all three factors are units at three if $3\nmid r$, and all three have valuation one if $3\mid r$. In particular $e=v_3(D)$ is zero or one. Formula (4) gives $v_3(t-12)=3$ or $4+v_3(r)$ respectively. Hence $v_3(t)=1$. We have
$$
 B(t)=t^2+12t+144=(t-12)^2+36(t-12)+432,
 \qquad B(t)/27\equiv1\bmod3.
$$
Now $J-1728=(t-12)B(t)$ proves (3). The actual ternary outer character has squareclass $-3B(t)$ by [R1320 §1](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md), a nonsquare unit class at three. This proves the local assertions, including integrality of $J$ at three.

For $q\ne3$ dividing $D$, $a/b$ is a root of $X^3-3X+1$ modulo $q$. If $v+v^{-1}=a/b$ in the algebraic closure, $v^3+v^{-3}=-1$, so $v$ has order nine. Frobenius preserves the unordered pair $v,v^{-1}$, giving $q\equiv\pm1\bmod9$. At every large actual normalizer level, Tate inertia forces $s^{h_s}\mid9v_q(D)$ by the absence of a translation in that normalizer. More explicitly any nontrivial translation has a nontrivial last nilpotent power, while the last Cartan layer contains no nonzero nilpotents. At the pole prime itself the image is full by the Tate criterion, so $s\ne q$. The Tate semisimplification gives the displayed sign condition at $s^{h_s}$: the eigenvalue ratio is $q$ or its inverse, an exterior matrix has trace zero, and for an interior matrix with a primitive rational eigenvector the Cartan action must be scalar. This proves (1) as $P$ is odd and prime to three. As in [the integral small-image calculation](R2119-the-integral-adelic-index-and-the-forced-ternary-row.md), the fixed curve $X_{\rm ns}^+(9)$ has three geometric cusps. Siegel's theorem gives only finitely many integral invariants there, and Serre's open image theorem on a finite non-CM list bounds the possible exceptional primes uniformly in twists. Hence $|z|>1$ in our range.

## 2. The primitive equations

Direct expansion gives
$$
                G^2+3D^2=4H^3 .
$$
If $e=0$, $3\nmid G$ since $G\equiv a+b\bmod3$. If $e=1$, then
$$ G=r^3-9br^2+18b^2r-9b^3 $$
has valuation two. Thus $3\nmid xy$. Divide the identity by $3^{3e}$ to obtain (2). Both $H$ and $G$ are odd, as is seen by reduction on the three primitive pairs. The identity $D=(a+b)H-3ab^2$ and $(H,ab)=1$ show $(y,z)=1$. Equation (2) then gives the other two coprimalities.

If in addition the binary sign field equals the Cartan field at any large exceptional prime, its character is unramified at all true poles. Then every pole order is even, so $|z|$ is a square and the exponent of the corresponding variable in (2) can be taken to be $4P$. This last strengthening also holds if the binary sign equals the ternary Cartan sign, since the pole inertia is projectively trivial modulo three. In that case $\delta=\varepsilon_3$ gives $t-12=-3m^2$ by R1320 and (4) implies $(a+b)D$ is an integer square. These are necessary conditions; the argument does not rule out arbitrary primitive solutions of (2).
