# R1345 — 新的秩零一二三次循环及五处完整环面投影

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-rank-zero-one-two-cubic-cycle-and-both-complete-five-adic-toric-projectors.md)。以下保留全部证明正文。

# A rank-zero, rank-one and rank-two cubic cycle with both complete toric projectors at five

Write \(E_d:y^2=x^3+d\), \(K=\mathbf Q(\sqrt{-3})\), and \(s^3=3\), with \(s\) the positive real root. The curves of the original Heegner calculation are \(B=E_{-8}, A=E_{-72}, E=E_{-648}\). The common cubic twist by \(25\) gives the following cycle after one cyclic permutation:
\[
 B_*=E_{-1800},\qquad A_*=E_{-16200},\qquad E_*=E_{-200}.             \tag{1}
\]
The three analytic ranks, in this order, are \(0,1,2\). All three curves become isomorphic over the same field \(K(s)\). For every sufficiently large prime inert in \(K\) one can form the complete opposite signed cup for \(E_*, A_*\) over this fixed cubic extension of \(K\). A nonzero second coefficient of the original \(E_*\) Rubin function suffices for finiteness of its entire usual \(p\)-primary Tate–Shafarevich group. At the fixed auxiliary prime five, both Heegner test vectors for the pair of Rankin products have the same normalized complete toric projection. A specified integral rotation of their balanced newvectors gives the positive mixed local scalar \(1/2\). Its unrotated value is zero. We calculate the projector on the full local representation, including the other shells.

## Which rational twists occur

Throughout the rank tables, \(d\) denotes the coefficient in \(x^3+d\), not a label for the original theta series. The ranks of the five nontrivial rational sextic twists at the prime five, listed by \(r=1,2,3,4,5\) for multiplication of \(d\) by \(5^r\), are respectively
\[
\begin{array}{c|c|c}
d&\text{ranks}&\text{Cremona isogeny classes in order}\\ \hline
-648&1,1,1,1,1&388800\ {\rm bh,js,pb,od,fv}\\
-72&0,0,0,0,0&388800\ {\rm ow,ok,ff,o,z}\\
-8&1,2,0,1,0&43200\ {\rm hx,kl},\quad14400\ {\rm cz},\quad43200\ {\rm ha,gs}.
\end{array}
\]
These are the actual rows with invariants \([0,0,0,0,d5^r]\) in John Cremona's [380000–389999](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.380000-389999), [40000–49999](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.40000-49999) and [10000–19999](https://github.com/JohnCremona/ecdata/blob/master/allcurves/allcurves.10000-19999) files. For (1) the individual models are \(388800{\rm ok}1,388800{\rm js}2,43200{\rm kl}1\). In particular the conductors are \(388800,388800,43200\), and \(B_*(\mathbf Q)\) has rank zero. The generators in the latter two positive-rank rows are also in the [allgens files](https://github.com/JohnCremona/ecdata/tree/master/allgens).

Independently, \(A_*(\mathbf Q)\) contains \((34,152)\); the tangent slope is \(867/76\) in lowest terms, so its double has a nonintegral abscissa and the point is nontorsion by Nagell–Lutz. On \(E_*\) take \(P=(6,4)\) and \(Q=(9,23)\). At the good prime \(13\), the distinct roots of \(x^3-200\) are \(7,8,11\). The two multiplicative-square tests \(x-7,x-8\) for \(P,Q\) give respectively \((+,-),(-,+)\). Each test is a Kummer homomorphism on the reduced curve, with the standard value at its exceptional two-torsion point. Thus \(P,Q\) are independent modulo two. There is no rational two-torsion on \(E_*\), since \(200\) is not a rational cube. This implies rational independence: a nonzero relation of even coefficients can be divided by two without creating rational two-torsion until at least one coefficient is odd.

Here the rank-two curve in the third row comes from changing the CM inducing character. If \(\nu_5\) denotes the order-six Kummer character of \(5\), simply inserting \(\nu_5^r\) as a torus character in the old numerator representation of \(B\) gives the factors \(E\) and \(A\) twisted by opposite powers. All ten nontrivial elliptic factors in those two rows have rank at most one. In particular the order-two ring class character of discriminant \(-75\), which cuts out \(K(\sqrt5)/K\), gives ranks \(1,0,0\) in the order \(E,A,B\). To obtain (1) one changes the inducing representation and the integral toric tests together.

