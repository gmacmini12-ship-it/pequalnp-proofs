// simulated annealing for monotone fan-in-2 circuits, 8 inputs, truth tables 256 bits (4 x u64)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
static u64 rng=88172645463325252ULL;
static inline u64 xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static inline int rnd(int n){return xr()%n;}
static inline double fr(){return (xr()>>11)*(1.0/9007199254740992.0);}
int R; u64 IN[8][4], T[4];
int op[64],a[64],b[64];
static int cost(){
  u64 w[80][4];
  for(int i=0;i<8;i++) memcpy(w[i],IN[i],32);
  for(int g=0;g<R;g++){ for(int k=0;k<4;k++) w[8+g][k]= op[g]? (w[a[g]][k]&w[b[g]][k]) : (w[a[g]][k]|w[b[g]][k]); }
  int c=0; for(int k=0;k<4;k++) c+=__builtin_popcountll(w[8+R-1][k]^T[k]); return c;
}
int main(int argc,char**argv){
  R=atoi(argv[1]); rng^=atoll(argv[2])*7919ULL; long iters=atol(argv[3]);
  int E[64],ne=0; for(int i=4;i<argc;i++) E[ne++]=atoi(argv[i]);
  for(int x=0;x<256;x++){ for(int j=0;j<8;j++) if(x>>j&1) IN[j][x>>6]|=1ULL<<(x&63);
    int f=0; for(int e=0;e<ne;e+=2) if((x>>E[e]&1)&&(x>>E[e+1]&1)) f=1; if(f) T[x>>6]|=1ULL<<(x&63); }
  for(long restart=0;;restart++){
    for(int g=0;g<R;g++){ op[g]=rnd(2); a[g]=rnd(8+g); b[g]=rnd(8+g); }
    int cur=cost();
    for(long it=0;it<iters;it++){
      double Tm=2.0*(1.0-(double)it/iters)+0.05;
      int g=rnd(R), oo=op[g],oa=a[g],ob=b[g]; int m=rnd(3);
      if(m==0) op[g]^=1; else if(m==1) a[g]=rnd(8+g); else b[g]=rnd(8+g);
      int c=cost();
      if(c<=cur || fr()<exp((cur-c)/Tm)) cur=c; else {op[g]=oo;a[g]=oa;b[g]=ob;}
      if(cur==0){ printf("FOUND R=%d restart %ld\n",R,restart); for(int q=0;q<R;q++) printf("%s %d %d\n",op[q]?"and":"or",a[q],b[q]); fflush(stdout); return 0; }
    }
  }
}
