# Two fixed multivariate diagonals in residue characteristic for the original ordinary angular test

Let $E_0:Y^2=X^3+1/4$ with the transferred markings of $E:y^2=x^3+225$. For the fixed positive $r^6=900$ put $i_r(X,Y)=(r^2X,r^3Y)$. On $E$ take the original $G(z)=\sum_A w_A Z(z+A)$, indexed by the complete primitive conductor-$M$ orbit and its sixth-root rotations with $M=90$ and $w_{vA}=v/6$. Write $G^\circ=r^{-1}i_r^*G$ and fix the algebraic germ $f(P)=G^\circ([M]^{-1}P)$ at the origin. It is independent of the study prime.

Use $u=X^{-1/2}=z+O(z^7)$, $d(t)=(1+t/4)^{-1/2}=\sum d_it^i$, and $V(t)=\sum d_i t^i/(6i+1)$. Thus $z=uV(u^6)$ and $dz=d(u^6)\,du$. Write $P(u)$ for the formal point. For $j=2,3$ let
$$
          A_j(u_0,\ldots,u_j)=f(P(u_0)+\cdots+P(u_j)).
$$
In variable $u_i$, $1\le i\le j$, define $Q_i H=H-u_i[u_i^1]H$, keeping all other variables free. Form the two characteristic-zero germs
$$
 N_j=d(u_0^6)V(u_0^6)^j
       \prod_{i=1}^j\frac{d(u_i^6)}{V(u_i^6)}
                      \,(Q_1\cdots Q_j A_j).                         \tag{1}
$$
For every sufficiently large good ordinary $p$ the two coefficients
$$
               n_j(p)=[u_0^{p-1-j}u_1^p\cdots u_j^p]N_j
$$
are integral at the marking. For the original complete trivial-tame Iwasawa measure,
$$
              C_p(X)\in(p,X^4)\quad\Longleftrightarrow\quad
                          n_2(p)=n_3(p)=0\bmod p.                    \tag{2}
$$
A nonzero entry implies finiteness of the usual primary group at that prime by the original ordinary comparison. Both germs in (1) involve only the fixed addition law, the actual old function and the fixed one-variable Abel integral and its reciprocal.

## One fixed physical function in the residual derivative

Let $D=d/dz$, $\beta=\bar\pi_0$, $a=\pi_0+\bar\pi_0$ on the normalized model. The function surviving [the complete old power-sum calculation, (4)](2026-12-09-an-elliptic-residue-identity-for-all-powers-of-the-ordinary-etale-division-logarithm.md) is $G_0(z)=\sum_B r_B\Psi_{\beta B}(z)$. It agrees with $f$ up to a sixth-root scalar with sign and an additive constant. Indeed the old pairing is $e_M(A,B)=\exp(M(A\bar B-\bar A B)/A_\Lambda)$. The residue of $\sum_Aw_A\Psi_A(Mz)$ at $B$ is $r_B=M^{-1}\sum_Aw_Ae_M(A,B)$. These residues are unchanged on pulling the original function and differential together onto $E_0$. The residue of $G_0(Mz)$ at $C$ is therefore
$$
             M^{-2}\sum_{A,B} w_Ae_M(A,B)e_M(\beta B,C)
                            =w_{\bar\beta C}.
$$
This uses the perfect pairing on the entire $E_0[M]$ and the adjoint $\bar\beta=\pi_0$. On the support $w_{\pi_0 C}=\eta(\pi_0)^{-1} w_C$ for the full finite character of $E$; extend the weights by zero off their support. The residue of $G^\circ$ is $w_{-C}=-w_C$. Thus $G_0(Mz)+\eta(\pi_0)^{-1}G^\circ(z)$ is constant. The scalar relating the two germs is a unit, and all derivatives used below annihilate the additive constant.

## A residue-field operator with integral coefficients

The Hasse invariant gives $D^p=aD\bmod p$ on the integral formal elliptic germ ring. Put $\mathcal B=(D^p-aD)/p$, an integral operator descending to its residue ring. At a formal point $P$ write $h(u)=g(P+P(u))$ for any integral germ. Then $\mathcal B\equiv\mathcal L_p+c_pD$ with a common scalar $c_p$, where
$$
 \mathcal L_p g(P)=[u^p]\left(\log V(u^6)
                \big(u\partial_u h-u Dg(P)\big)-h\right).            \tag{3}
