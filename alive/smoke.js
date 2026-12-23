/* The picture of the «Hookahs» section of the menus lives: its own smoke climbs from the bottom up, the hookah stands still (Alex, 23.12.2026).
   alive/live-plate.webp: the picture without the hookah (top) and the map of the smoke (bottom); alive/live-hookah.webp: the hookah alone. */
(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
/* C: the canvas, w: its width, sp: speed, gn: how thick the rising smoke is */
const live=(C,w,sp,gn)=>{if(!C)return;
const g=C.getContext('webgl',{alpha:false,antialias:false,powerPreference:'low-power'});if(!g)return;
const F=`precision highp float;varying vec2 u;uniform sampler2D A,B;uniform float t,q;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
vec2 curl(vec2 p){float e=.08;float a=n(p+vec2(0,e)),b=n(p-vec2(0,e)),c=n(p+vec2(e,0)),d=n(p-vec2(e,0));return vec2(a-b,d-c)/(2.*e);}
vec3 P(vec2 p){p=clamp(p,.002,.998);return texture2D(A,vec2(p.x,p.y*.5)).rgb;}
float M(vec2 p){p=clamp(p,.002,.998);return texture2D(A,vec2(p.x,.5+p.y*.5)).r;}
void main(){vec2 p=u;float m=M(p);
 vec2 v=vec2(0.,-.075)+curl(p*4.2+vec2(0.,t*.10))*.034+curl(p*9.+vec2(3.,t*.17))*.012;v.x+=(p.x-.457)*.05*smoothstep(.55,.85,p.y);v.y*=mix(1.,.35,smoothstep(.66,.8,p.y));
 float s=t*.115,a=fract(s),b=fract(s+.5);
 vec3 c0=P(p-v*(a-.5)*1.7*m),c1=P(p-v*(b-.5)*1.7*m);vec3 c=mix(c0,c1,abs(2.*a-1.));
 /* brighter and darker breaths run through the smoke */
 float br=fb(p*vec2(3.,2.4)+vec2(t*.03,t*.16));c*=1.+m*(br-.47)*1.1;
 /* fresh wisps climbing around the hookah */
 float w=fb(p*vec2(5.,3.2)+curl(p*3.+t*.06)*.22+vec2(0.,t*.20));w=smoothstep(.5,.86,w);
 float zone=smoothstep(.86,.62,p.y)*smoothstep(.02,.4,p.y)*exp(-pow((p.x-.457)/.27,2.));
 vec3 tint=mix(vec3(.36,.78,.98),vec3(.68,.55,.98),smoothstep(.3,.62,p.x));c+=tint*w*zone*.42*q;
 /* the smoke from the coals */
 float y=(.118-p.y)/.118;if(y>-.12){float k=clamp(y,0.,1.);float cx=.457+(n(vec2(p.y*7.+t*.42,1.))-.5)*.16*k+(n(vec2(p.y*17.+t*.7,7.))-.5)*.05*k;float wd=.022+.075*k;float d=exp(-pow((p.x-cx)/wd,2.));float f=fb(vec2((p.x-cx)*16.,p.y*9.+t*.62));c+=vec3(.72,.78,1.)*d*smoothstep(.25,.75,f)*smoothstep(-.12,.12,y)*.62*q;}
 vec4 k=texture2D(B,p);c=mix(c,k.rgb,k.a);
 /* a little smoke passes in front of the glass */
 float fr=smoothstep(.56,.9,fb(p*vec2(4.,3.)+vec2(-t*.05,t*.15)+9.))*exp(-pow((p.x-.457)/.2,2.))*smoothstep(.5,.62,p.y)*smoothstep(.86,.74,p.y);c+=tint*fr*.3;
 gl_FragColor=vec4(c,1.);}`;
const V='attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.warn(g.getShaderInfoLog(o));return o},pr=g.createProgram();
g.attachShader(pr,sh(g.VERTEX_SHADER,V));g.attachShader(pr,sh(g.FRAGMENT_SHADER,F));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return;g.useProgram(pr);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(pr,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const T=g.getUniformLocation(pr,'t');g.uniform1f(g.getUniformLocation(pr,'q'),gn);g.uniform1i(g.getUniformLocation(pr,'A'),0);g.uniform1i(g.getUniformLocation(pr,'B'),1);
const load=(src,i)=>new Promise((ok,no)=>{const m=new Image();m.onload=()=>{try{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,g.createTexture());g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,m);for(const[k,v]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,k,v);ok()}catch(e){no(e)}};m.onerror=no;m.src=src});
let on=false,ready=false,run=0,last=0,time=20,started=false;
const draw=now=>{if(!on||document.hidden){run=0;return}requestAnimationFrame(draw);if(now-last<30)return;time+=Math.min(.06,(now-last)/1000)*sp;last=now;g.uniform1f(T,time);g.drawArrays(g.TRIANGLES,0,3);C.classList.add('on')};
const go=()=>{if(on&&ready&&!run){run=1;last=performance.now();requestAnimationFrame(draw)}};
C.addEventListener('webglcontextlost',()=>{on=false;ready=false;C.classList.remove('on')});
new IntersectionObserver(e=>{on=e[0].isIntersecting;if(on&&!started){started=true;C.width=w;C.height=Math.round(w*1.12);g.viewport(0,0,C.width,C.height);Promise.all([load('/alive/live-plate.webp',0),load('/alive/live-hookah.webp',1)]).then(()=>{ready=true;go()},()=>{})}go()},{rootMargin:'200px 0px'}).observe(C);
document.addEventListener('visibilitychange',go)};
/* the small picture of the «Hookahs» row in the menu */
const m=document.querySelector('#b-hookah .kb-h img');if(m){const b=document.createElement('i'),c=document.createElement('canvas');b.className='kl';c.setAttribute('aria-hidden','true');m.replaceWith(b);m.src='/alive/hk-classic.webp';b.append(m,c);live(c,360,1.5,1.7)}})();
