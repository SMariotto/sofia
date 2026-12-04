/* ===================== VISTA 3D (v4) =====================
   Camisa = duas folhas (frente e costas) coladas na borda e infladas por um perfil circular
   calculado a partir da distância até a borda do molde. Assim o corpo fica volumoso e as
   mangas viram "tubos" mais finos sem nenhum modelo externo.
   Material: MeshPhysicalMaterial com sheen (tecido), mapa de relevo da trama (normalMap repetido)
   e relevo de costuras/gola (bumpMap no tamanho do molde). Oclusão nas bordas e dobras vai como
   cor de vértice. Movimento: vento e respiração no vertex shader + pêndulo no cabide. */
var View3D=(function(){
var T=window.T3,S=0.01;
var BX=30,BY=34,BW=440,BH=496,NX=210,NY=236;
var mask=null,cov=null,dist=null,sleeve=null,hwRow=null,ready=false;

function smooth(a,b,x){var t=Math.max(0,Math.min(1,(x-a)/(b-a)));return t*t*(3-2*t);}
function blur(arr,nx,ny,sig){
  if(sig<=0)return arr;
  var r=Math.ceil(sig*2.5),k=[],s=0,i,x,y,j;
  for(i=-r;i<=r;i++){var v=Math.exp(-i*i/(2*sig*sig));k.push(v);s+=v;}
  for(i=0;i<k.length;i++)k[i]/=s;
  var tmp=new Float32Array(arr.length),out=new Float32Array(arr.length);
  for(y=0;y<ny;y++)for(x=0;x<nx;x++){var a=0;for(j=-r;j<=r;j++){var xx=Math.min(nx-1,Math.max(0,x+j));a+=arr[y*nx+xx]*k[j+r];}tmp[y*nx+x]=a;}
  for(y=0;y<ny;y++)for(x=0;x<nx;x++){var b=0;for(j=-r;j<=r;j++){var yy=Math.min(ny-1,Math.max(0,y+j));b+=tmp[yy*nx+x]*k[j+r];}out[y*nx+x]=b;}
  return out;
}
/* EDT exata (Felzenszwalb-Huttenlocher), separável, em pixels */
function edt1(f,n,d,v,z){
  var k=0,q,s;v[0]=0;z[0]=-1e20;z[1]=1e20;
  for(q=1;q<n;q++){
    s=((f[q]+q*q)-(f[v[k]]+v[k]*v[k]))/(2*q-2*v[k]);
    while(s<=z[k]){k--;s=((f[q]+q*q)-(f[v[k]]+v[k]*v[k]))/(2*q-2*v[k]);}
    k++;v[k]=q;z[k]=s;z[k+1]=1e20;
  }
  k=0;for(q=0;q<n;q++){while(z[k+1]<q)k++;d[q]=(q-v[k])*(q-v[k])+f[v[k]];}
}
function edt(alpha,W,H){
  /* distância de cada pixel de dentro até o pixel de fora mais próximo, com semente subpixel pelo alfa */
  var INF=1e12,g=new Float64Array(W*H),n=Math.max(W,H),f=new Float64Array(n),d=new Float64Array(n),v=new Int32Array(n),z=new Float64Array(n+1),x,y;
  for(var i=0;i<W*H;i++)g[i]=alpha[i]>=0.5?INF:0;
  for(x=0;x<W;x++){for(y=0;y<H;y++)f[y]=g[y*W+x];edt1(f,H,d,v,z);for(y=0;y<H;y++)g[y*W+x]=d[y];}
  for(y=0;y<H;y++){for(x=0;x<W;x++)f[x]=g[y*W+x];edt1(f,W,d,v,z);for(x=0;x<W;x++)g[y*W+x]=d[x];}
  var out=new Float32Array(W*H);
  for(i=0;i<W*H;i++){var a=alpha[i];out[i]=a>=0.5?Math.max(0,Math.sqrt(g[i])-0.5+(a-0.5)):0;}
  return out;
}
function drawAlpha(fill){
  var cv=document.createElement('canvas');cv.width=BW*2;cv.height=BH*2;
  var c=cv.getContext('2d',{willReadFrequently:true});c.setTransform(2,0,0,2,-BX*2,-BY*2);c.fillStyle='#000';fill(c);
  var W=cv.width,H=cv.height,d=c.getImageData(0,0,W,H).data,a=new Float32Array(W*H);
  for(var i=0;i<W*H;i++)a[i]=d[i*4+3]/255;
  return {a:a,W:W,H:H};
}
function bilinear(arr,W,H,px,py){
  px=Math.max(0,Math.min(W-1.001,px));py=Math.max(0,Math.min(H-1.001,py));
  var x0=Math.floor(px),y0=Math.floor(py),fx=px-x0,fy=py-y0,i=y0*W+x0;
  return (arr[i]*(1-fx)+arr[i+1]*fx)*(1-fy)+(arr[i+W]*(1-fx)+arr[i+W+1]*fx)*fy;
}
function toGrid(img,arr,avg){
  var nx=NX+1,ny=NY+1,out=new Float32Array(nx*ny);
  for(var j=0;j<ny;j++)for(var i=0;i<nx;i++){
    var px=i/NX*(img.W-1),py=j/NY*(img.H-1);
    if(avg){var s=0,n=0;for(var dy=-2;dy<=2;dy++)for(var dx=-2;dx<=2;dx++){s+=bilinear(arr,img.W,img.H,px+dx,py+dy);n++;}out[j*nx+i]=s/n;}
    else out[j*nx+i]=bilinear(arr,img.W,img.H,px,py);
  }
  return out;
}
function prepare(outPath,slPath,srPath){
  if(ready)return;
  var nx=NX+1,ny=NY+1,i,j;
  var o=drawAlpha(function(c){c.fill(new Path2D(outPath));});
  cov=toGrid(o,o.a,true);
  mask=new Uint8Array(nx*ny);for(i=0;i<mask.length;i++)mask[i]=cov[i]>=0.5?1:0;
  /* distância só para o volume: corpo prolongado abaixo da barra e mangas além do punho (barra e punho abertos) */
  var e=drawAlpha(function(c){
    c.fill(new Path2D(outPath));c.fillRect(119,470,262,150);
    c.beginPath();c.moveTo(38,214);c.lineTo(108,246);c.lineTo(88,290);c.lineTo(18,258);c.closePath();c.fill();
    c.beginPath();c.moveTo(462,214);c.lineTo(392,246);c.lineTo(412,290);c.lineTo(482,258);c.closePath();c.fill();
  });
  var dpx=edt(e.a,e.W,e.H);                 /* em pixels do canvas 2x */
  dist=toGrid(e,dpx,false);for(i=0;i<dist.length;i++)dist[i]*=0.5;   /* para px do molde */
  dist=blur(dist,nx,ny,1.6);
  var s=drawAlpha(function(c){c.fill(new Path2D(slPath));c.fill(new Path2D(srPath));});
  sleeve=blur(toGrid(s,s.a,false),nx,ny,2.5);
  /* meia-largura do tronco em cada linha (sem mangas), para o corte elíptico */
  hwRow=new Float32Array(ny);
  for(j=0;j<ny;j++){var l=-1,r=-1;for(i=0;i<nx;i++){var k=j*nx+i;if(mask[k]&&sleeve[k]<0.5){if(l<0)l=i;r=i;}}hwRow[j]=l<0?0:(r-l)/NX*BW/2;}
  /* suaviza a largura entre linhas (sem degrau na altura da cava) */
  var hs=new Float32Array(ny);
  for(j=0;j<ny;j++){var sm=0,sw=0;for(var q=-14;q<=14;q++){var jj=Math.max(0,Math.min(ny-1,j+q));if(!hwRow[jj])continue;var w=Math.exp(-q*q/(2*36));sm+=hwRow[jj]*w;sw+=w;}hs[j]=sw?sm/sw:0;}
  hwRow=hs;
  snapSeam(o);
  ready=true;
}
/* costura soldada: cada vértice de fora com vizinho de dentro (8-conexão) vai até o contorno 0.5
   do alfa 2x (bilinear): busca ao longo da normal + 2 passos de Newton, no máximo 1.5 célula.
   Depois, recua o deslocamento de quem inverteria (ou achataria) algum triângulo. */
var snapX=null,snapY=null,seamV=null;
function snapSeam(o){
  var nx=NX+1,ny=NY+1,N=nx*ny,i,j,k,a=blur(o.a,o.W,o.H,0.5),W=o.W,H=o.H;
  snapX=new Float32Array(N);snapY=new Float32Array(N);seamV=new Uint8Array(N);
  var cx=2*BW/NX,cy=2*BH/NY; /* px do alfa 2x por célula */
  function A(gx,gy){return bilinear(a,W,H,gx*cx-0.5,gy*cy-0.5);}
  var hh=0.06,NRM=[0,0];
  function normal(i,j,k,inside){ /* direção para dentro: centro de massa do alfa num disco de 2 células */
    var gx=0,gy=0,rr,an;
    for(rr=0.7;rr<2.2;rr+=0.7)for(an=0;an<16;an++){var c=Math.cos(an*Math.PI/8),s_=Math.sin(an*Math.PI/8),v=A(i+c*rr,j+s_*rr);gx+=v*c;gy+=v*s_;}
    var gl=Math.sqrt(gx*gx+gy*gy);if(gl>0.05){NRM[0]=gx/gl;NRM[1]=gy/gl;return true;}
    gx=0;gy=0;
    if(i>0&&i<NX)gx=(cov[k+1]-cov[k-1])/2;
    if(j>0&&j<NY)gy=(cov[k+nx]-cov[k-nx])/2;
    gl=Math.sqrt(gx*gx+gy*gy);
    if(gl<1e-6){var m=inside?0:1;gx=(i<NX&&mask[k+1]===m?1:0)-(i>0&&mask[k-1]===m?1:0);gy=(j<NY&&mask[k+nx]===m?1:0)-(j>0&&mask[k-nx]===m?1:0);if(inside){gx=-gx;gy=-gy;}gl=Math.sqrt(gx*gx+gy*gy);if(gl<1e-6)return false;}
    NRM[0]=gx/gl;NRM[1]=gy/gl;return true;
  }
  function edgeV(i,j,k,m){return (i>0&&mask[k-1]===m)||(i<NX&&mask[k+1]===m)||(j>0&&mask[k-nx]===m)||(j<NY&&mask[k+nx]===m);}
  for(k=0;k<N;k++){snapX[k]=k%nx;snapY[k]=(k-k%nx)/nx;}
  /* 1) vértice de dentro que o box-filter pôs dentro mas o alfa fino deixa fora: entra até 0.08 célula além do contorno */
  for(j=0;j<ny;j++)for(i=0;i<nx;i++){
    k=j*nx+i;if(!mask[k]||!edgeV(i,j,k,0))continue;
    if(!normal(i,j,k,true))continue;var gx=NRM[0],gy=NRM[1];
    if(A(i-gx*0.08,j-gy*0.08)>=0.5)continue;
    for(var t=0;t<=0.6;t+=1/64){if(A(i+gx*(t-0.08),j+gy*(t-0.08))>=0.5)break;}
    if(t>0.6)continue;snapX[k]=i+gx*t;snapY[k]=j+gy*t;
  }
  /* 2) vértice de fora com vizinho de dentro: até o contorno */
  for(j=0;j<ny;j++)for(i=0;i<nx;i++){
    k=j*nx+i;if(mask[k])continue;
    if(!edgeV(i,j,k,1)&&!((i>0&&j>0&&mask[k-nx-1])||(i<NX&&j>0&&mask[k-nx+1])||(i>0&&j<NY&&mask[k+nx-1])||(i<NX&&j<NY&&mask[k+nx+1])))continue;
    seamV[k]=1;
    if(!normal(i,j,k,false))continue;var gx=NRM[0],gy=NRM[1];
    /* chute: primeira travessia de 0.5 ao longo da normal (passo 1/32 de célula) */
    var px=i,py=j,prev=A(i,j),found=false;
    if(prev>=0.5)found=true;
    else for(t=1/32;t<=1.5+1e-6;t+=1/32){var v=A(i+gx*t,j+gy*t);if(v>=0.5){var tt=t-1/32+(0.5-prev)/Math.max(1e-6,v-prev)/32;px=i+gx*tt;py=j+gy*tt;found=true;break;}prev=v;}
    if(!found){var m=Math.min(1.0,(0.5-cov[k])*1.6);px=i+gx*m;py=j+gy*m;}
    /* 2 passos de Newton em 2D: p += (0.5-a)·∇a/|∇a|² */
    for(var it=0;it<2;it++){
      var av=A(px,py),dx=(A(px+hh,py)-A(px-hh,py))/(2*hh),dy=(A(px,py+hh)-A(px,py-hh))/(2*hh),g2=dx*dx+dy*dy;
      if(g2<1e-4)break;
      px+=(0.5-av)*dx/g2;py+=(0.5-av)*dy/g2;
    }
    var ddx=px-i,ddy=py-j,dl=Math.sqrt(ddx*ddx+ddy*ddy);
    if(dl>1.5){ddx*=1.5/dl;ddy*=1.5/dl;}
    snapX[k]=i+ddx;snapY[k]=j+ddy;
  }
  /* sem triângulo invertido ou achatado: recua (x0.75) quem participa de um ruim */
  var ok=function(q){return mask[q]||seamV[q];};
  function area(p,q,r){return (snapX[q]-snapX[p])*(snapY[r]-snapY[p])-(snapY[q]-snapY[p])*(snapX[r]-snapX[p]);}
  for(var pass=0;pass<24;pass++){
    var bad=0;
    for(j=0;j<NY;j++)for(i=0;i<NX;i++){
      var a0=j*nx+i,b0=a0+1,c0=a0+nx,d0=c0+1,tri=[[a0,b0,c0],[b0,d0,c0]];
      for(var q=0;q<2;q++){var T3=tri[q];
        if(!(ok(T3[0])&&ok(T3[1])&&ok(T3[2])&&(mask[T3[0]]||mask[T3[1]]||mask[T3[2]])))continue;
        if(area(T3[0],T3[1],T3[2])>0.004)continue;
        bad++;
        for(var e=0;e<3;e++){var v0=T3[e];if(!seamV[v0])continue;var gi=v0%nx,gj=(v0-gi)/nx;
          if(pass<23){snapX[v0]=gi+(snapX[v0]-gi)*0.75;snapY[v0]=gj+(snapY[v0]-gj)*0.75;}else{snapX[v0]=gi;snapY[v0]=gj;}}
      }
    }
    if(!bad)break;
  }
}

/* ruído de valor suave (determinístico) para dobras com acaso */
function hash2(x,y){var h=Math.sin(x*127.1+y*311.7)*43758.5453;return h-Math.floor(h);}
function vnoise(x,y){
  var x0=Math.floor(x),y0=Math.floor(y),fx=x-x0,fy=y-y0;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);
  var a=hash2(x0,y0),b=hash2(x0+1,y0),c=hash2(x0,y0+1),d=hash2(x0+1,y0+1);
  return ((a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy)*2-1;
}
function foldAt(x,y,amt,sc){
  if(!amt)return 0;
  var ax=Math.abs(x-250),lo=smooth(200,520,y);
  var drape=(vnoise(x/62,y/170)*0.8+vnoise(x/31+9,y/85+3)*0.35)*lo;
  var diag=Math.exp(-Math.pow((ax-118+(y-250)*0.5)/10,2))*smooth(230,260,y)*(1-smooth(330,380,y));
  var pit=-Math.exp(-Math.pow((ax-118)/22,2))*Math.exp(-Math.pow((y-250)/40,2));
  var waist=sc.waist?Math.sin(y*0.16+vnoise(x/40,1)*2)*smooth(320,345,y)*(1-smooth(370,395,y))*0.3*Math.max(0,vnoise(x/45,y/25+7)+0.3)*smooth(30,90,ax):0;
  var hang=sc.hang?Math.exp(-Math.pow((ax-70-(y-60)*0.55)/12,2))*smooth(60,90,y)*(1-smooth(200,260,y))*-1.2:0;
  return amt*(drape+diag*0.9+pit*0.8+waist+hang);
}
/* perfil do manequim (raio em função de Y), o mesmo usado no torso de madeira */
var TORSO=[[.78,-1.2],[.84,-.4],[.78,.5],[.88,1.35],[1.0,1.9],[.78,2.22],[.24,2.38],[.17,2.48]];
var TORSO_SX=1.12,TORSO_SZ=.42;
function torsoR(Y){
  if(Y<TORSO[0][1]||Y>TORSO[TORSO.length-1][1])return 0;
  for(var i=0;i<TORSO.length-1;i++){var a=TORSO[i],b=TORSO[i+1];if(Y>=a[1]&&Y<=b[1]){var t=(Y-a[1])/(b[1]-a[1]);t=t*t*(3-2*t);return a[0]+(b[0]-a[0])*t;}}
  return 0;
}

/* UV por comprimento de arco em cada linha (só no tronco, abaixo da cava): o planar x/500 borra a estampa
   onde a folha vira para a costura. Do centro para fora, du = (1-w)·dx + w·k·ds, com w=0 no miolo
   (escudo e número intactos) e nas mangas, e k escolhido para que o fim da linha (costura) continue
   em x/500. O ds é a média de frente e costas: as duas folhas têm o mesmo u em todo vértice comum. */
function reparamUV(pos,uv,xs,ys,seam,N){
  var nx=NX+1,ny=NY+1,ic=NX/2,j,i,k,dir;
  var ok=function(q){return mask[q]||seam[q];};
  for(j=0;j<ny;j++){
    var kc=j*nx+ic;if(!ok(kc))continue;
    var yw=smooth(190,240,ys[kc]);if(yw<=0)continue;
    var hw=Math.max(40,hwRow[j]||0);
    for(dir=-1;dir<=1;dir+=2){
      var run=[kc];for(i=ic+dir;i>=0&&i<=NX;i+=dir){k=j*nx+i;if(!ok(k))break;run.push(k);}
      if(run.length<3)continue;
      var P=0,Q=0,n=run.length,wv=new Float32Array(n),q;
      for(q=0;q<n;q++){k=run[q];wv[q]=yw*smooth(0.45,0.85,Math.abs(xs[k]-250)/hw)*(1-smooth(0.05,0.35,sleeve[k]));}
      var dxs=new Float32Array(n),dss=new Float32Array(n),wm=new Float32Array(n);
      for(q=1;q<n;q++){
        var a=run[q-1],b=run[q],ds=0;
        for(var sd=0;sd<2;sd++){var pa=(sd*N+a)*3,pb=(sd*N+b)*3,ex=pos[pb]-pos[pa],ey=pos[pb+1]-pos[pa+1],ez=pos[pb+2]-pos[pa+2];ds+=Math.sqrt(ex*ex+ey*ey+ez*ez)/S*0.5;}
        var dx=dir*(xs[b]-xs[a]);if(dx<0)ds=-ds;
        dxs[q]=dx;dss[q]=ds;wm[q]=(wv[q-1]+wv[q])*0.5;P+=(1-wm[q])*dx;Q+=wm[q]*ds;
      }
      var u=dir*(xs[kc]-250),Tt=dir*(xs[run[n-1]]-250)-u;
      if(Q<1e-3)continue;
      var kk=(Tt-P)/Q;if(!(kk>0.3&&kk<=1.05))continue;
      for(q=1;q<n;q++){u+=(1-wm[q])*dxs[q]+wm[q]*kk*dss[q];k=run[q];
        var X=250+dir*u;uv[k*2]=X/500;uv[(N+k)*2]=1-X/500;}
    }
  }
}
function gridAt(arr,fx,fy){
  var nx=NX+1,i0=Math.max(0,Math.min(NX-1,Math.floor(fx))),j0=Math.max(0,Math.min(NY-1,Math.floor(fy))),ax=Math.max(0,Math.min(1,fx-i0)),ay=Math.max(0,Math.min(1,fy-j0)),k=j0*nx+i0;
  return (arr[k]*(1-ax)+arr[k+1]*ax)*(1-ay)+(arr[k+nx]*(1-ax)+arr[k+nx+1]*ax)*ay;
}
function buildSheets(sc){
  var nx=NX+1,ny=NY+1,N=nx*ny,R=sc.depth,i,j,k;
  var pos=new Float32Array(N*2*3),uv=new Float32Array(N*2*2),col=new Float32Array(N*2*3),seam=new Uint8Array(N),hz=new Float32Array(N);
  var gdx=new Float32Array(N),gdy=new Float32Array(N),xs=new Float32Array(N),ys=new Float32Array(N);
  for(j=0;j<ny;j++)for(i=0;i<nx;i++){
    k=j*nx+i;
    /* direção de saída pela distância (para a normal da costura) */
    if(i>0&&i<NX)gdx[k]=-(dist[k+1]-dist[k-1]);
    if(j>0&&j<NY)gdy[k]=-(dist[k+nx]-dist[k-nx]);
    var fx=snapX[k],fy=snapY[k];seam[k]=seamV[k];
    var x=BX+fx/NX*BW,y=BY+fy/NY*BH;xs[k]=x;ys[k]=y;
    /* altura pela distância lida no ponto já ajustado ao contorno (borda aberta de punho e barra sem degrau) */
    var dd=(mask[k]||seam[k])?gridAt(dist,fx,fy):0,t=Math.min(dd,R)/R,sw=(mask[k]||seam[k])?gridAt(sleeve,fx,fy):sleeve[k];
    var hD=R*Math.pow(Math.max(0,1-(1-t)*(1-t)),0.6);
    /* corte elíptico do tronco: peito cheio, cintura menor, barra solta */
    var hw=hwRow[j]||1,Rc=(R/48)*(44+8*Math.exp(-Math.pow((y-170)/90,2))-4*smooth(380,520,y));
    var ex=Math.min(1,Math.abs(x-250)/Math.max(20,hw)),hE=Rc*Math.sqrt(Math.max(0,1-ex*ex));
    var h=hD+(Math.min(hD,hE)-hD)*0.6*(1-sw);
    h=Math.min(h,hD*1.0);
    h*=1-sw*(1-sc.sleeveFlat);
    var wrap=-sc.wrap*Math.pow(Math.min(1,Math.abs(x-250)/150),2)*(1-sw*0.5);
    var fz=foldAt(x,y,sc.fold,sc)*Math.min(1,dd/14);
    var flare=1+0.04*smooth(400,525,y);
    var X=(x-250)*S*flare+fz*0.3*S*smooth(420,520,y),Y=(300-y)*S,Zs=0;
    /* mangas caindo: giro em volta da cava, pesando pela máscara da manga */
    if(sw>0.01&&sc.drop){
      var side=x<250?1:-1,px=side>0?-1.42:1.42,py=1.48,th=side*sc.drop*Math.PI/180*smooth(-0.15,0.5,side*(px-X));
      var dx=X-px,dy=Y-py,cs=Math.cos(th),sn=Math.sin(th);X=px+dx*cs-dy*sn;Y=py+dx*sn+dy*cs;Zs=-sc.sleeveBack*sw;
    }
    var zF=(h+fz+wrap)*S+Zs,zB=(-h*sc.backFlat-fz*0.7+wrap)*S+Zs;
    /* costura lateral e do ombro: frente e costas na mesma profundidade (sem fenda) */
    if((seam[k]||(mask[k]&&cov[k]<0.75))&&dist[k]<5){var zm=(zF+zB)/2;zF=zB=zm;}
    /* o manequim nunca atravessa a camisa */
    if(sc.mannequin&&sw<0.5){
      var rt=torsoR(Y);
      if(rt>0){var ax=X/(rt*TORSO_SX);if(Math.abs(ax)<1){var tz=rt*TORSO_SZ*Math.sqrt(1-ax*ax)+0.03;zF=Math.max(zF,tz);zB=Math.min(zB,-tz);}}
    }
    hz[k]=zF;
    pos[k*3]=X;pos[k*3+1]=Y;pos[k*3+2]=zF;
    pos[(N+k)*3]=X;pos[(N+k)*3+1]=Y;pos[(N+k)*3+2]=zB;
    uv[k*2]=x/500;uv[k*2+1]=1-y/560;
    uv[(N+k)*2]=1-x/500;uv[(N+k)*2+1]=1-y/560;
    var pit=Math.exp(-Math.pow((Math.abs(x-250)-120)/18,2))*Math.exp(-Math.pow((y-225)/30,2));
    col[k*3]=(0.84+0.16*smooth(0,R*0.5,dd))*(1-0.22*pit);
  }
  /* oclusão de cavidade: laplaciano da altura escurece o fundo das dobras */
  var kk=40/R/S;
  for(j=0;j<ny;j++)for(i=0;i<nx;i++){
    k=j*nx+i;var ao=col[k*3];
    if(i>0&&i<NX&&j>0&&j<NY&&mask[k]){var lap=(hz[k-1]+hz[k+1]+hz[k-nx]+hz[k+nx])/4-hz[k];ao*=1-0.35*Math.max(0,Math.min(1,lap*kk));}
    col[k*3]=col[k*3+1]=col[k*3+2]=ao;col[(N+k)*3]=col[(N+k)*3+1]=col[(N+k)*3+2]=ao;
  }
  reparamUV(pos,uv,xs,ys,seam,N);
  /* triângulos: só os que têm todos os vértices dentro ou puxados para a borda (sem inversão) */
  var ok=function(q){return mask[q]||seam[q];},fi=[],bi=[];
  for(j=0;j<NY;j++)for(i=0;i<NX;i++){
    var a=j*nx+i,b=a+1,c=a+nx,d=c+1;
    if(ok(a)&&ok(c)&&ok(b)&&(mask[a]||mask[b]||mask[c])){fi.push(a,c,b);bi.push(N+a,N+b,N+c);}
    if(ok(b)&&ok(c)&&ok(d)&&(mask[b]||mask[c]||mask[d])){fi.push(b,c,d);bi.push(N+b,N+d,N+c);}
  }
  var geos=[fi,bi].map(function(ix){
    var g=new T.BufferGeometry();
    g.setAttribute('position',new T.BufferAttribute(pos.slice(),3));
    g.setAttribute('uv',new T.BufferAttribute(uv.slice(),2));
    g.setAttribute('color',new T.BufferAttribute(col.slice(),3));
    g.setIndex(ix);g.computeVertexNormals();return g;
  });
  /* perto da costura lateral a normal gira suavemente para fora: costura sem vinco nem linha clara */
  geos.forEach(function(g,sd){
    var nrm=g.attributes.normal.array,off=sd*N;
    for(k=0;k<N;k++){
      if(!(mask[k]||seam[k]))continue;
      var w=1-smooth(0,R*0.25,dist[k]);if(w<=0.001)continue;
      var ox=gdx[k],oy=-gdy[k],l=Math.sqrt(ox*ox+oy*oy);if(l<1e-6)continue;ox/=l;oy/=l;
      var p=(off+k)*3,nx_=nrm[p]+(ox-nrm[p])*w,ny_=nrm[p+1]+(oy-nrm[p+1])*w,nz_=nrm[p+2]*(1-w),nl=Math.sqrt(nx_*nx_+ny_*ny_+nz_*nz_)||1;
      nrm[p]=nx_/nl;nrm[p+1]=ny_/nl;nrm[p+2]=nz_/nl;
    }
    g.attributes.normal.needsUpdate=true;
  });
  function zAt(side,x,y){
    var gi=(x-BX)/BW*NX,gj=(y-BY)/BH*NY,i0=Math.max(0,Math.min(NX-1,Math.floor(gi))),j0=Math.max(0,Math.min(NY-1,Math.floor(gj))),fx=Math.min(1,Math.max(0,gi-i0)),fy=Math.min(1,Math.max(0,gj-j0)),o=side*N;
    function z(ii,jj){return pos[(o+jj*nx+ii)*3+2];}
    return (z(i0,j0)*(1-fx)+z(i0+1,j0)*fx)*(1-fy)+(z(i0,j0+1)*(1-fx)+z(i0+1,j0+1)*fx)*fy;
  }
  return {geos:geos,zAt:zAt};
}

/* ---------- relevo da trama (tile 256 px, normal map gerado por Sobel) ---------- */
var weaveCache={};
function weaveHeight(type){
  var n=256,c=document.createElement('canvas');c.width=c.height=n;var x=c.getContext('2d',{willReadFrequently:true}),i,j;
  x.fillStyle='#808080';x.fillRect(0,0,n,n);
  function noise(a){var im=x.getImageData(0,0,n,n),d=im.data,s=7;for(i=0;i<d.length;i+=4){s=(s*16807)%2147483647;var v=(s/2147483647-.5)*a;d[i]+=v;d[i+1]+=v;d[i+2]+=v;}x.putImageData(im,0,0);}
  if(type==='malha'){ /* pontos em V do jersey */
    x.lineCap='round';
    for(j=-1;j<33;j++)for(i=-1;i<33;i++){var cx=i*8,cy=j*8;
      x.strokeStyle='#d8d8d8';x.lineWidth=2.6;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+4,cy+7);x.lineTo(cx+8,cy);x.stroke();
      x.strokeStyle='#3a3a3a';x.lineWidth=.9;x.beginPath();x.moveTo(cx+4,cy+7.6);x.lineTo(cx+4,cy+8.4);x.stroke();}
    noise(10);
  }else if(type==='furinhos'){
    x.fillStyle='#b0b0b0';x.fillRect(0,0,n,n);
    for(j=0;j<32;j++)for(i=0;i<32;i++){var ox=(j%2)*4;x.fillStyle='#202020';x.beginPath();x.arc(i*8+ox+2,j*8+2,1.7,0,7);x.fill();}
    noise(14);
  }else if(type==='favo'){
    x.strokeStyle='#e0e0e0';x.lineWidth=2.2;var R=9,w=R*1.732;
    for(j=-1;j<22;j++)for(i=-1;i<18;i++){var hx=i*w+(j%2)*w/2,hy=j*R*1.5;x.beginPath();for(var a=0;a<7;a++){var an=Math.PI/6+a*Math.PI/3;x.lineTo(hx+Math.cos(an)*R,hy+Math.sin(an)*R);}x.stroke();}
    noise(8);
  }else if(type==='canelado'){
    for(i=0;i<n;i+=4){var g=x.createLinearGradient(i,0,i+4,0);g.addColorStop(0,'#404040');g.addColorStop(.5,'#d0d0d0');g.addColorStop(1,'#404040');x.fillStyle=g;x.fillRect(i,0,4,n);}
    noise(6);
  }else if(type==='ripstop'){
    for(j=0;j<n;j+=2){x.fillStyle=j%4?'#909090':'#707070';x.fillRect(0,j,n,1);}
    x.strokeStyle='#e8e8e8';x.lineWidth=1.6;for(i=0;i<=n;i+=32){x.beginPath();x.moveTo(i,0);x.lineTo(i,n);x.stroke();x.beginPath();x.moveTo(0,i);x.lineTo(n,i);x.stroke();}
    noise(10);
  }else if(type==='cetim'){
    for(i=-n;i<n*2;i+=3){x.strokeStyle=(i/3)%2?'#9a9a9a':'#707070';x.lineWidth=1.5;x.beginPath();x.moveTo(i,0);x.lineTo(i+n*0.3,n);x.stroke();}
    noise(4);
  }else if(type==='granulado'){
    noise(70);
  }else{
    noise(16);
  }
  return c;
}
function heightToNormal(hc,strength){
  var n=hc.width,src=hc.getContext('2d',{willReadFrequently:true}).getImageData(0,0,n,n).data,o=document.createElement('canvas');o.width=o.height=n;
  var ox=o.getContext('2d'),im=ox.createImageData(n,n),d=im.data;
  function h(x,y){x=(x+n)%n;y=(y+n)%n;return src[(y*n+x)*4]/255;}
  for(var y=0;y<n;y++)for(var x=0;x<n;x++){
    var dx=(h(x+1,y-1)+2*h(x+1,y)+h(x+1,y+1))-(h(x-1,y-1)+2*h(x-1,y)+h(x-1,y+1));
    var dy=(h(x-1,y+1)+2*h(x,y+1)+h(x+1,y+1))-(h(x-1,y-1)+2*h(x,y-1)+h(x+1,y-1));
    var nx=-dx*strength,ny=dy*strength,nz=1,l=Math.sqrt(nx*nx+ny*ny+nz*nz),p=(y*n+x)*4;
    d[p]=(nx/l*.5+.5)*255;d[p+1]=(ny/l*.5+.5)*255;d[p+2]=(nz/l*.5+.5)*255;d[p+3]=255;
  }
  ox.putImageData(im,0,0);return o;
}
function weaveTexture(type){
  if(weaveCache[type])return weaveCache[type];
  var t=new T.CanvasTexture(heightToNormal(weaveHeight(type),2.2));t.generateMipmaps=true;
  t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.NoColorSpace;
  var tile={malha:64,furinhos:56,favo:80,canelado:52,ripstop:72,cetim:56,granulado:60,liso:64}[type]||36;
  t.repeat.set(500/tile,560/tile);t.anisotropy=8;
  weaveCache[type]=t;return t;
}
var FABRIC_PHYS={
  liso:{rough:.84,sheen:.3,sheenRough:.5},malha:{rough:.86,sheen:.38,sheenRough:.7},furinhos:{rough:.78,sheen:.3,sheenRough:.4},
  favo:{rough:.8,sheen:.32,sheenRough:.45},canelado:{rough:.88,sheen:.42,sheenRough:.55},ripstop:{rough:.6,sheen:.2,sheenRough:.3},
  granulado:{rough:.94,sheen:.5,sheenRough:.7},cetim:{rough:.36,sheen:.22,sheenRough:.25}
};

function floorTex(){
  var c=document.createElement('canvas');c.width=c.height=256;var x=c.getContext('2d');
  var g=x.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'#fff');g.addColorStop(.45,'#bbb');g.addColorStop(1,'#000');
  x.fillStyle=g;x.fillRect(0,0,256,256);return new T.CanvasTexture(c);
}
function radialTex(){
  var c=document.createElement('canvas');c.width=c.height=128;var x=c.getContext('2d');
  var g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(0,0,0,.6)');g.addColorStop(.55,'rgba(0,0,0,.22)');g.addColorStop(1,'rgba(0,0,0,0)');
  x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c);
}
function woodTex(){
  var c=document.createElement('canvas');c.width=64;c.height=512;var x=c.getContext('2d');
  x.fillStyle='#a27a4c';x.fillRect(0,0,64,512);
  for(var i=0;i<90;i++){var y=Math.random()*512;x.strokeStyle='rgba('+(60+Math.random()*40|0)+',35,15,'+(.08+Math.random()*.15)+')';x.lineWidth=.5+Math.random()*2.5;x.beginPath();x.moveTo(0,y);x.bezierCurveTo(20,y+Math.random()*8-4,44,y+Math.random()*8-4,64,y+Math.random()*6-3);x.stroke();}
  var t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;return t;
}