## Analytic ranks with integer bounds

The companion [integer certificate](../scripts/check-the-five-cubic-and-seven-quadratic-cm-heegner-packets.py) uses the three stated conductors and exact arithmetic. All bad Euler factors are one. For each good prime \(l\), it uses \(a_l=0\) if \(l=2\bmod3\), and otherwise uses \(-\sum_{x\bmod l}(\frac{x^3+d}{l})\). It generates every \(a_n\) up to \(2500\) by the quadratic Euler recurrence and multiplicativity. Put \(P(y)=\sum_{n\ge1}(a_n/n)y^{n-1}\). On each subinterval \([i/1000,(i+1)/1000]\) with the indicated upper endpoint, the script bounds the truncation from below by Horner evaluation. At each multiplication the lower interval endpoint is used for a nonnegative current bound, and the upper one for a negative current bound. All lower bounds are rounded down at scale \(10^{10}\). Since \(|a_n|\le d(n)\sqrt n\le2n\), the remaining tail has size at most \(2(993/1000)^{2500}/(1-993/1000)<1/1000\). The certificate tests this last inequality after clearing integer denominators. The resulting bounds, already allowing for the tail, are
\[
\begin{array}{c|c}
 d&\text{range and lower bound for }P(y)\\ \hline
 -1800,-16200&0\le y\le .990:\quad P>4/5\\
 -200&0\le y\le .940:\quad P>3/10;\qquad
       0\le y\le .971:\quad P>-1/50 .
\end{array}                                                         \tag{2}
\]
The terminating decimals in (2) are exact rationals.

