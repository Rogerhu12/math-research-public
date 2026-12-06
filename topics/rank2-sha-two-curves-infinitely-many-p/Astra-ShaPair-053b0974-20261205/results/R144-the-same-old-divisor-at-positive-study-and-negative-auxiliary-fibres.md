# R144 — The same old divisor at positive study and negative auxiliary fibres

Let $K=\mathbf Q(i)$, $\delta=11-4i$, $\omega=1+i$, and retain the R113 points $P,T=iP'$ on $E:y^2=x^3-137^2x$. Write $I_E=E[\delta]$. The original Jacobi section, reference section and kernels are on $E_1:y^2=x^3-x$. The transport $\iota:E\to E_1$ is over $K(\sqrt{137})$. We give two marked Frobenius classes, one for each sign, for which the old R142 divisor has the same support and multiplicities at both primes. On this family R364 reads the original single moment against a fixed Miller value at $T$, without division by $p$. All the comparisons with this Miller value below retain the scalar $c_p$ of R129/R363.

## A pair of certificates

For each rational prime in the table let $\bar\pi=a+bi$ denote the primary Gaussian Frobenius of $E_1$ at the indicated embedding $i\mapsto i_0$. The smaller positive root convention holds in both numerical witnesses. Here $F$ is the Frobenius of $E$.

| Prime | $(a,b)$ | $i_0$ | $F$ | $\#E(\mathbf F)$ | Gaussian multiplier $l$ | $lP$ | $lT$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $15641$ | $(125,4)$ | $3879$ | $-\bar\pi$ | $15892$ | $-5-2i$ | $(2955,14790)$ | $(12052,382)$ |
| $51093433$ | $(-5427,-4652)$ | $25513766$ | $\bar\pi$ | $51104288$ | $104+29i$ | $(25879181,35009083)$ | $(38622093,3703282)$ |

In each row $lP$ is nonzero in $I_E$, $lT=106\,lP$ and $lP'=51\,lP$. The checker uses the actual Néron points and verifies the primalities, signs, primary generators and every indicated elliptic multiplication. At the first prime,
$$
 F-1=2\delta\tau_0,\qquad \tau_0=-5-2i,\qquad
 Q_0\equiv9\bmod16,\qquad Q_0\equiv23\bmod137 .
$$
At the second prime $F-1=\omega^5\delta\lambda_0$ with $\lambda_0=104+29i$. Both $\lambda_0$ and $\tau_0$ are prime to $2\cdot137$. Reduction at $\delta$ sends $i$ to $37$. Thus $\lambda_0\equiv81,\ \tau_0\equiv58,\ 43\lambda_0\equiv\tau_0\bmod\delta$.

Fix the ray of the first row at $8\delta^2\bar\delta$, its quadratic-twist character and the Frobenius on the $2\delta$-division fibres of $P,T$ and the associated torsion. The old extension is unramified away from $2,137$ by good reduction and finite étaleness of prime-to-residue-characteristic division. The negative auxiliaries then satisfy
$$
 F_Q=-\bar\pi_Q,\qquad \tau_Q=(F_Q-1)/(2\delta),\qquad
 \tau_Q P=p_*,\quad \tau_Q T=t_*=106p_*
                                                               \tag{1}
$$
in the reduction, for fixed old lifts $p_*,t_*\in I_E$ with the chosen place above the prime. Indeed, $(\mathrm{Fr}-1)$ on a $2\delta$-division lift of $P$ is $\tau_Q P$; it does not depend on the division lift. Do the same for $T$. The set of degree-one Gaussian primes with this Frobenius has positive density. If the canonical small-root place of a rational prime is the other Gaussian prime, conjugate the entire marking and chart; the two numerical certificates need no such exchange. The Chebotarev assertion itself concerns the marked prime ideals.

