# R1479 — 真实一阶角矩非零与无界五进对数频率

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-nonzero-first-angular-moment-in-the-split-ordinary-table-and-its-derivatives-along-the-quinary-apartment.md)。以下保留全部证明正文。

# A nonzero first angular moment in the split ordinary table and its derivatives along the quinary apartment

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $E_d:y^2=x^3+d$. Use the definite algebra $B=K+jK$, $j^2=-1$, $ja=\bar a j$, ramified at three and infinity. Keep the original split study primes with principal generators one modulo $720\cdot13$, the two embeddings of $K$ at $p$, the toric slope $t=$ first coordinate over second, the ordinary unit root $\alpha$ and the stabilized, bounded vertex distribution of [the fourteen marked masses](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md). In particular we use the signed ordinary projector coming from $\alpha$ and the *same* parent correction at every vertex. We write
$$
 I_v(\Psi)=\int_{\mathbf P^1(\mathbf Q_p)}\Psi(t)\,d\mu_v(t),
 \qquad U={\bf1}_{\mathbf Z_p^\times},\qquad L=U\log_p t .
$$
Here and below setting $U\Psi$ equal to zero outside the units does not require defining $\Psi$ at a pole there. The group action on the vector is $R(g)f(x)=f(xg)$. When a rational quaternion $h$ fixes the study root, rational left invariance sends a change $R(h^{(p)})$ of all other finite markings to the test $\Psi(h_p t)$, including the change at each parent.

## The common cubic triple and the relevant angular character

Set $f=E_{1296}$, and write $\varphi_d$ for the CM Hecke character of type $(1,0)$ for $E_d$, in the fixed CM embedding. On unramified ideals $\varphi_d\varphi_d^c=N$; write $\tau_d=\varphi_d/N^{1/2}$ for unitary normalization. The ratio $1296/750=(6/5)^3$ gives $\pi_f=\pi_{750}\otimes(\chi_{30}\circ\det)$ globally. Equivalently $E_f$ is three-isogenous to $E_{-48}$ since $1296=-27(-48)$, and $\chi_{30}/\chi_{-10}=\varepsilon_K$ is the CM self-twist. Thus the twelve-dimensional division representation $\rho'$ and its global root functional are exactly those fixed in the cited norm-thirteen construction. They have good spherical markings at two and five. This choice uses a fixed determinant twist and does not identify the individual old vectors of the two representations. The study root and its two eigenvalues are unchanged on the indicated ray.

The three ordered pairs $(22500,25),(2500,225),(202500,2025)$ are the three ternary rows of the original positive dyadic $\pi_{750}$ toric packet. For each pair $(g,h)$, subscripts denoting sextic coefficients, one has $1296gh=30^6$. All three coefficients are squares, so all three finite sextic twists of $\varphi_1$ have order dividing three. Consequently
$$
 \tau_g\tau_h=\tau_f^2,\qquad
 \tau_f\tau_g\tau_h=\tau_1^3,\qquad
 \tau_f/(\tau_g\tau_h)=\tau_f^{-1}.                               \tag{1}
$$
At infinity the four terms of the degree-eight tensor, up to conjugation and central norm shift, have weights $3,1,1,-1$. Equation (1) identifies the high term and the term of opposite angular direction individually for all three pairs. This algebraic identity alone gives no relation among the three first derivatives on the other angular variable. We will realize its common factor on the genuine quaternionic representation without using a triple-product reciprocity law.

The character for (1) is the algebraic anticyclotomic character
$$
          \xi=\varphi_f/\varphi_f^c=\tau_f^2,\qquad
          \varphi_f\xi=\varphi_f^3/N,\quad
          \varphi_f/\xi=\varphi_f^c .                              \tag{2}
$$
The $\xi$-moment and its inverse are on nontrivial tame study components. In particular neither is the derivative of the trivial-component Mellin function at its center.

## A nonzero global point and the high factor

For the rank-one claim start with the model $Y^2+Y=X^3+20$ of $E_{1296}$, with conductor $243$ and global sign $-1$ as in [the fixed curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). Its ordinary Dirichlet coefficients are denoted $a_n$. The prime three has trivial local Euler series. At a prime inert in $K$ good reduction gives zero coefficients at every odd exponent. It follows that $n>1$ with $a_n\ne0$ must satisfy $n\equiv1\bmod3$. The reduction of the given integral model modulo two has three points, so $a_2=0,\ a_4=-2$.

