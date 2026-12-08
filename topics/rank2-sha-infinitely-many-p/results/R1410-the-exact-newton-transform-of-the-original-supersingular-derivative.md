# R1410 — 原超奇异首导的完整Newton换参、逐列精确代价与原点全部系数子列

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md)。以下保留全部证明正文。

# The exact Newton weights of the original supersingular derivative and the coefficient subsequences of its integral quotient

We retain the equal-degree sections, Néron parameter, integral rigidification and finite exclusions of [the original supersingular angular quotients](../notes/2026-12-08-the-integral-angular-quotients-of-the-original-theta-sections-on-the-supersingular-formal-group.md). We first compute the actual conversion from the integral invariant angular quotient at \(O\) to the characteristic-zero tower of Hermite derivatives. We then prove that every residue class of indices in the integral quotient has infinitely many unit coefficients at every sufficiently large inert \(p\). The two conclusions involve different normalizations; the conversion below gives the valuation of each individual column of their comparison.

Let \(e=p+1,\ q=p^2\), take \(\varpi^e=p\), and write \(B(z)=S_Z(z)^d\), \(Z=(-1,0),d=360\). Let \(s_0\) be a fixed, \(\mu_6\)-invariant section of the same line nonzero at \(O\), divided by its constant so that \(s_0(0)=1\). Write \(s\) for either physical section \(s_A,s_B\); in particular \(s(0)=0\). We allow any such reference until imposing the arithmetic comparison. For the two physical pairs we take the genuine references \(a_{5625}(2z)\) and \(G_{25}(2\delta z)\), respectively in the charts of \(s_A\) and \(s_B\), normalized at zero, when comparing to the signed functions. The optional algebraic reference \(\sigma^d x^{d/2}\) has value one but carries no signed normalization. Put \(u_{s,j}=s^{(j)}(0)\). Let \(w(t)=e^{-1}\sum_{v\in\mu_e}v^{-1}[v](t)\) be the integral coordinate with linear term \(t\), and let \(W=w(t)^e\). Use the *original unnormalized angular sums* in the quotient
\[
 G(W)=\frac{{\rm Avg}_{\mu_e}s}{{\rm Avg}_{\mu_e}s_0}
      =\sum_{\ell\ge1}g_\ell W^\ell\in\mathcal O[[W]].                 \tag{1}
\]
Its integrality comes from dividing both sums by \(B\) before inversion. In this note the independent Lie variable is always \(z=\log_E(t)\). The symbol \(H=z^e/p\) below denotes a scaled variable and does not denote a central value.

## Separating the unique supersingular pole in the logarithm

Define \(\beta=p[z^e]\log B(z)\). The even normalized section \(B\) satisfies
\[
       (\log B)''=-d\,x(P(z)+Z).
\]
For \(n\ge2\), its log coefficient is consequently \(-d[z^{n-2}]x(P(z)+Z)/(n(n-1))\); odd coefficients vanish. With the Néron derivation \(D\), the supersingular Cartier computation gives
\[
 D^{p-1}x=-\kappa,\qquad \kappa=\binom{(p-1)/2}{(p-2)/3}\ne0\bmod p .
\]
Indeed \(\mathcal C(dx/(2y))=0\), and \(\mathcal C(x\,dx/(2y))=\kappa\, dx/(2y)\) by selecting the \(x^{p-1}\) coefficient in \(x(x^3+1)^{(p-1)/2}\). The identity \((\mathcal C(f\,dz)/dz)^p=-D^{p-1}f\) in this supersingular frame gives the displayed sign. This commutes with translation by \(Z\). Thus \(\beta\equiv-d\kappa\bmod p\) by Wilson. [Jacobi restricted power calculation](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md).

Write the formal exponential in the parameter \(t\) as \(t(z)=z+\sum_{n\ge2}a_n z^n\). Its coefficients satisfy \(v(a_n)\ge-(n-1)/(q-1)\), with \(v(p)=1\). In \([p](t(z))=t(pz)\) the linear coefficient of \([p]\) is \(p\), its coefficients of degrees \(2,\ldots,q-1\) are divisible by \(p\), and all remaining coefficients are integral. Induction on \(n\) works after division by \(p^n-p\): a term of degree \(j\) in \([p]\) before division has product loss at most \((n-j)/(q-1)\); for \(j\ge q\) the additional loss one is paid by \(j-1\ge q-1\). The Taylor series of the algebraic function \(x(P+Z)\) in \(t\) is integral because \(Z\ne O\). Its \(z^j\) coefficient therefore has valuation at least \(-j/(q-1)\), and is integral for \(j<q-1\) by unramifiedness.

In the scaled variable \(z=\varpi X\), every positive term in \(\log B(\varpi X)-\beta X^e\) has valuation strictly greater than \(1/(p-1)\). For \(2\le n<q\) the exponential-coordinate coefficient just discussed is integral. The even \(n\) with \(p\mid n(n-1)\) start at \(p+1\), removed by definition, then at \(2p\); the loss in this range is at most one. For the other \(n\), use \(2/e>1/(p-1)\). For \(n\ge q\) the lower bound is \(n/e-(n-2)/(q-1)-\lfloor\log_p n\rfloor\); it exceeds \(1/(p-1)\) and grows linearly for large \(p\). On each \(p^j\le n<p^{j+1}\), \(j\ge2\), use the lower bound \(p^j(p-2)/(p^2-1)-j\), increasing from a number \(>1\). These inequalities continue to hold on a slightly larger closed \(X\)-disk (with a \(p\)-dependent radius). The exponential of this remainder is therefore a convergent, overconvergent series there, reducing to one on the unit disk. The individual \(\exp(\beta X^e)\) used in coefficient identities is a *formal* exponential.

