# Five bare binary cubic perfect powers and the original CM-comparison branch in both directions

Let \(d\in\{11,19,43,67,163\}\), \(k=\mathbf Q(\sqrt{-d})\), and take the elliptic curve \(A=A_d\) with CM by \(\mathcal O_k\) and minimal discriminant \(-d^3\). The following integral equations for \(A\) are \(y^2+y=x^3+a_2x^2+a_4x+a_6\).

| \(d\) | \(a_2\) | \(a_4\) | \(a_6\) | LMFDB |
|---:|---:|---:|---:|---|
| 11 | −1 | −7 | 10 | 121.b2 |
| 19 | 0 | −38 | 90 | 361.a2 |
| 43 | 0 | −860 | 9707 | 1849.b2 |
| 67 | 0 | −7370 | 243528 | 4489.b2 |
| 163 | 0 | −2174420 | 1234136692 | 26569.a2 |

Put
\[
 G_d(X,Z)=X^3+4a_2X^2Z+16a_4XZ^2+16(4a_6+1)Z^3 .
\]
Consider the integer equation
\[
     |G_d(X,Z)|=Y^p,\qquad (X,Z)=1,\quad Y>1,\quad d\nmid Y. \tag{1}
\]
Besides the displayed exclusion of \(d\), there are no conditions here on the parity, residue at 3, prime factors or squareclass of \(Y\), on the cube class of any auxiliary parameter, or on \(p\)-torsion. The displayed \(d\)-unit condition is used at the additive place.

**Theorem.** There is an effective absolute \(p_0\) such that for every prime \(p>p_0\) any solution of (1) gives a non-CM elliptic curve \(D/\mathbf Q\) with simultaneous linear comparisons
\[
 D[2p]\simeq A_d[2p],\qquad
 \Delta_{\min}(D)=-d^3Y^{2p},\qquad
 \operatorname{den}(j(D))=Y^{2p}. \tag{2}
\]
The discriminant in (2) is that of a global minimal model. The prime \(p\) is inert in \(k\) and is a genuine nonsplit-Cartan exceptional prime of \(D\); \(D\) has good reduction off \(dY\), type III at \(d\) and multiplicative reduction at every \(q\mid Y\).

Conversely a record in the five-field branch with even pole orders, the common \(A[2]\) marking and the fixed minimal normalization from the exact-CM-level result gives (1) for **each** sufficiently large original exceptional prime in that record. More precisely if the recorded full pole gcd is \(N\) and reference level \(E[N]\simeq A[N]\), then \(2p\mid N\); the index below is exactly the product of the pole primes to half of their true pole orders. After one possible twist by the character of \(k\), the reconstructed curve of (2) is the original normalized curve up to rational isomorphism. For the joint input one may use the same \((X,Z)\) for every \(p\), with \(Y\) changed to the appropriate integral root. The reconstruction only claims mod \(2p\) directly from (1).

Thus boundedness of the actual exceptional primes in this five-field branch is equivalent to boundedness of the prime exponents in (1), and to finiteness of the primitive solutions of (1) over prime exponents \(p\ge5\) for these five fixed forms. In particular all sufficiently large exponents **split in the corresponding \(k\)** are unconditionally excluded in (1). The variable inert exponents remain. The reverse implication starts with an integer perfect power alone. R1336–R1337 deal with powers occurring on four particular elliptic divisibility sequences under the additional cube/mod-six marking. The forward signed-norm and moving-direction bounds supply no modular converse on arbitrary primitive binary inputs. Equation (1) includes \(d=11\) and requires neither a prescribed sequence nor a mod-three marking.

## 1. The integral two-division order

