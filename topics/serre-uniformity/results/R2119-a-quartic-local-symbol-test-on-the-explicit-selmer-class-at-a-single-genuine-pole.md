# A quartic local-symbol test on the explicit Selmer class at a single genuine pole

**Proved.** Let $p>37,\ p\equiv5\bmod8$, $F=\mathbf Q(\sqrt p)$ with involution $\tau$, and $\epsilon$ the norm-$-1$ fundamental unit positive at $\sqrt p>0$. Let $R$ be the product of an odd number of distinct primes $r\ge5,\ r\equiv3\bmod4,\ (r/p)=-1$, and let $q$ be a distinct prime satisfying
$$
                   q\equiv-1\bmod8p,\qquad (q/r)=-1\quad(r\mid R).
                                                                    \tag{1}
$$
Put $d=qR,\ D=pd$. Consider an actual original point of this binary discriminant with the sole odd-order odd pole $q$, the other odd factors being shifted contacts. Thus $K=\mathbf Q(\sqrt{-R})$ by the [original field identities](R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md). The congruences agree with the original pole sign: reciprocity gives $(R/q)=1$, hence $(-R/q)=-1$, as required by $q=-1\bmod p$. The following necessary condition tests a fourth-power Selmer lift on the same signed modular twist. It uses one quadratic norm equation over $F$ and two ordinary Hilbert symbols at $q$.

Put
$$
 a=\epsilon\sqrt p\,R,\quad c=\epsilon D,\quad L=F(\sqrt a).
$$
The field $L$ is totally real and cyclic quartic over $\mathbf Q$. Indeed $a$ is totally positive and $\mathrm N a=pR^2$; a lift of $\tau$ sends $\sqrt a$ to either $R\sqrt p/\sqrt a$ or its negative, and its square negates $\sqrt a$. Fix either generator $s$ of $\operatorname{Gal}(L/\mathbf Q)$. Fix an embedding of $L$ into $\mathbf R$ extending the indicated positive embedding of $F$.

Choose $w\in L^\times$ with
$$
 \mathrm N_{L/F}(w)\equiv ac \pmod{F^{\times2}},\qquad
     v_{\mathfrak v}(w)\equiv0\bmod2\quad(\mathfrak v\nmid2pRq)
                                                                    \tag{2}
$$
and with $w,s^{-1}w$ positive at that fixed real embedding. Such $w$ always exists. At $q$, choose an embedding of $L$ into $\mathbf Q_q$, evaluating $w,s^{-1}w$ and the elements of $F$ in what follows through that same embedding. The original explicit class $a$ is square in both coordinates at this pole, so these embeddings exist. Form one of the two ordered pairs in $\mathbf Q_q^\times/\mathbf Q_q^{\times2}$:
$$
              (D\sqrt p,\epsilon\sqrt p),\qquad
              (\tau(\epsilon\sqrt p),-D\sqrt p).
$$
Select the unique pair $(B_1,B_2)$ whose product has squareclass $-q$. Their products have classes $c,-c$, respectively, since $p$ is square at $q$, and $-1$ is nonsquare there. Then
$$
                (w,B_2)_q\,\big((s^{-1}w)\epsilon\sqrt p,B_1\big)_q=+1.
                                                                    \tag{3}
$$
Here $(\ ,\ )_q$ is the usual quadratic Hilbert symbol. A negative product rules out an original point of the stated type. This is a necessary fourth-lift test; the result supplies no claim that the product takes both values on the modular twist family.

In fact (3) is a single quadratic residue at a specified prime of the real quartic field. One can replace $ac$ in (2) by $q\sqrt p$, since $ac=\epsilon^2R^2p q\sqrt p$ and $p$ is square in $F$. Choose the unique prime of $F$ over $q$ at which $\sqrt p$ has square residue; the opposite sign is a nonsquare because $q\equiv3\bmod4$. Let $\mathfrak Q$ be either prime of $L$ above it. At this embedding $R,\sqrt p$ are squares, and $a=\epsilon\sqrt p R$ is square as well, so $\epsilon$ is square. The second of the two pairs is consequently $(1,-q)$. Equation (3) now reads
$$
           \left(\frac{w\,q^{-v_{\mathfrak Q}(w)}}{\mathfrak Q}\right)=+1, \tag{5}
