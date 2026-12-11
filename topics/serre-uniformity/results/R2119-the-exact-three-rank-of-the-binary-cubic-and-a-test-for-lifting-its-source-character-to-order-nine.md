# The exact three-rank of the binary cubic and a test for lifting its source character to order nine

Retain $F,K,M,c,D,t,u_i,\gamma,j,f$ and the hypotheses of [the sixth-root calculation](R2119-the-cubic-source-character-and-the-sixth-roots-of-the-binary-units-on-the-odd-line.md). In particular
$$
    D=1-c^3,\qquad t=\sqrt[3]D,\qquad F=\mathbf Q(t),\qquad
    K=F M,\qquad M=\mathbf Q(\omega),\qquad u_i=c+\omega^i t .
$$
Write $\sigma t=\omega t$ over $M$, and let $\tau$ be complex conjugation. Class groups are ordinary. For an abelian group $A$ use $A[3]$ for the kernel of multiplication by three.

Form the sets
$$
 \begin{aligned}
  T&=\{\ell\ne3:3\nmid v_\ell D\}
          \ \cup\ \{3:\ D\notin\mathbf Q_3^{\times3}\},\\
  S&=\{q\in T:q\equiv1\bmod3\},\qquad n=|T|-1,\quad s=|S|.
 \end{aligned}
$$
These are respectively the totally ramified rational primes of $F$ and the ones split in $M$. This follows by the pure cubic local criterion, including §4 of the sixth-root calculation at three. In particular $2\in T$. Also $S$ contains the nonempty set
$$
          \mathcal C=\{q\ne3:3\nmid v_q(c^2+c+1)\}.
$$

Use $W=\mathbf F_3^T$ and $\mathbf d=(v_\ell D\bmod3)_{\ell\in T}$. For $a\in W$ write $\alpha(a)=\prod_{\ell\in T}\ell^{a_\ell}$ in rational cube classes. Use the hyperplane
$$
      W_0=\{a\in W:\ [\alpha(a)]_3\in\langle[D]_3\rangle\}
$$
in the rational three-adic cube quotient. Indeed when $3\in T$, the classes of $2,3$ span that quotient and $[D]_3\ne0$. When $3\notin T$, the image consists of all unit classes and $[D]_3=0$. In either case $\mathbf d\in W_0$, since $\alpha(\mathbf d)$ has class $D$.

For $q\in S$ choose a prime of $M$ over $q$ and use the exponent $\ell_q$ relative to $\omega$ of the cubic residue symbol there. Define $B:W\to\mathbf F_3^S$ by
$$
          B_{q,\ell}=\ell_q(\ell)\quad (\ell\ne q),\qquad
                 B\mathbf d=0                                    \tag{1}
$$
which fixes each diagonal entry since $d_q\ne0$.

**Theorem.** One has
$$
 \boxed{\quad h(K)=h(F)^2/3,\qquad
      \dim_{\mathbf F_3}\operatorname{Cl}(F)[3]
                       =n+s-1-\operatorname{rank}(B|_{W_0}).\quad} \tag{2}
$$
The unique prime ideals over $T$ generate an $n$-dimensional subgroup $G$ in $\operatorname{Cl}(F)[3]$, with the single relation up to scalars coming from $(t)$.

Suppose now $f=0$ in the sixth-root calculation. The nontrivial ordinary cubic character $\varphi$ supplied by $\gamma$ there annihilates $G$. In particular $2\cdot3^{n+1}\mid h(F)$. There is the exact criterion
$$
 \boxed{\quad
 \varphi\text{ lifts to an ordinary character of order nine on }F
     \quad\Longleftrightarrow\quad
             \big(\ell_q(2^j c)\big)_{q\in S}\in B(W_0).\quad}       \tag{3}
$$
Here lifting means reduction from $\mathbf Z/9$ to $\mathbf Z/3$, with no extra ramifications allowed. The choice of primes over the split $q$ changes matching row signs in (1) and (3).

For example when $s=1$ the lift always exists in the case $f=0$. There is also a sufficient condition allowing arbitrary additional split primes on $c-1$. If $v_3(c-1)\ge4$ and $\mathcal C$ consists of a single prime then the lift exists.

## 1. The two conjugate units

By the actual cubic unit theorem used in the sixth-root calculation, $u_0^{-1}$ is a positive fundamental unit of $F$. We claim that $u_0,u_1$ give a basis of $\mathcal O_K^\times$ modulo roots of unity. Here $\mu_K=\mu_6$ since the abelian subfields of the $S_3$ field $K$ lie in $M$. Use the logarithms of complex absolute values at the three places indexed by $1,\sigma,\sigma^2$. Those of $u_0$ are $(-R_F,R_F/2,R_F/2)$ with $R_F$ the ordinary regulator, and those of $u_1$ are obtained by rotation. They give a real basis of the logarithmic plane.

