# The coefficient bound in the mixed-usual corestriction theorem

**已证明。** Use the same original $n=p^m$ two-block field $U/K$, the two cyclic generators $s,t$ of order $n$, and $C_0=U^{\langle t\rangle}$. Set $x=s-1$, $y=t-1$. The conclusion of [the lossless low-jet theorem](R1084-lossless-low-jets-of-every-original-mixed-usual-class.md) that $\operatorname{cor}_{U/K}a=0$ when $xy\,a$ is usual uses coefficients $E[n]$. It also gives this vanishing after coefficient reduction to any $p^b$ with $b\le m$ for a class known to satisfy the theorem at level $n$. The same direct proof works at a fixed lower coefficient depth with the original compatible protected tests there. Universal vanishing at depth $p^B$, $B>m$, is false for the actual original tower.

Indeed let $v_0$ be the genuine compact Selmer generator of $C_0/K$, with $\operatorname{cor}_{C_0/K}v_0=X_1$ up to the fixed unit normalization, as in [the original first-axis lattice](R1084-the-original-one-sided-integrated-axis-and-full-point-lattice.md). Its reduction $v_{0,B}$ at $p^B$ is a finite usual Selmer class. Set $a_B=\operatorname{res}_{U/C_0}v_{0,B}$ on $E[p^B]$. Then $y a_B=0$ already, while
$$
              \operatorname{cor}_{U/K}a_B
                 =p^m\, \operatorname{cor}_{C_0/K}v_{0,B}
                 =p^m X_{1,B}.
$$
The protected lift has primitive Tate--Shafarevich image; the displayed class has exact order $p^{B-m}$ when $B>m$. The equality is the ordinary restriction--corestriction from degree $p^m$ followed by the actual first-axis norm. It does not assert that $v_0$ is a Mordell--Weil point over $C_0$ or over the full ring field. Its augmentation-ideal multiples used in the first-axis argument are genuine point coordinates.

There are two visible arithmetic reasons for the change of precision. On a full cyclic coordinate the constant binomial sum is $n$, so a local row constant along that coordinate contributes $n$ times its row value. It no longer disappears modulo $p^B$. Also a first-order substitution $s\mapsto1+X$ modulo $X^2$ must respect $(1+X)^n=1$, which at this coefficient depth imposes $nX=0$. In fact the augmentation ideal of $(\mathbf Z/p^B)[C_n^2]$ satisfies
$$
                  I/I^2 \cong
                 \bigl(\mathbf Z/p^{\min(B,m)}\bigr)^2.
$$
This follows directly by reducing the two group relations modulo $I^2$; they give $nx=ny=0$, and the map to the square-zero algebra on these two torsion generators gives the converse. Consequently an integral singular-matrix calculation returning $n$ times one protected class is compatible with the genuine tower.

The counterexample tests the unrestricted mixed-usual corestriction assertion. Membership in a separate global module prescribing zero on specific old Frobenius lifts requires its own local verification, especially at the earlier primes on an unfrozen axis. No such verification for the entire compact generator is implied by this example.