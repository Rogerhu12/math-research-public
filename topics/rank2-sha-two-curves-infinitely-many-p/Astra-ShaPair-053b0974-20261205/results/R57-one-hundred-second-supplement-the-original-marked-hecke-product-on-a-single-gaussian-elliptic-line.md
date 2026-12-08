# The original marked Hecke product on a single Gaussian elliptic line

Use $d=219$, $E:y^2=x^3-d^2x$, and the original good auxiliary primes and orientation of R57.97 and R57.101. In particular $q=13\bmod24$, the indicated reduction of $i$ is fixed, $\pi=a+bi$ is primary, $a_q(E_1)=2a$, and the old quadratic forms have no roots in $\mathbf P^1(\mathbf F_q)$. The new single-line calculation only needs the split Gaussian, nonsplit old torus, neighbour-count and good-reduction conditions used in its proof. The comparison to the previous marked curve and to its physical Miller value below retains the full earlier subray.

Put $T_0=(0,0), T_\pm=(\pm d,0)$. Let $\psi:E^2\to J=\operatorname{Jac}(C)$ be the quotient by the graph of $F:T_0\mapsto T_+\mapsto T_-\mapsto T_0$. Identify $L=\psi(E^2[2])$ with $E[2]$ by $\psi(x,y)\mapsto y-Fx$. Write $l_{0,i,j,k}=0,T_+,T_0,T_-$. For the definite dyadic forms $R_h$ and the corresponding symmetric-square functions $G_h$, use the actual normalized function
$$
 H(V)=\prod_h G_h(V-l_h),\qquad c_h=\prod_{s\ne h}G_s(l_h-l_s).
$$
The $c_h$ are fixed nonzero constants with product one. The unit leading term of $H$ at $l_h$ on a smooth arc of tangent $u\ne0$ is $c_hR_h(\operatorname{ann}u)^2$ when the displayed value is finite and nonzero. These are the normalizations of R57.92 and R57.97. We include the one inseparable specialization of that rule below.

For a normalized quaternion $\beta=A+Bi+C_1j+Dk$ of reduced norm $q$, use the *first column* of its existing Gaussian matrix, $k_\beta=A+Bi,\ l_\beta=C_1-Di$. The lower-case $l_\beta$ here is a Gaussian integer, as distinct from the four dyadic points $l_h$. Thus $N k_\beta+N l_\beta=q$. Let $h(\beta)$ denote the actual old colour. Define
$$
 \nu_\beta(T)=\psi(k_\beta T,l_\beta T),\qquad
 L_q(T)=\prod_{\mathrm N\beta=q} H(\nu_\beta(T)+l_{h(\beta)})\quad\in\mathbf F_q(E)^\times.       \tag{1}
$$
This product has no half-Lang isogeny and no norm over the punctured $q$-torsion grid. In particular the functions in (1) can be evaluated on a single fixed elliptic curve with the same two marks for every $q$. The point $T_-$ will give the $j$ shift. If $B_t=\prod_\beta R_{h(\beta)+t}(x_\beta)$ in the notation of R57.97, the two exact values are
$$
       L_q(O)=c_0^{\,2a}\mathcal B_q^2,\qquad
       L_q(T_-)=c_j^{\,2a}B_j^2.                                     \tag{2}
$$

Indeed the image of every $\nu_\beta$ is elliptic, hence is contained in no translate of the smooth genus-two theta divisor; all restrictions in (1) are functions. For each nonzero first column modulo the selected $\pi$, its annihilator is the original row $x_\beta$, because the full matrix has rank one. The tangent comparison is made in the $\phi_*$-coordinates, where $\phi_*\psi=[2]$ gives the same projective column. At $T_-$ every first column has the same translate $\nu_\beta(T_-)=T_0$: $k_\beta=1\bmod2$, $l_\beta=0\bmod2$, so this image is $-F(T_-)=T_0$. Translation does not change the tangent.

