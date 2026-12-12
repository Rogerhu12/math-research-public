# Independent initial Fourier rows of the complementary first brackets modulo the weight prime

Let $p$ be prime, $K=\overline{\mathbf F}_p$ and
$$
 G_r=-\frac{B_r}{2r}+\sum_{n\ge1}\sigma_{r-1}(n)q^n,\quad
 \Theta=q\,d/dq,\qquad
 C_r=r G_r\Theta G_{p+1-r}-(p+1-r)G_{p+1-r}\Theta G_r
$$
for even $4\le r\le p-3$. These are the integral reductions used in [the complementary bracket theorem](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md).

**Theorem (proved).** There is an absolute constant $c>0$ such that for all sufficiently large $p$ the matrix
$$
    \big([q^m] C_r\big)_{\substack{1\le m\le M\\
                            4\le r\le p-3,\ r\ {\rm even}}},
          \qquad M=\left\lfloor c\sqrt{p/\log p}\right\rfloor ,
$$
has full row rank over $K$. The same holds if one takes only $r<(p+1)/2$. Thus arbitrary initial $M$ coefficients can be prescribed in this family of first brackets. Equivalently the initial $M$ good Hecke translates of the Bernoulli vector in [the odd period criterion](R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional.md) are independent. This last interpretation uses the period criterion, but the Fourier rank assertion has a direct proof below.

## 1. Two rational differences

Assume a relation on the rows with coefficients $c_m\in K$, supported on $1\le m\le M$. Use $n=p-3$ and the polynomials
$$
  P_m(x)=\sum_{\substack{2\le j\le n-2\\j\ {\rm even}}}
                      ([q^m]C_{j+2})x^j,\qquad
  A(x)=\sum_{\substack{2\le j\le n\\ j\ {\rm even}}} B_{p-1-j}x^j .
$$
Thus $\sum_m c_mP_m=0$. Define
$$
  D_d=\sum_{\substack{m\le M\\d\mid m}}m c_m,\qquad
  F(x)=\frac12\sum_{d\le M}d D_d A(dx).
$$
Work first with functions of $x\in\mathbf F_p$. We have
$$
 A(x+1)-A(x)=-\frac12\left(\frac1x+\frac1{x+1}\right)
                  \qquad (x\ne0,-1).
$$
Indeed the polynomial $B_{p-1}(x)-B_{p-1}$ has integral coefficients at $p$ and reduces to $A(x)+x^{p-2}/2+x^{p-1}$. Its first difference is $-x^{p-2}$. Thus away from $O(M^2)$ exceptional arguments
$$
 F(x+1)-F(x)=Q_T(x),\qquad
 Q_T(x)=-\frac14\sum_{d\le M}D_d
      \left(\frac1x+\frac1{x+1}
                  +2\sum_{h=1}^{d-1}\frac1{x+h/d}\right).          \tag{1}
$$

There is also a rational function $Q_S$ giving
$$
          x^{-2}F(-1/x)-F(x)=Q_S(x)                               \tag{2}
$$
away from $O(M^2)$ arguments. The differential $Q_S(x)\,dx$ has total pole order $O(M^2)$, with all poles in $\mathbf P^1(\mathbf F_p)$. To verify this expand $P_m$ first using one constant term. For $x\ne0$ these terms are
$$
 \frac m2\sum_{d\mid m}d\left(
  A(dx)-B_2(dx)^{-2}
                -x^{-2}\big(A(d/x)-B_2(d/x)^{-2}\big)\right).      \tag{3}
$$
Indeed the constant-term coefficients are
$m(B_{p-1-j}\sigma_{j+1}(m)-B_{j+2}\sigma_{-1-j}(m))/2$
modulo $p$, and $x^n=x^{-2}$ there. The remaining terms are
$$
 \sum_{\substack{a,b\ge1\\ a+b=m}}\ \sum_{d\mid a,\ e\mid b}
          \frac d e \sum_{\substack{2\le j\le n-2\\j\ {\rm even}}}
                       \big((j+2)m-a\big)(dx/e)^j.                 \tag{4}
$$
For $t\ne0,\pm1$ in $\mathbf F_p$ the two inner sums needed are
$$
       \sum_j t^j=-1-t^{-2},\qquad
       \sum_j j t^j=-1/(t^2-1)+3t^{-2}.
$$
These follow by using $(t^{p-1}-1)/(t^2-1)$ and its Euler derivative before removing the two end terms. Therefore (4) is represented off its exceptions by a rational function with only simple poles among $\pm e/d$ with $1\le d,e\le M$, and possibly a double pole at zero, bounded at infinity. The rational terms of (3) satisfy the same bounds. Add (3) and (4) with coefficients $c_m$, and use the assumed relation and evenness of $A$. This proves (2) with the stated pole and exception bounds, including the possible double pole of the differential at infinity.

## 2. Short words turn these differences into an exact rational cocycle

