# The genuine connected period centers the opposite moments and its Frobenius depth gives the exact radius and factorial denominators

At a sufficiently large ordinary mark $\pi$ of $A:y^2=x^3+225$, take the genuine opposite measure $\mu$, $\eta=\omega$, $z(x)=\log_{1+p}\langle x\rangle$, and the nonzero mass $I_0=\int\eta\,d\mu$ of the [original torsion-center integral](2026-12-13-nonzero-continuous-logarithmic-moments-of-the-original-opposite-integral-at-the-torsion-center-and-bounded-valuation-on-moving-primitive-wild-layers.md). All its logarithms belong to the completed maximal unramified field $U=\widehat{\mathbf Q_p^{\mathrm{ur}}}$. Write
$$
 W(X)=\int\eta(x)(1+X)^{z(x)}\,d\mu(x),\qquad
 u=\frac{1}{I_0}\int\eta(x)z(x)\,d\mu(x) .
$$
Use the actual connected ordinary trivialization $\iota:\widehat{\mathbf G}_m\to\widehat A$ with $\iota^*\omega_A=\Omega_p\,d\log(1+X)$, $\Omega_p\in\mathcal O_U^\times$. The Iwasawa logarithm kills Teichmüller units. Put
$$
 v=\frac{\log_p\Omega_p}{\log_p(1+p)},\qquad
 V(X)=(1+X)^{-v}W(X).
$$
Then $u-v$ and every coefficient of $V$ belong to one finite unramified extension of $\mathbf Q_p$. In contrast $u,\Omega_p$ are algebraically independent over $\overline{\mathbf Q}_p$. The two statements distinguish the actual logarithmic period correction from any rational expression in the positive powers of the same connected period.

Let $q_p$ be the arithmetic $p$-Frobenius eigenvalue on the étale Tate module of $A$ in the marking under consideration. Write
$$
 h=v_p\big(\log_{1+p}\langle q_p\rangle\big),\qquad
 m_0=\inf_{i\ge0}v_p([X^i]W),\qquad D=v_p(I_0)-m_0 .
$$
These are finite integers with $h,D\ge0$. The first is $v_p(q_p^{p-1}-1)-1$. One has the exact identities
$$
 \operatorname{radius}(V)=p^{-1/(p^h(p-1))},\qquad
 v_p([X^n]V)=v_p(I_0)-v_p((n/p^h)!)
          \quad\text{if } v_p(n)>h+D.                                \tag{1}
$$
In particular $V$ cannot agree with the bounded native ordinary Mellin series multiplied or divided by a nonzero function meromorphic on the open unit disk. The centered **ordinary power moments**
$$
 H_n=\int\eta(x)(z(x)-v)^n\,d\mu(x)
$$
are nonzero for every positive $n$ divisible by a suitable fixed integer. There exist $0\le s_0\le h$, $b_0\ge0$, $c_0\in\mathbf Z$ such that on this entire progression
$$
                  v_p(H_n)=s_0 n+b_0v_p(n)+c_0.                      \tag{2}
$$
There is always some nonzero $H_n$ in the explicit finite range
$$
             1\le n\le p^h\min\{m\ge 1:v_p(m!)>D\}.                 \tag{3}
$$
All the centers in these assertions use the same connected period as the original elliptic source.

## The two Frobenius actions

Lift arithmetic Frobenius $\phi$ of the maximal unramified extension of $\mathbf Q_p$ to act trivially on $\mu_{p^\infty}$, using total ramification of the latter tower. The Weil pairing implies that its action on the connected Tate module is $q_p^{-1}$. An automorphism of $\widehat{\mathbf G}_m$ over $\mathcal O_U$ is determined by its action on the Tate module, so $\phi(\iota)=\iota\circ[q_p^{-1}]$ and $\phi\Omega_p=q_p^{-1}\Omega_p$. Hence
$$
               \phi v-v=-a,\qquad a=\log_{1+p}\langle q_p\rangle .
$$
The integer $h=v_p(a)$ is finite since $q_p$ is a CM Weil number of complex absolute value $\sqrt p$, so it is not torsion. For every $s\ge1$ the $\phi$-fixed elements of $\mathcal O_U/p^s$ are $\mathbf Z/p^s$, by the Witt coordinates. Consequently
$$
                    \max_{c\in\mathbf Z_p}v_p(v-c)=h .
$$
If $c$ achieves this maximum, the residue of $(v-c)/p^h$ satisfies $Y^p-Y=-\overline{a/p^h}$ and has exact degree $p$ over $\mathbf F_p$, since the right side is a nonzero prime-field constant. Also $v\in\mathcal O_U$ because the logarithm of every unramified unit is in $p\mathcal O_U$.