$$
In fact $[z^p]u(z)^i=(i/p)[u^{p-i}]V(u^6)^{-p}$ by Lagrange inversion. For $1<i<p$ the needed degree is below $p-1$, so $V$ is integral there and $V^{-p}\equiv1-p\log V\bmod p^2$ through that degree. In that calculation the log and exponential denominator indices are smaller than $p$. Multiplication by $(p-1)!\equiv-1\bmod p$ gives exactly the contribution of $u\partial_u h$ in (3). The term $i=p$ gives $-[u^p]h$, and the constant has zero contribution. For $i=1$ the Hasse congruence makes the coefficient integral after the subtraction in $\mathcal B$: one may apply the operator at the origin to the algebraic parameter itself to check this coefficient. Its contribution for general $P$ is a common scalar times $Dg(P)=[u^1]h$. The same calculation is valid with independent formal parameters in the coefficient ring.

The logarithm can be removed exactly in this coefficient. Write $\tilde h=h-uDg(P)$. Its linear coefficient is zero. The only possible nonintegral term of $\log V(u^6)$ up to degree $p$ is at $p-1$. Hence $[u^p](\tilde h\log V)$ is integral even when its constant factor $\tilde h(0)$ is a unit. Taking $[u^p]$ of $u\partial_u(\tilde h\log V)$ gives zero modulo $p$. Since $1+u\partial_u\log V=d(u^6)/V(u^6)$, integration by parts in (3) yields
$$
        \mathcal L_p g(P)=
           -[u^p]\frac{d(u^6)}{V(u^6)}(h-uDg(P))\pmod p .           \tag{4}
$$
Only this coefficient needs to be integral. The $u^{p-1}$ coefficient of the reciprocal factor can lose one digit, and the subtraction retains all other rows of the actual addition germ.

## The two lower zeros and the fixed diagonals

Use $L=(\beta^{p-1}/a)D^{p-1}$ as in the power-sum calculation. The reduction of the integral operator $D(1-L)/p$ is a nonzero multiple of $\mathcal L_p$ plus a scalar multiple of $D$, because $\beta^{p-1}=1\bmod p$. These operators commute: $\mathcal B$ commutes with $D$ and their residues are related by (3). Consequently for $j=0,1,2,3$ the expression $D^{p-1-j}(D(1-L)/p)^j f(O)$ is a triangular combination of $D^{p-1-i}\mathcal L_p^i f(O)$, $0\le i\le j$, and the diagonal coefficient is a unit. The complete residue calculation cited above applies also at $j=0,1$ with the same proof and greater surplus precision. The actual zeroth and first moments vanish by the unconditional rank-two zero. Thus the lowest two entries of the triangular system are zero modulo $p$. The simultaneous quadratic and cubic vanishing is unchanged by the scalar shift. In particular in the cubic row the possible quadratic term is retained until the quadratic test vanishes.

Finally for $n=p-1-j$, $j=2,3$, the coefficient change gives
$$
 \frac{D^n g(O)}{n!}=[u^n]g(P(u))d(u^6)V(u^6)^{-n-1}
        \equiv [u^n]g(P(u))d(u^6)V(u^6)^j\bmod p .
$$
Here $n<p-1$, so $V$ is integral and $V^p$ is one through degree $n$. Iterating (4) in independent variables on the actual group addition gives $D^{p-1-j}\mathcal L_p^j f(O)=(-1)^j(p-1-j)!\,n_j(p)\bmod p$. Each $Q_i$ deletes the full linear row before multiplication by the reciprocal in that variable, so the indicated multivariate coefficient is integral. The final factorial is a unit. This proves (2).

The factor $d(u^6)\,du/(uV(u^6))$ in the coefficient residue is the pullback of $\nu/z$ along the formal Abel logarithm. Formula (2) neither supplies a rational diagonal presentation nor identifies these two entries at $O$ with the entire $p$-curvature of a fixed algebraic connection. Establishing nonvanishing of either diagonal on infinitely many ordinary primes remains open.