Use $G=\mathrm{PSL}_2(\mathbf F_p)$ on $\mathbf P^1$ with generators $T:x\mapsto x+1$, $S:x\mapsto-1/x$. For right actions on differentials put $\omega|g=g^*\omega$. We use only the fixed-generator expansion theorem of [Bourgain and Gamburd, *Uniform expansion bounds for Cayley graphs of $\mathrm{SL}_2(\mathbf F_p)$* (2008), Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p07.pdf#page=2). The integral lifts of $S,T$ generate $\mathrm{SL}_2(\mathbf Z)$, so their symmetric Cayley graphs have a uniform positive expansion constant. It follows by lifting subsets under the quotient maps that the same holds for $G$ and its transitive action on $\mathbf P^1(\mathbf F_p)$. Also every element of $G$ has word length at most $C\log p$ for an absolute $C$, by growing two balls to more than half the group.

For the two free generators prescribe $\omega_g=Q_g(x)\,dx$ from (1)–(2), and extend to the free group by
$$
                \omega_{uv}=\omega_u|v+\omega_v .
$$
For inverse letters this means $\omega_{u^{-1}}=-\omega_u|u^{-1}$. For a word of length $L$ the differential has pole degree $O(LM^2)$. At all but $O(LM^2)$ rational points, it is the difference of the section $F(x)\,dx$ pulled back by the word and the original section, understood pointwise in the cotangent fibres. Indeed this holds on the generators, extending the section arbitrarily at infinity. Under composition only a union of translates of the exceptional sets is lost.

In particular for a word equal to the identity in $G$ of length at most $2C\log p+1$, the differential vanishes identically. It has at least $p+1-O(LM^2)$ distinct zeros, more than its pole degree if the absolute $c$ is sufficiently small. Here we use the divisor degree of a nonzero rational differential on the projective line. Choose one representative of length at most $C\log p$ for each element, with empty representative for the identity. Comparing a representative followed by one letter with the representative of its product uses just such an identity word. Induction on the word length now shows that the cocycle descends to $G$ exactly.

## 3. The residue function is almost constant

Taking residues on $\mathbf P^1(\mathbf F_p)$ gives a cocycle with values in the full permutation module of functions on this set. Hence for some function $R:\mathbf P^1(\mathbf F_p)\to K$ one has
$$
        \operatorname{res}_x\omega_g=R(gx)-R(x).                  \tag{5}
$$
Indeed by Shapiro the first cohomology is the additive characters of a point stabilizer. This upper triangular group has none in characteristic $p$. Its diagonal quotient has order prime to $p$ and conjugation by a diagonal element multiplies the unipotent parameter by a nontrivial square. Equivalently take a base point, evaluate the cocycle there on a transporter to $x$, and use this vanishing on the stabilizer to see that the result defines $R(x)$ independently of the transporter.

For each of $S,T,T^{-1}$ only $O(M^2)$ arguments change value in (5). Uniform expansion implies that $R$ is constant except on $O(M^2)$ points. In detail sum the edge boundaries of its value fibres. This sum is $O(M^2)$. Every fibre of size at most half the space contributes at least a fixed positive multiple of its size, so the union of all these fibres has size $O(M^2)$. In particular there is one larger fibre for $p$ large.

## 4. Spacing of the translation jumps

Write
$$
             E_j=\sum_{\substack{d\le M\\j\mid d}}D_d .
$$
For $j\ge2$ with $E_j\ne0$, formula (1) gives the nonzero jump
$$
        R(x+1)-R(x)=-E_j/2\quad\text{at }x=-h/j,\quad
                 0<h<j,\quad (h,j)=1 .                            \tag{6}
$$
All such reduced fractions are distinct modulo $p$ as $M^2<p$. Apart from these points there can be jumps only at $0,-1$, each with size $-E_1/4$. If no $j\ge2$ is active, summing around the translation cycle forces $E_1=0$ also. Both divisor transforms are triangular with diagonal one, so then all $m c_m=0$ and the result follows.

Suppose therefore that $\mathcal L=\{j\ge2:E_j\ne0\}$ is nonempty and write $W=\sum_{j\in\mathcal L}j$. Order the elements of $\mathbf F_p$ by their representatives $0,\ldots,p-1$. The integer corresponding to $-h/j$ is
$$
                         x=(a p-h)/j,\qquad
                1\le a<j,\quad ap\equiv h\bmod j .
$$
It differs by less than one from $pa/j$. For a given active denominator $j$, the fractions $a/j$ range over all reduced fractions in $(0,1)$ with that denominator.

We give a spacing estimate for this possibly sparse collection of denominators. Put $L_0=\log\log(10p)$. Use $\phi(j)\gg j/L_0$, the usual elementary totient estimate (also immediate from the Mertens product bound for primes at most $\log p$ and the fact that there are at most $\log p/\log\log p$ larger prime factors of $j$). For a sufficiently small absolute $\epsilon_0>0$ set
$$
                         \epsilon=\frac{\epsilon_0}{W L_0}.
$$
For a fixed $j\in\mathcal L$, at least half of its reduced fractions have distance at least $\epsilon$ from every other fraction in the collection and from $0,1$. Indeed distances to the endpoints or to a different fraction of denominator $j$ are at least $1/j$. For a different active denominator $l$, a closer fraction forces
$$
                         0<|la-jb|<\epsilon jl .
$$
The nonzero integer is divisible by $d=(j,l)$. Each possible value permits at most $d$ residues $a\bmod j$. Hence the number of excluded $a$ for this $l$ is at most $2\epsilon jl$, and summing gives at most $2\epsilon jW\le\phi(j)/2$ by choice of $\epsilon_0$.

It follows that $\gg W/L_0$ jumps in (6) have separation at least $\epsilon p-2$ from every other jump, including the two possible endpoints in cyclic order. Here $\epsilon p\gg\log p/L_0$ tends to infinity since $W\le M(M+1)/2$. Before and after each of these separated jumps the function is constant for at least $\lfloor\epsilon p/4\rfloor$ consecutive positions, with different values on the two sides. These pairs of intervals can be taken disjoint for all the selected jumps. Thus the number of arguments off any one value of $R$ is
$$
                        \gg (W/L_0)\epsilon p\gg p/L_0^2 .
$$
This contradicts $O(M^2)=O(p/\log p)$ from §3. The row independence follows. Finally $C_{p+1-r}=-C_r$, so keeping only the indicated half of the columns preserves row rank.
