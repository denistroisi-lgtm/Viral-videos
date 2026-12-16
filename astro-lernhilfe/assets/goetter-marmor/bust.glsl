#version 300 es
precision highp float;
uniform vec2 R; uniform int G; uniform int SPP;
out vec4 o;
// G: 0 hermes 1 merkur 2 sonne 3 saturn 4 mars 5 mond 6 venus 7 jupiter
#define HERMES (G==0)
#define MERKUR (G==1)
#define SONNE (G==2)
#define SATURN (G==3)
#define MARS (G==4)
#define MOND (G==5)
#define VENUS (G==6)
#define JUPITER (G==7)

float hash(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vnoise(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
 return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
            mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vnoise(p);p=p*2.03+1.7;a*=.5;}return s;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
float sdE(vec3 p,vec3 r){float k0=length(p/r);float k1=length(p/(r*r));return k0*(k0-1.)/k1;}
float sdCap(vec3 p,vec3 a,vec3 b,float r){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-r;}
float sdCapV(vec3 p,vec3 a,vec3 b,float r1,float r2){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(r1,r2,h);}
float sdTorus(vec3 p,vec2 t){vec2 q=vec2(length(p.xz)-t.x,p.y);return length(q)-t.y;}
float sdBox(vec3 p,vec3 b){vec3 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}

// Materialien
#define M_MARBLE 1.
#define M_GOLD 2.
#define M_GEM 3.
#define M_BRONZE 4.
#define M_SILVER 5.

const vec3 HC=vec3(0.,.55,0.); // Kopfmitte
float YAW(){return MARS?-.22:MOND?.2:VENUS?.25:SATURN?-.12:JUPITER?.1:MERKUR?-.28:SONNE?0.:.15;}
float PITCH(){return SATURN?.12:MOND?.1:VENUS?.06:HERMES?.04:SONNE?-.06:0.;}
vec3 toHead(vec3 p){vec3 q=p-HC;q.xz=rot(YAW())*q.xz;q.yz=rot(PITCH())*q.yz;return q;}

float face(vec3 q,bool fem){
 vec3 qs=vec3(abs(q.x),q.yz);
 float d=sdE(q-vec3(0,.04,-.02),vec3(.16,.2,.195));
 float jw=fem?.118:.13;
 d=smin(d,sdE(q-vec3(0,-.06,.045),vec3(jw,.155,.135)),.06);
 d=smin(d,sdE(q-vec3(0,-.175,.1),fem?vec3(.045,.038,.04):vec3(.055,.045,.045)),.05);
 d=smin(d,sdE(qs-vec3(.075,-.025,.105),vec3(.05,.035,.05)),.04);
 d=smin(d,sdE(q-vec3(0,.05,.14),vec3(.12,.026,.04)),.035);
 d=smax(d,-sdE(qs-vec3(.05,.004,.168),vec3(.04,.022,.038)),.022);
 d=smin(d,sdE(qs-vec3(.05,.002,.13),vec3(.03,.022,.03)),.007);
 d=smin(d,sdE(qs-vec3(.05,.016,.137),vec3(.031,.009,.027)),.008);
 d=smin(d,sdCapV(q,vec3(0,.04,.168),vec3(0,-.052,.206),.012,fem?.018:.021),.018);
 d=smin(d,sdE(qs-vec3(.02,-.06,.18),vec3(.017,.013,.015)),.014);
 d=smin(d,sdE(q-vec3(0,-.099,.17),vec3(.037,.01,.017)),.012);
 d=smin(d,sdE(q-vec3(0,-.12,.165),vec3(.031,.012,.017)),.012);
 d=smax(d,-sdE(q-vec3(0,-.109,.188),vec3(.04,.0028,.03)),.004);
 d=smin(d,sdE(qs-vec3(.158,-.005,-.005),vec3(.022,.05,.032)),.02);
 return d;
}
float hairCap(vec3 q,float lift,float curl){
 float d=sdE(q-vec3(0,.055,-.035),vec3(.178,.215,.21));
 float line=q.y-(.105+lift)+.55*max(0.,.12-q.z)*(1.-.3*smoothstep(.05,.15,abs(q.x)));
 d=smax(d,-line,.03);
 d-=curl*(vnoise(q*38.)-.5)+curl*.6*sin(q.x*70.+sin(q.y*40.)*2.)*sin(q.z*60.);
 return d;
}
float beard(vec3 q,float len,float full){
 vec3 c=vec3(0,-.15-len*.45,.06);
 float d=sdE(q-c,vec3(.135+full*.02,.11+len*.5,.125));
 d=smax(d,q.y+.005-.03*abs(q.x)*0.,.04);
 d=smax(d,-sdE(q-vec3(0,-.1,.19),vec3(.038,.022,.05)),.015);
 float a=atan(q.x,q.z+.05);
 d+=.007*sin(a*38.+q.y*18.+3.*vnoise(q*12.))+.012*(vnoise(q*vec3(30,8,30))-.5);
 vec3 qs=vec3(abs(q.x),q.yz);
 float m=sdCapV(qs,vec3(.008,-.082,.195),vec3(.07,-.125,.158),.012,.008);
 m+=.003*sin(qs.x*120.);
 return smin(d,m,.012);
}
vec2 U(vec2 a,vec2 b){return a.x<b.x?a:b;}
vec2 Us(vec2 a,vec2 b,float k){float d=smin(a.x,b.x,k);return vec2(d,a.x<b.x?a.y:b.y);}

vec2 map(vec3 p){
 vec3 q=toHead(p);
 bool fem=MOND||VENUS;
 // Körper
 vec3 pb=p;pb.xz=rot(YAW()*.35)*pb.xz;
 vec3 pbs=vec3(sqrt(pb.x*pb.x+.0008),pb.yz);
 float body=sdCapV(pb,vec3(0,.5,-.035),vec3(0,.2,-.04),fem?.064:.078,fem?.075:.092);
 float tor=sdE(pb-vec3(0,-.08,-.06),fem?vec3(.34,.27,.16):vec3(.4,.28,.18));
 tor=smin(tor,sdE(pbs-vec3(fem?.22:.26,.12,-.05),fem?vec3(.12,.085,.1):vec3(.15,.1,.12)),.08);
 tor=smin(tor,sdCap(pbs,vec3(.0,.3,-.06),vec3(.2,.2,-.07),fem?.03:.045),.08);
 tor=smin(tor,sdCap(pbs,vec3(.03,.205,.05),vec3(.2,.19,.0),.016),.04);
 if(fem)tor=smin(tor,sdE(pbs-vec3(.11,-.06,.06),vec3(.1,.09,.09)),.06);
 else tor=smin(tor,sdE(pbs-vec3(.12,.0,.05),vec3(.13,.09,.08)),.06);
 body=smin(body,tor,.07);
 float cut=sdE(pb-vec3(0,.15,-.05),vec3(.46,.68,.4));
 body=smax(body,cut,.05);
 vec2 r=vec2(body,M_MARBLE);
 // Gewand (über eine Schulter, Falten parallel zur Kante)
 {vec3 dp=pb;
  float cl=tor-.024;
  float n=dot(dp.xy,normalize(vec2(-.75,1.)));
  cl+=.013*sin(n*42.+2.5*vnoise(dp*5.))+.005*sin(n*95.+vnoise(dp*9.)*3.);
  float edge=dp.y-(.12+.75*dp.x);
  if(VENUS||MOND)edge=dp.y-(.02+.7*dp.x);
  if(MARS)edge=dp.y-(-.12+.5*dp.x);
  if(SATURN)edge=-1.;
  cl=smax(cl,edge+.01*sin(n*42.),.03);
  cl=smax(cl,cut-.005,.05);
  r=Us(r,vec2(cl,M_MARBLE),.008);}
 // Kopf
 float h=face(q,fem);
 r=Us(r,vec2(h,M_MARBLE),.05);
 // Haar
 if(!SATURN){float lift=MARS?-.04:SONNE?-.02:0.;float cu=(MERKUR||SONNE)?.018:fem?.008:.014;
  float hc=hairCap(q,lift,cu);
  if(fem){ // lange Haare / Knoten
   vec3 qs=vec3(abs(q.x),q.yz);
   if(VENUS)hc=smin(hc,sdE(q-vec3(0,.1,-.2),vec3(.085,.075,.07))+.006*sin(atan(q.y-.1,q.x)*14.),.04);
   if(MOND){float lh=sdE(q-vec3(0,-.03,-.08),vec3(.19,.25,.19));
    lh=smax(lh,q.z-.0+.4*max(0.,-q.y-.0)*0.-.25*max(0.,q.y-.1),.04);
    lh=smin(lh,sdE(q-vec3(0,-.06,-.21),vec3(.09,.09,.07)),.05);
    lh+=.005*sin(q.y*60.+atan(q.x,q.z)*8.);hc=smin(hc,lh,.04);}
   hc+=.004*sin(q.x*110.);}
  r=Us(r,vec2(hc,M_MARBLE),.01);}
 // Bart
 if(HERMES)r=Us(r,vec2(beard(q,.18,1.),M_MARBLE),.02);
 if(SATURN)r=Us(r,vec2(beard(q,.2,.6),M_MARBLE),.02);
 if(JUPITER)r=Us(r,vec2(beard(q,.12,1.6),M_MARBLE),.02);
 if(MARS)r=Us(r,vec2(beard(q,.0,.4),M_MARBLE),.015);
 // Attribute
 vec3 qs=vec3(abs(q.x),q.yz);
 if(HERMES){ // Stirnband + Smaragdtafel
  float bd=sdTorus((q-vec3(0,.1,-.02)).xzy*vec3(1,1,1),vec2(.2,.008));
  bd=smax(bd,-sdE(q-vec3(0,.1,-.03),vec3(.185,.4,.195)),.0);
  r=U(r,vec2(sdTorus(vec3(q.x,q.y-.1,(q.z+.02)*0.94),vec2(.198,.009)),M_GOLD));
  vec3 t=p-vec3(-.2,-.2,.22);t.xy=rot(.15)*t.xy;t.yz=rot(-.25)*t.yz;
  float tb=sdBox(t,vec3(.085,.11,.01))-.005;
  tb=max(tb,-max(abs(fract(t.y*55.)-.5)*.018-.002,abs(t.x)-.06)+0.*t.z);
  r=U(r,vec2(tb,M_GEM));
 }
 if(MERKUR){ // Flügel an den Schläfen
  vec3 w=qs-vec3(.17,.1,-.03);w.xz=rot(.75)*w.xz;w.xy=rot(-.35)*w.xy;
  float wg=1e3;
  w.yz=rot(-.6)*w.yz;
  for(int i=0;i<6;i++){float fi=float(i);vec3 f=w;f.yz=rot(.15*fi)*f.yz;
   float fe=sdE(f-vec3(.0,.012*fi,-.1+.008*fi),vec3(.01,.02,.12-.013*fi));wg=smin(wg,fe,.006);}
  wg+=.0025*sin(w.z*180.);
  r=U(r,vec2(wg,M_SILVER));
  vec3 c=p-vec3(.34,0,.1);float st=sdCap(c,vec3(0,-.5,0),vec3(0,.52,0),.012);
  for(int i=0;i<40;i++){float t=float(i)/39.;float y=mix(-.25,.4,t);float a=t*12.57;
   float rr=.04*sin(3.1416*min(1.,t*1.15));st=min(st,length(c-vec3(rr*sin(a),y,rr*cos(a)))-.011);
   st=min(st,length(c-vec3(-rr*sin(a),y,-rr*cos(a)))-.011);}
  vec3 cw=vec3(abs(c.x),c.yz)-vec3(.0,.46,0);cw.xy=rot(-.9)*cw.xy;st=min(st,sdE(cw-vec3(0,.05,0),vec3(.018,.06,.008)));
  st=min(st,length(c-vec3(0,.53,0))-.022);
  r=U(r,vec2(st,M_GOLD));
 }
 if(SONNE){ // Strahlenkrone
  vec3 c=q-vec3(0,.08,-.03);
  float band=sdTorus(vec3(c.x,c.y,c.z*0.96),vec2(.2,.012));
  float a=atan(c.x,c.y);float n=24.;float sec=6.2831/n;float id=floor((a+sec*.5)/sec);float aa=mod(a+sec*.5,sec)-sec*.5;
  float L=mod(id,2.)<.5?.33:.26;
  vec2 pr=length(c.xy)*vec2(sin(aa),cos(aa));
  float ray=sdCapV(vec3(pr.x,pr.y,c.z+.12+.15*(pr.y-.19)),vec3(0,.17,0),vec3(0,L,0),.014,.001);
  ray=max(ray,-c.y+.02-.25*abs(c.x));
  r=U(r,vec2(min(band,ray),M_GOLD));
 }
 if(SATURN){ // Kapuze + Sichel
  float sh=sdE(q-vec3(0,.05,-.05),vec3(.2,.24,.23));
  sh=smax(sh,q.z-.035-.45*max(0.,.08-q.y),.035);
  float back=sdCapV(vec3(abs(q.x),q.yz),vec3(.1,-.02,-.12),vec3(.22,-.3,-.08),.08,.1);
  sh=smin(sh,back,.08);
  sh=smin(sh,smax(abs(sdE(pb-vec3(0,-.1,-.08),vec3(.44,.33,.22)))-.02,-(pb.y-.2),.04),.06);
  sh+=.006*sin(q.x*45.+q.y*20.+3.*vnoise(q*7.))*smoothstep(.15,-.1,q.y)+.003*sin(atan(q.x,q.z)*20.)*smoothstep(0.,.15,q.y);
  r=Us(r,vec2(sh,M_MARBLE),.01);
  vec3 s=p-vec3(-.3,.1,.16);s.xy=rot(.5)*s.xy;
  float sk=sdTorus(s.xzy,vec2(.14,.018))*1.;sk=max(sk,abs(s.z)-.006);sk=max(sk,-s.x-.02);
  r=U(r,vec2(sk,M_SILVER));
  r=U(r,vec2(sdCap(p,vec3(-.42,-.5,.16),vec3(-.31,-.04,.16),.016),M_BRONZE));
 }
 if(MARS){ // korinthischer Helm, zurückgeschoben, mit Kamm
  float hm=sdE(q-vec3(0,.05,-.03),vec3(.19,.235,.225));
  hm=smax(hm,-sdE(q-vec3(0,-.09,.21),vec3(.1,.16,.22)),.015);
  hm=smax(hm,-(q.y+.13),.015);
  hm=smax(hm,-(q.y+.02-.6*max(0.,-q.z-.05)),.02);
  hm=smin(hm,sdTorus(vec3(q.x,q.y-.075,(q.z+.03)*.92),vec2(.192,.008)),.006);
  float crest=sdE(q-vec3(0,.255,-.07),vec3(.032,.125,.26));
  crest=max(crest,-(q.y-.2));crest+=.003*sin(q.z*150.)+.002*sin(q.y*220.);
  crest=smin(crest,sdBox(q-vec3(0,.235,-.06),vec3(.012,.02,.18)),.01);
  r=U(r,vec2(hm,M_BRONZE));r=U(r,vec2(crest,M_BRONZE));
  r=U(r,vec2(sdCap(p,vec3(.4,-.5,.1),vec3(.28,.95,.02),.014),M_BRONZE));
  r=U(r,vec2(sdCapV(p,vec3(.28,.95,.02),vec3(.27,1.08,.01),.03,.002),M_BRONZE));
 }
 if(MOND){ // Mondsichel-Diadem
  vec3 c=q-vec3(0,.2,.13);c.yz=rot(-.4)*c.yz;
  float cr=length(c.xy)-.06;cr=max(cr,-(length(c.xy-vec2(0,.03))-.052));cr=max(cr,abs(c.z)-.008);
  r=U(r,vec2(cr-.003,M_SILVER));
  r=U(r,vec2(sdTorus(vec3(q.x,q.y-.13,(q.z+.03)*.95),vec2(.19,.006)),M_SILVER));
 }
 if(VENUS){ // Perlenkette im Haar + Halskette
  float pe=1e3;
  for(int i=0;i<15;i++){float a=-1.3+2.6*float(i)/14.;vec3 c=vec3(.185*sin(a),.15+.035*cos(a*1.),.185*cos(a)-.03);pe=min(pe,length(q-c)-.011);}
  for(int i=0;i<17;i++){float a=-1.+2.*float(i)/16.;vec3 c=vec3(.1*sin(a),.215-.05*cos(a),-.04+.1*cos(a));pe=min(pe,length(pb-c)-.011);}
  r=U(r,vec2(pe,M_SILVER+1.));
 }
 if(JUPITER){ // Eichenkranz + Blitz
  vec3 c=q-vec3(0,.12,-.03);
  float a=atan(c.x,c.z);float sec=6.2831/22.;float aa=mod(a+sec*.5,sec)-sec*.5;
  float rr=length(c.xz);vec3 l=vec3(rr*sin(aa),c.y,rr*cos(aa)-.205);
  float lf=sdE(l,vec3(.022,.035,.008))+.004*sin(l.y*150.);
  lf=max(lf,-(c.z+.15));
  r=U(r,vec2(min(lf,sdTorus(vec3(c.x,c.y,c.z*.96),vec2(.2,.007))),M_GOLD));
  vec3 z=p-vec3(-.36,-.05,.15);
  float bz=sdCap(z,vec3(0,.38,0),vec3(.06,.18,0),.022);
  bz=min(bz,sdCap(z,vec3(.06,.18,0),vec3(-.04,.12,0),.022));
  bz=min(bz,sdCap(z,vec3(-.04,.12,0),vec3(.03,-.1,0),.022));
  bz=min(bz,sdCapV(z,vec3(.03,-.1,0),vec3(-.02,-.3,0),.022,.003));
  bz=min(bz,sdCapV(z,vec3(0,.38,0),vec3(-.02,.5,0),.022,.003));
  r=U(r,vec2(bz,M_GOLD));
 }
 return r;
}
vec3 nor(vec3 p){vec2 e=vec2(.0007,-.0007);return normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);}
float shadow(vec3 ro,vec3 rd){float res=1.,t=.01;for(int i=0;i<40;i++){float h=map(ro+rd*t).x;res=min(res,10.*h/t);t+=clamp(h,.01,.1);if(res<.005||t>2.5)break;}return clamp(res,0.,1.);}
float ao(vec3 p,vec3 n){float s=0.,w=1.;for(int i=1;i<6;i++){float h=.012*float(i*i);s+=w*(h-map(p+n*h).x);w*=.7;}return clamp(1.-2.2*s,0.,1.);}
vec3 RIM(){return HERMES?vec3(1.,.72,.32):MERKUR?vec3(.2,.9,.85):SONNE?vec3(1.,.6,.15):SATURN?vec3(.3,.35,1.):MARS?vec3(1.,.18,.12):MOND?vec3(.6,.75,1.):VENUS?vec3(1.,.45,.6):vec3(.6,.35,1.);}
vec3 env(vec3 d){vec3 c=RIM();return mix(vec3(.02,.015,.04),c*.6,smoothstep(-.2,.8,d.y*.5-d.z*.5))+vec3(1.)*.8*pow(max(dot(d,normalize(vec3(-.5,.7,.6))),0.),6.);}
vec3 bg(vec2 uv,vec3 rd){vec3 c=RIM();
 float g=exp(-2.2*length(uv-vec2(.05,.25)));float nb=fbm(vec3(uv*2.5,float(G)*3.));
 vec3 col=vec3(.012,.008,.025)+c*.22*g*(.5+nb)+vec3(.05,.02,.08)*fbm(vec3(uv*4.,9.));
 vec2 sg=floor(uv*160.);float s=hash(vec3(sg,float(G)));if(s>.985)col+=vec3(.9)*pow(fract(s*91.),8.)*(1.-g);
 return col;}
