# Quickplay Collection — automated quality audit

Generated from the repository contents. Heuristics are intentionally conservative; false positives are preferable to silently missing a control path.

| Game | Platform | Native pause | Native restart | Native touch | Touch gap? | Audio | Storage | i18n signal | Bytes |
|---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|
| `Nebula_Duel.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 1280448 |
| `a_ultima_represa.html` | none | — | ✅ | ✅ | — | ✅ | ✅ | ✅ | 8598761 |
| `advinhe_o_numero.html` | v2 | — | ✅ | — | ⚠️ | ✅ | ✅ | ✅ | 22428 |
| `alien_threat.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 551938 |
| `alien_threat_3d.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 524508 |
| `atomic_raid.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 363869 |
| `bow_and_arrow.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 94917 |
| `brain_matrix.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 111629 |
| `campo_minado.html` | v1 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 73963 |
| `click_speed.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 35680 |
| `corrida_de_cavalos.html` | none | — | ✅ | ✅ | — | ✅ | ✅ | ✅ | 47510 |
| `domination_wars.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 67573 |
| `dropworks.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 144991 |
| `foguetinho.html` | v2 | — | — | ✅ | — | ✅ | ✅ | ✅ | 71237 |
| `guerra_das_faccoes.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 659793 |
| `hover_heroes_25d.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 2668863 |
| `hover_heroes_2d.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 2578531 |
| `hover_heroes_3d.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 3156819 |
| `idle_trader.html` | v1 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 82615 |
| `iron_delta.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 167632 |
| `iron_delta_25d.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 215342 |
| `jogo_da_forca.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 61874 |
| `jogo_da_velha.html` | v2 | — | ✅ | ✅ | — | ✅ | ✅ | ✅ | 22196 |
| `kombo_blocks.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 118942 |
| `memory_genius.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 55024 |
| `pixel_bomberman.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 35170 |
| `pixel_joust.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 39531 |
| `pong.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 320484 |
| `psycho_worms.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 6611051 |
| `reef_runner.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 281487 |
| `rift_run.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | — | 158626 |
| `salve_os_gatinhos.html` | v2 | — | — | ✅ | — | ✅ | ✅ | ✅ | 122409 |
| `skate_or_die.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 271934 |
| `snowball_avalanche.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 942080 |
| `sudoku.html` | v2 | — | — | — | — | ✅ | ✅ | ✅ | 39066 |
| `survive_ninja_mayhem.html` | none | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 1516338 |
| `the_worm.html` | v2 | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | 34279 |
| `torre_de_hanoi.html` | v2 | — | ✅ | ✅ | — | ✅ | ✅ | ✅ | 31009 |

## Automated findings

- Platform layer not v2: `a_ultima_represa.html`, `alien_threat.html`, `alien_threat_3d.html`, `atomic_raid.html`, `brain_matrix.html`, `campo_minado.html`, `corrida_de_cavalos.html`, `dropworks.html`, `guerra_das_faccoes.html`, `hover_heroes_25d.html`, `hover_heroes_2d.html`, `hover_heroes_3d.html`, `idle_trader.html`, `kombo_blocks.html`, `pixel_joust.html`, `pong.html`, `psycho_worms.html`, `rift_run.html`, `snowball_avalanche.html`, `survive_ninja_mayhem.html`
- No native pause signal: `a_ultima_represa.html`, `advinhe_o_numero.html`, `corrida_de_cavalos.html`, `foguetinho.html`, `jogo_da_velha.html`, `salve_os_gatinhos.html`, `sudoku.html`, `torre_de_hanoi.html`
- No native restart/new-game signal: `foguetinho.html`, `salve_os_gatinhos.html`, `sudoku.html`
- Canvas + keyboard but no native touch signal: `advinhe_o_numero.html`

## Per-game controls and balance candidates

### `Nebula_Duel.html`
**Control flow signals**
- `L2714: function startAsteroidRain(gs) {`
- `L3874: window.addEventListener('keydown', handleKeyDown);`
- `L4133: window.addEventListener('keydown', handleKeyPress);`
- `L4415: window.addEventListener('keydown', handleKeyDown);`
- `L4538: window.addEventListener('keydown', handleKeyDown);`
- `L4629: document.addEventListener('keydown', handleKeyDown);`
- `L5460: function startLoop(mode) {`
- `L5491: if (audioContext.state === 'suspended') {`
- `L5635: const resumeMusic = () => { paused = false; if (audioContext?.state === 'suspended')`
**Gameplay tuning signals**
- `L623: console.warn('Scripts "build/three.js" and "build/three.min.js" are deprecated with r150+, and will be removed with r160. Please use ES Modules or alternatives: https://threejs.org/docs/index.html#manual/en/introduction/Installation'),`
- `L780: function luminance(hex){ const c = hexToRgb(hex); const n = [c.r,c.g,c.b].map(v => { v/=255; return v <= 0.04045 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4);}); return n[0]*0.2126+n[1]*0.7152+n[2]*0.0722; }`
- `L781: function textColorFor(bg){ return luminance(bg) > 0.46 ? '#0a1020' : '#f8fcff'; }`
- `L863: const ring = (radius=s*.22, alpha=1) => { ctx.save(); ctx.globalAlpha=alpha; ctx.strokeStyle = accent; ctx.lineWidth = s*.035; ctx.beginPath(); ctx.arc(0,-s*.02,radius,0,Math.PI*2); ctx.stroke(); ctx.restore(); };`
- `L919: const countryColors = pickUnique(rng, country.palette, Math.min(3, country.palette.length));`
- `L924: const accent = luminance(mixed[2]) > 0.45 ? darken(mixed[2],0.18) : lighten(mixed[2],0.18);`
- `L974: const plateW=Math.min(w*.58,170);const plateX=(w-plateW)/2;const plateY=h*.79;`
- `L989: const speedDeltaPct = forced.isCustom ? 0 : Math.round(-10 + rng()*20);`
- `L990: const speedBaseFactor = forced.isCustom ? 1 : +(1 + speedDeltaPct/100).toFixed(3);`
- `L1009: speedVariance: forced.isCustom ? 0.03 : 0.02,`
- `L1011: averageSpeedLabel: forced.isCustom ? 'Padrão ±3%' : '${speedDeltaPct>=0?'+':''}${speedDeltaPct}% base · oscilação ±2%'`
- `L1025: teams.forEach((team,index)=>{ team.intelligenceRank = index + 1; team.levelSeed = index + 1; });`
- `L1049: const active = picked.map((team,index) => ({...team, tournamentLevel:index+1, tournamentSlot:index+1}));`
- `L1055: function getLevelTeam(activeTournament, roster, level){ return (Array.isArray(activeTournament) && activeTournament[level-1]) || (Array.isArray(roster) && roster[level-1]) || null; }`
- `L1057: function formatSpeed(team){ if (!team) return '0%'; if (team.isCustom) return 'Padrão ±3%'; return '${team.speedDeltaPct >= 0 ? '+' : ''}${team.speedDeltaPct}% · oscilação ±2%'; }`
- `L1060: 'P01 — Criar módulo TeamSystem com gerador procedural de 100 equipes, nacionalidades, nomes, estilos, velocidades e inteligência, mais desenho de brasões e mini-bandeiras em canvas.',`
- `L1129: const timer = window.setTimeout(() => setReady(true), 850);`
- `L1153: react_1.default.createElement("div", { className: "sr-duel-ship enemy" },`
- `L1171: const { screen, setScreen, lastGameStats, settings, t, currentLevel, completeLevel, startLevel, rerollTournament } = (0, GameContext_1.useGameState)();`
- `L1195: const onLevelComplete = (0, react_1.useCallback)(() => {`
- `L1207: const onRetryLevel = (0, react_1.useCallback)(() => { startLevel(currentLevel); }, [startLevel, currentLevel]);`
- `L1217: return react_1.default.createElement(Game_1.default, { onGameOver: onGameOver, onLevelComplete: onLevelComplete, onReturnToMenu: onReturnToMenu });`
- `L1219: return react_1.default.createElement(GameOverScreen_1.default, { stats: lastGameStats, onRestart: onReturnToMenu, onRetry: onRetryLevel });`
- `L1231: react_1.default.createElement("div", { className: 'relative w-full max-w-[1200px] aspect-[4/3] glassmorphism rounded-2xl shadow-2xl shadow-[var(--primary-glow)]/10 flex items-center justify-center ${immersiveUiClass}' },`
- `L1259: const { highestLevelUnlocked, startLevel, t, activeTournament } = (0, GameContext_1.useGameState)();`
- `L1260: const currentLevelRef = (0, react_1.useRef)(null);`
- `L1267: const level = index + 1;`
- `L1271: const levelData = window.SR_LEVELS[level - 1];`

### `a_ultima_represa.html`
**Control flow signals**
- No compact control-flow signal detected.
**Gameplay tuning signals**
- `L945: float getAlphaHashThreshold( vec3 position ) {`
- `L950: float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );`
- `L961: float a = min( lerpFactor, 1.0 - lerpFactor );`
- `L967: float threshold = ( x < ( 1.0 - a ) )`
- `L970: return clamp( threshold , 1.0e-6, 1.0 );`
- `L1006: uniform highp sampler2D batchingTexture;`
- `L1007: uniform highp usampler2D batchingIdTexture;`
- `L1074: float phase = 2.0 * PI * OPD * 1.0e-9;`
- `L1078: vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );`
- `L1079: xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );`
- `L1118: return max( I, vec3( 0.0 ) );`
- `L1132: vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );`
- `L1136: vec3 R2 = cross( vN, vSigmaX );`
- `L1137: float fDet = dot( vSigmaX, R1 ) * faceDirection;`
- `L1227: float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }`
- `L1229: highp float rand( const in vec2 uv ) {`
- `L1230: const highp float a = 12.9898, b = 78.233, c = 43758.5453;`
- `L1231: highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );`
- `L1238: float maxComponent = max3( abs( v ) );`
- `L1366: return ENVMAP_MAX_LOD * r * ( 2.0 - r );`
- `L1395: vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );`
- `L1544: float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );`
- `L1683: vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );`
- `L1685: material.roughness = max( roughnessFactor, 0.045 );`
- `L1687: material.roughness = min( material.roughness, 1.0 );`
- `L1712: material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;`
- `L1730: material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );`
- `L1732: material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );`

### `advinhe_o_numero.html`
**Control flow signals**
- `L137: function resetarJogo() {`
- `L153: document.getElementById('palpite').addEventListener('keydown', function(event) {`
**Gameplay tuning signals**
- `L32: let tentativas = 0;`
- `L33: let tempoRestante = 180;`
- `L42: if (tempoRestante <= 0) {`
- `L56: const t = Math.max(0, Math.min(180, tempo));`
- `L116: if (tentativas === 0) iniciarCronometro();`
- `L139: tentativas = 0;`
- `L140: tempoRestante = 180;`

### `alien_threat.html`
**Control flow signals**
- `L277: function resumeAudio(){let ctx=ensureAudio();if(!ctx)return Promise.resolve(null);if(ctx.state==='running')return Promise.resolve(ctx);if(audioResumePromise)return audioResumePromise;audioResumePromise=ctx.resume().catch(()=>null).then(()=>{audioResumePromise=null;return ctx.state==='running'?ctx:null});return audioResumePromise}`
- `L279: function startCue(){if(!cfg.sound)return;duckMusic(.48,.7);alienPulseSfx(.8);tone(63,.42,'sine',.055,'sfx');tone(91,.28,'sawtooth',.022,'sfx',.12)}`
- `L303: function beginRunAudio(withCue=true){if(!cfg.sound)return;let token=++runAudioToken,ctx=ensureAudio();if(!ctx)return;resumeAudio().then(ok=>{if(!ok||token!==runAudioToken||state!=='play'||!cfg.sound)return;if(withCue)startCue();setTimeout(()=>{if(token===runAudioToken&&state==='play'&&cfg.sound)music()},withCue?430:0)})}`
- `L304: function unlockAudioFromGesture(){if(!cfg.sound)return;resumeAudio().then(ok=>{if(ok&&state==='play'&&!seqTimer)music(musicKind||'normal')})}`
- `L317: function music(kind='normal'){if(seqTimer){clearTimeout(seqTimer);seqTimer=null}let token=++musicToken;if(kind==='off'||!cfg.sound)return;musicKind=kind;musicStep=0;let ctx=ensureAudio();if(!ctx)return;if(ctx.state==='running')scheduleMusic(token);else resumeAudio().then(ok=>{if(ok&&token===musicToken&&cfg.sound&&state==='play')scheduleMusic(token)})}`
- `L321: let input={x:0,y:-1,keys:{},jump:false,trick:false,gpj:false,gpp:false},state='menu',world=[],biomass=[],fx=[],trail=[],marks=[],absorptionFx=[],santa=null,ufo=null,beast=null,deathCrash=null,nextSanta=210,nextUfo=95,mode='survival',time=0,dist=0,score=0,style=0,gates=0,miss=0,cam=0,shake=0,buried=0,life=100,timeLimit=60,terrainNotice=0;`
- `L398: addEventListener('keydown',e=>{input.keys[e.code]=true;if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Space'].includes(e.code))e.preventDefault();if(e.code==='Escape')pause();if(e.code==='F2'&&state==='play')reset(mode);if(e.code==='KeyH')$('#hud').classList.toggle('hidden')});addEventListener('keyup',e=>input.keys[e.code]=false);`
- `L399: cv.addEventListener('mousemove',e=>{if(state!=='play')return;let r=cv.getBoundingClientRect(),sx=(e.clientX-r.left)/r.width*W,sy=(e.clientY-r.top)/r.height*H,m=screenToWorld(sx,sy);input.x=clamp((m.x-p.x)/92,-1,1);input.y=clamp((m.y-p.y)/115,-1,1);pointerSteerUntil=performance.now()+320});`
- `L520: if(state==='crash'&&deathCrash?.shattered)return;`
- `L653: function startIncidentIntro(modeName){installCommercialOverlay();commercialV3.seen.clear();commercialV3.intro=null;commercialV3.skipArmed=false;baseReset(modeName)}`
- `L656: function reset(m='survival'){commercialV3.intro=null;commercialV3.skipArmed=false;baseReset(m)}`
- `L666: function drawCommercialV3(){if(state==='intro'){drawIncidentIntro();return}if(state!=='play'&&state!=='pause')return;let s=worldToScreen(p.x,p.y),r=Math.max(18,p.r*camera.finalZoom),pulse=1+Math.sin(time*5.2)*.06;g.save();g.globalCompositeOperation='screen';`
**Gameplay tuning signals**
- `L122: const IS_MOBILE=matchMedia('(pointer: coarse)').matches,MIN_ZOOM=IS_MOBILE?.32:.34,MAX_ZOOM=1,MAX_RADIUS=600,DEBUG_CAMERA=false,MAX_SPAWN_PER_UPDATE=IS_MOBILE?4:7,MAX_ENTITIES=IS_MOBILE?125:170,MAX_PARTICLES=IS_MOBILE?280:450,MAX_MARKS=IS_MOBILE?220:350,MAX_TRAIL=500;`
- `L123: const camera={x:W/2,y:H/2,zoom:1,targetZoom:1,impactZoom:1,growthZoom:1,lookAheadX:0,lookAheadY:0,offsetY:0,finalZoom:1,bounds:null};`
- `L124: const ISLAND_RADIUS=7600,COAST_WIDTH=520,CHUNK_WIDTH=720,CHUNK_HEIGHT=620,MAX_CHUNKS_GENERATED_PER_UPDATE=IS_MOBILE?1:2,REBASE_DISTANCE=50000,WORLD_SEED=0x5a17c9d3;`
- `L127: const CONTAM_CELL=24,MAX_CONTAM_PER_CHUNK=220;let contaminationStore=new Map(),contaminationStep=0;`
- `L128: const deluxe={weather:'clear',weatherStrength:0,targetWeatherStrength:0,lastBiome:'alpine',combo:0,comboTimer:0,bestCombo:0,variety:new Set(),districtScore:0,eventBonus:0,wind:0,oneShotBiome:true};`
- `L133: function updateCombo(type,value){deluxe.combo=Math.min(99,deluxe.combo+1);deluxe.comboTimer=2.8;deluxe.bestCombo=Math.max(deluxe.bestCombo,deluxe.combo);deluxe.variety.add(type);let varietyBonus=Math.min(2.5,1+deluxe.variety.size*.08),multi=1+Math.min(3,deluxe.combo*.035);return Math.round(value*varietyBonus*multi)}`
- `L156: return{key:chunkKey(cx,cy),x:cx,y:cy,seed,biome,district:biome,urbanity:biome==='downtown'?1:biome==='commercial'?.82:biome==='industrial'?.7:biome==='residential'?.48:biome==='village'?.2:.05,difficulty:Math.min(1,Math.max(0,cy/80)),density:.9+random()*.35,corridor:0,roadWidth:avenueX||avenueY?88:54,avenueX,avenueY,events:[],entities:[],loaded:false};`
- `L161: if(b==='frozen')return r<.24?'dog':r<.37?'bear':r<.43?'villager':r<.54?'rock':r<.65?'hydrant':r<.74?'skatePark':r<.82?'cityBlock':r<.90?'tourist':r<.97?'truck':'waterTower';`
- `L162: if(b==='industrial')return r<.13?'warehouse':r<.24?'factory':r<.33?'garage':r<.42?'parking':r<.50?'train':r<.57?'maintenance':r<.64?'truck':r<.71?'fireTruck':r<.77?'car':r<.84?'waterTower':r<.90?'billboard':r<.96?'powerPlant':r<.985?'villager':'monsterTruck';`
- `L168: const STRUCTURE_COMBO_WINDOW=2.2;let structureCombo={count:0,lastAt:-99,expires:0,mult:1,best:0,lastTier:0};`
- `L179: function featureEntity(chunk,type,x,y,extra={}){let st=OBJECT_STATS[type]||[10,10];return pushChunkEntity(chunk,{type,x,y,w:st[0]*1.2,h:st[0],size:st[0],value:st[1],variant:0,phase:0,hit:false,gone:false,chunkKey:chunk.key,biome:chunk.biome,material:materialFor(type),hp:1,maxHp:1,...extra})}`
- `L182: function makeRiverPoints(random,height=CHUNK_HEIGHT*1.18,turns=7){let pts=[],phase=random()*TAU,amp=35+random()*90,drift=(random()-.5)*60;for(let i=0;i<turns;i++){let t=i/(turns-1),yy=-height/2+t*height,xx=Math.sin(phase+t*(2.2+random()*2.2)*Math.PI)*amp+(t-.5)*drift;pts.push([xx,yy])}return pts}`
- `L203: if(random()<.045)featureEntity(chunk,'lake',cx,cy,{w:100+random()*170,h:60+random()*100,size:0,terrainHazard:true,decorative:true,waterPower:.5});`
- `L204: if(random()<.035)featureEntity(chunk,'river',cx,cy,{w:18+random()*20,h:CHUNK_HEIGHT*1.2,size:0,terrainHazard:true,decorative:true,points:makeRiverPoints(random),waterPower:.45});chunk.loaded=true;return`
- `L206: let pool=cityBuildingPool(d),roadX=chunk.avenueX?88:54,roadY=chunk.avenueY?78:48,sidewalk=14,marginX=roadX*.5+sidewalk+12,marginY=roadY*.5+sidewalk+12,blocks=[[-1,-1],[1,-1],[-1,1],[1,1]],blockW=CHUNK_WIDTH*.5-marginX-18,blockH=CHUNK_HEIGHT*.5-marginY-18;`
- `L223: function canOverrun(e){if(!e||e.terrainHazard||e.decorative)return false;let ballSpan=Math.max(p.r,p.targetR*.96)*2,objectSpan=Math.max(4,e.size||Math.max(e.w||0,e.h||0)*.5),need=overrunRequirement(e);return ballSpan>=objectSpan*need}`
- `L224: function overrunImpact(e){let beforeSpeed=p.speed,beforeMass=p.mass;bury(e);p.speed=Math.max(beforeSpeed,p.speed,p.speedPeak||0);p.speedPeak=Math.max(p.speedPeak||0,p.speed);p.vx*=.985;camera.impactZoom=Math.max(camera.impactZoom,.985);shake=Math.min(shake,Math.max(1.2,(e.size||8)*.035));return p.mass>beforeMass}`
- `L227: function clamp(v,a,b){return Math.max(a,Math.min(b,v))}function lerp(a,b,t){return a+(b-a)*clamp(t,0,1)}`
- `L228: function radiusFromMass(mass){let raw=Math.sqrt(Math.max(0,mass));if(raw<=80)return raw;if(raw<=160)return 80+(raw-80)*.7;return Math.min(MAX_RADIUS,136+(raw-160)*.45)}`
- `L229: function calculateTargetZoom(r){let z;if(r<=40)z=1;else if(r<=75)z=lerp(1,.9,(r-40)/35);else if(r<=130)z=lerp(.9,.79,(r-75)/55);else if(r<=180)z=lerp(.79,.70,(r-130)/50);else if(r<=300)z=lerp(.70,.58,(r-180)/120);else if(r<=450)z=lerp(.58,.46,(r-300)/150);else z=lerp(.46,IS_MOBILE?.35:.37,(r-450)/150);return clamp(z*.5,MIN_ZOOM*.88,MAX_ZOOM*.5)}`
- `L233: function getTargetEntityCount(){let factor=1/(camera.zoom*camera.zoom),raw=46*DIFF[cfg.dif].density*Math.min(2.8,factor);return clamp(Math.round(raw),40,MAX_ENTITIES)}`
- `L264: const PREVIEW=new URLSearchParams(location.search).get('preview')==='1',GAME_ID='alien_threat',SHARED_STATS='ppg_minigames_stats_v1';let statActive=false,statLast=performance.now();`
- `L268: function flushShared(){if(PREVIEW||!statActive)return;let now=performance.now(),delta=Math.min(10,Math.max(0,(now-statLast)/1000));statLast=now;if(delta<.05)return;let all=sharedRead(),s=all[GAME_ID]||{};s.totalSeconds=(s.totalSeconds||0)+delta;all[GAME_ID]=s;sharedWrite(all)}`
- `L273: let ac,seqTimer=null,musicToken=0,musicStep=0,musicKind='normal',noiseBuffer=null,windBuffer=null,crowdAudioTimer=0,windAudioTimer=0,bgmBus=null,bgmTone=null,sfxBus=null,masterBus=null,masterComp=null,audioResumePromise=null,runAudioToken=0,musicRecoveryCooldown=0,lastMusicBeat=0,crawlAudioTimer=0,growthAudioRadius=9;const MUSIC_GAIN=1.9;`
- `L276: function duckMusic(amount=.58,duration=.34){let ctx=ensureAudio();if(!ctx||!bgmBus)return;let now=ctx.currentTime,target=Math.max(.24,Math.min(1.06,amount));bgmBus.gain.cancelScheduledValues(now);bgmBus.gain.setTargetAtTime(target,now,.025);bgmBus.gain.setTargetAtTime(1.06,now+Math.max(.08,duration),.08)}`
- `L284: function crawlSfx(){if(!cfg.sound||state!=='play')return;let size=clamp(p.r/300,0,1),speed=clamp(p.speed/260,0,1),base=48-size*15;filteredNoise(.12+.08*size,'lowpass',135+speed*95,.009+.014*size);tone(base,.09+.07*size,'sine',.01+.012*size,'sfx');if(size>.45)tone(base*.66,.16,'triangle',.006+.008*size,'sfx',.025)}`
- `L314: function windGust(intensity=.5){alienPulseSfx(.3+intensity*.5)}`
- `L315: function updateEnvironmentalAudio(dt){if(!cfg.sound||state!=='play')return;crawlAudioTimer-=dt;crowdAudioTimer-=dt;if(crawlAudioTimer<=0){crawlSfx();crawlAudioTimer=clamp(.48-p.speed*.0007-p.r*.00035,.17,.48)}if(crowdAudioTimer<=0){let danger=musicTension();if(Math.random()<.18+danger*.2)alienPulseSfx(.25+danger*.55);crowdAudioTimer=rnd(2.4,4.8)}}`

