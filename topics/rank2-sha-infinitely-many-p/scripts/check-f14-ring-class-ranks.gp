\\ f=14 ring-class twists for the four original j=0 models.
\\ All arithmetic in the supplementary independence certificate is in Q or F_q.
default(parisizemax, 2^30);
setrand(20261206);

sixthfree(d)={
  my(f=factor(abs(d)), u=sign(d));
  for(i=1,matsize(f)[1], u*=f[i,1]^(f[i,2]%6));
  return(u);
}

reduce_point(P,q)={
  if(#P==1 || denominator(P[1])%q==0, return([0]));
  return([Mod(P[1],q),Mod(P[2],q)]);
}

independence_witness(d,P,Q,l,qmax)={
  my(first=[],line,U,V,B,a,b,n,E);
  forprime(q=5,qmax,
    if(q==l || (6*d)%q==0, next);
    E=ellinit([0,0,0,0,Mod(d,q)]); n=ellcard(E);
    if(n%l || n%(l*l)==0, next);
    U=ellmul(E,reduce_point(P,q),n/l);
    V=ellmul(E,reduce_point(Q,q),n/l);
    if(#U==1 && #V==1, next);
    B=if(#U!=1,U,V);
    a=if(#U==1,0,lift(elllog(E,U,B,l)));
    b=if(#V==1,0,lift(elllog(E,V,B,l)));
    if(ellmul(E,B,a)!=U || ellmul(E,B,b)!=V, error("finite logarithm failed"));
    line=[q,n,a,b,lift(B)];
    if(!#first, first=line; next);
    if((a*first[4]-b*first[3])%l, return([l,first,line]));
  );
  return([]);
}

torsion_witness(d,l)={
  my(E,n);
  forprime(q=5,1000,
    if(q==l || (6*d)%q==0,next);
    E=ellinit([0,0,0,0,Mod(d,q)]); n=ellcard(E);
    if(n%l,return([q,n]));
  );
  error("no good prime excluding rational auxiliary torsion");
}

point_data(P)=vector(2,i,[numerator(P[i]),denominator(P[i])]);

run_curve(base,tw,quad)={
  my(d=sixthfree(base*tw*quad),E=ellinit([0,0,0,0,d]),R=ellrank(E,2),pts=R[4],found=[],cert);
  if(R[2]>=2 && #pts<2, R=ellrank(E,4,pts); pts=R[4]);
  print("CURVE ",[base,tw,quad,d]," N ",ellglobalred(E)[1]," root ",ellrootno(E)," ellrank ",R);
  for(i=1,#pts, if(!ellisoncurve(E,pts[i]),error("invalid rational point")));
  for(i=1,#pts,for(j=i+1,#pts,
    for(k=1,2,
      cert=independence_witness(d,pts[i],pts[j],[11,13][k],5000);
      if(#cert, found=[i,j,cert];break)
    );
    if(#found,break)
  );if(#found,break));
  if(#found,
    cert=found[3];
    print("CERT ",[d,point_data(pts[found[1]]),point_data(pts[found[2]]),cert,torsion_witness(d,cert[1])])
  );
  if(#pts>=2 && !#found,error("missing two-place witness for returned points"));
  print("ROW_DONE ",[base,tw,quad,d,R[1],R[2],#pts,if(#found,1,0)]);
}

{
  my(bs=[17,4913,153,44217],tw=[1,784,9604],qu=[1,-343],wanted=getenv("F14_BASE"));
  for(i=1,#bs,
    if(type(wanted)=="t_STR" && wanted!=Str(bs[i]),next);
    for(j=1,#tw,for(k=1,#qu,run_curve(bs[i],tw[j],qu[k])));
  );
}
quit