For a unit $x$ let $a,b$ be its coordinates in this basis. The unit $x\tau(x)$ in $F$ has logarithm vector $2a-b$ times the first basis element, since $\tau$ exchanges $u_1,u_2$ and $u_0u_1u_2=1$. Thus $2a-b$ is integral. The analogous reflection fixing $u_1$ gives $2b-a$ integral. If either $a,b$ fails to be integral, their pair modulo integers equals $\pm(1/3,-1/3)$. After adjustment by units in our proposed basis and inversion if necessary this would make $u_1/u_0$ a cube times a root of unity in $K$.

This is impossible. By (2) of the sixth-root calculation, the class of $u_1/u_0$ equals that of $\gamma$. At a prime pair of $M$ over any $q\in\mathcal C$, its representative $\gamma$ has opposite nonzero valuations modulo three. A root of unity times any power of $D$ has equal valuations there. These account for every possible root-of-unity class on extension to $K$, by the Kummer kernel of $K/M$. This proves the basis assertion.

Consequently $R_K=3R_F^2$, by the two-by-two determinant of the doubled complex logarithms. The zeta identity
$$
              \zeta_K(s)=\zeta_M(s)\zeta_F(s)^2/\zeta_{\mathbf Q}(s)^2
$$
follows from the regular representation of $S_3$, the sum of the trivial and sign characters and two copies of the standard representation, by the two permutation representations on the quadratic and cubic subfields. The class number formula at zero gives $h(K)R_K=h(F)^2R_F^2$ since $h(M)=1$, the root counts for $K,M$ agree, and those for $F,\mathbf Q$ agree. This proves the first equality of (2).

## 2. The classes fixed by rotation

Write $A$ for the three-primary part of $\operatorname{Cl}(K)$ in additive notation, $X,Y$ its plus and minus groups under $\tau$. Extension of ideals identifies the three-primary group of $F$ with $X$, since the two compositions with norm are multiplication by two and $1+\tau$, respectively. Thus $|X|/|Y|=3$ by §1. Set
$$
                 \Pi=\sigma-\sigma^{-1}.
$$
This operator switches $X,Y$, its kernel is the rotation-fixed subgroup, and $\Pi^2=-3$ on $A$ since $1+\sigma+\sigma^2$ factors through the trivial class group of $M$.

Every rotation-fixed class has a rotation-invariant ideal representative. In fact if $\sigma\mathfrak a/\mathfrak a=(x)$ then $N_{K/M}x$ is a unit in $M$. It reduces to one at the unique prime of $M$ over two, since $K/M$ is totally ramified there, $x$ is a local unit there and the residue field has order four. Thus the norm is $\pm1$. Changing the sign of $x$ if needed and applying Hilbert 90 gives $x=\sigma y/y$, so $\mathfrak a/(y)$ works.

Modulo extensions of ideals from $M$, invariant ideals give one independent factor of order three per ramified prime of $M$ in $K$. Indeed unramified prime orbits contribute the extended ideals, while at total ramification the cube of the prime is extended. The ramified primes are those over $T$. To pass to classes we need the invariant principal ideals. In the notation of §2 of the sixth-root calculation put
$$
               \beta=1+u_1+u_0u_1,\qquad \sigma\beta/\beta=u_2 .
$$
The only relations are generated by $(t)$ and $(\beta)$. For if $(x)$ is invariant, $\sigma x/x$ is a unit of relative norm one. By §1 this is a product of powers of $\omega,u_0,u_1$, since the sign $-1$ has norm $-1$. Modulo units of the form $\sigma z/z$ for a unit $z$, all three $u_i$ have the same class. Since $\sigma t/t=\omega$, dividing $x$ by a power of $t$, a power of $\beta$ and a unit therefore gives an element of $M^\times$.

The relation from $(t)$ is in the plus space, nonzero by the prime over two. The relation from $(\beta)$ has nonzero minus part. In fact
$$
           \beta^3=\gamma(u_1/u_2)\big((1-\omega)(c-\omega^2)\big)^3.
$$
At the two primes over any $q\in\mathcal C$, the valuations of $\beta$ modulo three are the two opposite valuations of $\gamma$ in $M$, by total ramification. Thus the two relations are independent. Their span is stable under $\tau$ and has one dimension of each sign. The plus and minus dimensions before the relations were $|T|,s$, since only the split pairs are exchanged. Consequently
$$
          X[\Pi]=G,\quad \dim X[\Pi]=n,\qquad
                            \dim Y[\Pi]=s-1 .                      \tag{4}