### `alien_threat_3d.html`
**Control flow signals**
- `L277: function resumeAudio(){let ctx=ensureAudio();if(!ctx)return Promise.resolve(null);if(ctx.state==='running')return Promise.resolve(ctx);if(audioResumePromise)return audioResumePromise;audioResumePromise=ctx.resume().catch(()=>null).then(()=>{audioResumePromise=null;return ctx.state==='running'?ctx:null});return audioResumePromise}`
- `L279: function startCue(){if(!cfg.sound)return;duckMusic(.48,.7);alienPulseSfx(.8);tone(63,.42,'sine',.055,'sfx');tone(91,.28,'sawtooth',.022,'sfx',.12)}`
- `L303: function beginRunAudio(withCue=true){if(!cfg.sound)return;let token=++runAudioToken,ctx=ensureAudio();if(!ctx)return;resumeAudio().then(ok=>{if(!ok||token!==runAudioToken||state!=='play'||!cfg.sound)return;if(withCue)startCue();setTimeout(()=>{if(token===runAudioToken&&state==='play'&&cfg.sound)music()},withCue?430:0)})}`
- `L304: function unlockAudioFromGesture(){if(!cfg.sound)return;resumeAudio().then(ok=>{if(ok&&state==='play'&&!seqTimer)music(musicKind||'normal')})}`
- `L317: function music(kind='normal'){if(seqTimer){clearTimeout(seqTimer);seqTimer=null}let token=++musicToken;if(kind==='off'||!cfg.sound)return;musicKind=kind;musicStep=0;let ctx=ensureAudio();if(!ctx)return;if(ctx.state==='running')scheduleMusic(token);else resumeAudio().then(ok=>{if(ok&&token===musicToken&&cfg.sound&&state==='play')scheduleMusic(token)})}`
- `L321: let input={x:0,y:-1,keys:{},jump:false,trick:false,gpj:false,gpp:false},state='menu',world=[],biomass=[],fx=[],trail=[],marks=[],absorptionFx=[],santa=null,ufo=null,beast=null,deathCrash=null,nextSanta=210,nextUfo=95,mode='survival',time=0,dist=0,score=0,style=0,gates=0,miss=0,cam=0,shake=0,buried=0,life=100,timeLimit=60,terrainNotice=0;`
- `L398: addEventListener('keydown',e=>{input.keys[e.code]=true;if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Space'].includes(e.code))e.preventDefault();if(e.code==='Escape')pause();if(e.code==='F2'&&state==='play')reset(mode);if(e.code==='KeyH')$('#hud').classList.toggle('hidden')});addEventListener('keyup',e=>input.keys[e.code]=false);`
- `L399: cv.addEventListener('mousemove',e=>{if(state!=='play')return;let r=cv.getBoundingClientRect(),sx=(e.clientX-r.left)/r.width*W,sy=(e.clientY-r.top)/r.height*H,m=screenToWorld(sx,sy);input.x=clamp((m.x-p.x)/92,-1,1);input.y=clamp((m.y-p.y)/115,-1,1);pointerSteerUntil=performance.now()+320});`
- `L520: if(state==='crash'&&deathCrash?.shattered)return;`
- `L653: function startIncidentIntro(modeName){installCommercialOverlay();commercialV3.seen.clear();commercialV3.intro=null;commercialV3.skipArmed=false;baseReset(modeName)}`
- `L656: function reset(m='survival'){commercialV3.intro=null;commercialV3.skipArmed=false;baseReset(m)}`
- `L666: function drawCommercialV3(){if(state==='intro'){drawIncidentIntro();return}if(state!=='play'&&state!=='pause')return;let s=worldToScreen(p.x,p.y),r=Math.max(18,p.r*camera.finalZoom),pulse=1+Math.sin(time*5.2)*.06;g.save();g.globalCompositeOperation='screen';`
**Gameplay tuning signals**
- `L122: const IS_MOBILE=matchMedia('(pointer: coarse)').matches,MIN_ZOOM=IS_MOBILE?.32:.34,MAX_ZOOM=1,MAX_RADIUS=600,DEBUG_CAMERA=false,MAX_SPAWN_PER_UPDATE=IS_MOBILE?4:7,MAX_ENTITIES=IS_MOBILE?125:170,MAX_PARTICLES=IS_MOBILE?280:450,MAX_MARKS=IS_MOBILE?220:350,MAX_TRAIL=500;`
- `L123: const camera={x:W/2,y:H/2,zoom:1,targetZoom:1,impactZoom:1,growthZoom:1,lookAheadX:0,lookAheadY:0,offsetY:0,finalZoom:1,bounds:null};`
- `L124: const ISLAND_RADIUS=7600,COAST_WIDTH=520,CHUNK_WIDTH=720,CHUNK_HEIGHT=620,MAX_CHUNKS_GENERATED_PER_UPDATE=IS_MOBILE?1:2,REBASE_DISTANCE=50000,WORLD_SEED=0x5a17c9d3;`
- `L127: const CONTAM_CELL=24,MAX_CONTAM_PER_CHUNK=220;let contaminationStore=new Map(),contaminationStep=0;`
- `L128: const deluxe={weather:'clear',weatherStrength:0,targetWeatherStrength:0,lastBiome:'alpine',combo:0,comboTimer:0,bestCombo:0,variety:new Set(),districtScore:0,eventBonus:0,wind:0,oneShotBiome:true};`
- `L133: function updateCombo(type,value){deluxe.combo=Math.min(99,deluxe.combo+1);deluxe.comboTimer=2.8;deluxe.bestCombo=Math.max(deluxe.bestCombo,deluxe.combo);deluxe.variety.add(type);let varietyBonus=Math.min(2.5,1+deluxe.variety.size*.08),multi=1+Math.min(3,deluxe.combo*.035);return Math.round(value*varietyBonus*multi)}`
- `L156: return{key:chunkKey(cx,cy),x:cx,y:cy,seed,biome,district:biome,urbanity:biome==='downtown'?1:biome==='commercial'?.82:biome==='industrial'?.7:biome==='residential'?.48:biome==='village'?.2:.05,difficulty:Math.min(1,Math.max(0,cy/80)),density:.9+random()*.35,corridor:0,roadWidth:avenueX||avenueY?88:54,avenueX,avenueY,events:[],entities:[],loaded:false};`
- `L161: if(b==='frozen')return r<.24?'dog':r<.37?'bear':r<.43?'villager':r<.54?'rock':r<.65?'hydrant':r<.74?'skatePark':r<.82?'cityBlock':r<.90?'tourist':r<.97?'truck':'waterTower';`
- `L162: if(b==='industrial')return r<.13?'warehouse':r<.24?'factory':r<.33?'garage':r<.42?'parking':r<.50?'train':r<.57?'maintenance':r<.64?'truck':r<.71?'fireTruck':r<.77?'car':r<.84?'waterTower':r<.90?'billboard':r<.96?'powerPlant':r<.985?'villager':'monsterTruck';`
- `L168: const STRUCTURE_COMBO_WINDOW=2.2;let structureCombo={count:0,lastAt:-99,expires:0,mult:1,best:0,lastTier:0};`
- `L179: function featureEntity(chunk,type,x,y,extra={}){let st=OBJECT_STATS[type]||[10,10];return pushChunkEntity(chunk,{type,x,y,w:st[0]*1.2,h:st[0],size:st[0],value:st[1],variant:0,phase:0,hit:false,gone:false,chunkKey:chunk.key,biome:chunk.biome,material:materialFor(type),hp:1,maxHp:1,...extra})}`
- `L182: function makeRiverPoints(random,height=CHUNK_HEIGHT*1.18,turns=7){let pts=[],phase=random()*TAU,amp=35+random()*90,drift=(random()-.5)*60;for(let i=0;i<turns;i++){let t=i/(turns-1),yy=-height/2+t*height,xx=Math.sin(phase+t*(2.2+random()*2.2)*Math.PI)*amp+(t-.5)*drift;pts.push([xx,yy])}return pts}`
- `L203: if(random()<.045)featureEntity(chunk,'lake',cx,cy,{w:100+random()*170,h:60+random()*100,size:0,terrainHazard:true,decorative:true,waterPower:.5});`
- `L204: if(random()<.035)featureEntity(chunk,'river',cx,cy,{w:18+random()*20,h:CHUNK_HEIGHT*1.2,size:0,terrainHazard:true,decorative:true,points:makeRiverPoints(random),waterPower:.45});chunk.loaded=true;return`
- `L206: let pool=cityBuildingPool(d),roadX=chunk.avenueX?88:54,roadY=chunk.avenueY?78:48,sidewalk=14,marginX=roadX*.5+sidewalk+12,marginY=roadY*.5+sidewalk+12,blocks=[[-1,-1],[1,-1],[-1,1],[1,1]],blockW=CHUNK_WIDTH*.5-marginX-18,blockH=CHUNK_HEIGHT*.5-marginY-18;`
- `L223: function canOverrun(e){if(!e||e.terrainHazard||e.decorative)return false;let ballSpan=Math.max(p.r,p.targetR*.96)*2,objectSpan=Math.max(4,e.size||Math.max(e.w||0,e.h||0)*.5),need=overrunRequirement(e);return ballSpan>=objectSpan*need}`
- `L224: function overrunImpact(e){let beforeSpeed=p.speed,beforeMass=p.mass;bury(e);p.speed=Math.max(beforeSpeed,p.speed,p.speedPeak||0);p.speedPeak=Math.max(p.speedPeak||0,p.speed);p.vx*=.985;camera.impactZoom=Math.max(camera.impactZoom,.985);shake=Math.min(shake,Math.max(1.2,(e.size||8)*.035));return p.mass>beforeMass}`
- `L227: function clamp(v,a,b){return Math.max(a,Math.min(b,v))}function lerp(a,b,t){return a+(b-a)*clamp(t,0,1)}`
- `L228: function radiusFromMass(mass){let raw=Math.sqrt(Math.max(0,mass));if(raw<=80)return raw;if(raw<=160)return 80+(raw-80)*.7;return Math.min(MAX_RADIUS,136+(raw-160)*.45)}`
- `L229: function calculateTargetZoom(r){let z;if(r<=40)z=1;else if(r<=75)z=lerp(1,.9,(r-40)/35);else if(r<=130)z=lerp(.9,.79,(r-75)/55);else if(r<=180)z=lerp(.79,.70,(r-130)/50);else if(r<=300)z=lerp(.70,.58,(r-180)/120);else if(r<=450)z=lerp(.58,.46,(r-300)/150);else z=lerp(.46,IS_MOBILE?.35:.37,(r-450)/150);return clamp(z*.5,MIN_ZOOM*.88,MAX_ZOOM*.5)}`
- `L233: function getTargetEntityCount(){let factor=1/(camera.zoom*camera.zoom),raw=46*DIFF[cfg.dif].density*Math.min(2.8,factor);return clamp(Math.round(raw),40,MAX_ENTITIES)}`
- `L264: const PREVIEW=new URLSearchParams(location.search).get('preview')==='1',GAME_ID='alien_threat',SHARED_STATS='ppg_minigames_stats_v1';let statActive=false,statLast=performance.now();`
- `L268: function flushShared(){if(PREVIEW||!statActive)return;let now=performance.now(),delta=Math.min(10,Math.max(0,(now-statLast)/1000));statLast=now;if(delta<.05)return;let all=sharedRead(),s=all[GAME_ID]||{};s.totalSeconds=(s.totalSeconds||0)+delta;all[GAME_ID]=s;sharedWrite(all)}`
- `L273: let ac,seqTimer=null,musicToken=0,musicStep=0,musicKind='normal',noiseBuffer=null,windBuffer=null,crowdAudioTimer=0,windAudioTimer=0,bgmBus=null,bgmTone=null,sfxBus=null,masterBus=null,masterComp=null,audioResumePromise=null,runAudioToken=0,musicRecoveryCooldown=0,lastMusicBeat=0,crawlAudioTimer=0,growthAudioRadius=9;const MUSIC_GAIN=1.9;`
- `L276: function duckMusic(amount=.58,duration=.34){let ctx=ensureAudio();if(!ctx||!bgmBus)return;let now=ctx.currentTime,target=Math.max(.24,Math.min(1.06,amount));bgmBus.gain.cancelScheduledValues(now);bgmBus.gain.setTargetAtTime(target,now,.025);bgmBus.gain.setTargetAtTime(1.06,now+Math.max(.08,duration),.08)}`
- `L284: function crawlSfx(){if(!cfg.sound||state!=='play')return;let size=clamp(p.r/300,0,1),speed=clamp(p.speed/260,0,1),base=48-size*15;filteredNoise(.12+.08*size,'lowpass',135+speed*95,.009+.014*size);tone(base,.09+.07*size,'sine',.01+.012*size,'sfx');if(size>.45)tone(base*.66,.16,'triangle',.006+.008*size,'sfx',.025)}`
- `L314: function windGust(intensity=.5){alienPulseSfx(.3+intensity*.5)}`
- `L315: function updateEnvironmentalAudio(dt){if(!cfg.sound||state!=='play')return;crawlAudioTimer-=dt;crowdAudioTimer-=dt;if(crawlAudioTimer<=0){crawlSfx();crawlAudioTimer=clamp(.48-p.speed*.0007-p.r*.00035,.17,.48)}if(crowdAudioTimer<=0){let danger=musicTension();if(Math.random()<.18+danger*.2)alienPulseSfx(.25+danger*.55);crowdAudioTimer=rnd(2.4,4.8)}}`

### `atomic_raid.html`
**Control flow signals**
- `L1346: window.addEventListener('keydown', e => {`
- `L1721: async function initializeAudioContextAndBuffers() { if (isAudioContextStarted) return; audioContext = new (window.AudioContext || window.webkitAudioContext)(); if (audioContext.state === 'suspended') { await audioContext.resume(); } initializeAudioBuffers(); isAudioContextStarted = true; updateAudioButtonUIState(); }`
- `L1790: function drawNewPlayerEvolution(ctx, level, x, y, w, h) {`
- `L2589: function startGameTimer() {`
- `L2628: function togglePause() {`
- `L3389: submitScoreBtn.addEventListener('click', () => {`
- `L3403: function resetAllProgress() {`
- `L3514: window.addEventListener('keydown', (e) => {`
- `L3601: startButton.addEventListener('click', async () => { loadingOverlay.classList.add('hidden'); await initializeAudioContextAndBuffers(); initGame(); });`
- `L3602: newGameBtn.addEventListener('click', async () => {`
- `L3606: confirmNewGameBtn.addEventListener('click', () => { newGameConfirmModal.classList.add('hidden'); showGameUI(); initGame(); });`
- `L3607: cancelNewGameBtn.addEventListener('click', () => { newGameConfirmModal.classList.add('hidden'); if (gamePaused) togglePause(); showGameUI(); if (typeof draw === 'function') draw(); });`
**Gameplay tuning signals**
- `L1006: var isMobile = /Mobi|Android|iPhone|iPad|iPod/i.test(navigator.userAgent) || (navigator.maxTouchPoints>0);`
- `L1050: window.__i18n__ = { t, get lang(){return currentLang}, set lang(v){`
- `L1057: I18N = (window.__AR_LOCALES__ && (window.__AR_LOCALES__[lang] || window.__AR_LOCALES__.en)) || {};`
- `L1058: window.__AR_I18N_CURRENT__ = I18N;`
- `L1120: window.__i18n__.lang = next;`
- `L1182: function __T(s){ try { return (window.__i18n__ && window.__i18n__.t) ? window.__i18n__.t(s, s) : s; } catch(e){ return s; } }`
- `L1305: playerSpeed: 0,`
- `L1306: bulletSpeed: 0,`
- `L1307: bulletDamage: 0,`
- `L1329: deathsByEnemyBullet: 0,`
- `L1332: megaBombsFound: 0,`
- `L1333: megaBombsUsed: 0,`
- `L1334: extraLivesFound: 0,`
- `L1362: if (levelUpBuffer.length > 5) levelUpBuffer = levelUpBuffer.slice(-5);`
- `L1397: const PLAYER_BULLET_SPEED_BASE = 6.4 * 1.15;`
- `L1398: const ENEMY_BULLET_WIDTH = 3 * SIZE_MODIFIER, ENEMY_BULLET_HEIGHT = 6 * SIZE_MODIFIER;`
- `L1399: const INITIAL_ENEMY_BULLET_SPEED = 5 * 1.15;`
- `L1400: const ENEMY_WIDTH = 28 * SIZE_MODIFIER, ENEMY_HEIGHT = 28 * SIZE_MODIFIER;`
- `L1406: const INITIAL_PLAYER_SPEED_BASE = 4 * 1.05;`
- `L1410: const INITIAL_LIVES = 3;`
- `L1411: const MAX_LIVES = 7;`
- `L1412: const MAX_PLAYER_DAMAGE_BASE = 75;`
- `L1414: const FUEL_STATION_SPAWN_INTERVAL = 550;`
- `L1415: const AMMO_BOX_SPAWN_INTERVAL = 1000;`
- `L1417: const LEVEL_UP_TIME_SECONDS = 60 * 0.95;`
- `L1418: const INITIAL_RIVER_MIN_WIDTH_PERCENT = 0.60, INITIAL_RIVER_MAX_WIDTH_PERCENT = 0.70;`
- `L1419: const INITIAL_SCROLL_SPEED = 0.77 * 1.2075;`
- `L1420: const isTouchDevice = ('ontouchstart' in window || navigator.maxTouchPoints > 0);`

### `bow_and_arrow.html`
**Control flow signals**
- `L43: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L141: function audio(){if(!audioOn)return;if(!AC){const A=window.AudioContext||window.webkitAudioContext;if(A)AC=new A()}if(AC&&AC.state==='suspended')AC.resume()}`
- `L152: function start(mode=runMode){if(running)return;configureMode(mode);audio();reset();running=true;$('menu').className='menu hidden';document.dispatchEvent(new CustomEvent('ppg:run-start',{detail:{game:'arqueiro',mode:runMode,date:dailyDate}}));startMusic()}`
- `L176: function restartGame(){running=false;charging=false;stopMusic();start()}`
**Gameplay tuning signals**
- `L14: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L24: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L61: const PREVIEW=new URLSearchParams(location.search).get('preview')==='1';`
- `L63: const LIVES_MAX=12, COMBO_STEP=4, BEST_KEY='ppg_arqueiro_best_v3', DAILY_KEY='ppg_arqueiro_daily_v1';`
- `L64: let W=800,H=600,DPR=1,last=performance.now(),running=false,charging=false,charge=0,score=0,combo=0,lives=LIVES_MAX,phase=1,totalTime=0,phaseTime=22,spawnTimer=.55,bannerTime=0;`
- `L65: let runMode='normal',dailyDate='',gameRng=Math.random,weatherRng=Math.random,currentObjective=null,objectivesCompleted=0,objectiveBonusTotal=0,hitStreak=0,criticalStreak=0,bossDefeated=false,phaseStartLives=LIVES_MAX;`
- `L66: const aim={x:600,y:250},arrows=[],targets=[],particles=[],rainDrops=[],floaters=[];`
- `L67: let shots=0,hitShots=0,kills=0,bestCombo=0,perfectHits=0,volleySeq=0;`
- `L69: let audioOn=!PREVIEW,AC=null,NOISE_BUFFER=null,musicTimer=null,musicStep=0,currentWeather=null,tripleShotTime=0,screenShake=0,lightning=0,frameErrors=0;`
- `L70: const wind={value:0,target:0,change:0};`
- `L73: balloon:{name:'Balão',points:10,r:31,hp:1,speed:25,material:'soft'},`
- `L74: bird:{name:'Pássaro',points:25,r:21,hp:1,speed:54,material:'soft'},`
- `L75: kite:{name:'Pipa',points:40,r:29,hp:1,speed:39,material:'soft'},`
- `L76: drone:{name:'Drone',points:70,r:30,hp:3,speed:28,material:'dense'},`
- `L77: ghost:{name:'Fantasma',points:85,r:27,hp:1,speed:37,material:'soft'},`
- `L78: meteor:{name:'Meteoro',points:100,r:30,hp:2,speed:57,material:'dense'},`
- `L79: saucer:{name:'Disco',points:120,r:30,hp:2,speed:50,material:'dense'},`
- `L80: rocket:{name:'Foguete',points:145,r:24,hp:2,speed:66,material:'dense'},`
- `L81: boss:{name:'Mini-chefe',points:200,r:40,hp:4,speed:33,material:'dense'},`
- `L82: dragon:{name:'Dragão',points:350,r:64,hp:20,speed:44,material:'dense'},`
- `L83: fireball:{name:'Bola de Fogo',points:35,r:18,hp:1,speed:92,material:'soft'},`
- `L84: gift:{name:'Presente',points:0,r:33,hp:1,speed:18,material:'soft',power:true}`
- `L87: {name:'Festival dos Balões',duration:22,types:['balloon','balloon','balloon','balloon','bird'],rate:1.05,weather:[0,0,1],objective:{type:'killsType',targetType:'balloon',target:7,label:'Estoure 7 balões',bonus:160}},`
- `L88: {name:'Bando ao Entardecer',duration:23,types:['bird','bird','bird','balloon'],rate:.94,weather:[0,1,1],objective:{type:'volleyStreak',target:5,label:'Acerte 5 disparos seguidos',bonus:200}},`
- `L89: {name:'Dança dos Ventos',duration:24,types:['kite','kite','bird','kite'],rate:.92,weather:[1,1,2],objective:{type:'criticalStreak',target:3,label:'Faça 3 críticos seguidos',bonus:240}},`
- `L90: {name:'Patrulha Mecânica',duration:25,types:['drone','drone','balloon','drone'],rate:1.00,weather:[1,2,2],objective:{type:'killsType',targetType:'drone',target:2,label:'Derrube 2 drones antes que escapem',bonus:280}},`
- `L91: {name:'Névoa dos Antigos',duration:25,types:['ghost','ghost','kite','ghost'],rate:.88,weather:[2,2,3],objective:{type:'killsType',targetType:'ghost',target:5,label:'Dissipe 5 fantasmas',bonus:300}},`
- `L92: {name:'Chuva de Pedra',duration:25,types:['meteor','meteor','bird','meteor'],rate:.90,weather:[2,3,3],objective:{type:'survive',target:1,label:'Atravesse a chuva sem perder vida',bonus:360}},`

### `brain_matrix.html`
**Control flow signals**
- `L1473: if (this.ctx.state === "suspended") {`
- `L1805: function portalStartRun() {`
- `L1838: function portalPauseTime() {`
- `L1843: function portalResumeTime() {`
- `L1866: document.getElementById("btn-confirm-yes").addEventListener("click", () => {`
- `L1875: document.getElementById("btn-confirm-no").addEventListener("click", () => {`
- `L1908: btnSel.addEventListener("click", () => {`
- `L1922: btnDel.addEventListener("click", () => {`
- `L1941: function addNewProfile(name) {`
- `L2284: canvas.addEventListener("pointerdown", (e) => {`
- `L2300: canvas.addEventListener("keydown", (e) => {`
- `L2353: btn.addEventListener("click", () => switchScreen(btn.dataset.target));`
**Gameplay tuning signals**
- `L1202: help2: "2. Clear numbers first, then letters in alphabetical order (A-Z).",`
- `L1224: help2: "2. Termine os números primeiro, depois as letras em ordem (A-Z).",`
- `L1225: help3: "3. Erros descontam o dobro de pontos, desviram a última peça e embaralham a tela!",`
- `L1313: help3: "3. Gli errori tolgono il doppio, annullano l'ultima mossa e rimescolano la matrice!",`
- `L1454: this.currentIntervalMs = 0;`
- `L1465: this.compressor.threshold.setValueAtTime(-18, this.ctx.currentTime);`
- `L1679: let interval = mode === "menu" ? 340 : Math.max(130, 240 - Math.floor(this.tension * 110));`
- `L1720: const oldInterval = Math.max(130, 240 - Math.floor(this.tension * 110));`
- `L1721: this.tension = Math.min(1.0, Math.max(0.0, progress));`
- `L1722: const newInterval = Math.max(130, 240 - Math.floor(this.tension * 110));`
- `L1723: if (this.bgmMode === "game" && this.bgmEnabled && !this.isMuted && Math.abs(newInterval - oldInterval) >= 14) {`
- `L1754: const PORTAL_STATS_KEY = "ppg_minigames_stats_v1";`
- `L1756: const PREVIEW = new URLSearchParams(location.search).get("preview") === "1";`
- `L1781: // V1 stored records only by level, mixing modes. Preserve them as Normal records.`
- `L1824: st.longestStreak = Math.max(st.longestStreak || 0, streak);`
- `L1833: st.totalSeconds = (st.totalSeconds || 0) + Math.max(0, (performance.now() - portalSegmentStart) / 1000);`
- `L1847: setInterval(() => { if (portalSegmentStart) portalCommitActiveTime(); }, 30000);`
- `L1902: btnGroup.style.gap = "6px";`
- `L1956: 5. GAME ENGINE & MASTERMIND MATRIX LOGIC`
- `L1959: { level: 1, size: 2, numCount: 4, letCount: 0, mult: 1.0 },`
- `L1960: { level: 2, size: 3, numCount: 9, letCount: 0, mult: 1.1 },`
- `L1961: { level: 3, size: 4, numCount: 16, letCount: 0, mult: 1.2 },`
- `L1962: { level: 4, size: 5, numCount: 25, letCount: 0, mult: 1.3 },`
- `L1963: { level: 5, size: 6, numCount: 36, letCount: 0, mult: 1.4 },`
- `L1964: { level: 6, size: 7, numCount: 49, letCount: 0, mult: 1.5 },`
- `L1965: { level: 7, size: 8, numCount: 64, letCount: 0, mult: 1.6 },`
- `L1966: { level: 8, size: 9, numCount: 81, letCount: 0, mult: 1.7 },`
- `L1967: { level: 9, size: 10, numCount: 100, letCount: 0, mult: 1.8 },`

