"""Trilingual page for ARA 1546 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1546 — Whistleblower Guide</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#7c2d12,transparent),radial-gradient(820px 520px at 112% 112%,#431407,transparent),#140a03;color:#fff7ed}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffedd5;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#f97316,#fbbf24);color:#431407}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#fed7aa;max-width:760px;line-height:1.55}
.warn{margin-top:16px;border:1px solid #f97316;background:rgba(249,115,22,.14);border-radius:18px;padding:14px 18px;line-height:1.55;font-weight:600}
.grid{display:grid;grid-template-columns:1fr 1.15fr;gap:18px;margin-top:20px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.arc{fill:none;stroke:#f97316;stroke-width:9;stroke-linecap:round;opacity:.25;animation:pulse 2.4s infinite}
.arc.a2{animation-delay:.5s}.arc.a3{animation-delay:1s}
@keyframes pulse{0%,100%{opacity:.18}50%{opacity:.95}}
.bignum{font-size:64px;font-weight:900;line-height:1;color:#fb923c}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:24px;display:block;overflow-wrap:anywhere}.kpi span{color:#fed7aa;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
label{display:block;margin:14px 0 6px;color:#fed7aa;font-weight:700}
select{width:100%;padding:12px;border-radius:14px;border:1px solid rgba(255,255,255,.22);background:#2a1404;color:#fff7ed}
.flags{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:8px;margin-top:8px}
.flags label{display:flex;gap:9px;align-items:flex-start;margin:0;padding:10px 12px;border-radius:14px;background:rgba(255,255,255,.06);font-weight:600;cursor:pointer}
.btn{border:0;border-radius:999px;padding:13px 26px;font-weight:900;background:linear-gradient(90deg,#f97316,#fbbf24);color:#431407;cursor:pointer;margin-top:18px}
.bar-row{display:grid;grid-template-columns:minmax(130px,1fr) 2fr 44px;gap:12px;align-items:center;margin:11px 0}
.track{height:20px;border-radius:999px;background:rgba(255,255,255,.1);overflow:hidden}
.fill{height:100%;border-radius:999px;background:linear-gradient(90deg,#ea580c,#fbbf24)}
.reasons{grid-column:1/-1;color:#fdba74;font-size:13px;margin-top:-6px}
.check{display:flex;flex-wrap:wrap;gap:8px}.chip{border-radius:999px;padding:8px 13px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14)}
.chip.done{border-color:#f97316;color:#ffedd5}.chip.miss{opacity:.62}
.note{color:#fdba74;font-size:14px;line-height:1.6;margin-top:16px}ul{line-height:1.65;padding-left:20px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1546</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<p class="warn" data-i18n="disclaimer"></p>
<div class="grid">
<section class="card"><h2 data-i18n="beacon"></h2>
<svg viewBox="0 0 560 330" style="width:100%;height:auto" role="img" aria-label="Megaphone beacon">
<path class="arc a3" d="M360 55 A150 150 0 0 1 360 275"/>
<path class="arc a2" d="M330 85 A110 110 0 0 1 330 245"/>
<path class="arc" d="M302 112 A72 72 0 0 1 302 218"/>
<polygon points="105,138 285,62 285,268 105,192" fill="#f97316"/>
<rect x="72" y="132" width="42" height="66" rx="12" fill="#fbbf24"/>
<rect x="118" y="192" width="30" height="92" rx="13" transform="rotate(14 133 238)" fill="#ffedd5"/>
<ellipse cx="285" cy="165" rx="17" ry="103" fill="#7c2d12"/>
<circle cx="105" cy="165" r="15" fill="#431407"/></svg>
<p class="note" data-i18n="beaconhint"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="topchannel"></span><b id="k-top">–</b></div>
<div class="kpi"><span data-i18n="riskscore"></span><b id="k-risk">–</b></div>
<div class="kpi"><span data-i18n="evidenceready"></span><b id="k-ev">–</b></div>
</div></section>
<section class="card"><h2 data-i18n="formtitle"></h2>
<label data-i18n="fact"></label><select id="fact"></select>
<label data-i18n="sector"></label><select id="sector"></select>
<label data-i18n="anonymity"></label><select id="anonymity"></select>
<label data-i18n="flags"></label><div class="flags" id="flags"></div>
<button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p>
</section></div>
<section class="card" style="margin-top:18px"><h2 data-i18n="channels"></h2><div id="bars"></div></section>
<div class="grid">
<section class="card"><h2 data-i18n="risk"></h2><div class="bignum" id="risk-num">–</div>
<p id="risk-level" class="note"></p><h3 data-i18n="mitigations"></h3><ul id="mits"></ul></section>
<section class="card"><h2 data-i18n="checklist"></h2><div class="check" id="checks"></div>
<h3 data-i18n="missing"></h3><ul id="warns"></ul></section>
</div>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Whistleblower Guide",subtitle:"A megaphone beacon that explains which reporting channel tends to fit your situation, how to preserve evidence, and what raises retaliation risk — private and offline.",disclaimer:"Important — this guide does not replace a lawyer or an official body, does not guarantee protection or anonymity, and is not legal advice. Verify the official channel for your country and sector before reporting.",beacon:"Megaphone beacon",beaconhint:"The beacon lights the channel that best fits the facts. It never sends anything anywhere.",formtitle:"Describe the situation",fact:"Type of fact",sector:"Sector",anonymity:"Anonymity",flags:"Circumstances",analyze:"Explain my options",channels:"Channels ranked by fit",risk:"Retaliation risk",checklist:"Evidence preservation checklist",topchannel:"Best-fit channel",riskscore:"Risk score",evidenceready:"Evidence ready",missing:"Warnings",mitigations:"Risk reducers",limits:"Honest limits — generic explainer with fixed rules. Laws, protections and official channels vary by country and sector; confirm them with a lawyer or the official body. Nothing here guarantees protection or anonymity.",ok:"Guide updated locally.",err:"Could not analyze. Check the options.",f_corruption:"Corruption / bribery",f_fraud:"Fraud",f_public_funds:"Misuse of public funds",f_safety:"Workplace / public safety",f_environment:"Environmental harm",f_harassment:"Harassment",f_discrimination:"Discrimination",f_data_privacy:"Data privacy abuse",f_other:"Other wrongdoing",s_public:"Public sector",s_private:"Private sector",s_nonprofit:"Nonprofit",a_required:"Anonymity required",a_preferred:"Anonymity preferred",a_open:"Named report is fine",fl_danger:"Immediate danger to people",fl_manager:"My manager is implicated",fl_trust:"I trust the internal channel",fl_sole:"I may be the sole witness",fl_small:"Very small team",fl_threats:"Threats already happened",fl_precarious:"Precarious contract",fl_value:"Large amounts involved",ch_internal_ethics:"Internal ethics channel",ch_ombudsman:"Ombudsman office",ch_external_regulator:"External regulator",ch_audit_body:"Audit body / court of accounts",ch_prosecutor:"Prosecutor office",ch_law_enforcement:"Law enforcement / emergency",ch_labor_inspectorate:"Labor inspectorate",ch_professional_body:"Professional body",ch_press:"Press (last resort)",r_low:"Low",r_moderate:"Moderate",r_high:"High",r_very_high:"Very high",ev_timeline:"Written timeline",ev_documents:"Documents preserved",ev_messages:"Messages preserved",ev_witnesses:"Witnesses noted",ev_amounts_dates:"Amounts and dates",ev_copies_backed_up:"Copies backed up safely",ev_originals_untouched:"Originals untouched",ev_own_notes:"My own contemporaneous notes",why_fact_fit:"fits this type of fact",why_public_sector:"public-sector oversight",why_nonprofit_oversight:"nonprofit oversight",why_immediate_danger:"immediate danger comes first",why_internal_compromised:"internal route compromised",why_go_external:"go outside the organization",why_internal_trusted:"internal route is trusted",why_anonymity_not_assured:"anonymity not assured here",why_anonymous_reports_often_accepted:"anonymous reports often accepted — verify",why_named_report_ok:"named report acceptable",why_high_value:"large amounts raise scrutiny",why_last_resort:"last resort, after official channels",m_keep_copies_outside_work:"Keep lawful copies outside work systems",m_write_timeline_now:"Write the timeline now, while memory is fresh",m_prefer_external_channel:"Prefer an external channel",m_seek_legal_advice_first:"Seek legal advice before reporting",m_document_every_retaliation:"Document every act of retaliation",m_verify_anonymous_route_before_sending:"Verify the anonymous route before sending anything",m_verify_official_channel:"Verify the official channel for your country and sector",w_do_not_take_originals:"Do not remove original documents",w_do_not_break_the_law_to_get_evidence:"Do not break the law to obtain evidence",w_do_not_alert_suspects:"Do not alert the people implicated"},
pt:{title:"Guia do Denunciante",subtitle:"Um megafone-farol que explica qual canal de denúncia tende a caber na sua situação, como preservar evidências e o que eleva o risco de retaliação — privado e offline.",disclaimer:"Importante — este guia não substitui advogado nem órgão oficial, não garante proteção nem anonimato e não é aconselhamento jurídico. Verifique o canal oficial do seu país e setor antes de denunciar.",beacon:"Megafone-farol",beaconhint:"O farol ilumina o canal que melhor cabe nos fatos. Ele nunca envia nada para lugar nenhum.",formtitle:"Descreva a situação",fact:"Tipo de fato",sector:"Setor",anonymity:"Anonimato",flags:"Circunstâncias",analyze:"Explicar minhas opções",channels:"Canais ordenados por adequação",risk:"Risco de retaliação",checklist:"Checklist de preservação de evidências",topchannel:"Canal mais adequado",riskscore:"Pontuação de risco",evidenceready:"Evidências prontas",missing:"Alertas",mitigations:"Redutores de risco",limits:"Limites honestos — explicador genérico com regras fixas. Leis, proteções e canais oficiais variam por país e setor; confirme com advogado ou com o órgão oficial. Nada aqui garante proteção ou anonimato.",ok:"Guia atualizado localmente.",err:"Não foi possível analisar. Confira as opções.",f_corruption:"Corrupção / suborno",f_fraud:"Fraude",f_public_funds:"Uso indevido de verba pública",f_safety:"Segurança no trabalho / pública",f_environment:"Dano ambiental",f_harassment:"Assédio",f_discrimination:"Discriminação",f_data_privacy:"Abuso de dados pessoais",f_other:"Outra irregularidade",s_public:"Setor público",s_private:"Setor privado",s_nonprofit:"Terceiro setor",a_required:"Anonimato obrigatório",a_preferred:"Anonimato preferido",a_open:"Denúncia identificada é aceitável",fl_danger:"Perigo imediato a pessoas",fl_manager:"Meu chefe está envolvido",fl_trust:"Confio no canal interno",fl_sole:"Posso ser a única testemunha",fl_small:"Equipe muito pequena",fl_threats:"Já houve ameaças",fl_precarious:"Contrato precário",fl_value:"Valores altos envolvidos",ch_internal_ethics:"Canal interno de ética",ch_ombudsman:"Ouvidoria",ch_external_regulator:"Órgão regulador externo",ch_audit_body:"Órgão de controle / tribunal de contas",ch_prosecutor:"Ministério Público",ch_law_enforcement:"Polícia / emergência",ch_labor_inspectorate:"Inspeção do trabalho",ch_professional_body:"Conselho profissional",ch_press:"Imprensa (último recurso)",r_low:"Baixo",r_moderate:"Moderado",r_high:"Alto",r_very_high:"Muito alto",ev_timeline:"Linha do tempo escrita",ev_documents:"Documentos preservados",ev_messages:"Mensagens preservadas",ev_witnesses:"Testemunhas anotadas",ev_amounts_dates:"Valores e datas",ev_copies_backed_up:"Cópias guardadas com segurança",ev_originals_untouched:"Originais intocados",ev_own_notes:"Minhas anotações da época",why_fact_fit:"cabe neste tipo de fato",why_public_sector:"controle do setor público",why_nonprofit_oversight:"fiscalização do terceiro setor",why_immediate_danger:"perigo imediato vem primeiro",why_internal_compromised:"via interna comprometida",why_go_external:"sair da organização",why_internal_trusted:"via interna é confiável",why_anonymity_not_assured:"anonimato não assegurado aqui",why_anonymous_reports_often_accepted:"denúncia anônima costuma ser aceita — verifique",why_named_report_ok:"denúncia identificada aceitável",why_high_value:"valores altos elevam o escrutínio",why_last_resort:"último recurso, depois dos canais oficiais",m_keep_copies_outside_work:"Guarde cópias lícitas fora dos sistemas do trabalho",m_write_timeline_now:"Escreva a linha do tempo agora, com a memória fresca",m_prefer_external_channel:"Prefira um canal externo",m_seek_legal_advice_first:"Busque orientação jurídica antes de denunciar",m_document_every_retaliation:"Documente cada ato de retaliação",m_verify_anonymous_route_before_sending:"Verifique a via anônima antes de enviar qualquer coisa",m_verify_official_channel:"Verifique o canal oficial do seu país e setor",w_do_not_take_originals:"Não retire documentos originais",w_do_not_break_the_law_to_get_evidence:"Não viole a lei para obter evidências",w_do_not_alert_suspects:"Não alerte as pessoas envolvidas"},
es:{title:"Guía del Denunciante",subtitle:"Un megáfono-faro que explica qué canal de denuncia tiende a encajar en tu situación, cómo preservar evidencias y qué eleva el riesgo de represalias — privado y sin conexión.",disclaimer:"Importante — esta guía no sustituye a un abogado ni a un organismo oficial, no garantiza protección ni anonimato y no es asesoramiento jurídico. Verifica el canal oficial de tu país y sector antes de denunciar.",beacon:"Megáfono-faro",beaconhint:"El faro ilumina el canal que mejor encaja con los hechos. Nunca envía nada a ningún sitio.",formtitle:"Describe la situación",fact:"Tipo de hecho",sector:"Sector",anonymity:"Anonimato",flags:"Circunstancias",analyze:"Explicar mis opciones",channels:"Canales ordenados por encaje",risk:"Riesgo de represalias",checklist:"Lista de preservación de evidencias",topchannel:"Canal más adecuado",riskscore:"Puntuación de riesgo",evidenceready:"Evidencias listas",missing:"Advertencias",mitigations:"Reductores de riesgo",limits:"Límites honestos — explicador genérico con reglas fijas. Las leyes, protecciones y canales oficiales varían por país y sector; confírmalos con un abogado o el organismo oficial. Nada aquí garantiza protección ni anonimato.",ok:"Guía actualizada localmente.",err:"No se pudo analizar. Revisa las opciones.",f_corruption:"Corrupción / soborno",f_fraud:"Fraude",f_public_funds:"Mal uso de fondos públicos",f_safety:"Seguridad laboral / pública",f_environment:"Daño ambiental",f_harassment:"Acoso",f_discrimination:"Discriminación",f_data_privacy:"Abuso de datos personales",f_other:"Otra irregularidad",s_public:"Sector público",s_private:"Sector privado",s_nonprofit:"Sector sin fines de lucro",a_required:"Anonimato obligatorio",a_preferred:"Anonimato preferido",a_open:"La denuncia identificada es aceptable",fl_danger:"Peligro inmediato para personas",fl_manager:"Mi jefe está implicado",fl_trust:"Confío en el canal interno",fl_sole:"Puedo ser el único testigo",fl_small:"Equipo muy pequeño",fl_threats:"Ya hubo amenazas",fl_precarious:"Contrato precario",fl_value:"Montos altos implicados",ch_internal_ethics:"Canal interno de ética",ch_ombudsman:"Defensoría / oficina del defensor",ch_external_regulator:"Regulador externo",ch_audit_body:"Órgano de auditoría / tribunal de cuentas",ch_prosecutor:"Fiscalía",ch_law_enforcement:"Policía / emergencias",ch_labor_inspectorate:"Inspección laboral",ch_professional_body:"Colegio profesional",ch_press:"Prensa (último recurso)",r_low:"Bajo",r_moderate:"Moderado",r_high:"Alto",r_very_high:"Muy alto",ev_timeline:"Cronología escrita",ev_documents:"Documentos preservados",ev_messages:"Mensajes preservados",ev_witnesses:"Testigos anotados",ev_amounts_dates:"Montos y fechas",ev_copies_backed_up:"Copias guardadas con seguridad",ev_originals_untouched:"Originales intactos",ev_own_notes:"Mis notas de la época",why_fact_fit:"encaja con este tipo de hecho",why_public_sector:"control del sector público",why_nonprofit_oversight:"supervisión del sector sin fines de lucro",why_immediate_danger:"el peligro inmediato va primero",why_internal_compromised:"vía interna comprometida",why_go_external:"salir de la organización",why_internal_trusted:"la vía interna es confiable",why_anonymity_not_assured:"anonimato no asegurado aquí",why_anonymous_reports_often_accepted:"la denuncia anónima suele aceptarse — verifica",why_named_report_ok:"denuncia identificada aceptable",why_high_value:"los montos altos elevan el escrutinio",why_last_resort:"último recurso, tras los canales oficiales",m_keep_copies_outside_work:"Guarda copias lícitas fuera de los sistemas del trabajo",m_write_timeline_now:"Escribe la cronología ahora, con la memoria fresca",m_prefer_external_channel:"Prefiere un canal externo",m_seek_legal_advice_first:"Busca asesoramiento jurídico antes de denunciar",m_document_every_retaliation:"Documenta cada acto de represalia",m_verify_anonymous_route_before_sending:"Verifica la vía anónima antes de enviar nada",m_verify_official_channel:"Verifica el canal oficial de tu país y sector",w_do_not_take_originals:"No retires documentos originales",w_do_not_break_the_law_to_get_evidence:"No infrinjas la ley para obtener evidencias",w_do_not_alert_suspects:"No alertes a las personas implicadas"}};
let lang=localStorage.getItem("ara1546-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
const FACTS=["corruption","fraud","public_funds","safety","environment","harassment","discrimination","data_privacy","other"];
const FLAGS=[["immediate_danger","fl_danger",false],["implicated_manager","fl_manager",true],["internal_trust","fl_trust",false],["sole_witness","fl_sole",true],["small_team","fl_small",true],["prior_threats","fl_threats",false],["precarious_contract","fl_precarious",false],["high_value","fl_value",true]];
function fill(id,vals,prefix,keep){const el=document.getElementById(id),cur=keep?el.value:"";
 el.innerHTML=vals.map(v=>'<option value="'+v+'">'+I18N[lang][prefix+v]+'</option>').join("");
 if(cur)el.value=cur;}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 const f=document.getElementById("fact").value||"public_funds",s=document.getElementById("sector").value||"public",a=document.getElementById("anonymity").value||"required";
 fill("fact",FACTS,"f_");fill("sector",["public","private","nonprofit"],"s_");fill("anonymity",["required","preferred","open"],"a_");
 document.getElementById("fact").value=f;document.getElementById("sector").value=s;document.getElementById("anonymity").value=a;
 document.querySelectorAll("[data-flag-label]").forEach(e=>e.textContent=I18N[lang][e.dataset.flagLabel]);
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-top").textContent=t["ch_"+d.top_channel];
 document.getElementById("k-risk").textContent=d.risk.score+" · "+t["r_"+d.risk.level];
 document.getElementById("k-ev").textContent=d.checklist.percent+"%";
 document.getElementById("bars").innerHTML=d.channels.map(c=>
  '<div class="bar-row"><strong>'+t["ch_"+c.channel]+'</strong><div class="track"><div class="fill" style="width:'+c.score+'%"></div></div><b>'+c.score+'</b>'+
  (c.reasons.length?'<span class="reasons">'+c.reasons.map(r=>t["why_"+r]).join(" · ")+'</span>':"")+"</div>").join("");
 document.getElementById("risk-num").textContent=d.risk.score;
 document.getElementById("risk-level").textContent=t["r_"+d.risk.level];
 document.getElementById("mits").innerHTML=d.risk.mitigations.map(m=>"<li>"+t["m_"+m]+"</li>").join("");
 document.getElementById("checks").innerHTML=d.checklist.items.map(i=>'<span class="chip '+(i.done?"done":"miss")+'">'+(i.done?"✓ ":"○ ")+t["ev_"+i.item]+"</span>").join("");
 document.getElementById("warns").innerHTML=d.checklist.warnings.map(w=>"<li>"+t["w_"+w]+"</li>").join("");}
document.getElementById("flags").innerHTML=FLAGS.map(f=>'<label><input type="checkbox" id="flag-'+f[0]+'"'+(f[2]?" checked":"")+'><span data-flag-label="'+f[1]+'"></span></label>').join("");
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1546-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{
 const body={fact_type:document.getElementById("fact").value,sector:document.getElementById("sector").value,
  anonymity:document.getElementById("anonymity").value,evidence:["timeline","documents","amounts_dates","own_notes"]};
 FLAGS.forEach(f=>body[f[0]]=document.getElementById("flag-"+f[0]).checked);
 const r=await fetch("/api/guide",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
apply();
</script></body></html>
"""
