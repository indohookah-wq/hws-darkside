/* Every hookah card lives: the smoke that is painted in the picture moves, nothing is laid over it (Alex, 23.12.2026).
   One WebGL surface draws all pictures in turn and hands each frame to the cards that show it. */
(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const BASE='/alive/',O={sel:'#mixes .hk-pic>img',root:'#mixes',key:/hk-([a-z]+?)(?:-m)?\.webp/,solid:1},W=450,H=504,G=document.createElement('canvas');G.width=W;G.height=H;const g=G.getContext('webgl',{alpha:true,antialias:false,preserveDrawingBuffer:true,powerPreference:'low-power'});if(!g)return;
/* mode, where the smoke comes out (x,y), see-through air */
const K={express:[0,.5,.295,1],premium:[0,.5,.295,1],fruit:[0,.5,.317,1],electronic:[0,.5,.432,1],classic:[1,.457,.6,1],tea:[0,.578,.3,0],signature:[2,.5,.5,0],pineapple:[3,.18,.911,0]};
const F=`precision highp float;varying vec2 u;uniform sampler2D A,B;uniform float t;uniform vec4 k;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<3;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec2 curl(vec2 p){float e=.08;return vec2(n(p+vec2(0,e))-n(p-vec2(0,e)),n(p-vec2(e,0))-n(p+vec2(e,0)))/(2.*e);}
vec3 P(vec2 p){p=clamp(p,.002,.998);return texture2D(A,vec2(p.x,p.y*.5)).rgb;}
float M(vec2 p){p=clamp(p,.003,.997);return texture2D(A,vec2(p.x,.5+p.y*.5)).r;}
void main(){vec2 p=u,c0=k.yz,d=p-c0;float m=M(p);vec2 v;float sp=.125;
 if(k.x<.5){vec2 o=normalize(vec2(d.x,d.y*.55-.035)+1e-4);v=o*.072*smoothstep(.0,.12,abs(d.x))+vec2(0.,-.02)+curl(p*4.5+vec2(-sign(d.x)*t*.10,t*.06))*.036+curl(p*10.+vec2(4.,t*.16))*.012;}
 else if(k.x<1.5){v=vec2(d.x*.05,-.075)+curl(p*4.2+vec2(0.,t*.1))*.034+curl(p*9.+vec2(3.,t*.17))*.012;v.y*=mix(1.,.35,smoothstep(.66,.8,p.y));}
 else if(k.x<2.5){v=vec2(0.,-.07)+curl(p*2.6+vec2(t*.05,t*.09))*.085;sp=.09;}
 else{vec2 e=d*vec2(1.,2.1);v=vec2(-e.y,e.x*.48)*.95;sp=.16;}
 float s=t*sp,a=fract(s),b=fract(s+.5);
 vec3 c=mix(P(p-v*(a-.5)*1.8*m),P(p-v*(b-.5)*1.8*m),abs(2.*a-1.));
 if(k.x<2.5){float br=fb(p*vec2(3.2,2.6)+(k.x<.5?vec2(-sign(d.x)*t*.10,t*.07):vec2(t*.03,t*.15)));c*=1.+m*(br-.44)*(k.x>1.5?1.9:1.25);}
 vec4 o=texture2D(B,p);
 if(k.x>2.5){
  /* the crown of the pineapple sways, the neon breathes, the ice and the water catch the light */
  float cr=smoothstep(.6,.72,p.x)*smoothstep(.5,.2,p.y)*smoothstep(.10,.16,p.y);vec2 q=p+vec2(sin(t*1.1+p.y*7.)*.0075*cr*(.5-p.y)*2.5,0.);c=mix(c,P(q),step(.001,cr)*(1.-m));
  float ne=smoothstep(.09,.0,max(abs(p.x-.59)-.09,abs(p.y-.26)-.14));float lum=max(c.r,max(c.g,c.b));c*=1.+ne*smoothstep(.35,.8,lum)*(.22*sin(t*1.7)+.10*sin(t*4.3));
  float tw=pow(n(p*46.+vec2(t*.5,-t*.35)),7.);c+=tw*1.5*smoothstep(.3,.75,lum)*(smoothstep(.12,.03,distance(p,vec2(.76,.61)))+m);}
 if(k.x<.5&&k.w<.1){ /* tea: steam over the cup */
  float y=(.855-p.y)/.24,x=p.x-.258-(n(vec2(p.y*9.+t*.5,2.))-.5)*.09*clamp(y,0.,1.);float f=fb(vec2(x*15.,p.y*9.+t*.55));c+=vec3(.95,.93,.98)*exp(-pow(x/(.035+.05*clamp(y,0.,1.)),2.))*smoothstep(.3,.75,f)*smoothstep(0.,.12,y)*smoothstep(1.,.35,y)*.42;}
 float l=max(c.r,max(c.g,c.b)),al=1.;
 if(k.w>.5){al=k.x<.5?clamp(.26+2.1*max(l-.07,0.),0.,1.):clamp(.3+1.75*max(l-.1,0.),0.,1.);}
 c=mix(c,o.rgb,o.a);al=max(al,o.a);
 if(k.x>1.5&&k.x<2.5){ /* the lion breathes out through both nostrils: two jets, never one cloud */
  for(int j=0;j<2;j++){float g0=j==0?-1.:1.;vec2 e=vec2((p.x-.514)*g0-.016,p.y-.449);float x=max(e.x,0.);float yc=1.05*x-3.7*x*x,sl=1.05-7.4*x;float q=(e.y-yc)/sqrt(1.+sl*sl);
   float ph=fract((t-x*5.5)/5.2+(j==0?0.:.012));float br=smoothstep(0.,.10,ph)*smoothstep(.90,.55,ph);
   vec2 z=vec2(x*17.-t*1.15,q*21.+g0*5.);z+=curl(z*.55)*.45;float f=fb(z);float w=.0055+.20*x;
   float d1=exp(-q*q/(w*w))*smoothstep(.20,.70,f+.16*exp(-x*22.))*smoothstep(-.003,.004,e.x)*smoothstep(.27,.05,x)*br;c=mix(c,vec3(.93,.95,1.),clamp(d1*1.05,0.,.92));}}
if(k.w>.5)c=clamp((c-.5)*1.06+.533,0.,1.);
 gl_FragColor=vec4(clamp(c,0.,1.)*al,al);}`;
const V='attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.warn(g.getShaderInfoLog(o));return o},pr=g.createProgram();
g.attachShader(pr,sh(g.VERTEX_SHADER,V));g.attachShader(pr,sh(g.FRAGMENT_SHADER,F));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return;g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const at=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(at);g.vertexAttribPointer(at,2,g.FLOAT,false,0,0);
const uT=g.getUniformLocation(pr,'t'),uK=g.getUniformLocation(pr,'k');g.uniform1i(g.getUniformLocation(pr,'A'),0);g.uniform1i(g.getUniformLocation(pr,'B'),1);g.viewport(0,0,W,H);
const tex=(src)=>new Promise((ok,no)=>{const m=new Image();m.onload=()=>{const x=g.createTexture();g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,x);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);try{g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,m)}catch(e){return no(e)}for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);ok(x)};m.onerror=no;m.src=src});
const T={},seen=new Set();let run=0,turn=0,dead=false,part=2,slow=0,last=0;
G.addEventListener('webglcontextlost',()=>{dead=true;document.querySelectorAll('.lv').forEach(c=>{c.remove()})});
const need=k=>{if(!T[k]){T[k]={};Promise.all([tex(`${BASE}pl-${k}.webp`),tex(`${BASE}ob-${k}.webp`)]).then(([a,b])=>{T[k]={a,b}},()=>{})}};
const draw=now=>{if(dead||document.hidden||!seen.size||!document.getElementById('x')?.hidden&&document.getElementById('x')){run=0;return}
 requestAnimationFrame(draw);const dt=now-last;last=now;if(dt<200){slow=slow*.95+dt*.05;if(slow>27&&part<4){part++;slow=16}}
 const by={};seen.forEach(c=>{if(!c.isConnected){seen.delete(c);return}if(T[c._k]?.a)(by[c._k]=by[c._k]||[]).push(c)});
 Object.keys(by).forEach((k,i)=>{if((i+turn)%part)return;g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,T[k].a);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,T[k].b);g.uniform1f(uT,now/1000%3600+20+i*0);g.uniform4fv(uK,O.solid?[K[k][0],K[k][1],K[k][2],k==='tea'?0:.2]:K[k]);g.drawArrays(g.TRIANGLES,0,3);
  by[k].forEach(c=>{const x=c._x;x.globalCompositeOperation='copy';x.drawImage(G,0,0);if(!c._on){c._on=1;c.style.opacity=1}})});turn++};
const go=()=>{if(!run&&!dead&&seen.size){run=1;last=performance.now();requestAnimationFrame(draw)}};
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){need(e.target._k);seen.add(e.target)}else seen.delete(e.target)});go()},{rootMargin:'80px 0px'});
const wire=()=>{document.querySelectorAll(O.sel).forEach(i=>{const k=(i.getAttribute('src').match(O.key)||[])[1];if(!K[k]||i.parentNode.querySelector('.lv'))return;const c=document.createElement('canvas');c.className='lv';c.width=W;c.height=H;c.setAttribute('aria-hidden','true');c._k=k;c._i=i;c._x=c.getContext('2d');i.after(c);io.observe(c)})};
document.querySelectorAll(O.root).forEach(e=>new MutationObserver(wire).observe(e,{childList:true,subtree:!!O.solid}));wire();
document.addEventListener('visibilitychange',go);addEventListener('scroll',go,{passive:true});setInterval(go,1000)})();
