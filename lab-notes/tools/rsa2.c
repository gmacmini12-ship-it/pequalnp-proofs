#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
static u64 rng=88172645463325252ULL;
static inline u64 xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static inline int rnd(int n){return xr()%n;}
static inline double fr(){return (xr()>>11)*(1.0/9007199254740992.0);}
int n,R,NI,NOPS=3; u64 IN[32],T,FULL; int op[64],a[64],b[64];
int cost(){ u64 w[96]; for(int i=0;i<NI;i++) w[i]=IN[i];
  for(int g=0;g<R;g++){ u64 x=w[a[g]],y=w[b[g]]; w[NI+g]= op[g]==0? x&y : op[g]==1? x|y : (~x)&FULL; }
  return __builtin_popcountll(w[NI+R-1]^T); }
int main(int c,char**v){ n=atoi(v[1]); u64 mask=strtoull(v[2],0,10); R=atoi(v[3]); rng^=atoll(v[4])*7919; long iters=atol(v[5]); if(c>6) NOPS=atoi(v[6]);
  NI=2*n; int P=n*n; FULL=(P==64)?~0ULL:((1ULL<<P)-1);
  for(int u=0;u<n;u++) for(int vv=0;vv<n;vv++){ u64 bit=1ULL<<(u*n+vv); IN[u]|=bit; IN[n+vv]|=bit; if(mask>>(n*u+vv)&1) T|=bit; }
  for(long rs=0;;rs++){
    for(int g=0;g<R;g++){op[g]=rnd(NOPS);a[g]=rnd(NI+g);b[g]=rnd(NI+g);}
    int cur=cost();
    for(long it=0;it<iters;it++){ double Tm=1.5*(1.0-(double)it/iters)+0.05;
      int g=rnd(R),oo=op[g],oa=a[g],ob=b[g],m=rnd(3);
      if(m==0) op[g]=rnd(NOPS); else if(m==1) a[g]=rnd(NI+g); else b[g]=rnd(NI+g);
      int cc=cost(); if(cc<=cur||fr()<exp((cur-cc)/Tm)) cur=cc; else {op[g]=oo;a[g]=oa;b[g]=ob;}
      if(cur==0){ printf("FOUND"); for(int q=0;q<R;q++) printf(" %d,%d,%d",op[q],a[q],b[q]); printf("\n"); return 0; } } } }
