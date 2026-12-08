# Ordinary probes at all positive Eisenstein contacts, including the entire cubic zero divisor

Use the data \(E_0,A_c,P,k,J,y,W,s,B,D_*\) from [the oriented-discriminant theorem](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md). Thus \(P\) is one actual full group product of the original exceptional powers \(p^{h_p}\), with common Eisenstein comparison and true two-marking. For a **positive** \(q\ge5\), meaning \(v_qJ>0\), call its side opposite when \(s\,v_qW<0\). These definitions now include \(3\mid v_qJ\), even though such primes do not enter the previous \(U\). Write \(2^b=2,4\), or \(8\) for an actual simultaneous dyadic marking and, for the two stronger statements, choose the direct representative at four or eight as in that theorem.

At any positive \(q\equiv1\bmod3\), evaluate the local sextic twist phases \(\alpha,\beta\in\mu_6\) of \(B,c\) on one lift of rational Frobenius. If they differ, there is a single \(\eta\in\mu_6\) and a generator \(\pi\) of one of the primes above \(q\) in \(\mathcal O_k\) such that
\[
            \pi\equiv\eta\bar\pi\pmod{2^{b-j}P},\qquad
   j=[\,\alpha/\beta=-1\,],\quad \eta^3=(B/c\,/q).
                                                               \tag{1}
\]
Here the quadratic sign is unramified even at the positive contact. At \(3\mid v_qJ\) the phases themselves are unramified and they differ exactly when the unit part of \(B/c\) is not a sixth power in \(\mathbf F_q^\times\). At every opposite positive \(q\equiv7\bmod12\) under a direct fourth- or eighth-level marking the phase test in (1) holds automatically, and
\[
       4q=a^2+3b_0^2,\qquad 2^{b-1}P\mid a,\qquad
                         q\ge (2^{b-1}P)^2/4.                  \tag{2}
\]
In particular this costs \(P^2\) at level four and \(4P^2\) at level eight, including arbitrarily deep positive contacts invisible to \(U\). At active contacts the [oriented theorem](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md) already supplies the stronger level \(2^bP\); the all-depth assertion here does not require nontrivial inertia.

On the full eighth-level rank-one family, put \(D:Y^2=x(x^2+36x+36)\), \(G=(-2,8)\), \(Z=(0,0)\), \(T\in\{O,Z\}\), and write \(R_0=2kG+T\) for the point defined in the [two-sequence note](R2118-two-fixed-translated-divisibility-sequences-for-the-original-eighth-level-poles.md). For rational \(H\) let \(B_m(H)\) denote the positive square root of the reduced denominator of \(x(mH)\). In addition to the pole sequence indexed by \(|4k-1|\), the two rational sequences
\[
                B_{|2k-1|}(G+T),\qquad B_{|2k+1|}(G+T+Z)        \tag{3}
\]
give every prime on the two zero sections of the modular parameter. For every \(q=19\bmod24\) dividing either integer one necessarily has \(q\ge4P^2\) with (2). For the first integer, **every such contact has order divisible by three and never belongs to \(U\)**. In the second, at an exponent not divisible by three the earlier active-prime splitting statements also apply. As a small outright exclusion, the marked index obeys \(k=0\) or \(1\bmod5\) for both \(T\). The main constraint (2) runs over all the indicated primes, without a bound on their count, their powers, or the remaining support.

## The local equality after removing the first linear factor

Write \(k_0=J/(J-1728)\) and the chosen model \(E_0:Y^2=X^3-3\delta^2 k_0 X+B\), \(B=-2\delta^3 k_0\). Whenever \(v_qJ>0\), the comparison with the local \(A_B\) using \(u^6=B\) has the same good geometric special fiber \(Y^2=X^3+1\) and exactly the same descent at every prime-to-\(q\) level: the remaining coefficient of \(X\) has valuation \(v_q(k_0)/3>0\). This calculation from [the actual-side note](R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md) works also when the normalized models already have good reduction. In that latter case, when \(3\mid v_qJ\), the valuations of \(B,c\) are multiples of six. Indeed for \(A_c\) this follows from its normalized square twist and its cube class \([W^s]\). For \(E_0\) its discriminant valuation is \(2v_qB\) on this short equation at every positive contact and the normalized curve is good outside \(6U\) and the poles. Thus both sextic characters are unramified here. At an active prime both valuations are still even, so their quadratic parts are always unramified.

