/* The pictures of the menu sections live by what is painted in them: beer sparkles, ice and liquid move in the glasses, coffee and curry steam, cheese bubbles (Alex, 23.12.2026).
   alive/lv-*.webp: picture on top, map below (red flows, green glints, blue glows or sways). Nothing is laid over the page. */
(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const BASE='/alive/',W=336,H=210,G=document.createElement('canvas');G.width=W;G.height=H;const g=G.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true,powerPreference:'low-power'});if(!g)return;
const K={cocktails:0,drinks:1,coffee:2,euro:3,indian:4,desserts:5,deals:6};
const F=`precision highp float;varying vec2 u;uniform sampler2D A;uniform float t,k;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec2 curl(vec2 p){float e=.08;return vec2(n(p+vec2(0,e))-n(p-vec2(0,e)),n(p-vec2(e,0))-n(p+vec2(e,0)))/(2.*e);}
vec3 P(vec2 p){p=clamp(p,.003,.997);return texture2D(A,vec2(p.x,p.y*.5)).rgb;}
vec3 M(vec2 p){p=clamp(p,.004,.996);return texture2D(A,vec2(p.x,.5+p.y*.5)).rgb;}
vec3 flow(vec2 p,vec2 v,float sp,float m){float s=t*sp,a=fract(s),b=fract(s+.5);vec2 q=p-v*(a-.5)*m,r=p-v*(b-.5)*m;q=mix(p,q,step(.05,M(q).r));r=mix(p,r,step(.05,M(r).r));return mix(P(q),P(r),abs(2.*a-1.));}
/* small bubbles that climb */
float bub(vec2 p,float N,float sp,float dens){p.x*=1.6;p.x+=sin(p.y*22.+t*1.3)*.002;vec2 q=p*N;float col=floor(q.x);q.y+=t*sp*(.7+.6*h(vec2(col,3.)))*N+h(vec2(col,7.))*9.;vec2 i=floor(q),f=fract(q)-.5;float r=h(i);if(r>dens)return 0.;f-=(vec2(h(i+3.),h(i+5.))-.5)*.5;float d=length(f),R=.09+.13*h(i+9.);return smoothstep(R,R*.55,d)*(.35+.65*smoothstep(R*.9,.0,length(f+vec2(R*.35))));}
/* steam from a round surface: c its middle, w half width, hh height */
float steam(vec2 p,vec2 c,float w,float hh,float sp){float y=(c.y-p.y)/hh;if(y<-.15||y>1.15)return 0.;float k0=clamp(y,0.,1.);vec2 q=vec2((p.x-c.x)*1.6,p.y);q+=curl(vec2(q.x*4.,q.y*3.+t*sp*.8))*.022*k0;float x=(q.x/1.6)/(w*(1.-.25*k0));float a=fb(vec2(q.x*9.,q.y*5.+t*sp)),b=fb(vec2(q.x*17.+4.,q.y*8.+t*sp*1.5));float r=1.-abs(2.*a-1.);return smoothstep(.62,1.,r*.78+b*.34)*smoothstep(1.05,.25,abs(x))*smoothstep(-.1,.18,y)*smoothstep(1.1,.35,y);}
void main(){vec2 p=u;vec3 m=M(p),c=P(p);float lum;
 if(k<.5){ /* cocktails */
  c=flow(p,curl(p*vec2(7.,5.)+vec2(0.,t*.13))*.034+vec2(0.,-.012),.16,m.r*1.4);lum=max(c.r,max(c.g,c.b));
  c+=vec3(1.,.96,.98)*(bub(p,34.,.055,.30)*.55+bub(p+.37,52.,.075,.34)*.42)*m.r;
  float tw=pow(n(p*vec2(40.,26.)+vec2(t*.45,-t*.3)),6.);c+=c*tw*3.2*m.g+vec3(.8)*tw*m.g*.5;
  c*=1.+m.r*.22*sin(p.y*11.-t*1.1+p.x*6.);c*=1.+m.b*(.30*sin(t*.9+p.x*9.)+.12*sin(t*2.3+p.x*23.));}
 else if(k<1.5){ /* beer */
  c=flow(p,vec2(curl(p*vec2(9.,6.)+vec2(0.,t*.2)).x*.012,-.085),.22,m.r);
  float b=bub(p,40.,.10,.42)*.75+bub(p+.23,60.,.13,.5)*.6+bub(p+.61,26.,.075,.16)*.7;c+=vec3(1.,.86,.5)*b*m.r*.62;c*=1.+m.r*.16*sin(p.y*8.+t*1.2+p.x*5.);c+=vec3(1.,.8,.4)*m.g*.25*pow(n(p*30.+vec2(0.,t*.7)),4.);
  vec2 q=p+vec2(sin(t*.7+p.x*20.)*.002,sin(t*1.0+p.x*13.)*.006)*m.b;c=mix(c,P(q),step(.4,m.b)*step(.3,M(q).b));c+=vec3(.10)*m.b*pow(n(p*vec2(44.,30.)-vec2(0.,t*.35)),5.)*2.4;}
 else if(k<2.5){ /* coffee */
  vec2 d=(p-vec2(.445,.352))*vec2(1.,1.9);c=flow(p,vec2(-d.y,d.x*.53)*.16,.10,m.r);
  float s=steam(p,vec2(.445,.36),.20,.44,.42);c=mix(c,vec3(.97,.94,.90),s*.62);}
 else if(k<3.5){ /* pizza */
  vec2 q=p+curl(p*vec2(16.,10.)+t*.35)*.0030*m.r;c=P(q);float tw=pow(n(p*vec2(30.,19.)+vec2(t*.30,-t*.22)),4.);c+=vec3(1.,.86,.55)*tw*m.g*.85;c*=1.+m.g*.14*sin(t*1.4+p.x*18.+p.y*12.);
  float s=steam(p,vec2(.40,.52),.17,.56,.40)+steam(p+vec2(-.22,.03),vec2(.40,.52),.15,.52,.46);c=mix(c,vec3(.98,.95,.90),clamp(s,0.,1.)*.50);}
 else if(k<4.5){ /* curry */
  c=flow(p,curl(p*vec2(8.,6.)+vec2(t*.10,t*.06))*.030,.14,m.r);float tw=pow(n(p*vec2(34.,22.)+vec2(t*.4,t*.2)),4.);c+=vec3(1.,.8,.5)*tw*m.g*.8;
  float pop=bub(p,17.,.02,.10);c+=vec3(1.,.72,.42)*pop*m.r*.35;
  float s=steam(p,vec2(.50,.50),.25,.52,.44);c=mix(c,vec3(.98,.95,.92),s*.58);}
 else if(k<5.5){ /* tiramisu: the mint sways, the neon behind breathes, cocoa falls */
  vec2 b=vec2(.455,.36);float up=clamp((b.y-p.y+.10)*3.,0.,1.);vec2 q=p+vec2(sin(t*1.25)*.012*up+sin(t*2.1+p.x*14.)*.0035,sin(t*1.6+p.x*9.)*.0055)*m.r;c=mix(c,P(q),step(.02,m.r));
  c*=1.+m.b*(.45*sin(t*.8+p.x*5.)+.2);
  vec2 g0=vec2(p.x*1.6,p.y)*30.;g0.y-=t*2.2*(.7+.5*h(vec2(floor(g0.x),1.)));g0.x+=sin(t+p.y*9.)*.3;vec2 i=floor(g0),f=fract(g0)-.5;float r=h(i);f-=(vec2(h(i+2.),h(i+4.))-.5)*.6;c=mix(c,vec3(.40,.22,.13),step(r,.17)*smoothstep(.13,.04,length(f))*smoothstep(.02,.12,p.x-.12)*smoothstep(.8,.7,p.x)*smoothstep(.36,.26,p.y)*.95);}
 else{ /* two hookahs */
  c*=1.12;c*=1.+m.b*(.55*sin(t*.8+p.x*7.)+.25);
  for(int j=0;j<2;j++){float cx=j==0?.366:.639;float s=steam(p,vec2(cx,.115+.02),.075,.17,.5);float yy=clamp((.13-p.y)/.13,0.,1.);float x=(p.x-cx-(n(vec2(p.y*9.+t*.5,float(j)*5.))-.5)*.11*yy)/(.018+.055*yy);float f=fb(vec2((p.x-cx)*24.,p.y*11.+t*.75+float(j)*3.));c+=vec3(.70,.76,.92)*exp(-x*x)*smoothstep(.22,.72,f)*step(p.y,.145)*smoothstep(.145,.10,p.y)*1.5;
   float y2=clamp((p.y-.13)/.4,0.,1.);}
  float d0=fb(vec2(p.x*4.+t*.05,p.y*4.+t*.12));c+=mix(vec3(.24,.12,.40),vec3(.08,.28,.34),smoothstep(.3,.7,p.x))*smoothstep(.42,.8,d0)*smoothstep(.8,.1,p.y)*.8;
  float co=pow(n(vec2(t*1.4,p.x*9.)),2.);c+=vec3(1.,.35,.12)*smoothstep(.05,.0,distance(vec2(p.x,p.y*.62),vec2(p.x<.5?.368:.640,.115*.62)))*(.25+.5*co);}
 gl_FragColor=vec4(clamp(c,0.,1.),1.);}`;
