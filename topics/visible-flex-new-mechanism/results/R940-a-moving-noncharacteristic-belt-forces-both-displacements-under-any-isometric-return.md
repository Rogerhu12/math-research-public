# A moving negative-curvature belt forces both displacements under a change of the return

**Proved.** There is a smooth movie of a closed embedded torus with
$$
  D_0<2.625,\quad \inf_t\operatorname{reach}>.263,\quad
       \delta_{\rm mat}>.89,\quad\delta_{\rm E}>0
$$
having an exactly isometric open belt of **strictly negative** Gauss curvature all the way around it. The belt changes physically even locally along the movie in the sense that no two sufficiently close whole belts can be placed on top of one another. Its actual first form on $|v|<\epsilon$, $s\bmod 2\pi$ is
$$
 g=dv^2+f(v)^2ds^2,\qquad f''=(.94+v)f,\qquad f(0)=1,\qquad f'(0)=.95 .       \tag{1}
$$
The construction works with the same belt geometry on both sides of its central circle. In **any** closed exact isometric extension with the same bounds on initial diameter and reach, there are times arbitrarily close to the final time with simultaneous
$$
                  \delta_{\rm mat}>.794,\qquad \delta_{\rm E}>0.
$$
No prescribed return or registration on it is needed in this assertion. The extension by round tubes below has a large metric error off the belt. This proves feasibility of these boundary data with the geometric constraints and leaves the common metric on a new return to be found.

## A tilted frame with a noncharacteristic transverse direction

Use $P=\pi/2$, $\alpha=.95$, $R=.267$. On $[0,P]$ choose $\psi>0$ as specified below. Integrate
$$
 G'=T,\quad T'=-G+\kappa N,\quad N'=-\kappa T,\qquad
 \kappa=(\alpha-\cos\psi)/\sin\psi
$$
from a positively oriented orthonormal triple and enforce $T(0)\cdot T(P)=0$. Orient $T(0)=e_x$, $T(P)=-e_y$. Then $G(0)=(0,m,C)$, $G(P)=(x,0,Z)$. Reflect at the two ends in $x=0$ and $y=0$, reversing the parameter. With $\psi$ even at both ends these are the continuations of the frame equations, $G,N$ reflecting as vectors and $T$ with an additional minus sign. They close after four quadrants. Put
$$
 \begin{aligned}
 U&=\cos\psi\,G-\sin\psi\,N,\qquad n=\sin\psi\,G+\cos\psi\,N,\\
 k&=(1-\alpha\cos\psi)/\sin\psi,\qquad h=-\psi',\\
 U'&=\alpha T+h n,\qquad n'=k T-h U,\qquad T'=-\alpha U-k n .
 \end{aligned}                                                        \tag{2}
$$

Here are strict bounds used throughout. The numerical proof and script are below. Define $Y=G+Rn$, $V=|Y'|$, and $\gamma$ by
$$
              V(\cos\gamma,\sin\gamma)=(1+Rk,-Rh).