Let $b=2\pi/\sqrt{243}\in(2/5,1/2)$ and let $E_1(x)=\int_x^\infty e^{-t}\,dt/t$ here denote the exponential integral. Splitting the weight-two Mellin integral at the Fricke point and differentiating the sign-minus functional equation gives
$$
                  L'(E_{1296},1)/2=\sum_{n\ge1} a_n E_1(bn)/n .
$$
Indeed the positive-half integral of $e^{-bny}\log y\,dy$ for $y\ge1$ is $E_1(bn)/(bn)$ by integration by parts. The term $n=1$ exceeds $\log(2)/e>2/9$. The term at four has absolute value at most $(1/2)e^{-8/5}/(8/5)<5/64$. Deligne's bound gives $|a_n|\le d(n)\sqrt n\le2n$. Thus all remaining terms have total absolute value at most
$$
             \frac{2 e^{-7b}}{7b(1-e^{-3b})}<1/14 .
$$
For the strict inequalities one may use $e^{6/5}>3$, $e^{7/5}>4$ and $e<3$. This proves that the complex zero is simple. The point $P_0=(-8,28)$ is non-torsion since $x(2P_0)=1360/49$ is not integral and the integral short model satisfies Nagell–Lutz. It is the image of $(4,4)$ on $E_{-48}$ under the rational three-isogeny. The certified algebraic rank is one.

The Hecke form of $\varphi_f^3=\varphi_1^3$ is the normalized weight-four CM form $\eta(3z)^8$. For example the cube removes the residual cubic at two, and at three it leaves the nontrivial residual quadratic on $\mathcal O_K^\times\bmod\delta$, so the theta series has level nine, trivial central character and weight four. The dimension formula gives $\dim S_4(\Gamma_0(9))=1$; the eta-product has this level and character by the eta-quotient criterion and starts with $q$. Its central $L$-value is positive by the Mellin integral of $\eta(3iy)^8>0$.

## The complete old line and the primitive two-prime comparison

For the weight-two ordinary transfer of $\pi_f$ take the good spherical vectors at all finite places other than three and the indicated $p$-stabilization. At three use the unprimed inducing vector $e_0$ and the primed vector $e'_0=R(j)e_0$ of the twelve-dimensional representation of $\pi_{-48}$ in the norm-thirteen calculation. In this model $X=1-\delta$ is projectively $\omega$, $a=1+3\delta$ is the deep real torus generator, and $\delta$ supplies the remaining uniformizer sign. On $e_0$, the first two operators have eigenvalue $\omega^{-1}$, and the last has eigenvalue $-1$. On $e'_0$ the two cubic eigenvalues are inverted and the last sign stays $-1$. These values also follow from the induced model with $J=K_3^\times(1+3\mathcal O_{B,3})$, whose projective residue-unit quotient for $K_3^\times$ is generated by $X,a$ on the relevant depth. See [the corrected norm-sixteen old table](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md). On these two units $\tau_{f,3}$ has values $\omega^{-1},\omega^{-1}$ since the change from $750$ is now unramified at three on $K_3$ units. Moreover $\xi_3(\delta)=\tau_{f,3}(-3)=\varepsilon_{K,3}(-3)=-1$. Hence $e_0$ has the genuine inverse character of $\xi_3$ and $e'_0$ its direct character. At two and five the corresponding characters are trivial on torus units and the good spherical test is distinguished. At infinity the *finite-order* characters we first use have trivial angular component.

