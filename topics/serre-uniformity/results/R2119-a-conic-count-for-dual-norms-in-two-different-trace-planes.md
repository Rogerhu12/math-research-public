# A conic count for dual norms in two different trace planes

**Lemma (proved).** Let $K$ be imaginary quadratic of absolute discriminant $D\to\infty$. Let $J$ be a primitive integral ideal of nonsquare norm $L\ll\sqrt D$, where primitive means indivisible by any rational integer $>1$. Suppose
$$
       (P,2DL)=1,\qquad D^{2/5}\le P\le D^{1/2+o(1)}.
$$
Fix positive integers $r,s\le D^{o(1)}$ and one residue of $\gamma$ in $\mathcal O_K/P\mathcal O_K$. Count triples of positive integers $x,y\le D^{1+o(1)}$ and $\gamma\in J$ such that
$$
       x\equiv Dr^2,\qquad y\equiv Ds^2\pmod P,\qquad
       N\gamma=Lxy.                                                \tag{1}
$$
The number is at most
$$
       D^{o(1)}\left(1+\frac{\sqrt{DL}}{P}\right)
                  \left(1+\frac{D}{P^{3/2}L^{1/4}}\right).            \tag{2}
$$
Here and below the subpower estimates hold uniformly with the prescribed subpower losses in the hypotheses. The modulus may be composite and need not be coprime to $rs$.

## 1. Keeping the ideal divisibility

Write $2\gamma=A+B\sqrt{-D}$ with $A,B\in\mathbf Z$. Both residues are prescribed modulo $P$, and
$$
                 A^2+DB^2=4Lxy.
$$
Thus $|B|\le D^{1/2+o(1)}\sqrt L$, giving the first factor in (2). Fix $B$. Since $J$ is primitive, $J\cap\mathbf Z=L\mathbf Z$: at a split prime only one of the primes above it occurs, at a ramified prime the exponent is at most one, and inert primes do not occur. Consequently all admissible $A$ differ by multiples of $2L$, and hence of $PL$. The factor $L$ in this spacing will be used before counting conics.

If there is a solution choose one as reference $(x_*,y_*,A_*)$ for this $B$, and write
$$
          x=x_*+Pk,\qquad y=y_*+Pl,\qquad A=A_*+PL a.
$$
Then $|k|,|l|\le D^{1+o(1)}/P$ and $|a|\le D^{1+o(1)}/(P\sqrt L)$. Subtract the norm equations, divide by $2PL$ and reduce modulo $P$ to obtain
$$
                     2D(s^2k+r^2 l)\equiv A_* a\pmod P.            \tag{3}
$$

## 2. Weighted approximation and the conic

Set $U=\lfloor P^{1/2}L^{-1/4}\rfloor$, which tends to infinity. By the elementary Dirichlet pigeonhole argument on the multiples of $A_*/(2D)$ modulo $P$ choose
$$
        1\le u\le U,\qquad |v|\ll P/U,\qquad 2Dv\equiv A_*u\pmod P .
$$
There is no coprimality requirement on $u$. By (3) the integer $u(s^2k+r^2l)-va$ is divisible by $P$ and has size at most $D^{1+o(1)}/(P^{1/2}L^{1/4})$. Thus the number of values it can take is bounded by the second factor of (2) with subpower loss.

Fix one value, and put
$$
            X=s^2x+r^2y,\quad w=s^2x-r^2y,\quad R=rs .
$$
Then $LuX-vA=T$ for a fixed integer $T$. Elimination of $X$ gives, with $\Delta=v^2-LR^2u^2\ne0$ by nonsquareness,
$$
  (\Delta A+vT)^2-\Delta(Lu w)^2
                      = LR^2u^2(T^2+\Delta DB^2).                  \tag{4}
$$
Indeed $X^2-w^2=R^2(A^2+DB^2)/L$. All quantities in (4) have polynomial size in $D$.

If the right side is nonzero there are at most $D^{o(1)}$ solutions. For square $\Delta>0$ factor the difference of squares and use the divisor bound. Otherwise use the algebraic integer $\Delta A+vT+Lu w\sqrt\Delta$ in the maximal order of the quadratic field. Its ideal has prescribed absolute norm and hence at most a divisor bound many possibilities. For each ideal the generators in the polynomial box differ by at most $O(\log D)$ possible units: imaginary units have bounded order, and in the real case both embeddings are bounded above and below by fixed powers of $D$ in absolute value by the nonzero integral norm. The absolute value of a real quadratic unit larger than one is at least the golden ratio. The two integral coordinates in (4) determine $A,w$ and then $X,x,y$ uniquely.

## 3. Degenerate fibres

If the right side vanishes and $\Delta<0$, both coordinates on the left vanish, giving at most one possibility. If $\Delta>0$ we must have $B=T=0$. Then $A\ne0$ by positivity in (1), and (4) gives
$$
                    \sqrt\Delta\, A=\pm Lu w .
$$
Thus $\sqrt\Delta$ is a positive integer. Since $P\mid w$ and
$$
          A^2\equiv 4LD^2 r^2s^2\pmod P,
$$
we have $(A,P)\le r^2s^2$ and $P/(A,P)$ divides $\sqrt\Delta$. This contradicts
$$
           \sqrt\Delta\le |v|\ll P^{1/2}L^{1/4}
                      =o(P/D^{o(1)})
$$
with any prescribed subpower loss, since $L\ll D^{1/2}$ and $P\ge D^{2/5}$. This deals also with large prime powers in $P$ where a trace denominator could be divisible by the underlying prime. Multiplying the counts proves (2).