### `campo_minado.html`
**Control flow signals**
- `L438: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L528: if (audioCtx.state === 'suspended') await audioCtx.resume();`
- `L588: function playGameOverSound() {`
- `L890: function startEffectLoop() {`
- `L1085: function startTimer() {`
- `L1144: canvas.addEventListener('click', (event) => {`
- `L1179: newGameBtn.addEventListener('click', initGame);`
- `L1181: resetAllBtn.addEventListener('click', () => {`
- `L1185: confirmResetBtn.addEventListener('click', async () => {`
- `L1190: cancelResetBtn.addEventListener('click', () => {`
- `L1212: darkModeBtn.addEventListener('click', () => {`
- `L1217: backBtn.addEventListener('click', () => {`
**Gameplay tuning signals**
- `L409: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L419: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L539: if (endFreq) osc.frequency.exponentialRampToValueAtTime(Math.max(25, endFreq), t + duration);`
- `L540: gain.gain.setValueAtTime(Math.max(0.0001, volume), t);`
- `L551: const length = Math.max(1, Math.floor(audioCtx.sampleRate * duration));`
- `L570: const p = Math.max(0, Math.min(8, proximity));`
- `L572: synthTone(base, 0.055, 'triangle', 0.06, 0, Math.max(120, base - 45));`
- `L622: this.radius = Math.random() * 3 + 1;`
- `L632: this.alpha -= 1 / this.life;`
- `L640: ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);`
- `L678: const viewportWidth = Math.max(280, document.documentElement.clientWidth || window.innerWidth);`
- `L679: const viewportHeight = Math.max(360, window.innerHeight);`
- `L680: const canvasMaxWidth = Math.min(560, viewportWidth - 24);`
- `L681: const reservedHeight = viewportHeight < 760 ? 175 : 230;`
- `L682: const canvasMaxHeight = Math.max(240, viewportHeight - reservedHeight);`
- `L683: cellSize = Math.max(15, Math.floor(Math.min(canvasMaxWidth / GRID_SIZE, canvasMaxHeight / GRID_SIZE)));`
- `L690: while (bombsToPlace > 0) {`
- `L729: if (nr >= 0 && nr < GRID_SIZE && nc >= 0 && nc < GRID_SIZE && board[nr][nc].isBomb) {`
- `L748: if (cell.adjacentBombs === 0) {`
- `L777: createExplosionParticles(col * cellSize + cellSize / 2, row * cellSize + cellSize / 2);`
- `L908: ? (cell.isBomb ? palette.contacts[0] : palette.contacts[cell.adjacentBombs])`
- `L913: const density = cell.isBomb ? 0 : cell.adjacentBombs;`
- `L915: ctx.fillRect(x + 2, y + 2, cellSize * 0.38, Math.max(2, cellSize * 0.15));`
- `L916: ctx.fillRect(x + cellSize * 0.54, y + cellSize * 0.64, cellSize * 0.22, Math.max(2, cellSize * 0.10));`
- `L923: vignette.addColorStop(1, 'rgba(22,18,10,${Math.min(.34, density * .035)})');`
- `L970: ctx.lineWidth = Math.max(1.4, cellSize * 0.04);`
- `L986: ctx.shadowBlur = Math.max(3, cellSize * 0.10);`
- `L990: ctx.lineWidth = Math.max(1.2, cellSize * 0.03);`

### `click_speed.html`
**Control flow signals**
- `L54: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L81: clickBtn.addEventListener('pointerdown',e=>{if(!started){startGame();return}registerClick(e)});clickBtn.addEventListener('click',e=>e.preventDefault());`
**Gameplay tuning signals**
- `L25: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L35: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L71: let started=false,clickCount=0,startAt=0,endAt=0,raf=0,cooldown=false;const HK='clickSpeedHistoryV2';let history=(()=>{try{return JSON.parse(localStorage.getItem(HK))||{5:[],10:[],30:[],60:[]}}catch{return{5:[],10:[],30:[],60:[]}}})();for(const k of [5,10,30,60])if(!Array.isArray(history[k]))history[k]=[];`
- `L73: function ppgTone(f,d=.035){try{window.PPGPlatform?.tone(f,d,'square',.07)}catch{}}`
- `L76: function tick(now){if(!started)return;const dur=+durationSelect.value*1000,elapsed=Math.min(dur,now-startAt),remain=dur-elapsed,p=elapsed/dur;barFill.style.width=(100-p)*100+'%';timeReadout.textContent=(elapsed/1000).toFixed(2)+'s';timerBox.classList.toggle('danger',remain<=dur*.2);if(now>=endAt)finish();else raf=requestAnimationFrame(tick)}`
- `L78: function registerClick(e){if(!started)return;clickCount++;countEl.textContent=clickCount+' clique'+(clickCount===1?'':'s');particles(e,5+(clickCount%10===0?6:0));ppgTone(190+Math.min(600,clickCount*2),.018);milestone()}`
- `L80: function beginCooldown(){cooldown=true;shield.classList.add('show');const until=performance.now()+750;function c(n){if(n<until)requestAnimationFrame(c);else{cooldown=false;shield.classList.remove('show');clickBtn.disabled=false}}requestAnimationFrame(c)}`

### `corrida_de_cavalos.html`
**Control flow signals**
- `L180: addEventListener('pointerdown',unlockAudio,{once:true});addEventListener('keydown',unlockAudio,{once:true});`
- `L195: function resetHud(){$('#posHud').textContent='—';$('#timeHud').textContent='0,00 s';$('#scoreHud').textContent='0';$('#reactionText')&&($('#reactionText').textContent='—');$('#reactionGrade')&&($('#reactionGrade').textContent='AGUARDANDO')}`
- `L243: $('#jumpTouch').addEventListener('pointerdown',e=>{e.preventDefault();doJump();e.currentTarget.classList.add('active')});['pointerup','pointercancel','pointerleave'].forEach(ev=>$('#jumpTouch').addEventListener(ev,e=>e.currentTarget.classList.remove('active')));`
- `L244: $('#sprintTouch').addEventListener('pointerdown',e=>{e.preventDefault();registerLaunchInput();if(phase==='race'&&playerLaunched)setSprintHeld(true)});['pointerup','pointercancel','pointerleave'].forEach(ev=>$('#sprintTouch').addEventListener(ev,e=>setSprintHeld(false)));`
- `L251: function drawStartLine(x,y,h){ctx.fillStyle='rgba(255,255,255,.78)';ctx.fillRect(x,y,3,h);ctx.save();ctx.translate(x+10,y+h/2);ctx.rotate(-Math.PI/2);ctx.fillStyle='rgba(255,255,255,.8)';ctx.font='900 11px Segoe UI';ctx.textAlign='center';ctx.fillText('LARGADA',0,0);ctx.restore()}`
- `L259: function openModal(html){$('#modalBody').innerHTML=html;$('#modal').classList.add('open')}function closeModal(){$('#modal').classList.remove('open')}$('#modalClose').onclick=closeModal;$('#modal').addEventListener('click',e=>{if(e.target===$('#modal'))closeModal()});`
**Gameplay tuning signals**
- `L147: const STORAGE={prefs:'ppg_platform_prefs_v1',stats:'ppg_minigames_stats_v1',records:'ppg_records_corrida_habilidade_v2'};`
- `L151: let horses=[],player=null,selectedIndex=0,obstacles=[];`
- `L152: let phase='menu',raceStartPerf=0,raceElapsed=0,lastFrame=0,raf=0,countdownStarted=0,startGoAt=0,startSignalPerf=0;`
- `L153: let sprintEnergy=100,sprintHeld=false,sprintLocked=false,falseStartPenalty=0,playerLaunched=false,startReaction=null,startBonus=0,startBoostTimer=0,falseStartQueued=false,launchLampStage=0;`
- `L154: let jumpsPerfect=0,jumpsTotal=0,scoreLive=0;`
- `L155: let finishers=[],feedbackTimer=0,screenShake=0,gameStartRegistered=false;`
- `L156: let audioCtx=null,master=null,sfxBus=null,musicBus=null,compressor=null,bgmTimer=null,bgmStep=0;`
- `L163: function fmtTime(v){return v.toLocaleString('pt-BR',{minimumFractionDigits:2,maximumFractionDigits:2})+' s'}`
- `L183: function diffLabel(h){const avg=(h.speed+h.stam+h.control)/3;if(h.control<67)return'DIFÍCIL';if(avg>82)return'ELITE';if(h.stam>82)return'RESISTENTE';return'EQUILIBRADO'}`
- `L195: function resetHud(){$('#posHud').textContent='—';$('#timeHud').textContent='0,00 s';$('#scoreHud').textContent='0';$('#reactionText')&&($('#reactionText').textContent='—');$('#reactionGrade')&&($('#reactionGrade').textContent='AGUARDANDO')}`
- `L197: function loop(now){const dt=Math.min(.033,(now-lastFrame)/1000||.016);lastFrame=now;if(phase==='countdown')updateCountdown(now);else if(phase==='race')updateRace(dt,now);drawScene(now);if(phase==='countdown'||phase==='race')raf=requestAnimationFrame(loop)}`
- `L209: function saveRecord(score,time,position){let r=readJSON(STORAGE.records,[]);r.push({score,time,position,horse:player.name,at:Date.now()});r.sort((a,b)=>b.score-a.score||a.time-b.time);writeJSON(STORAGE.records,r.slice(0,10))}`
- `L216: if(!falseStartQueued){falseStartQueued=true;$('#startSignal').classList.add('false-start');setTimeout(()=>$('#startSignal').classList.remove('false-start'),550);setFeedback('LARGADA QUEIMADA!','hit');$('#startHeadline').textContent='QUEIMOU!';$('#startSubline').textContent='Você receberá atraso na saída.';sfx('miss');navigator.vibrate?.([35,25,35])}`
- `L221: playerLaunched=true;startReaction=Math.max(0,(performance.now()-startSignalPerf)/1000);`
- `L222: if(startReaction<=.18){startBonus=900;startBoostTimer=1.0;setFeedback('LARGADA PERFEITA!','perfect');$('#reactionGrade').textContent='PERFEITA';$('#reactionGrade').style.color='var(--gold)';sfx('perfect')}`
- `L223: else if(startReaction<=.30){startBonus=600;startBoostTimer=.65;setFeedback('ÓTIMA LARGADA','perfect');$('#reactionGrade').textContent='ÓTIMA';$('#reactionGrade').style.color='var(--green)';sfx('good')}`
- `L224: else if(startReaction<=.50){startBonus=300;startBoostTimer=.3;setFeedback('BOA LARGADA','');$('#reactionGrade').textContent='BOA';$('#reactionGrade').style.color='var(--cyan)';sfx('okay')}`
- `L225: else{startBonus=0;setFeedback('LARGADA LENTA','hit');$('#reactionGrade').textContent='LENTA';$('#reactionGrade').style.color='var(--red)';sfx('miss')}`
- `L226: $('#reactionText').textContent=Math.round(startReaction*1000)+' ms';updateStartSignal(99999);`
- `L229: function doJump(){if(phase!=='race'||!playerLaunched||player.jumping)return;player.jumping=true;player.jumpT=0;$('#jumpCard').classList.add('active');setTimeout(()=>$('#jumpCard').classList.remove('active'),150);setFeedback('SALTO!','');sfx('jump')}`
- `L230: function setFeedback(text,cls=''){const f=$('#feedback');f.textContent=text;f.className='feedback '+cls;feedbackTimer=.55}`
- `L246: function drawScene(time){ctx.save();if(screenShake){ctx.translate((Math.random()-.5)*screenShake,(Math.random()-.5)*screenShake)}ctx.clearRect(-20,-20,canvas.width+40,canvas.height+40);drawTrack();drawObstacles();horses.forEach(h=>drawHorse(h.x,laneTop+h.lane*laneH+48-h.jumpY,h,time));drawProgress();drawStartOverlay(time);ctx.restore()}`
- `L256: function pr(x,y,w,h,s){ctx.fillRect(x*s,y*s,w*s,h*s)}function leg(x1,y1,x2,y2,s){const st=Math.max(Math.abs(x2-x1),Math.abs(y2-y1));for(let i=0;i<=st;i++){const t=st?i/st:0;ctx.fillRect(Math.round(x1+(x2-x1)*t)*s,Math.round(y1+(y2-y1)*t)*s,s,s)}ctx.fillStyle='#171717';ctx.fillRect((x2-1)*s,y2*s,2*s,s)}`

### `domination_wars.html`
**Control flow signals**
- `L324: function initAudio(){if(!audioCtx)audioCtx=new (window.AudioContext||window.webkitAudioContext)();buildAudioGraph();if(audioCtx.state==='suspended')audioCtx.resume();if(prefs.sound&&musicOn&&!musicTimer)startMusic()}`
- `L372: function setPaused(v){v=!!v;if(v===paused)return;paused=v;$('#pauseLayer').classList.toggle('open',paused);$('#pauseBtn').textContent=paused?'▶ Continuar':'⏸ Pausar';if(!paused)last=performance.now()}`
- `L373: const keys=new Set();function updateInputs(){steer=(keys.has('ArrowRight')||keys.has('d')||keys.has('D')?1:0)-(keys.has('ArrowLeft')||keys.has('a')||keys.has('A')?1:0);throttle=(keys.has('ArrowUp')||keys.has('w')||keys.has('W')?1:0)-(keys.has('ArrowDown')||keys.has('s')||keys.has('S')?1:0)}function quickRestart(){initAudio();sfx('restart');resetGame()}`
- `L380: const modal=$('#modal'),modalBody=$('#modalBody');function openModal(html){modalBody.innerHTML=html;modal.classList.add('open')}function closeModal(){modal.classList.remove('open')}modal.addEventListener('click',e=>{if(e.target===modal||e.target.closest('.close'))closeModal()});`
- `L389: function startFreshFromMenu(){hideMainMenu();initAudio();quickRestart()}`
**Gameplay tuning signals**
- `L315: let territory,player,ai,running=false,paused=false,last=0,elapsed=0,rafId=0,powerups=[],powerSpawn=8,damageParticles=[],damageShake=0,damageFlash=0,steer=0,throttle=0;`
- `L316: let audioCtx=null,sfxOn=true,musicOn=true,musicTimer=null,musicStep=0,organicTex=null,organicBlobs=[];`
- `L318: const SCORE_KEY='dominationWarsScoresV1',STATS_KEY='ppg_minigames_stats_v1',PREF_KEY='ppg_platform_prefs_v2',REC_KEY='ppg_records_v2_'+CFG.id;`
- `L329: function musicNoise(duration=.055,volume=.008,when=0,hp=900,lp=2400){if(!audioCtx||!prefs.sound||!musicOn)return;noise(duration,volume,when,musicBus,hp,lp)}`
- `L332: function makeUnit(x,y,angle,owner,color){return{x,y,angle,owner,color,trailCells:[],trailSet:new Set(),trailPath:[],centerTrail:[],centerTrailIndex:new Map(),alive:true,area:0,life:100,lastDamage:-99,hitCooldown:0,shieldUntil:0,boostUntil:0,powerText:'',burnUntil:0,burnDps:0,targetAngle:angle,aiThink:0,throttle:1,exposed:false,lastCx:-1,lastCy:-1}}`
- `L337: function speedProgress(t){return Math.min(1.55,1+Math.max(0,t-18)*.0045)}function unitSpeed(r){const dif={easy:68,medium:78,hard:88}[$('#difficulty').value],boost=elapsed<r.boostUntil?1.34:1;return dif*speedProgress(elapsed)*boost*(r===player?r.throttle:1)}function turnRate(){return {easy:2.45,medium:2.65,hard:2.8}[$('#difficulty').value]}`
- `L347: function sweepPath(r,x0,y0,x1,y1){const dist=Math.hypot(x1-x0,y1-y0),steps=Math.max(1,Math.ceil(dist/(CELL*.35)));for(let i=1;i<=steps;i++){const t=i/steps,x=x0+(x1-x0)*t,y=y0+(y1-y0)*t,cx=Math.floor(x/CELL),cy=Math.floor(y/CELL);const hit=processCell(r,cx,cy);if(hit!=='ok')return {hit,x,y,cx,cy}}return null}`
- `L354: function recount(){let p=0,a=0;for(const v of territory){if(v===1)p++;else if(v===2)a++}player.area=p;ai.area=a;territoryDirty=true;updateHUD()}`
- `L371: function loop(now){const dt=Math.min(.035,(now-last)/1000||0);last=now;update(dt);draw();rafId=requestAnimationFrame(loop)}`
- `L382: function bestScoreForCurrentDifficulty(){const db=scoreDB(),d=$('#difficulty'),dk=d.options[d.selectedIndex].text,arr=db[dk]||[];return arr.length?arr[0].area.toFixed(1).replace('.',',')+'%':'--'}`

### `dropworks.html`
**Control flow signals**
- `L153: const audio=new AudioEngine();document.addEventListener('pointerdown',()=>audio.init(),{once:true});document.addEventListener('keydown',()=>audio.init(),{once:true});`
**Gameplay tuning signals**
- `L62: const rr=Array.isArray(r)?Number(r[0]||0):Number(r||0), q=Math.max(0,Math.min(rr,Math.abs(w)/2,Math.abs(h)/2));`
- `L71: let previewIndex=0, previewSwapAt=0;`
- `L95: I18N[code].preview_hint=I18N[code].preview_hint||'Guide the flow, hit the target, waste as little as possible.';`
- `L97: I18N[code].objective_zero_waste=I18N[code].objective_zero_waste||'Hit every target while keeping waste low.';`
- `L115: pt:{weighted_tip:'Dica de timing',ach_heavy_weight_title:'Mira de Produção',ach_heavy_weight_desc:'Capture 250 partículas em recipientes em movimento.',material_elastic:'🟣 Elástico: Quica com muita energia'},`
- `L116: en:{weighted_tip:'Timing tip',ach_heavy_weight_title:'Production Aim',ach_heavy_weight_desc:'Catch 250 particles in moving containers.',material_elastic:'🟣 Elastic: High-energy bouncing material'},`
- `L117: es:{weighted_tip:'Consejo de timing',ach_heavy_weight_title:'Puntería de Producción',ach_heavy_weight_desc:'Captura 250 partículas en recipientes móviles.',material_elastic:'🟣 Elástico: Rebota con mucha energía'},`
- `L118: fr:{weighted_tip:'Astuce de timing',ach_heavy_weight_title:'Visée de Production',ach_heavy_weight_desc:'Capturez 250 particules dans des récipients mobiles.',material_elastic:'🟣 Élastique : Rebondit avec beaucoup d’énergie'},`
- `L119: de:{weighted_tip:'Timing-Tipp',ach_heavy_weight_title:'Produktionsziel',ach_heavy_weight_desc:'Fange 250 Partikel in bewegten Behältern.',material_elastic:'🟣 Elastisch: Springt mit hoher Energie'},`
- `L120: it:{weighted_tip:'Consiglio di timing',ach_heavy_weight_title:'Mira di Produzione',ach_heavy_weight_desc:'Cattura 250 particelle nei contenitori in movimento.',material_elastic:'🟣 Elastico: Rimbalza con molta energia'},`
- `L129: const SUPPLY_I18N={en:{remaining_supply:'Supply',supply_exhausted:'Supply exhausted',supply_failed:'The supply ran out before every target was completed.',supply_tip:'Each stage has a limited supply. Wasted material is gone for good.'}};for(const code of Object.keys(I18N))Object.assign(I18N[code],SUPPLY_I18N[code]||SUPPLY_I18N.en);`
- `L130: const SUPPLY_VISUAL_I18N={en:{used_supply:'Used',supply_status_ok:'Supply healthy',supply_status_low:'Supply getting low',supply_status_critical:'Critical supply',supply_status_empty:'Supply depleted'}};for(const code of Object.keys(I18N))Object.assign(I18N[code],SUPPLY_VISUAL_I18N[code]||SUPPLY_VISUAL_I18N.en);`
- `L131: const PREVIEW=new URLSearchParams(location.search).get('preview')==='1'; if(PREVIEW)document.body.classList.add('preview');`
- `L133: const PREF_KEY='fluxo_prefs_2026_v2', STATS_KEY='fluxo_player_stats_2026', PORTAL_STATS='ppg_minigames_stats_v1', GAME_ID='fluxo';`
- `L137: function detectLang(){const q=new URLSearchParams(location.search).get('lang'); if(q)return normalizeLang(q); if(window.__PORTAL_LANG__)return normalizeLang(window.__PORTAL_LANG__); if(prefs.lang)return normalizeLang(prefs.lang); for(const x of navigator.languages||[]) {const n=normalizeLang(x);if(I18N[n])return n} return normalizeLang(navigator.language)}`
- `L140: window.PrimataLocale={detect:detectLang,get:()=>lang,set:l=>setLanguage(l),t,available:()=>LANGUAGES.slice(),normalize:normalizeLang,refresh:()=>applyI18n()};`
- `L146: const INITIAL={unlockedLevel:1,levelResults:{},totalStars:0,perfectCount:0,currentStreak3Star:0,bestStreak3Star:0,unlockedAchievements:[],movingCatchesCount:0,materialsUsed:['water'],bestWasteRecordPct:100};`
- `L169: const m=level.containers[0]?.motion||{centerX:50,centerY:62,radiusX:28,radiusY:18,speed:.35,direction:1};`
- `L170: this.rigs=[{id:'wheel_main',type:'wheel',centerX:m.centerX,centerY:m.centerY,radiusX:m.radiusX,radiusY:m.radiusY,speed:m.speed,direction:m.direction||1}];`
- `L172: const tracks=[...new Set(level.containers.map(c=>Math.round((c.motion?.trackY??80)*10)/10))];`
- `L173: this.rigs=tracks.map((trackY,i)=>({id:'belt_'+i,type:'conveyor',baseX:50,railHalf:58,laneY:trackY+13,speed:level.containers.find(c=>Math.abs((c.motion?.trackY??80)-trackY)<.11)?.motion?.speed||8,direction:level.containers.find(c=>Math.abs((c.motion?.trackY??80)-trackY)<.11)?.motion?.direction||1}));`
- `L178: this.particles.push({id:++this.particleIdCounter,x:v.x/100*w+(Math.random()-.5)*8,y:v.y/100*h,vx:(Math.random()-.5)*2,vy:Math.random()*2+1,radius:c.radius,material:v.material,color:c.color,bounce:c.bounce,viscosity:c.viscosity,life:0,settled:false});`
- `L183: const dt=Math.max(0,Math.min(.05,(nowMs-this.lastUpdateMs)/1000));`
- `L188: const start=Number(m.startX??-14),end=Number(m.endX??114),dir=(m.direction||1)>=0?1:-1,speed=Number(m.speed)||18;`
- `L190: const margin=Math.max(2,(Number(c.width)||18)*.55);`
- `L193: cs.currentY=(Number(m.trackY??c.y??80))+Math.sin(this.sceneTime*3+(Number(m.phase)||0)*6.283)*(Number(m.bobAmp)||.6);`
- `L195: cs.angle+=(Number(m.speed)||.65)*((m.direction||1)>=0?1:-1)*dt;`
- `L196: cs.currentX=(Number(m.centerX)||50)+Math.cos(cs.angle)*(Number(m.radiusX)||28);`

### `foguetinho.html`
**Control flow signals**
- `L206: function startEngine(){`
- `L211: function startMusic(){`
- `L235: addEventListener('pointerdown',wakeAudio,{once:true});addEventListener('keydown',wakeAudio,{once:true});`
- `L268: function resetRocket(){Object.assign(rocket,{x:W/2,y:H-182,vx:0,tilt:0})}`
- `L407: canvas.addEventListener('pointerdown',e=>{pointer(e);canvas.setPointerCapture?.(e.pointerId)});canvas.addEventListener('pointermove',e=>{if(e.buttons||e.pointerType==='touch')pointer(e)});`
- `L411: const modal=$('#modal'),mb=$('#modalBody');function openModal(html){mb.innerHTML=html;modal.classList.add('open')}function closeModal(){modal.classList.remove('open')}modal.addEventListener('click',e=>{if(e.target===modal||e.target.closest('.ppg-close'))closeModal()});addEventListener('keydown',e=>{if(e.key==='Escape')closeModal()});`
- `L421: const lv=profile.upgrades[k],max=5,cost=upCost(k),isMax=lv>=max,can=!isMax&&balance>=cost,state=isMax?'maxed':can?'affordable':'unaffordable';`
**Gameplay tuning signals**
- `L118: const W=480,H=720, PROFILE_KEY='ppg_crystal_xplorer_profile_v1', RECORD_KEY='ppg_crystal_xplorer_records_v1', PREF_KEY='ppg_platform_prefs_v2', STATS_KEY='ppg_minigames_stats_v1';`
- `L124: if((profile.version||1)<2){profile.crystals.blue=Math.max(profile.crystals.blue||0,Math.floor(profile.reserve||0));profile.version=2}`
- `L126: function crystalBalance(){return Math.max(0,Math.round(profile.crystals.blue*1+profile.crystals.violet*3+profile.crystals.core*8))}`
- `L129: value=Math.max(0,Math.round(value));if(crystalBalance()<value)return false;`
- `L140: function maxHull(){return 100+profile.upgrades.armor*18}`
- `L141: function missionCost(){return 12+Math.max(0,profile.upgrades.thrusters-2)}`
- `L142: function ensureEconomy(){if(profile.credits<missionCost()&&profile.reserve<5){profile.credits=Math.max(profile.credits,missionCost());setStatus('Contrato emergencial da estação: combustível liberado para evitar bloqueio de progresso.');save()}}`
- `L143: if(!Number.isFinite(profile.hull)||profile.hull<=0)profile.hull=maxHull();profile.hull=clamp(profile.hull,1,maxHull());ensureEconomy();`
- `L151: function setStatus(s,lock=0){ui.status.textContent=s;statusLock=Math.max(statusLock,lock)}`
- `L156: function visualRisk(){const damage=(1-profile.hull/maxHull())*26;const v=(1-Math.exp(-hazard/42))*76+cargoRad*.52+damage;return clamp(v,2,100)}`
- `L158: ui.credits.textContent=Math.floor(profile.credits);ui.reserve.textContent=Math.floor(profile.reserve);ui.cargo.textContent=cargo;ui.time.textContent=missionTime.toFixed(1);`
- `L159: const mh=maxHull(),hp=clamp(profile.hull/mh*100,0,100);ui.hullText.textContent=Math.ceil(profile.hull)+'/'+mh;ui.hullBar.style.width=hp+'%';`
- `L162: ui.boostBtn.textContent=profile.loadedBoost?(usedBoost?'BOOST USADO':boostName(profile.loadedBoost)):'SEM BOOST';ui.boostBtn.disabled=!profile.loadedBoost||usedBoost;ui.weaponLevel.textContent=profile.upgrades.weapon;ui.fireBtn.classList.toggle('ready',mode==='mission'&&fireCooldown<=0);ui.fireBtn.disabled=mode!=='mission';`
- `L167: let ac=null,master=null,sfxBus=null,musicBus=null,compressor=null,musicTimer=null,beat=0,hangarBeat=0,engineOscA=null,engineOscB=null,engineGain=null,audioTickT=0;`
- `L171: compressor.threshold.value=-18;compressor.knee.value=18;compressor.ratio.value=5;compressor.attack.value=.003;compressor.release.value=.18;`
- `L177: o.type=type;o.frequency.setValueAtTime(Math.max(30,f),t);o.frequency.exponentialRampToValueAtTime(Math.max(30,f+slide),t+d);`
- `L178: g.gain.setValueAtTime(Math.max(.0001,v),t);g.gain.exponentialRampToValueAtTime(.0001,t+d);o.connect(g).connect(dest);o.start(t);o.stop(t+d+.03)`
- `L190: else if(k==='enemyBoom'){noise(.16,.13);tone(175,.2,'sawtooth',.13,-80)}`
- `L191: else if(k==='enemyShot'){tone(205,.065,'square',.075,105)}`
- `L192: else if(k==='enemyWarn'){tone(760,.05,'square',.052,-90)}`
- `L201: else if(k==='error'){tone(125,.18,'square',.12,-45);noise(.05,.045)}`
- `L202: else if(k==='boost'){tone(320,.11,'square',.11,250);tone(650,.18,'sine',.10,350,.075)}`
- `L210: function stageTempo(){const s=riskStage()[1];return [370,330,285,235,195][s]}`
- `L233: function setSound(on){prefs.sound=!!on;write(PREF_KEY,prefs);$('#ppg-sound').textContent=prefs.sound?'🔊 Som ON':'🔇 Som OFF';ui.soundBtn.textContent=prefs.sound?'🔊':'🔇';if(master)master.gain.setTargetAtTime(prefs.sound?.62:0,ac.currentTime,.025);if(!prefs.sound)stopMusic();else{initAudio();ac.resume?.().catch(()=>{});startMusic()}}`
- `L241: function instabilitySpawnFactor(){const st=riskStage()[1],pressure=1+st*.13;return pressure*(dampenerT>0?.62:1)}`
- `L245: anomalies.push({x:55+Math.random()*(W-110),y:-r-20,r,vy:64+st*12+Math.random()*20,phase:Math.random()*6.28,spin:(Math.random()<.5?-1:1)*(1.1+Math.random()*1.4),force:115+st*34,life:14});`
- `L251: radZones.push({x:55+Math.random()*(W-110),y:-r-30,r,vy:70+st*10+Math.random()*18,phase:Math.random()*6.28,tick:.1+Math.random()*.35,life:16});`
- `L256: emStormT=3.8+st*.75+Math.random()*1.6;emStormCooldown=(st===2?19:st===3?13:8)*(dampenerT>0?1.45:1);`