var SCENES={
  vitrine:{label:'Manequim de vitrine',depth:48,wrap:18,fold:2.5,amp:0,backFlat:.9,sleeveFlat:.62,drop:10,sleeveBack:.06,mannequin:true,waist:true,bg:'radial-gradient(ellipse at 50% 38%,#55575b 0%,#26282b 55%,#121315 100%)',floor:'#1d1e20',cam:[3.0,0.1,13.6],tgt:[0,-0.05,0],env:.45,exp:1.0,ground:-2.995},
  invisivel:{label:'Manequim invisível',depth:44,wrap:18,fold:3.5,amp:0.012,backFlat:.88,sleeveFlat:.6,drop:12,sleeveBack:.04,bg:'radial-gradient(ellipse at 50% 40%,#fbfaf8 0%,#e4e1dc 65%,#cfcbc4 100%)',floor:'#dcd8d1',cam:[3.0,0.3,11.8],tgt:[0,-0.05,0],env:.5,exp:.95,ground:-2.75},
  cabide:{label:'Cabide',depth:13,wrap:3,fold:4,amp:0.02,backFlat:1,sleeveFlat:.75,drop:22,sleeveBack:0,hang:true,bg:'radial-gradient(ellipse at 50% 30%,#efe6d6 0%,#d9cdb9 70%,#c3b59d 100%)',floor:null,wall:-0.9,cam:[3.0,0.7,12.8],tgt:[0,0.4,0],env:.5,exp:.95,ground:null}
};
/* bordas da gola em coordenadas do molde (iguais aos furos recortados na textura) */
var COLLAR3D={
  v:{front:[[188,52],[250,123],[312,52]],frontType:'line'},
  redonda:{front:[[190,52],[250,108],[310,52]],frontType:'quad'},
  back:[[312,50],[250,64],[188,50]]
};

