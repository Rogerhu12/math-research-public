# The complete joint angular reading in one split Gaussian ray coefficient over the real quadratic field of discriminant 876

**Status: proved intermediate result.** This identifies the complete original marked joint coefficient. It supplies neither infinitely many successful study primes nor finiteness of the whole Tate–Shafarevich group.

Fix $d=219$, $F=\mathbf Q(\sqrt d)$, $K=\mathbf Q(i)$, $L=FK$. Take the original ray $q=a^2+b^2\equiv13\bmod24$, with $(73/q)=-1$, $\pi=a+bi$ primary, $\pi\equiv3+2i\bmod8$, and $I=i\bmod(\pi)$. Use the original $B_q,C_q,z_+,z_-$, $f_0=z_+^2/z_-^2$, $N=q+1+2a$, and the same oriented place as in R57.149–151. All fixed bad primes of those readings remain excluded. In particular $q$ is inert in $F$, split in $K$, and $z_\pm$ are the two actual Miller markings. Let $J:\mathbf F_q^\times\to\mathbf Z/p^e$ be the given angular homomorphism, with $p>3,\ p^e\mid q-1$. Write $\eta(n)=(2/n)$ at odd $n$.

For signed odd $z$, $z^2<dq^2$, $q\nmid z$, put
$$
 \xi=(q+z/\sqrt d)/2,\qquad \mathfrak A_\xi=(z+q\sqrt d)/\mathfrak p_2,\qquad m=N\mathfrak A_\xi=(dq^2-z^2)/2.
$$
Here $\mathfrak p_2$ is the ramified prime of $F$. For every integral $L$-ideal $\mathfrak l$ of relative norm $\mathfrak A_\xi$, let $u$ generate its ideal norm in $K$. At the two split Gaussian residues write $U=u\bmod(\pi)$, $V=\bar u\bmod(\pi)$; thus $UV=m\bmod q$. The pair $(U,V)$ is read modulo $(u_0,\bar u_0)$ for $u_0\in\mu_4$. Define
$$
 t=I\,U/V,\quad X=I(t+1),\quad Y=t-1,\qquad
 \Phi(t)=-\left(\frac{XY}{q}\right)
 J\left(\frac{(X^2+Y^2)^2-4z_+^2X^2Y^2}
              {(X^2+Y^2)^2-4z_-^2X^2Y^2}\right).
$$
At $X Y=0$ give the term its original value zero. The quartics have no zero on the physical lines. The tests on $t$ below are invariant under changing $t$ to $-t$. Put $T_j=(35\cdot97/(17^2\cdot109))^8$. Then
$$
 \boxed{\quad 4N J(B_q/C_q^{12})=
 12N J(T_j)+
 \sum_{\xi}\ \sum_{N_{L/F}\mathfrak l=\mathfrak A_\xi}
 \big\{12N\,\eta(m)J(UV)+b\,\Phi(IU/V)\big\}.\quad}                 \tag{1}
$$
The $\xi$ sum uses both signs, and the two tests are applied to the same ideal, with the same two ray residues. There is no $f_0$ summand in (1). The two omitted source lines and the two omitted target lines will both be evaluated below. In particular the formula keeps the $p$-part of the split ray group integrally.

The actual Hilbert coefficient lattice, its cusp normalization, the Gaussian divisor sums, the single-axis comparison and a single Eisenstein–Petersson reading on $q\equiv1\bmod8$ are due in this project to c9 R11, R15, R16, R18 and R20, in particular blobs 087628f90ac3fad1df9cfec818601768c329e37b, dda24e2331fc8d65bb9fdaba059e28ca44f2ff7b, 8f84b022acf90a332852ef517e5f5edfdd05fd3e, 279ef8014d333bae2adc4973a5f0dcae9723dc28 and de6189d50437b7eb21c19cfbc21ee21fb094c042. The present formula uses the $5\bmod8$ original ray, evaluates its actual boundary and puts the full Miller term on the same primitive split-ray coefficient. The fixed value $T_j$ agrees with c9 R18 (3); the physical dyadic test on the ordinary slices changes with the ray.

## The individual original colour characters on the open shell

Take the full $q$-primitive integer shell $x^2+y^2+z^2=dq^2$. Every coordinate is odd. By R57.151–154 its original reading satisfies $2J(B_q)=\sum w J(r)$, where $r=(-5,5,-13)\cdot(x,y,z)$ is nonzero modulo $q$ and
$$
 w=\eta(x)\eta(y)+\eta(x)\eta(z)+\eta(y)\eta(z).
