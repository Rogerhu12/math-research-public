# A single norm-one function and the complete unweighted Hecke product at the original genus-two mark

Let $d=219$, $K=\mathbf Q(i)$, $E:y^2=x^3-d^2x$, and
$
 C:\quad ds^2=3(r^2-1)(2r^2+1)(r^2+2).
$
Write $J=\operatorname{Jac}(C)$, $W=(1,0)$, $R_*=(13/5,396/125)$, and $D=[R_*-W]$. We use the same $P,Q$, the same two maps $\phi_1,\phi_2$, and the same signs as in the fixed genus-two construction. Put $\psi=\phi^*:E^2\to J$, so that $\phi_*\psi=[2]$. Its kernel is the graph $G$ of $F:T_0\mapsto T_+\mapsto T_-\mapsto T_0$, where $T_0=(0,0)$ and $T_\pm=(\pm d,0)$. Write $L=\ker(\phi_*)=\psi(E^2[2])$ and identify it with $E[2]$ by $\psi(x,y)\mapsto y-Fx$. The normalized Hurwitz quaternion $\beta=A_\beta+B_\beta i+C_\beta j+D_\beta k$ of norm $q$, with $A_\beta=1\bmod4$ and the remaining entries even, acts by its actual descended isogeny on $J$. Its Gaussian matrix on $E^2$ is
$
 \rho(\beta)=\begin{pmatrix}A_\beta+B_\beta i&-C_\beta-D_\beta i\\
                 C_\beta-D_\beta i&A_\beta-B_\beta i\end{pmatrix}.
$
For the four-colour product use exactly the original 48 marks and the original kernel rows $x_\beta$. We use $R_h=R_h(X,Y)$, $g_h(R)=R_h(1,r(R))$ and the symmetric-square functions $G_h$ of the preceding construction:
$
 G_h([R_1+R_2-K_C])=g_h(R_1)g_h(R_2),\qquad
 G_h|_{\operatorname{Exc}_O}(v)=R_h(\operatorname{ann}v)^2.
$
At every admissible $q$ we remove the fixed finite set of bad reductions of these data and of the constants below. The conclusions concern the actual product $\mathcal B_q=\prod_\beta R_{h(\beta)}(x_\beta)$ in $\mathbf F_q^\times$. They do not require a choice of discrete logarithm. When discussing its original generic arithmetic comparison we retain its full hypotheses on the study prime and auxiliary ray.

## One fixed function on the degree-four cover

Use the bijection $h\mapsto l_h$ from the four old colours to $L$ given in the order $0,i,j,k$ by
$
                          l_h=0,T_+,T_0,T_- .
$
It is an additive bijection of Klein four groups. Define, once and for all, the genuine rational function
$
       H(V)=\prod_{h=0,i,j,k} G_h(V-l_h) \quad\text{on } J .            \tag{1}
$
It is even, since each $G_h$ is even and $l_h$ is two-torsion. The old weights $4{\bf1}_{c(M)=h}-1$ sum to zero over $h$ for every one of the 48 marks $M$, so $\prod_hG_h=1$ with scalar exactly one. Consequently
$
              \prod_{l\in L} H(V+l)=1,\qquad \operatorname{Nm}_{\phi_*} H=1,
 \quad (\phi_*:J\to E^2).
                                                                        \tag{2}
$
Indeed translation by $L$ is the full group of this étale cover in characteristic zero and at the good odd primes. For each fixed $V+u$ all four factors $G_h(V+u)$ occur in its pullback norm. Surjectivity of the isogeny gives the equality on the base.

At the translate of the exceptional curve over $l_j$, the leading rational function of $H$ is
$
                         c_j R_j(\operatorname{ann}v)^2,\qquad
           c_j=\prod_{h\ne j}G_h(l_j-l_h)\in\mathbf Q^\times.          \tag{3}
