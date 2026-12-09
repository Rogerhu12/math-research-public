# One original CM pair and one ternary Hecke orbit for the complete source and Miller discrepancy

**已证明的中间结论；两个原目标均未完成。**

Keep the original ray, orientations and good-prime exclusions of R57.147. Write $k=\mathbf F_q,\ K=\mathbf Q(i),\ d=219,\ \pi=a+bi,\ N=q+1+2a$. The letters $a,b$ refer to this Gaussian prime, not to a varying Hamilton representative. On $E_d$ let $D=iP,\ S=Q+D,\ S'=Q-D$. Put $z_+=x(S)/d,\ z_-=x(S')/d,\ f_0=z_+^2/z_-^2$. The coordinate $U=\ell/I$, $I=i\bmod\mathfrak q$, is the physical raw coordinate in R57.134. From R57.147 the fixed function on raw lines and the full target coordinate are

$$

 g(U)=\frac{B(U)-z_+^2}{B(U)-z_-^2},\qquad
 B(U)=\frac{(U^2+1)^4}{16U^2(U^2-1)^2},\qquad C_q^N=Y^{2b}.

$$

The original source $\mathcal B_q$ uses the 48 signed original Hamilton columns $m\in\mathscr M$ of norm $d$, with their four actual colours $c(m)$. For a varying line of colour $h$ use $e_{h,m}=4{\bf1}_{h=c(m)}-1$; the sum is zero. If $p_U=(IU,1)^t$ (with its usual homogeneous interpretation at infinity), $W_m(U)=\det(p_U,M(m)p_U)$, set $R_h(U)=\prod_m W_m(U)^{e_{h,m}}$. Its absolute scaling agrees with the original quotient by R57.126; rescaling $p_U$ is immaterial.

## All endpoints are fixed

Take the fixed fields $F=K(\sqrt3,\sqrt{146})$ and $L=F(\sqrt d)$. The original ray splits in $F$: $q\equiv13\bmod24$ gives $(3/q)=1,(2/q)=-1$, and $(73/q)=-1$. At a degree-one prime of $F$ over the chosen Gaussian place, $L/F$ is inert, since $(d/q)=-1$. Choose one old $m_0$, for example $(-5,5,-13)$ in the block of R57.126, and let $u_+,u_-$ be its two eigenlines, over $L$, with eigenvalues $s,-s$, $s=i\sqrt d$. They are interchanged by the local quadratic Frobenius.

For each $z=z_\pm$ define $r_1=\sqrt{z+1}+\sqrt{z-1}$, $r_2=\sqrt{z+1}-\sqrt{z-1}$, so $r_1r_2=2$. All square roots here can be taken in $F$. In fact

$$

 x(S)=3(96-65i)^2/11^2,\quad x(S)+d=2(156-60i)^2/11^2,\quad
 x(S)-d=6(48-65i)^2/11^2,

$$

and coefficient conjugation gives the three expressions for $S'$. The monic polynomial for the eight poles or zeros above $z^2$ is

$$

 (U^2+1)^4-16z^2U^2(U^2-1)^2
      =\prod_{j=1}^2\prod_{\eta=\pm1}(U^2-\eta r_j^2U-1).

$$

Indeed on putting $v=U-1/U$ the equation becomes $(v^2+4)^2=16z^2v^2$, with $r_1^2+r_2^2=4z$. Its four monic quadratics are exactly $W_{(-t/2,1,0)}(U)$, $t=\eta r_j^2$; in this convention $W_i=2U,\ W_j=U^2-1$ at finite $U$. Use the four pure vectors

$$

             M_{z,j,\eta}=\frac{d}{\sqrt{dz}\,r_j}\,(-\eta r_j^2/2,1,0)
                 \in F^3 .

$$

Each has bilinear norm $d$, because $1+r_j^4/4=zr_j^2$. The product of their four scaling factors is $d^4/(4(dz)^2)$. Thus, writing $\mathscr T_+$ for the four at $z_+$ and $\mathscr T_-$ for the four at $z_-$, with $\sigma_M=+1,-1$ respectively, the homogeneous identity is

