# Eliminating the intermediate curve and making the five-variable vectors primitive

Use the notation of [the three-harmonic theorem](R2119-three-angular-harmonics-on-every-pair-of-supersingular-curves.md). No annihilator assumption on $u$ is needed for the following identities. Put
$$
 v_g=\sum_{d\le t/g}\frac{u_{dg}}d,\qquad
 b_g=\sum_{d\le t/g}\frac{v_{dg}}{d^2}
     =\sum_{d\le t/g}\frac{\sigma_1(d)}{d^2}u_{dg}.
$$
Both transformations are triangular with diagonal one. For $1\le g\le t$, take the set
$$
 \mathcal R_g=\{(a,\gamma):0<a<pg,\ p\nmid a,\
  \gamma\in\operatorname{Hom}(E,F),\
         (2a-pg)^2+4\deg\gamma=(pg)^2\}.
$$
The primitive subset $\mathcal R_g^*$ is defined by requiring that no prime divide $a,g$ and $\gamma$ simultaneously, using divisibility in the homomorphism lattice. Put $z(a,\gamma)=-a/d\gamma$ and $\xi(a,\gamma)=\gamma/a\bmod p$ in $\operatorname{Hom}(E,F)/p$.

**Theorem (proved).** For every function $f$ of $\xi$ with values in $K$, in (2) of the three-harmonic theorem weight each path further by $f((\beta^\dagger\alpha)/\deg\alpha\bmod p)$. Denote the resulting count by $\mathcal N^f$. Then
$$
 w_F\mathcal N^f_{E,F}(z)
 =\sum_{g=1}^t v_g
      \sum_{\substack{(a,\gamma)\in\mathcal R_g\\z(a,\gamma)=z}}
                  \frac{f(\xi(a,\gamma))}{a^2}
 =\sum_{g=1}^t b_g
      \sum_{\substack{(a,\gamma)\in\mathcal R_g^*\\z(a,\gamma)=z}}
                  \frac{f(\xi(a,\gamma))}{a^2}.
$$

In particular the three-harmonic constraint holds on the primitive spheres with coefficients $b_g$ for $f=1$ when $u$ annihilates the Shimura image. The more general identity keeps the entire graph parameter of [the polarized quotient construction](R2119-angular-counts-as-elliptic-norms-on-a-line-of-principal-polarizations.md).

**Proof.** Fix $i+l=pm$ and $\gamma_0:E\to F$ of degree $il$, with $p\nmid i$. Each kernel of order $i$ in $\ker\gamma_0$ gives a factorization $\gamma_0=\beta^\dagger\alpha$ through a chosen representative $Z$ in exactly $w_Z$ ways, by identifying the quotient with $Z$. The angle is $l/d\gamma_0=-i/d\gamma_0$ in every case.

The number of these kernels is
$$
                         \sum_{\substack{d\mid(i,l)\\d\mid\gamma_0}}d.
$$
Indeed do the count at a prime $q$ with local kernel of type $(q^c,q^e)$, $c\le e$, and $v_q(i)=s$. In the presentation by $\mathbf Z_q^2$ modulo the two diagonal relations, count sublattices of index $q^s$ containing the relations. This counts subgroups of order $q^s$ by duality. Write the generators as $(q^j,0),(x,q^{s-j})$ with $x$ taken modulo $q^j$. Then $0\le j\le\min(c,s)$, $s-j\le e$, and $q^j\mid q^{e-s+j}x$, giving $q^{\min(j,e-s+j)}$ choices. The sum is $1+q+\cdots+q^{\min(c,s,c+e-s)}$ by separating $s\le e$ and $s>e$. Also $c$ is exactly the divisibility exponent of the morphism since it is the largest $k$ for which its kernel contains $E[q^k]$. This proves the formula.

Each $d$ in this sum divides $m$ because it divides $pm$ and is prime to $p$. Set $m=dg$, $i=da$, $\gamma_0=d\gamma$. Then $l=d(pg-a)$ and the norm relation is exactly the one defining $\mathcal R_g$. This change of variables reverses without any coprimality restriction on the two new indices. It leaves $\xi,z$ unchanged and gives $d/i^2=1/(da^2)$, proving the first equality. Finally extract the common content of $(g,a,\gamma)$, again preserving $\xi,z$ and gaining the inverse square of the content. This gives the second equality and the displayed convolution formula. $\square$