/* gola polo: furos do decote (a textura da polo vem sem furo), carcela e botões, em coordenadas do molde */
var POLO={holeF:'M194 50 L250 104 L306 50 L306 16 L194 16 Z',holeB:'M192 50 Q250 64 308 50 L308 16 L192 16 Z',
  A:[180,46],Bp:[252,106],Cp:[240,126],D:[174,72],Bs:[193,51],Be:[249,103],plk:[237,104,263,186],btn:[124,156]};
/* cadarço: colarinho de polo menor, fenda em V até y 136 amarrada por cordão (sem carcela) */
var CAD={holeF:'M194 50 L243 94 L250 136 L257 94 L306 50 L306 16 L194 16 Z',
  A:[180,46],Bp:[244,100],Cp:[236,118],D:[174,72],Bs:[193,51],Be:[243,94],eye:[96,108,120,131]};
function cadEdge(y){return 243+7*(y-94)/42;}   /* borda esquerda da fenda */
/* golas novas */
var CROSS={up:[[188,52],[256,148]],low:[[312,52],[246,144]],w:13};      /* transpassada: aba de cima (cor) e de baixo (cor 2) */
var HENLEY={plk:[241,82,259,150],btn:[98,117,136]};
function holeEdgeY(x,front){ /* borda do furo: frente = curva da redonda, costas = arco de trás */
  if(front){var t=(x-190)/120;return 52+112*t*(1-t);}
  var u=(x-192)/116;return 50+28*u*(1-u);
}
/* pescoço do manequim (cilindro .17→.14, z×.9, de Y 2.46 a 3.02): nada da gola entra nele */
function clearNeck(p,mg){
  if(p.y<2.38)return p;
  var r=p.y<2.46?.17:Math.max(.14,.17-.03*(p.y-2.46)/.56),ax=r+mg,az=r*.9+mg,e=Math.sqrt(p.x*p.x/(ax*ax)+p.z*p.z/(az*az));
  if(e<1&&e>1e-6){p.x/=e;p.z/=e;}
  return p;
}
function circ(d,e){var q=Math.min(1,Math.max(0,d/e));return Math.sqrt(1-(1-q)*(1-q));}
/* placa com espessura e borda arredondada a partir de uma superfície média M[i][j] (i ao longo, j através):
   em cima M+n·h, embaixo M-n·h, com h→0 no contorno (as duas faces se fecham sem parede) */