Put \(c=2\pi/\sqrt N\), \(G(x)=e^{-x}P(e^{-x})\). For the first two curves \(c=\pi/(180\sqrt3)\) and \(e^{-c}<.990\), as follows for instance from \(\pi>333/106,\sqrt3<26/15\) and \(-\log(1-1/100)\le1/100+1/(2\cdot100\cdot99)\). For the third, \(3/100<c=\pi/(60\sqrt3)<1/30\), so \(e^{-c}<.971\). For sign \(+\) the split Mellin integral gives \(L(1)=2G(c)\); for sign \(-\) its derivative gives \(L'(1)=2\int_c^\infty G(x)\,dx/x\). The latter identity also follows from the exponential-integral weight \(\sum 2(a_n/n)E_1(cn)\).

For both \(B_*,A_*\) the two candidate expressions are positive. If \(B_*\) had sign minus, its analytic rank would be one, contradicting its proven algebraic rank zero by Gross–Zagier and Kolyvagin. It therefore has positive central value. If \(A_*\) had sign plus, its analytic rank would be zero, contradicting its exhibited nontorsion point by the rank-zero theorem. Its derivative is positive and its analytic rank is one. In particular its usual Sha is finite.

For \(E_*\) all negative contribution to \(\int G(x)dx/x\) is confined to \(x<-\log(.940)\) and there \(x/c<3\): one can use \(-\log(.940)<.06/.94\) and \(c>.03\). Its size is less than \((\log3)/50\). On \([1/10,1]\) the positive contribution exceeds \((3/10)e^{-1}\log10>1/5\). Thus sign minus would imply analytic rank one and contradict the two independent points. The sign is plus, and \(L(1)=0\) by the rank-zero theorem. In the split Mellin formula differentiate the *completed* \(L\)-function twice at \(1\). The resulting integral is a positive constant times \(\int_c^\infty G(x)\log(x/c)\,dx/x\): integrate the positive-sign kernel \(\log^2(x/c)\) against \(-G'(x)\). The additional weight is at most \(\log3\) on the possible negative interval and exceeds \(\log3\) on \([1/10,1]\). The integral is strictly positive. The gamma and conductor factors are nonzero at \(1\), and both the completed value and its first derivative vanish there. This proves exact analytic rank two.

For completeness the auxiliary-seven block in the same certificate treats the nontrivial quadratic ring class character of discriminant \(-147\). It is the restriction of \(\chi_{-7}\) to \(K\); multiplying by \(\chi_{-3}\) gives the same character there. The curves in the order \(E,A,B\) have \(d=222264,24696,2744\) and conductors \(762048,762048,28224\). These follow by quadratic twisting by the fundamental discriminant \(-7\) prime to the original conductors. The root numbers are \(+,-,-\) by \(w(E^{(D)})=\chi_D(-N)w(E)\). For the first curve (2)'s positive-margin argument holds on \([0,.993]\), and for the third on \([0,.964]\), both with \(P>4/5\). For the middle curve it yields \(P>1/7\) up to \(.980\), \(P>-1/25\) up to \(.993\). Here \(c>1/140\) and on the possible negative interval \(x/c<3\). Its integral is bounded below by \(e^{-1}\log(10)/7-\log(3)/25>0\). For \(N=762048\), \(e^{-c}<.993\); for \(N=28224\), \(c=\pi/84>1/27\) and \(e^{-c}<.964\). Thus these three ranks are exactly \(0,1,1\); the rank-two constituent of (1) comes from the cubic choice at five.

## The complete five-adic representation and its fixed line

Let \(K_5/\mathbf Q_5\) be the unramified quadratic field, \(K_0=\mathrm{GL}_2(\mathbf Z_5)\) and \(T=K_5^\times/\mathbf Q_5^\times\). Since \(3\) is a cube in \(\mathbf Q_5^\times\) by Hensel, all three curves in (1) are already isomorphic at five as CM elliptic curves. In particular the two toric characters arising from the cubic field \(K(s)\) are both trivial on \(T\). The three old untwisted CM representations were unramified at five. Multiplication of the curve parameter by \(25\) is the cubic Kummer twist by \(5\) or its conjugate. At five its restriction to residue units is a primitive cubic character \(\lambda\) of \(\mathbf F_{25}^\times/\mathbf F_5^\times\). Indeed the ramification index of adjoining a cube root of a uniformizer to \(K_5\) is three, and the rational residue units of order four admit no nontrivial cubic character. Frobenius interchanges \(\lambda,\lambda^{-1}\). The actual unramified-quadratic induction is the regular depth-zero cuspidal representation. Its type is the inflation of the cuspidal \(\sigma_\lambda\) of \(\mathrm{GL}_2(\mathbf F_5)\), extended compatibly with the central character to \(\mathbf Q_5^\times K_0\); compact induction gives the local representation. The unramified-quadratic rectifier does not affect this residue character. These are the standard depth-zero construction and its Weil parameter, also used in [the original local packets](../notes/2026-12-07-the-two-toric-packets-and-the-first-wild-character-on-one-fixed-quaternion-lattice.md).

The finite-group character of \(\sigma_\lambda\) at a central, noncentral Jordan, split regular or nonsplit regular class is respectively \(4,-1,0,-\lambda(u)-\lambda(u)^{-1}\), after dividing out the common central coordinate; \(u\) is a residue eigenvalue in \(\mathbf F_{25}^\times\). In particular for \(\bar T=\mathbf F_{25}^\times/\mathbf F_5^\times\) its restriction is the regular representation minus the two characters \(\lambda,\lambda^{-1}\). These assertions also follow by writing the cuspidal virtual character as the appropriate central-character generic character minus induction of \(\lambda\) from the elliptic torus: induction on a nonsplit regular element gives the two conjugate character values. In particular \(P_T=|\bar T|^{-1}\sum_{t\in\bar T}\sigma_\lambda(t)\) is a rank-one orthogonal projector on the fiber at the standard vertex.

This computes the **whole** local toric line. On each sphere of radius \(r\ge1\) around that vertex the unramified torus acts transitively. For the representative lattice \(\langle1,5^r\sqrt{-3}\rangle\) its stabilizer consists of the units of \(\mathbf Z_5+5^r\mathcal O_{K,5}\) modulo scalars. In the displayed basis multiplication by \(1+5^rz\sqrt{-3}\) reduces to a full lower unipotent group as \(z\) ranges over \(\mathbf Z_5\). Its invariants in \(\sigma_\lambda\) are zero by cuspidality. Thus a \(T\)-invariant compact-induction section is supported solely on the central vertex. In particular the complete projection of a translate supported at a single neighbor is zero. Both physical slots satisfy this calculation. In the Rankin criterion the algebra at five is split; equivalently, when the torus character is trivial and \(K_5/\mathbf Q_5\) unramified, its Rankin epsilon factor is \((-1)^{a(\pi)}=+1\) with \(a(\pi)=2\). At two, all original isogeny twists by \(25\) here are locally trivial (the map on odd \(2\)-adic units given by cubing is bijective), and the relevant local conductors have exponent six and trivial local cubic torus character. All remaining non-archimedean places except three are unramified. Both indefinite Rankin products have negative sign by the ranks above; at infinity the finite-character holomorphic weight-two discrete series requires the division algebra for the local period. The finite choices must therefore be the split algebra at three as well for the indefinite Heegner system. This sign statement does not prescribe an untranslated newvector at three; the definite choice of a vector in the actual local toric line is still required there.

## An exact common positive local Gram scalar

Normalize the two local representations with a common Whittaker datum and their newvectors \(v_{\rm new}\) of unit length. They have identical local parameter, including the unramified part, by the local CM isomorphism above. For \(g=\operatorname{diag}(5,1)\), conjugating \(K_0(25)\) by \(g\) produces the subgroup of \(K_0\) with diagonal reduction. Conversely every element of \(K_0\) with diagonal reduction is in this conjugate. A unit vector in the \(\sigma_\lambda\) fiber fixed by the split diagonal group \(S\) therefore translates back to a newvector by the conductor-two newvector theorem. The \(S\)-fixed line is unique: on \(S\) modulo the center the character of \(\sigma_\lambda\) is four at the identity and zero at its other three elements. Thus \(\pi(g)v_{\rm new}\) belongs to the known split-torus line in the standard fiber.

Embed \(\bar T\) by \(\sqrt{-3}\mapsto\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)\) modulo five. For \(h=\left(\begin{smallmatrix}0&2\\1&1\end{smallmatrix}\right)\) the square of the length of the full projected balanced newvector is
\[
 \|P_T\pi(hg)v_{\rm new}\|^2
  =\operatorname{Tr}(P_TP_{hSh^{-1}})
  ={1\over24}\sum_{t\in\bar T,\;s\in S}
                  \operatorname{tr}\sigma_\lambda(t h s h^{-1})
  =\tfrac12 .                                                        \tag{3}
\]
Here \(S\) in the sums means its order-four image modulo the center. The two projections are rank one, so the first equality is the squared overlap of their lines. For an explicit evaluation take the six representatives \(1,\left(\begin{smallmatrix}a&2\\1&a\end{smallmatrix}\right)\), \(a=0,\ldots,4\), and \(s=\operatorname{diag}(b,1)\), \(b=1,\ldots,4\). A nonsplit class contributes \(-2\) when its trace is zero, and \(1\) otherwise: in the quotient torus these are precisely its nonidentity order-two elements and the remaining nonidentity classes on which a cubic character is nontrivial. Central, noncentral Jordan, and split regular values are as above. Summing gives numerator \(12\). With the original axes, \(h=1\), it gives zero. Among all fifteen unordered split axes the numerators are \(0\) three times, \(3\) six times and \(12\) six times. The companion certificate evaluates this same finite expression for all fifteen choices. Since both local test vectors and their projectors are identified in the same unitary Whittaker model, the mixed Gram at \((hg,hg)\) is also \(1/2\) under this common normalization. Independent scalar choices would contribute their usual conjugate product.

## The actual signed criterion and the remaining comparison

On the fixed old field the relations of the geometric CM characters are \(\varphi_{A_*}=\varphi_{E_*}\eta\), \(\varphi_{B_*}=\varphi_{E_*}\eta^2\), with the same \(\eta(g)=g(s)/s\) as in [the original odd-layer systems](R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md). Indeed each step in the permuted cycle is multiplication by \(9\) in the short coefficient modulo a rational sixth power. In particular \(E_*\to A_*\) has coordinate multiplier \(s^2\) on the abscissa scaling parameter (the map is \((x,y)\mapsto(s^4x,s^6y)\)); its Galois phase in the old CM convention is \(\eta^{-2}=\eta\). This becomes an integral CM isomorphism at every large inert \(p\): the real cube root of three has a \(p\)-adic realization in \(\mathbf Q_p\) since \(p=2\bmod3\). The original rank-one and rank-two systems can thus be paired without choosing an additional isomorphism over a varying \(p\)-field.

Use the genuine BKO global elliptic units for \(A_*\) and \(E_*\), not units obtained by translating one of the old six test points. With the same trace, restriction, conjugation and local signed lines as in [the fixed-cubic cup](../notes/2026-12-07-the-two-e24-signed-systems-over-one-fixed-pure-cubic-field.md), the conjugated \(A_*\) class paired with the \(E_*\) class has local invariant an Iwasawa unit times \(\iota(\mathscr L_{A_*})\iota(\mathscr L_{E_*})\). This follows by the projection formula for the two norm-compatible classes and BKO Lemma 3.15 on the two genuine opposite signed bases. The good inert local trace law and the signed finite-condition control depend on the local CM isomorphism already specified; the global units are those of their respective curves. The two independent rational points give \(t^2\mid\mathscr L_{E_*}\) for \(t=\gamma-1\). The analytic-rank-one theorem gives \(\mathscr L_{A_*}(1)\ne0\); the rank-zero function of \(B_*\) is a unit at all sufficiently large good inert primes. In particular
\[
 [t^2]\operatorname{inv}_p C
   =b_p(1)\mathscr L_{A_*}(1)[t^2]\mathscr L_{E_*},
 \qquad b_p(1)\in\mathcal O_{K,p}^{\times}.
\]
The original usual Selmer corank is bounded by the \(t\)-order of the plus function via the complementary signed local condition and the signed main conjecture, exactly as in the cited control proof. A nonzero right hand side therefore bounds the usual corank by two. The independent rational points exhaust that corank, so the entire usual primary group is finite. Its nonzero coefficient is sufficient at any finite \(p\)-adic valuation.

The old spherical first-neighbor vectors at five have a different exact support. The finite group acts on those six directions by the permutation representation on \(\mathbf P^1(\mathbf F_5)\), which is the trivial representation plus Steinberg. On the old inert CM form the spherical adjacency sum vanishes since \(a_5=0\). The remaining orbit therefore lies in the Steinberg summand. The two new \(K(5)\) types in (3) are cuspidal. A finite Hecke combination acting on either old spherical slot cannot turn it into the new type; even the original neighbor translate of a vector already in the new central fiber has zero complete toric projection. Changing the actual inducing Hecke character changes the two global theta sums before taking norms. The local nonzero normalization (3) is available for both new slots, but does not compute \([t^2]\mathscr L_{E_*}\). A cross-prime nonvanishing result for that full coefficient remains necessary.

## Reproducible certificate run

The committed certificate was executed without modification by [Actions run 47977655507](https://github.com/Rogerhu12/math-research-public/actions/runs/47977655507), job `147178948038`, with conclusion `success`. The runner made a partial sparse clone and an actual `git pull --rebase origin main` at **2026-12-08 03:17:47 UTC**, reading commit `aabdc9bb1af53023d6a97ce1ad402b1369d7bd8b`. The root and topic README diffs against the previously reviewed commit `132d320a4696f6f709f228f3205b86e488836625` were both empty.

The script SHA256 was `70d457bca0e38a47cdab7bc2fc2019b8917bc7e259d8b79fa5cd733e571aa00d`. It uses 2500 Fourier coefficients, denominator 1000 for the interval endpoints, and fixed-point scale $10^{10}$. All exact assertions for the six Mellin certificates and all fifteen complete finite projector sums passed. The printed minimum integer lower enclosures (full interval, then the shorter interval specified in the script) were:

```text
222264   10000000000  10000000000
24696     -285144923   1654604999
2744       8809208206   8809208206
-1800    10000000000  10000000000
-16200   10000000000  10000000000
-200      -126313762   3243222426
```

The projector numerators with denominator 24 were `0` three times, `3` six times, and `12` six times, with the specified rotation giving `12` and the original axes giving `0`. These are interval and finite-group certificates for the preceding proofs; they do not assert nonvanishing of the cross-prime Heegner coefficient.