$$
The three individual products each have total zero on *each* residue line. Indeed the 32 allowed odd triples modulo 8 are equidistributed on each line by R57.154; their three bits have even sum since $dq^2=3\bmod16$. Each nontrivial pair character is balanced. For any one of these three weight functions, a common homogeneous linear slot on a line may therefore be replaced by any other nonzero slot on that line. The ratio of the two values on all its lifts is constant modulo $q$. Permuting coordinates preserves the full shell and carries $r$ to another everywhere nonzero slot. The three weighted sums with $J(r)$ are consequently equal. In particular the single weight $w_j=\eta(x)\eta(y)$ reads $2J(B_q)/3$. This argument works at full angular precision and does not take a cube root in $\mathbf F_q^\times$.

Use the slot $z$ for $q\nmid z$ and $x$ on each of the two lines $q\mid z$; $x\ne0$ on both. On the first set the residue modulo 16 gives $w_j=\eta(z)=\eta(m)$. At $z>0$ the number of ordered signed $(x,y)$ is $4A(m)$, where $A(m)=\sum_{k\mid m}(-4/k)$. In fact
$$
 x+iy=(1+i)u,\qquad N u=m,
$$
and the four Gaussian units account for the four choices over an ideal. The complete three-colour slice has weight
$$
 W_q(z)=4\eta(z) A(m)+4(1+\eta(z))D(m),                               \tag{2}
$$
where $D(m)=\sum_{N\mathfrak b=m}\kappa(\mathfrak b)$ and $\kappa((h+ik))=(-1)^{(h+k-1)/4}$ for the primary generator $h+ik$, $h$ odd, $k$ even, $h+k=1\bmod4$. This is the fixed Gaussian character of c9 R11. For $\eta(z)=-1$, the two other signs cancel since $\eta(x)=-\eta(y)$. For $\eta(z)=1$, one has $m=1\bmod8,\ k=0\bmod4,\ h=1\bmod4$. Each associate then has $\eta(x)=\eta(y)=(-1)^{(h+k-1)/4}$. This proves (2).

## The two original exceptional directions

Write $z=\pm e_0 q$, $e_0=1,3,5,7,9,11,13$. In this paragraph assume $q$ avoids primes dividing $d-e_0^2$, a fixed finite exclusion. The primitive Gaussian possibilities are precisely $x+iy=\pi^2v$ and $\bar\pi^2v$, $Nv=d-e_0^2$, with all associates. Both orientations give the same integer weights since $\pi^2=\bar\pi^2=5+4i\bmod8$. The untouched nonzero slot at $(\pi)$ is
$$
 x=(\bar\pi^2/2)\bar v \quad\hbox{or}\quad x=(\bar\pi^2/2)v
 \pmod{\pi}
$$
respectively. For either the full or single weight the common scalar drops, by the separate zero sum on each line. Pairing the two places leaves $J(v\bar v)=J(d-e_0^2)$. The two choices for the sign of $z$ cancel the initial factor 2 on the shell reading.

| $e_0$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\#\{v\}$ | 8 | 0 | 8 | 16 | 0 | 4 | 12 |
| $\sum_v w$ | −8 | 0 | −8 | −16 | 0 | 12 | 20 |
| $\sum_v w_j$ | −8 | 0 | 8 | −16 | 0 | 4 | 12 |

For instance the unsigned positive legs of norm $218,194,170,98,50$ are $(7,13),(5,13),\{(1,13),(7,11)\},(7,7),\{(1,7),(5,5)\}$, with both orders wherever distinct. The single weight on these lines is $-\eta(e_0)$. Multiplying the fixed norm values to the displayed exponents gives $T=(35^3/(109\cdot97\cdot17^2))^8$ and $T_j$, respectively. Thus
$$
 J(B_q)=J(T)+\sum_{z>0}W_q(z)J(z),\qquad
 J(B_q)/3=J(T_j)+4\sum_{z>0}\eta(z) A(m)J(z).                         \tag{3}
$$
Each sum here uses the open slices only. Subtraction gives the exact relation between the two actual fixed-character tests
$$
 \sum_{z>0}\big\{(1+\eta(z))D(m)-2\eta(z)A(m)\big\}J(z)
             =4J(97^2/(17^2\cdot109)).
$$
The fixed scalar in the full slice is the same physical axis constant occurring in R57.100. The three-axis character equality has been applied before drawing any conclusion about periods.

## The actual Hilbert coefficients, including the old ramified places

