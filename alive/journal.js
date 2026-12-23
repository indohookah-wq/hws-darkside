/* The journal pictures live by what is painted in them (Alex, 23.12.2026): the hookah smokes and its drink glitters, the tea steams, the clouds of the sunset drift.
   alive/jr-*.webp: picture on top, map below (red flows, green glints, blue is the drink, the tea or the trees). The ordinary picture always stays underneath. */
(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const RE=/\/photos\/j-(hookah|tea|night)(-card)?\.webp/,GW=960,GH=600,G=document.createElement('canvas');G.width=GW;G.height=GH;const g=G.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true,powerPreference:'low-power'});if(!g)return;
/* mode, aspect, middle of the tray or of the cup */
const K={'hookah-card':[0,.8,.508,.323],'tea-card':[1,.8,.492,.603],'night-card':[2,.8,.66,.15],hookah:[0,2.333,.602,.323],tea:[1,2.333,.735,.580],night:[2,2.333,.55,.18]};
const F=`precision highp float;varying vec2 u;uniform sampler2D A;uniform float t;uniform vec4 k;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec2 curl(vec2 p){float e=.08;return vec2(n(p+vec2(0,e))-n(p-vec2(0,e)),n(p-vec2(e,0))-n(p+vec2(e,0)))/(2.*e);}
vec3 P(vec2 p){p=clamp(p,.002,.998);return texture2D(A,vec2(p.x,p.y*.5)).rgb;}
vec3 M(vec2 p){p=clamp(p,.003,.997);return texture2D(A,vec2(p.x,.5+p.y*.5)).rgb;}
vec3 flow(vec2 p,vec2 v,float sp,float m){v/=vec2(k.y,1.);float s=t*sp,a=fract(s),b=fract(s+.5);vec2 q=p-v*(a-.5)*m,r=p-v*(b-.5)*m;q=mix(p,q,smoothstep(.02,.25,M(q).r));r=mix(p,r,smoothstep(.02,.25,M(r).r));return mix(P(q),P(r),abs(2.*a-1.));}
void main(){vec2 p=u,i=p*vec2(k.y,1.),e=(p-k.zw)*vec2(k.y,1.);vec3 m=M(p),c;
 if(k.x<.5){ /* hookah and a drink */
  float sd=sign(e.x);vec2 o=normalize(vec2(e.x,e.y*.55-.03)+1e-4);vec2 v=o*.078*smoothstep(0.,.1,abs(e.x))+vec2(0.,-.022)+curl(i*5.+vec2(-sd*t*.10,t*.07))*.038+curl(i*11.+vec2(4.,t*.17))*.013;
  c=flow(p,v,.125,m.r*1.7);c*=1.+m.r*(fb(i*vec2(3.4,2.8)+vec2(-sd*t*.10,t*.08))-.43)*1.5;
  vec2 w=curl(i*vec2(13.,11.)+vec2(t*.14,t*.22))*.0065*m.b/vec2(k.y,1.);c=mix(c,P(p+w),step(.03,m.b));float tw=pow(n(i*vec2(46.,46.)+vec2(t*.5,-t*.35)),6.);c+=vec3(1.,.90,.98)*tw*m.g*1.5;c*=1.+m.b*.20*sin(i.y*36.-t*1.3+i.x*18.);
  vec2 q=vec2(i.x,i.y+t*.030)*74.;float cl=floor(q.x);q.y+=t*1.6*h(vec2(cl,3.));vec2 a=floor(q),f=fract(q)-.5;float r=h(a);c+=vec3(1.,.9,.97)*m.b*step(r,.16)*smoothstep(.20,.06,length(f+(vec2(h(a+2.),h(a+5.))-.5)*.4))*.32;}
 else if(k.x<1.5){ /* tea */
  c=flow(p,curl(i*4.6+vec2(t*.10,t*.05))*.062+vec2(.012,-.02),.12,m.r*1.6);c+=vec3(1.,.78,.32)*m.r*(.30*pow(n(i*7.-vec2(t*.55,t*.2)),2.)+.5*pow(n(i*34.+vec2(-t*.7,t*.3)),7.));
  vec2 w=(curl(i*vec2(10.,22.)+t*.20)*.0055)*m.b/vec2(k.y,1.);c=mix(c,P(p+w),step(.05,m.b));c+=vec3(1.,.55,.28)*m.b*.13*(.5+.5*sin(length(e*vec2(1.,3.2))*70.-t*1.8))*smoothstep(.2,.02,length(e*vec2(1.,3.)));
  float y=-e.y/.47,s=0.;if(y>-.06&&y<1.1){float a=clamp(y,0.,1.);vec2 q=vec2(e.x,i.y);q+=curl(vec2(q.x*5.,q.y*4.+t*.34))*.030*a;float x=q.x/(.105*(1.+.55*a));float f=fb(vec2(q.x*13.,q.y*7.+t*.46)),d=fb(vec2(q.x*24.+4.,q.y*11.+t*.7));s=smoothstep(.60,1.,(1.-abs(2.*f-1.))*.76+d*.36)*smoothstep(1.05,.2,abs(x))*smoothstep(-.05,.12,y)*smoothstep(1.08,.3,y);}
  c=mix(c,vec3(.98,.96,.93),clamp(s,0.,1.)*.62);}
 else{ /* sunset over the palms */
  c=flow(p,vec2(.085,0.)+curl(i*vec2(3.,8.)+t*.04)*vec2(.018,.006),.045,m.r*1.7);c*=1.+m.r*(fb(i*vec2(2.2,6.)-vec2(t*.05,0.))-.45)*.55;c+=vec3(1.,.42,.10)*m.r*.10*(.5+.5*sin(t*.5))*smoothstep(.5,.0,length(e*vec2(.7,2.)));
  float g0=sin(i.x*9.-t*1.05+n(i*4.)*5.);vec2 w=vec2(g0*.0032+sin(i.x*40.+i.y*31.-t*2.1)*.0012,0.)*m.b*smoothstep(.0,.35,p.y-.28)/vec2(k.y,1.);c=mix(c,P(p+w),step(.05,m.b));c*=1.+m.b*.17*g0*smoothstep(.0,.3,p.y-.3);}
 gl_FragColor=vec4(clamp(c,0.,1.),1.);}`;
