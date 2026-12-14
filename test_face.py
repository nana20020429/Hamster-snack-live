from playwright.sync_api import sync_playwright

FAKE = r"""
async () => {
  const T = window.__T;
  const c = document.createElement('canvas'); c.width = 720; c.height = 1280;
  const x = c.getContext('2d');
  x.fillStyle = '#2b2724'; x.fillRect(0,0,720,1280);
  const g = x.createRadialGradient(320,570,20,360,620,220);
  g.addColorStop(0,'#F3CDAF'); g.addColorStop(1,'#D9A984');
  x.fillStyle = g; x.beginPath(); x.ellipse(360,620,150,196,0,0,7); x.fill();
  for (const s of [-1,1]){
    x.fillStyle='#fff'; x.beginPath(); x.ellipse(360+s*66,594,21,14,0,0,7); x.fill();
    x.fillStyle='#3A2416'; x.beginPath(); x.arc(360+s*66,594,10,0,7); x.fill();
    x.strokeStyle='#5A3B26'; x.lineWidth=7; x.lineCap='round';
    x.beginPath(); x.moveTo(360+s*46,552); x.quadraticCurveTo(360+s*66,544,360+s*86,552); x.stroke();
    x.fillStyle='rgba(230,130,120,.18)'; x.beginPath(); x.ellipse(360+s*82,690,38,29,0,0,7); x.fill();
  }
  x.fillStyle='rgba(190,130,95,.55)'; x.beginPath(); x.ellipse(360,650,11,15,0,0,7); x.fill();
  x.strokeStyle='#B4553F'; x.lineWidth=8;
  x.beginPath(); x.moveTo(320,712); x.quadraticCurveTo(360,732,400,712); x.stroke();
  const st = c.captureStream(30);
  T.v.srcObject = st; await T.v.play().catch(()=>{});

  const N = 478, lm = Array.from({length:N},()=>({x:.5,y:.5,z:0}));
  const P=(i,px,py)=>{ lm[i]={x:px/720,y:py/1280,z:0}; };
  const CX=360, CY=620, RX=150, RY=196;
  const AX=[-90,-80,-70,-60,-50,-40,-30,-20,-10,0,10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200,210,220,230,240,250,260];
  T.oval.forEach((id,k)=>{ const a=AX[k]*Math.PI/180; P(id, CX+Math.cos(a)*RX, CY+Math.sin(a)*RY); });
  P(1,360,650); P(152,360,CY+RY); P(10,360,CY-RY); P(234,CX-RX,620); P(454,CX+RX,620);
  P(13,360,712); P(14,360,726); P(61,320,712); P(291,400,712);
  P(33,294,594); P(133,314,594); P(159,294,584); P(145,314,604);
  P(362,426,594); P(263,406,594); P(386,426,584); P(374,406,604);
  P(105,314,552); P(334,406,552);
  T.lm = lm; T.hasFace = true; T.mode = 'cam';
  return 'ok';
}
"""

with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--no-sandbox","--disable-gpu","--use-fake-ui-for-media-stream"])
    pg=b.new_page(viewport={"width":390,"height":844}); errs=[]
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto("file:///home/user/Doubao/chats/38458819984893442/ar-live-stage/index.html?debug=1")
    pg.wait_for_timeout(1200)
    pg.evaluate(FAKE); pg.wait_for_timeout(600)
    pg.click("#btnDemo"); pg.wait_for_timeout(500)
    pg.evaluate("window.__T.mode='cam'")
    for amt,name in [(0,'a0'),(1.2,'a12'),(2.4,'a24')]:
        pg.evaluate(f"window.__T.cheek={amt}")
        pg.wait_for_timeout(600)
        pg.screenshot(path=f"shots/{name}.png")
    print("errs:", list(dict.fromkeys(errs))[:3])
    b.close()