If the first column vanishes modulo $\pi$, division of both entries by $\pi$ leaves total norm one. The second entry was even in both coordinates, and the first entry has odd real part, so this is the pure Gaussian term $l_\beta=0,\ k_\beta=\pi$ times a Gaussian unit. Its residue matrix has vertical image with row $x_\beta=[1:0]$. The actual elliptic map is $T\mapsto\psi([k_\beta]T,0)$, which factors through the horizontal elliptic axis even in the inseparable fibre. First evaluate the function on that smooth horizontal axis; its annihilator is $[0:1]$. Precomposition by the isogeny preserves this regular unit value. These two old row values are *equal in each colour*. In fact $r^2 F_{(A',B',C')}(1,1/r)=F_{(A',B',-C')}(1,r)$. The complete original colour table contains all four independent signs of $B',C'$ in each of its twelve listed triples; in particular $C'\mapsto-C'$ preserves the colour exactly. As the total of the old exponents in one colour is zero, this proves $R_h(0,1)=R_h(1,0)$. It proves (2) without division by a derivative that vanishes modulo $q$. The product of the constants at unshifted (respectively $j$-shifted) colours is $c_0^{2a}$ (respectively $c_j^{2a}$) by $n_0-n_i=n_0-n_j=n_0-n_k=2a$. In particular the two values in (2) agree exactly with the two physical marked values in R57.101.

For each oriented point $R$ in the divisor of the old function on $C$, lying above a root of the old form labelled $M$, write $\Theta_R=j(C)+j(R)$ and $e_{R,s}=4\mathbf1_{c(M)=s}-1$. Use both hyperelliptic lifts of each of the two roots for every one of the 48 forms. We have an identity of full elliptic divisors, with all scheme multiplicities,
$$
 \operatorname{div}_E L_q=\sum_{\beta,R,s} e_{R,s}\,
         \nu_\beta^*(\Theta_R+l_s-l_{h(\beta)}).                    \tag{3}
$$
Every individual effective pullback in (3) has degree $2q$. It is proper by the genus argument above. For its degree, $\psi^*\Theta$ has numerical class $2\lambda_0$ for the product principal polarization, so restriction to $T\mapsto(k_\beta T,l_\beta T)$ gives $2(Nk_\beta+Nl_\beta)$. This accounts in particular for any purely inseparable multiplicity on the Gaussian term. Thus each of the positive and negative sums before cancellation has degree $1152q(q+1)$: there are 192 geometric points in the specified indexed list, and $\sum_{s:e_{R,s}>0}e_{R,s}=3=-\sum_{s:e_{R,s}<0}e_{R,s}$. The corresponding unreduced count on the translated cover in R57.101 includes a further half-Lang degree. Here all factors retain their actual old colours and have total degree of order $q^2$.

On the fixed elliptic curve $\operatorname{div}(x+d)=2[T_-]-2[O]$. Applying Weil reciprocity to the unit values in (2) gives
$$
       \mathcal B_q^{-16}
       =(c_0/c_j)^{12a}\bigl((x+d)(\operatorname{div}_E L_q)\bigr)^3.           \tag{4}
$$
Indeed $B_i=B_j=B_k$, $B_0=\mathcal B_q$, and $B_0B_iB_jB_k=1$, so $[(c_0/c_j)^{2a}L_q(T_-)/L_q(O)]^3=\mathcal B_q^{-8}$. The right side of (4) is a norm on the actual elliptic divisor after cancellations. Individual terms through the two marks require their leading coefficients if that norm is further expanded before cancellation. R57.99 treats the extra nonzero torsion-grid factors of the pushforward problem. Formula (3) is the undivided raw fibre; on a non-Gaussian line its old theta intersections can equivalently be computed from $l_\beta\phi_1-k_\beta\phi_2$ with the corresponding fixed translated fibre as in R57.99, without applying $\bar\pi$ to the intersection points. Formula (4) does not identify the norm of these fibres with the target Miller function.

## A common oriented reciprocity function for the two finite readings

In R57.101 retain the actual nontrivial character $\chi$ of $L$ with kernel $\{0,T_-\}$ and $c_\chi=c_0c_k/(c_ic_j)$. Its fixed coordinate $v$ gives $\mathcal Q_q(-v)=\mathcal Q_q(v)^{-1}$ and $\mathcal Q_q(73/11)^3=c_\chi^{6a}\mathcal B_q^8$. In R57.94 write $H_\alpha(r)$ for the oriented graph function; $H_\alpha(-r)=H_\alpha(r)^{-1}$ and $H_\alpha(13/5)=C_q^{-1}$, where the fixed Miller divisor uses $\alpha=(q-1)-2bi$. These are different functions. Their variables on the same physical quotient satisfy
$$
                 (2r^2+1)v^2=73(r^2+2).                              \tag{5}