### `guerra_das_faccoes.html`
**Control flow signals**
- `L9: const KEY='ppg_minigames_stats_v1',ID='guerra_das_faccoes';let state='TITLE',last=Date.now(),visible=!document.hidden;`
- `L12: function tick(){const now=Date.now(),seconds=Math.min(30,(now-last)/1000);last=now;if(state==='PLAYING'&&visible&&seconds>0)save(s=>{s.totalSeconds=(s.totalSeconds||0)+seconds;s.lastPlayed=now})}`
- `L14: window.__QUICKPLAY__={onScreen(next){tick();if(next==='PLAYING'&&state!=='PLAYING'&&state!=='PAUSED')start();state=next}};`
- `L2035: constructor(props){super(props);this._hooks=[];this._cursor=0;this._pending=[];this._alive=false;this._needsRerender=false;this.state={tick:0};}`
- `L3771: if (this.ctx.state === 'suspended') {`
- `L8404: document.body.dataset.state = 'title';`
- `L8408: document.body.dataset.state = 'playing';`
- `L8412: document.body.dataset.state = 'paused';`
- `L8416: document.body.dataset.state = 'gameover';`
- `L8809: sim.cat.state = 'alert';`
- `L8827: sim.cat.state = 'sheltered';`
- `L8861: sim.cat.state = 'happy';`
**Gameplay tuning signals**
- `L6: const preview=new URLSearchParams(location.search).get('preview')==='1';window.__QUICKPLAY_PREVIEW__=preview;`
- `L9: const KEY='ppg_minigames_stats_v1',ID='guerra_das_faccoes';let state='TITLE',last=Date.now(),visible=!document.hidden;`
- `L12: function tick(){const now=Date.now(),seconds=Math.min(30,(now-last)/1000);last=now;if(state==='PLAYING'&&visible&&seconds>0)save(s=>{s.totalSeconds=(s.totalSeconds||0)+seconds;s.lastPlayed=now})}`
- `L15: if(!preview){setInterval(tick,5000);addEventListener('pagehide',tick);document.addEventListener('visibilitychange',()=>{tick();visible=!document.hidden})}`
- `L2037: _flush(){let tasks=this._pending.splice(0);for(const h of tasks){if(!h.pending)continue;h.pending=false; if(typeof h.cleanup==='function'){try{h.cleanup()}catch(e){console.error('Effect cleanup',e)}};try{const cleanup=h.effect();h.cleanup=typeof cleanup==='function'?cleanup:undefined;}catch(e){console.error('Effect',e)}}}`
- `L2068: exports.TOWER_MIN_SPACING = 52;`
- `L2070: exports.CAT_FURY_MIN_FRIENDSHIP = 90;`
- `L2072: exports.CAT_FURY_COOLDOWN = 28.0;`
- `L2073: exports.CAT_FURY_RADIUS = 450;`
- `L2074: exports.CAT_FURY_RANGE_MULT = 1.25;`
- `L2103: baseDamage: 18,`
- `L2104: baseRange: 165,`
- `L2106: turnSpeed: 7.5,`
- `L2108: maxHp: 120,`
- `L2119: baseDamage: 72,`
- `L2120: baseRange: 195,`
- `L2122: turnSpeed: 3.5,`
- `L2124: maxHp: 160,`
- `L2125: splashRadius: 58,`
- `L2132: role: 'Arco Elétrico · 3 Alvos',`
- `L2133: description: 'Gerador de alta tensão que dispara raios encadeados atingindo até 3 inimigos próximos e ignorando blindagem física.',`
- `L2136: baseDamage: 42,`
- `L2137: baseRange: 155,`
- `L2139: turnSpeed: 10.0,`
- `L2141: maxHp: 130,`
- `L2150: description: 'Bico pressurizado de óleo bruto. Atinge múltiplos alvos à frente e aplica queimadura contínua por 3 segundos.',`
- `L2153: baseDamage: 14,`
- `L2154: baseRange: 118,`

### `hover_heroes_25d.html`
**Control flow signals**
- `L689: function clinicalLabel(r){if(!r)return '—';if(r.incidentType==='cat')return r.stability>=72?'ASSUSTADO, MAS SEGURO':'ESTRESSADO';if(r.state==='carrying'&&(r.stability<56||cable.risk>.62))return 'INSTÁVEL NO TRANSPORTE';if(r.stability>=76)return 'ESTÁVEL';if(r.stability>=54)return 'GRAVE';return 'CRÍTICO'}`
- `L837: function resetContextualTutorial(){tutorialSeen={};Store.set(TUTORIAL_KEY,tutorialSeen);message('Dicas contextuais reativadas.')}`
- `L960: begin(){this.active=true;this.frames=0;this.tipPending=true;state='boot';renderOperationalBriefing();const tip=$('#firstRunTip');if(tip)tip.classList.add('hidden')},`
- `L961: afterRender(){if(!this.active||state!=='boot')return;this.frames++;if(this.frames<2)return;this.active=false;if(this.tipPending){renderOperationalBriefing();const tip=$('#firstRunTip');if(tip)tip.classList.remove('hidden')}else{state='play';QuickControls.show()}},`
- `L962: accept(){Store.set(FIRST_RUN_BOOT_KEY,true);const tip=$('#firstRunTip');if(tip)tip.classList.add('hidden');this.active=false;state='play';QuickControls.show()},`
- `L998: pad.addEventListener('pointerdown',e=>{pad.setPointerCapture(e.pointerId);move(e)});pad.addEventListener('pointermove',e=>{if(e.buttons)move(e)});pad.addEventListener('pointerup',end);pad.addEventListener('pointercancel',end);`
- `L1003: cv.addEventListener('mousemove',e=>{if(state!=='play'||isMobileWorldBudget()||desktopControlMode()!=='MOUSE')return;let r=cv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*W,y=(e.clientY-r.top)/r.height*H;pointer.x=clamp((x-W/2)/180,-1,1);pointer.y=clamp((y-H/2)/150,-1,1);pointer.active=Math.hypot(pointer.x,pointer.y)>.10});`
- `L1004: cv.addEventListener('mouseleave',()=>pointer.active=false);`
- `L1005: cv.addEventListener('mousedown',e=>{if(e.button===0)pointer.drop=true});`
- `L1006: addEventListener('mouseup',()=>pointer.drop=false);`
- `L1017: addEventListener('keydown',e=>{if(state!=='play'||!e.ctrlKey)return;const plus=e.code==='NumpadAdd'||e.code==='Equal'||e.key==='+';const minus=e.code==='NumpadSubtract'||e.code==='Minus'||e.key==='-';if(!plus&&!minus)return;e.preventDefault();adjustGameplayZoom(plus?1:-1)},{capture:true});`
- `L1019: addEventListener('keydown',e=>{if(state!=='play'||e.repeat)return;const code=cfg.bindings?.land||DEFAULT_BINDINGS.land;if(e.code===code){e.preventDefault();Aeromedical.toggleLanding()}},{capture:true});`
**Gameplay tuning signals**
- `L557: 4. Pipelines coordinate extension points whose order matters (rescue, HUD, minimap, i18n and`
- `L559: 5. cleanupTransientRuntimeState() is the lifecycle boundary for timers/input residue when a`
- `L589: Stage 1 removes only duplicates proven equivalent and leaves active wrapper chains intact.`
- `L622: const CAMERA_ZOOM=Object.freeze({min:.60,default:.90,max:1.25,step:.05});`
- `L623: const GAMEPLAY_VIEW_ZOOM=.90; // +50% closer than the previous locked 60% view; streaming envelope remains unchanged.`
- `L629: const DIFF=Object.freeze({easy:{spread:.78,damage:.70,ground:1.20},normal:{spread:1.10,damage:1.03,ground:1.04},hard:{spread:1.48,damage:1.31,ground:.84}});`
- `L632: emptyThrust:278,fullThrust:214,emptyMaxSpeed:148,fullMaxSpeed:121,`
- `L633: emptyCoastBrake:3.32,fullCoastBrake:2.34,emptyActiveDrag:1.12,fullActiveDrag:.90,`
- `L634: precisionMaxSpeed:58,precisionThrust:.62,precisionBrakeBoost:2.72,`
- `L635: carryMaxSpeed:86,carryThrust:.74,carryControlResponse:2.82,`
- `L641: rotor:{label:'ROTOR',effect:'velocidade máxima reduzida',repair:5.8},`
- `L649: explosion:{engine:.62,rotor:.78,cable:.48,hydraulic:.66,tank:1.0,radio:.72},`
- `L654: attack:{label:'Caminhão de combate',short:'COMBATE',icon:'🚒',color:'#e84f3f',speed:35,waterCap:130,hose:110,heatLimit:.78,vehicle:true,attack:true,protect:true},`
- `L655: tanker:{label:'Caminhão-pipa',short:'PIPA',icon:'🚛',color:'#3fa8d8',speed:29,waterCap:280,hose:72,heatLimit:.64,vehicle:true,attack:true,protect:true,supply:true},`
- `L656: ambulance:{label:'Ambulância',short:'AMB',icon:'✚',color:'#f4f4f4',speed:39,waterCap:0,hose:0,heatLimit:.48,vehicle:true,medical:true,victims:true},`
- `L657: rescue:{label:'Equipe de salvamento',short:'SALV',icon:'⛑',color:'#f0c43f',speed:25,waterCap:0,hose:0,heatLimit:.60,vehicle:false,victims:true},`
- `L658: evacuation:{label:'Equipe de evacuação',short:'EVAC',icon:'⇢',color:'#d08be8',speed:24,waterCap:0,hose:0,heatLimit:.52,vehicle:false,victims:true,evac:true},`
- `L659: utility:{label:'Manutenção elétrica',short:'ELÉTRICA',icon:'⚡',color:'#f3de65',speed:30,waterCap:0,hose:0,heatLimit:.46,vehicle:true,protect:true,utility:true}`
- `L672: firefighter:{label:'BOMBEIRO FERIDO',short:'BOMBEIRO',decay:.68,stability:62,patients:1},`
- `L684: truck_accident:{label:'ACIDENTE COM CAMINHÃO',short:'CAMINHÃO',decay:.72,stability:55,patients:1},`
- `L688: function operationDef(){if(typeof runMode!=='undefined'&&runMode==='infinite')return INFINITE_OPERATION;return OPERATIONS[Math.max(0,Math.min(OPERATIONS.length-1,level-1))]||OPERATIONS[0]}`
- `L769: function getCameraScreenBounds(zoom=cameraZoom(),pad=0){const z=cameraZoom(zoom),p=Math.max(0,Number(pad)||0),halfWidth=W/(2*z)+p,halfHeight=H/(2*z)+p;return {left:W/2-halfWidth,right:W/2+halfWidth,top:H/2-halfHeight,bottom:H/2+halfHeight,halfWidth,halfHeight,zoom:z,pad:p}}`
- `L788: meta.version=1;meta.activeSlot=Math.max(1,Math.min(5,Number(meta.activeSlot)||1));meta.slots=(meta.slots||[]).filter(s=>s&&s.slotIndex>=1&&s.slotIndex<=5);`
- `L794: physicalKey(key,slot=HH2D_PROFILE_BOOT.activeSlot){const k=String(key),base=k.endsWith('.bak')?k.slice(0,-4):k;if(k===HH2D_PROFILE_META_KEY||HH2D_GLOBAL_STORAGE_KEYS.has(k)||k.startsWith('hh2d:p'))return k;if(HH2D_PROFILE_STORAGE_KEYS.has(base))return 'hh2d:p${Math.max(1,Math.min(5,Number(slot)||1))}:${k}';return k},`
- `L819: if(!Store.get(READABILITY_MIGRATION_KEY,false)){cfg.hudScale=Math.max(Number(cfg.hudScale)||1,1.18);cfg.dispatchPanelScale=Math.max(Number(cfg.dispatchPanelScale)||1,1.08);Store.set('fightingFireCfg',cfg);Store.set(READABILITY_MIGRATION_KEY,true)}`
- `L822: let tutorialSeen=safeObject(Store.get(TUTORIAL_KEY,{}),{}),tutorialCooldown=0;`
- `L836: function tutorialOnce(key){if(tutorialSeen[key]||tutorialCooldown>0)return false;tutorialSeen[key]=true;Store.set(TUTORIAL_KEY,tutorialSeen);tutorialCooldown=4;message('💡 '+tutorialText(key));return true}`
- `L845: function addParticle(type,x,y,vx,vy,life,size,color){const mobile=isMobileWorldBudget(),cap=cfg.reducedParticles?(mobile?160:220):(mobile?360:550);if(cfg.reducedParticles&&Math.random()<.58)return;if(particles.length<cap)particles.push({type,x,y,vx,vy,life,max:life,size,color})}`

### `hover_heroes_2d.html`
**Control flow signals**
- `L673: function clinicalLabel(r){if(!r)return '—';if(r.incidentType==='cat')return r.stability>=72?'ASSUSTADO, MAS SEGURO':'ESTRESSADO';if(r.state==='carrying'&&(r.stability<56||cable.risk>.62))return 'INSTÁVEL NO TRANSPORTE';if(r.stability>=76)return 'ESTÁVEL';if(r.stability>=54)return 'GRAVE';return 'CRÍTICO'}`
- `L821: function resetContextualTutorial(){tutorialSeen={};Store.set(TUTORIAL_KEY,tutorialSeen);message('Dicas contextuais reativadas.')}`
- `L944: begin(){this.active=true;this.frames=0;this.tipPending=true;state='boot';renderOperationalBriefing();const tip=$('#firstRunTip');if(tip)tip.classList.add('hidden')},`
- `L945: afterRender(){if(!this.active||state!=='boot')return;this.frames++;if(this.frames<2)return;this.active=false;if(this.tipPending){renderOperationalBriefing();const tip=$('#firstRunTip');if(tip)tip.classList.remove('hidden')}else{state='play';QuickControls.show()}},`
- `L946: accept(){Store.set(FIRST_RUN_BOOT_KEY,true);const tip=$('#firstRunTip');if(tip)tip.classList.add('hidden');this.active=false;state='play';QuickControls.show()},`
- `L982: pad.addEventListener('pointerdown',e=>{pad.setPointerCapture(e.pointerId);move(e)});pad.addEventListener('pointermove',e=>{if(e.buttons)move(e)});pad.addEventListener('pointerup',end);pad.addEventListener('pointercancel',end);`
- `L987: cv.addEventListener('mousemove',e=>{if(state!=='play'||isMobileWorldBudget()||desktopControlMode()!=='MOUSE')return;let r=cv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*W,y=(e.clientY-r.top)/r.height*H;pointer.x=clamp((x-W/2)/180,-1,1);pointer.y=clamp((y-H/2)/150,-1,1);pointer.active=Math.hypot(pointer.x,pointer.y)>.10});`
- `L988: cv.addEventListener('mouseleave',()=>pointer.active=false);`
- `L989: cv.addEventListener('mousedown',e=>{if(e.button===0)pointer.drop=true});`
- `L990: addEventListener('mouseup',()=>pointer.drop=false);`
- `L1001: addEventListener('keydown',e=>{if(state!=='play'||!e.ctrlKey)return;const plus=e.code==='NumpadAdd'||e.code==='Equal'||e.key==='+';const minus=e.code==='NumpadSubtract'||e.code==='Minus'||e.key==='-';if(!plus&&!minus)return;e.preventDefault();adjustGameplayZoom(plus?1:-1)},{capture:true});`
- `L1003: addEventListener('keydown',e=>{if(state!=='play'||e.repeat)return;const code=cfg.bindings?.land||DEFAULT_BINDINGS.land;if(e.code===code){e.preventDefault();Aeromedical.toggleLanding()}},{capture:true});`
**Gameplay tuning signals**
- `L542: 4. Pipelines coordinate extension points whose order matters (rescue, HUD, minimap, i18n and`
- `L544: 5. cleanupTransientRuntimeState() is the lifecycle boundary for timers/input residue when a`
- `L574: Stage 1 removes only duplicates proven equivalent and leaves active wrapper chains intact.`
- `L607: const CAMERA_ZOOM=Object.freeze({min:.60,default:1.00,max:1.25,step:.05});`
- `L613: const DIFF=Object.freeze({easy:{spread:.78,damage:.70,ground:1.20},normal:{spread:1.10,damage:1.03,ground:1.04},hard:{spread:1.48,damage:1.31,ground:.84}});`
- `L616: emptyThrust:288,fullThrust:218,emptyMaxSpeed:150,fullMaxSpeed:122,`
- `L617: emptyCoastBrake:3.55,fullCoastBrake:2.30,emptyActiveDrag:1.18,fullActiveDrag:.88,`
- `L618: precisionMaxSpeed:61,precisionThrust:.60,precisionBrakeBoost:2.55,`
- `L619: carryMaxSpeed:88,carryThrust:.72,carryControlResponse:2.45,`
- `L625: rotor:{label:'ROTOR',effect:'velocidade máxima reduzida',repair:5.8},`
- `L633: explosion:{engine:.62,rotor:.78,cable:.48,hydraulic:.66,tank:1.0,radio:.72},`
- `L638: attack:{label:'Caminhão de combate',short:'COMBATE',icon:'🚒',color:'#e84f3f',speed:35,waterCap:130,hose:110,heatLimit:.78,vehicle:true,attack:true,protect:true},`
- `L639: tanker:{label:'Caminhão-pipa',short:'PIPA',icon:'🚛',color:'#3fa8d8',speed:29,waterCap:280,hose:72,heatLimit:.64,vehicle:true,attack:true,protect:true,supply:true},`
- `L640: ambulance:{label:'Ambulância',short:'AMB',icon:'✚',color:'#f4f4f4',speed:39,waterCap:0,hose:0,heatLimit:.48,vehicle:true,medical:true,victims:true},`
- `L641: rescue:{label:'Equipe de salvamento',short:'SALV',icon:'⛑',color:'#f0c43f',speed:25,waterCap:0,hose:0,heatLimit:.60,vehicle:false,victims:true},`
- `L642: evacuation:{label:'Equipe de evacuação',short:'EVAC',icon:'⇢',color:'#d08be8',speed:24,waterCap:0,hose:0,heatLimit:.52,vehicle:false,victims:true,evac:true},`
- `L643: utility:{label:'Manutenção elétrica',short:'ELÉTRICA',icon:'⚡',color:'#f3de65',speed:30,waterCap:0,hose:0,heatLimit:.46,vehicle:true,protect:true,utility:true}`
- `L656: firefighter:{label:'BOMBEIRO FERIDO',short:'BOMBEIRO',decay:.68,stability:62,patients:1},`
- `L668: truck_accident:{label:'ACIDENTE COM CAMINHÃO',short:'CAMINHÃO',decay:.72,stability:55,patients:1},`
- `L672: function operationDef(){if(typeof runMode!=='undefined'&&runMode==='infinite')return INFINITE_OPERATION;return OPERATIONS[Math.max(0,Math.min(OPERATIONS.length-1,level-1))]||OPERATIONS[0]}`
- `L753: function getCameraScreenBounds(zoom=cameraZoom(),pad=0){const z=cameraZoom(zoom),p=Math.max(0,Number(pad)||0),halfWidth=W/(2*z)+p,halfHeight=H/(2*z)+p;return {left:W/2-halfWidth,right:W/2+halfWidth,top:H/2-halfHeight,bottom:H/2+halfHeight,halfWidth,halfHeight,zoom:z,pad:p}}`
- `L772: meta.version=1;meta.activeSlot=Math.max(1,Math.min(5,Number(meta.activeSlot)||1));meta.slots=(meta.slots||[]).filter(s=>s&&s.slotIndex>=1&&s.slotIndex<=5);`
- `L778: physicalKey(key,slot=HH2D_PROFILE_BOOT.activeSlot){const k=String(key),base=k.endsWith('.bak')?k.slice(0,-4):k;if(k===HH2D_PROFILE_META_KEY||HH2D_GLOBAL_STORAGE_KEYS.has(k)||k.startsWith('hh2d:p'))return k;if(HH2D_PROFILE_STORAGE_KEYS.has(base))return 'hh2d:p${Math.max(1,Math.min(5,Number(slot)||1))}:${k}';return k},`
- `L803: if(!Store.get(READABILITY_MIGRATION_KEY,false)){cfg.hudScale=Math.max(Number(cfg.hudScale)||1,1.18);cfg.dispatchPanelScale=Math.max(Number(cfg.dispatchPanelScale)||1,1.08);Store.set('fightingFireCfg',cfg);Store.set(READABILITY_MIGRATION_KEY,true)}`
- `L806: let tutorialSeen=safeObject(Store.get(TUTORIAL_KEY,{}),{}),tutorialCooldown=0;`
- `L820: function tutorialOnce(key){if(tutorialSeen[key]||tutorialCooldown>0)return false;tutorialSeen[key]=true;Store.set(TUTORIAL_KEY,tutorialSeen);tutorialCooldown=4;message('💡 '+tutorialText(key));return true}`
- `L829: function addParticle(type,x,y,vx,vy,life,size,color){const mobile=isMobileWorldBudget(),cap=cfg.reducedParticles?(mobile?160:220):(mobile?360:550);if(cfg.reducedParticles&&Math.random()<.58)return;if(particles.length<cap)particles.push({type,x,y,vx,vy,life,max:life,size,color})}`
- `L830: let screenShake=0;function addScreenShake(amount){screenShake=Math.max(screenShake,Math.max(0,amount)*clamp(Number(cfg.shakeIntensity??.55),0,1))}function updateScreenShake(dt){screenShake*=Math.exp(-8.5*dt);if(screenShake<.04)screenShake=0}`

