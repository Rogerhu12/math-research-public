# A uniform Hessian bound for a transverse sequence of circular hinges and return strips

**Proved.** The following scalar interpolation solves the height problem for an entire alternating sequence of transverse turns and flat returns on the [thin axial helicoid](R940-joining-a-thin-axial-helicoid-to-both-rotating-caps-on-the-true-shell.md). The number of turns can be arbitrarily large. There is room both for actual material width and for replacing the circular bends by genuine saddle strips. We give the interpolation in scaled variables here. The scalar model by itself is not the exact material surface.

## 1. Scaled data

Use Cartesian variables $X,Y$, put
$$
        l=1.35,\qquad a=l/2=.675,\qquad w=.002,
$$
and let $N$ be a sufficiently large integer. The pitch $L$ is close enough to $1/.19$ that $L>5.20$. The particular choice in the application tends to $1/.19$. Use
$$
 f(X)=
 \begin{cases}
    0 & X\le-a,\\
    (X+a)^2/(2l)&-a\le X\le a,\\
    X & X\ge a .
 \end{cases}
$$
In particular $0\le f'\le1$ and its Lipschitz constant is $1/l$. The designated values and gradients are those of the following functions on closed regions. All these regions have interior.

* On the turns $A_j$, $0\le j<N$, prescribe $jX+f(X)$ for $|Y-(j+.5)L|\le w,\ |X|\le a+5w$.
* On the returns $B_i$, $0\le i\le N$, prescribe $iX$. Use the horizontal part $|Y-iL|\le w,\ |X|\le a+5w$. For $i>0$ also use
$$
        a+w\le X\le a+3w,\qquad (i-.5)L-w\le Y\le iL+w .
$$
For $i<N$ also use
$$
       -a-3w\le X\le-a-w,\qquad iL-w\le Y\le(i+.5)L+w .
$$
These are the short upright connections on opposite sides. They overlap the appropriate affine extensions in the turns.
* Extend the first and last horizontal parts to $|X|\le 2C$ and respectively $-2C\le Y\le w$ and $NL-w\le Y\le NL+2C$. Here $C$ can be chosen arbitrarily large after a fixed lower threshold, and $N$ is sufficiently large after $C$.

To describe the outer match choose the smoothed profile $B(q)$ from the thin axial helicoid proof. It vanishes for $q$ in a neighborhood of $(-\infty,0]$, equals $q$ for $q\ge1$, and
$$
        U_-(X,Y)=L^{-1} X|X| B(Y/|X|)
$$
has Hessian norm below $.965$ by that construction for $L$ sufficiently close to $1/.19$. Take the continuous extension at $X=0$, which is $C^{1,1}$ including the origin since this function is homogeneous of degree two with bounded Hessian off zero. Put
$$
          U_+(X,Y)=NX-U_-(X,NL-Y).
$$
On $|X|\le 2C$ use $U_-$ for $Y\le NL/2$ and $U_+$ above it. These agree near the middle with $XY/L$. Denote the resulting reference by $U_0$ and add its values and gradients to our prescription on
$$
                        C\le |X|\le 2C,\qquad -2C\le Y\le NL+2C .
$$
On the overlaps with the extended end parts the prescription agrees exactly since $C$ is large. These formulas include the normalization that the two end planes have slopes zero and $N$, respectively.

**Claim.** There exists a scalar $C^{1,1}$ function $U$ on the plane with all these jets and $\operatorname{Lip}(\nabla U)\le .98$. On $|X|\le 2C$, $-2C\le Y\le NL+2C$, the function $U-XY/L$ is bounded in value and first derivatives by a constant depending on $C$ but independent of $N$. All the conclusions scale by multiplying $U$ by any number in $[-1,1]$.

## 2. The exact pair test

For values $z_i$ and gradients $g_i$ at points $P_i$, a necessary and sufficient condition for extension with Hessian norm at most $K$ is
$$
 K^2|\Delta P|^2\ \ge\
       |\Delta g|^2+2K\big|2\Delta z-(g_i+g_j)\cdot\Delta P\big| .       \tag{1}
$$
Here differences have the same orientation. For clarity, add $K|P|^2/2$ to the jets to give values $v_i$ and gradients $q_i$. The required function after addition is convex with Hessian bounded above by $2K I$. Each affine support must lie below every upper quadratic
$$
                  v_i+q_i\cdot(P-P_i)+K|P-P_i|^2 .
$$
Minimizing the difference gives the two signs of (1). Conversely take the convex envelope of the infimum of the upper quadratics. Every prescribed support is below this envelope, and equality with the prescribed value holds at each point. Its centered second difference at increment $h$ lies between zero and $2K|h|^2$: for the upper bound take an arbitrarily close convex combination defining the envelope and translate all its points by $\pm h$, using the same quadratics. The envelope is finite since it is bounded below by a support and above by any one quadratic. The second difference bounds imply the two Hessian bounds in distributions and a $C^{1,1}$ representative, for instance by local convolution. All supporting gradients therefore agree with the prescribed gradients. Subtracting the quadratic proves sufficiency. The condition is unchanged by adding an affine function to the original jets.

