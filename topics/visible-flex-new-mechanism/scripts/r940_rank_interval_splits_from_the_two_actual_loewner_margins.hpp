thread_local double quality=-1.e100;
double margin2(I a,I b,I c){
    double off=max(abs(b.l),abs(b.h)),mid=(a.l+c.l)*.5;
    return mid-.5*hypot(a.l-c.l,2*off);
}
