\\ Public exact certificate for the two and three factors outside the marked product.
\\ gp -q -f serre-three-line-small-support.gp
default(parisizemax, "2G");

\\ A negative block character cannot occur at the following good primes.
\\ For q=1 mod 3 without a fixed three-line the projective Frobenius is
\\ a double transposition, so the source trace is zero modulo three.
forced_positive(q,p,b)={
  if(q == 2 || q == p || b%q == 0, return(1));
  if(16*q < (p+1)^2, return(1));
  if(q%3 == 2, return(4*q < p^2));
  my(g=lift(znprimroot(q)), B=sqrtint(4*q), aq, c);
  for(e=0,2,
    c=lift(Mod(g,q)^(2*e));
    aq=ellap(ellinit([0,c]),q);
    forstep(a=-3*(B\3),3*(B\3),3,
      if((a-aq)%p == 0, return(0))
    )
  );
  return(1)
};

test_group(F,p,b,ray)={
  my(G=if(ray,bnrinit(F,3,1),F), orders=G.cyc, even=List());
  for(i=1,#orders, if(orders[i]%2 == 0,listput(even,i)));
  my(n=#even, span=matrix(n,0), rk=0, steps=List(), dec, pr, exps, vec, enlarged);
  if(n == 0, print("PASS ", [p,b,ray,n,Vec(steps)]); return(1));
  forprime(q=2,(p^2)\4,
    if(ray && q==3, next);
    if(q != 3 && !forced_positive(q,p,b), next);
    dec=idealprimedec(F,q);
    for(j=1,#dec,
      pr=dec[j];
      exps=if(ray,bnrisprincipal(G,pr,0),bnfisprincipal(F,pr,0));
      vec=Col(vector(n,i,Mod(exps[even[i]],2)));
      enlarged=concat(span,vec);
      if(matrank(enlarged)>rk,
        span=enlarged; rk++; listput(steps,[q,j]);
        if(rk==n, print("PASS ",[p,b,ray,n,Vec(steps)]); return(1))
      )
    )
  );
  print("UNRESOLVED ",[p,b,ray,n,rk,Vec(steps)]); return(0)
};

certify_all()={
  my(cases=0, missed=0, fields=0, ordinary, ray, b, s, F);
  forprime(p=41,215,
    if(p%3 != 2,next);
    for(i=0,2,for(j=0,2,
      if(i+j==0,next);
      s=if(i,2,1)*if(j,3,1);
      b=2^i*3^j*p;
      ordinary=(p<24*s);
      ray=(j==0 && (b%9==1 || b%9==8));
      if(!ordinary && !ray,next);
      F=bnfinit(x^3-b,1);
      if(bnfcertify(F) != 1,error("class group certificate failed at ",b));
      fields++;
      if(ordinary,cases++;if(!test_group(F,p,b,0),missed++));
      if(ray,cases++;if(!test_group(F,p,b,1),missed++))
    ))
  );
  print("TOTAL fields=",fields," cases=",cases," unresolved=",missed);
  if(missed,quit(1),quit(0))
};
iferr(certify_all(),err,print("ERROR ",err);quit(1));