function slabNormals(M){
  var ni=M.length,nj=M[0].length,i,j,nrm=[];
  for(i=0;i<ni;i++){nrm.push([]);for(j=0;j<nj;j++){
    var a=M[Math.min(ni-1,i+1)][j].clone().sub(M[Math.max(0,i-1)][j]),b=M[i][Math.min(nj-1,j+1)].clone().sub(M[i][Math.max(0,j-1)]);
    nrm[i].push(a.cross(b).normalize());}}
  return nrm;
}
/* linha sobre a face de fora da placa (para o friso): coluna j, um pouco acima da superfície */
function slabLine(M,H,j,lift){
  var nrm=slabNormals(M),o=[];
  for(var i=0;i<M.length;i++){var p=M[i][j],n=nrm[i][j].clone(),rad=new T.Vector3(p.x,.15,p.z);if(n.dot(rad)<0)n.negate();o.push(p.clone().addScaledVector(n,H[i][j]+lift));}
  return o;
}
function slabGeometry(M,H,UV){
  var ni=M.length,nj=M[0].length,i,j,P=[],U=[],idx=[],nrm=slabNormals(M);
  for(var sd=0;sd<2;sd++)for(i=0;i<ni;i++)for(j=0;j<nj;j++){
    var q=M[i][j].clone().addScaledVector(nrm[i][j],(sd?-1:1)*H[i][j]);P.push(q.x,q.y,q.z);U.push(UV[i][j][0],UV[i][j][1]);}
  var off=ni*nj;
  for(i=0;i<ni-1;i++)for(j=0;j<nj-1;j++){
    var a0=i*nj+j,b0=(i+1)*nj+j,c0=i*nj+j+1,d0=(i+1)*nj+j+1;
    idx.push(a0,b0,c0,b0,d0,c0);idx.push(off+a0,off+c0,off+b0,off+b0,off+c0,off+d0);
  }
  var g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(P),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(U),2));g.setIndex(idx);g.computeVertexNormals();
  return g;
}
/* amostras mais densas perto das pontas (para arredondar a borda) */
function edgeSamples(n,fine){
  var o=[0],f=fine||[.004,.012,.025,.045],i;
  for(i=0;i<f.length;i++)o.push(f[i]);
  var a=f[f.length-1]*2;for(i=0;i<=n;i++){var v=a+(1-2*a)*i/n;o.push(v);}
  for(i=f.length-1;i>=0;i--)o.push(1-f[i]);o.push(1);return o;
}

