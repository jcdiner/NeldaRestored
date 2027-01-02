/* Unpack a 1996-era Click & Create stand-alone installer: setup.bin index + .dat archive.
   Members are u32 unpacked size + LZHUF stream.  usage: nelda_unpack setup.bin GAME.dat outdir */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef N
#define N 4096
#endif
#ifndef F
#define F 60
#endif
#define THR 2
#define NCHAR (256-THR+F)
#define T (NCHAR*2-1)
#define R (T-1)
#define MAXF 0x8000
typedef unsigned char u8; typedef unsigned u32;
static unsigned freq[T+1]; static int prnt[T+NCHAR], son[T];
static u8 dcode[256], dlen[256]; static const u8*in,*end; static unsigned bb; static int bn; static long over;
static int bit(void){ if(!bn){ if(in<end) bb=*in++; else {bb=0;over++;} bn=8;} bn--; return (bb>>bn)&1; }
static int byte8(void){int v=0;for(int i=0;i<8;i++)v=v*2+bit();return v;}
static void tables(void){ int cnt[6]={1,3,8,12,24,16},p=0,c=0; for(int l=0;l<6;l++)for(int k=0;k<cnt[l];k++,c++)for(int j=0;j<(32>>l);j++){dcode[p]=c;dlen[p++]=l+3;} }
static void start(void){int i,j;for(i=0;i<NCHAR;i++){freq[i]=1;son[i]=i+T;prnt[i+T]=i;}
 for(i=0,j=NCHAR;j<=R;i+=2,j++){freq[j]=freq[i]+freq[i+1];son[j]=i;prnt[i]=prnt[i+1]=j;} freq[T]=0xffff;prnt[R]=0;}
static void reconst(void){int i,j,k;unsigned f;for(i=j=0;i<T;i++)if(son[i]>=T){freq[j]=(freq[i]+1)/2;son[j++]=son[i];}
 for(i=0,j=NCHAR;j<T;i+=2,j++){f=freq[j]=freq[i]+freq[i+1];for(k=j-1;f<freq[k];k--);k++;
  memmove(freq+k+1,freq+k,(j-k)*sizeof*freq);freq[k]=f;memmove(son+k+1,son+k,(j-k)*sizeof*son);son[k]=i;}
 for(i=0;i<T;i++){k=son[i];if(k>=T)prnt[k]=i;else prnt[k]=prnt[k+1]=i;}}
static void update(int c){int i,j,l;unsigned k;if(freq[R]==MAXF)reconst();c=prnt[c+T];
 do{k=++freq[c];if(k>freq[l=c+1]){while(k>freq[++l]);l--;freq[c]=freq[l];freq[l]=k;
  i=son[c];prnt[i]=l;if(i<T)prnt[i+1]=l;j=son[l];son[l]=i;prnt[j]=c;if(j<T)prnt[j+1]=c;son[c]=j;c=l;}}while((c=prnt[c])!=0);}
static int dchar(void){int c=son[R];while(c<T)c=son[c+bit()];c-=T;update(c);return c;}
static int dpos(void){int i=byte8(),c=dcode[i]<<6,j=dlen[i]-2;while(j--)i=i*2+bit();return c|(i&0x3f);}
static void decode(u8*o,u32 n){static u8 tb[N];int r=N-F;u32 w=0;memset(tb,' ',N);start();bn=0;over=0;
 while(w<n){int c=dchar();if(c<256){o[w++]=tb[r]=c;r=(r+1)&(N-1);}else{int p=(r-dpos()-1)&(N-1),l=c-255+THR;
  for(int k=0;k<l&&w<n;k++){c=tb[(p+k)&(N-1)];o[w++]=tb[r]=c;r=(r+1)&(N-1);}}}}
static u8*slurp(const char*f,long*n){FILE*h=fopen(f,"rb");if(!h){perror(f);exit(1);}fseek(h,0,2);*n=ftell(h);rewind(h);u8*b=malloc(*n+16);if(fread(b,1,*n,h)!=(size_t)*n)exit(1);fclose(h);return b;}
static u32 g4(const u8*p){return p[0]|p[1]<<8|p[2]<<16|(u32)p[3]<<24;}
int main(int a,char**v){ if(a<4){fprintf(stderr,"usage: %s setup.bin GAME.dat outdir\n",v[0]);return 2;}
 long ni,nd;u8*ix=slurp(v[1],&ni),*d=slurp(v[2],&nd);tables();
 if(ni<0x15c||memcmp(ix,"INSA",4)){fprintf(stderr,"not a C&C installer index\n");return 1;}
 int n=ix[0x158]|ix[0x159]<<8;long p=0x15a;u32 expect=2;int bad=0;
 for(int i=0;i<n;i++){int len=ix[p]|ix[p+1]<<8;if(len<16||p+len>ni)return 1;char nm[64]={0};int k=0;
  for(;k<60&&ix[p+6+k];k++)nm[k]=(ix[p+6+k]=='/'||ix[p+6+k]=='\\')?'_':ix[p+6+k];
  u32 off=0,sz=0;for(int q=len-8;q>6+k;q--)if(g4(ix+p+q)==expect){off=expect;sz=g4(ix+p+q+4);break;}
  if(!sz||off+sz>(u32)nd){fprintf(stderr,"bad entry %s\n",nm);return 1;}
  u32 un=g4(d+off);if(un>64u<<20)return 1;u8*o=malloc(un);in=d+off+4;end=d+off+sz;decode(o,un);
  long left=end-in;printf("%-14s %8u -> %8u  leftover %ld overrun %ld\n",nm,sz,un,left,over);if(left>2||over>2)bad=1;
  char path[600];snprintf(path,600,"%s/%s",v[3],nm);FILE*h=fopen(path,"wb");fwrite(o,1,un,h);fclose(h);free(o);expect=off+sz;p+=len;}
 return bad;}