$$

                         g(U)=f_0\prod_{\mathscr T_+\cup\mathscr T_-} W_M(U)^{\sigma_M}.
                                                                    \tag{1}

$$

The roots are pairs over the same $L/F$, since $t^2+4=4zr_j^2$. They have no rational reductions on the ray by the actual halves calculation in R57.147. The target matrices are fixed $F$-linear matrices after splitting the quaternion algebra; their bilinear norm does not assert that they lie in the rational old endomorphism order.

## From one original pair to both whole products

Use the $q+1$ normalized norm-$q$ representatives $\beta=A+x i+y j+z k$, where $A\equiv1\bmod4,\ x,y,z$ are even. Their kernels in the physical splitting run once over the raw projective line. The same is true of their images: $\beta^\dagger=A-xi-yj-zk$ belongs to the normalized list and $\ker M(\beta^\dagger)=\operatorname{im}M(\beta)$. Its old colour is the colour of $\beta$, since the three even coefficients have the same residues modulo four after negation. This involution pairs distinct lines; a rank-one matrix with identical kernel and image would have trace zero, but $2A\ne0\bmod q$.

Use $B_\beta=M(\beta)$ and the two globally defined projective points $t_\beta^\pm=B_\beta u_\pm$, interpreted in raw $U$-coordinates. Both reduce to the single line $\operatorname{im}B_\beta$, since neither starting line is a rational kernel at $q$. Write $h_\beta=h(\operatorname{im}B_\beta)$ and
$\epsilon_\beta=\chi_q(U(U^2-1))$ there, with value zero at $0,1,-1,\infty$. The two characteristic-zero quantities

$$

       A_\beta=\prod_{\pm}R_{h_\beta}(t_\beta^\pm),\qquad
       D_\beta=\prod_{\pm}g(t_\beta^\pm)

$$

are the actual $L/F$ norms of the evaluations at one of the two fixed starting flags. All factors are regular and nonzero at the chosen residue place and hence at the generic points used to define them. In particular even the inverse evaluations with $\epsilon_\beta=-1$ are ordinary units. The labelled product of $A_\beta$ reduces to $\mathcal B_q^2$. The complete labelled product of $D_\beta^{\epsilon_\beta}$ reduces to

$$

                         f_0^4 (R_+/R_-)^{16}=f_0^4Y^{-8},

$$

where $R_\pm=P_\pm(z_+^2)/P_\pm(z_-^2)$ in R57.147. On each free orbit there are eight raw lines, and each value occurs twice from $u_+,u_-$. At $B=0$ the two lines contribute with positive sign, and $g=f_0$; the four branch lines at $B=\infty$ have Lang sign zero. Hence

$$

 \left(\frac{\mathcal B_q}{C_q^{12}}\right)^{2N}
   =f_0^{-24b}\ \operatorname{red}_{\mathfrak q}
                   \prod_\beta A_\beta^N D_\beta^{6b\epsilon_\beta}.  \tag{2}

$$

In particular this is a single starting degree-two divisor for both terms, over a fixed field.

## The ternary points, the true two local signs, and the formula without a square

The split matrix is

$$

 M(\beta)=\begin{pmatrix}A+xI&y-zI\\-y-zI&A-xI\end{pmatrix}

$$

with $i$ in place of $I$ over $K$. With standard Hamilton multiplication $ij=k$ this matrix convention reverses products. Define the ternary integer vector $n_\beta$ by
$M(n_\beta)=B_\beta M(m_0)\operatorname{adj}(B_\beta)$; in the Hamilton algebra this is $\beta^\dagger m_0\beta$. If $v=(x,y,z)$, direct multiplication gives

$$

 n_\beta=(2A^2-q)m_0+2(v\cdot m_0)v-2A(v\times m_0),\qquad
 n_\beta\cdot n_\beta=dq^2 .

$$

The minus sign in the last term matters for the Lang label on the image. Modulo $q$ the matrix is nonzero, for $m_0$ preserves no rational line and $\operatorname{im}\operatorname{adj}(B_\beta)=\ker B_\beta$. It is nilpotent and has image $\operatorname{im}B_\beta$. Thus these $q+1$ ternary points are all distinct.