### `hover_heroes_3d.html`
**Control flow signals**
- `L522: function clinicalLabel(r){if(!r)return '—';if(r.incidentType==='cat')return r.stability>=72?'ASSUSTADO, MAS SEGURO':'ESTRESSADO';if(r.state==='carrying'&&(r.stability<56||cable.risk>.62))return 'INSTÁVEL NO TRANSPORTE';if(r.stability>=76)return 'ESTÁVEL';if(r.stability>=54)return 'GRAVE';return 'CRÍTICO'}`
- `L718: function resetContextualTutorial(){tutorialSeen={};Store.set(TUTORIAL_KEY,tutorialSeen);message('Dicas contextuais reativadas.')}`
- `L743: function resetRescueMagneticAssist(){`
- `L778: if(rescueMagneticAssist.active){rescueMagneticAssist.phase=rescue.state==='loading'?'lock':'capture';rescueMagneticAssist.lastDistance=target.distance}`
- `L784: const loading=rescue.state==='loading',servo=computeRescueMagneticServo({dx:target.dx,dy:target.dy,vx:heli.vx,vy:heli.vy,loading,dt});`
- `L942: if(rescue&&rescue.state==='loading')return 'RESCUE_HOIST';`
- `L943: if(rescue&&rescue.state==='waiting'&&Math.hypot(heli.x-(Number(rescue.x)||0),heli.y-(Number(rescue.y)||0))<96)return 'RESCUE_APPROACH';`
- `L944: if(rescue&&rescue.state==='delivering'){`
- `L993: const manual=getManualControlVector(),magnetic=updateRescueMagneticAssistIntent(),assist=magnetic?rescueMagneticAssistStrength(rescueMagneticAssist.lastDistance):0,loading=magnetic&&rescue?.state==='loading',manualScale=magnetic?(loading?1-assist:1-assist*.82):1,control={x:manual.x*manualScale,y:manual.y*manualScale};`
- `L1002: pad.addEventListener('pointerdown',e=>{pad.setPointerCapture(e.pointerId);move(e)});pad.addEventListener('pointermove',e=>{if(e.buttons)move(e)});pad.addEventListener('pointerup',end);pad.addEventListener('pointercancel',end);`
- `L1013: addEventListener('keydown',e=>{`
- `L1018: if(state==='play'&&zoomKey){e.preventDefault();pendingEquipmentModifier=null;const zoomIn=e.code==='Equal'||e.code==='NumpadAdd'||e.key==='+';adjustGameplayZoom(zoomIn?1:-1,'keyboard');return}`
**Gameplay tuning signals**
- `L391: 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js',`
- `L392: 'https://unpkg.com/three@0.128.0/build/three.min.js',`
- `L393: 'https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js'`
- `L396: if(window.THREE){S.ready=true;resolve(window.THREE);return}if(i>=sources.length){reject(new Error('Não foi possível carregar Three.js r128 por nenhuma das fontes configuradas.'));return}`
- `L398: const finish=(ok,err)=>{if(settled)return;settled=true;clearTimeout(timer);script.onload=script.onerror=null;if(ok&&window.THREE){S.ready=true;S.source=url;resolve(window.THREE)}else{trySource(i+1).then(resolve,reject)}};`
- `L400: const timer=setTimeout(()=>finish(false,new Error('Timeout ao carregar '+url)),4500);document.head.appendChild(script)`
- `L402: S.promise=trySource(0).catch(err=>{S.error=String(err?.message||err);throw err});return S.promise`
- `L448: const CAMERA_ZOOM=Object.freeze({min:.50,default:1.20,max:1.25,step:.05});`
- `L449: const CAMERA_VIEW=Object.freeze({elevationDeg:4,azimuthDeg:-8,distance:860,targetHeight:4,minElevationDeg:3,maxElevationDeg:34});`
- `L450: const CAMERA_ANGLE_ADJUST=Object.freeze({pitchMinDeg:17,pitchMaxDeg:34,yawMinDeg:-22,yawMaxDeg:6,dragPixelsForFullRange:280,smoothingHz:9.5,doubleRightClickMs:340,dragThresholdPx:5});`
- `L461: const DIFF=Object.freeze({easy:{spread:.82,damage:.78,ground:1.16},normal:{spread:1.00,damage:1.00,ground:1.00},hard:{spread:1.30,damage:1.20,ground:.88}});`
- `L463: const FIRE_VFX_ART=Object.freeze({highPlanes:6,mediumPlanes:4,lowPlanes:2,residueSeconds:2.35,heatDistance:560,lightDistance:920,desktopLights:4,mobileLights:2,desktopParticles:980,mobileParticles:420,smokeBase:4,emberBase:2,steamBase:4,windFlameTilt:.22,windSmokeDrift:34});`
- `L465: emptyThrust:288,fullThrust:218,emptyMaxSpeed:150,fullMaxSpeed:122,`
- `L466: emptyCoastBrake:3.55,fullCoastBrake:2.30,emptyActiveDrag:1.18,fullActiveDrag:.88,`
- `L467: precisionMaxSpeed:61,precisionThrust:.60,precisionBrakeBoost:2.55,`
- `L468: carryMaxSpeed:88,carryThrust:.72,carryControlResponse:2.45,`
- `L474: rotor:{label:'ROTOR',effect:'velocidade máxima reduzida',repair:5.8},`
- `L482: explosion:{engine:.62,rotor:.78,cable:.48,hydraulic:.66,tank:1.0,radio:.72},`
- `L487: attack:{label:'Caminhão de combate',short:'COMBATE',icon:'🚒',color:'#e84f3f',speed:35,waterCap:130,hose:110,heatLimit:.78,vehicle:true,attack:true,protect:true},`
- `L488: tanker:{label:'Caminhão-pipa',short:'PIPA',icon:'🚛',color:'#3fa8d8',speed:29,waterCap:280,hose:72,heatLimit:.64,vehicle:true,attack:true,protect:true,supply:true},`
- `L489: ambulance:{label:'Ambulância',short:'AMB',icon:'✚',color:'#f4f4f4',speed:39,waterCap:0,hose:0,heatLimit:.48,vehicle:true,medical:true,victims:true},`
- `L490: rescue:{label:'Equipe de salvamento',short:'SALV',icon:'⛑',color:'#f0c43f',speed:25,waterCap:0,hose:0,heatLimit:.60,vehicle:false,victims:true},`
- `L491: evacuation:{label:'Equipe de evacuação',short:'EVAC',icon:'⇢',color:'#d08be8',speed:24,waterCap:0,hose:0,heatLimit:.52,vehicle:false,victims:true,evac:true},`
- `L492: utility:{label:'Manutenção elétrica',short:'ELÉTRICA',icon:'⚡',color:'#f3de65',speed:30,waterCap:0,hose:0,heatLimit:.46,vehicle:true,protect:true,utility:true}`
- `L505: firefighter:{label:'BOMBEIRO FERIDO',short:'BOMBEIRO',decay:.68,stability:62,patients:1},`
- `L517: truck_accident:{label:'ACIDENTE COM CAMINHÃO',short:'CAMINHÃO',decay:.72,stability:55,patients:1},`
- `L521: function operationDef(){if(typeof runMode!=='undefined'&&runMode==='infinite')return INFINITE_OPERATION;return OPERATIONS[Math.max(0,Math.min(OPERATIONS.length-1,level-1))]||OPERATIONS[0]}`
- `L605: function cameraZoom(value){const raw=value==null?(typeof cfg!=='undefined'?Number(cfg.zoomScale):CAMERA_ZOOM.default):Number(value),maxZoom=Math.max(CAMERA_ZOOM.max,1.30);return clamp(Number.isFinite(raw)?raw:CAMERA_ZOOM.default,CAMERA_ZOOM.min,maxZoom)}`

### `idle_trader.html`
**Control flow signals**
- `L595: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L737: const state = {`
- `L888: tab.addEventListener("click",()=>activateTerminalPanel(index));`
- `L889: tab.addEventListener("keydown",event=>{`
- `L908: document.getElementById("saveBtn").addEventListener("click", ()=>save(true));`
- `L909: document.getElementById("resetBtn").addEventListener("click", ()=>{`
- `L914: modeBtn.addEventListener("click", ()=>{`
- `L981: document.getElementById('buy1-${a.key}').addEventListener("click", ()=>buyAsset(a.key,1));`
- `L982: document.getElementById('buy10-${a.key}').addEventListener("click", ()=>buyAsset(a.key,10));`
- `L983: document.getElementById('buyMax-${a.key}').addEventListener("click", ()=>{`
- `L1022: document.getElementById('buyUpg-${u.key}').addEventListener("click", ()=>buyUpgrade(u.key));`
- `L1123: document.getElementById("prestigeBtn").addEventListener("click", doPrestige);`
**Gameplay tuning signals**
- `L566: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L576: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L701: const dpr=Math.max(1,window.devicePixelRatio||1);`
- `L707: const cssW=Math.max(1,r.width-inset),cssH=Math.max(1,r.height-insetY);`
- `L709: const integerScale=Math.max(1,Math.floor(Math.min(cssW/BASE_W,cssH/BASE_H)*dpr));`
- `L714: canvas.style.width=Math.max(1,Math.floor(BASE_W*fit))+"px";`
- `L715: canvas.style.height=Math.max(1,Math.floor(BASE_H*fit))+"px";`
- `L728: if(n<1e3) return (neg?"-":"")+n.toLocaleString("pt-BR",{maximumFractionDigits:2});`
- `L731: return (neg?"-":"")+n.toLocaleString("pt-BR",{maximumFractionDigits:2})+(u>=0?units[u]:"");`
- `L742: prestige: { rep:0, mult:1.00, times:0 },`
- `L757: const IPO_THRESHOLD = 1e9;`
- `L827: const elapsed = Math.min(OFFLINE_CAP_HRS*3600, Math.max(0, (Date.now()- (state.lastSave||Date.now()))/1000));`
- `L839: function getIPS(){ return getIPSBase() * state.ipsMult * state.prestige.mult * (state.market?.multIPS||1); }`
- `L840: function getClickValue(){ return state.click * state.prestige.mult * (state.market?.multClick||1); }`
- `L855: return Math.max(0, Math.floor(Math.log(numerator)/Math.log(r)));`
- `L879: index=Math.max(0,Math.min(terminalPanels.length-1,Number(index)||0));`
- `L893: if(event.key==="ArrowLeft")next=(index-1+terminalTabs.length)%terminalTabs.length;`
- `L894: if(event.key==="ArrowRight")next=(index+1)%terminalTabs.length;`
- `L896: if(event.key==="End")next=terminalTabs.length-1;`
- `L900: activateTerminalPanel(0);`
- `L912: soundTgl.addEventListener("change", (e)=>{ state.sound = e.target.checked; if(state.sound) beep(1200,0.05,"square",0.08); save(); });`
- `L947: prestigeBadge.textContent= (em?"🌟 ":"") + 'Reputação x${state.prestige.mult.toFixed(2)}';`
- `L953: prestigeInfo.textContent = 'A cada IPO: converta patrimônio em Reputação permanente. Ganho atual: +${nextRep.toFixed(2)} Rep. (libera em R$ ${fmt(IPO_THRESHOLD)})';`
- `L977: <button class="btn buy" id="buyMax-${a.key}">Máx<br><small id="costMax-${a.key}">R$ 0</small></button>`
- `L984: const k = maxAffordable(a.key, state.money); if(k>0) buyAsset(a.key, k);`
- `L1001: if(btnMax){ btnMax.disabled = kmax<=0; document.getElementById('costMax-${a.key}').textContent = kmax>0?'x${kmax} = R$ ${fmt(cmax)}':"x0 = R$ 0"; }`
- `L1046: {key:"primeira_ipo", name:"Primeira IPO", desc:"Realize 1 Prestígio.", test: ()=>state.prestige.times>=1},`
- `L1086: const kmax = maxAffordable(key, state.money); k = Math.min(k, kmax); if(k<=0) return;`

### `iron_delta.html`
**Control flow signals**
- `L62: let gameState = 'menu';`
- `L117: $('#modal').addEventListener('click', (e) => { const target = e.target; if (target === $('#modal') || target.closest('.close'))`
- `L156: gameState = state;`
- `L161: if (state === 'playing') {`
- `L166: else if (state === 'menu') {`
- `L172: else if (state === 'paused') {`
- `L177: else if (state === 'photo') {`
- `L182: else if (state === 'gameover') {`
- `L203: if (state === 'gameover' && stats) {`
- `L212: function startGame(daily = false, seedOverride = null) {`
- `L224: function resumeCheckpoint() {`
- `L242: function renderGameOver() {`
**Gameplay tuning signals**
- `L64: let lastScore = 0;`
- `L69: const STATS = 'ppg_minigames_stats_v1', PREF = 'ppg_platform_prefs_v2', REC = 'ppg_records_v2_' + CFG.id;`
- `L97: const gap = s.lastDay ? Math.round((new Date(day + 'T12:00:00').getTime() - new Date(s.lastDay + 'T12:00:00').getTime()) / 86400000) : 99;`
- `L98: s.currentStreak = gap === 1 ? (s.currentStreak || 0) + 1 : 1;`
- `L99: s.longestStreak = Math.max(s.longestStreak || 0, s.currentStreak);`
- `L106: setInterval(() => { const now = performance.now(), db = read(STATS, {}), x = db[CFG.id] || s; x.totalSeconds = (x.totalSeconds || 0) + (now - last) / 1000; x.lastPlayed = Date.now(); last = now; db[CFG.id] = x; write(STATS, db); }, 5000);`
- `L122: openModal('<button class="close">✕</button><h2>🏆 Placares locais</h2><div class="records">${r.length ? r.map((x, i) => '<div class="rec"><b>${i + 1}</b><span>${x.mode}<small>${new Date(x.when).toLocaleDateString()}</small></span><strong>${String(x.score).padStart(6, '0')}</strong></div>').join('') : '<p>Nenhuma missão registrada ainda.</p>'}</div>');`
- `L143: const TOUCH_UI = matchMedia('(pointer:coarse)').matches || navigator.maxTouchPoints > 0;`
- `L206: rec.push({ score: score || 0, mode: '${engine.isDaily ? 'daily/' : ''}${difficulty}/${damageMode}', when: Date.now() });`
- `L244: $('#finalScore').textContent = String(lastScore).padStart(6, '0');`
- `L247: const delta = Math.max(0, (target || 0) - lastScore);`
- `L248: $('#runHint').innerHTML = newRecord ? '<b>Rota dominada.</b> Agora tente consolidar o recorde.' : (delta > 0 ? 'Faltaram <b>${delta.toLocaleString()}</b> pontos para o recorde. Repetir a mesma rota ajuda a aprender os gargalos.' : 'Repita a rota para dominar o padrão ou gere uma nova missão.');`
- `L369: if (this.engine.isExploding || this.engine.invulnTimer > 0)`
- `L371: this.engine.directorScore = Math.max(-10, this.engine.directorScore - 2);`
- `L374: if (this.engine.shieldTimer > 0) {`
- `L375: this.engine.shieldTimer = 0;`
- `L376: this.engine.invulnTimer = 1.0;`
- `L382: this.engine.combo = 0;`
- `L383: this.engine.comboMultiplier = 1;`
- `L389: if (this.engine.hp <= 0) {`
- `L393: this.engine.invulnTimer = 1.5;`
- `L401: this.engine.explosionTimer = 1.5; // duration of slow-mo death`
- `L412: life: 0,`
- `L413: maxLife: 0.5 + Math.random(),`
- `L424: this.musicTempo = 2; // Hz`
- `L454: this.musicTimerId = window.setTimeout(this.scheduler, 25);`
- `L471: getSfxVolume() { return (this.engine.settings.sfxVolume / 100) * (1 + Math.min(10, this.engine.combo) * 0.04); }`
- `L475: const length = Math.max(1, Math.floor(this.ctx.sampleRate * seconds));`

### `iron_delta_25d.html`
**Control flow signals**
- `L184: let gameState = 'menu';`
- `L217: if (this.ctx.state === 'suspended') this.ctx.resume();`
- `L245: splash?.addEventListener('pointerdown', skipSplash, {passive:true});`
- `L246: window.addEventListener('keydown', skipSplash);`
- `L251: document.addEventListener('pointerdown', (e) => {`
- `L256: document.addEventListener('pointerover', (e) => {`
- `L296: $('#modal').addEventListener('click', (e) => { const target = e.target; if (target === $('#modal') || target.closest('.close'))`
- `L335: gameState = state;`
- `L340: if (state === 'playing') {`
- `L345: else if (state === 'menu') {`
- `L351: else if (state === 'paused') {`
- `L356: else if (state === 'photo') {`
**Gameplay tuning signals**
- `L173: desc: 'Arcade aéreo 2.5D sobre rios procedurais, com perspectiva pseudo-3D, relevo, sombras dinâmicas, combustível, pontes, biomas, chefes e combate de alta velocidade.',`
- `L186: let lastScore = 0;`
- `L191: const STATS = 'ppg_minigames_stats_v1', PREF = 'ppg_platform_prefs_v2', REC = 'ppg_records_v2_' + CFG.id;`
- `L214: this.comp.threshold.value = -16; this.comp.knee.value = 12; this.comp.ratio.value = 4; this.comp.attack.value = 0.004; this.comp.release.value = 0.11;`
- `L220: tone(f0, f1, dur = .055, level = .12, type = 'triangle') {`
- `L223: o.type = type; o.frequency.setValueAtTime(Math.max(30,f0), now); o.frequency.exponentialRampToValueAtTime(Math.max(30,f1), now + dur);`
- `L224: g.gain.setValueAtTime(level, now); g.gain.exponentialRampToValueAtTime(.0001, now + dur);`
- `L276: const gap = s.lastDay ? Math.round((new Date(day + 'T12:00:00').getTime() - new Date(s.lastDay + 'T12:00:00').getTime()) / 86400000) : 99;`
- `L277: s.currentStreak = gap === 1 ? (s.currentStreak || 0) + 1 : 1;`
- `L278: s.longestStreak = Math.max(s.longestStreak || 0, s.currentStreak);`
- `L285: setInterval(() => { const now = performance.now(), db = read(STATS, {}), x = db[CFG.id] || s; x.totalSeconds = (x.totalSeconds || 0) + (now - last) / 1000; x.lastPlayed = Date.now(); last = now; db[CFG.id] = x; write(STATS, db); }, 5000);`
- `L301: openModal('<button class="close">✕</button><h2>🏆 Placares locais</h2><div class="records">${r.length ? r.map((x, i) => '<div class="rec"><b>${i + 1}</b><span>${x.mode}<small>${new Date(x.when).toLocaleDateString()}</small></span><strong>${String(x.score).padStart(6, '0')}</strong></div>').join('') : '<p>Nenhuma missão registrada ainda.</p>'}</div>');`
- `L322: const TOUCH_UI = matchMedia('(pointer:coarse)').matches || navigator.maxTouchPoints > 0;`
- `L385: rec.push({ score: score || 0, mode: '${engine.isDaily ? 'daily/' : ''}${difficulty}/${damageMode}', when: Date.now() });`
- `L423: $('#finalScore').textContent = String(lastScore).padStart(6, '0');`
- `L426: const delta = Math.max(0, (target || 0) - lastScore);`
- `L427: $('#runHint').innerHTML = newRecord ? '<b>Rota dominada.</b> Agora tente consolidar o recorde.' : (delta > 0 ? 'Faltaram <b>${delta.toLocaleString()}</b> pontos para o recorde. Repetir a mesma rota ajuda a aprender os gargalos.' : 'Repita a rota para dominar o padrão ou gere uma nova missão.');`
- `L543: difficulty: Object.freeze({ easy: 0.82, normal: 1.0, hard: 1.40 }),`
- `L545: maxDifficultyMultiplier: 3.35,`
- `L546: spawnDistanceBase: 420,`
- `L548: fuelBoostDrain: 5.4,`
- `L550: comboWindow: 2.35,`
- `L551: maxComboMultiplier: 5,`
- `L555: classic: Object.freeze({ max: 90, damageScale: 1.08, regenDelay: 5.8, regenRate: 5.4 }),`
- `L556: modern: Object.freeze({ max: 110, damageScale: 0.94, regenDelay: 4.8, regenRate: 6.8 })`
- `L558: damage: Object.freeze({ light: 12, normalImpact: 20, heavyImpact: 34, critical: 54 }),`
- `L563: minForwardSpeed: 72, maxForwardSpeed: 292,`
- `L564: lateralAccel: 1700, lateralAccelFrozen: 1080,`

### `jogo_da_forca.html`
**Control flow signals**
- `L169: function audio(){if(!ac)ac=new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume();return ac}`
- `L177: function startBgm(){`
- `L185: addEventListener('pointerdown',()=>{if(prefs.sound&&!preview)audio()},{once:true,passive:true});`
- `L231: keyboard.addEventListener('pointerdown',()=>{if(prefs.sound&&!preview)audio()},{passive:true});`
- `L255: function startGame(){`
- `L295: function setPaused(next){`
- `L300: addEventListener('keydown',e=>{`
- `L318: function recordStart(){`
**Gameplay tuning signals**
- `L114: const RECORD_KEY='forca_neon_records_v2', PREF_KEY='ppg_platform_prefs_v2', PREF_OLD='ppg_platform_prefs_v1', STATS_KEY='ppg_minigames_stats_v1';`
- `L176: function sfx(kind){const m={tap:[420,.05,'square',.025],good:[660,.09,'triangle',.045],bad:[150,.12,'sawtooth',.035],win:[880,.18,'triangle',.05],lose:[110,.22,'sawtooth',.04],hint:[520,.09,'sine',.035]};tone(...(m[kind]||m.tap))}`
- `L180: bgmTimer=setInterval(()=>{if(!paused&&!document.hidden){tone(notes[i++%notes.length],.22,'sine',.012);}},780);`
- `L187: let current=-1, word='', guesses=new Set(), wrong=new Set(), hintsUsed=0, gameOver=false, startAt=0, pauseAt=0, pausedTotal=0, paused=false, recent=[];`
- `L209: return Math.max(0,(now-startAt-pausedTotal-frozen)/1000);`
- `L241: if(paused||gameOver||hintsUsed>=3)return;`
- `L243: t('hint1',{category:DATA.categories[locale][ci]}),`
- `L244: t('hint2',{related:DATA.words[locale][ri]}),`
- `L245: t('hint3',{count:chars.length,first:chars[0]||''})`
- `L248: if(hintsUsed>=3)$('#hintBtn').disabled=true;`
- `L256: current=chooseIndex();word=DATA.words[locale][current];guesses=new Set();wrong=new Set();hintsUsed=0;gameOver=false;paused=false;pausedTotal=0;pauseAt=0;startAt=Date.now();`
- `L258: mistakesEl.textContent='0';timeEl.textContent='0.0';msg.textContent='';msg.className='message';hintList.innerHTML='';$('#hintBtn').disabled=false;`
- `L268: for(const r of rows){const li=document.createElement('li');li.innerHTML='<strong>${escapeHtml(r.name)}</strong> · ${Number(r.time).toFixed(1)}s · ${t('hintsUsed')}: ${r.hints} · ${t('mistakes')}: ${r.errors}';ranking.append(li)}`
- `L273: const would=[...arr,candidate].sort((a,b)=>a.time-b.time||a.hints-b.hints||a.errors-b.errors).slice(0,5).includes(candidate);`
- `L276: arr.push(candidate);arr.sort((a,b)=>a.time-b.time||a.hints-b.hints||a.errors-b.errors);all[locale]=arr.slice(0,5);writeJSON(RECORD_KEY,all);renderRanking();`
- `L297: paused=next;if(paused){pauseAt=Date.now();$('#pauseOverlay').classList.add('open');sfx('tap')}else{pausedTotal+=Date.now()-pauseAt;pauseAt=0;$('#pauseOverlay').classList.remove('open')}`
- `L312: recordsBtn.onclick=()=>{const rows=localeRecords();openModal('<h2>${t('recordsTitle')}</h2>${rows.length?'<ol>${rows.map(r=>'<li><strong>${escapeHtml(r.name)}</strong> · ${Number(r.time).toFixed(1)}s · ${t('hintsUsed')}: ${r.hints} · ${t('mistakes')}: ${r.errors}</li>').join('')}</ol>':'<p>${t('noRecords')}</p>'}')};`
- `L320: s.starts=(s.starts||0)+1;const d=today();if(s.lastDay!==d){s.currentStreak=s.lastDay&&dayDiff(d,s.lastDay)===1?(s.currentStreak||0)+1:1;s.longestStreak=Math.max(s.longestStreak||0,s.currentStreak);s.lastDay=d}`
- `L325: const now=performance.now(),dt=(!document.hidden&&!paused)?Math.max(0,(now-statsLast)/1000):0;statsLast=now;if(!dt)return;`
- `L328: setInterval(()=>{if(!paused&&!gameOver)timeEl.textContent=elapsed().toFixed(1);flushStats()},100);`

### `jogo_da_velha.html`
**Control flow signals**
- `L338: function resetGame() {`
- `L376: document.getElementById('btnContinue').addEventListener('click', () => {`
- `L384: canvas.addEventListener("click", handleClick);`
- `L421: document.getElementById('ppg-sound').onclick=e=>{e.stopPropagation();setSound(!prefs.sound)};if(GENERIC_AUDIO){addEventListener('pointerdown',startBgm,{once:true});addEventListener('keydown',startBgm,{once:true})}else applyNativeSound(prefs.sound);`
**Gameplay tuning signals**
- `L187: let score = 0;`
- `L188: let timer = 0;`
- `L191: const SCORE_KEY = "ppg_velha_quantica_scores_v2";`
- `L205: const dpr = window.devicePixelRatio || 1;`
- `L316: score += 10;`
- `L342: timer = 0;`
- `L343: timerDisplay.textContent = "00:00";`
- `L358: localStorage.setItem(SCORE_KEY, JSON.stringify(scores.slice(0, 5)));`
- `L378: if (nameInput.value.trim() && score > 0) {`
- `L420: function setSound(on,fromNative=false){prefs.sound=!!on;write(PREF_KEY,prefs);document.getElementById('ppg-sound').textContent=prefs.sound?'🔊 Som ON':'🔇 Som OFF';if(GENERIC_AUDIO){initAudio();master.gain.setTargetAtTime(prefs.sound?.10:0,ac.currentTime,.02);if(prefs.sound)startBgm();else stopBgm()}if(!fromNative)applyNativeSound(prefs.sound)}`

