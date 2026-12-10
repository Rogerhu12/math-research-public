# A simultaneous division-function root and a first Kloosterman coefficient at every original pole

**Proved.** Retain the actual hypotheses and notation $p,K=\mathbf Q(\sqrt{-d}),M,Q,\chi,n$ of the [quadratic norm-shell theorem](R2119-the-quadratic-norm-shell-unit-at-both-signs-of-an-original-pole.md). Put
$$
         J=A_0/b^p,\qquad D=(p^2-1)/12,\qquad L=3D ,
$$
in lowest terms with $b>0$. In particular $D$ is even. Use the actual labels of the original curve in every product. There is a norm-one element $Y\in M^\times$ with the simultaneous identities
$$
 W_m=\prod_{v\ne0}\psi_m(v)^{\chi(Q(v))}
     =Y^{m^2-1}\quad(m\ge1,\ p\nmid m),
 \qquad Y=W_2^3/W_3 .
$$
There is an integer $C_0$ prime to $b$ with
$$
 Y+Y^{-1}=C_0/b^D,\qquad C=C_0^3-3b^{2D}C_0,\qquad
 b\mid p^p C_0^p-(-1)^n A_0^D.                        \tag{1}
$$
Here $C$ is the integer in the earlier quadratic theorem. The cube root is given on the original marked curve itself. At every true pole $q$, even at $q=-1\bmod p$, the next coefficient is a single real Kloosterman value in the same Tate marking, specified below. This provides a test on the original rational numbers modulo $q^{2v_q b}$ and a new cubic residue obstruction with no requirement that $q=1\bmod9$ when $3\mid D$.

## Simultaneous root and half product

The divisor of $\psi_m$ is $[m]^*(O)-m^2(O)$, so $\psi_{mu}(v)$ is $\psi_m(uv)\psi_u(v)^{m^2}$ up to a common nonzero factor. The total weight is zero and multiplication by $u$ prime to $p$ permutes the labels preserving the weight. Thus
$$
          W_{mu}=W_m W_u^{m^2}=W_u W_m^{u^2}.
$$
In particular $W_3^3=W_2^8$, and
$W_2=Y^3,\ W_3=Y^8$. Taking the powers three and eight of the claimed relation with general $m$ proves it since these exponents are coprime. Every $W_m$ has the same norm-one transformation law by transport of the labels. The earlier local divisor of $W_2$ therefore gives the divisor of $Y$, with $L$ replaced by $D$ and with the same prime chosen over each pole. This proves the exact denominator and the trace relation in (1).

Taking the analogous products $S_m$ over one representative of each pair $\{\pm v\}$ gives $S_m^2=W_m$ by parity and zero total weight. Put $S=S_2^3/S_3$. The division polynomial $\psi_3$ is even, so $S_3$ has no sign from changing representatives. The proof of the [half-product formula](R2119-the-half-product-negative-norm-ideal-and-unbounded-quartic-obstructions.md) now gives
$$
    S^2=Y,\qquad \sigma S=\omega_2(\sigma) S^{\theta(\sigma)},
 \qquad C_0+2b^D=p^*u^2,\quad C_0-2b^D=\delta v^2
$$
for integers $u,v$, where $p^*=(-1)^np$, $\delta=1$ for even $n$ and $\delta=-d$ for odd $n$. Here $\omega_2$ and $\theta$ are the quadratic determinant and the character of $M$. Indeed the lines of $S\pm S^{-1}$ are as there and $D$ is even.

## Centering the actual Tate label

Let $q\mid b$, $e=v_q b$, and use the Tate coordinates $T=t^p$, $u=z^j t^a$ of the quadratic theorem, with $z$ a primitive $p$-th root of unity. Write the transported anisotropic norm as
$$
          Q(a,j)=c\big((j+\lambda a)^2-\beta a^2\big),
     \quad \chi(\beta)=-1,\qquad s=\chi(c).
$$
Replacing $j$ by $j+\lambda a$ and $t$ by $t_0=z^{-\lambda}t$ puts it in centered form, and $v_q(t_0)=e$. We use the new index $j$ hereafter. At an inert pole $q=-1\bmod p$ the Tate basis before centering has projective Frobenius $(a,j)\mapsto(a,-j)$. This preserves the norm since Frobenius is in the outer coset with determinant $-1$ modulo $p$, up to central sign. Thus $\lambda=0$ there. In either case $t_0$ is rational over $\mathbf Q_q$.

For $h=\lfloor ma/p\rfloor$, $a'=ma-hp$, $j'=mj\bmod p$ use the theta normalization
$$
 \vartheta(x;T)=(1-x)\prod_{i\ge1}(1-T^i x)(1-T^i/x),\qquad
 \psi_m(u)\ \sim\
 u^{m(m-1)/2}\frac{\vartheta(u^m;T)}{\vartheta(u;T)^{m^2}} .
$$
The second equality is up to a common scalar: the expression is invariant under $u\mapsto Tu$ by theta quasi-periodicity and has the required divisor. In the numerator
$$
           \vartheta(u^m;T)=(-1)^h T^{-h(h-1)/2}
                (z^{j'} t_0^{a'})^{-h}\vartheta(z^{j'}t_0^{a'};T).
