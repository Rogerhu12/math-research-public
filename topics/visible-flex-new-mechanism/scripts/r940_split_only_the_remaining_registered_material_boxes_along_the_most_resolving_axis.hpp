struct Price {int state;double quality;BadDirection direction;};
Price price(Box3 b,Counter&c){
    c.visits++;int state=classify(b);return {state,quality,bad_jet};
}
bool write_negative(Box3 p,const Price&s,Counter&c,ofstream&bad){
    const auto&z=s.direction;
    bad<<setprecision(17)<<p.xl<<" "<<p.xh<<" "<<p.yl<<" "<<p.yh<<" "<<p.tl<<" "<<p.th<<" "<<z.side<<" "<<z.aa<<" "<<z.c<<" "<<z.bb<<" "<<z.v<<" "<<z.w<<" "<<z.upper<<"\n";
    c.bad=true;counterexample.store(true);return false;
}
bool split_boxes(Box3 b,int axis,Box3&left,Box3&right){
    left=right=b;
    if(axis==0){left.xh=right.xl=(b.xl+b.xh)*.5;return b.xl<left.xh&&left.xh<b.xh;}
    if(axis==1){left.yh=right.yl=(b.yl+b.yh)*.5;return b.yl<left.yh&&left.yh<b.yh;}
    left.th=right.tl=(b.tl+b.th)*.5;return b.tl<left.th&&left.th<b.th;
}
bool descend(Box3 b,Price result,Counter&c,ofstream&rest,ofstream&bad,int depth){
    if(result.state<0){pending(rest,b,c);return write_negative(b,result,c,bad);}
    if(result.state>0){c.leaves++;return true;}
    if(counterexample.load()||std::time(nullptr)>=stop_at||c.visits>=24000000||depth>=46){pending(rest,b,c);return false;}
    double best=-1.e200;Box3 xbest{},ybest{};Price u{},v{};bool any=false;
    for(int axis=0;axis<3;axis++){
        Box3 x,y;if(!split_boxes(b,axis,x,y))continue;
        if(axis==0&&b.xh-b.xl<0x1p-45)continue;
        if(axis==1&&b.yh-b.yl<0x1p-45)continue;
        if(axis==2&&b.th-b.tl<0x1p-47)continue;
        Price a=price(x,c),d=price(y,c);
        if(a.state<0||d.state<0){pending(rest,b,c);return a.state<0?write_negative(x,a,c,bad):write_negative(y,d,c,bad);}
        if(a.state>0&&d.state>0){c.leaves+=2;return true;}
        double priority=(a.state+d.state)*1.e4+min(a.quality,d.quality);
        if(!any||priority>best){best=priority;xbest=x;ybest=y;u=a;v=d;any=true;}
    }
    if(!any){pending(rest,b,c);return false;}
    bool l=descend(xbest,u,c,rest,bad,depth+1);
    if(counterexample.load()){pending(rest,ybest,c);return false;}
    bool h=descend(ybest,v,c,rest,bad,depth+1);return l&&h;
}
bool visit(Box3 b,Counter&c,ofstream&rest,ofstream&bad,int depth){
    if(counterexample.load()||std::time(nullptr)>=stop_at){pending(rest,b,c);return false;}
    return descend(b,price(b,c),c,rest,bad,depth);
}