/* estúdio procedural: caixa cinza escura com três softboxes (topo-frente e laterais) */
function studioEnv(){
  var s=new T.Scene();
  var room=new T.Mesh(new T.BoxGeometry(20,14,20),new T.MeshBasicMaterial({color:new T.Color(.18,.18,.18),side:T.BackSide}));s.add(room);
  function box(w,h,x,y,z,ry,rx,k){var m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(k,k,k*.97),side:T.DoubleSide}));m.position.set(x,y,z);m.rotation.set(rx||0,ry||0,0);m.lookAt(0,0,0);s.add(m);}
  box(6,3,0,5.5,6,0,0,4);box(1,5,-8,1,2,0,0,2.5);box(1,5,8,1,-1,0,0,2.5);box(4,1,0,-4,5,0,0,.6);
  return s;
}
function create(container){
  var W=container.clientWidth||600,H=container.clientHeight||600;
  var r=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
  r.setPixelRatio(Math.min(2,window.devicePixelRatio||1));r.setSize(W,H);r.setClearColor(0x000000,0);
  r.toneMapping=T.NeutralToneMapping;r.toneMappingExposure=1;
  container.appendChild(r.domElement);r.domElement.style.display='block';
  var scene=new T.Scene(),cam=new T.PerspectiveCamera(28,W/H,.1,100);
  var pm=new T.PMREMGenerator(r),envTex=pm.fromScene(studioEnv(),.02).texture;scene.environment=envTex;
  var ctl=new T.OrbitControls(cam,r.domElement);
  ctl.enableDamping=true;ctl.dampingFactor=.08;ctl.enablePan=false;ctl.minDistance=6;ctl.maxDistance=22;ctl.minPolarAngle=.5;ctl.maxPolarAngle=2.4;
  var key=new T.DirectionalLight(0xfff6ea,2.6),fill=new T.DirectionalLight(0xdfe8ff,.4),rim=new T.DirectionalLight(0xffffff,1.3),rim2=new T.DirectionalLight(0xffffff,.9);
  key.position.set(2.2,9,4);fill.position.set(-5,1,3);rim.position.set(-1,3,-6);rim2.position.set(5,2,-4);
  r.shadowMap.enabled=true;r.shadowMap.type=T.VSMShadowMap;
  key.castShadow=true;key.shadow.mapSize.set(1024,1024);
  var sc0=key.shadow.camera;sc0.left=-3.6;sc0.right=3.6;sc0.top=4.2;sc0.bottom=-3.6;sc0.near=.5;sc0.far=20;
  key.shadow.bias=-0.0004;key.shadow.normalBias=0.03;key.shadow.radius=10;key.shadow.blurSamples=12;
  scene.add(key,fill,rim,rim2);
  var rig=new T.Group(),inner=new T.Group(),shirt=new T.Group(),extra=new T.Group(),ground=new T.Group();
  rig.add(inner);inner.add(shirt,extra);scene.add(rig,ground);
  var tex={f:null,b:null,bf:null,bb:null,rf:null,rb:null},mats=[],curScene='vitrine',built='',active=false,raf=0,shadowTex=radialTex(),wood=null,floorAlpha=null,shadowDirty=true,labelTex=null;
  var fabric='malha',fabricAmt=.45,sheenCol=new T.Color(1,1,1),motion=true,t0=performance.now(),uni={uTime:{value:0},uAmp:{value:0}},collarOpt={type:'v',color:'#c9a302'},zAt=null,bodyColor=null;

  function makeMat(map,bump,rough){
    var ph=FABRIC_PHYS[fabric]||FABRIC_PHYS.malha;
    var m=new T.MeshPhysicalMaterial({map:map,vertexColors:true,roughness:ph.rough,metalness:0,sheen:ph.sheen,sheenRoughness:ph.sheenRough,sheenColor:sheenCol,
      roughnessMap:rough,specularIntensity:.35,normalMap:weaveTexture(fabric),normalScale:new T.Vector2(.15+fabricAmt*.5,.15+fabricAmt*.5),bumpMap:bump,bumpScale:2.2,
      envMapIntensity:SCENES[curScene].env,side:T.DoubleSide,alphaTest:.5,shadowSide:T.DoubleSide});
    m.onBeforeCompile=function(sh){
      sh.uniforms.uTime=uni.uTime;sh.uniforms.uAmp=uni.uAmp;
      sh.vertexShader='uniform float uTime;uniform float uAmp;\n'+sh.vertexShader.replace('#include <begin_vertex>',
        '#include <begin_vertex>\nfloat w=(1.0-smoothstep(-2.3,-1.4,position.y))+0.7*smoothstep(1.5,2.0,abs(position.x));\n'
        +'transformed.z+=uAmp*w*(sin(uTime*1.25+position.y*2.2+position.x*0.9)*0.6+sin(uTime*2.05+position.x*2.6-position.y)*0.4);\n'
        +'transformed.x+=uAmp*0.35*w*sin(uTime*0.85+position.y*1.6);');
      sh.fragmentShader=sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\nif(!gl_FrontFacing){diffuseColor.rgb=mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),.88)*0.45;}');
    };
    m.customProgramCacheKey=function(){return 'pds-cloth';};
    return m;
  }
  function disposeGroup(g){while(g.children.length){var c=g.children.pop();if(c.geometry)c.geometry.dispose();if(c.material&&c.material.dispose&&mats.indexOf(c.material)<0)c.material.dispose();}}
  function buildShirt(){
    disposeGroup(shirt);mats.forEach(function(m){m.dispose();});mats=[];
    var res=buildSheets(SCENES[curScene]),g=res.geos;zAt=res.zAt;
    var mf=makeMat(tex.f,tex.bf,tex.rf),mb=makeMat(tex.b,tex.bb,tex.rb);mats=[mf,mb];
    [new T.Mesh(g[0],mf),new T.Mesh(g[1],mb)].forEach(function(m){m.castShadow=true;m.receiveShadow=true;shirt.add(m);});
    buildCollar();built=curScene;
  }
  /* gola com volume: tubo de ribana colado na borda do decote, frente e costas */
  var collarGroup=new T.Group();inner.add(collarGroup);
  function addLabel(){
    if(!labelTex){var lc=document.createElement('canvas');lc.width=160;lc.height=60;var lx=lc.getContext('2d');lx.fillStyle='#f3efe6';lx.fillRect(0,0,160,60);lx.fillStyle='#1a1a1a';lx.font='bold 34px sans-serif';lx.textAlign='center';lx.textBaseline='middle';lx.fillText('PDS',80,32);labelTex=new T.CanvasTexture(lc);labelTex.colorSpace=T.SRGBColorSpace;}
    var lb=new T.Mesh(new T.PlaneGeometry(.17,.064),new T.MeshStandardMaterial({map:labelTex,roughness:.8,side:T.FrontSide}));
    lb.position.set(0,(300-72)*S,zAt(1,250,72)+.006);collarGroup.add(lb);
  }
  function V3(x,y,z){return new T.Vector3((x-250)*S,(300-y)*S,z);}
  function lerp2(a,b,u){return [a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u];}
  function ribMat(hex){var c=new T.Color(hex);return new T.MeshPhysicalMaterial({color:c,roughness:.88,sheen:.5,sheenRoughness:.55,sheenColor:c.clone().lerp(new T.Color(1,1,1),.25),
      normalMap:weaveTexture('canelado'),normalScale:new T.Vector2(.35,.35)});}
  function addMesh(g,m){var o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;collarGroup.add(o);return o;}
  function inRect(r,x,y){return r?smooth(r[0]-2,r[0]+1,x)*(1-smooth(r[2]-1,r[2]+2,x))*smooth(r[1]-2,r[1]+1,y)*(1-smooth(r[3]-1,r[3]+2,y)):0;}
  var PLK_H=.0135;
  /* apoio na folha: nunca entre frente e costas (dentro da camisa); no ombro vai para a face mais perto */
  function supportOn(floorF,p,side,half,extra){
    var x=p.x/S+250,y=300-p.y/S,zf=floorF(x,y),zb=zAt(1,x,y),mg=half*1.8+.003;
    if(side===2&&zf-zb>.004&&p.z<zf+mg&&p.z>zb-mg)side=(zf+mg-p.z<p.z-(zb-mg))?0:1;
    if(side===0){var f=zf+mg+(extra||0);if(p.z<f)p.z=f;}
    else if(side===1){var b=zb-mg;if(p.z>b)p.z=b;}
    return clearNeck(p,half+.008);
  }
  /* friso: tubos finos na cor do friso sobre as linhas dadas */
  function trimTubes(lines,r){
    if(!collarOpt.trim)return;var m=new T.MeshStandardMaterial({color:new T.Color(collarOpt.trim.color),roughness:.7});
    lines.forEach(function(pts){if(pts.length<2)return;addMesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'centripetal'),Math.max(16,pts.length*2),r,6,false),m);});
  }
  function trimOnSlab(M,H,vs){
    if(!collarOpt.trim)return;var two=collarOpt.trim.lines===2,want=two?[.2,.8]:[.5],ls=[];
    want.forEach(function(w){var j=0,b=9;for(var q=0;q<vs.length;q++){var d=Math.abs(vs[q]-w);if(d<b){b=d;j=q;}}ls.push(slabLine(M,H,j,.002));});
    trimTubes(ls,two?.0045:.0055);
  }
  /* gola dobrada (polo e cadarço): uma peça só (abas no peito + volta da nuca, dobrada sobre o pé) e o pé.
     cfg: pontos das abas no molde (A,Bp,Cp,D), borda do pé (Bs,Be), carcela (plk) ou não. */
  function buildFall(cfg){
    var thF=.018,thS=.012,mat=ribMat(collarOpt.color);
    function floorF(x,y){return zAt(0,x,y)+PLK_H*inRect(cfg.plk,x,y);}
    function stations(sg){
      function mx(p){return [250+sg*(p[0]-250),p[1]];}
      var st=[],us=[1,.84,.68,.52,.37,.24],i;
      for(i=0;i<us.length;i++){var u=us[i],b=mx(lerp2(cfg.Bs,cfg.Be,u)),r=mx(lerp2(cfg.A,cfg.Bp,u)),o=mx(lerp2(cfg.D,cfg.Cp,u));
        st.push([V3(b[0],b[1],zAt(0,b[0],b[1])+.002),V3(r[0],r[1],floorF(r[0],r[1])+.022+.024*(1-u)),V3(o[0],o[1],floorF(o[0],o[1])+.009),0]);}
      /* ombro: a gola passa por cima da costura */
      var xb=250+sg*(195-250),zb=(zAt(0,xb,49.5)+zAt(1,xb,49.5))/2,xo=250+sg*(171-250),zo=(zAt(0,xo,60)+zAt(1,xo,60))/2;
      st.push([V3(xb,49.5,zb),V3(250+sg*(186-250),52,zb-.012).add(new T.Vector3(0,.11,0)),V3(xo,60,zo).add(new T.Vector3(0,.014,0)),2]);
      /* nuca: borda do furo de trás */
      var xs_=[206,229];
      for(i=0;i<xs_.length;i++){var x=250+sg*(xs_[i]-250),yb=holeEdgeY(xs_[i],false),hgt=.13+.07*(xs_[i]-206)/44;
        var B=V3(x,yb+1,zAt(1,x,yb+1)-.002),R=B.clone().add(new T.Vector3(0,hgt,-.035)),xo2=250+(x-250)*1.05,O=V3(xo2,yb+10,zAt(1,xo2,yb+10)-.009);
        st.push([B,clearNeck(R,.04),O,1]);}
      return st;
    }
    var L=stations(1),Rr=stations(-1).reverse();
    var Bc=V3(250,58,zAt(1,250,58)-.002),Rc=clearNeck(Bc.clone().add(new T.Vector3(0,.2,-.04)),.04),Oc=V3(250,67,zAt(1,250,67)-.009);
    var ST=L.concat([[Bc,Rc,Oc,1]],Rr),NS=ST.length;
    var cB=new T.CatmullRomCurve3(ST.map(function(q){return q[0];}),false,'centripetal'),cR=new T.CatmullRomCurve3(ST.map(function(q){return q[1];}),false,'centripetal'),cO=new T.CatmullRomCurve3(ST.map(function(q){return q[2];}),false,'centripetal');
    function sideAt(t){var sidx=t*(NS-1),a=ST[Math.floor(sidx)][3],b=ST[Math.min(NS-1,Math.ceil(sidx))][3];return a===b?a:2;}
    var ts=edgeSamples(150,[.0015,.004,.008,.013]),vs=edgeSamples(16,[.008,.02,.035,.05]);
    function support(p,side,half,t){return supportOn(floorF,p,side,half,(cfg.overlap&&t>0.5&&side===0)?.006*smooth(.85,.97,t):0);}
    /* superfície média da parte de fora (dobra R -> borda O), com leve barriga */
    var Mf=[],Hf=[],Uf=[],Ms=[],Hs=[],Us=[],arc=0,prevR=null,len=cR.getLength(),i,j;
    for(i=0;i<ts.length;i++){
      var t=ts[i],R=cR.getPoint(t),O=cO.getPoint(t),sd=sideAt(t);
      if(prevR)arc+=R.distanceTo(prevR);prevR=R;
      var dEnd=Math.min(t,1-t)*len,W=R.distanceTo(O),rowM=[],rowH=[],rowU=[];
      var out=new T.Vector3(R.x,0,R.z).normalize().multiplyScalar(.5).add(new T.Vector3(0,.4,0)).add(new T.Vector3(0,0,sd===0?.6:sd===1?-.3:0)).normalize();
      for(j=0;j<vs.length;j++){var v=vs[j],p=R.clone().lerp(O,v).addScaledVector(out,.012*Math.sin(Math.PI*v));
        rowM.push(support(p,sd,thF/2,t));rowH.push(thF/2*circ(Math.min(v,1-v)*W,thF*.55)*circ(dEnd,thF*.6));rowU.push([arc/5,v*W/5.6]);}
      Mf.push(rowM);Hf.push(rowH);Uf.push(rowU);
    }
    /* pé da gola: do furo (B) até logo abaixo da dobra, do lado do furo */
    for(i=0;i<ts.length;i++){
      var t2=ts[i],R2=Mf[i][0].clone(),B2=cB.getPoint(t2),sd2=sideAt(t2),dE=Math.min(t2,1-t2)*len;
      var ta=Mf[Math.min(ts.length-1,i+1)][0].clone().sub(Mf[Math.max(0,i-1)][0]),tb=Mf[i][2].clone().sub(Mf[i][0]),nf=ta.cross(tb).normalize();
      if(nf.dot(B2.clone().sub(R2))<0)nf.negate();
      var top=R2.clone().addScaledVector(nf,(thF+thS)*.42).addScaledVector(tb.normalize(),thF*.35),Ws=B2.distanceTo(top),rowM2=[],rowH2=[],rowU2=[];
      for(j=0;j<vs.length;j++){var v2=vs[j],p2=B2.clone().lerp(top,v2);
        rowM2.push(support(p2,sd2,thS/2,t2));rowH2.push(thS/2*circ(Math.min(v2,1-v2)*Ws,thS*.55)*circ(dE,thS*.6));rowU2.push([i/ts.length*len/5,v2*Ws/5.6]);}
      Ms.push(rowM2);Hs.push(rowH2);Us.push(rowU2);
    }
    addMesh(slabGeometry(Mf,Hf,Uf),mat);addMesh(slabGeometry(Ms,Hs,Us),mat);
    trimOnSlab(Mf,Hf,vs);
  }
  /* carcela com volume sobre a folha, costura no meio e botões */
  function buildPlacket(r,hex,stitchX,btnY,btnHex,btnR,fabricLike){
    var xs2=edgeSamples(10,[.01,.03,.06]),ys2=edgeSamples(30,[.003,.009,.018]),Mp=[],Hp=[],Up=[],i,j;
    for(i=0;i<xs2.length;i++){var x=r[0]+(r[2]-r[0])*xs2[i],rm=[],rh=[],ru=[];
      for(j=0;j<ys2.length;j++){var y=r[1]+(r[3]-r[1])*ys2[j],dx=Math.min(x-r[0],r[2]-x)*S,dy=Math.min(y-r[1],r[3]-y)*S;
        rm.push(V3(x,y,zAt(0,x,y)+PLK_H/2+.001));rh.push(PLK_H/2*circ(dx,.007)*circ(dy,.007));ru.push([x/500,1-y/560]);}
      Mp.push(rm);Hp.push(rh);Up.push(ru);}
    var col=new T.Color(hex),pm=fabricLike?new T.MeshPhysicalMaterial({color:col,roughness:(FABRIC_PHYS[fabric]||FABRIC_PHYS.malha).rough,sheen:.35,sheenRoughness:.6,sheenColor:sheenCol,
      normalMap:weaveTexture(fabric),normalScale:new T.Vector2(.15+fabricAmt*.5,.15+fabricAmt*.5),envMapIntensity:SCENES[curScene].env}):ribMat(hex);
    addMesh(slabGeometry(Mp,Hp,Up),pm);
    var sm=new T.MeshStandardMaterial({color:col.clone().multiplyScalar(.62),roughness:.9}),sp=[];
    for(i=0;i<=24;i++){var yy=r[1]+3+(r[3]-r[1]-6)*i/24;sp.push(V3(stitchX,yy,zAt(0,stitchX,yy)+PLK_H+.0012));}
    collarGroup.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(sp),48,.0016,5,false),sm));
    var bm=new T.MeshPhysicalMaterial({color:new T.Color(btnHex),roughness:.32,clearcoat:.6,clearcoatRoughness:.25}),hm=new T.MeshStandardMaterial({color:0x2a2620,roughness:.8});
    btnY.forEach(function(by){
      var z0=zAt(0,250,by)+PLK_H+.002,b=new T.Mesh(new T.SphereGeometry(btnR,28,14),bm);b.scale.set(1,1,.3);b.position.copy(V3(250,by,z0+btnR*.14));b.castShadow=b.receiveShadow=true;collarGroup.add(b);
      [-1,1].forEach(function(k){var h=new T.Mesh(new T.CylinderGeometry(btnR*.16,btnR*.16,.004,10),hm);h.rotation.x=Math.PI/2;h.position.copy(V3(250+k*btnR*30,by,z0+btnR*.42));collarGroup.add(h);});
    });
  }
  /* polo: gola dobrada + carcela na cor do corpo com dois botões */
  function buildPolo(){
    buildFall({A:POLO.A,Bp:POLO.Bp,Cp:POLO.Cp,D:POLO.D,Bs:POLO.Bs,Be:POLO.Be,plk:POLO.plk,overlap:true});
    buildPlacket(POLO.plk,bodyColor||collarOpt.color,252,POLO.btn,'#efe9dc',.044,true);
  }
  /* cadarço: gola dobrada menor, fenda em V com ilhoses e cordão cruzado em X, pontas soltas */
  function buildCadarco(){
    buildFall({A:CAD.A,Bp:CAD.Bp,Cp:CAD.Cp,D:CAD.D,Bs:CAD.Bs,Be:CAD.Be,plk:null,overlap:false});
    var c2=collarOpt.color2||'#f9f0dc',lm=ribMat(c2),em=new T.MeshStandardMaterial({color:0x3a3a36,roughness:.35,metalness:.7}),r=.011;
    function eye(y,sg){return 250+sg*(250-cadEdge(y)+2.2);}
    function zs(x,y){return zAt(0,x,y);}
    var E=CAD.eye;
    E.forEach(function(y){[-1,1].forEach(function(sg){var x=eye(y,sg),e=new T.Mesh(new T.CylinderGeometry(.021,.021,.005,16),em);e.rotation.x=Math.PI/2;e.position.copy(V3(x,y,zs(x,y)+.0035));e.castShadow=true;collarGroup.add(e);});});
    /* cordão: de um ilhós ao do outro lado, uma linha por cima e outra por baixo no cruzamento */
    for(var k=0;k<E.length-1;k++){
      [[-1,1,.011],[1,-1,0]].forEach(function(q){
        var x0=eye(E[k],q[0]),y0=E[k],x1=eye(E[k+1],q[1]),y1=E[k+1],pts=[];
        for(var i=0;i<=8;i++){var u=i/8,x=x0+(x1-x0)*u,y=y0+(y1-y0)*u,zb=zs(x0,y0)*(1-u)+zs(x1,y1)*u;pts.push(V3(x,y,Math.max(zb,zs(x,y))+r+.004+q[2]*Math.sin(Math.PI*u)));}
        addMesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),24,r,8,false),lm);
      });
    }
    /* pontas soltas (curva q-6 14 -2 22 do 2D), com ponteira */
    [-1,1].forEach(function(sg){
      var x0=eye(131,sg),pts=[];
      for(var i=0;i<=10;i++){var u=i/10,x=x0+sg*(2*(1-u)*u*6+u*u*2),y=131+2*(1-u)*u*14+u*u*22;pts.push(V3(x,y,zs(x,y)+r+.003));}
      addMesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),24,r,8,false),lm);
      var tip=new T.Mesh(new T.CylinderGeometry(r*1.05,r*1.05,.05,10),em);var a=pts[pts.length-2],b=pts[pts.length-1],d=b.clone().sub(a).normalize();
      tip.position.copy(b);tip.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d);tip.castShadow=true;collarGroup.add(tip);
    });
  }
  /* tubo de ribana (V, redonda, henley, costas da transpassada), com friso por cima */
  function ribTube(pts,closed,sides){
    var curve=new T.CatmullRomCurve3(pts,closed,'centripetal',.3),R=.026;
    var m=new T.MeshPhysicalMaterial({color:new T.Color(collarOpt.color),roughness:.9,sheen:.5,sheenRoughness:.5,sheenColor:new T.Color(collarOpt.color).lerp(new T.Color(1,1,1),.3)});
    addMesh(new T.TubeGeometry(curve,closed?160:80,R,10,closed),m);
    if(!closed)[pts[0],pts[pts.length-1]].forEach(function(p){var e=new T.Mesh(new T.SphereGeometry(R,16,10),m);e.position.copy(p);e.castShadow=e.receiveShadow=true;collarGroup.add(e);});
    if(!collarOpt.trim)return;
    var two=collarOpt.trim.lines===2,N=closed?200:100,ls=two?[[],[]]:[[]];
    for(var i=0;i<=N;i++){var u=closed?(i%N)/N:i/N,p=curve.getPointAt(u),tg=curve.getTangentAt(u),sd=sides(p),out=new T.Vector3(0,0,sd),inp=tg.clone().cross(out).normalize();
      if(two){ls[0].push(p.clone().addScaledVector(out,R*.7).addScaledVector(inp,R*.6));ls[1].push(p.clone().addScaledVector(out,R*.7).addScaledVector(inp,-R*.6));}
      else ls[0].push(p.clone().addScaledVector(out,R*.92));}
    trimTubes(ls,two?.0055:.0065);
  }
  function tubePts(front,frontType,back,n){
    var pts=[],i,tt;
    function P(x,y,side,off){return new T.Vector3((x-250)*S,(300-y)*S,zAt(side,x,y)+off);}
    if(front)for(i=0;i<=n;i++){tt=i/n;var x,y,f=front;
      if(frontType==='line'){var seg=tt<.5?0:1,u=tt<.5?tt*2:(tt-.5)*2;x=f[seg][0]+(f[seg+1][0]-f[seg][0])*u;y=f[seg][1]+(f[seg+1][1]-f[seg][1])*u;}
      else{x=(1-tt)*(1-tt)*f[0][0]+2*(1-tt)*tt*f[1][0]+tt*tt*f[2][0];y=(1-tt)*(1-tt)*f[0][1]+2*(1-tt)*tt*f[1][1]+tt*tt*f[2][1];}
      pts.push(P(x,y,0,.012));}
    var b=back;
    for(i=front?1:0;i<(front?n:n+1);i++){tt=i/n;var bx=(1-tt)*(1-tt)*b[0][0]+2*(1-tt)*tt*b[1][0]+tt*tt*b[2][0],by=(1-tt)*(1-tt)*b[0][1]+2*(1-tt)*tt*b[1][1]+tt*tt*b[2][1];pts.push(P(bx,by,1,-.012));}
    return pts;
  }
  var tubeSide=function(p){return p.z>=zAt(0,p.x/S+250,300-p.y/S)-.03?1:-1;};
  /* transpassada: arco de trás em tubo + duas abas retas sobrepostas (de baixo na cor 2, de cima na cor da gola) */
  function buildCross(){
    ribTube(tubePts(null,null,[[310,51],[250,64],[190,51]],24),false,function(){return -1;});
    var th=.016,W=CROSS.w,lowSeg=CROSS.low,c2=collarOpt.color2||collarOpt.color;
    function distSeg(x,y,a,b){var dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy))),ex=a[0]+dx*t-x,ey=a[1]+dy*t-y;return Math.sqrt(ex*ex+ey*ey);}
    function flap(seg,hex,over){
      var a=seg[0],b=seg[1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),nx=-(b[1]-a[1])/L,ny=(b[0]-a[0])/L,ts=edgeSamples(60,[.002,.006,.012]),vs=edgeSamples(10,[.02,.06,.11]),M=[],H=[],U=[];
      function floorF(x,y){return zAt(0,x,y)+(over?(th+.006)*(1-smooth(W/2-1,W/2+2,distSeg(x,y,lowSeg[0],lowSeg[1]))):0);}
      for(var i=0;i<ts.length;i++){var rm=[],rh=[],ru=[];
        for(var j=0;j<vs.length;j++){var x=a[0]+(b[0]-a[0])*ts[i]+nx*(vs[j]-.5)*W,y=a[1]+(b[1]-a[1])*ts[i]+ny*(vs[j]-.5)*W;
          var p=supportOn(floorF,V3(x,y,floorF(x,y)+th*.9+.003*Math.sin(Math.PI*vs[j])),0,th/2,0);
          rm.push(p);rh.push(th/2*circ(Math.min(vs[j],1-vs[j])*W*S,th*.6)*circ(Math.min(ts[i],1-ts[i])*L*S,th*.6));ru.push([ts[i]*L/500,vs[j]*W/560]);}
        M.push(rm);H.push(rh);U.push(ru);}
      addMesh(slabGeometry(M,H,U),ribMat(hex));trimOnSlab(M,H,vs);
    }
    flap(CROSS.low,c2,false);flap(CROSS.up,collarOpt.color,true);
  }
  /* mandarim (padre): faixa em pé de ~16 u em volta do decote, aberta na frente */
  function buildMandarin(){
    var th=.02,HGT=.16,st=[],i,j;
    function floorF(x,y){return zAt(0,x,y);}
    function half(sg){
      var o=[],xs=[245,236,224,211,199],k;
      for(k=0;k<xs.length;k++){var x=250+sg*(xs[k]-250),y=holeEdgeY(xs[k],true)+1.5;o.push([V3(x,y,zAt(0,x,y)+th*.6),0]);}
      var xj=250+sg*(192-250);o.push([V3(xj,50.5,(zAt(0,xj,51)+zAt(1,xj,51))/2),2]);
      [204,226].forEach(function(xb){var x=250+sg*(xb-250),y=holeEdgeY(xb,false)+1.5;o.push([V3(x,y,zAt(1,x,y)-th*.6),1]);});
      return o;
    }
    var Lh=half(1),Rh=half(-1).reverse(),yc=holeEdgeY(250,false)+1.5;
    st=Lh.concat([[V3(250,yc,zAt(1,250,yc)-th*.6),1]],Rh);
    var NS=st.length,cB=new T.CatmullRomCurve3(st.map(function(q){return q[0];}),false,'centripetal');
    function sideAt(t){var sidx=t*(NS-1),a=st[Math.floor(sidx)][1],b=st[Math.min(NS-1,Math.ceil(sidx))][1];return a===b?a:2;}
    var ts=edgeSamples(140,[.0015,.004,.008,.013]),vs=edgeSamples(12,[.01,.03,.06,.1]),M=[],H=[],U=[],len=cB.getLength();
    for(i=0;i<ts.length;i++){
      var t=ts[i],B=cB.getPoint(t),sd=sideAt(t),toAx=new T.Vector3(-B.x,0,-B.z).normalize(),d=new T.Vector3(0,1,0).addScaledVector(toAx,.28).normalize();
      var top=clearNeck(B.clone().addScaledVector(d,HGT),th/2+.03),rm=[],rh=[],ru=[],dE=Math.min(t,1-t)*len;
      for(j=0;j<vs.length;j++){var v=vs[j],p=B.clone().lerp(top,v).addScaledVector(toAx,-.008*Math.sin(Math.PI*v));
        if(v<.35)p=supportOn(floorF,p,sd,th/2,0);else clearNeck(p,th/2+.02);
        rm.push(p);rh.push(th/2*circ(Math.min(v,1-v)*HGT,th*.6)*circ(dE,th*.6));ru.push([t*len/5,v*HGT/5.6]);}
      M.push(rm);H.push(rh);U.push(ru);
    }
    addMesh(slabGeometry(M,H,U),ribMat(collarOpt.color));trimOnSlab(M,H,vs);
  }
  function buildCollar(){
    disposeGroup(collarGroup);
    if(!zAt)return;
    var vr=collarOpt.variant||collarOpt.type;
    if(vr==='cadarco')buildCadarco();
    else if(collarOpt.type==='polo')buildPolo();
    else if(vr==='transpassada')buildCross();
    else if(vr==='mandarim')buildMandarin();
    else{
      var spec=COLLAR3D[collarOpt.type]||COLLAR3D.v;
      ribTube(tubePts(spec.front,spec.frontType,COLLAR3D.back,24),true,tubeSide);
      if(vr==='henley')buildPlacket(HENLEY.plk,collarOpt.color,250,HENLEY.btn,collarOpt.color2||'#f9f0dc',.036,false);
    }
    addLabel();
  }
  function updateMats(){
    var ph=FABRIC_PHYS[fabric]||FABRIC_PHYS.malha,maps=[[tex.f,tex.bf,tex.rf],[tex.b,tex.bb,tex.rb]];
    mats.forEach(function(m,i){
      m.map=maps[i][0];m.bumpMap=maps[i][1];m.roughnessMap=maps[i][2];m.roughness=ph.rough;m.sheen=ph.sheen;m.sheenRoughness=ph.sheenRough;m.sheenColor.copy(sheenCol);
      m.normalMap=weaveTexture(fabric);m.normalScale.set(.15+fabricAmt*.5,.15+fabricAmt*.5);m.envMapIntensity=SCENES[curScene].env;m.needsUpdate=true;
    });
  }
  function shadowDisc(w,d,y,op){
    var m=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map:shadowTex,transparent:true,depthWrite:false,opacity:op,toneMapped:false}));
    m.rotation.x=-Math.PI/2;m.position.y=y;return m;
  }
  function buildExtras(){
    disposeGroup(extra);disposeGroup(ground);
    var gy=SCENES[curScene].ground;
    var scn=SCENES[curScene];
    if(gy!=null){
      if(!floorAlpha)floorAlpha=floorTex();
      var fl=new T.Mesh(new T.PlaneGeometry(14,14),new T.MeshStandardMaterial({color:new T.Color(scn.floor),roughness:.85,alphaMap:floorAlpha,transparent:true,depthWrite:false}));
      fl.rotation.x=-Math.PI/2;fl.position.y=gy;fl.receiveShadow=true;ground.add(fl);
      var gp=new T.Mesh(new T.PlaneGeometry(14,14),new T.ShadowMaterial({opacity:curScene==='vitrine'?.45:.22}));gp.rotation.x=-Math.PI/2;gp.position.y=gy+.002;gp.receiveShadow=true;ground.add(gp);
    }
    if(scn.wall!=null){var wl=new T.Mesh(new T.PlaneGeometry(14,12),new T.ShadowMaterial({opacity:.14}));wl.position.z=scn.wall;wl.receiveShadow=true;ground.add(wl);}
    if(!wood)wood=woodTex();
    var woodM=new T.MeshPhysicalMaterial({map:wood,roughness:.42,clearcoat:.35,clearcoatRoughness:.4});
    var dark=new T.MeshStandardMaterial({color:0x2a1d12,roughness:.92,envMapIntensity:.1});
    var metal=new T.MeshStandardMaterial({color:0xc9c9c4,roughness:.22,metalness:1});
    if(curScene==='vitrine'){
            var sp=new T.CatmullRomCurve3(TORSO.map(function(p){return new T.Vector3(p[0],p[1],0);})).getPoints(48).map(function(p){return new T.Vector2(Math.max(0,p.x),p.y);});sp.unshift(new T.Vector2(0,-1.2));sp.push(new T.Vector2(0,2.48));
      var torso=new T.Mesh(new T.LatheGeometry(sp,72),woodM);torso.scale.set(TORSO_SX,1,TORSO_SZ);torso.castShadow=torso.receiveShadow=true;extra.add(torso);
      var neck=new T.Mesh(new T.CylinderGeometry(.14,.17,.56,40),woodM);neck.position.y=2.74;neck.scale.z=.9;neck.receiveShadow=true;extra.add(neck);
      var cap=new T.Mesh(new T.CylinderGeometry(.155,.15,.05,40),dark);cap.position.y=3.02;extra.add(cap);
      var knob=new T.Mesh(new T.SphereGeometry(.06,24,12),dark);knob.position.y=3.08;knob.scale.y=.6;extra.add(knob);
      var pole=new T.Mesh(new T.CylinderGeometry(.06,.06,1.75,24),metal);pole.position.y=-2.07;pole.castShadow=true;extra.add(pole);
      var base=new T.Mesh(new T.CylinderGeometry(.9,.97,.09,64),dark);base.position.y=-2.95;base.receiveShadow=true;base.castShadow=true;extra.add(base);
      ground.add(shadowDisc(2.4,2.4,-2.99,.85));
      ground.add(shadowDisc(4.6,2.6,-2.995,.7));
    }else if(curScene==='invisivel'){
      ground.add(shadowDisc(4.8,1.7,-2.75,.55));
    }else{
      var bar=new T.CatmullRomCurve3([new T.Vector3(-1.5,2.0,-.025),new T.Vector3(-.9,2.24,-.025),new T.Vector3(-.15,2.5,-.025),new T.Vector3(.15,2.5,-.025),new T.Vector3(.9,2.24,-.025),new T.Vector3(1.5,2.0,-.025)]);
      extra.add(new T.Mesh(new T.TubeGeometry(bar,64,.045,14,false),woodM));
      var hook=new T.CatmullRomCurve3([new T.Vector3(0,2.45,0),new T.Vector3(0,2.85,0),new T.Vector3(.03,3.05,0),new T.Vector3(.2,3.17,0),new T.Vector3(.36,3.08,0),new T.Vector3(.34,2.92,0)]);
      extra.add(new T.Mesh(new T.TubeGeometry(hook,48,.028,10,false),metal));
    }
  }
  function applyScene(){
    var sc=SCENES[curScene];
    container.style.background=sc.bg;r.toneMappingExposure=sc.exp;
    cam.position.set(sc.cam[0],sc.cam[1],sc.cam[2]);ctl.target.set(sc.tgt[0],sc.tgt[1],sc.tgt[2]);ctl.update();
    var pivot=curScene==='cabide'?3.12:0;rig.position.y=pivot;inner.position.y=-pivot;rig.rotation.set(0,0,0);
    buildShirt();buildExtras();shadowDirty=true;
  }
  function tick(){
    var t=(performance.now()-t0)/1000,sc=SCENES[curScene];
    uni.uTime.value=t;uni.uAmp.value=motion?sc.amp:0;
    if(motion&&curScene==='cabide'){rig.rotation.z=0.022*Math.sin(t*1.05);rig.rotation.x=0.012*Math.sin(t*0.8+1);}
    else if(motion&&curScene==='invisivel'){rig.rotation.set(0,0,0);inner.position.y=0.035*Math.sin(t*0.9);}
    else{rig.rotation.set(0,0,0);if(curScene!=='cabide')inner.position.y=0;}
  }
  r.shadowMap.autoUpdate=false;
  function render(){tick();ctl.update();
    var mv=motion&&(SCENES[curScene].amp>0||curScene!=='vitrine');
    if(mv||shadowDirty){r.shadowMap.needsUpdate=true;shadowDirty=false;}
    r.render(scene,cam);}
  function loop(){if(!active)return;raf=requestAnimationFrame(loop);render();}
  var ro=(typeof ResizeObserver!=='undefined')?new ResizeObserver(function(){
    var w=container.clientWidth,h=container.clientHeight;if(!w||!h)return;
    r.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix();render();
  }):null;if(ro)ro.observe(container);

  return {
    setTextures:function(o){
      var list={f:o.front,b:o.back,bf:o.bumpFront,bb:o.bumpBack,rf:o.roughFront,rb:o.roughBack},old=[tex.f,tex.b,tex.bf,tex.bb,tex.rf,tex.rb];
      if(o.collar&&o.collar.type==='polo'){
        /* a polo chega sem furo: corta o decote aqui (o pescoço passa e a gola 3D cobre a borda) */
        [[o.front,(o.collar.variant==='cadarco'?CAD:POLO).holeF],[o.back,POLO.holeB]].forEach(function(q){if(!q[0])return;var c=q[0].getContext('2d');c.save();c.scale(q[0].width/500,q[0].height/560);c.globalCompositeOperation='destination-out';c.fill(new Path2D(q[1]));c.restore();});
        /* cor da carcela: a do corpo, se vier; senão, lida da própria textura (carcela pintada) */
        bodyColor=o.bodyColor||null;
        if(!bodyColor&&o.front){try{var px=o.front.getContext('2d').getImageData(Math.round(o.front.width*243/500),Math.round(o.front.height*172/560),1,1).data;if(px[3]>200)bodyColor='rgb('+Math.min(255,Math.round(px[0]/.92))+','+Math.min(255,Math.round(px[1]/.92))+','+Math.min(255,Math.round(px[2]/.92))+')';}catch(e){}}
      }
      Object.keys(list).forEach(function(k){
        if(!list[k]){tex[k]=null;return;}
        var t=new T.CanvasTexture(list[k]);t.colorSpace=(k==='f'||k==='b')?T.SRGBColorSpace:T.NoColorSpace;
        t.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());tex[k]=t;
      });
      fabric=o.fabric||'malha';if(o.collar){collarOpt=o.collar;}fabricAmt=Math.max(0,Math.min(1,(o.fabricAmt==null?45:o.fabricAmt)/100));
      if(o.sheen)sheenCol.set(o.sheen);
      if(built!==curScene||!mats.length)applyScene();else{updateMats();buildCollar();}
      shadowDirty=true;
      old.forEach(function(t){if(t)t.dispose();});
      render();
    },
    setScene:function(n){if(!SCENES[n])return;curScene=n;if(tex.f)applyScene();render();},
    setAuto:function(on){ctl.autoRotate=!!on;ctl.autoRotateSpeed=2.2;},
    setMotion:function(on){motion=!!on;shadowDirty=true;render();},
    setActive:function(on){active=!!on;cancelAnimationFrame(raf);if(active)loop();},
    snapshot:function(scale){
      var pr=r.getPixelRatio(),w=container.clientWidth,h=container.clientHeight;
      r.setPixelRatio(Math.max(1,scale||2));r.setSize(w,h);render();
      var url=r.domElement.toDataURL('image/png');
      r.setPixelRatio(pr);r.setSize(w,h);render();return url;
    }
  };
}
return {create:create,prepare:prepare,SCENES:SCENES};
})();