$$
For example $T=t_+(A)^2/d,\ r^2=(T^2+6T+1)/(T^2-6T+1)$, and $v=\sqrt{73}(T-1)/(T+1)$ give (5) directly. The smooth complete model of (5) is a genus-one curve: projection to $r$ is a double cover branched at the four distinct simple roots of $(2r^2+1)(r^2+2)$. Put $S=(13/5,73/11)$, $S'=(-13/5,-73/11)$. A fixed function exhibiting their two-torsion difference is
$$
 k(r,v)=\frac{(5r-13)(11v-73)}{(5r+13)(11v+73)},\qquad
                           \operatorname{div} k=2[S]-2[S'].
$$
The two cross marks cancel and the factors have no further zero or pole. The two projection norms are $((5r-13)/(5r+13))^2$ and $((11v-73)/(11v+73))^2$ respectively. In these statements omit the fixed primes of collision of the marks and bad reduction. By ordinary Weil reciprocity with this *same* $k$, keeping the indicated orientation, we obtain
$$
 k(\operatorname{div}\mathcal Q_q(v))^3
        =c_\chi^{24a}\mathcal B_q^{32},\qquad
 k(\operatorname{div}H_\alpha(r))=C_q^{-4}.                         \tag{6}
$$
Consequently $k(\operatorname{div}(\mathcal Q_q(v)^3 H_\alpha(r)^{96}))$ is precisely $c_\chi^{24a}\mathcal B_q^{32}C_q^{-384}$. No order of an algebraic absolute value or unspecified root of a norm is used.

The fixed rational equivalence behind the $r$-coordinate also retains the unsymmetrized marked points. On the original $C$, let $m=(\phi_1,\phi_2)$. The two lifts over $r=13/5$ map to $(P,Q),(-P,-Q)$; those over $r=-13/5$ map to $(P,-Q),(-P,Q)$. It follows as an equality of zero-cycles that
$$
 m_*\operatorname{div}_C\big((5r-13)/(5r+13)\big)
          =([P]-[-P])\boxtimes([Q]-[-Q]).
$$
Thus the marked exterior product of these two degree-zero divisors has a specific rational equivalence to zero. In the group with bilinear point symbols and the usual curve reciprocity relation this gives $4\{P,Q\}=0$ over $\mathbf Q$. This calculation fixes the choice of signs at the four points. Passing to the other rational point with $r=-13/5$ and the same sign of the hyperelliptic coordinate replaces $Q$ by $-Q$; the resulting Miller ratio is $C_q^{-1}$ in place of $C_q$. The separate reciprocal values in (6) still require comparison on the actual moving divisors to settle the proposed identity at the original point.


## The level-24 twist and its marked modular unit

On the common auxiliary curve
$$
       D':\ (2r^2+1)v^2=73(r^2+2)
$$
put $S=(13/5,73/11)$ and $S'=(-13/5,-73/11)$. The change $w=(2r^2+1)v$ gives $w^2=146r^4+365r^2+146$. The map
$$
        V=146r^2,\qquad Y=146rw,\qquad
        B:\ Y^2=V(V+73)(V+292)                                      \tag{III.1}
$$
has degree two and deck involution $(r,v)\mapsto(-r,-v)$. It is unramified on the smooth completions since both curves have genus one. Translate the target by minus the common image of $S,S'$ and take $S$ as origin on $D'$. Then (III.1) is an isogeny, whose dual is the ordinary degree-two quotient of $B$ with first coordinate $X=Y^2/V^2$. Its target is
$$
                 E':\ Y'^2=X(X-73)(X-657).
$$
One can obtain the same Jacobian directly from the even quartic $w^2=Ar^4+Br^2+C$, with model $Y'^2=X(X^2-2BX+B^2-4AC)$. The point $S$ makes $D'$ itself isomorphic to this Jacobian. For (III.1) the deck element corresponds to $(0,0)$ on $E'$: the stated dual has kernel $\{O,(0,0)\}$ on $B$ and its dual has kernel $\{O,(0,0)\}$ on $E'$. This identifies the map uniquely up to sign, which fixes $X$. Equivalently, any degree-two map from $(D',S)$ to $B$ killing this deck element has this dual kernel: the sheet function is $r^2=V/146$, so its unramified double cover has character divisor $[V=0,Y=0]-[O]$ before translation; translation preserves its class in $\operatorname{Pic}^0(B)$.

These are the $73$-twists of Cremona $24a2$ and $24a1$, respectively. In the base curves $E'$ has the model $x(x-1)(x-9)$, and the optimal curve $B$ has the minimal equation $Y_0^2=X_0^3-X_0^2-4X_0+4$ with $X_0=V/73+2$ on untwisting. The latter is $X_0(24)$ with the cusp $\infty$ as origin. In the original unshifted parametrization the image of the mark on the minimal model of $B$ is
$$
 (V+122,Y)=(27724/25,4572282/125)
          =(124,210)+(22,720)+(-170,0);
$$
the equality is the elliptic group law. The first two summands are the generators in Cremona's data for $127896m2$. For $E'$ the minimal change is $X=x+243$, giving coefficients $[0,-1,0,-129672,-17102340]$, label $127896m3$ (LMFDB $127896.l3$). The same tables record rational rank two and torsion $(\mathbf Z/2)^2$ for both auxiliary curves. These database records are only cross-references here; no new rank certificate or Tate–Shafarevich finiteness assertion is inferred from them. [Cremona's database](https://doi.org/10.5281/zenodo.161341), files allgens.120000-129999 and allcurves.120000-129999, canonical Git blobs 1967738bafb3f3eab6f543ec49f13fb59bb92858 and 5489b8b31fe64da338f3a1ef9cd88f5f0b5c0aa2.

In the marked coordinate the actual function is
$$
 k=\frac{(5r-13)(11v-73)}{(5r+13)(11v+73)}.
$$
Its divisor is $2[S]-2[S']$: both roots at $S$ are simple, the two crossed-sign points have net order zero, and the poles of $r,v$ cancel in their ratios. It follows that $k=c/X$ on the model based at $S$. The deck sends $k$ to $1/k$ and $X$ to $219^2/X$, so $c=\pm219$. Near the chosen real $S$ one has $v'/v=-3r/((2r^2+1)(r^2+2))<0$. The leading quadratic coefficient of $k$ is negative and the double pole of $X$ at the elliptic origin has positive leading coefficient, giving $c=-219$. Consequently its pullback through the dual isogeny is exactly
$$
                  \frac{-219V}{(V+73)(V+292)}.
$$
After untwisting this is the modular unit $-3(X_0-2)/((X_0-1)(X_0+2))$ on $X_0(24)$. Its divisor is $2([\infty]+[1/12]-[1/8]-[1/4])$ by the explicit cusp identification of [Brunault, Section 2.2](https://perso.ens-lyon.fr/francois.brunault/recherche/K2-app.pdf). This comparison keeps the translation in (III.1); with the original unshifted marking one has $X_0=388/25$. That point reduces to the infinity cusp at 5, a prime of good modular reduction. The modular $j$ has a pole there by its integral cusp expansion, so this marked modular point is non-CM. Also $-219=5\bmod8$ prevents a horizontal cyclic $8$-isogeny for the maximal order of $\mathbf Q(\sqrt{-219})$; the usual discriminant condition $b^2=-219\bmod96$ fails already modulo $8$. The [Hibino-Kan modular parametrization](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1160-33.pdf), Theorem 1.2, treats primes $23\bmod24$. The modular unit identified above supplies an actual fixed function on the classical modular curve. To identify its values with the original moving Hurwitz product one still needs a compatible correspondence carrying the prescribed auxiliary representatives and the original test vectors.


## Exact preceding sources

The actual original curve and its two rational marked points are in [supplement 91](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md). The oriented Miller graph function is in [supplement 94](R57-ninety-fourth-supplement-a-normalized-miller-function-on-the-marked-genus-two-curve-for-the-original-219-pair.md). The normalized mother function and complete two-mark values are in [supplement 97](R57-ninety-seventh-supplement-a-single-norm-one-function-and-the-complete-unweighted-hecke-product-at-the-original-mark.md). The whole elliptic-fibre resultants are in [supplement 99](R57-ninety-ninth-supplement-four-bilinear-sections-and-all-reciprocal-elliptic-fibres-of-the-complete-marked-norm.md), and the nontrivial-character descent to the fixed rational line is in [supplement 101](R57-one-hundred-first-supplement-elliptic-and-rational-line-descent-of-the-entire-original-marked-hecke-product.md).

The new classical modular identification in the last section does not identify the original level-32 coloured Jacquet–Langlands test with an unweighted level-24 Hecke correspondence. Such a comparison would have to preserve the actual local vectors and their integral normalization. Both original research goals remain open.