$$
because $(q,-q)_q=1$ and the Hilbert symbol of a unit against $-q$ is its residue character. This expression uses no conjugate of $w$ in the finite-place test. In particular failure of (5) obstructs the explicit norm-$p$ class already at the four-Selmer level.

## The global lifting problem

Write $M=A[2]_\lambda$ for the two-torsion module of the same signed twist $A=g\otimes\chi_D$. The [absolute full two-descent](R2119-an-absolute-full-two-descent-for-every-odd-binary-twist-inert-at-the-exceptional-prime.md) uses a basis $e,f$ over $F$ exchanged by $\tau$; $M$ is the permutation module $\mathrm{Ind}_F^{\mathbf Q}\mathbf F_2$. The selected lifts of $e,f$ to a basis of $A[4]_\lambda$ give on $G_F$ matrices $I+2T$. Their first row has squareclass characters $T_{11}=D\sqrt p,\ T_{12}=\tau(\epsilon\sqrt p)$, and its sum represents $c=\epsilon D$. This last assertion also follows from the full rational kernel class of $e+f$.

Represent the full two-Selmer class $a$ by an $M$-cocycle $z$. Over $G_F$ its coordinates are both $x=\chi_a$, since $\tau(a)/a$ is square in $F$. Its norm character is $\chi_p$. For any lift of the chosen $s$ to $G_{\mathbf Q}$, we can and do take $z(s)=(0,1)$: its coordinates have odd sum and a coboundary interchanges these two possibilities without changing the restriction to $G_F$.

There is a global $A[4]_\lambda$-cocycle $Z$ lifting $z$, without any Selmer assertion at this stage. Indeed the obstruction in $H^2(\mathbf Q,M)$ vanishes locally because $z$ is a full local Kummer class everywhere. By Shapiro and the injectivity of the Brauer group of $F$ into its local Brauer groups it vanishes globally. One can choose representatives with the reduction exactly $z$. On $G_F$ the first coordinate $Y$ of $Z$ is a cocycle in $\mathbf Z/4$ with action by $(-1)^{\chi_c}$ lifting $x$. In fact, on vectors having equal coordinate parities the first row of $I+2T$ acts in the first coordinate as multiplication by $1+2(T_{11}+T_{12})$. The obstruction for this scalar lift, using representatives $0,1$ of the values of $x$, is $x\cup x+\chi_c\cup x$. Its vanishing says exactly that $(a,ac)_F$ is a split quaternion algebra. Thus $ac$ is a norm from $L$.

Start with an exact norm witness $w_0$. Away from $2pRq$ the extension $L/F$ is unramified. At a split prime the two valuations of $w_0$ have the same parity because their sum is zero, and at an inert prime the valuation is zero. The odd class number of $F$ allows multiplication by an element of $F^\times$ removing all common odd parities without introducing odd valuations elsewhere: use a generator of the odd class-number power of each indicated prime ideal. Such multiplication changes the norm only by a square. The signs at the two real embeddings in (2) can now be prescribed by the $F$-units $-1,\epsilon$, because they give all four signatures of $F$. This proves (2).

For the chosen $w$ write $\mathrm Nw=ac m^2$ with $m\in F^\times$. Choose roots $u=\sqrt w,\ v=m\sqrt{ac}/u$; then $v^2$ is the other $F$-conjugate of $w$. The signed permutation action of $G_F$ on the cyclically ordered list $u,v,-u,-v$ has translation parity $x$ and orientation $\chi_c$. Indeed it swaps the two coordinate axes exactly on $\chi_a=-1$, and the product of the two signs is $\chi_{ac}$ by the action on $uv$. The determinant is their product times the permutation sign, namely $\chi_c$. The translation coordinate of this action is consequently a twisted scalar cocycle $Y_w$ lifting $x$. In the event that some chosen roots happen to coincide, use formal signed axes with the signs defined by $g(u)/u$ or $g(u)/v$ and their $v$-analogues; the same multiplication law follows, since the parity deciding the permutation is $\chi_a$. On every decomposition group where $a$ is square, $Y_w/2$ is simply the local squareclass of $w$, with the chosen embedding of $L$.

