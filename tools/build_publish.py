# Builds publish/: a copy of the site for hosts that need every file reviewable.
# It drops the binary glTF models and the HDR, loads Three.js r128 and the fonts from CDNs,
# and lights the scene from the sky photo. Run: python3 tools/build_publish.py
import os,shutil
src=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));out=os.path.join(src,'publish')
shutil.rmtree(out,ignore_errors=True);os.makedirs(out+'/assets/sky');os.makedirs(out+'/vendor')
shutil.copytree(src+'/assets/tex',out+'/assets/tex');shutil.copytree(src+'/assets/img',out+'/assets/img')
shutil.copy(src+'/assets/sky/kloppenheim_06_puresky.webp',out+'/assets/sky/');shutil.copy(src+'/vendor/waternormals.jpg',out+'/vendor/');shutil.copy(src+'/favicon.svg',out+'/')
s=open(src+'/index.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:70];s=s.replace(a,b)
# fonts from Google Fonts
rep('<link rel="preload" href="fonts/gloock.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="fonts/commissioner.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Commissioner:wght@100..900&family=Gloock&display=swap">')
rep('@font-face{font-family:"Gloock";font-weight:400;font-style:normal;font-display:swap;src:url(fonts/gloock.woff2) format("woff2")}\n','')
rep('@font-face{font-family:"Commissioner";font-weight:100 900;font-style:normal;font-display:swap;src:url(fonts/commissioner.woff2) format("woff2")}\n','')
# search description
rep('<meta name="description"','<meta name="claude:search" content="A scroll-driven 3D website for Selvane, a made-up small hotel on a sandstone cliff above the sea. Scrolling flies a camera from the water up to the hotel, pool and a room, then plays a day from dawn to night. Visitors can see rooms, check prices on an availability calendar and send a date request.">\n<meta name="description"')
# three.js from the CDN, pinned to r128
B='https://cdn.jsdelivr.net/npm/three@0.128.0/'
for f,p in [('three.min.js','build/'),('Sky.js','examples/js/objects/'),('Water.js','examples/js/objects/'),('RoundedBoxGeometry.js','examples/js/geometries/'),('Lensflare.js','examples/js/objects/'),('CopyShader.js','examples/js/shaders/'),('LuminosityHighPassShader.js','examples/js/shaders/'),('EffectComposer.js','examples/js/postprocessing/'),('RenderPass.js','examples/js/postprocessing/'),('ShaderPass.js','examples/js/postprocessing/'),('UnrealBloomPass.js','examples/js/postprocessing/')]:
    rep(f'<script src="vendor/{f}"></script>',f'<script src="{B}{p}{f}"></script>')
rep('<script src="vendor/GLTFLoader.js"></script>\n','');rep('<script src="vendor/RGBELoader.js"></script>\n','')
# no binary assets: no scanned props, lighting from the sky photo
rep(",GL=new THREE.GLTFLoader(LM),RL=new THREE.RGBELoader(LM).setDataType(THREE.FloatType)","")
rep("  ['shrub_02','rock_09','potted_plant_04','modern_arm_chair_01','throw_pillows_01','ceramic_vase_01'].forEach(n=>GL.load(`assets/models/${n}/${n}.gltf`,g=>A.models[n]=g.scene));\n","")
rep("  RL.load('assets/sky/kloppenheim_06_puresky_1k.hdr',t=>A.hdr=t);\n","")
rep("const place=(name,x,y,z,height,ry=0)=>{const o=A.models[name].clone(true);","const place=(name,x,y,z,height,ry=0)=>{if(!A.models[name])return null;const o=A.models[name].clone(true);")
rep("const scatter=(name,N,pick,cast=false)=>{const src=A.models[name];","const scatter=(name,N,pick,cast=false)=>{const src=A.models[name];if(!src)return;")
i=s.index("  const YAW=(()=>{");j=s.index("elev:Math.max(.035,Math.asin(dir.y))}})();")+len("elev:Math.max(.035,Math.asin(dir.y))}})();")
s=s[:i]+"  const YAW={yaw:-1.4728,elev:.0828}; // the sun's place in the sky photo, measured once from the HDR"+s[j:]
rep("new THREE.MeshBasicMaterial({map:A.hdr,side:THREE.BackSide})","new THREE.MeshBasicMaterial({map:A.photo,side:THREE.BackSide})")
assert 'A.hdr' not in s and 'GLTFLoader' not in s and 'vendor/three' not in s
open(out+'/index.html','w').write(s);print('ok')
