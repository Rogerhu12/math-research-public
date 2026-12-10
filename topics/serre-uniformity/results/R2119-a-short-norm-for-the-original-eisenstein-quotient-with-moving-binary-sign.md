# A short norm for the original Eisenstein quotient with moving binary sign

**Proved.** Let $E/\mathbf Q$ be non-CM, write $J=j(E)$, and put
$$
    S=\prod_{3\nmid v_lJ}l,\qquad
    V=\prod_{\substack{l\ge5,\ v_l(J-1728)>0\\2\nmid v_l(J-1728)}}l.
$$
Suppose $J$ is not a cube and $V=1$. For **every** actual nonsplit-normalizer prime $p>37$ with quadratic quotient $M=\mathbf Q(\sqrt{-3})$, at its attained depth $p^h$,
$$
            p^{2h}<24S,\qquad
            \exists\,l\nmid 6p:\quad 3\nmid v_lJ.                         \tag{1}
$$
In particular this applies whenever $p\equiv5\bmod12$ and the quotient is $M$, by [R2040 §1](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). We allow odd-order poles, moving two-division sign and either cubic exponent at any prime. In (1) one can replace $p^h,p$ by $P,P$ respectively for a product $P>1$ of such powers with a single common rational Mordell comparison $E[P]\simeq A_c[P]$, $A_c:Y^2=X^3+c$. The comparison may be taken just at odd level. Indeed [the three fixed traces theorem, part 1](R2119-three-fixed-frobenius-traces-with-arbitrary-eisenstein-cubic-support.md) supplies it for each individual attained power under $V=1$; this does not identify different companions.

## All negative primes away from three

Put $t=\sqrt[3]{J/1728}$ real and $F=\mathbf Q(t)$. By [the two small Frobenius primes proof, first section](R2119-two-small-frobenius-primes-for-all-eight-noncube-classes-without-positive-odd-contacts.md), the four three-lines have image $S_4$ and the block-interchange character of the real partition over $F$ is the nontrivial quadratic character
$$
      \chi\longleftrightarrow F(\sqrt{w}),\qquad
      w=1+t+t^2,\qquad N_{F/\mathbf Q}w=(1-t^3)^2 .
$$
That section through the local calculation away from six only needs $V=1$ and a noncube. The character is trivial at infinity, unramified over every $q\ge5$, and split at every prime over such $q$ with $v_qJ\ne0$.

At two there is a direct reason for complete splitting. As in [the odd-mark argument](R2119-an-outside-nontriple-valuation-for-each-eisenstein-level-without-a-binary-match.md), twist both curves by $c$. The target $A_{c^4}$ has good reduction or defect three at two, by scaling to $Y^2+Y=X^3$ over a cubic extension at most. The source is potentially good (a true pole at two is impossible by the Tate congruence), so its finite inertia has the same order, detected faithfully on either side at a marked odd prime. In the good case the target has trace zero at two and Hasse gives the same for the source. Its Frobenius polynomial $X^2+2$ has two roots modulo three. In the other case cyclic inertia of order three is nontrivial on three-torsion since $1+3M_2(\mathbf Z_3)$ is torsion free. Its unique invariant line is then stable by the decomposition group. Thus in both cases the local decomposition group fixes a three-line; twisting has no effect on this action. For **every** partition, any element of this group that preserves the partition fixes the block containing this line. This proves triviality at every place above two without a constraint on the two-division sign.

At any negative prime above $q\ge5$, $v_qJ=0$. The two twisted curves have inertia of orders in $\{1,2,4\}$ and $\{1,3\}$ respectively, by $3\mid v_q\Delta$ on the source and the square constant on the target. For $q\nmid P$ both are therefore good. For $q\mid P$, $V=1$ implies $2\mid v_q\Delta$ on the source by $c_6^2=(J-1728)\Delta$. Thus a local quadratic twist has good reduction. It is supersingular since ordinary inertia of projective order $q-1$ cannot be in the nonsplit normalizer. Its trace is zero and $q\equiv2\bmod3$, so it has a Frobenius-stable three-line. This is impossible: some power of Frobenius interchanges the blocks, and the three-line action is unchanged by twisting. Thus $q\nmid P$.

At this remaining good prime, Frobenius on the source again has no fixed line. The target has the rational three-point $(0,c^2)$ and reduces with a unit square as constant after scaling (good reduction implies $3\mid v_qc$). Hence the traces differ modulo three but agree modulo $P$. In particular
$$
                            P\le4\sqrt q.                                   \tag{2}
$$
This also preserves the sharper inert and split tests in [the ordinary and ray certificate](R2119-a-nontriple-valuation-away-from-six-and-all-matched-eisenstein-levels.md): at an inert prime the target trace is zero, at a split prime the source trace is zero modulo three (even permutation without a fixed point) and the target lies in one of the three square sextic classes.

## A short witness even when the block character is ramified at three