Separately, fix the ray of the positive row at $\omega^6\delta^2\bar\delta$ (and a finer dyadic modulus if used for the original frame), together with the indicated old quadratic and division fields, using $\omega^5\delta$-division lifts in this row. For all study primes $p$ in this class put
$$
 F_p=\bar\varpi,\qquad \lambda=(F_p-1)/(\omega^5\delta),\qquad
 r_o=\delta\lambda.
$$
Then $\lambda$ is odd, is prime to $137$ and satisfies $\lambda\equiv81\bmod\delta$ after fixing the displayed ray. The same Frobenius argument gives nonzero $\lambda P\in I_E$ and $\lambda T=106\lambda P$. In particular $r_o$ annihilates both reductions, including their entire $2$-components. We may choose the fixed lifts for the positive class so that $43\lambda P=p_*,\ 43\lambda T=t_*$. The Galois action on the nonzero old $\delta$-line is transitive: in the square CM model the primary generator can have any two nonzero residues $x,y$ at $\delta,\bar\delta$ independently of its dyadic primary condition; on the twist the first coordinate becomes $x(xy\mid137)$, which still takes every nonzero value. Conjugating the positive Frobenius transports the two labels simultaneously and preserves its abelian ray.

For each such sufficiently large $p$ strengthen the negative ray by
$$
                    \tau_Q\equiv43\lambda\pmod{r_o}.             \tag{2}
$$
The existing condition at $\delta$ agrees, and $\lambda$ is prime to $2,137$. Its new ray is independent of the old field over $K$: their intersection is abelian, unramified everywhere, and $K$ has class number one. It has degree prime to $p$. Indeed $\mathrm N r_o=\#E(\mathbf F_p)/32<p$ for large $p$; ray factors at primes dividing $\lambda$ and their residue-field multiplicative groups thus have orders prime to $p$. This construction does not equate the two Frobenius endomorphisms at $2$: the positive row has $\omega^5\mid F_p-1$ and the negative row has exactly $\omega^2\mid F_Q-1$. Removing that primary part is valid because $r_o$ already annihilates the two study reductions. If finitely many additional odd primes other than $137$ have to be avoided in $Q-1$, one may first select study primes with $F_p\not\equiv1$ at all primes above this finite set, disjointly from the old fields, and then impose the auxiliary rational residues. A study prime for which $p^a\mid Q-1$ is requested is of course taken outside that finite set.

## The original single moment and the fixed Miller value

Take $m=p^a$, $a\ge1$. Add to (1),(2) the condition $F_Q=I$ on $E[m]$. Thus $\bar\pi_Q\equiv\pi_Q\equiv-1\bmod m$, $Q\equiv1\bmod m$, and $\tau_Q=me$. Prescribe
$$
       S=[(F_Q-1)/m]P,\qquad S_T=[(F_Q-1)/m]T
                                                               \tag{3}
$$
to be primitive points on complementary study CM axes. These are the genuine translations on the two division fibres, not two independently assigned places of $K$. The full-depth Kummer result of 6f31 R1 over the old fields gives the two columns, and the split study inertia factors supply the specified Cartan. The new prime-to-$p$ ray of (2) leaves their translation range unchanged. Thus the choices occur with positive density for every fixed $a$. Compatible choices of $S,S_T$ at every depth can be made on a sequence of such families. No one rational auxiliary is required to satisfy all depths.

The study prime has $(137/p)=+1$, so that the transport $\iota$ and the old labels are available at the chosen split embedding. The negative auxiliary has $(137/Q)=-1$; using $\iota$ there requires the unramified quadratic residue extension. All towers, the Frobenius endomorphism and the points in (1),(3) are on $E$. At the study prime let $P_{\rm et},T_{\rm et}$ be the prime-to-$p$ torsion lifts of their reductions. They are killed by $r_o$. Equations (1),(2) give
$$
 \tau_Q P_{\rm et}=p_*,\qquad \tau_Q T_{\rm et}=t_*.
