# The dyadic pullback of the two complete Jacobi functions and its two ordinary logarithmic moments

Use the R43 marked functions $P_d=U^dt^{e_d}A_d(X)$, with $e_{137}=0,e_{219}=1,\ s=\Sigma/U,\ t=s',\ X=s^4=1/\wp^2,\ t^2=1-X$. This $e_d$ is an exponent, not the signed square constant of R43. Set $g=1+i$. Each row satisfies
$$
 P_d(gz)=R_d(z)P_d(z)^2,\qquad
 R_d=\frac{t^{d-2e_d}}{A_d(X)^2}
 \left(\frac{1+X}{1-X}\right)^{e_d}
 A_d\left(\frac{-4X}{(1-X)^2}\right).                                      \tag{1}
$$
The meromorphic factor in (1) is algebraic over the fixed elliptic function field (one can work on the fixed period-doubled elliptic curve on which $s,t$ are functions). At the identity its pole order is four. The variable and sections keep the actual old finite vectors in both rows.

**Verification of the dyadic formulas.** On $y^2=x^3-x,\ x=\wp(z), y=\wp'(z)/2$, translation by $T=(0,0)$ sends $x$ to $-1/x$. The $x$ part of the $1+i$ endomorphism is $(x-1/x)/(2i)$. This also follows directly from the addition law on $(x,y)$ and $(-x,iy)$. Thus $s(gz)=gs(z)/t(z)$, by squaring and matching the tangent. Differentiating, or using $t^2=1-X,\ t(0)=1$, gives $t(gz)=(1+X)/(1-X)$. Finally $U(gz)=U(z)^2t(z)$. To verify the multiplier, in R43's normalized lattice $U(\Omega(w+h))/U(\Omega w)=(-1)^{ab}\exp(\pi\bar h w+\pi |h|^2/2)$ for $h=a+ib$. The sign of $U(gz)$ on $h$ is $(-1)^{(a-b)(a+b)}=(-1)^{a+b}$, exactly the sign of $t$; the exponential factor is that for degree two. Both sides have simple zeros at the two non-$T$ nonzero half-periods; the double zero of $U^2$ at $T$ cancels both poles of $t$ there. Their quotient is an elliptic nowhere-zero holomorphic function, with value one at zero. Substitution proves (1).

**The actual remaining divisors.** Write $C_d=A_d/({\rm content}(A_d)\,X(X^2-2X+5))$ using positive content. The 31st-degree $C_{137}$ is irreducible modulo the Gaussian split prime 229, while its squarefree split-prime factor degrees modulo 13 are $2,2,27$. For 219 exact Euclidean division gives
$$
 C_{219}=(X+1)(X^2+6X-3)G,\qquad \deg G=48.
$$
Its factors $X+1$ and $X^2+6X-3$ label, respectively, half-preimages of $T$ under doubling and nontrivial three-torsion. Indeed $x(2Q)=(x^2+1)^2/(4x(x^2-1))$ and the three-division polynomial is $3x^4-6x^2-1$. The factor $G$ is irreducible modulo the Gaussian split prime 5 and has squarefree factor degrees $2,2,4,12,28$ modulo 13 (also $10,18,20$ modulo 17).

These checks require only the complete ascendant integer arrays in the R43 fixed-polynomial supplement. For a tiny independent Sage verifier, import its two literal lists without running its reconstruction and execute
~~~python
Q = PolynomialRing(QQ, 'x'); x=Q.gen()
c137,r=Q(A137).quo_rem(16*x*(x*x-2*x+5)); assert r==0
g219,r=Q(A219).quo_rem(64*x*(x*x-2*x+5)*(x+1)*(x*x+6*x-3)); assert r==0
for A,p,expected in [(c137,229,[31]),(c137,13,[2,2,27]),
                     (g219,5,[48]),(g219,13,[2,2,4,12,28])]:
    F=PolynomialRing(GF(p),'x')([GF(p)(v) for v in A.list()])
    assert F.degree()==A.degree() and F.is_squarefree()
    assert sorted(g.degree() for g,e in F.factor())==expected
