// Rendert eine Götterbüste (Raymarching, WebGL2/SwiftShader) als PNG.
// node render.js <god> <out.png> [scale] [spp]
const {chromium}=require('playwright');const fs=require('fs');
const GODS=["hermes","merkur","sonne","saturn","mars","mond","venus","jupiter"];
const [,,god="hermes",out="out.png",scale="0.5",spp="1"]=process.argv;
const frag=fs.readFileSync(__dirname+'/bust.glsl','utf8');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
p.on('console',m=>console.log('[page]',m.text()));
const W=Math.round(640*+scale),H=Math.round(800*+scale);
const url=await p.evaluate(async({frag,W,H,G,spp})=>{
 const c=document.createElement('canvas');c.width=W;c.height=H;document.body.append(c);
 const gl=c.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false});
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,`#version 300 es
in vec2 a;void main(){gl_Position=vec4(a,0,1);}`));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,frag));gl.linkProgram(pr);
 if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);
 const bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const l=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 gl.uniform2f(gl.getUniformLocation(pr,'R'),W,H);gl.uniform1i(gl.getUniformLocation(pr,'G'),G);gl.uniform1i(gl.getUniformLocation(pr,'SPP'),spp);
 gl.enable(gl.SCISSOR_TEST);const T=80;
 for(let y=0;y<H;y+=T)for(let x=0;x<W;x+=T){gl.scissor(x,y,T,T);gl.drawArrays(gl.TRIANGLES,0,3);gl.finish();await new Promise(r=>setTimeout(r,0))}
 return c.toDataURL('image/png')},{frag,W,H,G:GODS.indexOf(god),spp:+spp});
fs.writeFileSync(out,Buffer.from(url.split(',')[1],'base64'));await b.close();console.log('ok',out)})().catch(e=>{console.error(e.message);process.exit(1)});