Choose a positive ordinary integer $d$ such that $\sigma=\phi^d$ fixes the old residue field of definition and the tame factor of the étale label. On this axis it multiplies $x$ by $q_p^d$. Reindexing the actual measure gives $\sigma W(X)=(1+X)^{-da}W(X)$ and $\sigma u-u=-da$. The transformation of $v$ gives both $\sigma V=V$ and $\sigma(u-v)=u-v$. The $\sigma$-fixed subfield of $U$ is the unramified degree-$d$ extension, again by the Witt digits. In particular $u$ is transcendental over $\mathbf Q_p$ because its iterates under $\sigma$ are distinct. Suppose there is a nonzero relation $\sum_i P_i(u)\Omega_p^i=0$ with polynomial coefficients over $\overline{\mathbf Q}_p$. Increase $d$ by a finite integer factor so that the chosen lift of $\sigma$ fixes the finite set of coefficients. Its iterates give exponential-polynomial sequences in the integer iterate $n$, with distinct nonzero bases $q_p^{-di}$ and polynomials $P_i(u-nda)\Omega_p^i$. Such sequences are linearly independent by successive applications of the shift minus each base. This forces every $P_i$ to vanish, which proves the asserted algebraic independence.

## Exact denominators on a complete congruence class

Put $A_n=\binom{-v}{n}$. Since $v$ is not an ordinary integer, all are nonzero. If $p^h\mid n$, counting the factors in the numerator divisible by $p^s$ for $1\le s\le h$ gives exactly $n/p^s$ factors; no numerator factor is divisible by $p^{h+1}$. Legendre's formula gives
$$
                     v_p(A_n)=-v_p((n/p^h)!).                         \tag{4}
$$
For arbitrary $n$ the counts for each $s\le h$ differ from $\lfloor n/p^s\rfloor$ by at most one. Thus $v_p(A_n)/n\to-1/(p^h(p-1))$.

There is stronger control at a large $p$-divisible index $n$. If $r=v_p(n)>h$ and $1\le i\le n$, the ratio $A_{n-i}/A_n$ has numerator $n(n-1)\cdots(n-i+1)$ and denominator $(-v-n+1)\cdots(-v-n+i)$. For $s\le h$ the numerator contains $\lceil i/p^s\rceil$ multiples of $p^s$, at least the corresponding count in that denominator. At each $s=h+1,\ldots,r$ it contains at least one, and the denominator contains none. Therefore
$$
                         v_p(A_{n-i}/A_n)\ge r-h.
$$
If $r>h+D$, the constant term $I_0 A_n$ in the convolution with $W$ is strictly larger in absolute value than every other summand. This proves the coefficient equality in (1). The radius is at least the stated value since $W$ is bounded and the exponent series has this radius. Equality follows already from (4) on the indicated congruence class.

For the meromorphic assertion, if $V$ were meromorphic on any disk of larger radius less than one, its quotient by $W$ would give a meromorphic continuation of $(1+X)^{-v}$. The equation $(1+X)y'=-vy$ then holds identically there. A pole at an interior point would have strictly larger order after differentiation and is impossible. Thus the quotient would be analytic on that disk, contrary to the radius computed from (4). This proves the asserted exclusion even for meromorphic Euler factors with poles or zeros on the smaller boundary.

## The actual centered power moments

If $H_1,\ldots,H_N$ all vanish, integration against $\eta\,d\mu$ of each polynomial in $z$ of degree at most $N$ equals its value at $v$ times $I_0$. For $N=p^h m$ choose the integer-valued binomial polynomial $\binom{z}{N}$. Its integral is $[X^N]W$ of valuation at least $m_0$; evaluation at $v$ has valuation $-v_p(m!)$ by the same counting as in (4). Taking $v_p(m!)>D$ proves (3).

For (2), partition the support by $s=v_p(z-v)$, $0\le s\le h$. All residues of $(z-v)/p^s$ on these finitely many shells belong to one finite field $\mathbf F_q$ and are nonzero. One may take $q=p^p$ by the preceding Artin–Schreier calculation for the last digit. For each shell the function on $\mathbf Z_p$
$$
     F_s(T)=\int_{v_p(z-v)=s}\eta(x)
       \exp\!\left(T\log_p\!\left(((z-v)/p^s)^{q-1}\right)\right)
                                                       d\mu(x)
$$
is analytic, since the argument of the logarithm belongs uniformly to $1+p\mathcal O_U$. Some $F_s$ is nonzero since $\sum_sF_s(0)=I_0$. Take the smallest such $s=s_0$, let $b_0$ be its zero order at zero, and let $c_0$ be the valuation of its leading coefficient. For positive $n$ divisible by $q-1$ one has $H_n=\sum_s p^{sn}F_s(n/(q-1))$. Once $v_p(n)$ is large enough the $s_0$ term has exactly the valuation in (2). The higher shell functions are uniformly bounded, so each higher shell has strictly larger valuation: $n\ge (q-1)p^{v_p(n)}$ eventually dominates $b_0v_p(n)+c_0$. This gives (2) on all multiples of a fixed $(q-1)p^e$.

The upper endpoint in (3) grows with $p$ even if $h=D=0$. The exact radius also distinguishes this opposite integral from the bounded Mellin transform of the native differentiated source. The results identify both the numerical cost of removing the connected-period phase and the need for a further operator to recover the native central order.