Both predicates can be read directly from this same point. For $w=v/2\bmod2$, its three bits have odd total by the norm equation modulo eight. Since the coordinates of $m_0$ are all odd,

$$

                  n_\beta-qm_0\equiv4(w\times(1,1,1))\pmod8 .

$$

This follows from the expansion above or the commutator with $m_0$. The cross map has kernel generated by $(1,1,1)$ over $\mathbf F_2$, so it is injective on the four odd-total vectors. The one-bit vectors label the corresponding axes, and $(1,1,1)$ labels zero. In particular the original $k$-predicate is $n_\beta-qm_0\equiv4(1,1,0)\bmod8$.

Over $k$, $M(n_\beta)$ is a scalar times $p_U p_U^t J$, where $J$ is the determinant alternating form, for its kernel and image are the same line. Thus $\operatorname{tr}(M(m)M(n_\beta))=-2m\cdot n_\beta$ is a common scalar multiple of $W_m(U)$, uniformly in $m$. Taking $m=i,j$ gives the full Lang sign

$$

                 \epsilon_\beta=-\chi_q(n_{\beta,i}n_{\beta,j});

$$

the sign is $\chi_q(2)=-1$ from the actual $W_i,W_j$. The formula gives zero at all four branch lines. Moreover $\sum_\beta\epsilon_\beta=-2a$, by counting the points on $E_1$, whose order is $q+1-2a$ here.

On writing $\mathscr T=\mathscr T_+\cup\mathscr T_-$, the original unsquared formula now follows by the same rank-one identity, without extracting a root in $k$:

$$

 \left(\frac{\mathcal B_q}{C_q^{12}}\right)^N
  = f_0^{-12b(1+a)}\ \operatorname{red}_{\mathfrak q}
    \prod_{\beta}
      \left\{\prod_{m\in\mathscr M}(m\!\cdot n_\beta)^{N e_{h_\beta,m}}\right\}
      \left\{\prod_{M\in\mathscr T}(M\!\cdot n_\beta)^{6b\,\epsilon_\beta\sigma_M}\right\}.
                                                                    \tag{3}

$$

Indeed all common line scalars cancel within each fixed-degree quotient. The single-sheet raw target product is $f_0^2Y^{-4}$; (1) contributes one further $f_0^{\sum\epsilon_\beta}$ in this product. With $C_q^N=Y^{2b}$ this gives precisely the fixed power shown. This formula includes every opposite-sign term with its sign on its own line; it does not replace the two Lang signs on an adjoint pair by their product.


## The good-prime intersections of the complete horizontal factors

These are equalities in the fixed number fields before reducing (2) or (3). Work at a place $\mathfrak l$ of $F$ away from $q$ and a fixed finite set. Exclude primes above $2d$, bad primes of the fixed matrices, integral frames and markings; the denominators of the fixed $M$'s and $f_0$ impose only fixed exclusions. Pass to the unramified splitting place in $L$ if necessary, without change of normalized valuation. All eigenvalues $\pm s,\pm qs$ have unit differences. The eigenline pairs therefore have integral bases with unit determinants over the local ring. The two eigenlines of $n=n_\beta$ are precisely $t_\beta^\pm$ and correspond to eigenvalues $\pm qs$.

For each old or target matrix $m$ of bilinear norm $d$ write

$$

      K_m(n)=(dq-m\cdot n)(dq+m\cdot n)
                 =\operatorname{Nrd}([m,n])/4.

$$

The commutator is computed in the standard split or Hamilton model; reversing matrix order does not change its determinant. In the basis of the two eigenlines of $n$, taking determinants with $m$ on each eigenvector gives a product proportional to $K_m(n)$, with the proportionality independent of $m$. To check this put $n=\operatorname{diag}(qs,-qs)$ and $m=\left(\begin{smallmatrix}x&y\\z&-x\end{smallmatrix}\right)$. The two readings multiply to $-yz=d+x^2$, with $x=-(m\cdot n)/(qs)$. Homogeneous changes of line generator and basis likewise give common factors. Consequently

