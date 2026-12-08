# The complete four colours on the ray with 3 nonsquare

Let $d=219$, $K=\mathbb Q(i)$, $k=\mathbb Q(\sqrt{-219})$ and $k'=\mathbb Q(\sqrt{-3})$. Take an auxiliary prime $q\equiv1\bmod4$ with $(3/q)=-1$ and $(73/q)=1$. Both marked tori are nonsplit at $q$, and $q=9\bmod16$ may be imposed. Use the primary Gaussian orientation and all forty-eight Hamilton marks of c9 R3. The definition of their product $\mathcal B_q$ uses the actual left kernels of the $q+1$ normalized generators and their dyadic arguments. Its finite construction and R57.82's rank-one identity use precisely $q=1\bmod4$ and the nonsplitting of the original $J^2=-219$; they do not require a split second torus. The original split-reference comparison in c9 R3 does use the other ray. We supply its replacement here.

Write $H_3(v)=\sum_{a\mid v}(-3/a)$, with the Kronecker symbol. For $0<b<3\sqrt{73}\,q$ odd and $q\nmid b$, put $L_b=657q^2-b^2$. Take the unique sign for which $t=\pm b/q\bmod32$ is $1\bmod4$ and set
$$
 \begin{array}{c|rrrrrrrr}
 t&1&5&9&13&17&21&25&29\\ \hline
 e(t)&0&-1&3&1&0&-1&-1&1 .
 \end{array}
$$
The integral weights and full rational product are
$$
 u_b=e(t)(1+\mathbf1_{3\mid b})H_3(L_b/2),\qquad
 W_q=\prod_b b^{6u_b}.
$$
Then
$$
 \sum_b u_b=0,\qquad \mathcal B_q^{96}=\overline W_q^{\,96}
                  \quad\text{in }\mathbb F_q^\times.                 \tag{1}
$$
Thus $j_q(\mathcal B_q)=6\sum_b u_b j_q(b)$ on every $m=p^a\mid q-1$ with $p>3$. For $q=41,89,1049$ the divisor sums give in order $\overline W_q=37,8,167$, each of which also equals the full elementary Hamilton product at the corresponding prime. The theory only needs the fixed-power equality (1).

## The two actual dyadic vectors

Take $J=13i+7j+k_H$ and $J'=i+j+k_H$ in the Hurwitz order $O$, with $ij=k_H$. Use the eight arguments $V=O_2/(\mathbb Z_2+2O_2)$, the trace-zero fibre $V_0=(0,i,j,k_H)$, and the pairing $\langle v,w\rangle=\sum_{t\in V}v(t)w(t)/4$. The toric vectors $w,w'$ are the primitive ones with value three at the fixed argument on each fibre and minus one at the other three. For $J'$ this follows from the three original TYZ characters $(i-j)/2,(j-k_H)/2,(k_H-i)/2$; for $J$ use $o=(-1+J/v)/2$, $v^2=73$, $v=3\bmod32$. These are the exact arguments of c9 R3 §1. Put $s=1+i$, $U=O^\times/\{\pm1\}$ and $\Gamma=U\sqcup Us$. There are four actual classes of $k$ and just one of $k'$. Conjugating the left class embeddings and vectors by $\Gamma$ produces all 96 oriented marks with their dyadic weights. Their vector sum is zero. On the right, $\sum_{g\in\Gamma}\tau(g)w'$ takes the values $72,-24,-24,-24$ on $V_0$ and vanishes on the other fibre: $\Gamma$ fixes zero, is transitive on each of the other two sets, and both fibre sums vanish.

For pure quaternions write $B_{A,D}(x)=-\operatorname{Trd}(\bar x A x D)/2$. On a rank-one matrix modulo $q$ this factors as the actual row quadratic of $A$ times a scalar independent of $A$. The scalar is nonzero since $D$ has no rational eigenline. Summing against the left vectors removes it. Sum over both rotations, all class labels and all normalized generators of norm $q$ with the matrix coefficient of the two marked vectors. With an odd-order logarithm of $B_{A,D}(x)$ this is $48j_q(\mathcal B_q)$: one obtains $24w_A(h)$ after the right sum and counts each of the two orientations. With a complete discrete logarithm $L$ of the *square* of the scalar the result is $96L(\mathcal B_q)$. With the log replaced by one the result is zero.