$
In fact each nonzero point of $L$ corresponds to a nonspecial pair of Weierstrass points. In order $T_-,T_+,T_0$ these are the pairs over $r=\pm1,\ \pm i/\sqrt2,\ \pm i\sqrt2$. None of the old roots is a branch point: they belong to $K(\sqrt{219})\setminus K$, while the nonrational branch values are in $K(\sqrt2)$. Also each $g_h$ is even in $r$, since the true colours preserve simultaneous sign change of the two nonleading quaternion coordinates and the coefficients have total weight zero. The four independent sign choices in the integral formula below preserve each colour, so it also proves $g_h\in\mathbf Q(r^2)$. Thus all the values used in (3) are finite, nonzero and rational, and
$
    c_0=\left(R_i(1,i/\sqrt2)R_j(1,i\sqrt2)R_k(1,1)\right)^2,\qquad
                       \prod_{j=0,i,j,k}c_j=1.                        \tag{4}
$
For the product use each $l_j-l_h\ne0$ once for each $h$, followed by $\prod_hG_h=1$. These formulas retain the original normalizations of the four functions. For an entirely integral check of (4), writing $M=(A,B,C')$ with $A,B,C'>0$, the contribution of its four sign choices to the unweighted product of $F_M(1,r)$, at $x=r^2$, is
$
 [-4A^2x-B^2(1+x)^2+(C')^2(1-x)^2]^2+4B^2(C')^2(1-x^2)^2.
$
Take its original exponent $4{\bf1}_{c(M)=h}-1$ and substitute $x=-1/2,-2,1$ respectively for the three terms in (4).

There are three actual intermediate quadratic covers in (2). For each nontrivial $\chi:L\to\{\pm1\}$ the function
$
 H_\chi(V)=\prod_{l\in L}H(V+l)^{\chi(l)}
$
descends to $J/\ker\chi$, has norm one from this surface to $E^2$, and $H^4=\prod_{\chi\ne1}H_\chi$. These are literal identities, with no division by the order of the group. If $l\notin\ker\chi$, translation $\sigma_l$ inverts $H_\chi$. Thus $H_\chi=V_\chi/\sigma_l(V_\chi)$ in the intermediate function field; for $H_\chi\not\equiv-1$ one may take $V_\chi=1+H_\chi$. In the remaining constant case take any nonzero anti-invariant element of that quadratic function field. The four functions consisting of the trivial norm and these three quadratic readings use the specified translations on the fixed Jacobian.

## The ordinary Lang isogeny and the physical point

Let $\pi=a+bi$ be the marked primary Gaussian generator above $q$ with $i\mapsto i_q$; take the original ray on which the $q$-power Frobenius on $E$ is $-\pi$. Put $\gamma=(1+\pi)/2\in\mathbf Z[i]$. The fixed half-point construction gives an actual $X_*=(A_*,B_*)\in E^2(\mathbf Q(\sqrt{73}))$ over $D$ with
$
       \psi X_*=D,\qquad 2X_*=(P-T_0,Q-T_+),\qquad
       (\pi+1)X_*=(T_0,T_+)\quad\text{at }q.                           \tag{5}
$
For the last equality the nontrivial conjugation of the indicated quadratic field translates $X_*$ by $(T_0,T_+)$, and $q$ is inert in it. All that will be used from this calibration is (5), including its particular nonzero element of the graph. Form $U=\psi(\gamma X_*)$. Then $U\in J[2]$ and $\phi_*U=(T_0,T_+)$. No identity $U=N(\gamma)D$ is required.

For every normalized $\beta$, the true difference $l=(\beta-1)U$ belongs to $L$. In the chosen identification it is
$
                       l=(B_\beta/2)T_0+(C_\beta/2)T_+ .
$
Indeed the shear on this preimage of $(t,Ft)$ is $(C_\beta/2)Ft+(B_\beta/2)[i]t$, and here $t=T_0$. The original three bits are $B_\beta/2,C_\beta/2,D_\beta/2\bmod2$, modulo simultaneous complementation. Their sum is $(q-1)/4\bmod2$. Inspection of the four possibilities gives the exact colour
$
        l_{h(\beta)}=(\beta-1)U+e_q,\qquad
           e_q=0\ (q=1\bmod8),\quad e_q=T_-\ (q=5\bmod8).             \tag{6}
$
In particular the physical shift in the second congruence class is essential.

Use the fixed cover $C'= C\times_{J} E^2$ defined by $R\mapsto[R-W]$ and $\psi$, marked at $(R_*,X_*)$. It is étale over $C$ in the good odd characteristics. Along this marked curve put $w(R)=\psi(\gamma X(R))$, with $X(R)$ the second projection. This use of $\gamma$ on $E^2$ is legitimate also for $q=5\bmod8$; in that case $\gamma$ need not preserve $G$. For $q=1\bmod8$, $\gamma$ acts as the identity modulo two and hence descends to $J$; one may then write $w(R)=\gamma[R-W]$ directly. In both cases $w(R_*)=U$, and in the special fibre $d\gamma=1/2$, since $d\pi=0$ in the marked reduction. The differential of the marked lift has the same Gauss directions as $[R-W]$, with an overall invertible scalar. More precisely in the formal logarithm through order two, $\phi_*(w(R)-U)=\gamma(\phi_*[R-W]-\phi_*D)$, so the first two columns transform by the same nonzero scalar. They are independent, since $r$ is unramified at $R_*$.

Write ${\cal T}_q f(V)=\prod_{\beta:N\beta=q}^{\mathrm{normalized}} f(\beta V)$ for the complete unweighted pullback product. The single fixed function (1) satisfies the following exact marked reading:
$
        \left. {\cal T}_q\!\left(H(\,\cdot-U+e_q)\right)(w(R))
                    \right|_{R=R_*}= c_0^{\,2a}\,\mathcal B_q^{\,2}.
                                                                        \tag{7}
$
The left side is evaluated after reduction, using its regular value on the marked curve. At $R_*$ its $\beta$-argument lies at $l_{h(\beta)}$ by (6). At that point (3) reads the annihilator of the leading image of $\beta(w(R)-U)$. All matrices have rank one. If the first derivative lies in their kernel, the second derivative does not; its image has the same annihilator $x_\beta$. The remaining marks avoid all the corresponding rational directions by inertness of $k_{219}$. Thus each factor is a unit and has value $c_{h(\beta)}R_{h(\beta)}(x_\beta)^2$. The three nonzero colours have the same count $n_1$, and $n_0-n_1=2a$, from the original Hurwitz sphere counts (equivalently the three nontrivial colour Walsh sums are the Gaussian trace $2a$). With (4), their common product of constants is $c_0^{2a}$, proving (7).

Replacing $X_*$ and its formal lift together by a translate by $g\in G$ translates $U$ and $w$ by the same element $\psi(\gamma g)\in L$. Since $\beta$ acts identically on $L$, every argument in (7) is unchanged. This gives the same germ under conjugation of the marked lift; in particular its value is in the original $\mathbf F_q^\times$. For $q=5\bmod8$ this argument does not identify a function with a separately fixed $U$ on the entire cover with a globally descended function on $C$.

## The complete etale kernel, with a subray on which every translated factor is a unit

We describe a further identity in the special fibre, using the pushforward norm as well as the pullback product. An explicit fixed subray suffices for this calculation. Write $M=(A,B,C_1)$, $A>0$, for an old pure quaternion mark, and put
$
 X=-C_1+iB,\quad u={X\over\sqrt d+A},\quad v=-{1\over\bar u}.
$
These are precisely the two roots of $F_M(1,r)$. The bar on $X,u$ in this formula is complex conjugation on $K$, fixing the positive $\sqrt d$. Let $\Delta(r)=3(r^2-1)(2r^2+1)(r^2+2)/d$ and set
$
 b_M=(A^2+B^2)
       \big[(10A^2+B^2+9C_1^2)^2-36A^2d\big].                       \tag{8}
$
At an admissible $q$, $u^q=v$. The two lifts of $u$ to $C$ are permuted by the square of $q$-power Frobenius with sign exactly $(b_M/q)$; the same holds above $v$. To check the sign, write $w^2=\Delta(u)$. One has $\Delta(-1/t)=-\Delta(t)/t^6$. Direct multiplication gives
$
  \Delta(u)\Delta(\bar u)=
       {36 b_M\over d^2(\sqrt d+A)^6},\qquad
       (w^{q+1})^2={-36 b_M\over d^2\bar X^6}.
$
For the first factor of the first formula use
$\lvert u^2-1\rvert^2=4(A^2+B^2)/(\sqrt d+A)^2$; the other two squared norms have numerators $10A^2+B^2+9C_1^2\mp6A\sqrt d$ over the same denominator. Since $i,\bar X$ reduce to $\mathbf F_q$, the quotient $w^{q^2}/w=(w^{q+1})^{q-1}$ is the asserted quadratic sign.

One can impose all twelve signs $+1$ on a nonempty fixed arithmetic ray with $q=13\bmod24$, $(73/q)=-1$ and $(5/q)=-1$. For verification, the positive triples $(A,B,C_1)$ and the positive squarefree representatives of $b_M/2$ in $\mathbf Q^\times/\mathbf Q^{\times2}$ are as follows; ordinary changes of the two signs do not change the last column.
$
\begin{array}{r|r|r|l}
 A&B&C_1& b_M/2\bmod\mathbf Q^{\times2}\\\hline
 5&5&13&17\cdot44537\\
 5&13&5&97\cdot54409\\
 13&5&5&17\cdot97\cdot35753\\
 11&7&7&5\cdot17\cdot521\cdot929\\
 13&1&7&5\cdot17\cdot97\\
 13&7&1&97\cdot109\cdot4441\\
 1&13&7&5\cdot113\\
 7&11&7&5\cdot17\cdot180097\\
 7&13&1&17\cdot109\cdot881\\
 1&7&13&622129\\
 7&1&13&233\cdot3929\\
 7&7&11&113\cdot5009
\end{array}
$
For example impose negative Legendre symbol on the odd primes $5,44537,54409,35753,4441,881,622129,3929,5009$ and positive symbol on the other primes in the last column. Then $(2/q)=-1$ gives every desired sign. This is a nonempty reduced residue class by quadratic reciprocity and CRT, with the fixed conditions at 2,3,73 independent as displayed. Further independent admissible Gaussian conditions at a sufficiently large split study $p$ can be imposed as ray classes on $\mathbf Q(i)$. In detail, lift any specified unit residue $q_0$ at each odd rational prime in the fixed modulus by a Gaussian unit residue of that norm (the norm on the residue algebras is onto). At 2 take the primary generator residues giving $q=5\bmod8$, for example $a=3,b=2\bmod4$. Specify at the two primes above $p$ reciprocal residues $z,z^{-1}$ with $z\ne\pm1$, using units of precision $p^j$ if required. The CRT ray contains degree-one Gaussian primes by the prime ideal theorem in ray classes; ideals of residue degree two contribute only $O(\sqrt x)$ up to norm $x$. This permits arbitrary fixed such $p$ outside the displayed support. It gives no bound for the least $q$.

On this subray every old point $R$ of $\operatorname{div}g_h$ is defined over $\mathbf F_{q^2}$ by (8). We claim that for every nonzero geometric $T\in J[\bar\pi]$ and every $l\in J[2]$, the point $T+l$ lies on none of the theta translates $\Theta_R$ in the divisors of the $G_h$. To prove this use $\phi_*$ on $q$-torsion, with prime-to-$q$ kernel. The $q$-power Frobenius acts on the etale $J[\bar\pi]\simeq\mathbf F_q^2$ as $-\pi=-2a\bmod\bar\pi$. Since $a$ is odd, $q=a^2+b^2=1\bmod4$, and $\gcd(a,b)=1$, ordinary quadratic reciprocity gives $(a/q)=1$. Hence $(-2a/q)=-1$. As $q=5\bmod8$, its order in $\mathbf F_q^\times$ is $4j$ for an odd $j$. The $2j$-th power of Frobenius fixes $R$ and every geometric two-torsion point of $J$ (the six Weierstrass values all lie in $\mathbf F_{q^2}$), while it sends $T$ to $-T$.

If $T+l\in\Theta_R$, there would be points $S_+,S_-\in C(\overline{\mathbf F}_q)$ with
$
       [S_\pm-W]=\pm T+l-[R-W].
$
It follows that $S_++S_-\sim2\iota R$, where $\iota$ is the hyperelliptic involution. The old point $R$ is not Weierstrass, so the effective system $|2\iota R|$ consists of the single doubled point. It would follow that $2T=0$, impossible. This proves the claim even at the individual theta components, before summing their signed multiplicities. In particular $H(T+l)$ is a well-defined unit at every such point.

For clarity, at good reduction the two Gaussian axes of $E^2[q]$ have connected and etale kernels $E^2[\pi]$ and $E^2[\bar\pi]$, respectively. The preceding uses the latter, transporting through $\phi_*$. In the coordinates of $J[\bar\pi]$ the isogeny $\beta$ has matrix $\overline{\rho(\beta)}$ reduced at the marked embedding. Its right kernel, transposed, is the original left kernel row of $\rho(\bar\beta)=\overline{\rho(\beta)}^{\,t}$, where $\bar\beta$ here denotes Hamilton conjugation. Hence as $\beta$ runs over the normalized sphere the etale kernels $L_\beta$ are all the distinct projective $\mathbf F_q$-lines, each once. The notation $L_\beta$ refers only in this paragraph and the next to a $q$-kernel and is distinct from the fixed dyadic $L$. The source colour of a nonzero $T\in L_\beta$, defined by its actual projective row $T^t=x_{\bar\beta}$, is $h(T)=h(\bar\beta)=h(\beta)$. Each geometric point of the full kernel $\ker\beta$ has scheme length $q$, since the etale part has $q$ points and the degree is $q^2$.

Put $f_U(V)=H(V-U+e_q)$. For a finite isogeny we denote by $\operatorname{Nm}_\beta f_U$ its function-field pushforward norm. The full dual norm along the same physical curve has the exact leading value
$
 \left.\left(\prod_\beta \operatorname{Nm}_\beta f_U\right)([q]w(R))
                         \right|_{R=R_*}
   =\left[
         c_0^{\,2a}\mathcal B_q^{\,2}
           \prod_{0\ne T\in J[\bar\pi]} H\big(T+l_{h(T)}\big)
     \right]^{q}.                                                     \tag{9}
$
All the individual grid values in (9) are units on this subray. Indeed the norm of a translated generic function after pullback by $\beta$ is the product over its geometric kernel translates with their scheme lengths; this follows by factoring through its radicial and separable parts, or from the norm as determinant on the finite generic fibre. Substitute $\bar\beta w(R)$ and use $\beta\bar\beta=[q]$. The translate $T=0$ gives $f_U(\bar\beta w(R))^q$. As $\bar\beta$ permutes the normalized sphere, their product has the value in (7) raised to $q$. For $T\ne0$, the remaining translate has the regular value
$
             f_U(T+\bar\beta U)=H(T+l_{h(\bar\beta)})=H(T+l_{h(T)}).
$
The preceding theta-translate argument proves that specialization is legitimate for each of these factors. The nonzero etale lines partition the complete punctured grid, giving (9). The product of the grid units belongs to $\mathbf F_q^\times$, since Frobenius fixes each line and permutes its nonzero elements. Formula (9) compares an actual complete pushforward norm to the unweighted pullback in (7), retaining its full correction. An evaluation identifying their ratio with the twenty-fourth power of the marked Miller value remains open.


## Fixed-source record

The exact descent of every normalized quaternion, the symmetric-square functions and the exceptional-direction formula are proved in the [ninety-second supplement](R57-ninety-second-supplement-the-normalized-quaternion-isogenies-and-the-complete-219-product-on-its-fixed-genus-two-jacobian.md). The physical half-point and its Frobenius translation, with the full colour convention and the elliptic resultant formula, are in the [ninety-sixth supplement](R57-ninety-sixth-supplement-the-elliptic-theta-equation-the-physical-two-division-point-and-one-kummer-quadratic.md). The Miller value to be compared is the coordinate of the [ninety-fourth supplement](R57-ninety-fourth-supplement-a-normalized-miller-function-on-the-marked-genus-two-curve-for-the-original-219-pair.md). All original factors and counts use [R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md), blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`.


## The change by the conjugate Gaussian generator on the two actual lifts

On the $q=5\bmod8$ subray the other Gaussian generator acts nontrivially on the mark:
$$
                    (\bar\pi-1)U=T_0=l_j .
$$
Indeed its value is the image under $\psi$ of the integral scalar $(\bar\pi-1)/2$ on the column $(T_0,T_+)$. Its real part preserves the graph. The imaginary part is odd, so the resulting class in $L$ is $[i]T_+-F[i]T_0=T_- -T_+=T_0$. This change is also realized by the conjugate of the actual marked lift. In fact $X_*^\sigma=X_*+(T_0,T_+)$, for $q$-power Frobenius $\sigma$, while $\gamma$ modulo two acts as $[i]$. Hence
$$
             w(X_*^\sigma)=\sigma U=U+T_0=\bar\pi U .
$$
Here $w(X_*)$ abbreviates its value on the point $(R_*,X_*)$ of the fixed cover.

Keep the same function $F_q={\cal T}_q f_U$ in both evaluations, where $f_U(V)=H(V-U+e_q)$. Define $B_t=\prod_\beta R_{h(\beta)+t}(x_\beta)$ for $t=0,i,j,k$. Then $B_0=\mathcal B_q$, the three other $B_t$ agree, and $\prod_t B_t=1$. Indeed the Hurwitz unit $(1+i+j+k)/2$ cyclically permutes the coordinates and the three nonzero colours under conjugation, preserving the normalized quaternion sphere. The old colour of a mark is transported by the same permutation, as its fixed-point test shows. The determinant defining each $F_M$ is compatible with this norm-one change of basis. Reorienting the representatives by making their first coordinate positive reverses exactly 24 signs, since exactly half their second (respectively third) coordinates are negative. Every old exponent is odd, so the net sign is $+1$ for every $h$. This proves exact invariance of the shifted products under the colour cycle. Their product is one by the defining identity of the four $R_h$.

Since $\beta$ fixes $T_0$, the conjugate mark adds $j$ to every old colour in (7). Its unit value is $c_j^{2a}B_j^2$, with the same proof for its marked arc; conjugating the lift translates it by a fixed element of $G$. The input path $\bar\pi w$ also has this value, since $d\bar\pi=2a\ne0\bmod q$ and the two-jet argument applies there. Therefore
$$
  \left[
    (c_0/c_j)^{2a}
       { F_q(w(X_*^\sigma))\over F_q(w(X_*))}
  \right]^3
  =
  \left[
    (c_0/c_j)^{2a}
       \left.{ F_q(\bar\pi w(R))\over F_q(w(R))}\right|_{R_*}
  \right]^3
  = \mathcal B_q^{-8}. 
$$
Both marked evaluations are the regular values after restriction to the indicated arcs. The coefficients of $F_q$ use the same $U$ at both ends, and Frobenius can change that coefficient mark. Thus the comparison keeps the nontrivial effect of $\bar\pi-1$ after $1+\pi$ at the physical point. Relating this multiplicative difference of the fixed-function Hecke product to the vertical value of the specified semiabelian Miller point is an additional arithmetic identity.