$$

 A_\beta=\prod_{m\in\mathscr M}K_m(n_\beta)^{e_{h_\beta,m}},\qquad
 D_\beta=f_0^2\prod_{M\in\mathscr T}K_M(n_\beta)^{\sigma_M}.         \tag{4}

$$

There are no zero factors, since a shared eigenline would contradict the already nonzero residue readings. For each old $m$, the two factors $dq\pm m\cdot n$ are positive rational integers at most $2dq$, by the real Euclidean norm and the same nonvanishing. For target $M\in F^3$ there is instead a bound $C_M q$ at each fixed archimedean embedding, after fixed denominators; positivity is not asserted for these matrices.

For an integral point $v$ of the projective line and a marked line $w$, write the coincidence depth as the sum over $j\ge1$ of the predicates $v=w\bmod\mathfrak l^j$. Let $w_m^+,w_m^-$ correspond to the two eigenvalues $+s,-s$. Then the valuations of $dq-m\cdot n$ and $dq+m\cdot n$ are the sums of the two same-orientation and two reversed-orientation coincidence depths, respectively, between $B_\beta u_\pm$ and $w_m^\pm$. Indeed express an integral eigenbasis of $m$ as the columns of $\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)$ in the integral eigenbasis of $n$. Its determinant is a unit; $x-s=2sBC/\det$ and $x+s=2sAD/\det$. These two values have the same valuations as $dq-m\cdot n$ and $dq+m\cdot n$. The entries of each column form a primitive pair, proving the depth rule, including both simultaneous coincidences if they occur. At an inert place Frobenius interchanges the two endpoints. These computations count both geometric endpoints with their actual valuation, in agreement with (4) and its norm convention.

The linear factors of (3) admit an equally direct rule with a common pair even at the receiving end:

$$

 v_{\mathfrak l}(m\cdot n_\beta)
  =\sum_{j\ge1}{\bf1}\{\,M(m) B_\beta u_+
                           =B_\beta u_- \bmod\mathfrak l^j\,\}.       \tag{5}

$$

The diagonal entry $x$ above is a unit multiple of $m\cdot n$, and $m$ is invertible. Thus divisibility of $x$ by $\mathfrak l^j$ is exactly the stated exchange; the reverse exchange is equivalent by the other diagonal entry $-x$ and counts no additional copy. The valuation of the entire representative in (3) is obtained by summing (5) with precisely $Ne_{h_\beta,m}$ and $6b\epsilon_\beta\sigma_M$. All tests have the same moving pair $B_\beta u_+,B_\beta u_-$, the same modulus, and a fixed linear operator $m$ or $M$. This gives an explicit joint valuation for every good $\mathfrak l\nmid q$, even though the depth and the places which occur may depend on $q$.

For comparison there is a smaller rational-integer lift of the isolated old product. Pair $\beta,\beta^\dagger$; for $R=M(m)$ the rank-one formula at $q$ gives

$$

 \det[R,B_\beta]=-c_\beta^2 W_m(\ker B_\beta)W_m(\operatorname{im}B_\beta),
 \qquad
 \operatorname{Nrd}([m,\beta])=4\{\,d q-d A^2-(m\cdot v)^2\,\}.

$$

Here the first scalar depends only on the two chosen line generators and $\beta$, not on $m$. It follows that

$$

 \mathcal B_q=\operatorname{red}_{\mathfrak q}
       \prod_{\{\beta,\beta^\dagger\}}\prod_{m\in\mathscr M}
                    \bigl((m\cdot v)^2+d A^2\bigr)^{e_{h_\beta,m}} .

$$

The factors are nonzero norms from $\mathbf Q(\sqrt{-d})$ between one and $dq$. The factors $4$ and the homogeneous scalar cancel since the old exponents sum to zero. On such an adjoint pair away from the branch lines the product of its two Lang signs is
$\chi_q((y^2+z^2)(x^2+z^2))$, by the same commutators with $i$ and $j$. This sign test does not authorize omitting the oppositely signed pairs in (2) or (3).

## Descent of the complete lift to the Gaussian field