The different is $\mathfrak d=(2\sqrt d)$. Put $\mathfrak c=\mathfrak p_2/\mathfrak d$. The totally positive members of $\mathfrak c$ of odd trace $q$ are exactly the displayed $\xi$ with $z$ signed odd and $z^2<dq^2$, before $q$-depletion. Indeed $F$ has integral basis $1,\sqrt d$ and $\mathfrak p_2$ imposes equality of the parities of those two coefficients. Their positive index ideals are $\mathfrak A_\xi=(\xi)\mathfrak c^{-1}$, prime to 2 since $dq^2-z^2=2\bmod8$. The cusp convention is that of c9 R15, with the chosen parallel-weight-one component scaled by $N(\mathfrak c)^{-1/2}=\sqrt{438}$ so that its positive coefficient is the stated ideal coefficient. Diagonal restriction on this component sums these coefficients at the prescribed trace.

For every $q\nmid z$ the map
$$
 \{\mathfrak l\subset\mathcal O_L:N_{L/F}\mathfrak l=\mathfrak A_\xi\}
 \ \longrightarrow\
 \{\mathfrak b\subset\mathbf Z[i]:N_{K/\mathbf Q}\mathfrak b=m\},
 \qquad \mathfrak l\longmapsto N_{L/K}\mathfrak l
$$
is a bijection. In fact at an odd $l\mid m,\ l\nmid 2dq$, the equation $z^2=dq^2\bmod l$ forces $l$ to split in $F$; since $l\nmid q$, exactly one prime over $l$ occurs in $\mathfrak A_\xi$. Above that component the extension is just the Gaussian algebra at $l$. Thus each Gaussian local ideal of norm the prescribed power gives exactly one lift. If a ramified $l=3,73$ occurs then $l\mid z$ and $v_l(m)=1$. At 3 the Gaussian field is inert and the extension over the ramified real place is unramified quadratic, so both sets are empty. At 73 the Gaussian field splits, both sides have two choices, and the norm to $K$ from either ramified degree-two local field keeps the residue degree one. There is no factor at 2 or $q$. This proves the stated bijection on every index used in (1). When $q\mid z$ the excluded ideal is divisible by the prime $(q)$ in $F$, precisely the two exceptional directions already paid above.

The relative discriminant of $L/F$ is one. Indeed the three fundamental discriminants of this biquadratic field are $876,-4,-219$, with product $876^2$. Over $F$ the untwisted norm counts are the positive coefficients of the parallel-weight-one Eisenstein system $\mathbf1\boxplus\omega$, where $\omega=\chi_{-4}\circ N_F$ is the relative character; it is unramified at all finite places and odd at the two real places. The $D$-coefficient instead uses $\kappa\circ N_{L/K}$, which is not invariant under $\operatorname{Gal}(L/F)$: $\kappa^c/\kappa=\chi_8\circ N_K$ on odd Gaussian ideals. For the primary $h+ik$ the ratio is $(-1)^{k/2}=\eta(h^2+k^2)$. After base change this is still nontrivial since $\sqrt2\notin L$. Thus the $\kappa$-system is a genuine dihedral Hilbert cusp system. At the Gaussian prime $1+i$, $\kappa$ is trivial on $1+(1+i)^5\mathcal O_2$ since the sum of real and imaginary coefficients of $(1+i)^5\alpha$ is divisible by 8; its value on $1-4=-3$ is $-1$. Its conductor exponent is exactly 5. The extension over $K$ at this place is unramified quadratic, as $-219=5\bmod8$; the norm is onto each unit filtration, preserving that conductor exponent. No finite ramification of this character occurs elsewhere. In particular (3) allows the single $A$-test on the whole original scalar with all dyadic corrections paid.

Use the full group
$$
 \mathcal D_q=(\mathbf F_q^\times\times\mathbf F_q^\times)/
       \{(\varepsilon,\bar\varepsilon):\varepsilon\in\mu_4\}.
$$
Sending an ideal prime to $q$ in the Gaussian class-number-one field to the residues of its generator gives a ray character valued in $\mathcal D_q$. On $L$-ideals, compose with the norm to $K$. Include also the fixed factor $\eta(N_{L/\mathbf Q}\mathfrak l)\in\{\pm1\}$ on the odd ideals. The single coefficient used here is the sum of the corresponding basis elements in the integral group ring of $\{\pm1\}\times\mathcal D_q$, over the trace and relative ideals in (1). Equivalently these are the positive ideal coefficients of the group-valued Hilbert theta on this component, depleted on the nonunits at $2,q$ and restricted to the rational diagonal, with coefficient at $q$. This last description can also be checked in characteristic zero by evaluating every group character: the Hilbert theta of the induced finite character has the indicated ideal coefficients by quadratic induction, with the two characters of the Eisenstein system when it descends. Remove the Euler factors at $q$ for any specialization unramified on either factor. The ideal-sum construction already gives the integral group-ring element, so recovery uses no Fourier denominator at $p$.