For any fixed section \(s_C=B F_C\) in our common line, \(F_C(P(\varpi X))\) is overconvergent in \(X\), integral on the closed unit disk and reduces there to \(F_C(O)\). This follows from the exponential estimate and the integral Taylor expansion of \(F_C\). Projecting to degrees divisible by \(e\) gives
\[
 A_C(H)=\exp(-\beta H)\,{\rm Avg}_{\mu_e}(s_C)(\varpi X),
                    \qquad H=X^e,\qquad
 A_C\in\mathcal O\langle H\rangle^\dagger,\quad A_C\equiv s_C(0)\pmod p .
                                                                         \tag{2}
\]
The reduction first holds modulo \(\varpi\); each coefficient at \(X^{e j}\) is unramified since \(\varpi^{e j}=p^j\). Similarly \(w(t(z))=e^{-1}\sum_v v^{-1}t(vz)=z+\sum_{j\ge1}a_{1+ej}z^{1+ej}\). The same exponential estimate shows
\[
                  W(\varpi X)=pH V(H),\qquad
          V(H)\in1+pH\mathcal O\langle H\rangle^\dagger .                \tag{3}
\]
Indeed \(p^j a_{1+e j}\) has valuation at least \(j-j/(p-1)>0\) and increasing linearly. The constant of \(V\) equals one. In particular \(A_s=A_0\,G(pH V(H))\), an exact identity of convergent germs with their specified positive radii.

## The whole \(p^h\) conversion and the exact cost of each input coefficient

For \((k)_j=k(k-1)\cdots(k-j+1)\), define
\[
 \mathscr D_C(k)=\sum_{j\ge0}(k)_j\beta^{-j}[H^j]A_C(H),\qquad
 \mathscr D_C(k)=\frac{p^k k!}{(e k)!\,\beta^k}u_{C,e k}
                       \quad(k\in\mathbf Z_{\ge0}).                     \tag{4}
\]
The second equality follows by multiplying (2) by the formal exponential and taking a single coefficient; the sum then terminates. The first series converges on the entire closed \(p\)-adic unit weight disk in the Taylor variable \(k\): the integral polynomials \((k)_j\) have Gauss norm at most one and the coefficients of \(A_C\) decay exponentially. It and its termwise derivative converge on a slightly larger disk as well. In particular \(\mathscr D_0(k)\equiv1\bmod p\) on the closed unit disk. This gives the exact valuation
\[
             v(u_{0,e k})=v((ek)!)-k-v(k!)
                       =v(k!)+v\binom{(p+1)k}{k}                        \tag{5}
\]
for all \(k\ge0\), including arbitrary base-\(p\) carries. This is an absolute statement about the indicated actual reference *Hermite derivative*. Any transfer of an absolute scale to a primitive \(L\)-value needs its own fixed period normalization. The quotient (4) uses exactly the same factorial, \(\beta\) and \(p^k\) on both sections.