The prime \(q\) splits in \(k\) and cannot be any original \(p\mid P\). Choose the same Frobenius lift for all levels and use the same CM identification for the fixed reference \(A_1\). Its Frobenius acts by one geometric generator \(\pi\), of absolute norm \(q\). On \(A_B,A_c\) the two Frobenius values are \(\alpha\pi,\beta\pi\). By the actual linear comparison their two-dimensional characteristic polynomials agree modulo \(2^bP\); this uses a prime-to-\(q\) matrix of the actual pair, including at a ramified lift. In particular, in \(\mathcal O_k/(2^bP)\),
\[
           (\alpha-\beta)\pi\cdot(\alpha\pi-\bar\beta\bar\pi)=0.  \tag{4}
\]
For differing sixth roots their difference is a unit at every \(p>37\). At the unique prime over two its valuation is zero unless \(\alpha/\beta=-1\), in which case it is exactly one; this follows by reducing the cubic part into \(\mathbf F_4^\times\). The other factor \(\pi\) is a unit at every modulus prime. Cancelling with precisely this loss gives (1) with \(\eta=\bar\beta/\alpha\). Its cube is the product of the two quadratic Kummer signs, hence the sign of \(B/c\). With \(D_*\) square for a direct fourth-level marking, the oriented formula \(B/c=-s\,yD_*\) gives \((B/c\,/q)=(-1/q)\) on the opposite side at **every** positive \(q\). In particular at \(q=7\bmod12\), \(\alpha^3\ne\beta^3\). Rotate the generator by a sixth-root unit so \(\eta=-1\), and write \(2\pi=a+b_0\sqrt{-3}\). Then \(\pi+\bar\pi=a\) is divisible by \(2^{b-j}P\), and is nonzero because \(q\ge5\) splits in \(k\). This yields (2), including the dyadic loss even when the two twists are unramified and their ratio is exactly minus one.

## Locating the new contacts on the marked curve

For the level-four parameter \(h\) of the Chen formula put
\[
 F=h^2-40h-32,\quad V=h^4+176h^3+5632h-1024,\quad y=V/F^2 .
\]
The discriminant identity verifies \(J=1728(1-y^2)\). Direct multiplication gives
\[
             1+y=\frac{2h(h+16)^3}{F^2},\qquad
             1-y=-\frac{256(h-2)^3}{F^2}.
\]
Consequently \([W]=[h/2]=[c^{-1}]\) in rational cube classes since \(h=-54t^3/c\). The original \(S_3\) case has nontrivial cube class, so \(s=-1\) for this choice of \(y\). For \(h=A/B_0\) in lowest terms the opposite positive primes at \(q\ge5\) are precisely those dividing \(A(A+16B_0)\). Indeed both factors give \(1+y=0\) in the residue field with \(F\) a unit, while \(q\mid B_0\) gives the direct side. Away from these factors no other finite value with \(1+y=0\) is possible. In particular every \(q=7\bmod12\) in either of these linear factors at level four satisfies (2). This includes the factor \(A+16B_0\), whose contacts have multiplicity divisible by three.

At level eight one has \(h=-(4x+Y)^3/(4x(x^2+54x+9Y))\) on \(D\). Its divisor at every \(q\ge5\) is \(3(G)+(A_0)-(L)-3(O)\), where \(A_0=(-18,72)=-G+Z\) and \(L=(9,-63)=2G+Z\), as verified in the translated-sequence proof. A positive valuation of \(h\) is thus equivalent to reduction of \(R_0\) to \(G\) or \(A_0\), with order three times or one times the corresponding order of approach. The differences from these two sections are exactly
\[
       R_0-G=[2k-1](G+T),\qquad R_0-A_0=[2k+1](G+T+Z).
\]
Both multipliers are odd, so these identities retain each possible rational two-torsion translate. At \(q\ge5\) the local formal parameter's valuation on either difference equals the denominator exponent in (3), by good reduction. For \(h\) reducing to zero, \(J\) has the very same positive valuation as \(h\), since all other factors of its formula are units. The two sections are distinct on every such fiber. This proves the all-depth assertion for (3).

