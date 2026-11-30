from pathlib import Path
import xml.etree.ElementTree as ET,json
root=Path('/home/jair/projects/aurora-agents/reports/tasks/github-ciclope-20261130');out=root/'outputs';out.mkdir(exist_ok=True)
def show(n):
 a=n/7;b=(n+1)/7
 if n==0:return f'<animate attributeName="opacity" values="1;0;0" keyTimes="0;{b:.6f};1" dur="56s" repeatCount="indefinite" calcMode="discrete"/>'
 if n==6:return f'<animate attributeName="opacity" values="0;1;1" keyTimes="0;{a:.6f};1" dur="56s" repeatCount="indefinite" calcMode="discrete"/>'
 return f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;{a:.6f};{b:.6f};1" dur="56s" repeatCount="indefinite" calcMode="discrete"/>'
def scene(n,content):return f'<g opacity="{1 if n==0 else 0}">{show(n)}{content}</g>'
def monitor(inner):return '<path d="M288 333H545L560 349H273Z" fill="#171d18"/><rect x="295" y="190" width="240" height="146" rx="12" fill="#0b110c" stroke="#74df42" stroke-width="4"/><rect x="309" y="203" width="212" height="117" rx="5" fill="#101910"/>'+inner
code=''.join(f'<path d="M326 {227+i*15}h{[90,140,115,73,125][i]}" stroke="{["#7ff145","#ef4643"][i%2]}" stroke-width="5" stroke-linecap="round"/>' for i in range(5))
trophy='<path d="M0 0H48V23Q48 46 24 48Q0 46 0 23ZM0 6H-14V18Q-14 32 2 32M48 6H62V18Q62 32 46 32M24 48V70M7 72H41" fill="currentColor" stroke="#101810" stroke-width="4" stroke-linejoin="round"/>'
printer='<rect x="290" y="348" width="260" height="25" rx="7" fill="#121b13" stroke="#71d63e" stroke-width="3"/><path d="M318 345V173H520V345M322 211H516" fill="none" stroke="#203d22" stroke-width="14"/><path d="M318 345V173H520V345M322 211H516" fill="none" stroke="#7fe246" stroke-width="4"/><path d="M318 344L339 325H506L526 344Z" fill="#142717" stroke="#75df43" stroke-width="3"/><rect x="511" y="350" width="28" height="17" rx="3" fill="#f14b48"/>'
head='<g><animateTransform attributeName="transform" type="translate" values="0 0;75 0;12 0;112 0;0 0" dur="3.6s" repeatCount="indefinite"/><rect x="345" y="198" width="36" height="32" rx="6" fill="#111a13" stroke="#7ce33f" stroke-width="3"/><path d="M360 230L363 238L367 230" fill="#ed4946"/></g>'
spool='<g transform="translate(552 242)"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite"/><ellipse rx="21" ry="34" fill="#141b15" stroke="#7feb41" stroke-width="5"/><path d="M0-24V24M-13-15L13 15M-13 15L13-15" stroke="#ec4643" stroke-width="3"/><ellipse rx="5" ry="8" fill="#7feb41"/></g></g>'
parts=[]
# 1: AI-assisted code, an actual moving typing cursor and flowing code.
ai='<g><rect x="321" y="216" width="76" height="37" rx="9" fill="#1d3820" stroke="#7ce847" stroke-width="2"/><path d="M331 229h53M331 240h30" stroke="#82ed48" stroke-width="4"/><path d="M329 253v10l14-10" fill="#1d3820" stroke="#7ce847" stroke-width="2"/><g transform="translate(440 239)"><animateTransform attributeName="transform" type="translate" values="440 239;440 233;440 239" dur="2s" repeatCount="indefinite"/><rect x="-23" y="-19" width="46" height="35" rx="10" fill="#142118" stroke="#ef4b49" stroke-width="3"/><circle cx="-9" cy="-3" r="4" fill="#87ef48"/><circle cx="9" cy="-3" r="4" fill="#87ef48"/><path d="M-8 7Q0 14 8 7" fill="none" stroke="#85ec45" stroke-width="2"/></g><path d="M327 286h155M327 301h104" stroke="#6ddb3c" stroke-width="4"/><rect x="441" y="295" width="4" height="12" fill="#ef4a46"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></g>'
parts.append(scene(0,monitor(ai)))
# 2: Debugging resolves red error into green success.
error='<g><animate attributeName="opacity" values="1;0" keyTimes="0;.5" dur="8s" repeatCount="indefinite" calcMode="discrete"/><g><animateTransform attributeName="transform" type="translate" values="0 0;-3 0;3 0;0 0" dur=".6s" repeatCount="indefinite"/><path d="M382 233L438 288M438 233L382 288" stroke="#f34b47" stroke-width="10" stroke-linecap="round"/></g></g><g opacity="0"><animate attributeName="opacity" values="0;1" keyTimes="0;.5" dur="8s" repeatCount="indefinite" calcMode="discrete"/>'+code+'<path d="M476 287l10 10 21-30" fill="none" stroke="#88ee47" stroke-width="5"/></g>'
parts.append(scene(1,monitor(error)))
# 3: Wireframe design rotates continuously as real vector geometry.
cad='<g transform="translate(416 252)"><g color="#79e044"><animateTransform attributeName="transform" type="skewY" values="-9;9;-9" dur="4s" repeatCount="indefinite"/>'+trophy+'<path d="M0 10L48 30M0 25L48 10M12 0V40M36 0V40" stroke="#ef4543" stroke-width="2" fill="none"/></g></g><path d="M321 305h185M332 310l20-10m20 10 20-10m20 10 20-10m20 10 20-10" stroke="#305a32" stroke-width="2"/>'
parts.append(scene(2,monitor(cad)))
# 4: The actual print head travels, spool turns, layer height grows.
printing='<g clip-path="url(#printed)"><g transform="translate(401 264)" color="#7eee3f">'+trophy+'</g></g><path d="M363 238V321" stroke="#e84643" stroke-width="1" stroke-dasharray="3 5"><animate attributeName="stroke-dashoffset" values="0;24" dur="1s" repeatCount="indefinite"/></path>'
parts.append(scene(3,printer+spool+printing+head))
# 5: Pause, inspect and fix; the tool swings, printer remains stopped.
repair='<rect x="366" y="198" width="36" height="32" rx="6" fill="#111a13" stroke="#f14845" stroke-width="3"/><g><animate attributeName="opacity" values="1;0" keyTimes="0;.65" dur="8s" repeatCount="indefinite" calcMode="discrete"/><path d="M370 323q-15-35 20-4t28-9t30 7t25-15q-20-20-40 2t-40 13" fill="none" stroke="#ed4745" stroke-width="4"/></g><g transform="translate(289 307)"><g><animateTransform attributeName="transform" type="rotate" values="-20;25;-20" dur="1.3s" repeatCount="indefinite"/><path d="M0 0L31-31l18 0" fill="none" stroke="#e74b45" stroke-width="7" stroke-linecap="round"/></g></g><path d="M448 280l14 14 25-36" fill="none" stroke="#8bf144" stroke-width="6" opacity="0"><animate attributeName="opacity" values="0;1" keyTimes="0;.65" dur="8s" repeatCount="indefinite" calcMode="discrete"/></path>'
parts.append(scene(4,printer+repair))
# 6: Website/tournament organization, absolutely no physical football.
bracket='<path d="M330 226h40v25h40m-80 24h40v-24M330 293h40v13h40m0-55h42v28h35m-77 27h42v-27" fill="none" stroke="#76e044" stroke-width="3"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#ed4b45"/>' for x,y in [(330,226),(330,275),(330,293),(410,251),(410,306),(487,279)])+'<path d="M0 0L0 22L6 16L12 26L17 23L11 13L21 12Z" fill="#87ed49" stroke="#121b13" stroke-width="2"><animateTransform attributeName="transform" type="translate" values="350 230;398 250;440 270;470 280;350 230" dur="7s" repeatCount="indefinite"/></path>'
parts.append(scene(5,monitor(bracket)))
# 7: Finished object, proud wave, gentle trophy lift.
finished='<g transform="translate(398 242)" color="#81ed45"><g><animateTransform attributeName="transform" type="translate" values="0 0;0-12;0 0" dur="2.2s" repeatCount="indefinite"/>'+trophy+'</g></g><path d="M359 343H498" stroke="#182e19" stroke-width="8" stroke-linecap="round"/><path d="M376 220l-9-9m74 9 9-9m-44-6v-14" stroke="#ef4b47" stroke-width="4" stroke-linecap="round"/>'
parts.append(scene(6,finished))
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" viewBox="0 0 640 440" role="img" aria-labelledby="title desc">
<title id="title">Hola, soy Jair Requejo</title><desc id="desc">Martian, cíclope inspirado en Absolute Martian Manhunter, hace vibecoding, corrige errores, diseña e imprime en 3D, revisa su impresora y trabaja en Copa Cajamarca. Animación vectorial programada, fondo transparente, negro verde y rojo.</desc>
<defs><clipPath id="printed"><rect x="375" y="342" width="100" height="0"><animate attributeName="y" values="342;260;260;342" keyTimes="0;.75;.95;1" dur="8s" repeatCount="indefinite"/><animate attributeName="height" values="0;82;82;0" keyTimes="0;.75;.95;1" dur="8s" repeatCount="indefinite"/></rect></clipPath></defs>
<style>
.bob{animation:breathe 2.8s ease-in-out infinite;transform-origin:190px 280px}.word{animation:word 4s ease-in-out infinite}.arm{transform-origin:204px 242px;animation:type .55s ease-in-out infinite alternate}.pupil{animation:eye 5s ease-in-out infinite}.skin{animation:emotion 56s linear infinite}.accent{animation:accent 8s ease-in-out infinite}
@keyframes breathe{50%{transform:translateY(-4px)}}@keyframes word{50%{transform:translateY(-3px)}}@keyframes type{to{transform:rotate(-7deg)}}@keyframes eye{0%,35%,100%{transform:translateX(0)}50%,70%{transform:translateX(5px)}}@keyframes emotion{0%,13%{fill:#80ed3c}15%,20%{fill:#eb4a44}25%,42%{fill:#65cd37}56%,63%{fill:#e14b44}72%,100%{fill:#80ed3c}}@keyframes accent{50%{stroke:#e94944}}@media(prefers-reduced-motion:reduce){.bob,.word,.arm,.pupil,.skin,.accent{animation:none}}
</style>
<g font-family="Verdana,Arial,sans-serif" text-anchor="middle" font-weight="700" stroke="#0d150e" stroke-width="1" paint-order="stroke"><text x="320" y="38" font-size="20" fill="#7ee846">Hola, soy</text><g class="word"><text x="320" y="82" font-size="36" fill="#7eec43">Jair <tspan fill="#ec4845">Requejo</tspan><animate attributeName="opacity" values="1;.78;1" dur="4s" repeatCount="indefinite"/></text></g></g>
'''+''.join(parts)+'''
<!-- Original mascot drawn from editable vector paths; no embedded raster assets. -->
<g class="bob" stroke="#0c160e" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
<path class="skin" d="M172 264Q155 288 160 320L146 350L166 360L184 326L193 298L202 329L199 359L220 359L225 322L212 266Z" fill="#7ce33e"/>
<path d="M144 346q-15 9-9 19h35v-17M198 350v15h36q2-12-15-16" fill="#151c16" stroke="#e34a44"/>
<path class="skin" d="M167 222q17-22 37-6l18 56q-24 19-58-2Z" fill="#7ce33e"/>
<path class="skin" d="M169 230q-25 4-31 28l17 6 24-25" fill="#7ce33e"/>
<path d="M139 251q-10-4-12 3l3 16q6 8 12 0l12-8-4-10Z" fill="#eb4844"/>
<g class="arm"><path class="skin" d="M207 230q16 30 40 18l9-14-14-7-12 12-17-22" fill="#7ce33e"/><path d="M241 227q9-11 16-6l6 6 12-2q8 2 3 8l-19 8-14-1Z" fill="#ef4b46"/></g>
<g><ellipse class="skin" cx="183" cy="176" rx="61" ry="49" fill="#81ee3e"/><path d="M144 168q14-31 53-25q26 6 37 29q-36 28-73 15Z" fill="#090f0a" stroke-width="2"/><g class="pupil"><ellipse cx="211" cy="166" rx="13" ry="15" fill="#f14845" stroke-width="2"/><ellipse cx="214" cy="161" rx="4" ry="5" fill="#fff" stroke="none"/></g><path d="M176 202q8 5 15 0" fill="none" stroke-width="2"/></g>
</g>
</svg>'''
p=out/'assets/martian-code.svg';p.write_text(svg,encoding='utf-8');ET.parse(p)
assert '<image' not in svg and '<script' not in svg and 'data:' not in svg
print(json.dumps({'path':str(p),'bytes':p.stat().st_size,'vector_only':True,'scenes':7,'timeline_seconds':56,'xml':'PASS'}))