### `kombo_blocks.html`
**Control flow signals**
- `L50: function renderDynamicI18n(){renderModeOptions();$('#playerInput').placeholder=t('defaultPlayer');$('#pauseBtn').textContent=gameState==='PAUSED'?t('resume'):t('pause');if($('#leaderMode'))renderLeaderboard();}`
- `L60: const audio=new AudioEngine();addEventListener('pointerdown',()=>audio.init(),{once:true});addEventListener('keydown',()=>audio.init(),{once:true});`
- `L99: function togglePause(){if(gameState==='PLAYING'){gameState='PAUSED';audio.stopMusic();showOverlay(t('paused'),t('restartHint'))}else if(gameState==='PAUSED'){gameState='PLAYING';hideOverlay();lastDrop=performance.now();if(settings.musicEnabled)audio.startMusic()}renderDynamicI18n()}`
- `L101: function getModeStartToast(){return t({classic:'startClassic',fullClassic:'startFullClassic',stackAttack:'startStack',timeAttack:'startTime',zen:'startZen',dailyChallenge:'startDaily',turbo:'startTurbo'}[settings.gameMode]||'startClassic')}`
- `L104: function endGame(timeup=false){if(gameState==='GAMEOVER')return;gameState='GAMEOVER';audio.stopMusic();audio.over();saveLeaderboard();showOverlay(timeup?t('timeUp'):t('gameOver'),t('finalScore',{score:stats.score})+' '+t('restartHint'));updateHUD()}`
- `L105: function home(){gameState='MENU';audio.stopMusic();$('#gameView').classList.add('hidden');$('#menuView').classList.remove('hidden');hideOverlay();renderDynamicI18n()}`
- `L106: function restart(){startGame(settings.gameMode==='fullClassic')}`
- `L109: board.addEventListener('pointerdown',e=>{if(gameState!=='PLAYING'||!settings.allowBoardDragSwap)return;let r=board.getBoundingClientRect(),c=Math.floor((e.clientX-r.left)/r.width*W),rr=Math.floor((e.clientY-r.top)/r.height*H)+BUF;if(!grid[rr]?.[c]){selected=null;return}if(!selected){selected=[rr,c];return}doSwap(selected[0],selected[1],rr,c);selected=null});`
**Gameplay tuning signals**
- `L35: const I=window.KOMBO_I18N, LANGS=['en','pt-BR','es','fr','de','it','tr','ru','ja','ko','zh-CN'], AUT={en:'English','pt-BR':'Português do Brasil',es:'Español',fr:'Français',de:'Deutsch',it:'Italiano',tr:'Türkçe',ru:'Русский',ja:'日本語',ko:'한국어','zh-CN':'简体中文'}, LK='primata_locale_v1';`
- `L47: const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)], PREVIEW=new URLSearchParams(location.search).get('preview')==='1';if(PREVIEW)document.body.classList.add('preview');`
- `L53: const DEFAULTS={gameMode:'classic',enableMatch3:true,colorMode:'multicolor',includeExtendedPieces:true,gravityCascade:true,startingLevel:1,difficulty:'medium',ghostPiece:true,soundEnabled:true,soundVolume:.5,musicEnabled:true,musicVolume:.35,allowBoardDragSwap:true,blockTheme:'modern',theme:'dark'};`
- `L54: let settings=load('kombo_blocks_settings_v2',DEFAULTS);settings={...DEFAULTS,...settings};let playerName=localStorage.getItem('kombo_blocks_player_name')||'';`
- `L62: const W=10,H=20,BUF=2,T=22,CELL=30;const COLORS={blue:'#295bff',cyan:'#2fd8ff',green:'#35d57b',teal:'#82e9e1',yellow:'#ffe15a',orange:'#f29b38',red:'#ef4e62',purple:'#8c5bff',pink:'#ff67b2',lime:'#91ed58',amber:'#f4bd48',violet:'#6e7cff',coral:'#ff7b65'};const ALL=Object.keys(COLORS);`
- `L63: const CLASSIC=[['I','cyan',[[0,0,0,0],[1,1,1,1],[0,0,0,0],[0,0,0,0]]],['J','blue',[[1,0,0],[1,1,1],[0,0,0]]],['L','orange',[[0,0,1],[1,1,1],[0,0,0]]],['O','yellow',[[1,1],[1,1]]],['S','green',[[0,1,1],[1,1,0],[0,0,0]]],['T','purple',[[0,1,0],[1,1,1],[0,0,0]]],['Z','red',[[1,1,0],[0,1,1],[0,0,0]]]];`
- `L64: const EXT=[['PLUS','pink',[[0,1,0],[1,1,1],[0,1,0]]],['MINI_L','lime',[[1,0],[1,1]]],['LONG_5','teal',[[0,0,0,0,0],[0,0,0,0,0],[1,1,1,1,1],[0,0,0,0,0],[0,0,0,0,0]]],['BIG_L','violet',[[1,0,0],[1,0,0],[1,1,1]]],['U_SHAPE','amber',[[1,0,1],[1,1,1],[0,0,0]]],['W_SHAPE','coral',[[1,0,0],[1,1,0],[0,1,1]]],['CORNER_3','green',[[0,1,0],[0,1,1],[0,0,0]]]];`
- `L73: function findHint(g){for(let r=0;r<T;r++)for(let c=0;c<W;c++){if(!g[r][c])continue;for(const[dr,dc]of[[0,1],[1,0]]){let r2=r+dr,c2=c+dc;if(r2<T&&c2<W&&g[r2][c2]){let n=g.map(x=>[...x]);[n[r][c],n[r2][c2]]=[n[r2][c2],n[r][c]];if(matchGroups(n).length)return[[r,c],[r2,c2]]}}}return null}`
- `L74: function dropInterval(){let base=settings.difficulty==='easy'?1120:settings.difficulty==='hard'?670:910,min=settings.difficulty==='easy'?160:settings.difficulty==='hard'?50:80;return Math.max(min,Math.floor(base*Math.pow(.90,Math.max(0,stats.level-1))))}`
- `L78: function themeColor(c){if(settings.blockTheme==='colorblind'){let map={red:'#d55e00',green:'#009e73',blue:'#0072b2',yellow:'#f0e442',orange:'#e69f00',purple:'#cc79a7',cyan:'#56b4e9'};return map[c]||COLORS[c]}return COLORS[c]||'#fff'}`
- `L82: function addParticles(cells,color){for(const[r,c]of cells){if(r<BUF)continue;for(let i=0;i<7;i++)particles.push({x:c*30+15,y:(r-BUF)*30+15,vx:(Math.random()-.5)*5,vy:(Math.random()-.7)*5,life:24+Math.random()*15,color:themeColor(color),s:2+Math.random()*3})}}`
- `L83: function drawParticles(){for(let i=particles.length-1;i>=0;i--){let p=particles[i];ctx.globalAlpha=Math.max(0,p.life/35);ctx.fillStyle=p.color;ctx.beginPath();ctx.arc(p.x,p.y,p.s,0,7);ctx.fill();ctx.globalAlpha=1;p.x+=p.vx;p.y+=p.vy;p.vy+=.15;if(--p.life<=0)particles.splice(i,1)}}`
- `L85: function fmtTime(s){s=Math.max(0,s|0);return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')}`
- `L86: function toast(msg,type='good'){let d=document.createElement('div');d.className='toast '+type;d.textContent=msg;$('#toasts').appendChild(d);setTimeout(()=>d.remove(),2900)}`
- `L88: function registerElim(){let now=Date.now();elimTimes.push(now);elimTimes=elimTimes.filter(x=>now-x<10000);if(elimTimes.length>=2){stats.level++;toast(t('pacemaker'),'warn');audio.level();elimTimes=[]}}`
- `L89: function spawn(){active=queue.shift()||makePiece();queue.push(makePiece());canHold=true;if(collide(active,grid)){if(settings.gameMode==='zen'){for(let r=T-5;r<T;r++)grid[r]=Array(W).fill(null);grid=gravity(grid);toast(t('zenRelief'),'good');active=makePiece()}else endGame(false)}}`
- `L91: let[n,lines]=clearLines(grid);if(lines){did=true;totalEvent=true;grid=n;let base=[0,100,300,500,800][Math.min(4,lines)]||800,pts=Math.round(base*stats.level*Math.max(1,stats.mult));stats.score+=pts;stats.lines+=lines;audio.line(lines);shake();toast(t('linesToast',{lines,points:pts}),'warn');if(settings.gravityCascade)grid=gravity(grid);chain++}if(!did)break}`
- `L94: function move(dx){if(gameState!=='PLAYING'||!active)return;lastAction=Date.now();hint=null;if(!collide(active,grid,dx,0)){active.x+=dx;audio.move()}}`
- `L95: function soft(){if(gameState!=='PLAYING'||!active)return;lastAction=Date.now();hint=null;if(!collide(active,grid,0,1)){active.y++;stats.score++;audio.move()}else lockAndContinue()}`
- `L96: function hard(){if(gameState!=='PLAYING'||!active)return;lastAction=Date.now();hint=null;let d=0;while(!collide(active,grid,0,1)){active.y++;d++}stats.score+=d*2;lockAndContinue()}`
- `L99: function togglePause(){if(gameState==='PLAYING'){gameState='PAUSED';audio.stopMusic();showOverlay(t('paused'),t('restartHint'))}else if(gameState==='PAUSED'){gameState='PLAYING';hideOverlay();lastDrop=performance.now();if(settings.musicEnabled)audio.startMusic()}renderDynamicI18n()}`
- `L105: function home(){gameState='MENU';audio.stopMusic();$('#gameView').classList.add('hidden');$('#menuView').classList.remove('hidden');hideOverlay();renderDynamicI18n()}`
- `L109: board.addEventListener('pointerdown',e=>{if(gameState!=='PLAYING'||!settings.allowBoardDragSwap)return;let r=board.getBoundingClientRect(),c=Math.floor((e.clientX-r.left)/r.width*W),rr=Math.floor((e.clientY-r.top)/r.height*H)+BUF;if(!grid[rr]?.[c]){selected=null;return}if(!selected){selected=[rr,c];return}doSwap(selected[0],selected[1],rr,c);selected=null});`
- `L113: $$('.touchControls button').forEach(b=>b.onclick=()=>{let a=b.dataset.act;if(a==='left')move(-1);if(a==='right')move(1);if(a==='rotate')rotatePiece(false);if(a==='down')soft();if(a==='drop')hard();if(a==='hold')holdPiece();if(a==='hint')manualHint();if(a==='pause')togglePause()});`
- `L117: ${toggleSetting('enableMatch3','enableMatch3')}${toggleSetting('includeExtendedPieces','extendedPieces')}${toggleSetting('gravityCascade','gravityCascade')}${toggleSetting('ghostPiece','ghostPiece')}${toggleSetting('allowBoardDragSwap','boardSwap')}${toggleSetting('soundEnabled','soundEffects')}${toggleSetting('musicEnabled','music')}`
- `L128: cur=detect();$('#playerInput').value=playerName;$('#difficultySelect').value=settings.difficulty;renderLangPanel();refresh();renderModeOptions();$('#modeSelect').value=settings.gameMode;$('#modeDesc').textContent=t(modeKeys[settings.gameMode][1]);updateToolbar();$('#boardFrame').dataset.theme=settings.blockTheme;console.info('[PrimataLocale]',validate());`
- `L129: if(PREVIEW){settings.soundEnabled=false;settings.musicEnabled=false;settings.gameMode='classic';settings.difficulty='medium';$('#modeSelect').value='classic';$('#difficultySelect').value='medium';setTimeout(()=>startGame(false),80)}`

### `memory_genius.html`
**Control flow signals**
- `L286: window.Tone={Synth,PolySynth,NoiseSynth,start:async()=>{const A=get();if(A.state==='suspended')await A.resume()},now:()=>get().currentTime,get context(){return get()}};`
- `L328: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L475: greenButton.addEventListener('click', () => handleColorClick('green'));`
- `L476: redButton.addEventListener('click', () => handleColorClick('red'));`
- `L477: yellowButton.addEventListener('click', () => handleColorClick('yellow'));`
- `L478: blueButton.addEventListener('click', () => handleColorClick('blue'));`
- `L480: startBtn.addEventListener('click', () => {`
- `L490: soundBtn.addEventListener('click', toggleSound);`
- `L491: resetBtn.addEventListener('click', showResetModal);`
- `L492: darkModeBtn.addEventListener('click', toggleDarkMode);`
- `L493: backBtn.addEventListener('click', goBack);`
- `L494: saveScoreBtn.addEventListener('click', saveScore);`
**Gameplay tuning signals**
- `L299: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L309: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L435: let level = 1;`
- `L436: let score = 0;`
- `L444: let life = 100;`
- `L593: level = 1;`
- `L594: score = 0;`
- `L595: life = 100; lastLifeHit = 0;`
- `L602: timerDisplay.textContent = '00:00';`
- `L623: }, Math.max(360, 620 - (level - 1) * 13)); // ritmo adaptativo: claro no início, mais rápido nos níveis altos`
- `L629: timerInterval = setInterval(updateTimer, 1000);`
- `L637: if (gameActive && life < 100 && Date.now() - lastLifeHit > 5000) life = Math.min(100, life + 1);`
- `L638: const minutes = Math.floor(elapsed / 60).toString().padStart(2, '0');`
- `L651: life = Math.max(0, life - 30); lastLifeHit = Date.now();`
- `L652: score = Math.max(0, score - Math.max(2, level * 2)); scoreDisplay.textContent = score;`
- `L654: if (life <= 0) { gameOver(); return; }`
- `L661: score += level * 10;`
- `L662: if(level % 5 === 0) life = Math.min(100, life + 15);`
- `L668: if (level > 20) { // Nível de vitória`
- `L686: const minutes = Math.floor(elapsed / 60).toString().padStart(2, '0');`
- `L690: const finalLevelVal = level > 1 ? level -1 : (sequence.length > 0 ? 1: 0) ; // Se perdeu no nível 1, mostra 1, ou 0 se não começou`
- `L718: const currentLevel = level > 1 ? level -1 : (sequence.length > 0 ? 1: 0) ;`
- `L775: // level = 1; score = 0;`
- `L778: // timerDisplay.textContent = '00:00';`

### `pixel_bomberman.html`
**Control flow signals**
- `L46: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L68: function safeStart(x,y){return x>=0&&y>=0&&x+y<=2}`
- `L76: function restartGame(){score=0;lives=MAX_LIVES;level=1;framesSinceDamage=0;invulnerable=0;gameOver=false;bombs=[];flames=[];initMap();updateHud();sfx(520,.07)}window.PPGGameRestart=restartGame;`
**Gameplay tuning signals**
- `L17: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L27: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L63: const MAX_LIVES=3,MAX_BOMBS=2;let map=[],bombs=[],flames=[],enemies=[],score=0,lives=MAX_LIVES,level=1,enemyMoveTimer=0,framesSinceDamage=0,invulnerable=0,transitionFrames=0,gameOver=false;`
- `L66: const spritePlayer=[[0,1,0],[1,1,1],[1,0,1]],spriteEnemy=[[1,1,1],[1,0,1],[1,1,1]],spriteBlock=[[1,1,1],[1,0,1],[1,1,1]],spriteWall=[[1,0,1],[0,1,0],[1,0,1]];`
- `L67: function sfx(f,d=.045){try{window.PPGPlatform?.sfx?.(f,d)}catch{}}`
- `L76: function restartGame(){score=0;lives=MAX_LIVES;level=1;framesSinceDamage=0;invulnerable=0;gameOver=false;bombs=[];flames=[];initMap();updateHud();sfx(520,.07)}window.PPGGameRestart=restartGame;`
- `L78: function placeBomb(){if(gameOver){restartGame();return}if(transitionFrames||bombs.length>=MAX_BOMBS||bombAt(player.x,player.y))return;bombs.push({x:player.x,y:player.y,timer:80});sfx(240,.045)}`
- `L79: function flameCell(x,y){if(!map[y]||map[y][x]==='wall')return false;flames.push({x,y,timer:24});if(map[y][x]==='block'){map[y][x]='empty';score+=15;return false}const chained=bombs.find(b=>b.x===x&&b.y===y&&b.timer>2);if(chained)chained.timer=1;return true}`
- `L81: function movePlayer(dx,dy){if(gameOver||transitionFrames||window.__PPG_PAUSED__)return;const nx=player.x+dx,ny=player.y+dy;if(dx||dy){if(canWalk(nx,ny)){player.x=nx;player.y=ny}else sfx(170,.02)}}`

### `pixel_joust.html`
**Control flow signals**
- `L60: function portalPauseTime(){if(!portalSegmentStart)return;portalCommitActiveTime();portalSegmentStart=0}`
- `L61: function portalResumeTime(){if(!PREVIEW&&portalSessionActive&&state==='playing'&&!paused&&!portalSegmentStart)portalSegmentStart=performance.now()}`
- `L72: let state='menu',paused=false,last=0,simTime=0,slow=1,messageUntil=0,messageText='',messageSub='',shakeTimer=0,flash=0;`
- `L137: function beginSudden(){sudden=true;suddenCount++;pass++;postT=-999;P.balance=clamp(P.balance+18,1,100);E.balance=clamp(E.balance+18,1,100);showMsg(T[lang].draw,'',1.3);setTimeout(()=>{if(state==='playing')beginPass()},750)}`
- `L180: pointerButtons.forEach(b=>{let code=b.dataset.key;const on=e=>{e.preventDefault();keys[code]=true;b.classList.add('on')},off=e=>{e.preventDefault();keys[code]=false;b.classList.remove('on')};b.addEventListener('pointerdown',on);b.addEventListener('pointerup',off);b.addEventListener('pointercancel',off);b.addEventListener('pointerleave',off)});`
- `L181: function togglePause(){paused=!paused;if(paused)portalPauseTime();else portalResumeTime();sfx('ui')}`
**Gameplay tuning signals**
- `L52: const QS=new URLSearchParams(location.search),PREVIEW=QS.get('preview')==='1',EMBEDDED=QS.get('embedded')==='1';`
- `L53: const PORTAL_STATS_KEY='ppg_minigames_stats_v1',GAME_ID='pixel_joust';`
- `L59: function portalCommitActiveTime(){if(PREVIEW||!portalSegmentStart)return;const all=portalRead(),st=all[GAME_ID]||{};st.totalSeconds=(st.totalSeconds||0)+Math.max(0,(performance.now()-portalSegmentStart)/1000);st.lastPlayed=Date.now();all[GAME_ID]=st;portalWrite(all);portalSegmentStart=performance.now()}`
- `L64: window.addEventListener('pagehide',portalPauseTime);setInterval(()=>{if(portalSegmentStart)portalCommitActiveTime()},30000);`
- `L72: let state='menu',paused=false,last=0,simTime=0,slow=1,messageUntil=0,messageText='',messageSub='',shakeTimer=0,flash=0;`
- `L74: let pass=1,maxPasses=5,sudden=false,suddenCount=0,runT=0,impactDone=false,postT=0,scoreP=0,scoreE=0,judgeP=0,judgeE=0,totalHits=0,totalAttacks=0,breaks=0;`
- `L76: const makeFighter=(player)=>({player,x:player?125:1075,y:515,aim:.48,aimVis:.48,shield:'high',couched:false,couchT:0,power:0,balance:100,lanceIntegrity:100,broken:false,recoil:0,fall:0,fallRot:0,hitFlash:0,scoreFlash:0,weaponDir:null,lastWeaponDir:null,aiTarget:.34,aiGuard:'high',aiThink:0,aiCommit:0,aiFeintDone:false});`
- `L80: let AC=null,master=null,musicGain=null,sfxGain=null,muted=false,musicTimer=0,gallopTick=0;`
- `L81: function audioInit(){if(AC)return; AC=new (window.AudioContext||window.webkitAudioContext)();master=AC.createGain();musicGain=AC.createGain();sfxGain=AC.createGain();master.gain.value=.7;musicGain.gain.value=.18;sfxGain.gain.value=.55;musicGain.connect(master);sfxGain.connect(master);master.connect(AC.destination)}`
- `L85: function musicStep(dt){if(!AC||muted||state!=='playing'||paused)return;musicTimer-=dt;if(musicTimer<=0){musicTimer=.32;let seq=[110,147,165,147,123,147,196,165],i=Math.floor(simTime/.32)%seq.length;tone(seq[i],.22,'triangle',.035,0,musicGain);if(i%2===0)tone(seq[i]*2,.07,'square',.018,.04,musicGain)}}`
- `L99: let target=dir==='high'?.30:.69;`
- `L108: else{P.couched=false;P.weaponDir=null;P.couchT=Math.max(0,P.couchT-dt*.62);P.power=clamp(P.couchT/1.12,0,1)}`
- `L114: if(!E.couched){let playerGuard=P.shield;E.aiTarget=(playerGuard==='high'?.68:.31)+rnd(-.045,.045)*(1-d.skill)}}`
- `L115: if(runT>E.aiCommit&&!E.couched){E.couched=true;E.weaponDir=E.aiTarget<.49?'high':'low';E.lastWeaponDir=E.weaponDir;E.aim=E.aiTarget}`
- `L117: if(!E.aiFeintDone&&E.couched&&Math.random()<d.feint*dt*1.35&&dist<430&&dist>245){E.aiTarget=E.aiTarget<.49?.69:.30;E.weaponDir=E.aiTarget<.49?'high':'low';E.aim=E.aiTarget;E.couchT*=.56;E.aiFeintDone=true}`
- `L118: E.aim=lerp(E.aim,E.aiTarget,clamp(dt*(E.couched?3.4:2.5),0,1));let gallop=Math.sin(runT*27+1.7)*(.012*d.wobble*(1-E.power*.5));E.aimVis=clamp(lerp(E.aimVis,E.aim,clamp(dt*4.6,0,1))+gallop*dt*5,.23,.76);E.shield=E.aiGuard}`
- `L119: function updateRun(dt){let d=DIF[difficulty];runT+=dt;handlePlayer(dt);handleAI(dt);let p=clamp(runT/d.run,0,1),speed=lerp(125,270,p*p);P.x+=speed*dt;E.x-=speed*dt;crowdPulse+=dt*speed*.02;musicStep(dt);gallopSound(dt);if(E.x-P.x<=158&&!impactDone)resolveImpact();if(runT>d.run+1&&!impactDone)resolveImpact()}`
- `L127: let c=contacts[0],pts=0,bal=0,broke=false,label='hit';if(c.type==='shield'){let y=seg.y1+(seg.y2-seg.y1)*c.t,edge=Math.abs(y-m.shield.cy);if(edge>23){label='glance';pts=1;bal=5+power*10}else{label='block';bal=4+power*12}if(power>.92&&quality>.82&&Math.random()<.12){broke=true;bal+=8}}`
- `L132: showMsg(label,sub,1.25);if(pr.broke||er.broke)sfx('break');else if(pr.label==='block'||pr.label==='glance'||er.label==='block'||er.label==='glance')sfx('block');else if(pr.label==='miss'&&er.label==='miss')sfx('swish');else sfx('hit');sfx('cheer');updateHUD();postT=0}`
- `L134: if(sudden){if(scoreP!==scoreE){endGame(scoreP>scoreE);return}if(suddenCount>=3){if(Math.abs(P.balance-E.balance)>.5)endGame(P.balance>E.balance);else endGame(judgeP>=judgeE);return}beginSudden();return}`
- `L139: function spawnImpact(x,y,n,big){for(let i=0;i<n;i++){let a=rnd(0,Math.PI*2),sp=rnd(big?100:70,big?420:260);particles.push({x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp-rnd(20,160),g:420,life:rnd(.35,.9),size:rnd(2,big?10:7),kind:i%4===0?'wood':i%5===0?'metal':'spark',rot:rnd(0,6)})}}`
- `L140: function updateParticles(dt){for(let p of particles){p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=p.g*dt;p.life-=dt;p.rot+=dt*8}particles=particles.filter(p=>p.life>0);for(let q of confetti){q.x+=q.vx*dt;q.y+=q.vy*dt;q.vy+=70*dt;q.r+=dt*4;q.life-=dt}confetti=confetti.filter(q=>q.life>0&&q.y<H+30)}`
- `L183: setDiff(difficulty);setLang();if(PREVIEW){muted=true;if(master)master.gain.value=0;setLang();setTimeout(startGame,50)}`