vec3 shade(vec3 ro,vec3 rd,vec2 uv){
 float t=1.8,tmax=4.6;vec2 h;bool hit=false;
 for(int i=0;i<220;i++){h=map(ro+rd*t);if(h.x<.0006*t){hit=true;break;}t+=h.x*.7;if(t>tmax)break;}
 if(!hit)return bg(uv,rd);
 vec3 p=ro+rd*t,n=nor(p);float m=h.y;
 vec3 L=normalize(vec3(-.75,.55,.45));vec3 c=RIM();
 float sh=shadow(p+n*.003,L),oc=ao(p,n);
 float dif=max((dot(n,L)+.35)/1.35,0.);
 vec3 R1=normalize(vec3(.9,.25,-.5)),R2=normalize(vec3(-.9,.35,-.45));
 float rim=pow(clamp(1.-dot(n,-rd),0.,1.),2.5);
 float r1=max(dot(n,R1),0.),r2=max(dot(n,R2),0.);
 vec3 H=normalize(L-rd);float sp=pow(max(dot(n,H),0.),40.);
 vec3 alb;vec3 col;
 if(m<1.5){ // Marmor
  float v=1.-smoothstep(.0,.06,abs(sin(dot(p,vec3(3.,5.,2.))*1.7+4.*fbm(p*3.))));
  alb=mix(vec3(.88,.85,.8),vec3(.62,.6,.6),v*.5)*(.95+.1*vnoise(p*40.));
  col=alb*(vec3(1.,.95,.88)*1.3*dif*mix(.15,1.,sh)+vec3(.07,.06,.1)*oc)*mix(.45,1.,oc);
  col+=alb*vec3(.9,.5,.35)*.12*max(0.,dot(n,L)+.3)*(1.-sh);// Streulicht
  col+=c*(1.2*r1+1.0*r2)*oc+c*rim*.45*oc;
  col+=vec3(1.)*sp*.12*sh;
 }else if(m<2.5||m>3.5&&m<4.5){ // Gold / Bronze
  vec3 f0=m<2.5?vec3(1.,.76,.35):vec3(.55,.34,.2);
  vec3 rf=reflect(rd,n);float fr=pow(1.-max(dot(n,-rd),0.),5.);
  col=f0*env(rf)*1.4*mix(.4,1.,oc)+f0*1.3*dif*sh*.6+mix(f0,vec3(1),fr)*pow(max(dot(rf,L),0.),30.)*2.*sh+f0*c*(r1+r2)*.9;
 }else if(m<3.5){ // Smaragd
  float fr=pow(1.-max(dot(n,-rd),0.),3.);
  col=vec3(.05,.55,.3)*(.5+.8*fbm(p*20.))+vec3(.3,1.,.6)*fr*.8+vec3(1.)*sp*sh*.8+vec3(.1,.9,.5)*.25;
 }else if(m<5.5){ // Silber
  vec3 rf=reflect(rd,n);
  col=vec3(.85,.88,.95)*env(rf)*1.3*mix(.4,1.,oc)+vec3(.8)*dif*sh*.5+pow(max(dot(rf,L),0.),40.)*2.5*sh+c*(r1+r2)*.8;
 }else{ // Perle
  col=vec3(.95,.92,.9)*(.35+1.1*dif*sh)+c*(r1+r2)*.6+sp*sh*1.5;
 }
 // leichte Tiefenabdunklung unten
 col*=mix(.35,1.,smoothstep(-.55,.15,p.y));
 return col;
}
void main(){
 vec3 acc=vec3(0);int N=max(SPP,1);
 for(int s=0;s<N;s++){
  vec2 off=N>1?vec2(float(s%2),float(s/2%2))*.5-.25:vec2(0);
  vec2 uv=((gl_FragCoord.xy+off)-.5*R)/R.y;
  vec3 ro=vec3(0,.34,3.6),ta=vec3(0,.25,0);
  vec3 ww=normalize(ta-ro),uu=normalize(cross(ww,vec3(0,1,0))),vv=cross(uu,ww);
  vec3 rd=normalize(uv.x*uu+uv.y*vv+2.6*ww);
  acc+=shade(ro,rd,uv);
 }
 vec3 col=acc/float(N);
 col=(col*(2.51*col+.03))/(col*(2.43*col+.59)+.14);
 vec2 q=gl_FragCoord.xy/R;col*=.75+.25*pow(16.*q.x*q.y*(1.-q.x)*(1.-q.y),.2);
 col=pow(clamp(col,0.,1.),vec3(1./2.2));
 col+=(hash(vec3(gl_FragCoord.xy,1.))-.5)*.02;
 o=vec4(col,1);
}
