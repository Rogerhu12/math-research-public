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