const V='attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.warn('ERROR '+g.getShaderInfoLog(o));return o},pr=g.createProgram();
g.attachShader(pr,sh(g.VERTEX_SHADER,V));g.attachShader(pr,sh(g.FRAGMENT_SHADER,F));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return;g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const at=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(at);g.vertexAttribPointer(at,2,g.FLOAT,false,0,0);g.viewport(0,0,W,H);
const uT=g.getUniformLocation(pr,'t'),uK=g.getUniformLocation(pr,'k'),L=[];let run=0,turn=0,last=0,slow=16,part=1,dead=false;
G.addEventListener('webglcontextlost',()=>{dead=true;L.forEach(o=>o.c.classList.remove('on'))});
const load=o=>{if(o.x||o.w)return;o.w=1;const m=new Image();m.onload=()=>{const x=g.createTexture();g.bindTexture(g.TEXTURE_2D,x);try{g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,m)}catch(e){return}for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);o.x=x};m.src=`${BASE}lv-${o.k}.webp`};
const draw=now=>{const v=L.filter(o=>o.s);if(dead||document.hidden||!v.length){run=0;return}requestAnimationFrame(draw);const dt=now-last;last=now;if(dt<200){slow=slow*.95+dt*.05;if(slow>27&&part<3){part++;slow=16}}
 v.forEach((o,i)=>{if(!o.x||(i+turn)%(part+1))return;g.bindTexture(g.TEXTURE_2D,o.x);g.uniform1f(uT,now/1000%3600+10);g.uniform1f(uK,K[o.k]);g.drawArrays(g.TRIANGLES,0,3);o.g.drawImage(G,0,0);o.c.classList.add('on')});turn++};
const go=()=>{if(!run&&!dead){run=1;last=performance.now();requestAnimationFrame(draw)}};
const io=new IntersectionObserver(es=>{es.forEach(e=>{const o=L.find(o=>o.b===e.target);o.s=e.isIntersecting;if(o.s)load(o)});go()},{rootMargin:'100px 0px'});
Object.keys(K).forEach(k=>{const m=document.querySelector(`#b-${k} .kb-h img`);if(!m||m.closest('.kl'))return;const b=document.createElement('i'),c=document.createElement('canvas');b.className='kl';c.width=W;c.height=H;c.setAttribute('aria-hidden','true');m.replaceWith(b);b.append(m,c);const o={k,b,c,g:c.getContext('2d',{alpha:false})};L.push(o);io.observe(b)});
document.addEventListener('visibilitychange',go)})();