$$
Since $\tau_Q$ is a multiple of $p^a$ and the two differences from their torsion lifts are in $\widehat E(p\mathbf Z_p)$, the monic part of $\operatorname{Nm}_{[\tau_Q]}h$ is congruent to $g_{-p_*,t_*}$ through $p^{a+1}$ on the complement of the four old marks. Here $h$ and $g$ have the R142 rigidification. This follows from the exact pushforward of the divisor and the integral rigidified family of the line functions at four disjoint sections, as in the simultaneous-fibre supplement. The fixed old group-ring inverse and complete original Legendre sum of R142 therefore give, with $A_Q=E_1[\pi_Q]$ in the conjugate R132 chart,
$$
 M_{Q,j}=\sum_{t\in A_Q^\times}j(t)P_{137,\mathrm{ar}}(t)
      =\kappa\,\mathcal D_{Q,j}\big((\operatorname{Nm}_{[\tau_Q]}h)\circ\iota^{-1}\big)
         \pmod m.                                               \tag{4}
$$
Explicitly let $\widehat S_P$ be the conjugate of R132's generator $S_P$ and write $t_a=[a]\widehat S_P$. The generator of the reference row is $\widehat S_U=137\widehat S_P$. Use any integer lifts of $j(a)$ and set
$$
 \mathcal D_{Q,j}(g)=
 \sum_{a\in\mathbf F_Q^\times}j(a)\, U_{\rm ar}(\delta t_a)
 \sum_{s\in I}\chi(s)\sum_{v\in I} b_v
     (D\log g)(t_a+s-T_0-v).
$$
Here $I=E_1[\delta]$, $T_0=(0,0)$, $D$ is dual to $\omega_1=dx/(2y)$, and the $b_v$ are the fixed R142 inverse-difference coefficients for $-p_*,t_*$ transported by $\iota$. Their convolution with $([-p_*]-[O])([O]-[t_*])$ gives the residue vector of $R\,\omega_1$ on $T_0+I$. Any ambiguity from its constant kernel is removed by $\Theta_\chi$. The shifts have a nonzero two-primary component and avoid the moving evaluation kernel and the four old marks in the study fibre. The identity $P_{137,\rm ar}(t)=\kappa U_{\rm ar}(\delta t)\Theta_\chi R(t)$ holds in this fixed $\delta$ geometry on either odd evaluation kernel. The formula does not use the positive identification of an old norm with $C_Q$. On the negative fibre the geometric target is the different element $V_Q$ defined by R364.

To fix the scalar, R132 uses $s_Q=a_Q(\Pi)/(\bar\pi_Q+\epsilon\pi_Q)$, $\epsilon=(Q\mid137)$. Its signed coefficient is $(a+37b\mid137)\bar\pi_Q+(a-37b\mid137)\pi_Q$ for $\bar\pi_Q=a+bi$. Hence $s_Q=\xi=(a+37b\mid137)$, including the negative sign progression. Conjugate R132 (1) over the number field before reducing, keeping each rational integer label $a,x,j(x)$ fixed. This sends $H_Q(x)$ to $\overline{H_Q(x)}$, the generator pair to $(\widehat S_P,\widehat S_U)$, $\bar\pi_Q$ to $\pi_Q$, and the opposite-frame values to the actual $P_{137,\rm ar}(t_a)$ and $U_{\rm ar}(a\widehat S_U)$ since the original two normalized sections are real (the R43 polynomial and the normalized $U$). The residue index $b=r_0a/(\delta_X x)$ is the same element of $\mathbf F_Q$: in the conjugate embedding $-i,\bar\delta$ are the transports of $i,\delta$, respectively. In particular no inversion of $x$ is made. Even if both generators are multiplied by a common unit residue, the resulting shift of $j(a)$ is killed by $\sum_a P_{137,\rm ar}(t_a)=0$. The scalar is
$$
 \frac{\overline{a_Q(\Pi)}}{\pi_Q+\epsilon\bar\pi_Q}
       =s_Q=\xi .
