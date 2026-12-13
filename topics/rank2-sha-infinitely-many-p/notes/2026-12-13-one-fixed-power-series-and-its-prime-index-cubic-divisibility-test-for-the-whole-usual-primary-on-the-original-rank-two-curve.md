# One fixed power series and its prime-index cubic divisibility test for the whole usual primary on the original rank-two curve

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and use the [original conductor-ninety rational function $G$](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Set $w=x^{-1/2}$ at $O$, choosing the local sign with $y=-w^{-3}\sqrt{1+225w^6}$. In this formal coordinate $v=w^6=x^{-3}$ and
$$
         G=R(v),\quad g(v)=(1+225v)^{-1/2},\quad dz=g(v)\,dw.
$$
Here $R\in K(v)$ since the quotient by the six units has function field $K(x^3)$, and $R(0)=0$. Define the following series independently of every prime:
$$
 \begin{aligned}
     f(v)&=\sum_{j\ge0}\frac{[v^j]g(v)}{6j+1}v^j,&
     P(v)&=\sum_{j\ge0}\frac{[v^j](R(v)g(v))}{6j+1}v^j,\\
     B(v)&=P(v)g(v)/f(v),&
     \mathcal D&=6v\,d/dv+1,\\
     Z(v)&=B(v)-\mathcal D(B(v)\log f(v))
                  +\tfrac12\mathcal D^2(B(v)(\log f(v))^2).
 \end{aligned}                                                         \tag{1}
$$
In particular $f(0)=1$, $P(0)=0$, the logarithm is the formal logarithm with zero constant, and all these expressions lie in $K[[v]]$. The first primitive is the hypergeometric function $\,{}_2F_1(1/6,1/2;7/6;-225v)$. Put $z_m=[v^m]Z(v)$.

For every sufficiently large split ordinary $p=6m+1$ and either prime $\mathfrak p\mid p$,
$$
          z_m\in\mathfrak p\mathcal O_{K,\mathfrak p},\qquad
          z_m\notin\mathfrak p^3\mathcal O_{K,\mathfrak p}
            \quad\Longrightarrow\quad
                        \#\Sha(A/\mathbf Q)[p^\infty]<\infty.         \tag{2}
$$
If the usual primary is infinite at all but finitely many split primes, the single sequence $z_m$ must therefore be divisible by $p^3$ at both places over every sufficiently large prime index $p=6m+1$. The test uses neither an auxiliary conductor nor a $p$-dependent power, period or factorial in the definition of its input sequence.

## The one-sided critical value and parity

Use the CM character $\psi((d))=\epsilon(d)d$ and the lattice $\Omega\mathcal O_K$ of $dz$. For $J_n=\partial^nG(O)$ in the invariant derivative, the [absolutely convergent lattice computation at conductor one](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md) gives
$$
   \frac{J_{p-1}}{(p-1)!}
        =6\cdot90^{p-1}\Omega^{-p}L(\bar\psi^p,p).                    \tag{3}
$$
Indeed $\overline{\epsilon(d)}^p=\overline{\epsilon(d)}$ and $p$ is prime to six, hence the primitive old conductor is unchanged; every ideal prime to it has six generators. A fixed global minimal differential in place of $dz$ only changes the normalized value by a $p$-unit outside a fixed finite set.

By [Coates–Liang–Sujatha, Theorem 2.1 and (34)–(37)](https://arxiv.org/pdf/0901.3832), the valuation of (3) at either place is at least the rational Mordell–Weil rank plus the corank of the usual primary group. The paper also recalls the proved parity theorem for this total Selmer corank. The original curve has [rank two and positive global root number](2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). Therefore if its usual primary is infinite, the corank is at least two and the valuation in (3) is at least four. Infinite and positive corank are equivalent here by cofiniteness of the usual Selmer group. For every good split prime in range the same valuation is at least two irrespective of finiteness.

## One exact integration and the prime-independent coefficient

The elliptic logarithm of $w$ in these coordinates is $z=w f(w^6)$ and the primitive of $G\,dz$ vanishing at the origin is $wP(w^6)$. Since $J_{p-1}/(p-1)!$ is the coefficient of $z^{p-1}$ in $G$, the residue form of change of parameter and integration by parts give
$$
 \begin{aligned}
 \frac{J_{p-1}}{(p-1)!}
   &=\operatorname{Res}_{O} \frac{G\,dz}{z^p}
    =p\operatorname{Res}_{O}\frac{wP(w^6)\,dz}{z^{p+1}}\\
   &=p[v^m]\,B(v) f(v)^{-p}.                                          \tag{4}
 \end{aligned}
$$
The sign in the middle equality follows by differentiating $wP(w^6)/z^p$ and taking its zero residue.

To truncate (4) we check precisely the possible denominators at the prime index. All coefficients of $R$ and $g$ are integral outside a fixed finite set. Up to degree $m-1$ the denominators $6j+1$ of both primitives are prime to $p$. The single additional coefficient $[v^m]P(v)$ is integral as well. Indeed on the special fiber the Cartier operator fixes $G\,dz$. Its simple-pole residues are the old sixth roots of unity divided by $90$, in $\mathbf F_p$. Cartier preserves these residues and simplicity, so its difference from $G\,dz$ is holomorphic. Summing all the old $A[90]$-translates of the difference gives zero by the defining nontrivial weighted old trace and naturality of Cartier. This forces the holomorphic differential to vanish, as $90^2$ is a unit. In the parameter $w$ the constant coefficient of the Cartier image is the $p$th root of $[w^{p-1}]R(w^6)g(w^6)$, and the former is zero because $G(O)=0$. Hence $[v^m](Rg)$ is divisible by $p$.

The degree-$m$ coefficient of $f$ itself may have a denominator at $p$. Since $P$ starts in positive degree, its reciprocal and logarithm in (4) and (1) are only used through degree $m-1$. All these needed coefficients are integral: the denominators from a formal logarithm truncated at $m-1<p$ are units. In the same truncation
$$
       f^{-p}=\exp(-p\log f)
            \equiv 1-p\log f+\tfrac12p^2(\log f)^2\pmod {p^3}.
$$
The omitted terms through degree $m-1$ have unit factorial denominators and a factor $p^3$. Finally $[v^m]\mathcal D H=(6m+1)[v^m]H=p[v^m]H$. It follows that (4) gives
$$
       \frac{J_{p-1}}{p(p-1)!}\equiv z_m\pmod{\mathfrak p^3}.          \tag{5}
$$
The two valuation statements for (3) now imply (2). This argument does not establish failures of the cubic congruence at infinitely many prime indices. In particular no global denominator estimate for the reciprocal of the elliptic logarithm, or for its logarithm, is assumed.
