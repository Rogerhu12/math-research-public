# R1082：指定tame及第一野Gaussian角与真实第二惰素数的中心非零

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

全局对象仍是固定E137的真实CM伙伴。密度一p可以同时固定原tame角和p处第一野角，并留下一个实际q野角之比使中心值非零；全部mod-p²线、两原野角色及共同conductor保留。没有指定该余比，没有给原p整单位。

Keep $I=\mathbf Q(i)$, $E=E_{137}$, $\mathfrak f$, $N$ and $\psi$ as in the [specified conductor-$p^2$ companion theorem](R1082-canonical-cm-density-one-nonvanishing.md). For relative density one among the primes $p\equiv3\bmod4$ which split in $\mathbf Q(\sqrt{-7})$, one can choose a rational prime $q$ and two characters as follows:
$$
 q\equiv-1\pmod{28p},\qquad v_p(q+1)=1,\qquad
 L(\psi\eta_p\nu_{p,i}\mu_q^{\,j},1)\ne0
         \quad\text{for some }j\in\mathbf F_p^\times.
$$
Here $\eta_p=[\bar\psi_p/\psi_p\bmod p]$ is the previously specified character of order $p+1$. At $p$, $\nu_{p,i}$ has exact order $p$, is trivial on Teichmüller units, and on $1+pu$ has value $\zeta_p^{\mathrm{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(i\bar u)}$, with $\bar u$ in this formula denoting reduction, not conjugation. At $q$, $\mu_q$ is any fixed generator of the order-$p$ character group of $\mathbf F_{q^2}^{\times}/\mathbf F_q^\times$. Define the two global ray characters by their primary-generator values (using the inverse local Artin convention on ideals if its inverse is used on local units); both kill rational ideals and the units $\mu_4$. There is no class-group choice because $I$ has class number one. The same conclusion holds for any specified nonzero multiple of the $p$-wild character, with a potentially different $j$. The resulting forms have trivial nebentypus, weight two, level $Np^4q^2$, and the original residual $E[p]$ at the distinguished place: the two additional characters have $p$-power order and reduce to one modulo the prime above $p$. This statement determines neither a prescribed ratio of the two wild characters nor a valuation of a central value.

## The actual auxiliary prime

Use H. Mikawa, *On primes in arithmetic progressions*, Tsukuba J. Math. **25** (2001), 121--153, [publisher DOI](https://doi.org/10.21099/tkbjm/1496164216), [university copy](https://tsukuba.repo.nii.ac.jp/records/17254). Use its precise form also stated as Lemma 6 in E. Fouvry, *On binary cyclotomic polynomials*, [Section 2.6](https://msp.org/ant/2013/7-5/ant-v7-n5-p07-p.pdf): for fixed $K>32/17$ and $A,B>0$, that the least prime in the fixed reduced class $0<|a|<(\log Q)^B$ is $\ll d^K$, except for $O_{A,B,K}(Q(\log Q)^{-A})$ moduli $Q<d\le2Q$ coprime to $a$. Use $a=-1$, $d=28p$ and $K=97/50$. The number of exceptional $p$ in $X<p\le2X$ is $O_A(X(\log X)^{-A})$ because $p\mapsto28p$ is injective. The resulting $q$ satisfies $q\gg p$ and $q\ll p^{97/50}$, so $p^2\nmid q+1$ for large $p$. Its fixed residue is inert in $I$ and in $\mathbf Q(\sqrt{-7})$. It misses $2,137,p$. In $E[p^2]$ the characteristic polynomial at $q$ is $Z^2+q$, as $a_q(E)=0$. Its roots are the distinct lifts $\pm\sqrt{-q}$, with both deviations from $\pm1$ of valuation precisely one, because $v_p(q+1)=1$. No equality with a separately chosen $p^2$ Frobenius matrix is needed. If only a choice of the two deviations being nonzero is required, these primes satisfy it.

## Local factors and the common analytic expression

Put $m=p+1$, $M=m_{\rm odd}$. Let $a\bmod m$ run over $a\equiv1\bmod4$, and $b,c\bmod p$ run over nonzero residues. The two wild characters are anticyclotomic, trivial on rational ideles, unramified at $2,137$, and trivial at the prime above $2$ (an unramified anticyclotomic character of odd order has trivial Frobenius at this conjugation-fixed prime). At the split primes above $137$ their unramified contributions to the two root numbers are inverse. The canonical tame and $2$-adic computations of the preceding theorem therefore still apply there.

For the $p$ and $q$ local signs one can use the full primitive Gauss sums. In an unramified quadratic extension at $\ell$, a character $\xi$ trivial on rational scalars and primitive modulo $\ell^k$ has normalized Gauss sum $\xi(i)$ when $i$ spans the trace-zero line, for $k=1,2$ here. For $k=1$, group by projective lines; the sums over rational units are $\ell-1$ on the trace-zero line and $-1$ otherwise. For $k=2$, the rational-unit sums are $\ell(\ell-1)$ on the unique trace-zero line modulo $\ell^2$, $-\ell$ on its other lifts from $\bmod\ell$, and zero off those lifts. Primitivity says the sum of the character on the $\ell$ lifts is zero. The entire Gauss sum is $\ell^k\xi(i)$; taking the inverse character gives the same sign in these applications. The unramified central normalization of $\psi$ has uniformizer value $-1$ at either inert rational prime and the unramified quadratic induction constant is one for the conductor-zero additive character. Hence at $p$, $k=2$ gives the sign $(-1)^2(\eta_p^a\nu_{p,i}^b)(i)=-1$, and at $q$, $k=1$ gives $(-1)\mu_q^c(i)=-1$. Their product is positive. All other factors, including infinity, have the original sign product $+1$. The conductors at $p$ and $q$ are exactly $p^2$ and $q$ as ideals of $I$. Thus the complete functional equations for $b,c\ne0$ have the same conductor $Np^4q^2$ and positive sign.

In particular all their central values are given by
$$
 D_{a,b,c}=2\sum_{(\mathfrak b,274pq)=1}
 \frac{\psi(\mathfrak b)}{\mathrm N\mathfrak b}
  \eta_p(\mathfrak b)^a\nu_{p,i}(\mathfrak b)^b\mu_q(\mathfrak b)^c
   e^{-2\pi\mathrm N\mathfrak b/(\sqrt N p^2q)}.                      \tag{1}
$$
This is the Mellin integral split at the Fricke fixed height, exactly as for the preceding theorem. Every divisor of the conductor has been omitted and there is no missing unramified local Euler factor at these primes. Formula (1) can also be *defined* with $b=0$ or $c=0$ to use elementary finite Fourier inversion. Those terms are never identified with central values at lower conductor or with genuine members of the desired family.

## Keeping both nontrivial wild characters

For squarefree $d\mid M$, let $A_d$ be the mean of $\mathbf1_{d\mid a}\mathbf1_{b\ne0}\mathbf1_{c\ne0}D_{a,b,c}$ on $(m/4)p^2$ triples with $a\equiv1\bmod4$ and unrestricted $b,c$. Put $a_d\equiv1\bmod4$, $a_d\equiv0\bmod d$. The exact multiplier on an ideal in (1) is
$$
 \frac1d\mathbf1_{\eta^{4d}=1}\eta^{a_d}
           \left(\mathbf1_{\nu=1}-\frac1p\right)
           \left(\mathbf1_{\mu=1}-\frac1p\right).                      \tag{2}
$$
Consequently the term with $\mathbf1_{\nu=1}$ restricts **exactly** to $4d$ projective lines modulo $p^2$, the Teichmüller lifts of their distinct lines modulo $p$: indeed $\bar z/z$ identifies the quotient of the local units by rational scalars with the norm-one torus, whose reduction kernel is cyclic of order $p$. The term $-1/p$ in the first parenthesis of (2) keeps just the $4d$ lines modulo $p$. In both terms the full last parenthesis is retained. It has absolute value at most one and is invariant under multiplying the primary ideal generator by any rational integer prime to $274pq$.

Here are uniform line estimates with the actual Gaussian radius $R=p\sqrt q$. For each of these lines let $\Lambda$ be its inverse-image lattice of index $P=p$ or $p^2$, and let $\lambda$ be its shortest length. Its contribution in (1) with the full $q$ multiplier has absolute value
$$
                         \ll_N 1/\lambda+R/P.                           \tag{3}
$$
To verify (3) write an ideal uniquely as $(n)(v)$ with $n>0$ its rational content and $(v)$ rationally primitive, represented by its primary generator. The primary representative of $(nv)$ is $\chi_{-4}(n)n v$, with $\psi((nv))=\chi_{-4}(n)n\psi((v))$ for the permitted $n$. Thus every finite angular multiplier and the selected line stay fixed. The partial sums of $\chi_{-4}(n)$ with $(n,137pq)=1$ are uniformly bounded by inclusion-exclusion over the at most eight divisors removed. Partial summation on the radial progression leaves $O_N(e^{-c|v|^2/R^2}/|v|)$. There is at most one rationally primitive direction along a shortest vector, contributing $O(1/\lambda)$ (it can be absent, for example if that vector is itself divisible by $p$). Any other vector has length at least $P/\lambda$, by the determinant. Starting at radius $P/\lambda$ the lattice has $O(r^2/P)$ points of length at most $r$. This follows from its parallel rows spaced $P/\lambda$ and $\lambda\ll\sqrt P$. Integration against the Gaussian weight gives $O_N(R/P)$. The proof is valid with *either* term in the $q$ multiplier and does not remove any primitive $q$ character by an estimate on a fictitious central value.

On any subset of $4d$ of the distinct mod-$p$ lines, $\sum\lambda^{-1}\ll\sqrt d$, by counting integer vectors of length $s$ as in the preceding single-angular theorem. For their distinct Teichmüller lines mod $p^2$ the same estimate holds: a vector of length $<p$ with some coordinate prime to $p$ defines a unique projective line mod $p^2$; lengths $\ge p$ contribute at most $4d/p\ll\sqrt d$. The analogous argument at $P=p$ uses Minkowski's bound $\lambda\ll\sqrt p<p$. It follows from (2)--(3) that
$$
                         |A_d|\ll_N d^{-1/2}+R/p^2,                     \tag{4}
$$
since the larger $R/p$ error from the second collection is multiplied by its actual factor $1/p$. Here $R/p^2=\sqrt q/p\ll p^{-3/100}$ by the auxiliary-prime bound.

For small $d\le D=(\log X)^{1/3}$, take out precisely the rational axis ideals. Each gives $\eta=\nu=\mu=1$ and its contribution is
$$
          \frac{(1-1/p)^2}{d} A_{\rm ax}(p,q),\qquad
 A_{\rm ax}(p,q)=2\!\!\sum_{(n,274pq)=1}\frac{\chi_{-4}(n)}n
                     e^{-2\pi n^2/(\sqrt N p^2q)} .
$$
This last real number tends uniformly to $2(1-1/137)L(1,\chi_{-4})$ by bounded character sums and $q\gg p$. For a Teichmüller line with non-$\mu_4$ label, either its shortest vector has length $\ge p$, or a corresponding Gaussian integer $v$ has $0\ne\bar v^{\,4d}-v^{4d}\in p^2\mathbf Z[i]$. Thus $\lambda\gg(p^2/2)^{1/(4d)}$. On a special $\mu_4$ line the shortest allowable rational direction is an axis or the excluded diagonal (even norm); independent directions obey the $O(R/p^2)$ bound. In the negative $p$-line part of (2), after omitting the axes, the unrefined bound (3) with its multiplier $1/p$ already suffices. Consequently
$$
 A_d=\frac{(1-1/p)^2}{d} A_{\rm ax}(p,q)
       +O_N(e^{-c_1(\log X)^{2/3}}+p^{-1}+R/p^2) .                    \tag{5}
$$
The total of the small-divisor errors costs at most $D$ times the displayed bound. Over all divisors the term $R/p^2$ costs at most $\tau(p+1)O(p^{-3/100})=o((\log X)^{-100})$.

By the Brun--Titchmarsh and elementary divisor argument of the preceding theorem,
$\sum_{d\mid M,\ d>D}d^{-1/2}\le(\log\log X)^{-2}$ for all but $o(X/\log X)$ primes on $X<p\le2X$. This assertion is uniform in the choice of $q$. Exact Möbius inversion in (4)--(5) therefore shows that the faithful mean, with both $b,c$ restricted to nonzero residues, is
$$
            (1-1/p)^2 A_{\rm ax}(p,q)\,\varphi(M)/M+
                    o((\log\log X)^{-1})
$$
outside that exceptional set. Its main term is positive and $\gg1/\log\log X$. The same dyadic summation as before gives the stated density-one result. In particular at least one triple $(a,b,c)$ with $a$ faithful and $b,c$ nonzero has nonzero *genuine* central value.

Finally the automorphism of $\mathbf Q(\mu_m,\mu_p)$ fixing $i$ given by exponents $a^{-1}\bmod m$ and $b^{-1}\bmod p$ exists by CRT. It sends that normalized newform to $\theta(\psi\eta_p\nu_{p,i}\mu_q^{c/b})$. Critical-value Galois covariance carries nonvanishing to this form. This uses all angular components in (2), fixes the physical $p$-wild coefficient, and leaves the actual quotient $c/b\ne0$. It gives a rank-zero analytic partner on this mixed conductor, without asserting that the original mixed Heegner or Kato derivative is a unit in its integral lattice.