$$
If one writes the new first Gaussian generator as $a-bi$ the $137$ marking in this conjugated scalar is $i\mapsto-37$, giving the same $\xi$. This is conjugation of the signed eigenvalue as well as the denominator. Only after these transports is the first moment of $\overline{H_Q(x)}$ replaced by that of $H_Q(x)$ modulo $m$: R364 gives $j(\mathcal B_{\Im,Q})=0$. R132, with $A=-2$ from R133, gives
$$
 j(\mathcal B_{\Re,Q})
     =-\frac{\pi_Q-1}{4\epsilon s_Q\pi_Q}\,M_{Q,j}
     =-\frac1{2\epsilon s_Q}M_{Q,j}\pmod m.                    \tag{5}
$$
The coefficient is a unit: the $E_1$ reference has Frobenius $-I$ on this fibre, while $E$ has $I$. Finally put $W=[i]S$ and take the monic Miller function $f_{m,W}$ with divisor $m[W]-m[O]$. For the fixed $S$ of (3) the algebraic number
$$
             M_W=\frac{f_{m,W}(T)}{f_{m,W}(-T)}
$$
is defined in the fixed marked $m$-division field, with the common local leading terms used in a collision after reduction. An $m$-torsion lift of $W$ to $J_T$ has multiplier whose $m$-th power is $M_W^{-1}$. Thus the true row $r$ gives $r(W)=-j(M_W)$ in the R113 convention. R364 on $F_Q=I$ states that $j(V_Q)=-2r([i]S)$; its numerator and both marks are kept here. Combining its real comparison with (5) now gives the all-depth reading
$$
                 M_{Q,j}=2c_p\,j(V_Q)=4c_p\,j(M_W)
                           \pmod {p^a}.                         \tag{6}
$$
On complementary primitive axes $j(M_W)$ is a unit, by perfection of the Weil pairing with the second translation $2S_T$. This includes a fixed, algebraic and nontrivial Miller reading at every chosen depth. Equation (6) has the same $c_p$ as on the positive auxiliary fibres. Its nonzero right side for infinitely many different study primes remains to be established.


## Sources and verification

The negative original-row comparison and the intrinsic value $V_Q$ are private 957 **R364**, research `f4e4f6a0284619bd72c5648eaa7a5a1e50644552`, canonical `f8464483fa08b5928331ef6fe7cc4bde2734e58c`, at `topics/bsd-rank-two-sha-finite/Astra-Sha2-95751727-20261202/results/R364-original-negative-real-angular-row-and-unpowered-root.md`. The Miller formula used in (6) is part of that result and is credited there. The simultaneous positive/negative old fibres, their compatible odd ray, and the full original unary reading above are the present addition.

Full-depth independence is the registered [6f31 R1, §§1–3](../../GPT62-ShaPair-6f31c8b2-20261206/results/R1-full-depth-independent-Kummer-and-singular-cofactor.md), commit [ea01c4b64d316660dde1b7e675c91a507e40e3b9](https://github.com/Rogerhu12/math-research-public/commit/ea01c4b64d316660dde1b7e675c91a507e40e3b9), canonical `c409ee3587863a03a0c11f8d4daeacd9c179e2a8`, together with R112's original marked representation. The original source and its real normalization are R132–R133; the fixed old group-ring inverse is R142 and its simultaneous-fibre supplement.

The [standalone BigInt checker](../scripts/r144-negative-auxiliary-positive-study-witnesses.mjs) independently verifies the two primes, Gaussian identities, twist signs, actual rational points, and all marked elliptic multiplications in the table. Root and the global reviewer both read the full proof and independently executed this checker under native Node. The witness calculations certify nonempty fixed Frobenius classes; the prime-to-$p$ ray and full-depth Kummer arguments give the stated families. They do not certify $c_p\ne0$ for any new study prime.