Write the positive cube-free representative of $[J]$ as $uv^2$, with $u,v$ coprime squarefree, so $S=uv$. Take either $b=uv^2$ or $b=u^2v$ and let $\theta=\sqrt[3]b>0$. We have $F=\mathbf Q(\theta)$ and $|\operatorname{disc}F|\le27S^2$ by the independent integral elements $1,\sqrt[3]{uv^2},\sqrt[3]{u^2v}$.

If all primes above three split in the character, a negative ordinary class has an integral ideal representative of norm at most $(8/(9\pi))\sqrt{|\operatorname{disc}F|}$ by Minkowski. A negative prime factor gives
$$
             P^2\le\frac{128}{9\pi}\sqrt{|\operatorname{disc}F|}<24S .
$$

Otherwise $F$ must have a linear completion at three. Indeed without it the local field is totally ramified of degree three (if $3\mid b$ use the valuations, and for a noncube unit translate the polynomial to be Eisenstein). For $z\in\mathbf Q_3^\times$ the product of all local characters above three at $z$ is one, by norm compatibility of the quadratic Hilbert symbol and the square norm of $w$. In the totally ramified case the rational units already cover the residue group and principal units are squares. An unramified quadratic character trivial on $3$ is then trivial, since the ramification index is odd.

In the other case the two local slots are $\mathbf Q_3$ and $\mathbf Q_3(\zeta_3)$ with $\theta$ mapping to $\theta_0,\zeta_3\theta_0$ respectively for a rational local unit $\theta_0$. Here $3\nmid b$ and $b\equiv\pm1\bmod9$. There is a residue class of integers $x\bmod9$ for which
$$
 v_3(x+\theta_0)=1,\quad v_{\mathfrak t_2}(x+\zeta_3\theta_0)=1,\qquad
             \prod_{\mathfrak t\mid3}\chi_{\mathfrak t}(x+\theta)=-1 .    \tag{3}
$$
The second valuation assigns value two to $3$. To see this, take $x\equiv-\theta_0\pm3\bmod9$. The second component is $(\zeta_3-1)\theta_0+(x+\theta_0)$ with fixed leading unit. Both characters have the same restriction to the rational units by norm compatibility, and both residue fields are $\mathbf F_3$. If this restriction is nontrivial, the two choices change the first unit sign and preserve the second. Otherwise both characters are unramified. Triviality on rational $3$ forces the linear character to be trivial, so it is the quadratic slot which is unramified nontrivial. Either choice works in this case.

For **every** $x$ in the selected class the product formula makes some prime away from three dividing $(x+\theta)$ negative. It cannot lie over two. Both primes over three have norm three and occur exactly once. Thus (2) gives
$$
                            P^2\le\frac{16}{9}|x^3+b|.                    \tag{4}
$$
In particular $P^2\le16(b+64)/9$ by $|x|\le4$. This estimate holds for either defining radicand.

To obtain the uniform bound, choose $b=\min(uv^2,u^2v)$, so $b^{2/3}\le S$. The last estimate already excludes $b\le100$ since $P\ge41$. For $b>100$ put $h_0=9/2$ and choose the unique $y>0$ with $y^3+3h_0^2y=b$. There is an allowed $x$ with $|-x-y|\le h_0$. The midpoint of the endpoint cubes $(y\pm h_0)^3$ is $b$. Hence
$$
             |x^3+b|\le 3h_0 y^2+h_0^3 <3h_0 b^{2/3}.
$$
For the strict inequality write $z=y/h_0$. Then $z^3+3z>100/h_0^3$ gives $z>1/3$, and $(z^3+3z)^2-(z^2+1/3)^3=5z^4+(26/3)z^2-1/27>0$. Combining with (4) gives $P^2<24S$ also in this case.

## The last small fields

Suppose $S\mid6\operatorname{rad}(P)$. Then $P^2<144P$ forces $P=p$ a single prime. We cannot have $S\mid6$ or $S=p$, by the same strict bound. Choose the defining radicand $b=2^i3^jp$ with $0\le i,j\le2$, $i+j>0$, replacing the class by its inverse if necessary. If some local character above three is nontrivial then $j=0$ and $b\le4p$. Formula (4) implies $9p^2\le16(4p+64)$, impossible for $p\ge41$.

What remains is precisely a subset of the **ordinary** cases of the [certified small support proof](R2119-a-nontriple-valuation-away-from-six-and-all-matched-eisenstein-levels.md): $p<24\cdot 2^{[i>0]}3^{[j>0]}$, $p\equiv2\bmod3$, $p>37$. All primes above two, three and the divisors of $b$ split, and the forced-positive trace tests have been verified above. The ordinary coordinate spans in that proof (public run 48519186018, job 149057123104; script, parameters and output hash there) leave no nonzero character. This contradiction proves (1). No assertion on a rational cube with arbitrary two-division sign, or on positive odd shifted contacts with $V>1$, is needed.