From (2)–(4) one obtains
\[
 \mathscr D_s'(0)=\sum_{\ell\ge1}g_\ell\lambda_\ell,\qquad
 \lambda_\ell=p^\ell\sum_{j\ge\ell}
 (-1)^{j-1}(j-1)!\beta^{-j}[H^{j-\ell}] A_0(H)V(H)^\ell .
                                                                         \tag{6}
\]
This identity also follows directly along \(k=p^a\) or \(k=2p^a\) as \(a\to\infty\) by analyticity and \(\mathscr D_s(0)=0\). Interchanging the sums is valid: the coefficients inside the inner bracket are integral, \(p^\ell(j-1)!\) tends uniformly to zero as \(j\to\infty\) for \(1\le\ell\le j\), and the \(g_\ell\) are integral. The diagonal bracket is one, whereas all \(j>\ell\) brackets are multiples of \(p\) by (2)–(3). Hence
\[
 \frac{\lambda_\ell}{p^\ell(\ell-1)!}
       \equiv(-1)^{\ell-1}\beta^{-\ell}\pmod p,\qquad
                   v(\lambda_\ell)=\ell+v((\ell-1)!).                  \tag{7}
\]
The exact change of variable includes the reference in every column. For instance \(\mathscr D_s'(0)/p\equiv g_1/\beta\bmod p\).

For each of the physical pairs \((C,C_0)=(225,5625),(-200,25)\), the full scalar-five comparison applies at \(6\mid ek\), hence at every index used here. Take the actual common degree-360 charts specified above. Their fixed scales and their relative period powers are units away from fixed primes. The established signed specialization gives
\[
 v\!\left(\frac{\mathscr L_{C}(\nu_{ek})}{\mathscr L_{C_0}(\nu_{ek})}\right)
   =2v\!\left(\frac{\mathscr D_s(k)}{\mathscr D_0(k)}\right)
\]
at positive matching weights. In particular if the usual primary group is infinite, the established corank bound and parity force the left side to be at least \(4(1+v(k))\). Along \(k=p^a\), division by \(k\) and passage to the limit in (4) force \(\mathscr D_s'(0)=0\). Conversely a nonzero (6) suffices for finiteness by the same bound. The analytic comparison does not require an identity of the complex signs of Hermite derivatives at different weights. [All six-divisible weights with both specified rank-zero references](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md), [whole signed specialization at the two axes, (6)–(7)](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md).

Here is a precise limit on transporting the bad valuations by this change of input. As a functional on bounded integral \(G\) of constant zero, (6) has first column of valuation one and all other columns of valuation at least two. For arbitrary prescribed tail \(g_\ell,\ \ell\ge2\), there is exactly one \(g_1\in p\mathcal O\) making (6) zero. It has the same residue as any other \(g_1\in p\mathcal O\). Indeed the required number is \(-\lambda_1^{-1}\sum_{\ell\ge2}g_\ell\lambda_\ell\). In this example the *whole* growth \(v(\mathscr D_s(k))\ge2(1+v(k))\) is also paid, not merely its derivative consequence: \(G(pH V)\) has all coefficients in \(p^2\), so \(\mathscr D_s(k)\in p^2\mathcal O\langle k\rangle\). Since its constant and linear Taylor terms are zero, it belongs to \(p^2 k^2\mathcal O\langle k\rangle\). This illustrates the downwards loss of information in (7) using the exact transform. The prescribed physical \(s\) has a fixed \(g_1\); changing this coefficient constructs a different formal input, not a new physical section. To bound the original derivative one must still evaluate the actual linear combination (6).

## Exact inseparable degrees at the \(p^a\) Hasse steps

All fields in this section have characteristic \(p\). Take one \(u\in\mu_e\setminus\mu_6\), the pair of formal points \(P_1=P(t),P_2=[u]P(t)\), and \(F=k(E^2)\) embedded in \(k((t))\) by the pair. Dominance is (4) of the whole-disk note. Write \(y=\overline{B([u]P)/B(P)}\), \(D\) for the invariant formal derivation, and \(R=D^{p-2}x\) on \(E_k\). The group translation notation \(P+Q\) means formal addition; use \(v=t(Q)\) as the independent increment. Define
\[
 \frac{y(P+Q)}{y(P)y(Q)}=\sum_{j\ge0}c_j(P)v^j,\qquad c_0=1 .
\]
The \(p\)-power indices have exact inseparability levels:
\[
 c_j\in F^{1/p^{a+1}}\quad(0\le j<p^{a+1}),\qquad
 c_{p^a}\in F^{1/p^{a+1}}\setminus F^{1/p^a}\quad(a\ge0).              \tag{8}
\]
In particular these are actual statements about the full translation expansion at its generic point, including the original marked sigma lift.

First \(c_1=dG\), \(G=d^{-1}Dy/y\), since \(y\) is even and \(v=z+O(z^2)\) in low characteristic-zero order. The formal series \(y\) has an integral \(d\)-th root with constant one. In characteristic \(p\), \(D^p=0\) on the elliptic function field and on its Laurent completion (it is a continuous derivation when raised to its restricted power). The scalar Jacobson formula, or conjugation of \(D^p\) by this \(d\)-th root, gives \(G^p=-D^{p-1}G\). Before reduction, the second log derivative gives
\(DG=-u^2 x(P_2+Z)+x(P_1+Z)\); this identity is integral. Therefore
\[
 G^p=\bar u^{\,p} R(P_2+Z)-R(P_1+Z).                                 \tag{9}
\]
On \(E^2\) the right side has nonzero ordinary exterior differential, since \(D R=-\kappa\) and the two factor differentials are independent. Thus it is not a \(p\)-th power in \(F\). For \(j<p\) the Taylor coefficients in invariant Lie parameter result from \(D^j y/y\) by division by \(j!\), and convert integrally to \(v\) through degree \(p-1\). They are in \(F^{1/p}\), since \(G\) is there and its derivative already lies in \(F\). This proves the bottom of (8).

To control the carries, use the two-variable rational function on \(E\times E\)
\[
 \mathcal R_p(P,Q)=
 \frac{B(pP+Q)B(P)^p B(Q)^{p-1}}{B(pP)B(P+Q)^p}.
\]
The two diagonal degrees as well as the mixed degree of its polarization vanish. The reduced theta multipliers cancel directly: the coefficient sums for the squares of \(P,Q\) and for \(PQ\) are respectively \(p^2+p-p^2-p,\ 1+p-1-p,\ p-p\); all signs disappear in degree \(d\). Its fixed divisor of pullbacks is defined over the original field and its rigidification at \((O,O)\) is one. None of its horizontal zeros or poles meets this formal origin in the good model. Consequently it and its inverse are integral there. Its reduction is an honest rational function. Moreover it has zero exterior differential in the \(P\)-direction after reduction. Indeed the characteristic-zero logarithmic derivative in that variable is
\[
 p d\,\{C(pP+Z,Q)-C(P+Z,Q)\},\qquad
 C(U,V)=\frac{y(U)-y(V)}{x(U)-x(V)} .
\]
This follows from the zeta addition law and cancels the term depending on \(Q\) alone. Both rational slopes are integral at the generic point of the special fiber; there \([p]\) is a nonconstant isogeny. This proves the differential claim without dividing a supersingular sigma series modulo \(p\).

Let \(r_j(P)\) be the coefficients in \(v\) of
\(\bar{\mathcal R}_p(P_2,[u]Q)/\bar{\mathcal R}_p(P_1,Q)\). Then \(r_0=1\) and \(r_j\in F^p\): they are rational functions of the two independent points, and their exterior derivatives in both of these directions vanish. Write \(\tau(c)(P)=c([p]P)\). Substitution into the exact two-variable identity gives
\[
                   \tau(c_j)=\sum_{pl\le j}r_{j-pl}c_l^p .              \tag{10}
\]
On both factors \([p]\) reduces to minus the square of absolute \(p\)-Frobenius in the fixed \(\mathbf F_p\) model. Indeed the cube map is bijective over \(\mathbf F_p\), giving trace zero. Thus \([p]t=-t^{p^2}\). On the ambient algebraically closed constant field, inversion of \(t\) in sign and coefficientwise field Frobenius inverse preserve \(F\) (and every \(F^{1/p^j}\)); the graph is preserved by simultaneous negation and by \(p^2\)-Frobenius on the coefficients of its formal maps. Consequently \(\tau\) changes inseparability levels by two, with \(\tau(F)=F^{p^2}\). Applied to series in \(k((t))\), membership of \(\tau(c)\) at a specified level implies the corresponding membership two levels higher for \(c\), by taking the unique \(p^2\)-th root and undoing these automorphisms. For \(j=p\) in (10), \(c_1^p\in F\setminus F^p\) and every other term is in \(F^p\). For \(j=p^a,\ a>1\), the term \(c_{p^{a-1}}^p\) lies in \(F^{1/p^{a-1}}\setminus F^{1/p^{a-2}}\) by induction, whereas all the other terms belong to the smaller field. The same recursion with arbitrary \(j\) gives the upper bounds of (8).

One may identify the exact field generated in (8). In \(E_k^2\) take the closed rank-\(p^r\) subgroup which is the graph of \([u]\) on \(\ker({\rm Fr}_E^r)\). Its translation invariants in \(F\) are \(F\cap k((t^{p^r}))\): the graph action is substitution by \(P+Q\) modulo \(v^{p^r}\), and equality with the constant term for this translation is equivalent to the same equality for \(t\mapsto t+v\), since \(t(P+Q)-t(P)\) has invertible \(v\)-linear term. A Laurent series with that invariance is exactly a series in \(t^{p^r}\), by binomial extraction. Equality can be tested after the injective evaluation on the graph (tensor with \(k[v]/v^{p^r}\)). The quotient by this finite flat subgroup has degree \(p^r\), whereas \([F:F^{p^r}]=p^{2r}\). Therefore \([F^{1/p^r}\cap k((t)):F]=p^r\) and this whole field equals \(F(c_{p^{r-1}})\) by (8). At \(P=O\) the original two-variable quotient has value one in \(v\), so all its positive coefficients specialize to zero there. The next argument recovers information at the original center by a different construction.

## Every residue class of coefficients in the original integral quotient

Here we prove that for every \(a\ge1\) the following \(p^a\) series taken *at the original origin* are linearly independent over the algebraic closure \(L\) of the joint graph function field from the first note:
\[
        \sum_{k\equiv r\ (p^a)}\bar g_k W^k,\qquad 0\le r<p^a .        \tag{11}
\]
Each is transcendental over \(L\). In particular each residue class contains infinitely many unit \(g_k\), including the classes \(p^a\mid k\) for arbitrarily large \(a\).

We specify the joint graph because separability of its projections matters here. Let \(T=\mathbf Q(\mu_e)\supset K\), \(g=[T:K]\), and choose a basis \(\nu_1,\ldots,\nu_g\) of \(\mathcal O_T\) over the principal ideal ring \(\mathcal O_K\). Use the fixed embedding at the study place, under which these elements belong to \(\mathcal O_{K,p}\): \(p\equiv-1\bmod e\) has residue degree two, and it splits completely over the unique prime of \(K\) above \(p\). The representatives \(u_i\) of \(\mu_e/\mu_6\) span \(\mathcal O_T\) over \(\mathcal O_K\), since all powers of a primitive root occur after multiplication by scalar units. Write \(u_i=\sum_j a_{ij}\nu_j\), \(a_{ij}\in\mathcal O_K\). These rows have a left inverse as a map of free modules from \(g\) coordinates to \(e/6\). They give a split embedding \(E_k^g\to E_k^{e/6}\) with coordinate maps \(l_i=\sum_j[a_{ij}]\).

The formal point with components \([\nu_j]P\) is dense in \(E^g\). Otherwise its abelian closure would be proper, so there would be a nonzero row of rational endomorphisms \(b_j\) with \(\sum_j b_j[\nu_j]=0\) on that point (take the abelian quotient and an elliptic isogeny factor). The rational endomorphism algebra of the supersingular special fiber is \(K+K\Phi\), where \(\Phi\) is its degree-\(p\) Frobenius. Indeed \(\Phi a=\bar a\Phi,\ \Phi^2=-p\); these four independent rational directions fill the dimension bound from the two-dimensional auxiliary Tate module. In the formal rational endomorphism ring the corresponding two summands \(K_p\) and \(K_p\Phi\) are still independent, since a nonzero element in the second summand induces conjugation on \(K_p\). The asserted row relation would give two separate \(K\)-linear relations on the \(\nu_j\) and their local conjugates. Local conjugation on \(T\) here is exactly complex conjugation. Both lists are independent over \(K\), a contradiction. Therefore the joint graph \(A\) is the displayed embedded copy of \(E^g\).

For \(u_i\notin\mu_6\), the projections \((l_1,l_i):A\to E^2\) are separable at their generic points. Reduce the row vectors in \(\mathcal O_T/p\simeq\prod_{\gamma\in{\rm Gal}(T/K)}\mathbf F_{p^2}\). They are the vector of ones and the reductions of the conjugates \(\gamma(u_i)\). Since \(u_i\notin K\) at least two conjugates differ, and distinct \(e\)-th roots stay distinct modulo \(p\). The rows are independent on Lie algebras, hence the dominant homomorphism is smooth. In particular \(F_A=k(A)\) is separably generated over each such \(F=k(E^2)\). The strict degree in (9) persists after this base extension.

In fact the \(D_i=l_i^*(d[-Z])\) are linearly independent numerical divisor classes on \(A\) over \(\mathbf Q\). Under the product principal polarization their attached symmetric homomorphisms have matrices \(d\,(\bar a_{ij}a_{ik})_{jk}\), by pullback and the CM Rosati involution. A relation with integer coefficients \(n_i\) would imply
\[
             \sum_i n_i\,\overline{\gamma(u_i)}\,\gamma'(u_i)=0
                         \quad(\gamma,\gamma'\in{\rm Gal}(T/K)).
\]
Indeed multiply the matrix identities by the appropriate conjugates and embeddings of the basis coordinates and sum. The appearing exponents are all residue classes divisible by six modulo \(e\): given \(6b\), choose \(s\equiv1\bmod6\) such that both \(s,s+6b\) are prime to \(e\). At each other prime dividing \(e\) one needs only avoid \(0,-6b\); the Chinese remainder theorem supplies \(s\). Then \(s,s+6b\) represent two members of \({\rm Gal}(T/K)\). Fourier inversion on \(\mu_e/\mu_6\) now gives \(n_i=0\) for all \(i\). This calculation is in the characteristic-zero numerical divisor group, including when the underlying variety is the special fiber.

It follows that \(y_i=\bar M_{u_i}\) for \(i>1\) are algebraically independent over \(L\). Indeed the power-map argument of the first note shows their locus over \(L\) is a torus coset. Any nontrivial character constant on this coset would give \(\prod_{i>1}y_i^{n_i}\in L^\times\). Apply the bounded-ramification divisor argument (8) of that note to this product: use the multiplier \(\prod c_i^{n_i}\) in that argument and \(D=\sum_{i>1}n_i(D_i-D_1)\). It would force \([D]=0\) numerically. This contradicts the independence just proved.

After canceling the rigidifying factor the reduction of (1) is therefore a quotient of two linear polynomials in independent variables \(y_2,\ldots,y_{e/6}\), with \(y_1=1\):
\[
    \bar G=\frac{\sum_i y_i\,\bar F_s(l_i)}{H_0},\qquad
           H_0=\sum_i y_i\,\bar F_0(l_i).
\]
All coefficients are in \(F_A\); the factors \(6/e\) cancel. The linear denominator \(H_0\) is irreducible, and the numerator does not vanish along its generic zero: proportionality would put the nonconstant \(F_s/F_0\) on one factor equal to its value on an independent factor. Moreover \(D H_0\) does not vanish along that divisor. Indeed on the identity branch its logarithmic coefficient is \(D\log \bar F_0(l_1)\in F_A\); on the \(i\)-th branch it is \(D\log \bar F_0(l_i)+dG_i\), and \(G_i\notin F_A\) by (9) and separability of the projection. These coefficients cannot all be equal. Here \(D\) is the actual invariant derivation on the formal curve; it acts on each coordinate rational function through \(l_i\) by \(\bar u_i D_E\).

For the higher translations use the Taylor operator in the coordinate \(W\) at its generic point. Both \(W\) and all coefficients of \(W(P+Q)\) in \(v\) belong to \(F_A\): \(w\) is a weighted finite sum of rational parameters on the factors and their scalar-unit translates. Since \(D W\ne0\), the change from \(v\) to \(W(P+Q)-W(P)\) is formally invertible over \(F_A\). Every coefficient of the resulting translation of \(y_i\) belongs to \(y_i L\), by (8) and the identity defining \(c_j\) (the coefficients of \(y_i(Q)\) are constants). Every translated numerator and denominator coefficient is consequently a polynomial in the independent \(y_i\) over \(L\). This uses only Taylor expansions of the particular rational functions and multipliers in question, and needs no extension of a characteristic-\(p\) derivation to an algebraic closure.

The \(j\)-th Hasse derivative \(\partial_W^{[j]}\bar G\) thus has a pole of order exactly \(j+1\) along \(H_0=0\) in \(L(y_2,\ldots,y_{e/6})\). Expand the translated reciprocal by a geometric series: the unique term with denominator power \(j+1\) has numerator equal to the original numerator times \((-\partial_W H_0)^j\), which is nonzero modulo \(H_0\) as just proved. The lower Taylor terms have smaller pole orders. This argument includes \(j\ge p\) and uses divided derivatives without a \(j!\) denominator in the residue field.

For \(0\le j<p^a\) the operators \(W^j\partial_W^{[j]}\) multiply the \(k\)-th coefficient by \(\binom{k}{j}\) modulo \(p\). These functions of \(k\bmod p^a\) form a basis of all functions on those classes (Lucas and the unitriangular matrix on \(0,\ldots,p^a-1\)). An invertible linear transformation over \(\mathbf F_p\) therefore takes the list of their outputs to the list (11). Each nonzero linear combination of the former list with coefficients in \(L\) has a pole, by the distinct pole orders and \(W\in F_A^\times\). This proves the claim, including transcendence of each subseries and linear independence of all their classes modulo \(L\). If one subseries had finite support it would be a polynomial in \(W\) and belong to \(L\); thus each contains infinitely many unit coefficients of the original integral quotient at its specified center. Formula (7) measures their cost in the physical signed-weight derivative. In particular the abundance at the large indices does not eliminate the cancellation with the fixed first coefficient in (6).


## 同号补篇：同一个固定Euler原函数、原角障碍与两型完整半径

完整源稿及二维补证见 [固定原函数的完整证明](../notes/2026-12-08-a-fixed-euler-primitive-for-the-original-mellin-derivative-and-its-full-local-radius.md)。以下保留物理trivial角与原首导的真实等价，以及为何同一未经投影的原函数不能直接用于跨素数半径论证；本补篇不改原Selmer判据。

# A fixed Euler primitive for the original Mellin derivative, its supersingular angular obstruction, and its full local radius

Let \(E:y^2=x^3+1\), \(z=\int dx/(2y)\) with tangent one, and \(d=360\). Work with either one of the two original sections
\[
 s_A(z)=-27s_{225}(2z)/64,\qquad s_B(z)=h_{-200}(\delta z).
\]
They have order six at the origin and algebraic Taylor coefficients in this frame. For the supersingular comparison take the actual corresponding rank-zero reference \(s_0\) from the pair \((225,5625)\) or \((-200,25)\), scaled to \(s_0(0)=1\). Put \(Z=(-1,0)\) and \(B(z)=S_Z(z)^{360}\), \(B(0)=1\). We use the fixed characteristic-zero germ
\[
 I_s(z)=\int_0^z s(v)\,\frac{dv}{v}
       =\sum_{m\ge1}\frac{s^{(m)}(0)}{m!\,m}z^m .                     \tag{1}
\]
Its integrand is regular at the origin. Both \(I_s\) and \(I_s/B\) have fixed algebraic Taylor coefficients. This is the same operation on the same section at every place. [Two physical axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md), [equal-degree normalization](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md).

## The trivial angular component at an inert prime

Let \(p>7\) be a sufficiently large inert prime, \(e=p+1\), \(\varpi^e=p\), \(z=\varpi X\), and \(H=X^e\). All valuations have \(v(p)=1\). Define the projection
\[
 P_r f(X)=e^{-1}\sum_{u\in\mu_e}u^{-r} f(uX).
\]
Write \(\beta=p[z^e]\log B\), which is a unit. In the scaled disk write
\[
 E_s(X)=e^{-\beta H}s(\varpi X),\qquad E_B(X)=e^{-\beta H}B(\varpi X).
\]
The two exponential factors in these identities may initially be treated as formal series. The supersingular logarithm calculation shows \(E_B\) is an analytic unit on a closed disk of radius strictly larger than one. The function \(s/B\) is algebraic regular near \(O\), and \(t(\varpi X)\), in \(t=-x/y\), converges there after decreasing the radius slightly. Thus \(E_s\) is overconvergent on the unit \(X\)-disk. In particular \(P_0 E_s=A_s(H)\) is overconvergent in \(H\), belongs to \(\mathcal O\langle H\rangle\), and \(A_s(0)=0\). All choices are those of [the exact Newton conversion, (2)–(7)](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md).

Set
\[
 Y(H)=e\,e^{-\beta H}P_0(I_s(\varpi X)).
\]
Equation (1) and \(X\,d/dX=eH\,d/dH\) give
\[
 Y'(H)+\beta Y(H)=F(H),\qquad F=A_s(H)/H,\qquad Y(0)=0.             \tag{2}
\]
If \(F\) converges on a closed disk of radius \(R>1\), then
\(\|F^{(j)}\|_R\le |j!|R^{-j}\|F\|_R\). Consequently the series
\[
 Y_{\rm an}(H)=\sum_{j\ge0}(-1)^j\beta^{-j-1}F^{(j)}(H)
\]
converges there, solves (2) without the initial-value condition, and is the unique solution convergent on such a disk. Indeed every formal homogeneous solution is a constant times \(\exp(-\beta H)\), whose radius is precisely \(p^{-1/(p-1)}\). Writing \(a_j=[H^j]A_s\) gives
\[
 Y_{\rm an}(0)=\sum_{j\ge1}(-1)^{j-1}(j-1)!\beta^{-j}a_j
               =\mathscr D_s'(0).
\]
The final equality follows by differentiating the original convergent Newton transform \(\mathscr D_s(k)=\sum_j (k)_j \beta^{-j}a_j\) at \(k=0\), with \((k)_j\) the falling factorial. Hence
\[
      e\,e^{-\beta H}P_0 I_s(\varpi X)
       =Y_{\rm an}(H)-\mathscr D_s'(0)\exp(-\beta H).                 \tag{3}
\]
This identifies the original signed derivative test with an explicit extension property of (1). If \(\mathscr D_s'(0)=0\), the left side extends over a closed \(H\)-disk of radius greater than one. If it is nonzero, its \(H\)-radius is exactly \(p^{-1/(p-1)}\). One can equivalently use the integral angular reference: divide \(e P_0 I_s\) by \(P_0 s_0\); the resulting series is the left side of (3) divided by \(A_0(H)=e^{-\beta H}P_0s_0(\varpi X)\). This last factor is an overconvergent unit on a slightly larger disk because \(A_0\equiv1\bmod p\) and \(A_0(0)=1\). The signed control implication is that an infinite usual primary group forces the first case. The converse from this case alone is not needed. [All six-divisible weights and both actual local references](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

## A different angular component determines the radius of the fixed primitive

This part applies to any nonzero fixed section in the same line which vanishes at the origin. Denote its exact vanishing order by \(r\) and its leading coefficient in \(z\) by \(c_r\). Exclude the fixed primes dividing \(c_r\), and suppose \(p>r+1\). The two original sections have \(r=6\); their equal-leading difference has \(r=12\). In the \(r\)-component write
\[
 P_r E_s(X)=\varpi^r X^r A_r(H),\qquad
 A_r(H)=\sum_{j\ge0}a_{r,j}H^j,\qquad
 A_r\equiv c_r\bmod p.                                                \tag{4}
\]
For the last congruence write the algebraic part \(s/B=t^rF_*(t)\) with \(F_*\) integral and \(F_*(0)=c_r\). The supersingular exponential estimate
\(v([z^n]t(z))\ge -(n-1)/(p^2-1)\) gives \(t(\varpi X)/\varpi\equiv X\) modulo the maximal ideal on the closed unit disk. Also \(E_B\equiv1\) there. After division by \(\varpi^r\) the projected coefficients in (4) belong to the original unramified coefficient field: terms of degree \(r+ej\) acquire a factor \(\varpi^{ej}=p^j\), including the powers \(p^{-1}\) from the formally removed exponential. Reduction in the maximal ideal therefore gives the asserted congruence modulo \(p\) for those coefficients. The series \(A_r\) still converges on a disk of radius \(>1\).

Write \(e\,e^{-\beta H}P_r I_s(\varpi X)=\varpi^r X^rY_r(H)\), and put \(\alpha=r/e\). This time the equation is
\[
 H Y_r'+(\alpha+\beta H)Y_r=A_r.
\]
With \(\alpha^{\overline j}=\alpha(\alpha+1)\cdots(\alpha+j-1)\) and \(\alpha^{\overline0}=1\), its unique formal power-series solution has
\[
 [H^j]Y_r=
 \frac{(-\beta)^j}{\alpha^{\overline{j+1}}}
   \sum_{i=0}^j(-1)^i\beta^{-i}\alpha^{\overline i}a_{r,i}.          \tag{5}
\]
Every partial sum in (5) is a unit by (4). Since \(e\) is prime to \(p\), among the \(j+1\) integers \(r,r+e,\ldots,r+ej\) the number divisible by \(p^b\) differs from \((j+1)/p^b\) by at most one. There are \(O(\log j)\) possible \(b\), so \(v(\alpha^{\overline{j+1}})=(j+1)/(p-1)+O(\log j)\). In particular the exact radius of \(Y_r\) in \(H\) is \(p^{-1/(p-1)}\). This component persists regardless of the value of \(\mathscr D_s'(0)\).

It follows that the full, fixed germ \(I_s/B\), in the unscaled \(z\) variable, has exact convergence radius
\[
                       R_p=p^{-p/(p^2-1)}.                            \tag{6}
\]
For an upper bound, an extension to a larger disk would give an extension of \(e^{-\beta H}I_s=(I_s/B)E_B\) there, after restricting within the domain where \(E_B\) is an analytic unit. Finite angular projection preserves the disk, contradicting (5). For the lower bound, \(s=e^{\beta H}E_s\) converges on the open disk giving (6). Coefficientwise division by \(m\) in (1) preserves every strictly smaller convergence disk. The factor \(B^{-1}=e^{-\beta H}E_B^{-1}\) also converges there. The change between \(z\) and the integral curve parameter \(t\) and its inverse are analytic isometries on every closed disk strictly inside \(p^{-1/(p^2-1)}\), by the exponential estimate and formal inversion on smaller disks. This includes disks strictly larger than (6), so (6) holds in the intrinsic integral parameter as well. For a fixed finite number of successive Euler primitives, the same upper bound persists: on a larger candidate disk the operator \(z\,d/dz+zB'/B\) would take the final normalized primitive back to the normalized first primitive. Its coefficient is analytic there after shrinking because \(zB'/B=e\beta H+zE_B'/E_B\).

## The ordinary split ray and the adelic estimate

On the original ordinary split ray take the physical prime \(\pi\) and the common integral torus coordinate \(T\) with \(z(T)=\Omega_*\log(1+T)\), \(\Omega_*\) a unit. The bounded theta measure and the half-period rigidification give analytic continuations of \(s,B\) on \(|T|<1\). The function \(B\) has no zero in this disk. Indeed it has unit constant term and integral coefficients by the ordinary theta construction for this half-period frame. For either original row, \(s/B\) is a fixed rational function on \(E\) whose zeros and poles are supported on fixed old torsion, other than the allowed zero at \(O\). Thus \(s(T_*)\ne0\) at every nontrivial connected point \(T_*=\zeta_p-1\). The same conclusion applies for any fixed nonzero linear combination at all sufficiently large split primes: the finitely many geometric zeros of the corresponding fixed section cannot be nonzero \(p\)-torsion for infinitely many \(p\).

If \(I_s/B\) extended to a disk containing \(T_*\), then \(I_s\) would do so and its derivative would have zero residue at \(T_*\). But continuation of its defining differential from (1) gives
\[
                        dI_s=s(T)\,d\log(z(T)).
\]
The logarithm has a simple zero at \(T_*\), so the residue is \(s(T_*)\ne0\). This rules out even meromorphic continuation across that point. Conversely the integral in (1) converges on every closed disk strictly inside \(|T_*|=p^{-1/(p-1)}\) by the analytic inverse between \(z\) and \(T\) there, boundedness of \(s(T)\), and coefficientwise integration. Hence the raw fixed primitive has exact radius \(p^{-1/(p-1)}\) on this ordinary ray even when the original Mellin derivative vanishes. The ordinary centered group-ring primitives use projections depending on \(p\). [Ordinary bounded measures](../notes/2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md), [mixed centered primitives with their Euler factors](../notes/2026-12-08-simultaneous-integrality-of-the-centered-primitive-on-products-of-the-original-split-cm-rays.md).

In particular the product of the intrinsic radii of this one fixed full germ already vanishes over the inert primes: the logarithm of its inverse contains \(\sum_{p\ {\rm inert}}p\log p/(p^2-1)=+\infty\). This is independent of the Selmer hypothesis, and the fixed finite list of Euler primitives cannot change it. It does not establish a bound for a different formal germ or for angular projections depending on \(p\). Formula (3) is a genuine place-by-place equivalence for the physical projection. A common projection or a different fixed geometric object is still required to convert the split and inert statements into a positive adelic radius for an algebraicity criterion.

## The full two-dimensional test at the first two fixed angular degrees

The congruence underlying (4) holds at any fixed degree \(r>0\), whether or not the lower Taylor coefficients of \(s\) vanish. For all sufficiently large inert primes and either physical row, put \(A_{s,r}=\varpi^{-r}X^{-r}P_r E_s(X)\). Then \(A_{s,r}\) is integral and overconvergent, and
\[
                       A_{s,r}(H)\equiv [z^r]s\pmod p .               \tag{7}
\]
Here \(r<e\). To check omitted high degrees explicitly, in the Gauss norm of the unit \(X\)-disk the terms of degree \(>r\) in \(t(\varpi X)\) have valuation \(>r/e\). Indeed \(n/e-(n-1)/(p^2-1)>r/e\) for \(n>r\) and \(p>2r+3\). Terms of degrees \(1,\ldots,r\) have valuation at least their degree divided by \(e\). Composition with the integral rational Taylor expansion of \(s/B\) preserves these two bounds. The same bounds hold for \(L=\log B(\varpi X)-\beta X^e\). Below \(2p\) its only possible denominator \(p\) at a nonzero even degree is at \(e\), and this term has been removed. From \(2p\) through \(p^2-1\) its scaled terms have valuation at least \(2p/e-1\). In higher degrees use the logarithm bound of the Newton calculation. For \(\exp L\), terms \(L^k/k!\) with \(k<2r+2<p\) preserve the two bounds by multiplication, since \(k!\) is a unit. For \(k\ge2r+2\), \(v(L^k/k!)\ge k(2/e-1/(p-1))>r/e\) after increasing the fixed bound on \(p\). This proves all coefficients of \(E_s\) of degree \(>r\) have valuation \(>r/e\). Its degree-\(r\) coefficient is exactly \(\varpi^r[z^r]s\). The projected coefficients divided by \(\varpi^r\) are unramified, giving (7).

For \(r=6,12\) define \(C_{s,r}=\sum_{i\ge0}(-1)^i\beta^{-i}(r/e)^{\overline i}[H^i]A_{s,r}\), the limiting partial sum in (5). It follows from (7) that the two-by-two matrix \((C_{s,r})_{s=A,B;\,r=6,12}\) reduces to the corresponding matrix of fixed Taylor coefficients. Write \(a=[z^6]s_B=[z^6]s_A\ne0\). The exact ratio \(s_A/s_B=1+7150z^6+O(z^{12})\) shows \([z^{12}](s_A-s_B)=7150a\). The determinant is therefore a unit after excluding a fixed finite set. At each such prime **any nonzero local linear combination** of the two rows has a nonzero obstruction at \(r=6\) or \(12\), since the matrix is invertible over the local field. Equation (5) still yields the same exact radius when the limiting sum is nonzero of arbitrary finite valuation: the partial sums eventually have that valuation. This accounts also for choices of the linear combination that vary with \(p\).

The ordinary split ray gives a corresponding two-dimensional calculation without a change of coordinates. At the nonzero connected first-layer points the two residues of \(s_A\,d\log z\) and \(s_B\,d\log z\) have ratio \(\mathcal U(T)\). Since \(\mathcal U\) has degree 162 on \(E\), these values cannot all be equal once \(p-1>162\), and \(s_B(T)\) is never zero at these points. Thus every nonzero local linear combination has a nonzero simple logarithmic residue somewhere in that first layer. This argument concerns the full fixed primitives. The signed test on their trivial angular projections remains exactly (3).


## 同号补篇：原primitive中央值的绝对标尺与全部进位

完整源稿见 [绝对primitive归一](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md)。以下以固定真实Hermite规范补齐绝对标尺，未假定单个超越周期为代数数。

# The absolute primitive central values in the supersingular Newton formula

This supplements [the exact Newton weights](../notes/2026-12-08-the-exact-newton-weights-of-the-supersingular-derivative-and-its-original-coefficient-subsequences.md), (4)–(5). Let \(E_C:y^2=x^3+C\) run through \(C=225,5625,-200,25\). Use the fixed common degree-360 sections respectively proportional to \(s_{225}(2z), a_{5625}(2z), h_{-200}(\delta z),G_{25}(2\delta z)\) and write \(u_{C,n}=s_C^{(n)}(0)\) in the fixed Néron Lie variable on \(E_1\). Normalize each reference to have value one at zero. All rescalings of these sections are the fixed algebraic rescalings of the two physical pairs. Fix the same complex embedding, period generator and primitive conductor generator \(f_C\) as in the diagonal normalization
\[
 H_C(n)=6\,n!\left(\frac{2\pi}{\sqrt3}\right)^n
       \frac{(f_C/\Omega_C)^{2n+1}}{N(f_C)^n}
       L_K(\bar\varphi_C^{\,2n+1},n+1).
\]
The choice of the complex conjugate Hecke character here has no effect on the primitive value because conjugating the ideal permutes the whole ideal sum. This concerns the Euler-complete finite \(L\)-function. The \(H_C(n)\) are algebraic in the fixed torsion-field normalization of the diagonal Eisenstein–Kronecker values. [Primitive diagonal normalization](../notes/2026-12-08-the-exact-valuation-of-one-rank-two-central-value-in-the-original-first-toric-moment.md), [algebraic two-slot formula on the marked curve](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md).

For each of the four rows there are constants \(A_C,B_C\in\overline{\mathbf Q}^{\times}\), independent of \(n\), such that
\[
                 H_C(n)=A_C B_C^n\,u_{C,n}^{\,2}
                    \qquad(6\mid n,\ n\ge0).                         \tag{1}
\]
Here the square includes the fixed real structure on the original Hermite lattice sum. To verify that the constant does not vary with the second class modulo twelve, use the original scalar-five Schrödinger row of the given curve. The finite Schwartz vector, its norm, the local dichotomy constants and the torus volume are independent of \(n\) for \(6\mid n\). In particular the three-adic uniformizer factor satisfies \(\chi_3(\delta)^{2n}=1\); all good split Euler factors belong to the primitive \(L\)-value. The real oscillator contribution in the unit-norm Hermite basis gives the finite \(L\)-value as a fixed nonzero constant times \((4\pi)^n F_C^{(n)}(0)^2/n!\), where the lattice sum \(F_C^{(n)}(0)\) is real in the chosen real model. Each \(F_C(a_Cz)\) is a fixed nonzero complex multiple of the specified \(s_C(z)\), for a fixed nonzero complex \(a_C\) determined by the indicated lattice cover. Thus \(F_C^{(n)}(0)\) is a fixed multiple of \(a_C^{-n}u_{C,n}\). The displayed \(n!\) cancels exactly, and all remaining normalization factors in \(H_C(n)\) are fixed constants or \(n\)-th powers of fixed numbers. This proves (1) first with complex nonzero \(A_C,B_C\). [Absolute Hermite norm, Yang Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), [absolute Hermite lattice-sum formula](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md), [physical test in every six-divisible weight](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

For clarity, both constants in (1) can be taken algebraic without assigning an algebraic value to a single transcendental period. The \(u_{C,n}\) are algebraic in the fixed sigma and Néron frame; for example the sigma quotients are rational elliptic functions times fixed powers of sigma and their formal expansions have algebraic coefficients. Each \(s_C(z)\) has infinitely many nonzero derivatives: a nonzero polynomial cannot satisfy the positive-degree theta transformation under a nonzero period since the quotient of its two translates would equal a nonconstant exponential. The sixth-root symmetry puts every one of these derivatives in a six-divisible weight. Choose two distinct such weights \(n_0,n_1\), using zero for a reference if desired. The ratio of (1) at the two weights makes \(B_C^{n_1-n_0}\) nonzero algebraic. Hence \(B_C\) is algebraic, and (1) then gives the algebraicity of \(A_C\). This argument is about the complete squares and requires no coherent choice of a square root as \(n\) varies. For the four fixed rows all these constants are units at every place outside a single fixed finite set of rational primes.

Take any sufficiently large inert prime \(p\), \(e=p+1\), and \(k\ge0\). In the gauge of the Newton formula put
\[
 {\mathscr D}_C(k)=\frac{p^k k!\,u_{C,ek}}{(ek)!\,\beta^k},\qquad
              \beta=p[z^e]\log S_Z(z)^{360},\qquad v_p(\beta)=0 .
\]
For every \(k\), including integers giving arbitrarily many base-\(p\) carries, the resulting absolute primitive valuation is
\[
 v_p H_C(ek)
   =2v_p(k!)+2v_p{\binom{ek}k}+2v_p{\mathscr D}_C(k).                 \tag{2}
\]
Indeed \(v_p((pk)!)=k+v_p(k!)\), so the definition of the Mahler transform gives \(v_p u_{C,ek}=v_p{\mathscr D}_C(k)+v_p(k!)+v_p{\binom{ek}k}\). Equation (1) transfers exactly this valuation to the primitive value. On both original references \({\mathscr D}_C(k)\in1+p\mathcal O\) for every \(k\) in the stated normalization. Consequently the absolute reference valuation is precisely the first two terms on the right of (2). At a zero of a physical target the valuation is understood to be infinite. In each actual rank-two row the remaining term still depends on its original \({\mathscr D}_C\); this identifies the entire reference scale, including every factorial carry.