To remove the extra rotations note explicitly that $sJ's^{-1}=-jJ'j^{-1}$. The torus invariant line is fixed by its normalizer, since an argument permutation cannot nontrivially rescale the values $3,-1$. Hence $\tau(s)w'=\tau(j)w'$. The minus sign on $J'$ has no effect on the squared argument or on an odd log. Thus both right cosets give the same total. Simultaneously conjugating the norm shell by $s$ transfers the left extra coset to the right and preserves the normalized shell. Moving the remaining left and right $U$-actions onto the norm shell gives the full Hurwitz shell twice signed, with total factor $4\cdot12/2=24$; indeed the twelve right translates give the whole shell modulo sign, and the twelve left translates repeat it. This is the same unit count as in R57.110. The class average with probability $1/4$ therefore reads $j_q(\mathcal B_q)/2$ with the odd log.

## The fixed Hilbert form and its two genera

Put $F=\mathbb Q(\sqrt{73})$, $M=kk'$. Let $\sqrt{73}$ act on the quaternion space by $x\mapsto JxJ'/3$. In the $M$-basis $1$ this is the positive Hermitian line
$$
 A_0(x)=\tfrac12\left(\operatorname{Nrd}x-
          B_{J,J'}(x)/(3\sqrt{73})\right)
      =C_0N_{M/F}(x),\qquad C_0=(1-7/\sqrt{73})/2 .
$$
Here $B_{J,J'}(1)=21$, $\operatorname{Tr}_F A_0=\operatorname{Nrd}$ and $N_F C_0=6/73$. The displayed formula follows by polarization: left $J$ and right $J'$ are anti-self-adjoint for the norm, and their product is self-adjoint.

Use $\Phi_l=\mathbf1_{O_l}$ for every odd $l$, and $\Phi_2(x)=\mathbf1_{O_2^\times}(x)\langle\tau(x)w',w\rangle$. For a finite idèle $t$ representing a class of $k$ choose $a\in B^\times(\mathbb Q)$ with $at\in\widehat O^\times$ and let $\delta=\operatorname{Nrd}(a)>0$. Define the parallel-weight-one Hilbert form by the literal average
$$
 \mathcal E(z)=\tfrac14\sum_{[t]\in{\rm Cl}(k)}
    \sum_{x\in M}\Phi(t^{-1}x)
          \exp(2\pi i\operatorname{Tr}_{F/\mathbb Q}
                                  (\delta A_0(x)z)).
$$
Changing $x$ to $ax$ on the quaternion space gives the transported actual marks and full shell above. As in R57.110, the equal-norm torus modulo simultaneous scalars is $\mathrm{Res}_{F/\mathbb Q}M^1$. After splitting the two quadratic fields its coordinates are $u_1/v_1,u_1/v_2$; Hilbert 90 gives the equal-norm local and rational representatives. The image in the four left classes consists exactly of the two classes of principal genus. Necessity follows by applying the genus character of $k$ for $k'/\mathbb Q$ to the common norm. Indeed $M/k$ is its unramified quadratic genus extension ($D_M=D_k^2$); the class group is cyclic four by the four reduced forms and genus theory. For sufficiency a rational prime split in $k'$ and with a selected prime in either prescribed principal-genus class of $k$ exists by Chebotarev in the Hilbert class field of $k$. The two selected uniformizers have exactly the same norm idèle. In the other genus take the inverse of a prime of $k$ over five for the left class, giving $\delta=5$; five splits in $k$ and is inert in $k'$. Consequently $\mathcal E$ is half the sum of the two probability genera of $C_0N$ and $5C_0N$ with those tests. Each probability genus is the coherent binary Eisenstein series divided by two in Bruinier–Yang §4.3 Lemma 4.3, with positive Gaussian and the same Haar normalization as in R57.110.

The maximal-compact norm-one torus class number over $F$ is one. The Minkowski bound for $F$ is $\sqrt{73}/2$; the primes above two and three are principal since $(9+\sqrt{73})/2$ has norm two and $17+2\sqrt{73}$ has norm minus three. A norm-minus-one unit is $1068+125\sqrt{73}$, so all totally positive units are squares. The roots of unity of $M$ are $\mu_6$. Its CM unit index is one: otherwise, after a root-of-unity adjustment, a unit $u$ would satisfy $u/\bar u=-1$ and $-u^2$ would be a totally positive unit of $F$. This would put $i$ in $M$. The zeta factorization at zero, $R_M=2R_F$ and the three quadratic class numbers $4,1,1$ now give $h(M)=2$. The only finite places ramified in $M/F$ are the two above three, as follows from $D_M/D_F^2=9$. Each ramified prime of $M$ has norm to $k$ the prime above three, nonprincipal since no integer of $k$ has norm three. Such a ramified ideal therefore generates $\mathrm{Cl}(M)$. Under $x\mapsto x/\bar x$, the norm-one class group is $\mathrm{Cl}(M)$ modulo the extended ideals of $F$ and the ramified primes, proving the claim. Unfolding each represented coefficient of the probability genus supplies $|\mu_6|/1=6$ times the integral local orbital factors. After the two-genus average the factor for each representing space is three. Local representability suffices by the quadratic Hasse norm theorem.

## Local orbital calculation, including the two components at two

At odd $l\ne3$, the tensor of the two quadratic integer orders is the maximal order of $M$ locally. In the $M$-line the quaternion lattice is an invertible ideal $I$. Unimodularity of the determinant pairing and the trace-different identity give $C_0 I\bar I=\mathfrak d_F^{-1}O_{M,l}$, since $M/F$ is unramified there. In the second genus the changed lattice at five and the factor $\delta=5$ cancel in the norm ideal. For each $v\mid l$ the local factor at $h=v(A\mathfrak d_F)$ is zero for negative $h$, is $\mathbf1_{2\mid h}$ at an unramified inert place, and is $h+1$ at a split place. The last count enumerates the two valuations with prescribed sum. On $\operatorname{Tr} A=q$ the indices are
$$
               A_b=(3q\sqrt{73}-b)/(6\sqrt{73}).
$$
The ideal away from $2,3$ can equally be read from $3\mathfrak d_FA_b=(3q\sqrt{73}-b)/2$. For $q\nmid b$, an odd $l\ne3,73$ dividing $L_b$ splits in $F$ and divides only one component. At the one ramified prime of $F$ above $73$ the norm valuation is the single valuation. In either case the splitting character of $M/F$ at the contributing place is $(-3/l)$ (in particular $73$ splits in $k'$). If $q\mid b$, at least one of the two primes of $F$ above $q$ has valuation exactly one because $\operatorname{Tr} A=q$; both are inert in $M/F$. Thus the corresponding coefficient vanishes. At $q\nmid b$ the good-place product is $H_3(L_b/(2^{v_2(L_b)}3^{v_3(L_b)}))$.

At three choose an integral square root of $73$. The two ramified quadratic actions are integral-conjugate to multiplication by a generator $\theta$ satisfying $\theta^2=-3$. This follows by identifying the two integral rank-two modules with fractional ideals of the ramified quadratic discrete valuation ring; choose their integral bases separately. An integral matrix on this ring is $z\mapsto c z+d\bar z$ with $c+d,\theta(c-d)\in O_{\mathbb Q_3(\theta)}$. The two Hilbert components are a common fixed unit times $Nc,-Nd$, up to order. Thus both $c,d$ integral give factor one. If $3\nmid b$, the components of $A_b$ have valuation minus one and both $c,d$ have ramified valuation minus one. The residues of $\theta c,\theta d$ have the same square by the integral trace. Their signs vary independently under the two compact norm-one groups, since each contains $\pm1$. Exactly half of the orbit satisfies the lattice condition. For $3\mid b$ both components are integral. The two rational spaces differ by the common nonsquare unit $5$. The local norm group consists of elements with square unit part, because $N\theta=3$. Hence exactly one of the two spaces is represented if the unit part of $N_F A_b/N_F C_0=L_b/216$ is a square modulo three; neither is represented otherwise.

At two, $F\otimes\mathbb Q_2=\mathbb Q_2^2$ and both quadratic actions are unramified fields. In the component with $\sqrt{73}=v$, $v=3\bmod32$, the valuations of $C_{0,+},C_{0,-}$ are respectively one and zero. For either of the two spaces the norms in each unramified quadratic field are exactly the elements of even valuation. Since $q$ is odd, and the actual unit quaternion test has odd $b$ (also verified in the finite table below), representability therefore requires
$$
   b/q=1\bmod4,\qquad v_2(L_b)\text{ odd}.                            \tag{2}
$$
Indeed one of $(q\pm b/(3v))/2$ is a unit. The unit must be the minus-indexed component, namely $(q+b/(3v))/2$, and the other component must have odd valuation. The sum of the two valuations is $v_2(L_b)-2$. Conversely (2) gives exactly the required two norm squareclasses. Every represented quaternion has unit determinant at two, for $q$ and $\delta$ are odd, and so lies in the maximal-order units of the division algebra. The argument action of $O_2^\times$ and the matrix coefficient can now be tested without any Haar denominator.

Here are exact reproducible data for that finite test. Use integral basis $b_0,b_1,b_2,b_3=1,i,j,(1+i+j+k_H)/2$ and write $x=\sum a_j b_j$. The diagonal pairs of coefficients of $(\operatorname{Nrd}x,B_{J,J'}(x))$ are $(1,21),(1,5),(1,-7),(1,21)$. In lexicographic order $01,02,03,12,13,23$ the mixed coefficients multiplying $a_j a_k$ are
$$
              (0,-12),(0,24),(1,21),(0,40),(1,33),(1,33).
$$
List $V$ in the order $0,i,j,k_H,e,e+i,e+j,e+k_H$, with $e=b_3$. For $x$ of odd norm its permutation sends $l$ to the unique $l'$ such that $(1+2l)x(1+2l')^{\dagger}$ is congruent modulo $4O_2$ to one of the 24 Hurwitz units; the dagger here is quaternion conjugation. The omission of the central unit norm of $1+2l'$ does not affect the test since odd scalars modulo four are signs. The two arrays are $w=(-1,3,-1,-1,-1,-1,-1,3)$ and $w'=(3,-1,-1,-1,3,-1,-1,-1)$. Evaluate $\sum_l w(l)w'(l')/4$. One may calculate the 192 unit permutations just once on $a_j\bmod4$. For $0\le a_j<32$, discard even norm, use the two integer quadratic polynomials to form $r=B(x)/\operatorname{Nrd}x\bmod32$, and look up the permutation. The complete nonempty table $(r,\Phi_2,\text{count})$ is
$$
 (5,-2,147456),\quad(9,6,49152),\quad(13,2,147456),\quad
 (21,-2,147456),\quad(25,-2,147456),\quad(29,2,147456).
$$
These are counts of all residue classes of the maximal order, not measures assigned to individual torus orbits. The table proves that on *every* represented local orbit the integrand is the single value $2e(r)$; the compact norm-one tori have probability one. Multiplying the quadratic space by the odd rational $\delta$ does not change $r=b/q$.

We may now remove the local conditions from the formula. Only one sign of an unsigned $b$ can pass (2). If $v_2(L_b)$ is even then $H_3(L_b/2)=0$ since $(-3/2)=-1$. If $v_2(L_b)$ is odd, removing $2^{v_2(L_b)}$ and all powers of three gives the same $H_3$ as removing just one factor of two. Write the resulting odd integer prime to three as $n$. If $H_3(n)\ne0$, then $n=1\bmod3$, since the exponent of each inert prime is even. The unit part of $L_b$ at three is therefore $-1\bmod3$ and that of $L_b/216$ is $1\bmod3$. This guarantees the required sign agreement at three and selects exactly one genus. For the selected sign of $b$ the total Hilbert coefficient is
$$
   c(A_b)=3\cdot 2e(t)\cdot \tfrac{1+\mathbf1_{3\mid b}}2
                                      H_3(L_b/2)=3u_{|b|};
$$
the opposite coefficient vanishes. This includes the cases with zero right-hand side. The oriented $q$-shell with the angle forgotten has zero total mass, proving $\sum u_b=0$. Using the squared complete logarithm in the rotation count gives
$$
 96L(\mathcal B_q)=24\cdot4\sum_A c(A)L(b^2)
                  =576\sum_{b>0}u_b L(b).
$$
All grouping here occurs before reduction in $\mathbb Z/(q-1)$; the integer $24\cdot4c(A)$ counts the transported test with its true multiplicity. One may equivalently use the index $A$ at either place over $q$ inside the logarithm, for the common factor $6\sqrt{73}$ drops out by the zero mass. This proves (1).

## Absolute elliptic normalization on the same ray

Keep the oscillator, Artin choice, periods $\Omega_j$ and integral CRT elements $K_j$ of R57.54, R57.55 and R57.105. Put $\Lambda=O[C_m]$ and $x=\pi^{-1}$ at a chosen study embedding for the designated primary Gaussian generator of $q$. The finite projective row at $q$ is $[F_J]$ off its zeros and zero on them. All actual primitive old vectors and all ordinary ring-class terms in the sums $P_j$ are the same as in R57.105. Here $P_d,P_3$ have full nonsplit rows, while $P_{73}$ has the split open row. The finite-chart proof of R57.54 uses denominators dividing powers of $q$ and fixed old constants, so the swapped splitting types still give integral class sums. On a nontrivial character the normalized row intertwiner has local scalar
$$
 m_J=[F_J(z)]\sum_{y\ne z}[\det(z,y)]^{-2}[F_J(y)]
$$
on an open row $z$. For the two nonsplit rows choose $s_q^2=73$ in $\mathbb F_q$. The actual $J$ and $s_q J'$ are conjugate in $\mathrm{GL}_2(\mathbb F_q)$. The determinant-corrected transport in the oscillator sends $[F_{J'}]$ to $[s_q]^{-1}[F_J]$ and the global conjugate model uses the inverse scalar. Hence $m_d=[73]m_3$, including the augmentation (where both are $q$). This equality holds in $\Lambda$ by character separation. Both elements are units.

For clarity the absolute factors being transported are as follows. The TYZ old class-sum factors are proportional to $w_{k_j}^2\sqrt{|D_{k_j}|}\,\|w_j\|^2/3^{b_j}$ in the notation of R57.105, with the same global constant. For $j=d,3,73$ the triples $(w_{k_j},\|w_j\|^2,b_j)$ are $(1,6,1),(3,6,1),(1,1,0)$ and $|D_{k_j}|=219,3,292$. The $d/3$ ratio is $\sqrt{73}/9$ and the $d/73$ ratio is $\sqrt3$. These follow from Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J. Math. 21 (2017), pp. 732–733 and Theorem A.4. Use their total real period $2\Omega_j$ in the old normalization. At every odd place away from $q$, the normalized maximal-order spherical factors remain one, including the ramified torus factors. At two the Gaussian angular character is trivial on the uniformizer since $(1+i)/(1-i)=i$. None of these statements changes with the two Legendre symbols at $q$. There the two nonsplit cases have compact integral one, unit row norm and identical local quadratic and base-change factors. For $73$ split the open-row norm and toric mass have factor $(q-1)/(q+1)$, cancelled by the local quadratic Euler normalization in the complete Waldspurger comparison; this step is in characteristic zero. The shared global adjoint and other Gaussian central factor are the same for all three labels. The primitive dyadic vectors are real in the same model, so the conjugacy scalar in the period *ratio* is precisely the quotient of the finite intertwiners in the order of R57.55. The old $P_{3,\rm old}=3$ is its single class at zero. The old $P_{73,\rm old}=2$ is its two nonzero terms among four classes, as computed with the original $J_{73}=8i+3j$ in R57.105.

Consequently the complete, cross-multiplied Waldspurger formula, using $\Omega_3/\Omega_d=\sqrt{73}$, gives
$$
                K_d P_3^2=9[73]^{-1}K_3 P_d^2\quad\text{in }\Lambda. \tag{3}
$$
At nontrivial characters where the common central factor is zero, both periods vanish. Elsewhere the two Waldspurger identities can be cross-multiplied even when an individual factor vanishes. At the augmentation $K_d(1)=P_d(1)=0$. This proves the equality at all characters, hence integrally without division by a zero divisor. The split-reference version uses $m_{73}/m_d$ evaluated on the two open rows and the $d/73$ old prefactor one after real-period conversion; it is needed only where $P_{73}$ is a unit.

The primitive-grid oscillator reads on this ray
$$
 P_3(1)=3(1-x^2),\quad P_{73}(1)=2(1-x)^2,\quad
 [X]P_d(1+X)=\tfrac{2x}{24}j_q(\mathcal B_q)\bmod m .
$$
Indeed a nonsplit constant row uses all primitive vectors at $q$, deleting the simultaneous Gaussian multiple and giving $1-x^2$. The split row removes the two coordinate axes by inclusion-exclusion and gives $(1-x)^2$. The final first coefficient is the original 96 oriented old transports, the same single rank-one kernel per generator and the $24$-average of R57.54–55. Its evaluation uses only the nonsplitting of $d$. The fixed Tunnell values $L(E_3,1)/\Omega_3=1$ and $L(E_{73},1)/\Omega_{73}=4$ give
$$
 K_3(1)=(1+x)(1+\bar\pi^{-1}),\qquad
 K_{73}(1)=4(1-x)(1-\bar\pi^{-1}).
$$
At a regular residue $z=\pi\bmod\mathfrak p\ne\pm1$, $P_3$ is a unit. In $(O/m)[X]/X^3$, using $\bar\pi^{-1}=x^{-1}\bmod m$, (3) yields
$$
 [X^2]K_d=9(1+x)(1+x^{-1})
        \left(\frac{2x}{72(1-x^2)}\right)^2 j_q(\mathcal B_q)^2
         =\frac{x}{144(1-x)^2}j_q(\mathcal B_q)^2.
$$
At $z=-1$, $P_{73}$ is a unit. On an open row the split-to-nonsplit intertwiner ratio has augmentation $(q-2)/q$, since two axis zeros are deleted and the row itself is excluded. Therefore the split-$73$ comparison gives the same coefficient:
$$
 \frac{q-2}{q}\,4(1-x)(1-x^{-1})
        \left(\frac{2x}{48(1-x)^2}\right)^2 j_q(\mathcal B_q)^2
          =\frac{x}{144(1-x)^2}j_q(\mathcal B_q)^2 \pmod m .
$$
Thus, with $N_1(q)=(1-\pi)(1-\bar\pi)$, the absolute square on every $z\ne1$ is
$$
       -N_1(q)[X^2]K_{219}(1+X)=
                   \big(j_q(\mathcal B_q)/12\big)^2\bmod m.           \tag{4}
$$
If $\pi=1\bmod m$, (3) instead gives $j_q(\mathcal B_q)^2=0\bmod m$: $P_3(1)$ vanishes modulo $m$, whereas $K_3(1)$ is a unit. This gives vanishing at depth $h$ from the hypotheses at depth $2h$, with the same auxiliary prime. None of (1)–(4) supplies an unbounded sequence of large orders of the actual product.


## Relation to the registered usual-Selmer comparison

The change of auxiliary ray made here does not change the original elliptic curve, its marked Mordell–Weil frame, or the usual Kummer local conditions. On regular study residues $z\ne\pm1$, the comparison from $K_{219}$ to the original frame in R57.87–88 uses only the nonsplitting of $219$ at $q$; R57.108 already removes the additional splitting restriction at ordinary study places. Equation (4) is the required replacement of the old split-reference theta comparison. At the exceptional Gaussian residue $-1$, the full-depth input of R57.85 still requires its exact congruence $\pi\equiv-1\pmod m$ and the two independent Gaussian local conditions. At $+1$, the last paragraph above requires $\pi\equiv1\pmod m$, not merely its reduction modulo $p$.

On the optional subray $q\equiv9\pmod{16}$ one has $\gcd(q-1,96)=8$, since $(3/q)=-1$ and $q\equiv1\pmod4$. Thus (1) gives $\mathcal B_q^8=\overline W_q^8$ and determines the entire odd part of the order. If $(q-1)/8$ is squarefree and avoids a prescribed finite set of study primes, a proof that this actual eighth power is nontrivial would detect a new prime by the registered leading-term bounds. The present local and global identities do not prove that nontriviality for every such finite set.

Independent audit enumerated all $32^4$ residues and reproduced the six dyadic rows exactly. At $q=41,89,809,953,1049$, an independent factorization program gave zero total mass and $\overline W_q=37,8,299,676,167$ respectively, agreeing with a separate full forty-eight-mark computation. These checks verify the explicit formula; they supply no infinitude assertion and no general Miller identity.