~~~
Both polynomials are irreducible over $K=\mathbf Q(i)$, by their irreducible reductions at prime ideals of residue degree one. Their root fields over $K$ are not Galois abelian: the split prime over 13 is unramified (nonzero leading coefficient and squarefree reduction), whereas the degrees in a transitive abelian permutation orbit must all be equal for each Frobenius. For a torsion point $Q$, every $X(Q)=1/x(Q)^2$ finite at $Q$ is in a Galois abelian extension of $K$, since the action on $E[m]\simeq\mathcal O_K/(m)$ commutes with all CM endomorphisms. Every point above a root of either cofactor is consequently nontorsion. It gives a simple zero of $P_d$: the only branch values for $X$ are $0,1,\infty$, the fixed factors are disjoint, and the cofactors are separable. The image of such a point under $1+i$ is again nontorsion, so its multiplicity as a zero is at most one. Therefore all these points are actual poles in (1), with order at least one. The fixed factor is outside the torsion-supported Robert divisor used elsewhere in this topic.

**A nonzero logarithmic moment of the true translated row.** At every sufficiently large split $p$ on the R81 progressions, choose either embedding $i\in\mathbf Z_p$. Put $\chi=(\,\cdot\,/p)$ on units and $\ell(x)=\log\langle x\rangle/\log(1+p)$. Then $\chi(i)=1,\ \chi(g)=-1$ (the conjugate $1-i=-ig$ has the same sign). Write $\mu_d$ for the R43 bounded additive measure of $P_d$ in its true multiplicative formal frame. Let
$$
 M_d(T)=\int_{\mathbf Z_p^\times}(1+T)^{\ell(x)}\,d\mu_d,\qquad
 N_d(T)=\int_{\mathbf Z_p^\times}\chi(x)(1+T)^{\ell(x)}\,d\mu_d.
$$
Here $M_d(0)=0$ and $N_d(0)$ is a unit on both original rows by R81. For the fixed entire function $B_d=P_d(z)+P_d(gz)$, formally in the same additive logarithm, its actual measure is $\mu_d+[g]_*\mu_d$; this is the sum of the two actual marked evaluations, without assigning them a common Jacobi degree. Put $a=\ell(g)=\ell(2)/2$, nonzero in characteristic zero since $g^2=2i$ and $2$ is nontorsion. Functoriality of pushforward gives exact whole-series formulas
$$
 M_{B_d}=(1+(1+T)^a)\,M_d,\qquad
 N_{B_d}=(1-(1+T)^a)\,N_d.
$$
In particular, on this positive-density set, the true quadratic derivative of this fixed sum is simultaneously nonzero on both rows, with
$$
 N'_{B_d}(0)=-aN_d(0),\qquad v_p(N'_{B_d}(0))=v_p(2^{p-1}-1)-1 .
$$
This includes base-two Wieferich primes if present in the progression. The two first logarithmic moments of $B_d$ restricted to the actual square and nonsquare residue classes are respectively
$$
 M'_d(0)-aN_d(0)/2,\qquad M'_d(0)+aN_d(0)/2.
$$
Their difference is fixed by the quadratic unit and the logarithm of 2. Their half sum is the original principal derivative.

One can express the missing common part using (1) with no logarithm of a Jacobi function substituted for its measure. The functions $X$ and $C_d^\circ=X R_d$ are regular at zero. Their expansions in the CM formal parameter are bounded integral at all sufficiently large ordinary primes, since their rational denominators after cancellation have invertible leading constants in that fixed parameter. Write $\mu_X,\mu_{C^\circ_d}$ for the resulting ordinary additive measures. Multiplication of the genuine Amice transforms gives
$$
 \mu_X *_+ [g]_*\mu_d
       =\mu_{C^\circ_d} *_+ \mu_d *_+\mu_d                                  \tag{2}
$$
where the convolution is for addition on $\mathbf Z_p$. Actual principal Mellin differentiation on its right integrates
$\mathbf 1_{u+x+y\in\mathbf Z_p^\times}\ell(u+x+y)$ over all three variables. It is not the square of a single multiplicative Mellin integral. On the left the integrand is
$\mathbf 1_{v+gx\in\mathbf Z_p^\times}\ell(v+gx)$.
The right side retains the full algebraic old factor $C^\circ_d$ including its nontorsion poles. Formula (2) does not evaluate the sum of the two displayed half-class moments separately from their known difference. The original characteristic-zero nonvanishing remains open.

An independent verifier without Sage is supplied in [R84-nontorsion-polynomial-certificate.mjs](R84-nontorsion-polynomial-certificate.mjs). It performs the integer divisions using BigInt, checks squarefreeness by the polynomial derivative, and obtains each full factor-degree list by successive gcds with $X^{p^k}-X$. The root and global reviewer independently ran this computation on the registered literal tables, including the additional modulus 17, and obtained the stated lists.