For clarity the extra \(h+16\) factor at level four does not give an additional \(q=7\bmod12\) section at level eight. In fact the numerator norm for \(h+16\), after cancelling the fixed factors from \(Z,A_0\), has polynomial \((x-6)^2(x^2+36x+900)\). This follows by substituting the above \(h\) and multiplying its numerator by its image under \(Y\mapsto-Y\); the uncancelled norm is \(-x^3(x+18)^2(x-6)^2(x^2+36x+900)\). At \(x=6\) the two points have \(Y=\pm24\sqrt3\), and the two other \(x\)-values are \(-18\pm24i\). For \(q=7\bmod12\), both \(3\) and \(-1\) are nonsquares. At \(Z\), where the raw numerator and denominator vanish, the extended value is \(-1\): with \(Y^2/x\to36\), \(h\to-1\). At \(A_0\) it is zero, at \(L,O\) it is infinity. Thus these cancellations introduce no extra such primes. Also any \(q\ge5\) dividing (3) satisfies \((-2/q)=1\) independently of the original \(p\): the descent square class of the odd multiple \(G+T'\) is \([-2]\), and a point reducing to the origin has square \(x\) locally at an odd good prime (use the formal expansion \(x=z^{-2}(1+O(z))\)). Thus \(q=7\bmod12\) occurring in (3) is necessarily \(19\bmod24\). The arithmetic exclusion at such a \(q\) uses the actual modulus \(P\).

Finally \(x(5G)=-208658/19321\) and \(x(5(G+Z))=-347778/104329\); their reduced square-root denominators are \(139\) and \(323=17\cdot19\). The positive primes \(139,19\) are each \(19\bmod24\) and below \(4P^2\) for an original \(p>37\). Divisibility of denominator sequences shows that neither \(2k-1\) nor \(2k+1\) is divisible by five, for either translate. Together with \(5\nmid4k-1\) from the actual pole sequence, this gives \(k\equiv0,1\bmod5\).


## Root verification and distinction from the active-contact theorem

The complete source is commit `8d9e357943d75637931ac4357ebdc141aadb60f6`, blob `829304d70de69e9517e141416d375d1978df504a`. Root and height_recover independently read all 9,739 characters and checked the Frobenius argument at every positive-contact depth. Root independently computed $5G$ and $5(G+Z)$ in exact rational arithmetic. Their coordinates are
\[
 5G=\left(-\frac{208658}{19321},-\frac{135626408}{2685619}\right),\qquad
 5(G+Z)=\left(-\frac{347778}{104329},\frac{525289896}{33698267}\right).
\]
Root also multiplied the polynomials in the $h+16$ norm identity with integer coefficients and obtained exactly
\[
 -x^3(x+18)^2(x-6)^2(x^2+36x+900).
\]
These computations verify the fixed proof certificates already displayed, without enlarging any search over original exceptional primes.

When $3\mid v_qJ$, no nontrivial cubic inertia is available or assumed. The new constraint comes from equality of the two actual Frobenius characteristic polynomials and the two twist phases. The loss of one dyadic layer when their ratio is $-1$ is retained; it is not replaced by the stronger semilinear conclusion from an active contact. At an opposite $q=7\bmod12$ the unramified quadratic ratio forces the two phases to differ, even in this inactive case.

The entire triple zero section in (3) therefore supplies constraints outside the earlier active set $U$. Conversely, the $h+16$ section contributes no extra prime of this residue class in the eighth-level family, as proved above. The congruence $k=0,1\bmod5$ is only a small explicit consequence. Neither it nor the support bound in (2) bounds the remaining index $k$, the number of contacts, or all original exceptional primes.