We can normalize the global lift $Z$ to have first coordinate $Y_w$ on $G_F$. The difference of the two scalar cocycles is twice an ordinary quadratic character of $G_F$, and every such character is the first restriction coordinate of a global $M$-cocycle by Shapiro. Adding twice this $M$-cocycle makes the required adjustment and keeps $z(s)$ unchanged.

## Local corrections and the pairing

At a split rational place (including the fixed real place) where $z$ is locally zero, write $Z(g)=2(C_1(g),C_2(g))$. For $h=sgs^{-1}$ the cocycle conjugation formula gives
$$
              Z(h)=(1-\rho(h))Z(s)+\rho(s)Z(g).
$$
The first coordinate of the first term divided by two is $T_{12}(h)$ because $z(s)=(0,1)$. The second term interchanges the two even coordinates. The first-coordinate normalization therefore gives, on this local decomposition group,
$$
                    C_1=w,\qquad C_2=(s^{-1}w)\epsilon\sqrt p
                                                                    \tag{4}
$$
as quadratic characters. Here conjugating $T_{12}$ back gives $\epsilon\sqrt p$. At the real place (2) makes both corrections zero; $\epsilon\sqrt p$ is totally positive. At good finite places outside $2pRq$ the normalized lift is unramified. Indeed on inertia the two-class is zero, the first coordinate vanishes by (2) and the unramified construction of $Y_w$, and its conjugate coordinate vanishes by the same cocycle identity and unramified four-torsion there.

The genuine one-pole full two-Selmer group has dimension three by the [original distinguished-row computation](R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md). Besides the rational kernel point and the norm-$p$ class $a$, it contains the unique class $\beta$ of isogeny norm $-q$. Indeed the opposite isogeny Selmer group is generated by $p$, exhausted by the rational connecting class, and the full distinguished Cassels row vanishes. At two $-q\equiv1\bmod8$ and the norm is injective on the local full Kummer plane of this odd twist. At $p$ the norm is injective on the local line and $-q$ is square. At every $r\mid R$ the norm of the generator of the local Kummer line is $-1$, a nonsquare, whereas $(-q/r)=1$ by (1). Thus $\beta$ vanishes at all these places. At $q$ its full local Kummer class is precisely $(B_1,B_2)$ by the split row of the absolute descent and the injectivity of its isogeny norm at this pole.

Apply the Cassels–Tate connecting pairing from $0\to M\to A[4]_\lambda\to M\to0$ with the Kummer conditions to $a,\beta$. At $q$ the two-class $a$ is zero, so choose the zero local four-Kummer lift there. The difference from $Z$ divided by two is (4). On the permutation basis the Weil form pairs opposite coordinates, so the local invariant is the product on the left of (3). At the real place $Z$ itself gives the zero lift, the second input vanishes at the other specified bad places, and at the remaining odd good places the unramified lifts and classes give zero invariant. This computes the full pairing without any Frobenius coefficient of the modular system or any eight-torsion input.

Finally, the original point has a true pole $q$, so the nonintegral signed projection gives positive coefficient rank. The image of the four-Selmer group in two-Selmer contains the Kummer image of the rational points, of dimension at least two including torsion. On the three-dimensional two-Selmer group the connecting pairing is alternating with this image as radical. Its rank is even and at most one, hence zero, giving (3). The same dimension argument on the successive images of all $2^n$-Selmer groups gives compatible lifts of every class to all levels, by the higher Cassels–Tate pairings, or by the perfect alternating pairing on the finite quotient of the primary Tate–Shafarevich group by its divisible part. Only the four-Selmer consequence is needed for the displayed symbol.