For a minimal generalized Weierstrass model with the usual \(b_i\), the elements \(\theta_i=2x_i\) for the three nonidentity points of order two satisfy
\[
      f(T)=T^3+(b_2/2)T^2+2b_4T+2b_6,\qquad \operatorname{disc}(f)=4\Delta .
\]
Indeed, completing the square gives \(y'^2=f(2x)/8\); the cubic discriminant and elliptic discriminant differ there by the factor 16. At 2, good supersingular reduction implies \(a_1\) even. An integral change in \(y\) eliminates its \(x\)-linear term, and \(a_3\) is then odd since the discriminant is a 2-adic unit. An integral translation in \(y\) can make \(a_3=1\). This uses a long equation, including at 2 and 3.

For the fixed model of \(A\) write \(f_A(T)=T^3+2a_2T^2+4a_4T+2(4a_6+1)\), take a root \(\theta\), and set \(F=\mathbf Q(\theta)\). The polynomial is Eisenstein at 2. The cubic field is totally tamely ramified there, giving local discriminant exponent 2 and normalized \(v_2(\theta)=1/3\). Its splitting group is \(S_3\) since the discriminant \(-4d^3\) is nonsquare. Elsewhere only \(d\) can ramify. At \(d>3\) the cubic algebra is tame and the discriminant exponent has odd parity since the index enters as a square. A tame cubic field algebra has discriminant exponent at most two, so it is exactly one. Equivalently inertia is a transposition; its decomposition group normalizes this inertia in \(S_3\), hence fixes the singleton and exchanges the ramified pair. Thus \(F_d=\mathbf Q_d\times L\) with \(L/\mathbf Q_d\) ramified quadratic. The global field discriminant is \(-4d\), and \(\mathcal O=\mathbf Z[\theta]\) has index \(d\) in \(\mathcal O_F\).

Here the particular index-\(d\) order matters. Its completion is
\[
 \mathcal O\otimes\mathbf Z_d
   =\{(a,b)\in\mathbf Z_d\times\mathcal O_L:\ 
                    a\bmod d=b\bmod\mathfrak p_L\}. \tag{3}
\]
The fixed \(A\) has additive reduction and minimal discriminant exponent 3, so its completed-square cubic has a triple rather than a double root in characteristic \(d\); the same holds after scaling the roots by the unit 2. The residues of both entries of \(\theta\) therefore coincide. The right side of (3) is the inverse image of the diagonal in the product of two copies of \(\mathbf F_d\); it has index \(d\) in the full local order. Containment and the already computed index prove equality. This identifies the order using its gluing condition, without asserting uniqueness among all suborders of index \(d\).

## 2. The original curve supplies integral primitive parameters

The input from the five-field normalization is the common \(S_3\) two-division representation and an integral minimal model
\(\Delta_E=-d^{3+6h}\prod_{q\ {\rm pole}}q^{n_q}\), \(h=0,1\), with \(N=\gcd n_q,\ 2p\mid N\), all poles away from \(6d\), and true multiplicative reduction at them. At \(d\) it has respectively additive types III or III*, and elsewhere it is good. These conclusions are used only forward. In the second case twist by \(-d\). This quadratic character is unramified away from \(d\), including 2. The twist interchanges III* with III. For instance over \(\mathbf Q_d\) the original short integral coefficients have valuations at least 3 and 5 in type III*, with \(v_d(c_4)=3\); after multiplying by \(d^2\) and \((-d)^3\) respectively a scaling by \(d\) gives a minimal equation of discriminant exponent \(9+6-12=3\). An unramified local quadratic twist preserves good or multiplicative reduction away from \(d\). The original linear comparison is preserved at \(2p\), since \(A^{(-d)}\) is rationally \(d\)-isogenous to \(A\): the CM endomorphism \([\sqrt{-d}]\) is anti-invariant for the quadratic character and descends as an isogeny from the twist. For the entire \(N\) this also works by the previously proved coprimality \((d,N)=1\). We now use the resulting discriminant \(-d^3\prod q^{n_q}\).

The curve is good supersingular at 2. This follows either from the existing genuine small-prime trace comparison or because the local common two-division representation contains a 3-cycle, impossible for good ordinary reduction with its invariant line. Use its integral \(\theta_E=2x(P_E)\) identified inside \(F\) by the equivariant marking of the three nonzero points. At \(d\) its two residues agree by the same triple-root argument, hence belong to (3); at every other prime \(\mathcal O\) is maximal and \(\theta_E\) is integral. Consequently
\[
 \theta_E=e+u\theta+v\theta^2,\qquad e,u,v\in\mathbf Z,\qquad
 [\mathcal O:\mathbf Z[\theta_E]]=\prod_q q^{n_q/2}. \tag{4}
\]
The last identity follows by comparing the two polynomial discriminants. For the conjugates, let \(s=\operatorname{Tr}\theta,\ t=\sum_{i<j}\theta_i\theta_j,\ r=\operatorname{Norm}\theta\) and \(U=u+sv\). The ratio of the \(i,j\) differences is \(u+v(\theta_i+\theta_j)=U-v\theta_l\) for the third index \(l\). The product of the three ratios is the signed index. If a prime divided both \(U,v\), the norm identity would make it a pole. At such a prime \(\theta_{E,i}\) would all reduce to \(e\), contradicting a true node, which has a double and a separate simple root. We obtain \((U,v)=1\).

For \(\Theta=u\theta+v\theta^2\) write \(f_\Theta=T^3+c_2T^2+c_1T+c_0\). The middle and last coefficients satisfy
\[
 c_1=u^2t+uv(st-3r)+v^2(t^2-2sr),\qquad
 c_0=-r(u^3+su^2v+tuv^2+rv^3).
\]
Since \(s=-2a_2,\ t=4a_4,\ r=-2(4a_6+1)\), the trace of \(\Theta\) is even and \(c_1\equiv2uv\bmod4\). Also \(U\), hence \(u\), is odd since the signed index is odd and \(\theta\) has positive 2-adic valuation. The actual polynomial \(f_{\theta_E}\) from a long integral equation has even quadratic coefficient, so the translation \(e\) in (4) is even. Such a translation preserves \(c_1\bmod4\). The same long equation has linear coefficient divisible by four, whence \(v\) is even. Set \(X=U,\ Z=v/2\); then \((X,Z)=1\) and
\[
 |G_d(X,Z)|=|\operatorname{Norm}(X-2Z\theta)|
             =\prod_q q^{n_q/2}=\left(\prod_q q^{n_q/(2p)}\right)^p.
\]
For even \(v\), the formula for \(c_0\) gives \(c_0\equiv2u^3\equiv2U\bmod8\). Once \(4\mid c_1\), an even translation also preserves \(c_0\bmod8\). The actual long polynomial has constant term \(2\bmod8\), so the actual sign satisfies \(U\equiv1\bmod4\). The global original equation differs from the reconstruction below only by rational translations of \(x,y\).

## 3. Recovering a minimal elliptic curve from any solution

Take (1) for \(p\ge5\). If \(2\mid X\) then \(Z\) is odd and
\[
 v_2(G_d(X,Z))=3+v_2\operatorname{Norm}(X/2-Z\theta)\in\{3,4\}.
\]
The two possibilities follow according as \(X/2\) is a unit or is even, using \(v_2(\theta)=1/3\) and total ramification of degree three. This contradicts \(p\mid v_2(G_d)\). Thus \(X,Y\) are odd. Changing both signs once if needed, take \(X\equiv1\bmod4\). With \(v=2Z,\ u=X-sv\), form the preceding \(\Theta\). Here \(v\ne0\), since \(Z=0\) would give \(X=\pm1\). By the identities above, \(2\mid c_2,\ 4\mid c_1,\ c_0\equiv2\bmod8\). We have an explicit global integral equation
\[
 D:\quad y^2+y=x^3+(c_2/2)x^2+(c_1/4)x+(c_0-2)/8. \tag{5}
\]
The difference-product expression gives \(\operatorname{disc}(f_\Theta)=\operatorname{disc}(f_A)G_d(X,Z)^2\). Completing the square in (5) gives \(y'^2=f_\Theta(2x)/8\); its elliptic discriminant is therefore \(-d^3Y^{2p}\). Since the conjugates of \(\Theta\) are distinct, the matched roots give an actual \(D[2]\simeq A[2]\).

At any \(q\nmid dY\), including 2, the integral model is good. At \(d\), (3) shows all three roots coincide modulo the maximal ideal, and \(v_d(\Delta)=3\) since \(d\nmid Y\). This integral model is minimal and has type III. At \(q\mid Y\) one has \(q\nmid2d\); the three fixed \(\theta_i\) are distinct modulo \(q\). If \(v\equiv0\bmod q\), \(u\) is a unit because \((X,2Z)=1\), and the norm would be a unit. Hence \(v\) is a unit. Exactly one of \(X-v\theta_l\) vanishes at any chosen prime of the splitting field above \(q\): there is at least one by the norm and at most one because the \(\theta_l\) are distinct. Thus exactly one pair of the roots of \(f_\Theta\) coincides. The special fibre is nodal in odd characteristic and (5) is minimal multiplicative there. This includes \(q=3\) if present. Hence \(v_q(j(D))=-2p\,v_q(Y)\), and the equality of the reduced positive denominator in (2) follows; \(j\) is integral at \(d\) because reduction there is potentially good. As \(Y>1\), there is at least one such genuine pole. A CM \(j\)-invariant is an algebraic integer, so \(D\) is non-CM for every input. There are no exceptional automorphism or CM fibres to discard.

## 4. Removing all moving poles from the level

Take \(p>163\). The rational prime-degree isogeny theorem gives irreducibility of \(D[p]\). A putative absolute invariant line must be one of the two eigenspaces of complex conjugation, both already rational over \(\mathbf F_p\); hence this is absolute irreducibility. Modularity and weight-two level lowering give a newform with trivial nebentypus, exact level \(d^2\), and a residual comparison to \(D[p]\). Explicitly the conductor of (5) is \(d^2\prod_{q\mid Y}q\); each simple factor has \(p\mid v_q(\Delta)\). At \(d\) the potential good tame inertia has genuine order four. Its action has square \(-I\), and is faithful on \(D[p]\) with no fixed vectors, so the prime-to-\(p\) residual conductor at \(d\) is exactly \(d^2\).

This calculation includes \(p\mid Y\). In that case the local Tate extension becomes split multiplicative over at most an unramified quadratic extension. Write the Tate parameter as a \(p\)-th power times a \(p\)-adic unit \(w\), since its valuation \(2p\,v_p(Y)\) is divisible by \(p\). The residual class of \(w\) gives the finite flat extension of \(\mathbf Z/p\) by \(\mu_p\) over the integers, explicitly with components \(T_i^p=w^i\) and multiplication \(T_iT_j/w^{\lfloor(i+j)/p\rfloor}\). An unramified quadratic twist preserves finite flatness. For \(p\nmid Y\) good reduction gives finite flatness directly. At \(q\mid Y\) different from \(p\), the unit part of a split Tate parameter acquires a \(p\)-th root over the unramified closure by Hensel; its valuation is divisible by \(p\), giving unramified residual representation and Frobenius semisimple eigenvalues \(\epsilon_q,\epsilon_q q\) for one sign. The determinant is cyclotomic. If one starts with the weight and level form of Serre modularity, its residual nebentypus is trivial; its characteristic-zero order divides \(\varphi(d^2)=d(d-1)\), prime to \(p>d\), so it is trivial. Equivalently one can use the classical statement directly. [Bennett–Mihăilescu–Siksek, *The generalized Fermat equation*, Theorem 8, p. 20](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). [Ribet, *Report on mod \(\ell\) representations of \(\operatorname{Gal}(\overline{\mathbf Q}/\mathbf Q)\)*, Propositions 3.4–3.5](https://math.berkeley.edu/~ribet/Articles/toulousela.pdf).

There are finitely many newforms at these five levels. For each with nonrational Hecke field choose a fixed prime \(\ell\nmid 2d\) such that \(a_\ell(f)\notin\mathbf Q\): otherwise strong multiplicity one makes all coefficient conjugates the same normalized form. Take \(p>\ell\) and exclude the rational prime factors of the nonzero integers
\[
    \operatorname{Norm}(a_\ell(f)-t),
    \qquad t\in\{t\in\mathbf Z:|t|\le2\sqrt\ell\}
                     \cup\{\,\ell+1,-(\ell+1)\,\}.
\]
This rules out \(f\) both for good reduction at \(\ell\) and for \(\ell\mid Y\), since the preceding true Tate comparison handles the latter. This fixed-probe argument uses no advance restriction on the support of \(Y\). The forms, witness primes and norms can be computed by modular symbols and enumeration. Rational newforms correspond to rational elliptic isogeny classes by Eichler–Shimura.

The following table lists **every** non-CM rational isogeny class at exactly \(d^2\); one representative suffices since we use characteristic-zero isogeny classes and \(p\) is larger than the fixed degrees. The entries in parentheses are the valuation at \(d\) of that representative's minimal discriminant.

| \(d\) | CM class | every non-CM representative |
|---:|---|---|
| 11 | 121.b | 121.a2 (2), 121.c2 (4), 121.d1 (7) |
| 19 | 361.a | 361.b1 (7) |
| 43 | 1849.b | 1849.a1 (10), 1849.c1 (4), 1849.d1 (7) |
| 67 | 4489.b | 4489.a1 (7) |
| 163 | 26569.a | 26569.b1 (7) |

The complete exact conductor lists and the source of the rational isogeny-class enumeration are [121](https://www.lmfdb.org/EllipticCurve/Q/121/), [361](https://www.lmfdb.org/EllipticCurve/Q/361/), [1849](https://www.lmfdb.org/EllipticCurve/Q/1849/), [4489](https://www.lmfdb.org/EllipticCurve/Q/4489/), [26569](https://www.lmfdb.org/EllipticCurve/Q/26569/), and [Cremona's elliptic curve data](https://johncremona.github.io/ecdata/).

No entry in that last column can have the same mod-\(p\) inertia as (5). In the potentially good case at \(d>3\) the tame inertia image on a prime-to-\(d\) Tate module has order \(12/\gcd(12,v_d(\Delta_{\min}))\); reduction mod \(p>163\) is faithful. Indeed a tame extension with good reduction must make the discriminant valuation a multiple of 12; conversely, on a short potentially good integral model, removing that multiple by a scaling preserves integrality because \(3v(c_4),2v(c_6)\ge v(\Delta)\). Thus the minimal tame degree over the maximal unramified extension is this denominator. For exponents 2,4,7,10 this order is respectively 6,3,12,6, always different from four. In particular even an order divisible by four would not be the required image of exact order four. In the potentially multiplicative case inertia matrices are signed unipotents and have order dividing \(2p\); no element has order four. Thus all non-CM classes are eliminated using only \(d\)-inertia. This also removes the \(361.b\) class without needing an \(A[3]\) constraint and works at \(d=11\) where the reduction of \(A\) at 3 is ordinary. The sole remaining CM class contains \(A_d\). The representations over \(\overline{\mathbf F}_p\) therefore agree, and the isomorphism descends to \(\mathbf F_p\) by base change for the space of intertwining maps and irreducibility. Taking the two independent linear identifications mod 2 and mod \(p\) gives the single mod-\(2p\) comparison by CRT. No Weil multiplier is prescribed.

If \(p\) split in \(k\), this would put the image of a non-CM \(D\) in the normalizer of a split Cartan, excluded for large \(p\) by the split-Cartan theorem. Since \(p>d\), it is inert. For \(A\), multiplication by \(\mathcal O_k/p\) gives the nonsplit Cartan over \(k\); the outside acts semilinearly. At the good supersingular prime \(p\), the two fundamental characters of level two give all \(p^2-1\) elements of this Cartan. At least one complex conjugation is outside it, so this is the full nonsplit normalizer with quadratic character \(k\). This proves the asserted genuine exception. In particular \(3\mid Y\) cannot actually occur at large \(p\): the comparison at 3 would give \(a_3(A)\equiv\pm4\bmod p\), incompatible with its integral Hasse trace. [Bilu–Parent–Rebolledo, *Rational points on \(X_0^+(p^r)\)*](https://archive.numdam.org/articles/10.5802/aif.2781/).

## 5. What is left of the underlying exponential equation

The polynomial \(G_d\) has three distinct roots and is irreducible as a binary cubic since \(f_A\) is. For fixed prime exponent \(p\ge5\), Darmon–Granville's superelliptic theorem gives finitely many primitive integral solutions (apply either sign). Hence unbounded exponents are precisely the only way for this collection to be infinite. The variable-exponent exclusion from Bennett–Dahmen, Theorem 1.1, requires insolubility of the associated Thue–Mahler unit equation. Here \(G_d(1,0)=1\), so its hypothesis fails in all five cases. The cubic field \(F\) has signature \((1,1)\); the splitting field is totally imaginary \(S_3\) with quadratic subfield \(k\). A factorization there into \(p\)-th-power ideals need not have \(p\)-th-power generators with fixed coefficients; units already have positive rank in \(F\). A theorem for the untwisted Fermat equation over a totally real field consequently supplies no inert-exponent conclusion here. Fixed-\(A\) modular congruence reappears exactly in the reverse construction. The equivalence does not supply an absolute bound for this branch or for the full uniformity problem. [Darmon–Granville, *On the equations \(z^m=F(x,y)\) and \(Ax^p+By^q=Cz^r\)*, Theorem 1 and the simple-root corollary, pp. 513–515](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf). [Bennett–Dahmen, *Klein forms and the generalized superelliptic equation*, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BeDa.pdf#page=3).


## Root audit and the actual residual prime

Root read the complete 19958-character argument and checked the five exact-conductor lists directly, including all non-CM isogeny classes and their displayed discriminant exponents. The height worker independently checked the complete construction and descent. Integer arithmetic on the five displayed models gives the following coefficients of $G_d=X^3+bX^2Z+cXZ^2+eZ^3$.

| $d$ | $b$ | $c$ | $e$ |
|---:|---:|---:|---:|
| 11 | -4 | -112 | 656 |
| 19 | 0 | -608 | 5776 |
| 43 | 0 | -13760 | 621264 |
| 67 | 0 | -117920 | 15585808 |
| 163 | 0 | -34790720 | 78984748304 |

The same computation gives $\Delta_A=-d^3$ and $\operatorname{disc}(f_A)=-4d^3$ in every row. The local order at $d$ is selected by the common residue of the three roots. This qualification is necessary: there is no appeal to uniqueness of all index-$d$ suborders of the local maximal order. At two the full long equation is used; imposing integrality only on a short equation would lose the conditions $v=2Z$ and $X\equiv1\bmod4$.

After the comparison in Section 4 is obtained, one can also conclude $p\nmid Y$. Indeed, if $p\mid Y$, the Tate representation on $D[p]$ has a stable line over $\mathbf F_p$ after an unramified quadratic twist; in particular its inertia semisimplification is the sum of two level-one characters. But $A_d$ has good supersingular reduction at the inert prime $p$, and its inertia on $A_d[p]$ is the irreducible pair of fundamental characters of level two. These are incompatible. This conclusion is made after level lowering, so the proof of weight two at a putative $p\mid Y$ remains necessary. The absence of $3$ from $Y$ likewise follows after the true Tate trace comparison and is not an initial restriction.

For the equivalence with the original branch, the reconstruction has $U=1$ and $R=d$ in the notation for positive contact supports: at every pole there is no positive contact, at every other prime away from $d$ the model is good so positive valuations of $j$ and $j-1728$ are respectively divisible by three and two, and type III at $d$ has $v_d(j)=3v_d(c_4)-3$ divisible by three and $v_d(j-1728)=2v_d(c_6)-3$ odd. The actual character is $k$ by the full nonsplit CM image. Thus the reverse construction returns to the same original five-field branch, rather than only to an unrelated congruence problem. The common two-division representation and the global minimal normalization in the forward direction are the recorded inputs of [the simultaneous two-and-Cartan comparison](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md) and [the five-field dyadic comparison](R2118-dyadic-lifts-and-odd-class-numbers-for-the-five-CM-fields.md).

Root directly checked Darmon–Granville's simple-root corollary and Bennett–Dahmen Theorem 1.1. Their fixed-exponent finiteness and their unit-equation hypothesis have different scopes. The solution $G_d(1,0)=1$ prevents use of the latter hypothesis here. The inert, variable prime exponents in (1) remain the unresolved input.