$$
All monomial phases cancel row by row under $j\mapsto-j$ with the centered weights. In $Y^s$ the product of signs is $(-1)^n$: for $m=2$ there are $n$ positive rows with odd $h$, each of total normalized weight $-1$, and for $m=3$ the rows with $h=1$ pair under $a\mapsto p-a$. There is no sign on the $a=0$ row. In the remaining theta product, $(a,j)\mapsto(a',j')$ permutes the full nonzero labels, preserving the weights. Hence for $W_m^s$ the normalized theta product occurs to power $1-m^2$, so for $Y^s$ it occurs to power $-1$. Its axis term before inversion is $p(1+O(T))$, since the weights on the nonzero axis are all one.

In that normalized product only $a=1,p-1$ can contribute in degree one in $t_0$. Their leading corrections are $-z^j t_0$ and $-z^{-j}t_0$ with weight $\chi(j^2-\beta)$. Combining this with the known valuation proves
$$
     Y^s=(-1)^n p^{-1}t_0^{-D}\big(1+2F_\beta t_0+O(t_0^2)\big),
 \qquad
 F_\beta=\sum_{j\bmod p}\chi(j^2-\beta)z^j
        =\sum_{x\ne0}z^{(x+\beta/x)/2}.                      \tag{2}
$$
The last identity counts the $1+\chi(j^2-\beta)$ roots of $x^2-2jx+\beta=0$ and uses $\sum z^j=0$. All error terms here have integral coefficients in the unramified splitting field. The sums are invariant under $z\mapsto z^{-1}$, so are $q$-rational at both signs.

## A rational test one power of the pole ideal deeper

Since $J=t_0^{-p}(1+O(t_0^p))$ and the trace is $Y^s(1+O(t_0^{2D}))$, we have
$$
  R=\frac{(-1)^n p^p C_0^p}{A_0^D}
     =1+2pF_\beta t_0+O(t_0^2).
$$
The constant term proves (1). Moreover $-12D+p^2=1$, so the rational expression
$$
        \frac{\{p(Y+Y^{-1})\}^{12}}{J^p}
         =b\frac{(pC_0)^{12}}{A_0^p}
         =t_0+O(t_0^2)
$$
recovers the centered parameter to the needed precision with no ambiguity of a $p$-th root. Consequently
$$
   H=\frac{R-1}{2pb}\frac{A_0^p}{(pC_0)^{12}}\equiv F_\beta
                                        \pmod {q^e}.           \tag{3}
$$
The denominators after canceling $b$ are units at all these primes. This is a test on the original integers alone: let
$$
          P_p(X)=\prod_{\chi(\beta)=-1}(X-F_\beta).
$$
These are algebraic integers and changing $z$ to $z^a$ replaces $\beta$ by $a^2\beta$, so $P_p$ is integral and independent of $z$. In particular $P_p(H)\equiv0\bmod b$ in the localization away from the primes not dividing $b$.

In fact $P_p$ is irreducible of degree $n$. Equality of two values forces all differences of coefficients of the two sums to be constant by the cyclotomic polynomial, hence zero from $j=0$. Over $\mathbf F_p$ the polynomials $(X^2-\beta)^n$ would then agree at every input, hence identically since their degree is $p-1$. Comparing degree $p-3$ gives equality of the parameters. Transitivity on nonsquares proves irreducibility. In particular no value is zero. Away from the discriminant, (3) recovers the unique nonsquare label relative to $z$; away from the constant term it also gives $v_q(R-1)=e$.

## The first cubic residue layer

Suppose $3\mid D$. At every true $q=1\bmod 3$, (2) forces one of $Yp,Y/p$ to be a cube locally. The sign is a cube and $q$ is prime to $3p$. This yields an exclusion uniform over all curves with the fixed $p,M$ on the progression
$$
                     q=-1\bmod p,\qquad q=4\bmod9
$$
and equally with 7 in place of 4. In particular the test does not require the stronger progression that would extract a ninth power from $W_2p^{\pm3}$. If the required splitting in $M$ is incompatible, there are no poles there. Otherwise put $B=M(\mu_p,\mu_9)$ and let $V$ be the image in $B^\times/B^{\times3}$ of the norm-minus virtual cubic units of $M$ (classes of elements with all valuations divisible by three, taken in the minus eigenspace of the involution). The automorphism $\tau$ of $B$ specified by the progression and splitting has order six; in particular **one cannot justify an involutive lift into this field**.

Instead, $M^\times/M^{\times3}\to B^\times/B^{\times3}$ is injective. Otherwise the real cube root of a noncube of $M$ would lie in $B$, giving a nonnormal cubic extension of $M$ in an abelian extension. The class of $p$ is nontrivial already by the valuation two at its ramified prime, and it lies in the plus rather than minus part. Thus in the normal extension
$$
                      B((V+\langle[p]\rangle)^{1/3})
$$
any lift of $\tau$ acts by a well-defined cubic character on these classes represented in $M$; indeed $\tau$ fixes $M$ and $\mu_3$ and the only relations are already cubic in $M$. Multiplying by the Kummer kernel gives all characters exactly once. Those trivial on $V$ and nontrivial on $[p]$ have proportion $2/(3|V|)$ and are stable under conjugation. Chebotarev gives this positive relative density of forbidden primes within the stated progression with splitting. The finite group $V$ is computable by the ordinary ideal class group and units of $M$. These are necessary conditions, not a proof that all poles are impossible.