## 3. All pairs between the turns and returns

First use $K=.95$. Two points in a single turn or in a single return satisfy (1) by the whole-plane formulas there. A point in $A_j$ paired with the adjacent upright strip in $B_j$ on the left or $B_{j+1}$ on the right also uses the very same extended turn function, even when the heights differ.

Here are the other comparisons. For a point with value $z$, slope $g$ in the $X$ direction and zero $Y$ derivative, compared with an arbitrary point of the plane of height $iX$, a sufficient condition is
$$
          |\Delta Y|^2\ge
         \frac{2(i-g)^2}{K^2}+\frac{4|iX-z|}{K}.                         \tag{2}
$$
Indeed maximize the two signs of the right side of (1) minus $K^2|\Delta X|^2$ over $\Delta X$.

* For $A_j$ against $B_i$ with $i=j$ or $j+1$, outside the already treated upright case the vertical distance is at least $L/2-2w$. The right side of (2) is at most $2/K^2+4(.70)/K<5.17$ since $|X|\le a+5w<.70$ and $|f|,|X-f|\le .70$ there. The available squared distance exceeds $6.73$.
* For the other $A_j,B_i$ let $m$ be the distance of $i$ from $\{j,j+1\}$, at least one. The right side of (2) is at most $2(m+1)^2/K^2+4(.70)(m+1)/K<15m^2$, with vertical distance at least $mL-2w$.
* For two turns with index distance $m\ge1$, $|\Delta g|\le m+1$. The absolute expression inside (1) is at most $1.4(m+1)$. Indeed the affine slope difference contributes $m|X_i+X_j|$ and the residual for $f$ is at most $|\Delta X|$, since the secant slope is between the two endpoint slopes in $[0,1]$. The vertical distance is at least $mL-2w$, more than sufficient.
* For different returns with index distance $m$, if at least one point is in $|X|\le.70$, (2) requires at most $2m^2/K^2+4(.70)m/K<5.17m^2$. For $m\ge2$ use the distance $(m-1)L-2w\ge m(L/2-2w)$. For $m=1$ the only case closer than $L/2-2w$ is the pair of approaching upright strips. Then $|\Delta X|\ge 2a$ and $|X_i+X_j|\le2w$, so (1) follows from $K^2(2a)^2>1+4Kw$. When neither point is in $|X|\le.70$ the returns must be the two extended ends. Their vertical distance is $NL-2w$ or larger, so (1) holds for sufficiently large $N$ at fixed $C$, directly using $|\Delta g|=N$ and $|X_i+X_j|\le 4C$.

These estimates have strict room. They also show why the sideways returns are at the middle of the gap between successive turns and why they go past the ends of the active bends before changing rows.

## 4. The ends and outer match

On the rectangle of the claim, $U_0$ satisfies (1) with $K_0=.97$ for all sufficiently large $N$ at fixed $C$. Indeed for two points in the same half one has a whole-plane conical extension with bound $.965$. For opposite halves where both formulas are the central bilinear function one uses that whole-plane function. Otherwise one point is within the horizontal-size range $Y\le 2C$ or $Y\ge NL-2C$ at an end. The two points then have separation at least $NL/2-2C$. Compare with $XY/L$ on the whole plane. The perturbation of the jets in value and gradient is bounded by a constant depending on $C$. A change bounded by such a constant costs at most $O_C(1+|\Delta P|)$ on the right of (1), because the original gradient difference is at most a constant times $|\Delta P|$. The strict margin is quadratic in separation. In detail, increasing a bound $k$ in (1) to $K>k$ adds slack at least $K(K-k)|\Delta P|^2$ by using (1) at $k$.

Now the prescribed interior jets differ from those of $U_0$ by a uniformly bounded amount **independent of $C,N$**, and only for bounded $|X|$. For the turns and ordinary returns this follows by subtracting $XY/L$ and using the bounded distances from their own rows and the bounded transverse sizes. The cone corrections on such bounded transverse sizes are bounded as well. For the extended horizontal ends the only possible discrepancy is within $w$ of the end value of $Y$ and at $|X|$ bounded by $w$ divided by the positive flat-profile margin. Thus a changed jet and a prescribed outer jet are separated by at least $C-O(1)$. The same linear-cost and quadratic-slack comparison, now increasing $.97$ to $.98$, gives (1) between all such pairs for sufficiently large $C$. The preceding section handled all pairs of interior jets. This proves the existence claim.

The uniform bounds on $U-XY/L$ follow by comparison to a prescribed outer point at the same height, using the Lipschitz gradient and the first-order Taylor estimate over length at most $4C$. In particular the large individual slopes of order $N$ pose no difficulty after subtracting the bilinear part.

One can smooth between prescribed open regions by convolution at an arbitrarily small fixed scaled radius. With a symmetric kernel this changes values by $O(\rho^2)$ and gradients by $O(\rho)$ for radius $\rho$, without increasing the Hessian norm. Thus even after shrinking the open regions slightly to leave positive-width collars, the remaining margin can absorb derivatives of fixed cutoffs when installing true patches close in first jets and having their own strict Hessian bounds. The application must check those first jets and bounds on actual material maps.