### `pong.html`
**Control flow signals**
- `L226: function sdkPause(on){sdkLock=on;on?lock('sdk'):unlock('sdk')}`
- `L265: const onState=state=>{const value=typeof state==='string'?state:state?.state;if(value==='rewarded')granted=true;if(value==='closed'||value==='failed')finish(value==='closed'&&(!reward||granted))};`
- `L387: setInterval(()=>{const state=bridge()?.state?.(),active=state==='playing'&&!locks.size&&!document.hidden;trigger.hidden=state==='playing';const aim=cfg.aimReward&&document.getElementById('release-aim');if(aim)aim.hidden=!(ready&&active&&!window.releaseExtendedAim);active?gameplayStart():gameplayStop()},100);`
- `L410: document.addEventListener('click',event=>{const trigger=event.target.closest?.('button,a,[role="button"]');if(trigger)addWebsiteToNativeAbout(trigger)},true);`
- `L461: const state=()=>window.QPL?.bridge?.state?.()||'menu';`
- `L614: let state='menu',last=performance.now(),elapsed=0,serveTimer=.7,mode='ai',difficulty=1,seriesIndex=0,chaos=false,sudden=false,goalPauseTimer=0,goalPending=null;`
- `L687: available: () => state === 'playing' && mode !== 'pvp' && p2.score >= 3 &&`
- `L707: function endMatch(winner){state='gameover';saveRecords();window.__neonResultWinner=winner;renderNeonResult(winner)}`
- `L766: function resetAttract(){attract.left.y=H/2-attract.left.h/2;attract.right.y=H/2-attract.right.h/2;attract.left.vy=attract.right.vy=0;attract.ball.x=W/2;attract.ball.y=H/2;attract.ball.vx=(Math.random()<.5?-1:1)*rnd(330,430);attract.ball.vy=rnd(-230,230)}`
- `L773: function update(dt){if(state==='between'){`
- `L791: state='playing';serve(pipelineBetweenScorer==='p1'?-1:1);`
- `L852: if(state==='menu')neonLabel('#startBtn',neonCopy(11));`
**Gameplay tuning signals**
- `L25: if(base.getItem(prefix+'removed.'+key)==='1')return null;`
- `L36: base.removeItem(prefix+key);base.setItem(prefix+'removed.'+key,'1');`
- `L46: const challengeOffset={alien_threat:0,crystal_xplorer:3,domination_wars:6,neon_pong:9,reef_runner:12,snowball_avalanche:15};`
- `L48: if(!Object.hasOwn(challengeOffset,id)||!Number.isInteger(index)||index<0||index>2)throw new Error('Unknown progress challenge');`
- `L52: const goal=config.goals[index],values=config.challengeThresholds?.[index]||[goal,Math.ceil(goal*1.5),goal*2];`
- `L54: if(metricIndex===undefined||values.length!==3||!values.every(Number.isFinite))throw new Error('Invalid progress criteria');`
- `L56: const text=metricIndex===2?new Intl.NumberFormat(code,{style:'percent',maximumFractionDigits:2}).format(value/100):new Intl.NumberFormat(code).format(value);`
- `L62: const progressMetricIndex={alien_threat:0,atomic_raid:0,kombo_blocks:0,skate_or_die:0,snowball_avalanche:0,space_raid_2093:0,crystal_xplorer:1,domination_wars:2,'hipódromo_estelar':3,idle_trader:4,neon_pong:5,reef_runner:6,salve_os_gatinhos:7,survive_ninja_mayhem:8};`
- `L66: const code=locale(),number=index===2?new Intl.NumberFormat(code,{style:'percent',maximumFractionDigits:2}).format(value/100):new Intl.NumberFormat(code).format(value);`
- `L100: const platformLocale=(target==='playgama'?playgama()?.platform?.language:null)||yandex?.environment?.i18n?.lang||window.GamePix?.lang?.();`
- `L238: if(target==='gamedistribution_br'){if(!/^[a-f0-9]{32}$/i.test(cfg.gameId||''))return;window.GD_OPTIONS={gameId:cfg.gameId,onEvent:e=>{if(e.name==='SDK_READY')ready=true;if(e.name==='SDK_GAME_PAUSE')sdkPause(true);if(e.name==='SDK_GAME_START'||e.name==='SDK_ERROR')sdkPause(false)}}}`
- `L266: const timer=setTimeout(()=>finish(false),90000);sdk.on(event,onState);`
- `L283: function happyMoment(){if(!ready||!loaded)return;try{if(target==='poki')PokiSDK.happyTime?.(0.7);if(target==='crazygames')CrazyGames.SDK.game.happytime();if(target==='gamepix')GamePix.happyMoment()}catch{}}`
- `L308: if(cfg.steam){const a=document.createElement('a');a.href=cfg.steam;a.target='_blank';a.rel='noopener noreferrer';a.textContent=copy()[2];d.append(a)}`
- `L382: setInterval(()=>{button.hidden=!(ready&&!locks.size&&!document.hidden&&nativeReward.available());localizeReward(button,nativeReward)},200);`
- `L387: setInterval(()=>{const state=bridge()?.state?.(),active=state==='playing'&&!locks.size&&!document.hidden;trigger.hidden=state==='playing';const aim=cfg.aimReward&&document.getElementById('release-aim');if(aim)aim.hidden=!(ready&&active&&!window.releaseExtendedAim);active?gameplayStart():gameplayStop()},100);`
- `L405: const row=document.createElement('p');row.dataset.brandWebsiteRow='';row.style.cssText='display:block;margin:1em 0 0;padding-top:.65em;border-top:1px solid currentColor';`
- `L422: const num=new Intl.NumberFormat(locale,{maximumFractionDigits:2});`
- `L433: const row=document.createElement('div');row.className='ppg-record record';row.style.cssText='display:grid;grid-template-columns:2.5em minmax(0,1fr);gap:8px';section.append(row);`
- `L435: const content=document.createElement('span');content.style.cssText='min-width:0;overflow-wrap:anywhere';row.append(content);`
- `L456: const cfg={"id":"neon_pong","accent":"#ff55c8","primary":"#startBtn","goals":[1800,6500,16000],"metric":"skill","unit":"pontos técnicos","nativeProgress":false};`
- `L458: const events=[],errors=[],frames=new Float64Array(600);let frameIndex=0,frameCount=0,lastFrame=0,firstInput=null,lastState='',lastSnapshot=null;`
- `L463: function error(e){const message=String(e?.reason?.message||e?.error?.message||e?.message||e?.reason||e);if(errors.length<60)errors.push({message,ms:performance.now()-started});record('error',{message})}`
- `L466: if(diagnostic){const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=callback=>raf(t=>{if(t!==lastFrame){if(lastFrame){frames[frameIndex++%600]=t-lastFrame;frameCount++}lastFrame=t}callback(t)})}`
- `L467: function stats(){const a=Array.from(frames).slice(0,Math.min(frameCount,600)).sort((a,b)=>a-b),mean=a.reduce((n,x)=>n+x,0)/(a.length||1);return{samples:a.length,fps:mean?1000/mean:null,meanMs:mean,p95Ms:a[Math.floor((a.length-1)*.95)]??null,p99Ms:a[Math.floor((a.length-1)*.99)]??null}}`
- `L500: const silentParam=()=>({value:0,setValueAtTime(){return this},linearRampToValueAtTime(){return this},exponentialRampToValueAtTime(){return this},setTargetAtTime(){return this},cancelScheduledValues(){return this},cancelAndHoldAtTime(){return this}});`
- `L606: window.addEventListener('error',e=>{console.error('Neon Pong runtime error:',e.error||e.message);const ov=document.querySelector('#overlay');if(ov&&document.querySelector('#overlayTitle')){document.querySelector('#overlayTitle').textContent=neonEvent(36);document.querySelector('#overlayText').textContent=neonEvent(37);ov.classList.remove('hidden')}});`
- `L610: const W=960,H=540,WIN=10,BASE=400,MAX=965,BASE_H=122;`

### `psycho_worms.html`
**Control flow signals**
- `L9677: input.addEventListener("keydown", (e) => {`
- `L10290: function startRun() {`
- `L11349: function resetGrowth(s) {`
- `L11795: function resetNameBag() {`
- `L11916: function resetNames() {`
- `L12439: function resetReplay() {`
- `L12594: const state = {`
- `L12756: function startStage(n, score) {`
- `L13808: function startBanquet() {`
- `L14343: function showStartupSplash(returning = false) {`
- `L14437: el.addEventListener("click", (e) => {`
- `L14532: function resumeGameplay() {`
**Gameplay tuning signals**
- `L9341: MINIMAP_W = 176,`
- `L9342: MINIMAP_H = 110,`
- `L9385: let saveTimer = 0;`
- `L9388: if (!saveTimer) saveTimer = setTimeout(flushSaves, 500);`
- `L9392: saveTimer = 0;`
- `L9402: // v1.0.0: RNG decorativo independente de spawns, roubo, IA, drop e economia.`
- `L9411: // Psycho Worms v1.0.2: velocidade neutra igual para jogador, bots, elos e chefes.`
- `L9412: const NORMAL_SPEED = 142,`
- `L9414: MAX_SPEED_DECAY = 0.15;`
- `L9416: return Math.max(0, Math.log10(Math.max(10, Number.isFinite(score) ? score : 10) / 10));`
- `L9421: (1 - Math.min(MAX_SPEED_DECAY, metamorphosisProgress(score) * METAMORPHOSIS_SLOWDOWN))`
- `L9426: maxBots: 15,`
- `L9427: maxLinks: 2,`
- `L9436: return score <= 200 ? 1 : score <= 1000 ? 0.9 : score <= 5000 ? 0.8 : 0.75;`
- `L9439: return Math.max(50, Math.floor(score * 0.03));`
- `L9563: bestCombo: 0,`
- `L9564: bestScore: 96,`
- `L9620: playerProfile.counts[sanitizeName(k)] = Math.max(1, Math.floor(v));`
- `L9661: enemyNames[0] = currentPlayerName;`
- `L9771: task: "Alcance um combo de 4 roubos",`
- `L9781: task: "Alcance 1.000 pontos",`
- `L9846: task: "3 fichas sazonais · " + x.window,`
- `L9855: score: 96,`
- `L9868: if (Number.isSafeInteger(p.score) && p.score >= 17) journey.score = p.score;`
- `L9888: return { level: n, xp: left, next: 100 + (n - 1) * 40 };`
- `L9895: unlockToasts.push({ text: "⭐ Jornada nível " + journeyLevel().level, until: clock + 5 });`
- `L9921: { metric: "seconds", goal: 120, label: "Jogue 2 minutos (tempo ativo)" },`
- `L9922: { metric: "combo", goal: 3, label: "Alcance combo de 3 roubos" },`

### `reef_runner.html`
**Control flow signals**
- `L224: function sdkPause(on){sdkLock=on;on?lock('sdk'):unlock('sdk')}`
- `L263: const onState=state=>{const value=typeof state==='string'?state:state?.state;if(value==='rewarded')granted=true;if(value==='closed'||value==='failed')finish(value==='closed'&&(!reward||granted))};`
- `L385: setInterval(()=>{const state=bridge()?.state?.(),active=state==='playing'&&!locks.size&&!document.hidden;trigger.hidden=state==='playing';const aim=cfg.aimReward&&document.getElementById('release-aim');if(aim)aim.hidden=!(ready&&active&&!window.releaseExtendedAim);active?gameplayStart():gameplayStop()},100);`
- `L408: document.addEventListener('click',event=>{const trigger=event.target.closest?.('button,a,[role="button"]');if(trigger)addWebsiteToNativeAbout(trigger)},true);`
- `L459: const state=()=>window.QPL?.bridge?.state?.()||'menu';`
- `L615: modal.addEventListener('click',e=>{if(e.target===modal||e.target.closest('.close'))closeModal()});`
- `L654: function unlockAudio(){if(PREVIEW)return;initAudio();if(AC.state==='suspended')AC.resume()}`
- `L686: function startMusic(){if(window.GAME_PIPELINE?.simulating)return;`
- `L709: addEventListener('pointerdown',unlockAudio,{once:true});`
- `L710: addEventListener('keydown',unlockAudio,{once:true});`
- `L884: function reset(){`
- `L897: function start(){reefLastEndKind=null;reefLastEndRecord=false;`
**Gameplay tuning signals**
- `L23: if(base.getItem(prefix+'removed.'+key)==='1')return null;`
- `L34: base.removeItem(prefix+key);base.setItem(prefix+'removed.'+key,'1');`
- `L44: const challengeOffset={alien_threat:0,crystal_xplorer:3,domination_wars:6,neon_pong:9,reef_runner:12,snowball_avalanche:15};`
- `L46: if(!Object.hasOwn(challengeOffset,id)||!Number.isInteger(index)||index<0||index>2)throw new Error('Unknown progress challenge');`
- `L50: const goal=config.goals[index],values=config.challengeThresholds?.[index]||[goal,Math.ceil(goal*1.5),goal*2];`
- `L52: if(metricIndex===undefined||values.length!==3||!values.every(Number.isFinite))throw new Error('Invalid progress criteria');`
- `L54: const text=metricIndex===2?new Intl.NumberFormat(code,{style:'percent',maximumFractionDigits:2}).format(value/100):new Intl.NumberFormat(code).format(value);`
- `L60: const progressMetricIndex={alien_threat:0,atomic_raid:0,kombo_blocks:0,skate_or_die:0,snowball_avalanche:0,space_raid_2093:0,crystal_xplorer:1,domination_wars:2,'hipódromo_estelar':3,idle_trader:4,neon_pong:5,reef_runner:6,salve_os_gatinhos:7,survive_ninja_mayhem:8};`
- `L64: const code=locale(),number=index===2?new Intl.NumberFormat(code,{style:'percent',maximumFractionDigits:2}).format(value/100):new Intl.NumberFormat(code).format(value);`
- `L98: const platformLocale=(target==='playgama'?playgama()?.platform?.language:null)||yandex?.environment?.i18n?.lang||window.GamePix?.lang?.();`
- `L236: if(target==='gamedistribution_br'){if(!/^[a-f0-9]{32}$/i.test(cfg.gameId||''))return;window.GD_OPTIONS={gameId:cfg.gameId,onEvent:e=>{if(e.name==='SDK_READY')ready=true;if(e.name==='SDK_GAME_PAUSE')sdkPause(true);if(e.name==='SDK_GAME_START'||e.name==='SDK_ERROR')sdkPause(false)}}}`
- `L264: const timer=setTimeout(()=>finish(false),90000);sdk.on(event,onState);`
- `L281: function happyMoment(){if(!ready||!loaded)return;try{if(target==='poki')PokiSDK.happyTime?.(0.7);if(target==='crazygames')CrazyGames.SDK.game.happytime();if(target==='gamepix')GamePix.happyMoment()}catch{}}`
- `L306: if(cfg.steam){const a=document.createElement('a');a.href=cfg.steam;a.target='_blank';a.rel='noopener noreferrer';a.textContent=copy()[2];d.append(a)}`
- `L380: setInterval(()=>{button.hidden=!(ready&&!locks.size&&!document.hidden&&nativeReward.available());localizeReward(button,nativeReward)},200);`
- `L385: setInterval(()=>{const state=bridge()?.state?.(),active=state==='playing'&&!locks.size&&!document.hidden;trigger.hidden=state==='playing';const aim=cfg.aimReward&&document.getElementById('release-aim');if(aim)aim.hidden=!(ready&&active&&!window.releaseExtendedAim);active?gameplayStart():gameplayStop()},100);`
- `L403: const row=document.createElement('p');row.dataset.brandWebsiteRow='';row.style.cssText='display:block;margin:1em 0 0;padding-top:.65em;border-top:1px solid currentColor';`
- `L420: const num=new Intl.NumberFormat(locale,{maximumFractionDigits:2});`
- `L431: const row=document.createElement('div');row.className='ppg-record record';row.style.cssText='display:grid;grid-template-columns:2.5em minmax(0,1fr);gap:8px';section.append(row);`
- `L433: const content=document.createElement('span');content.style.cssText='min-width:0;overflow-wrap:anywhere';row.append(content);`
- `L454: const cfg={"id":"reef_runner","accent":"#55e6da","primary":"#playBtn","goals":[1,5,12],"metric":"score","unit":"passagens","nativeProgress":false};`
- `L456: const events=[],errors=[],frames=new Float64Array(600);let frameIndex=0,frameCount=0,lastFrame=0,firstInput=null,lastState='',lastSnapshot=null;`
- `L461: function error(e){const message=String(e?.reason?.message||e?.error?.message||e?.message||e?.reason||e);if(errors.length<60)errors.push({message,ms:performance.now()-started});record('error',{message})}`
- `L464: if(diagnostic){const raf=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=callback=>raf(t=>{if(t!==lastFrame){if(lastFrame){frames[frameIndex++%600]=t-lastFrame;frameCount++}lastFrame=t}callback(t)})}`
- `L465: function stats(){const a=Array.from(frames).slice(0,Math.min(frameCount,600)).sort((a,b)=>a-b),mean=a.reduce((n,x)=>n+x,0)/(a.length||1);return{samples:a.length,fps:mean?1000/mean:null,meanMs:mean,p95Ms:a[Math.floor((a.length-1)*.95)]??null,p99Ms:a[Math.floor((a.length-1)*.99)]??null}}`
- `L485: const silentParam=()=>({value:0,setValueAtTime(){return this},linearRampToValueAtTime(){return this},exponentialRampToValueAtTime(){return this},setTargetAtTime(){return this},cancelScheduledValues(){return this},cancelAndHoldAtTime(){return this}});`
- `L558: const STATS='ppg_minigames_stats_v1';`
- `L571: let reefClockFormat=new Intl.NumberFormat(reefSettingsLocale,{minimumIntegerDigits:2,useGrouping:false});`

### `rift_run.html`
**Control flow signals**
- `L564: let gameState = 'PLAYING'; // PLAYING | DYING | DESTROYED | BREACHED | VICTORY`
- `L676: if (audioContext.state === 'suspended') {`
- `L687: if (isChargingShot && player.alive && gameState === 'PLAYING') {`
- `L856: const hz = (42 + logNorm * 44 + stutter) * (gameState === 'DYING' ? 0.6 : 1.0);`
- `L857: const active = soundEnabled && (gameState === 'PLAYING' || gameState === 'DYING') && player.alive;`
- `L1156: function portalStartRun() {`
- `L1183: function portalPauseTime() {`
- `L1188: function portalResumeTime() {`
- `L1189: if (!PREVIEW && !paused && (gameState === 'PLAYING' || gameState === 'DYING') && !portalSegmentStart) portalSegmentStart = performance.now();`
- `L1253: function setPaused(next) {`
- `L1255: if (paused === next || (!player.alive && gameState === 'DESTROYED')) return;`
- `L1584: function resetEnemyShip(ship, slot = 0, forceFar = false) {`
**Gameplay tuning signals**
- `L229: const PREVIEW = new URLSearchParams(location.search).get('preview') === '1';`
- `L232: const PORTAL_STATS_KEY = 'ppg_minigames_stats_v1';`
- `L270: const SPEED_TIERS = [900, 1250, 1650, 2100, 2650, 3250, 3950];`
- `L271: const MIN_CRUISE_SPEED = SPEED_TIERS[0];`
- `L272: const MAX_CRUISE_SPEED = SPEED_TIERS[SPEED_TIERS.length - 1];`
- `L273: let cruiseSpeed = SPEED_TIERS[3];`
- `L284: ghostShield: 100, // Lagging Ghost Health Bar`
- `L286: deathTimer: 0,`
- `L287: deathMaxTimer: 2.8,`
- `L302: const MAX_VISIBLE_THREAT_Z = 14500;`
- `L303: const AUTO_AIM_MIN_Z = 0.5;`
- `L309: const AUTO_AIM_CONE_DIST_THRESHOLD = 0.45; // Max normalized offset from flight lead`
- `L312: const MIN_CHARGE_TIME = 0.05;`
- `L315: let shotChargeTimer = 0;`
- `L317: let laserChargeLevel = 1; // 1 (Tap), 2 (Medium), 3 (Overcharge)`
- `L323: const DAMAGE_TRAIL_PARTICLE_COUNT = 240;`
- `L324: const ENEMY_BOLT_COUNT = 72;`
- `L325: const ENEMY_BOLT_HIT_Z = 12;`
- `L326: const ENEMY_BOLT_DESPAWN_Z = -220;`
- `L330: let combatShieldTimer = 0;`
- `L331: let combatShieldRechargeTimer = 0;`
- `L334: let fireCooldownTimer = 0;`
- `L336: let damageCooldown = 0;`
- `L338: let damageVignette = 0;`
- `L339: let damageShake = 0;`
- `L340: let damageEmissionAccumulator = 0;`
- `L341: let damageAlarmTimer = 0;`
- `L342: let damageAlarmVisualPulse = 0;`

### `salve_os_gatinhos.html`
**Control flow signals**
- `L115: let state = 'menu';`
- `L324: if (ac.state === 'suspended') ac.resume().catch(() => {});`
- `L406: function startBGM() {`
- `L458: function reset() {`
- `L489: state = 'play';`
- `L512: function gameOver() {`
- `L514: state = 'over';`
- `L657: function resetInput() {`
- `L672: const cameraIntent = state === 'play' ? (deadZoneDelta * .014 + player.vx * .0058) : 0;`
- `L1548: canvas.addEventListener('pointermove',e=>{ if(e.pointerType==='mouse') setMouseTarget(e); });`
- `L1549: canvas.addEventListener('pointerdown',e=>{ if(e.pointerType==='mouse'){ setMouseTarget(e); audioInit(); } });`
- `L1550: canvas.addEventListener('pointerleave',e=>{ if(state!=='play') return; const r=canvas.getBoundingClientRect(); const localX=(e.clientX-r.left)*W/r.width; mouseTargetX=localX < W/2 ? -W*.35 : W*1.35; });`
**Gameplay tuning signals**
- `L61: maxLives: 3,`
- `L62: maxCombo: 15,`
- `L63: difficultySeconds: 150,`
- `L64: difficultyGrace: 9,`
- `L67: maxParticles: 500,`
- `L68: maxSmoke: 94,`
- `L69: maxCatFallSpeed: 430,`
- `L70: maxCatSideSpeed: 132,`
- `L71: cameraMaxOffset: 10,`
- `L72: qualityTargetMs: 18.8`
- `L100: bestScore: 0, bestRescues: 0, bestCombo: 1, bestPerfect: 0, plays: 0,`
- `L101: coins: 0, totalCoins: 0, highestLevel: 1, collectibles: [],`
- `L102: upgrades: { width: 0, acceleration: 0, magnet: 0, insurance: 0 },`
- `L104: steamStats: { catsSaved: 0, perfects: 0, odditiesCaught: 0, levelsReached: 1 }`
- `L106: meta = { bestScore: 0, bestRescues: 0, bestCombo: 1, bestPerfect: 0, plays: 0,`
- `L107: coins: 0, totalCoins: 0, highestLevel: 1, collectibles: [],`
- `L108: upgrades: { width: 0, acceleration: 0, magnet: 0, insurance: 0 },`
- `L110: steamStats: { catsSaved: 0, perfects: 0, odditiesCaught: 0, levelsReached: 1 }, ...meta };`
- `L111: meta.upgrades = { width:0, acceleration:0, magnet:0, insurance:0, ...(meta.upgrades||{}) };`
- `L113: meta.steamStats = { catsSaved:0, perfects:0, odditiesCaught:0, levelsReached:1, ...(meta.steamStats||{}) };`
- `L116: let score = 0;`
- `L118: let combo = 1;`
- `L119: let maxCombo = 1;`
- `L123: let spawnTimer = 1.5;`
- `L124: let sceneCheckTimer = 2.8;`
- `L129: let currentPhase = 0;`
- `L130: let level = 1;`
- `L131: let levelProgress = 0;`

### `skate_or_die.html`
**Control flow signals**
- `L1050: if (this.audioCtx && this.audioCtx.state === 'running') {`
- `L1055: if (this.audioCtx && this.audioCtx.state === 'suspended') {`
- `L1675: document.addEventListener('keydown', this.handleKeyDown.bind(this));`
- `L1688: button.addEventListener('touchstart', (e) => {`
- `L1702: button.addEventListener('touchend', (e) => {`
- `L2084: const gameState = new GameState();`
- `L2105: document.addEventListener('keydown', this.handleNavigation.bind(this));`
- `L2108: document.getElementById('play-button').addEventListener('click', () => controls.start());`
- `L2110: btn.addEventListener('click', () => {`
- `L2118: document.getElementById('restart-button').addEventListener('click', () => controls.start());`
- `L2119: document.getElementById('back-to-menu-button').addEventListener('click', () => controls.returnToMenu());`
- `L2122: document.getElementById('resume-button').addEventListener('click', () => controls.togglePause());`
**Gameplay tuning signals**
- `L955: ObstacleType[ObstacleType["ButcherKnife"] = 0] = "ButcherKnife";`
- `L956: ObstacleType[ObstacleType["Kukri"] = 1] = "Kukri";`
- `L957: ObstacleType[ObstacleType["TrenchKnife"] = 2] = "TrenchKnife";`
- `L958: ObstacleType[ObstacleType["ThrowingKnife"] = 3] = "ThrowingKnife";`
- `L959: ObstacleType[ObstacleType["Kunai"] = 4] = "Kunai";`
- `L960: ObstacleType[ObstacleType["DaggerSwarm"] = 5] = "DaggerSwarm";`
- `L966: PowerUpType[PowerUpType["Speed"] = 1] = "Speed";`
- `L976: const GRAVITY = 0.8;`
- `L979: const FAST_FALL_VELOCITY = 25;`
- `L988: const COMBO_TIMEOUT = 180; // 3 seconds`
- `L1013: compressor.threshold.value = -18;`
- `L1487: this.bgmInterval = window.setTimeout(tick, stepDuration * 1000);`
- `L1539: return savedScore ? parseInt(savedScore, 10) : 0;`
- `L1572: totalScore: 0,`
- `L1576: obstaclesHit: 0,`
- `L1618: this.statsKey = 'ppg_minigames_stats_v1';`
- `L1635: getStats() { const all = this.read(this.statsKey, {}); return all[this.gameId] || { starts: 0, totalSeconds: 0, longestStreak: 0, currentStreak: 0, lastDay: null, lastStarted: null, lastPlayed: null, bestScore: 0 }; }`
- `L1647: st.longestStreak = Math.max(st.longestStreak || 0, st.currentStreak || 1);`
- `L1656: markScore(score) { const st = this.getStats(); st.bestScore = Math.max(st.bestScore || 0, Math.floor(score)); st.lastPlayed = Date.now(); this.saveStats(st); }`
- `L1659: const delta = Math.max(0, (now - this.lastTick) / 1000);`
- `L1665: installLifecycle() { setInterval(() => this.flushTime(), 5000); addEventListener('pagehide', () => this.flushTime()); document.addEventListener('visibilitychange', () => { this.flushTime(); if (!document.hidden)`
- `L1850: this.score = 0;`
- `L1851: this.hiScore = 0;`
- `L1854: this.gameSpeed = 8;`
- `L1855: this.baseSpeed = 8;`
- `L1856: this.speedMultiplier = 1;`
- `L1857: this.playerSpeedModifier = 1.0;`
- `L1860: this.invincibleTimer = 0;`