The target radicals can be eliminated before reduction. For an integer ternary point $n=(n_i,n_j,n_k)$ put

$$

 G_z(n)=(n_i^2+n_j^2)^2-4z^2n_i^2n_j^2.

$$

Multiplying the four actual target linear forms gives

$$

 \prod_{M\in\mathscr T_z}(M\cdot n)=\frac{d^2}{4z^2}G_z(n).

$$

To verify the coefficient, pair the signs for each $r_j$, use $r_1r_2=2$ and $r_1^2+r_2^2=4z$, and expand:

$$

 (n_j^2-r_1^4n_i^2/4)(n_j^2-r_2^4n_i^2/4)
   =(n_i^2+n_j^2)^2-4z^2n_i^2n_j^2.

$$

The product of the four scaling factors is $d^2/(4z^2)$, as above. Thus define the actual characteristic-zero products

$$

 H_q=\prod_\beta\prod_{m\in\mathscr M}(m\cdot n_\beta)^{e_{h_\beta,m}}
       \in\mathbb Q^\times,\qquad
 V_q=\prod_\beta
       \left(\frac{G_{z_+}(n_\beta)}{G_{z_-}(n_\beta)}\right)^{\epsilon_\beta}
       \in K^\times .

$$

Since $z_-=\overline{z_+}$ and $n_\beta$ is integral, $V_q\overline{V_q}=1$. The same is true of $f_0$. Substituting into (3) and using $\sum\epsilon_\beta=-2a$ yields the radical-free formula

$$

 \left(\frac{\mathcal B_q}{C_q^{12}}\right)^N
       =f_0^{-12b}\operatorname{red}_{\mathfrak q}
                    (H_q^N V_q^{6b}).                               \tag{6}

$$

This is a statement about the same full products, not a replacement of the target by a different norm.

It also clarifies what a stronger global cancellation would require. At a prime inert in $K/\mathbb Q$, a norm-one Gaussian element has valuation zero. At split conjugate primes the two valuations of $V_q$ are opposite, whereas those of $H_q$ are equal. Therefore, outside any fixed conjugation-stable set, vanishing of both valuations of $H_q^N V_q^{6b}$ forces separately the valuations of $H_q$ and of $V_q$ to vanish: add and subtract the equations, using $N\ne0$ and $b\ne0$. The inert case gives the same statement immediately. This necessary condition concerns this particular characteristic-zero lift. The one-sided residue identity at $\mathfrak q$, and the sufficient criterion of R57.146, do not require that stronger global-unit condition. No cancellation or fixed-phase assertion is inferred from (6).

The accompanying finite calculation enumerates the normalized representatives, verifies the ternary norm, multiplicity, old bits and Lang image sign on every individual row, and evaluates the actual four-column block of R57.126 to the twelfth power. It checks (3) against the known original Miller values at $q=157,2293,2437,3037$. Identifying the complete good-prime valuations with exchanges of one pair is not a cancellation theorem for their signed sum. In particular the variable-depth projective-line reductions are not the Frobenius of one fixed abelian variety in the sense of R57.146. The indicated mixed-discrepancy nonvanishing question remains open.


## Source and verification receipts

The complete source normalization is R57.126 and the raw coordinate is R57.134. Both complete Lang products, the short contributions, and the oriented original Miller identity are [R57.147](R57-one-hundred-forty-seventh-supplement-both-complete-doubled-lang-grids-and-the-whole-signed-residue.md), commit 3b0919e838fa1a1687696a80893d9052f2b7b85d. The precise fixed-phase requirement is [R57.146](R57-one-hundred-forty-sixth-supplement-fixed-multiplicative-phases-and-fixed-abelian-frobenius-data.md). The root read the entire proof, checked the commutator factor four and both orientation rules, and ran [the exact finite script](../scripts/r149-common-cm-flags-and-ternary-hecke-orbit.mjs) at 2026-12-09 01:57:35 UTC. All 158, 2294, 2438 and 3038 normalized rows passed the actual old and Lang predicates; the four complete discrepancy checks passed. These checks verify the identities at the stated primes and are not an infinite-prime proof.