$$
Thus $Y'/V=\cos\gamma\,T+\sin\gamma\,U$ and its curvature is
$$
        L_Y=V^{-1}\sqrt{(\gamma'-\alpha)^2+(-k\cos\gamma+h\sin\gamma)^2}.
$$
The required bounds are
$$
 \begin{split}
  &.31<k<3.35,\qquad
  \left\|\begin{pmatrix}k&-h\\-h&(h^2-.94)/k\end{pmatrix}\right\|<3.36,
       \qquad L_Y<1.85,\qquad V<1.9,\\
  &\operatorname{diam}Y<2.089,\qquad
    |Y(s)-Y(q)|>1.09\quad\text{if the shorter arc length is at least } .54\pi,\\
  &.350<m<.352,\quad .994<x<.997,\quad
       -.533<U_y(0)<-.529,\quad U_x(P)>.992,\\
  &.846<n_y(0)<.849,\qquad .108<n_x(P)<.111,\quad
                 k(0)<.54,\quad k(P)>3.33 .                           \tag{3}
 \end{split}
$$

## Analytic profiles and a physical parameter

Start with $H\in[.91872,.91878]$, $l=.015$, $w=1.25$, $r=.26$, $z=(s-P+.27+w)/w$ and $\psi=l+(H-l)(1-F(z))$, where
$$
 F(z)=
 \begin{cases}
 0& z\le0,\\
 z^2/(2r(1-r))&0\le z\le r,\\
 (z-r/2)/(1-r)&r\le z\le 1-r,\\
 1-(1-z)^2/(2r(1-r))&1-r\le z\le1,\\
 1&1\le z .
 \end{cases}
$$
The shooting signs at the two heights are strictly negative and positive. The bounds in (3) hold at any root, using both one-sided second derivatives. We may smooth the even periodic function by the circle heat kernel at a sufficiently short fixed positive time. The signs persist. The bounds involving only first derivatives have strict slack uniformly by compactness. For the curvature of $Y$, the second derivative of $\psi$ after smoothing is locally within $o(1)$ of the convex hull of the limiting values near each point. Its coefficient in $\gamma'$ depends continuously on the first jet and $L_Y$ is convex in $\gamma'$. This gives the same strict conclusions. For the arc test use the slack in the length cutoff given below.

Choose one root after smoothing. The profile is analytic and strictly decreasing inside the quadrant with nondegenerate endpoint extrema. Indeed its derivative solves the heat equation with zero endpoint values and initially nonpositive, nonzero data. The strong maximum principle and the endpoint boundary derivative lemma apply. We vary the profile by
$$
       \psi_\tau=\psi+\tau+\lambda(\tau)\cos^2 s\,\exp(B(\cos 2s-1)).
$$
For large fixed $B$ the derivative of the shooting function in $\lambda$ is nonzero. An infinitesimal change of $\kappa$ at $s$ rotates the later frame about $G(s)$, giving the weight $(T(P)\times T(0))\cdot G(s)$ in the shot. This is $C>0$ at zero, and $\partial_\psi\kappa=k/\sin\psi>0$. The positive weight near zero dominates the exponentially small tail of the test function. Thus there is an analytic $\lambda(\tau)$ through zero preserving closure. All strict bounds persist, and the minimum of $\psi_\tau$ at $P$ increases exactly by $\tau$. Since $d k/d\psi=\kappa/\sin\psi$ changes sign once from negative to positive, $\max_s k_\tau(s)=k_\tau(P)$ is strictly decreasing. Use $\tau=t\eta$, $0\le t\le1$, for sufficiently small fixed $\eta>0$.

## Genuine isometries on a uniform annulus

Write $E=X_s/f$, $W=X_v$, and use the differential of the chosen normal for the shape matrix $(a,b;b,c)$ in $E,W$. Prescribe $X=G$, $(E,W,n)=(T,U,n)$ and $(a,b)=(k,-h)$ at $v=0$. The equations are
$$
 \begin{gathered}
 c=(b^2-.94-v)/a,\qquad (fa)_v=b_s+f'c,\qquad
              (fb)_v=c_s-f'b,\\
 E_s=-f' W-fa n,\quad W_s=f'E-fb n,\quad n_s=fa E+fb W,\\
 E_v=-b n,\quad W_v=-c n,\quad n_v=b E+c W .
 \end{gathered}                                                        \tag{4}
$$
The first line is in Cauchy–Kowalevski form since $a>.31$ initially. The analytic solutions including the small physical parameter glue by uniqueness on a uniform neighborhood of the compact circle. The two frame equations commute by substitution of the first line and (1). Integrate in $v$ from the periodic initial frame. The $s$ equations therefore hold, and $X_v=W$ preserves $X_s=f E$. This gives a periodic realization of (1) on a strip of positive width. Compose its angular argument with $s\mapsto s+tP$. This leaves (1) exactly unchanged.

## Closure with reach and the two displacements

The spine $Y$ has reach at least $.54$. First it is embedded. For a shorter arc of length $0<d<.54\pi$ the chord has projection at least $.54\sin(d/.54)>0$ on the starting unit tangent, by integrating the turning bound. Longer pairs obey (3). For clarity, consider the minimum over distinct ordered pairs of
$$
         |z|^2/(2|\Pi^\perp z|),\qquad z=Y(q)-Y(s)
$$
where projection is onto the normal plane at $s$ and a zero denominator gives infinity. The diagonal lower limit is at least $1/1.85$. If the infimum is below $.54$, it is attained. Differentiate at the minimizing pair in starting arclength. With $u=\Pi^\perp z/|\Pi^\perp z|$ and $D$ the quotient, this gives
$$
        (z\cdot Y_{\rm unit}')(1-D\,u\cdot Y_{\rm arc}'')=0 .
$$
Here the two derivatives mean unit tangent and arclength acceleration. The second factor is positive. Hence $D=|z|/2$, the chord is normal at the start and this contradicts the short projection or long chord bound. The quotient bound ensures unique projection along normal radii less than $.54$ by expanding squared distances.

Take the embedded round tube
$$
     B(s,\phi)=Y(s)+R(-n\cos\phi+Q\sin\phi),\qquad
                   Q=\cos\gamma\,U-\sin\gamma\,T .
$$
Its normal map is one-to-one to distance $R$ on either side since $2R<.54$, so its reach is at least $R$. It contains $G$ at $\phi=0$ and is tangent there to (4). On a collar of zero choose smooth coordinates $(s,v)$ on the tube such that $B_v=U$ there, keeping $B_s=T$. For example at zero take coordinate rates $(\sin\gamma/\cos\gamma,1/(R\cos\gamma))$ in $(s,\phi)$ and use a smooth field realizing them. Extend to a torus parametrization equal to the original outside $|\phi|<1/2$ in the original labels, with $v=R\phi$ in the domain. One explicit way is to realize the prescribed upper triangular differential fixing the first basis vector by a flow. Its logarithm exists with real entries since the other diagonal element is positive. Apply this matrix to the column $(0,\phi)$ in the coordinate vector field and cut the field off outside $|\phi|<1/2$. The time-one flow has the required differential. All choices can be made smooth in time.

In these coordinates replace $B$ by $B+\chi(v)(X-B)$ before applying the common angular shift $tP$. Take $\chi=1$ near zero, zero past a small width $d$, between zero and one elsewhere, with
$$
                 |v\chi'|+|v^2\chi''|=o(1)
$$
as $d\to0$, using a fixed smooth transition on the logarithmic interval from $d^2$ to $d$ in $|v|$. The difference has zero first jet on the rim, so the new map is uniformly $C^1$ close to $B$ and its second derivatives are convex combinations up to $o(1)$. The normal and first form converge there to the common ones on the rim. By (3), all principal norms are bounded by $1/.267+o(1)$, uniformly in time.

This gives smooth closed embeddings with reach $>.263$ for all sufficiently small fixed $d$. Indeed embedding follows by uniform local projection and compactness away from the diagonal. For separated pairs the normal chord inequality at radius $.263$ has strict slack on the original tubes. For pairs collapsing together, parametrize locally as graphs on the tangent plane of the first point, with gradients $o(1)$ along the joining projected segment, by uniform $C^1$ convergence. The graph Hessian has norm at most $1/.267+o(1)$ on that segment, by the curvature bound. Taylor's inequality gives the same strict normal chord inequality, even with a slightly larger radius. Diameter stays below $2.625$ by (3) and $2R=.534$.

At $\phi=1$ the opposite labels $P,3P$ go from a half chord in the $x$ direction to one in the $y$ direction. The latter coordinate is positive by (3). Since $Q=U$ at the axes, the loss of half length exceeds
$$
             .642+.267(1.521\sin 1-.741(1-\cos 1))>.89 .
$$
Any rigid placement incurs at least this much material displacement. At $\phi=\pi$ the angular speed at an axis is $1+2Rk$. Its extreme-time ratio at the same label exceeds $2.15$. Thus on the given labels any fixed comparison metric incurs relative error greater than $.64$ on this physical return.

For a new exact return continue instead the two outgoing $v$ geodesics at $s=P,3P$ from the central circle up to length $.2$ in the **common metric**. Even with only $C^2$ embeddings, geodesics exist and can be continued by compactness and constant speed, and one common choice suffices. In space each acceleration is normal with norm at most $1/.263$. Each new point deviates from its extrapolated tangent by at most $.2^2/(2\cdot.263)$. The terminal extrapolated half chord $m+.2U_y(0)$ is positive. Thus at the final time the loss of half length exceeds
$$
                 .642+.2(1.521)-.2^2/.263>.794>.3(2.625).             \tag{5}
$$
The bound persists near this time by continuity.

Finally, within any one congruence class of the whole images there are at most countably many times, for either return. To see this, place the belts in one fixed image by congruences. In the interior of each belt $K=-.94-v$ strictly identifies $v$. Two such placements sufficiently close as maps on a compact subbelt about zero would have one central circle contained in the other open belt. By the identified value of $K$ the circles coincide, and then the maximum absolute normal curvature along their common tangent must agree. This contradicts the strict change in $\max k_\tau$. More explicitly, for each fixed placement the compact central circle has positive distance in the fixed embedded surface from the complement of its open belt. Hence the placed central-circle maps are a discrete subset of the separable space of continuous circle maps to $\mathbb R^3$. This proves the countability assertion. A noncongruent pair of compact surfaces has strictly positive rigid Hausdorff distance by compactness of the orthogonal group and boundedness of relevant translations. This gives simultaneous image and material tests arbitrarily near the end. For the actual tubes one can also take the last time: choose $\eta$ small enough that all physical, unshifted images are close to the initial one. A sequence of congruences as $\eta\downarrow0$ would have a subsequence converging to an initial symmetry. Compose with its inverse. Now the placed final rim lies in the initial open belt and the same contradiction applies. The collar widths can be fixed uniformly before choosing this last small parameter.

## Bounds for the one-dimensional input

Run the JavaScript below in binary64, e.g. with Node. All tests precede smoothing. The interval loop encloses both sides of each join and the whole height interval. It uses
$$
  k'=-h\kappa/\sin\psi,\qquad
  \gamma'=R(Rh k'-(1+Rk)h')/V^2 .
$$
It gives $.3121<k<3.341$, $|\kappa|<3.327$, both absolute height derivatives of $\kappa,k$ below $.94$, shape norm below $3.341$, $V<1.893$ and $L_Y<1.836$. The endpoint bounds on $k$ in (3) also follow directly by substituting the height interval and $.015$ in the two constant zones. For interval arithmetic each primitive endpoint is padded by $10^{-11}$, including the cell endpoints. Input expressions for the split points and constants before padding have absolute error below $10^{-13}$ by the displayed operations. All padded arguments have magnitude below 2000, so one rounded operation costs less than $5\cdot10^{-13}$. For the square roots the residual check, with $y>.05$ and $y<20$, gives error below $3\cdot10^{-12}$. The monotone trigonometric endpoint evaluations have absolute error below $4\cdot10^{-14}$ on $[0,.93]$: Taylor remainder below $10^{-21}$ and at most 60 operations with sum of absolute terms below 2 and unit roundoff $2^{-53}$. The final unpadded norm sum has error below $10^{-12}$.

For the shot, start with the identity and compose the constant left-end frame transfers truncated at order two with step $d=P/2^{20}$. The exact frame differs at every node by less than $7\cdot10^{-6}$ in operator norm. In detail, replacing $\kappa$ by its left values in this skew system costs at most $d\,\operatorname{Var}\kappa<3.9d$ by the orthogonal variation-of-constants formula and monotonicity. At the exact nodes the scalar calculation of $F$ errs by less than $2\cdot10^{-14}$, since the clamped pieces match, with slopes below 1.36, and the argument computation errs by less than $2\cdot10^{-15}$. Using $\sin\psi>.0149$ this and the series bound cost less than $10^{-9}$ in $\kappa$. With generator norm below 4 the transfer truncation error per step is at most $11d^3$, and its norm at most $1+11d^3$. The displayed three updates on each coordinate cost less than $2\cdot10^{-14}$ per matrix step in norm including the rounded step size, even bounding every frame entry by 2 (each final addition costs below $5\cdot10^{-16}$ and the inner errors are multiplied by $d$). Summing these errors keeps the entries below 2 inductively and gives the claimed bound.

The computed shots are below $-1.29\cdot10^{-5}$ and above $1.40\cdot10^{-5}$. For the central sample $H=.91875$ the vector $(m,C,x,Z,U_y(0),U_x(P),n_y(0),n_x(P))$ from the code is within $.00001$ per coordinate of
$$
     (.35107,.93635,.99555,.09423,-.53122,.99403,.84724,.10915).
$$
Here $m,C$ are the negatives of the first and third coordinates of $T(P)$ in the initial frame. At a root the change from raw frame coordinates $(a,b,c)$ to space is $(b,-ma-Cc,Ca-mc)$. Changing from the computed central frame to an exact root frame costs at most $7\cdot10^{-6}+P\cdot.94\cdot.00003<.000053$ before orientation, by the height derivative bound. With the orientation change and angular error, $.0005$ per vector suffices for (3) and $.001$ in Euclidean norm for each sampled spine position.

For the last two geometric tests, use every 1024th frame and all four reflection choices, including the right endpoint. Left sums give a sample quadrant length between $2.0601$ and $2.0602$. Each partial length in a quadrant differs from the root value by less than $.003$. Indeed $\operatorname{Var}V\le R(\operatorname{Var} k+\operatorname{Var}h)<.267(4+2)$ by the one turn of $k$ and the single bump of $h$. Multiply by $P/1024$ and add the height error bounded by $PR(.94+1.09)\cdot.00003$ and less than $10^{-7}$ for rounding. Thus each of the four separation expressions in the code errs by less than $.012$. An actual pair with shorter arc at least $.54\pi$ has nearest sample separation above $1.65$ even allowing $1.9P/1024$ more for the two half cells. On the tested set the least sampled squared chord exceeds $1.2638$ and over all pairs the greatest is below $4.318$ (the squared distance arithmetic itself errs by less than $10^{-10}$). Allow $.006$ in chord length for both sampling and frame errors. These strict bounds prove the remaining claims of (3).

```js
"use strict";
const P=1.5707963267948966,A=.95,R=.267,w=1.25,r=.26,L=.015,
      N=1048576,M=1024,J=10000,d=P/N;
function sine(x) {
  let y=x,t=x;
  for(let j=2;j<=22;j+=2) { t*= -x*x/(j*(j+1)); y+=t; }
  return y;
}
function cosine(x) {
  let y=1,t=1;
  for(let j=1;j<=21;j+=2) { t*= -x*x/(j*(j+1)); y+=t; }
  return y;
}
function root(x) {
  const y=Math.sqrt(x);
  if(!(y>.05&&y<20&&Math.abs(y*y-x)<1e-13)) throw Error("sqrt");
  return y;
}
function scalar(H,save) {
  let g=[1,0,0],t=[0,1,0],n=[0,0,1],nodes=[],length=0;
  for(let i=0;i<N;i++){
    let z=(i*d-P+.27+w)/w;
    let F=z<=0?0:z<r?z*z/(2*r*(1-r)):z<=1-r?(z-r/2)/(1-r):
          z<1?1-(1-z)*(1-z)/(2*r*(1-r)):1;
    let p=H-(H-L)*F,c=cosine(p),s=sine(p),b=(A-c)/s;
    if(save&&i%(N/M)==0){
      let k=(1-A*c)/s,h=(H-L)*Math.max(0,Math.min(1,z/r,(1-z)/r))/(w*(1-r));
      nodes.push([g.map((x,j)=>x+R*(s*x+c*n[j])),length]);
      length+=P/M*root((1+R*k)**2+(R*h)**2);
    }
    for(let j=0;j<3;j++){
      let x=g[j],y=t[j],a=n[j],v=b*a-x;
      g[j]=x+d*(y+d*v/2);
      t[j]=y+d*(v-d*(1+b*b)*y/2);
      n[j]=a-d*b*(y+d*v/2);
    }
  }
  let m=-t[0],C=-t[2],x=g[1],Z=C*g[0]-m*g[2];
  let u=m*cosine(H)-C*sine(H),v=x*cosine(L)-Z*sine(L);
  let ny=m*sine(H)+C*cosine(H),nx=x*sine(L)+Z*cosine(L);
  const out={H,shot:t[1],m,C,x,Z,u,v,ny,nx};
  if(!save) return out;
  nodes.push([g.map((e,j)=>e+R*(sine(L)*e+cosine(L)*n[j])),length]);
  let lo=10,hi=0;
  for(let [[a,b,c],l] of nodes) for(let [[e,f,h],q] of nodes){
    let X=b,Y=-m*a-C*c,Z=C*a-m*c,U=f,V=-m*e-C*h,W=C*e-m*h;
    for(let j=0;j<4;j++){
      let z=[Math.abs(l-q),l+q,2*length-l-q,2*length-Math.abs(l-q)][j];
      let D=(X-(j&1?-U:U))**2+(Y-(j&2?-V:V))**2+(Z-W)**2;
      if(z>=1.65)lo=Math.min(lo,D);
      hi=Math.max(hi,D);
    }
  }
  return {...out,length,min2:lo,max2:hi};
}
const e=1e-11;
function I(a,b=a){
  if(!(a<=b&&a>=-2000&&b<=2000)) throw Error("range "+a+" "+b);
  return [a-e,b+e];
}
function sum(x,y){return I(x[0]+y[0],x[1]+y[1]);}
function sub(x,y){return I(x[0]-y[1],x[1]-y[0]);}
function mul(x,y){
  const z=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
  return I(Math.min(...z),Math.max(...z));
}
function div(x,y){
  if(!(y[0]>.0001)) throw Error("division");
  return mul(x,I(1/y[1],1/y[0]));
}
function norm(x,y){let a=sum(mul(x,x),mul(y,y));return I(root(a[0]),root(a[1]));}
function mag(x){return Math.max(Math.abs(x[0]),Math.abs(x[1]));}
function bounds(){
  let out={kMin:4,kMax:0,bMax:0,bH:0,kH:0,sMax:0,spine:0,Vmax:0};
  let H=I(.91872,.91878),u=I(1),a=I(A),b=I(R),E=sub(H,I(L));
  for(let j=0;j<5;j++)for(let i=0;i<(j<3?J:1);i++){
    let l=[0,r,1-r,0,1][j],z=[r,1-r,1,0,1][j];
    let t=I(l+(z-l)*i/J,l+(z-l)*(i+1)/J),q=j==2?sub(u,t):t;
    let F=j==1?div(sub(q,I(r/2)),I(1-r)):j<3?
          div(mul(q,q),I(2*r*(1-r))):t;
    if(j==2) F=sub(u,F);
    let h=j<3?div(mul(E,j==1?I(r):q),I(w*r*(1-r))):I(0);
    let p=sum(I(L),mul(E,sub(u,F))),c=I(cosine(p[1]),cosine(p[0])),
        s=I(sine(p[0]),sine(p[1]));
    let m=div(sub(a,c),s),k=div(sub(u,mul(a,c)),s);
    let kp=div(mul(sub(I(0),m),h),s),hp=mul(E,I([1,0,-1,0,0][j]/(w*w*r*(1-r))));
    let B=sum(u,mul(b,k)),D=mul(b,h),V=norm(B,D);
    let gp=div(mul(b,sub(mul(D,kp),mul(B,hp))),mul(V,V));
    let cur=div(norm(sub(gp,a),div(sum(mul(k,B),mul(h,D)),V)),V);
    let f=div(sub(I(.94),mul(h,h)),k);
    let sn=(mag(sub(k,f))+norm(sum(k,f),mul(I(2),h))[1])*.5;
    out.kMin=Math.min(out.kMin,k[0]);
    for(let [key,y] of Object.entries({kMax:k[1],bMax:mag(m),Vmax:V[1],
         sMax:sn,spine:cur[1],bH:mag(div(mul(k,sub(u,F)),s)),
         kH:mag(div(mul(m,sub(u,F)),s))}))
      out[key]=Math.max(out[key],y);
  }
  return out;
}
console.log(bounds(),scalar(.91872),scalar(.91878),scalar(.91875,true));
```