$$
For the first assertion the plus generators are the extended unique primes from $F$ over $T$, up to a factor of two at a place ramifying in $K/F$. A factor of two does not change their span. This proves the assertion on $G$.

## 3. All the needed minus characters and the three-rank

For $a\in W_0$ the Kummer extension of $K$ from $\alpha(a)$ is unramified everywhere. At three the radicand is a local cube by the definition of $W_0$, and away from three its valuations in $K$ are divisible by three by total ramification. Its additive Kummer character $\chi_{\alpha(a)}$ on $A$ is negated by $\tau$, since the radical is rational and $\tau$ inverts $\omega$. It kills $\Pi A$ since the radical belongs to $M$. We use arithmetic Frobenius with exponents relative to $\omega$.

These characters span the full dual of $Y/\Pi X$. Indeed this quotient is elementary abelian by $\Pi^2=-3$, and
$$
                |Y/\Pi X|=|Y|\cdot |X[\Pi]|/|X|=3^{n-1}.
$$
On the other hand $\dim W_0=n$ and the kernel of the Kummer characters there is exactly $\langle\mathbf d\rangle$ by the Kummer kernel over $M$ and injectivity of rational cube classes over a quadratic field. Since the characters vanish on $X$, restricting to $Y$ loses none of them.

For $q\in S$, let $\mathfrak Q$ be the unique prime in $K$ over the chosen prime of $M$. Put $\delta_q=[\mathfrak Q]-[\tau\mathfrak Q]$. These span $Y[\Pi]$ by §2. For the character corresponding to $a\in W_0$ we have
$$
                  \chi_{\alpha(a)}(\delta_q)=2(Ba)_q .             \tag{5}
$$
Indeed at $q$ multiply $\alpha(a)$ by a power of $D$ to remove its valuation modulo three. One can then remove a rational cube to make it a unit. Its exponent is the sum of the off-diagonal terms from (1) with the adjusted coordinates. This is exactly $(Ba)_q$ since $B\mathbf d=0$. The sign reverses for the other prime. In particular the rank of the map $Y[\Pi]\longrightarrow Y/\Pi X$ is the rank of $B|_{W_0}$, by evaluation on its full dual.

Now $\Pi$ maps $X[3]$ onto $Y[\Pi]\cap\Pi X$, with kernel $X[\Pi]$, since $\Pi^2=-3$. This proves the second equality of (2) by (4).

## 4. The actual lift

In the cases $f=0$, one has $c\equiv1\bmod9$. The source character $\varphi$ of the sixth-root calculation has no conductor at three, so its restriction to $F$ gives exactly the nontrivial unramified cubic character there. In $K$ its base change is $\chi_\gamma$. Also $b=2^j u_0$ gives an everywhere unramified Kummer character $\chi_b$ of $K$ by that calculation. For every class $a$ of $K$ the Kummer formula (2) there gives
$$
              \chi_b(\Pi a)=\chi_{\sigma^{-1}b/(\sigma b)}(a)
                            =\chi_\gamma(a).
$$
The first identity uses $\sigma\omega=\omega$ and conjugation of Frobenius. On the image of the class group of $F$ the right side is twice the value of $\varphi$, by norm after extension. Hence $\varphi$ annihilates $G=X[\Pi]$. This proves $3^{n+1}\mid h(F)$, and the factor two is given by the sixth-root calculation.

An additive character to $\mathbf Z/3$ of a finite abelian group lifts to $\mathbf Z/9$ exactly when it kills the subgroup killed by three, by the cyclic factor decomposition. Since $\varphi$ is nonzero, any lift has exact order nine. Thus a lift exists exactly when $\chi_b$ kills $\Pi X[3]=Y[\Pi]\cap\Pi X$. This says that its restriction to $Y[\Pi]$ factors through the image in $Y/\Pi X$. Every character of this image extends by linear algebra to the full quotient. By §3 the condition is therefore equivalent to agreement with one $\chi_{\alpha(a)}$, $a\in W_0$, on all the $\delta_q$. Since $b$ is fixed by $\tau$ and reduces to $2^j c$ at the chosen prime,
$$
                     \chi_b(\delta_q)=2\ell_q(2^j c).
$$
Comparison with (5) proves (3).

When $s=1$, $Y[\Pi]=0$ by (4), so the lifting condition holds. Finally, when $v_3(c-1)\ge4$ we have $j=0$ and $(c^2+c+1)/3=1\bmod9$. If $\mathcal C=\{q\}$, removing cubes shows $q^{v_q(c^2+c+1)}=\pm1\bmod9$. Since $q=1\bmod3$ and the exponent is prime to three, $q=1\bmod9$. Thus $c$, which has order three modulo $q$, is a cube there. At every remaining prime in $S$ it reduces to one. The vector on the right of (3) is consequently zero, as asserted.
