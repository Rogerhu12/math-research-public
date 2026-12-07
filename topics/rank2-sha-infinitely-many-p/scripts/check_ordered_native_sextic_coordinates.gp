\\ PARI/GP exact certificate for the ordered real line in E[37].
\\ E:y^2=x^3+1, V=x(P)^3 for a generator, x(P)>0 maximal.
\\ All residue field computations below are over Q.
compress(Q,j) = {
  my(n=(poldegree(Q,'z)-j)\3);
  return(Polrev(vector(n+1,i,polcoef(Q,3*(i-1)+j,'z)),'x));
};
coords(h,tau,A,rows,block) = {
  my(v=vector(6,i,polcoef(lift(h),rows[i]-1,'x))~);
  my(c=matsolve(block,v),g=Polrev(Vec(c),'t));
  if(subst(g,'t,tau)!=h,error("coordinate check"));
  return(g);
};
realwhich(F,tau,Q) = {
  my(rr=polrootsreal(F), roots=polrootsreal(Q));
  if(#roots!=2,error("two real embeddings expected"));
  my(sep=floor((roots[1]+roots[2])/2));
  if(sep<=roots[1] || sep>=roots[2],sep=round(10^20*(roots[1]+roots[2])/2)/10^20);
  my(y0=rr[#rr],v,lo,hi,delta,h=lift(tau)-sep);
  forstep(k=8,1280,24,
    delta=10^k; v=floor(y0*delta);lo=(v-1)/delta;hi=(v+2)/delta;
    if(polsturm(F,[lo,hi])==1 && polsturm(F,[hi,+oo])==0 && polsturm(h,[lo,hi])==0,
      return([sep,sign(subst(h,'x,lo))])
    )
  );
  error("real-isolation check");
};
cert() = {
  my(E0=ellinit([0,1]),psi=elldivpol(E0,37,'z));
  my(p0=compress(psi,0),ff=factor(p0)[,1],F=0,V);
  if(poldegree(p0)!=228 || subst(p0,'x,'z^3)!=psi,error("division polynomial"));
  for(i=1,#ff,if(poldegree(ff[i])==216,F=ff[i]));
  if(!F,error("generic factor"));
  V=Mod('x,F);
  my(m0=0,c0=0,bH=37,A=0,B=2,C=0);
  for(k=1,18,
    my(fr=ellxn(E0,k,'z),j=valuation(fr[1],'z)%3);
    my(num=compress(fr[1],j),den=compress('z*fr[2],j));
    if('z^j*subst(num,'x,'z^3)!=fr[1] || 'z^j*subst(den,'x,'z^3)!='z*fr[2],error("multiple x"));
    my(R=Mod(num,F)/Mod(den,F),X=V*R^3,U=2*(X+10)/(8-X)^2);
    m0+=6/R;c0+=2*R;bH+=8/X;
    A+=R*(U*(X+16)-4);B+=U*(4*X+16)-4;C+=12*U*R^2
  );
  A-=m0^2/(3*V);
  my(L=6*bH*(B^2-V*A*C)/(m0*(V*A^3+B^3+V^2*C^3-3*V*A*B*C)));
  my(tau=V^2*L^6,mm=m0*L,ee=(1+9*V*c0/m0^2)/(V*L^3));
  my(powers=vector(7,i,tau^(i-1)),T=matrix(216,6,i,j,polcoef(lift(powers[j]),i-1,'x)));
  my(rows=matindexrank(T)[1],block=matrix(6,6,i,j,T[rows[i],j]));
  if(#rows!=6,error("sextic rank"));
  my(Q='t^6-coords(powers[7],tau,T,rows,block),pm=coords(mm,tau,T,rows,block),pe=coords(ee,tau,T,rows,block));
  if(!polisirreducible(Q),error("minimality"));
  print("tau_minpoly=",Q);
  print("m_lambda_in_tau=",pm);
  print("e_over_lambda3_in_tau=",pe);
  my(P='t^6-37,emb=nfisincl(subst(Q,'t,'x),P));
  if(type(emb)!="t_VEC" || #emb!=2,error("pure sextic embeddings"));
  my(rs=realwhich(F,tau,Q),r=polrootsreal(P),d=r[#r],good=0);
  for(i=1,#emb,
    my(h=emb[i],a=Mod(h,P));
    if(subst(Q,'t,a)!=0,error("radical embedding"));
    if(sign(subst(h,'t,d)-rs[1])==rs[2],
      my(Den=10^100,l=floor(d*Den)/Den,hp=l+1/Den);
      if(polsturm(P,[l,hp])!=1 || polsturm(h-rs[1],[l,hp])!=0 || sign(subst(h,'t,l)-rs[1])!=rs[2],error("radical root sign"));
      good++;
      print("tau_in_positive_radical=",lift(a));
      print("m_lambda_in_positive_radical=",lift(subst(pm,'t,a)));
      print("e_over_lambda3_in_positive_radical=",lift(subst(pe,'t,a)))
    )
  );
  if(good!=1,error("ordered real line"));
  print("ORDERED REAL LINE CERTIFIED")
};
default(realprecision,1600);
iferr(cert(),err,print("FAILED ",err);quit(1));
quit(0);