### `snowball_avalanche.html`
**Control flow signals**
- `L219: function resumeAudio(){let ctx=ensureAudio();if(!ctx)return Promise.resolve(null);if(ctx.state==='running')return Promise.resolve(ctx);if(audioResumePromise)return audioResumePromise;audioResumePromise=ctx.resume().catch(()=>null).then(()=>{audioResumePromise=null;return ctx.state==='running'?ctx:null});return audioResumePromise}`
- `L221: function startCue(){if(!cfg.sound)return;duckMusic(.42,.52);tone(392,.055,'square',.055,'sfx',0);tone(523.25,.08,'square',.075,'sfx',.08);tone(659.25,.09,'square',.083,'sfx',.17);tone(783.99,.16,'square',.09,'sfx',.28);tone(130.81,.28,'triangle',.05,'sfx',.28)}`
- `L224: function beginRunAudio(withCue=true){if(!cfg.sound)return;let token=++runAudioToken,ctx=ensureAudio();if(!ctx)return;resumeAudio().then(ok=>{if(!ok||token!==runAudioToken||state!=='play'||!cfg.sound)return;if(withCue)startCue();setTimeout(()=>{if(token===runAudioToken&&state==='play'&&cfg.sound)music()},withCue?430:0)})}`
- `L225: function unlockAudioFromGesture(){if(!cfg.sound)return;resumeAudio().then(ok=>{if(ok&&state==='play'&&!seqTimer)music(musicKind||'normal')})}`
- `L238: function music(kind='normal'){if(seqTimer){clearTimeout(seqTimer);seqTimer=null}let token=++musicToken;if(kind==='off'||!cfg.sound)return;musicKind=kind;musicStep=0;let ctx=ensureAudio();if(!ctx)return;if(ctx.state==='running')scheduleMusic(token);else resumeAudio().then(ok=>{if(ok&&token===musicToken&&cfg.sound&&state==='play')scheduleMusic(token)})}`
- `L241: let input={x:0,y:1,keys:{},jump:false,trick:false,gpj:false,gpp:false},state='menu',world=[],snow=[],fx=[],trail=[],marks=[],santa=null,ufo=null,beast=null,deathCrash=null,nextSanta=210,nextUfo=95,mode='survival',time=0,dist=0,score=0,style=0,gates=0,miss=0,cam=0,shake=0,buried=0,life=100,timeLimit=60,terrainNotice=0;`
- `L300: addEventListener('keydown',e=>{input.keys[e.code]=true;if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Space'].includes(e.code))e.preventDefault();if(e.code==='Escape')pause();if(e.code==='F2'&&state==='play')reset(mode);if(e.code==='KeyH')$('#hud').classList.toggle('hidden')});addEventListener('keyup',e=>input.keys[e.code]=false);`
- `L301: cv.addEventListener('mousemove',e=>{if(state!=='play')return;let r=cv.getBoundingClientRect(),sx=(e.clientX-r.left)/r.width*W,sy=(e.clientY-r.top)/r.height*H,m=screenToWorld(sx,sy);input.x=clamp((m.x-p.x)/92,-1,1);input.y=clamp((m.y-p.y)/115,-1,1);pointerSteerUntil=performance.now()+320});cv.oncontextmenu=e=>e.preventDefault();`
- `L395: function pause(){if(state==='play'){state='pause';show('#pauseScreen');updateModeHud();music('off')}else if(state==='pause'){state='play';$$('.screen').forEach(x=>x.classList.add('hidden'));updateModeHud();music()}}`
- `L396: function finish(reason='life'){if(state==='over'||state==='ending')return;fadeToGameOver(reason)}`
**Gameplay tuning signals**
- `L107: const IS_MOBILE=matchMedia('(pointer: coarse)').matches,MIN_ZOOM=IS_MOBILE?.32:.34,MAX_ZOOM=1,MAX_RADIUS=600,DEBUG_CAMERA=false,MAX_SPAWN_PER_UPDATE=IS_MOBILE?4:7,MAX_ENTITIES=IS_MOBILE?125:170,MAX_PARTICLES=IS_MOBILE?280:450,MAX_MARKS=IS_MOBILE?220:350,MAX_TRAIL=500;`
- `L108: const camera={x:W/2,y:H/2,zoom:1,targetZoom:1,impactZoom:1,growthZoom:1,lookAheadX:0,offsetY:30,finalZoom:1,bounds:null};`
- `L109: const CHUNK_WIDTH=720,CHUNK_HEIGHT=620,MAX_CHUNKS_GENERATED_PER_UPDATE=IS_MOBILE?1:2,REBASE_DISTANCE=50000,WORLD_SEED=0x5a17c9d3;`
- `L112: const deluxe={weather:'clear',weatherStrength:0,targetWeatherStrength:0,lastBiome:'alpine',combo:0,comboTimer:0,bestCombo:0,variety:new Set(),districtScore:0,eventBonus:0,wind:0,oneShotBiome:true};`
- `L117: function updateCombo(type,value){deluxe.combo=Math.min(99,deluxe.combo+1);deluxe.comboTimer=2.8;deluxe.bestCombo=Math.max(deluxe.bestCombo,deluxe.combo);deluxe.variety.add(type);let varietyBonus=Math.min(2.5,1+deluxe.variety.size*.08),multi=1+Math.min(3,deluxe.combo*.035);return Math.round(value*varietyBonus*multi)}`
- `L132: if(b==='frozen')return r<.24?'penguin':r<.37?'bear':r<.43?'yeti':r<.54?'rock':r<.65?'snowman':r<.74?'iceRink':r<.82?'eskimoVillage':r<.90?'dogSledHunter':r<.97?'snowPlow':'waterTower';`
- `L133: if(b==='industrial')return r<.13?'warehouse':r<.24?'factory':r<.33?'garage':r<.42?'parking':r<.50?'train':r<.57?'maintenance':r<.64?'snowPlow':r<.71?'fireTruck':r<.77?'snowmobile':r<.84?'waterTower':r<.90?'billboard':r<.96?'powerPlant':r<.985?'villager':'monsterTruck';`
- `L139: const STRUCTURE_COMBO_WINDOW=2.2;let structureCombo={count:0,lastAt:-99,expires:0,mult:1,best:0,lastTier:0};`
- `L150: function featureEntity(chunk,type,x,y,extra={}){let st=OBJECT_STATS[type]||[10,10];return pushChunkEntity(chunk,{type,x,y,w:st[0]*1.2,h:st[0],size:st[0],value:st[1],variant:0,phase:0,hit:false,gone:false,chunkKey:chunk.key,biome:chunk.biome,material:materialFor(type),hp:1,maxHp:1,...extra})}`
- `L153: function makeRiverPoints(random,height=CHUNK_HEIGHT*1.18,turns=7){let pts=[],phase=random()*TAU,amp=35+random()*90,drift=(random()-.5)*60;for(let i=0;i<turns;i++){let t=i/(turns-1),yy=-height/2+t*height,xx=Math.sin(phase+t*(2.2+random()*2.2)*Math.PI)*amp+(t-.5)*drift;pts.push([xx,yy])}return pts}`
- `L165: function canOverrun(e){if(!e||e.terrainHazard||e.decorative)return false;let ballSpan=Math.max(p.r,p.targetR*.96)*2,objectSpan=Math.max(4,e.size||Math.max(e.w||0,e.h||0)*.5),need=overrunRequirement(e);return ballSpan>=objectSpan*need}`
- `L166: function overrunImpact(e){let beforeSpeed=p.speed,beforeMass=p.mass;bury(e);p.speed=Math.max(beforeSpeed,p.speed,p.speedPeak||0);p.speedPeak=Math.max(p.speedPeak||0,p.speed);p.vx*=.985;camera.impactZoom=Math.max(camera.impactZoom,.985);shake=Math.min(shake,Math.max(1.2,(e.size||8)*.035));return p.mass>beforeMass}`
- `L169: function clamp(v,a,b){return Math.max(a,Math.min(b,v))}function lerp(a,b,t){return a+(b-a)*clamp(t,0,1)}`
- `L170: function radiusFromMass(mass){let raw=Math.sqrt(Math.max(0,mass));if(raw<=80)return raw;if(raw<=160)return 80+(raw-80)*.7;return Math.min(MAX_RADIUS,136+(raw-160)*.45)}`
- `L171: function calculateTargetZoom(r){let z;if(r<=40)z=1;else if(r<=75)z=lerp(1,.9,(r-40)/35);else if(r<=130)z=lerp(.9,.79,(r-75)/55);else if(r<=180)z=lerp(.79,.70,(r-130)/50);else if(r<=300)z=lerp(.70,.58,(r-180)/120);else if(r<=450)z=lerp(.58,.46,(r-300)/150);else z=lerp(.46,IS_MOBILE?.35:.37,(r-450)/150);return clamp(z,MIN_ZOOM,MAX_ZOOM)}`
- `L175: function getTargetEntityCount(){let factor=1/(camera.zoom*camera.zoom),raw=46*DIFF[cfg.dif].density*Math.min(2.8,factor);return clamp(Math.round(raw),40,MAX_ENTITIES)}`
- `L206: const PREVIEW=new URLSearchParams(location.search).get('preview')==='1',GAME_ID='snowball_avalanche',SHARED_STATS='ppg_minigames_stats_v1';let statActive=false,statLast=performance.now();`
- `L210: function flushShared(){if(PREVIEW||!statActive)return;let now=performance.now(),delta=Math.min(10,Math.max(0,(now-statLast)/1000));statLast=now;if(delta<.05)return;let all=sharedRead(),s=all[GAME_ID]||{};s.totalSeconds=(s.totalSeconds||0)+delta;all[GAME_ID]=s;sharedWrite(all)}`
- `L215: let ac,seqTimer=null,musicToken=0,musicStep=0,musicKind='normal',noiseBuffer=null,windBuffer=null,crowdAudioTimer=0,windAudioTimer=0,bgmBus=null,bgmTone=null,sfxBus=null,masterBus=null,masterComp=null,audioResumePromise=null,runAudioToken=0,musicRecoveryCooldown=0,lastMusicBeat=0;const MUSIC_GAIN=2.52;`
- `L218: function duckMusic(amount=.58,duration=.34){let ctx=ensureAudio();if(!ctx||!bgmBus)return;let now=ctx.currentTime,target=Math.max(.24,Math.min(1.06,amount));bgmBus.gain.cancelScheduledValues(now);bgmBus.gain.setTargetAtTime(target,now,.025);bgmBus.gain.setTargetAtTime(1.06,now+Math.max(.08,duration),.08)}`
- `L238: function music(kind='normal'){if(seqTimer){clearTimeout(seqTimer);seqTimer=null}let token=++musicToken;if(kind==='off'||!cfg.sound)return;musicKind=kind;musicStep=0;let ctx=ensureAudio();if(!ctx)return;if(ctx.state==='running')scheduleMusic(token);else resumeAudio().then(ok=>{if(ok&&token===musicToken&&cfg.sound&&state==='play')scheduleMusic(token)})}`
- `L239: const DIFF={easy:{base:126,density:.78,beast:66,accel:.62,lifeLoss:.82},normal:{base:148,density:1,beast:79,accel:.82,lifeLoss:1},hard:{base:170,density:1.22,beast:94,accel:1.05,lifeLoss:1.18}};`
- `L241: let input={x:0,y:1,keys:{},jump:false,trick:false,gpj:false,gpp:false},state='menu',world=[],snow=[],fx=[],trail=[],marks=[],santa=null,ufo=null,beast=null,deathCrash=null,nextSanta=210,nextUfo=95,mode='survival',time=0,dist=0,score=0,style=0,gates=0,miss=0,cam=0,shake=0,buried=0,life=100,timeLimit=60,terrainNotice=0;`
- `L243: let p={x:320,y:220,vx:0,speed:0,speedPeak:0,r:9,targetR:9,mass:81,roll:0,boost:100,growthPulse:0,trailTick:0,heading:0,rollDir:1,bloodiness:0};`
- `L247: let sessionStats=freshSessionStats(),zenHudLast=-1,endFadeTimer=0;`
- `L248: function formatDuration(sec){sec=Math.max(0,Math.floor(sec||0));let m=Math.floor(sec/60),s=sec%60;return m+':'+String(s).padStart(2,'0')}`
- `L256: function msg(s){let e=$('#msg');e.textContent=s;e.style.opacity=1;e.classList.remove('signal');void e.offsetWidth;e.classList.add('signal');clearTimeout(e.t);e.t=setTimeout(()=>{e.style.opacity=0;e.classList.remove('signal')},1000)}`
- `L264: function spawnX(size=10){let b=camera.bounds||getCameraBounds(),m=Math.max(30,size*.75);return rnd(b.left+m,b.right-m)}`

### `sudoku.html`
**Control flow signals**
- `L645: input.addEventListener('click', () => paintFocus(row, col));`
- `L773: function startGame(level) {`
- `L798: function resetBoard() {`
**Gameplay tuning signals**
- `L633: input.maxLength = 1;`
- `L649: if ((col + 1) % 3 === 0 && col !== 8) input.classList.add('block-right');`
- `L650: if ((row + 1) % 3 === 0 && row !== 8) input.classList.add('block-bottom');`
- `L661: const blockRow = Math.floor(row / 3);`
- `L662: const blockCol = Math.floor(col / 3);`
- `L668: const sameBlock = Math.floor(r / 3) === blockRow && Math.floor(c / 3) === blockCol;`
- `L709: setTimeout(() => cell.classList.remove('valid-pop'), 190);`
- `L725: top5.push({ name: playerName, time: timeTaken, difficulty });`
- `L754: const min = String(Math.floor(player.time / 60)).padStart(2, '0');`
- `L780: document.getElementById('timer').textContent = '00:00';`
- `L781: timer = setInterval(updateTimer, 1000);`
- `L793: const minutes = String(Math.floor(timeElapsed / 60)).padStart(2, '0');`
- `L815: // Shuffle rows and columns within each 3x3 block`
- `L824: if (level === 'easy') cellsToRemove = 20;`
- `L825: else if (level === 'medium') cellsToRemove = 40;`
- `L826: else cellsToRemove = 60;`
- `L828: while (cellsToRemove > 0) {`

### `survive_ninja_mayhem.html`
**Control flow signals**
- `L469: function button(text,handler,cls=''){const b=el('button',cls,text);b.type='button';b.addEventListener('click',handler);return b}`
- `L474: function startGame(){const api=window.__SURVIVE_API;if(!api)return;runSeen=false;runSaved=false;applySettings();appState.panel=null;appState.screen='game';shell.hidden=true;window.__SURVIVE_MENU_BLOCK_KEYS=false;api.startGame();}`
- `L508: if(isSplash){shell.appendChild(el('div','survive-splash-label','✦ '+tr('start')+' ✦'));shell.addEventListener('click',skipSplash,{once:true});return}`
- `L528: const state=api.getState();if(state==='PLAY')runSeen=true;`
- `L529: if(runSeen&&!runSaved&&(state==='GAMEOVER'||state==='VICTORY')){`
**Gameplay tuning signals**
- `L66: ',t)),t!==-1)e=e.slice(0,t);else return'';return e}function Ae(e){if(lh===void 0)try{throw Error()}catch(e){var t=e.stack.trim().match(/\n( *(at )?)/);lh=t&&t[1]||'',uh=-1<e.stack.indexOf('`
- `L70: ');for(o=a=0;a<l.length&&!l[a].includes('DetermineComponentFrameRoot');)a++;for(;o<u.length&&!u[o].includes('DetermineComponentFrameRoot');)o++;if(a===l.length||o===u.length)for(a=l.length-1,o=u.length-1;1<=a&&0<=o&&l[a]!==u[o];)o--;for(;1<=a&&0<=o;a--,o--)if(l[a]!==u[o]){if(a!==1||o!==1)do if(a--,o--,0>o||l[a]!==u[o]){var d='`
- `L115: See this log for the ancestor stack trace.',r,o)})),!1}function tn(e,t,n){if(n||Zt('#text',t,!1))return!0;if(n='#text|'+t,Sg[n])return!1;Sg[n]=!0;var r=(n=ph)?$t(n,t):null;return n=n!==null&&r!==null?Yt(r,n,n.tag===6?null:{children:null}):'',/\S/.test(e)?console.error('In HTML, text nodes cannot be a child of <%s>.`
- `L148: <%s>{%s}</%s>',t,t,n,t,n))}function ca(e,t){var n=ta();n===null?sa(e,t):n.run(sa.bind(null,e,t))}function la(e,t){var n=C(e)||'Component';rx[n]||(rx[n]=!0,t=String(t),e.tag===3?console.error('Symbols are not valid as a React child.`
- `L174: ',e,t,n].slice(0),typeof e[0]=='string'?e.splice(0,1,eE+' '+e[0],tE,rE+r+rE,nE):e.splice(0,0,eE,tE,rE+r+rE,nE),e.unshift(console),r=iE.apply(console.error,e),r()}else console.error('%o`
- `L241: Please update the following components: %s',o)}0<r.size&&(o=h(r),console.error('Using UNSAFE_componentWillReceiveProps in strict mode is not recommended and may indicate bugs in your code. See https://react.dev/link/unsafe-component-lifecycles for details.`
- `L246: Please update the following components: %s',o)),0<a.size&&(o=h(a),console.error('Using UNSAFE_componentWillUpdate in strict mode is not recommended and may indicate bugs in your code. See https://react.dev/link/unsafe-component-lifecycles for details.`
- `L293: w-full max-w-3xl max-h-[92%] flex flex-col`
- `L442: else if(t.startsWith('NINJA MAYHEM · 15 FASES'))output='NINJA MAYHEM · 15 APOCALYPTIC STAGES';`
- `L491: const wrap=el('div');wrap.appendChild(el('h2','',tr('scores')));`
- `L493: const legacy=Math.max(0,Number(localStorage.getItem('survive_v12_hi')||0));`
- `L494: if(!runs.length&&legacy)runs=[{score:legacy,mode:'RUNNER',distance:0,date:'—'}];`
- `L498: runs.slice(0,10).forEach((run,i)=>{const r=el('div','survive-score-row');for(const text of [String(i+1),Number(run.score).toLocaleString(locale),Math.round(run.distance||0)+'m',run.mode==='WALKING'?tr('walking'):tr('runner')])r.appendChild(el('span','',text));top.appendChild(r)});`
- `L499: wrap.appendChild(top);wrap.appendChild(el('p','survive-small',tr('highscore')+': '+Math.max(legacy,...runs.map(x=>x.score||0)).toLocaleString(locale)));`
- `L506: const painted=locale==='pt-BR'&&matchMedia('(min-aspect-ratio: 4/3) and (min-width: 751px)').matches;`
- `L531: const run={score:api.getScore?.()||0,distance:api.getDistance?.()||0,mode:api.getMode?.()||'RUNNER',date:new Date().toISOString()};`
- `L533: best.push(run);best.sort((a,b)=>b.score-a.score);best=best.slice(0,10);`
- `L537: setInterval(()=>{if(appState.screen!=='game')applySettings();if(window.__SURVIVE_API&&appState.screen==='game'){ /* keep controls owned by original game */ }},1600);`
- `L552: const GAME_ID='survive_ninja_mayhem',KEY='ppg_minigames_stats_v1',preview=new URLSearchParams(location.search).get('preview')==='1';`
- `L555: function time(){const now=Date.now(),delta=Math.min(30,Math.max(0,(now-lastTick)/1000));lastTick=now;if(preview||document.hidden||delta<.2)return;const db=read(),s=db[GAME_ID]||{};s.totalSeconds=Math.round((s.totalSeconds||0)+delta);s.lastPlayed=now;db[GAME_ID]=s;write(db)}`
- `L556: if(preview){document.getElementById('quickplay-bar')?.remove()}else{start();setInterval(time,10000);addEventListener('pagehide',time);document.addEventListener('visibilitychange',time)}`

### `the_worm.html`
**Control flow signals**
- `L56: function restart(){if(paused)setPaused(false);if(typeof window.PPGGameRestart==='function'){window.PPGGameRestart();return}location.reload()}`
- `L83: const modal=document.getElementById('modal'),modalBody=document.getElementById('modalBody');function openModal(html){modalBody.innerHTML=html;modal.classList.add('open')}modal.addEventListener('click',e=>{if(e.target===modal||e.target.closest('.close'))modal.classList.remove('open')});`
- `L92: function reset(){score=0;scoreEl.textContent='0';lenEl.textContent='4';timerEl.textContent='00:00';dir={x:1,y:0};queued={x:1,y:0};worm=[{x:10,y:12},{x:9,y:12},{x:8,y:12},{x:7,y:12}];prev=worm.map(p=>({...p}));food=null;special=null;poison=null;particles=[];dead=false;shake=0;flash=0;moveMs=MODES[diffEl.value].ms;spawnFood();draw(0)}`
**Gameplay tuning signals**
- `L27: const qs=new URLSearchParams(location.search);if(qs.get('preview')==='1'||qs.has('preview'))return;`
- `L37: window.setTimeout=(fn,ms,...args)=>{if(typeof fn!=='function')return nativeSetTimeout(fn,ms,...args);const run=()=>{if(paused)return nativeSetTimeout(run,50);fn(...args)};return nativeSetTimeout(run,ms)};`
- `L80: const STATS='ppg_minigames_stats_v1',PREF='ppg_platform_prefs_v2',REC='ppg_records_v2_'+CFG.id;const read=(k,f)=>{try{return JSON.parse(localStorage.getItem(k))??f}catch{return f}},write=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};`
- `L89: let worm=[],prev=[],dir={x:1,y:0},queued={x:1,y:0},food=null,special=null,poison=null,particles=[],running=false,dead=false,score=0,startAt=0,lastMove=0,moveMs=140,shake=0,flash=0,demo=PREVIEW,demoTick=0;`
- `L90: const MODES={calm:{ms:175,wrap:true,poison:0,speedup:2.0},groove:{ms:140,wrap:false,poison:.045,speedup:2.4},frenzy:{ms:105,wrap:false,poison:.085,speedup:2.9}};`
- `L92: function reset(){score=0;scoreEl.textContent='0';lenEl.textContent='4';timerEl.textContent='00:00';dir={x:1,y:0};queued={x:1,y:0};worm=[{x:10,y:12},{x:9,y:12},{x:8,y:12},{x:7,y:12}];prev=worm.map(p=>({...p}));food=null;special=null;poison=null;particles=[];dead=false;shake=0;flash=0;moveMs=MODES[diffEl.value].ms;spawnFood();draw(0)}`
- `L94: function formatTime(sec){sec=Math.max(0,Math.floor(sec||0));return '${String(Math.floor(sec/60)).padStart(2,'0')}:${String(sec%60).padStart(2,'0')}'}`
- `L95: function burst(x,y,color,count=18){for(let i=0;i<count;i++){let a=Math.random()*Math.PI*2,sp=50+Math.random()*160;particles.push({x:(x+.5)*C,y:(y+.5)*C,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,life:.35+Math.random()*.5,size:2+Math.random()*5,color})}}`
- `L102: function wormPoint(i,alpha){let p=worm[i],q=prev[Math.min(i,prev.length-1)]||p,px=p.x,py=p.y;if(MODES[diffEl.value].wrap){let dx=px-q.x,dy=py-q.y;if(dx>N/2)px-=N;else if(dx<-N/2)px+=N;if(dy>N/2)py-=N;else if(dy<-N/2)py+=N}let gx=q.x+(px-q.x)*alpha,gy=q.y+(py-q.y)*alpha;if(MODES[diffEl.value].wrap){gx=(gx%N+N)%N;gy=(gy%N+N)%N}return{x:(gx+.5)*C,y:(gy+.5)*C}}`
- `L104: function drawParticles(dt){for(let i=particles.length-1;i>=0;i--){let p=particles[i];p.life-=dt;p.x+=p.vx*dt;p.y+=p.vy*dt;p.vy+=45*dt;ctx.globalAlpha=Math.max(0,p.life*1.7);ctx.fillStyle=p.color;ctx.beginPath();ctx.arc(p.x,p.y,p.size,0,7);ctx.fill();if(p.life<=0)particles.splice(i,1)}ctx.globalAlpha=1}`

### `torre_de_hanoi.html`
**Control flow signals**
- `L306: if (audioCtx.state === 'suspended') audioCtx.resume();`
- `L331: function startMusic() {`
- `L350: function startTimer() {`
- `L498: rod.addEventListener('click', () => chooseRod(index));`
- `L502: document.addEventListener('keydown', event => {`
- `L511: document.getElementById('newGame').addEventListener('click', setup);`
- `L513: document.getElementById('autoSolve').addEventListener('click', solveAutomatically);`
- `L515: document.getElementById('soundToggle').addEventListener('click', event => {`
- `L521: document.getElementById('musicToggle').addEventListener('click', event => {`
- `L561: document.getElementById('ppg-sound').onclick=e=>{e.stopPropagation();setSound(!prefs.sound)};if(GENERIC_AUDIO){addEventListener('pointerdown',startBgm,{once:true});addEventListener('keydown',startBgm,{once:true})}else applyNativeSound(prefs.sound);`
**Gameplay tuning signals**
- `L273: const DISK_HEIGHT = () => window.innerWidth <= 650 ? 28 : 32;`
- `L327: if (name === 'error') { tone(160, .14, 'sawtooth', .05); tone(120, .15, 'square', .03, .08); }`
- `L344: musicTimer = setInterval(tick, 620);`
- `L353: timerId = setInterval(() => { elapsed++; timerEl.textContent = formatTime(elapsed); }, 1000);`
- `L364: const minWidth = 38;`
- `L365: const available = Math.max(75, rod.clientWidth - 16);`
- `L388: timerEl.textContent = '00:00';`
- `L389: minimumEl.textContent = 2 ** numDisks - 1;`
- `L400: setTimeout(() => rodEls[index].classList.remove('invalid'), 320);`
- `L461: setTimeout(() => piece.remove(), 2600);`
- `L489: await wait(Math.max(120, 500 - numDisks * 45));`
- `L560: function setSound(on,fromNative=false){prefs.sound=!!on;write(PREF_KEY,prefs);document.getElementById('ppg-sound').textContent=prefs.sound?'🔊 Som ON':'🔇 Som OFF';if(GENERIC_AUDIO){initAudio();master.gain.setTargetAtTime(prefs.sound?.10:0,ac.currentTime,.02);if(prefs.sound)startBgm();else stopBgm()}if(!fromNative)applyNativeSound(prefs.sound)}`