By the separate zero-total assertion on each open line, $\sum_{\xi}\eta(m)A(m)=0$. Since $m=-z^2/2\bmod q$, multiplying (3) out on both signs of $z$ yields
$$
                    J(B_q)=3J(T_j)+3\sum_{\xi,\mathfrak l}\eta(m)J(UV).        \tag{4}
$$
The single source term depends only on the dyadic sign and the norm projection of this combined coefficient. At first order the tame norm twist of the Eisenstein divisor sum gives exactly one half of its radial test: pair divisors $\mathfrak b$ and $\mathfrak A_\xi/\mathfrak b$ in $a(\mathfrak A_\xi)=\sum_{\mathfrak b\mid\mathfrak A_\xi}\omega(\mathfrak b)$. One has $\omega(\mathfrak A_\xi)=1$ since $m=1\bmod4$; hence
$$
 \sum_{\mathfrak b\mid\mathfrak A_\xi}\omega(\mathfrak b)J(N\mathfrak b)
                   =\tfrac12 A(m)J(m).
$$
This holds in the given finite ring and keeps the actual norm-twist and cusp. For a single complex order-$p$ character it is the first residue at $\zeta_p-1$ after subtracting the untwisted sum. At greater depth it is the linear term of the integral tame group ring. This identification at the fixed Fourier coefficient does not require a new theorem on nonvanishing of Hilbert periods.

## The split residue and the cancellation of the four-quartic boundary

For a generator $u$ as above, the original integer pair satisfies $x+iy=(1+i)u$; its four associates act by signed quarter turns. On the open chart
$$
 t=(x+Iy)/(x-Iy)=IU/V,\qquad [x:y]=[I(t+1):t-1].
$$
There is no zero denominator since $x^2+y^2=-z^2\ne0\bmod q$. A quarter turn sends $t$ to $-t$; it preserves the two quartics and the sign $-(\frac{xy}q)$ since $(-1/q)=1$. Also $t$ is a square because $-t=(z/(x-Iy))^2$. Hence each Gaussian ideal contributes four times the *same physical* $\Phi(t)$. On the two closed lines $y=\pm I x,\ z=0\bmod q$, one has $(xy/q)=(I/q)=-1$ since $q=5\bmod8$. The ratio of the two quartics is exactly $f_0$. R57.151 gives 96 points over each line. Consequently the full ternary target $T_q$ of that result satisfies
$$
                 J(T_q)=4\sum_{\xi,\mathfrak l}\Phi(IU/V)+192\,J(f_0).        \tag{5}
$$
Substitution into its original joint formula
$$
 96N J(B_q/C_q^{12})=
            -1152bJ(f_0)+96N J(B_q)+6bJ(T_q)
$$
shows that the two closed terms in (5) cancel the normalization exactly. Apply (4) and divide by the fixed unit 24 to obtain (1).

There is a useful integral check of the joint coefficient before taking either logarithm. Each square class $t$ modulo the sign action $t\mapsto-t$ has exactly 96 ideals in the full open trace sum. Indeed every $t\in(\mathbf F_q^\times)^2$ gives two projective shell lines by choosing $z/(x-Iy)=\pm\sqrt{-t}$. The class modulo sign gives four lines with their 96 respective lifts. Dividing by the free action of $\mu_4$ on Gaussian generators gives 96 ideals, counted with the signed trace index. The same argument with $w_j$ shows that exactly 48 have $\eta(m)=+1$ and 48 have $-1$. This identifies the complete unweighted and dyadically signed images on the ratio quotient, while the norm coordinate in (4) retains its actual values inside each fibre.

At $q=157,\ I=28,\ a=11,\ b=-6,\ J(5)=1\bmod13$, direct Gaussian-ideal enumeration gives 3744 ideals. The three-coordinate boundary reads 11, the single-axis boundary reads 12, the signed sum of open multiplicities is zero, and the open sum in (5) reads 5. Formulas (2)–(4) all give $J(75)=6$ for the original marked product. Formula (1) gives $4N(J(75)-12J(71))=0\bmod13$ with the original Miller value $71$. This finite check uses the actual nonzero source coordinate. Uniform control of the joint sum across study primes remains open.