Both rational quaternions $\omega,\delta$ fix the study root. They have projective study multipliers $t\mapsto\omega^2t$ and $t\mapsto-t$, respectively. Their other new good components fix the spherical vectors. Therefore
$$
 I_{e_0}(Ut^k)=0\quad\text{unless }k\equiv1\bmod6,\qquad
 I_{e'_0}(Ut^k)=0\quad\text{unless }k\equiv-1\bmod6 .                \tag{3}
$$
The same invariance at $k=0$ kills $I_{e_0}(L)$ and $I_{e'_0}(L)$, since the logarithms of these residual roots of unity vanish. In the ternary marked root table both vectors have value zero at the root itself. The two admissible moments in (3) use the power on the full unit group, including its Teichmüller factor.

Here are the finite-order normalizations used to reach (2). Take tame study character $\omega_p(t)$, with the fixed cubic and uniformizer factors at three above, and then all its wild $p$-power twists. Class number one gives their global anticyclotomic characters from the marked finite units. Equivalently one takes the finite-order points of the fixed branch through the $p$-adic avatar of $\xi$. The principal $\omega$ compatibility uses $\omega^2$ at the study prime; the principal $\delta$ uses $-1$ at the study prime. The latter is essential on this branch. For the opposite line take the inverse characters and the reciprocal orientation. At a primitive character of conductor $p^n$, with $n\ge2$, the parent term at distance $n-1$ vanishes after summing over its children. The remaining value is $\alpha^{-n}$ times the sum of $\chi(c)$ times the individual values at the primitive neighbors, $c\in(\mathbf Z/p^n)^\times$. This argument works on both tame components. For the split local torus the unramified Whittaker function and the primitive character leave a single Gauss annulus. Its Hermitian factor is $p^n/\varphi(p^n)^2$ with probability Haar on the units. The two raw counting periods restore $\varphi(p^n)^2$, and stabilization contributes $\alpha^{-2n}$. Equivalently the two inverse Gauss sums have product $\chi(-1)p^n$. The remaining sign $\chi(-1)=-1$ is constant on the stated branch. The calculation with identical Haar and marked units appears in [the ordinary Hamilton comparison](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md).

Cai–Shu–Tian's toric period formula gives the two primitive factors for $\varphi_f\chi$ and $\varphi_f\chi^{-1}$, in the single CM embedding. At three the full distinguished lines were chosen above, so the normalized old factor is nonzero. The old unramified components at nonsplit primes see the rational uniformizer, or the fixed ternary sign. They are unchanged by the wild character. At all other good places the unramified test is the normalized spherical one. Katz's primitive formula for the two same-curve twists has the same product $p^n\alpha^{-2n}$: the unit parts of the two local characters are inverse, their unramified CM parts have the same unit root, and the two additive characters are taken in the same rational coordinate. Fixed Euler deletions away from $p$ can equivalently be made in both comparisons. Each resulting factor at the arithmetic specialization is nonzero by the archimedean absolute value of a Frobenius value. [Cai–Shu–Tian, Theorem 1.9](https://arxiv.org/pdf/1408.1733) · [Katz formula for primitive twisting of the two factors](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md)

On this branch the product of the two oriented bounded Mellin functions consequently agrees with a nonzero scalar times the product of the two Katz functions. Use origin $t=1$ for both periods with the same induced additive character in the two Katz sums. The factor from scaling a common argument of the two inverse Gauss sums cancels. Equally one may retain the marked normalizer $j$, which gives $-1/t$ and contributes the same fixed sign. Haar and fixed Betti factors are nonzero. The equality for deep finite-order points determines the bounded measures: if a bounded difference vanishes at all conductors above a fixed level, all descendants inside each cylinder at that level have equal values, its value divided by their number. Boundedness forces each such cylinder to have zero mass. This proves the identity at every analytic character in each selected component. A possible residual change of marked angular origin multiplies this identity by a group-like element. We retain this unit throughout; its evaluation at the full power character is nonzero.

At the analytic full power $t$ in the component specified above, equation (2) identifies the two factors with $\mathcal L_p(\varphi_f^3/N)$ and $\mathcal L_p(\varphi_f^c)$. For the former Katz interpolation at type $(2,-1)$ gives a nonzero algebraic multiple of $\Omega_p^3$ by the positive value of the weight-four form just established. The primitive $p$-Euler factors are nonzero: a complex Frobenius value for this self-dual type has absolute value $\sqrt p$, different from $1$ and $p$. For the latter, Rubin's theorem gives a nonzero algebraic multiple of $\Omega_p^{-1}\log_{\omega_f}(P_0)^2$. The Néron differential and the CM period are common to both factors. This logarithm is nonzero since the kernel on $E_f(\mathbf Q_p)$ is torsion. [Bertolini–Darmon–Prasanna, Theorem 1 and Theorem 3.1](https://doi.org/10.2140/pjm.2012.260.261)

The normalized normalizer $j$ interchanges the two physical vectors and acts on the full slope by $-1/t$. Hence the two factors on the physical side above are negatives of one another at these opposite power characters. Since both Katz specializations are nonzero and each auxiliary marking factor is a unit at this character, the result is
$$
               I_{e_0}(Ut)=-I_{e'_0}(Ut^{-1})\ne0.                 \tag{4}
$$
This conclusion needs no algebraicity claim for the value of a residual group-like term at the arithmetic character. The comparison at a single finite character alone would not establish that claim. The independent elliptic input to (4) is the nonzero $\log_{\omega_f}(P_0)$ in the actual opposite Katz specialization; the argument proves nonvanishing of the physical moment.

## The logarithm on a rational one-parameter subgroup

Write $M_i=I_{e_0}(Ut^i)$ for $i\in\mathbf Z$ and take $s\in p\mathbf Z_p$. The Möbius transformation $q_s=1+s j$ has
$$
                q_st=\frac{t-s}{1+st}.
$$
Its reduction is the identity, so it preserves the entire unit locus and its complement. The integrand there has a uniformly convergent series, and the distribution is bounded. Thus
$$
 \begin{split}
 J(s):=I_{e_0}(L\circ q_s)
  &=I_{e_0}(L)+\sum_{i\ge1}\frac{s^i}{i}
                 \{(-1)^i M_i-M_{-i}\},\\
 J(0)&=0,\qquad J'(0)=-M_1\ne0 .                                   \tag{5}
 \end{split}
$$
Indeed $-M_{-1}=0$ by (3). Every coefficient of degrees two, three and four vanishes by the same condition; at degree five the negative moment can contribute. In particular $J(s)$ is nonzero for all sufficiently small nonzero $s$. For rational $s$, each occurrence denotes the entire moved old tensor with its rationally coupled changes, including any new places where $1+s^2$ has a prime factor. Formula (5) concerns the actual detection of a first power moment by a moving projective logarithm.

There is also a deformation involving just one fixed auxiliary place. Put $q=1+2j$, of reduced norm five, and let $q^{(p)}$ denote its tuple away from the study prime. At two the maximal order of the model with spherical vector contains $q$ and its inverse. The norm is a unit there; the same argument works away from three and five. At three $q$ acts on the finite-dimensional old model through a finite projective group: the division group modulo center is compact and the fixed representation is smooth with trivial central character. Choose a positive integer $L_0$, independent of $p$, making $R(q_3)^{L_0}$ the identity on this representation. At $p$ the element is integral with unit determinant and fixes the root. At five we retain the full action on the old spherical vector $v_5$.

The indicated primes satisfy $p\equiv1\bmod4$. Choose $i\in\mathbf Z_p^\times$ with $i^2=-1$ and define
$$
 z=\frac{1+2i}{1-2i},\qquad k_m=2L_0(p-1)p^m,\qquad
 s_m=\frac{z^{k_m}-1}{i(z^{k_m}+1)} .
$$
The two Gaussian integers $1+2i,1-2i$ represent different primes over five, so $z$ is not a root of unity. It is a unit at this $p$, and $\log_p z\ne0$. The projective group identity $q^{k_m}\sim 1+s_mj$ follows by taking the quotient of its eigenvalues at the two embeddings. The exponents kill the Teichmüller factor and tend to zero in $\mathbf Z_p$. Consequently $s_m/k_m\longrightarrow\log_p(z)/(2i)$ and $s_m\in p\mathbf Z_p$ for sufficiently large $m$. Rationality of $q^{k_m}$ also gives $s_m\in\mathbf Q$, without adjoining $i$ to the old spaces. Rational left invariance now gives the limit with the original stabilized measure
$$
 \lim_{m\to\infty}
 \frac{I_{\,e_0\otimes R(q_5^{k_m})v_5}(L)}{k_m}
       =-\frac{\log_p z}{2i} M_1\ne0 .                               \tag{6}
$$
The notation around $e_0$ in (6) suppresses its other unchanged factors in the full automorphic vector. In particular each unnormalized evaluation on the left is nonzero for sufficiently large $m$ and tends to zero. The local move at five is essential; every other good component and the actual ternary inducing vector have returned to their starting positions.

## Infinitely many quinary toric components in the physical logarithm

Let $T_5=K_5^\times/\mathbf Q_5^\times$, which is compact since five is inert. Hold the places other than five fixed as in (6) and define the linear functional
$$
     \Lambda(v)=I_{e_0\otimes v}(L)\quad (v\in\pi_{f,5}).
$$
Its restriction uses the algebraic smooth representation tensored with the complete study coefficient field. All finite sums below can be formed over a finite extension containing the necessary character values. The unramified representation $\pi_{f,5}$ is a principal series. Indeed the good Satake roots are $\alpha_5,-\alpha_5$, with $\alpha_5^2=-5$, and their ratio $-1$ does not give a reducibility point of normalized induction. On restriction to $T_5$ it is the regular smooth representation of that compact torus. To see this embed $K_5^\times$ by multiplication on the two-dimensional $\mathbf Q_5$-space $K_5$; it acts transitively on the lines, and the stabilizer of a line is the rational center. The inducing character at that center is trivial. This gives the compact picture on $T_5$ including its smooth finite-character decomposition.

If only finitely many toric components contributed to $\Lambda$, the functional would be a smooth contragredient vector. In detail, any one of the corresponding linear forms is integration against a locally constant character on $T_5$ with normalized Haar measure. The smooth contragredient is the opposite principal series and its compact-picture pairing is integration over the maximal compact quotient. Restricted to $T_5$, that normalized measure is precisely Haar since $T_5$ acts transitively on the compact line space and preserves the spherical probability. Each such linear form is therefore smooth for the whole $\mathrm{PGL}_2(\mathbf Q_5)$. The same holds for their finite sum. In that case some principal congruence group of level $5^a$ would fix $\Lambda$.

Over $\mathbf Q_5$ the Gaussian algebra $\mathbf Q_5[j]$ splits. The two eigenlines of $j$ split integrally in the good lattice at five, since their eigenvalues differ by a unit and $j$ acts integrally. Exactly one eigenvalue of $1+2j$ has valuation one. Hence the forward vertices $q^kv_5$ lie at successive distances $k$ along one geodesic, starting at the original maximal compact vertex. Write $b_k=\Lambda(R(q_5^k)v_5)$. For $k>a$, the level-$5^a$ stabilizer of the root acts transitively on the five forward neighbours of the vertex at depth $k$ while fixing its parent and the vertex itself. More precisely this is its subgroup fixing the path through depth $k$: in an integral diagonalization the elementary unipotents with off-diagonal entry $5^k u$, $u\in\mathbf Z_5$, permute the five lifts of the marked projective line. Therefore all five forward values equal $b_{k+1}$. The eigenvalue of the unnormalized Hecke sum at the current vertex is $a_5=0$, and
$$
                         b_{k-1}+5b_{k+1}=0\qquad(k>a).              \tag{7}
$$
In particular for all sufficiently large even $k$ there is a fixed constant $C$ with $b_k=C(-1/5)^{k/2}$. These factors have $p$-adic absolute value one, whereas $b_{k_m}\to0$ by (6). Thus $C=0$, contradicting the nonzero values along the same even subsequence. It follows that $\Lambda$ is not smooth and that infinitely many distinct quinary torus-character spaces have nonzero $\Lambda$. Their conductors are unbounded. This conclusion is about one fixed ordinary study prime and one fixed automorphic representation at a time and only uses the complete angular series in (5).

There is a nearby native marking that is useful when comparing this conclusion to rank-two constraints. In the same twelve-dimensional model take $v_-=(e_1-e_{-1})/\sqrt2$. The two summands have $X=1$, while the real torus generator $a$ has eigenvalue $\omega^{-1}$, and the full $\delta$ sign on the difference is positive. With the spherical two and five factors the resulting toric pair is $E_{144},E_{16}$ up to reversal; these are the opposite cubic twists of $E_{1296}$ and have strictly nonzero central values in the fixed curve certificate. The operator $1+j\delta$ of norm four cycles the unprimed basis. In the orientation $e_b\mapsto e_{b+1}$ the sign of that cycle can be fixed by a common scalar; in either convention one of it and its inverse gives
$$
                  (1-X)R(1+j\delta)v_-
                   =-(1-\omega^{-1})e_0/\sqrt2
$$
in the ternary representation with the stated orientation. The separate dyadic spherical average of that move is $-v_2/2$, since its length is two, the tree at two has six vertices on this sphere, and the cyclic Hecke eigenvalue there is $a_4-1=-3$. The coupled rational action must preserve its complete dyadic-ternary correlations. Neither of these two local identities identifies the first logarithm of the native row with (6).

The unbounded quinary conductors produced by (6) occur by restricting a fixed principal series. A comparison with a different automorphic induction that holds $E_{225}$ fixed in one toric factor would require a new two-variable intertwining identity. The logarithm in (6), the ordinary first power moment and the augmentation derivative of the original $E_{225}$ row are distinct evaluations.