const V='attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.warn('ERROR '+g.getShaderInfoLog(o));return o},pr=g.createProgram();
g.attachShader(pr,sh(g.VERTEX_SHADER,V));g.attachShader(pr,sh(g.FRAGMENT_SHADER,F));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return;g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const at=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(at);g.vertexAttribPointer(at,2,g.FLOAT,false,0,0);
const uT=g.getUniformLocation(pr,'t'),uK=g.getUniformLocation(pr,'k'),X={},L=new Map();let run=0,turn=0,last=0,slow=16,part=1,dead=false;
G.addEventListener('webglcontextlost',()=>{dead=true;L.forEach(o=>o.c.style.opacity=0)});
const tex=k=>{if(X[k])return;X[k]={};const m=new Image();m.onload=()=>{const x=g.createTexture();g.bindTexture(g.TEXTURE_2D,x);try{g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,m)}catch(e){return}for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);X[k].x=x};m.src=`/alive/jr-${k}.webp`};
const draw=now=>{const v=[];L.forEach((o,e)=>{if(!e.isConnected){o.c.remove();L.delete(e)}else if(o.s&&o.k&&e.offsetWidth)v.push(o)});if(dead||document.hidden||!v.length){run=0;return}
 requestAnimationFrame(draw);const dt=now-last;last=now;if(dt<200){slow=slow*.95+dt*.05;if(slow>27&&part<3){part++;slow=16}}
 v.forEach((o,i)=>{const x=X[o.k];if(!x||!x.x||(i+turn)%(part+1))return;const w=o.c.width,h=o.c.height;g.viewport(0,0,w,h);g.bindTexture(g.TEXTURE_2D,x.x);g.uniform1f(uT,now/1000%3600+10);g.uniform4fv(uK,K[o.k]);g.drawArrays(g.TRIANGLES,0,3);o.g.drawImage(G,0,GH-h,w,h,0,0,w,h);if(!o.on){o.on=1;o.c.style.opacity=1}});turn++};
const go=()=>{if(!run&&!dead){run=1;last=performance.now();requestAnimationFrame(draw)}};
const io=new IntersectionObserver(es=>{es.forEach(e=>{const o=L.get(e.target);if(o)o.s=e.isIntersecting});go()},{rootMargin:'120px 0px'});
/* which picture an element shows now: an <img> or a background */
const key=e=>{const m=(e.tagName==='IMG'?e.getAttribute('src'):getComputedStyle(e).backgroundImage).match(RE);return m?m[1]+(m[2]||''):null};
const lay=(e,o)=>{if(e.tagName!=='IMG'){o.c.style.objectPosition=getComputedStyle(e).backgroundPosition;return}const s=o.c.style,r=getComputedStyle(e);s.left=e.offsetLeft+'px';s.top=e.offsetTop+'px';s.width=e.offsetWidth+'px';s.height=e.offsetHeight+'px';s.borderRadius=r.borderRadius;s.objectPosition=r.objectPosition};
const size=(o,k)=>{o.k=k;o.on=0;o.c.style.opacity=0;if(!k)return;const card=/card/.test(k);o.c.width=card?480:933;o.c.height=card?600:400;tex(k)};
const wire=()=>{document.querySelectorAll('img[src*="/photos/j-"],.post .pic.img,#a-cover').forEach(e=>{const k=key(e);let o=L.get(e);if(!o){if(!k)return;const c=document.createElement('canvas');c.setAttribute('aria-hidden','true');c.className='jrl';c.style.cssText='position:absolute;pointer-events:none;object-fit:cover;opacity:0;transition:opacity .8s;'+(e.tagName==='IMG'?'':'inset:0;width:100%;height:100%');o={c,g:c.getContext('2d',{alpha:false})};if(e.tagName==='IMG')e.after(c);else e.prepend(c);L.set(e,o);size(o,k);lay(e,o);io.observe(e);ro.observe(e)}else{if(!o.c.isConnected&&e.tagName!=='IMG')e.prepend(o.c);if(o.k!==k)size(o,k);lay(e,o)}});go()};
const ro=new ResizeObserver(()=>wire());let q=0;const soon=()=>{if(!q)q=requestAnimationFrame(()=>{q=0;wire()})};
wire();ro.observe(document.body);new MutationObserver(ms=>{if(ms.some(m=>m.type==='attributes'?m.target.id==='a-cover':[...m.addedNodes].some(x=>x.nodeType===1&&!x.classList.contains('jrl'))))soon()}).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['style']});
document.addEventListener('visibilitychange',go);addEventListener('scroll',go,{passive:true})})();
