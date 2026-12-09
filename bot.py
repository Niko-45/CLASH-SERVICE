<!DOCTYPE html>
<html lang="tg"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Қалъаёвар</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
:root{
  --bg:#070912; --bg2:#0d1220; --card:#141a2e; --card2:#1d2540;
  --tx:#eef1f8; --mut:#7d86a8; --line:rgba(255,255,255,.07);
  --gold:#ffc94d; --gold-d:#e0a520;
  --ok:#3ddc97; --bad:#ff6b6b;
  --grad-gold:linear-gradient(135deg,#ffd86b,#ffb020);
  --grad-card:linear-gradient(165deg,#1a2238,#11172a);
  --r:20px; --sh:0 10px 30px -8px rgba(0,0,0,.6);
}
html,body{margin:0;padding:0;background:var(--bg);color:var(--tx);
  font:15px/1.5 -apple-system,"SF Pro Display","Segoe UI",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;overflow-x:hidden}
body{padding:0 16px calc(120px + env(safe-area-inset-bottom));
  background:
   radial-gradient(700px 500px at 85% -5%,rgba(255,201,77,.10),transparent 70%),
   radial-gradient(600px 500px at -10% 20%,rgba(93,120,255,.12),transparent 70%),
   var(--bg);}
#app{max-width:460px;margin:0 auto;padding-top:8px}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes pop{0%{transform:scale(.9);opacity:0}100%{transform:scale(1);opacity:1}}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(255,201,77,.6)}50%{box-shadow:0 0 0 14px rgba(255,201,77,0)}}
@keyframes shine{0%{background-position:-300% 0}100%{background-position:300% 0}}
@keyframes spin{to{transform:rotate(360deg)}}

h2{font-size:23px;font-weight:800;letter-spacing:-.5px;margin:10px 0 16px}
.mut{color:var(--mut);font-size:13px;font-weight:500}
.gold{color:var(--gold);font-weight:700}

/* забон */
.lang{display:flex;justify-content:flex-end;gap:8px;padding:10px 0 4px}
.lang .chip{padding:6px 16px;font-size:12px;font-weight:700;letter-spacing:.5px}

/* меню дар поён */
.nav{position:fixed;left:50%;transform:translateX(-50%);
  bottom:calc(10px + env(safe-area-inset-bottom));width:min(440px,calc(100% - 24px));z-index:30;
  display:flex;gap:2px;padding:8px;border-radius:28px;
  background:rgba(13,18,32,.84);
  backdrop-filter:blur(22px) saturate(170%);-webkit-backdrop-filter:blur(22px) saturate(170%);
  border:1px solid var(--line);
  box-shadow:0 14px 34px -8px rgba(0,0,0,.85),inset 0 1px 0 rgba(255,255,255,.06)}
.nav span{position:relative;flex:1;display:flex;flex-direction:column;align-items:center;gap:3px;
  padding:9px 0 7px;border-radius:20px;color:var(--mut);font-size:10.5px;font-weight:700;cursor:pointer;
  transition:color .25s,background .25s,transform .15s}
.nav span:active{transform:scale(.9)}
.nav span svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.7;
  stroke-linecap:round;stroke-linejoin:round;transition:filter .25s}
.nav span.on{color:var(--gold);background:rgba(255,201,77,.11)}
.nav span.on svg{filter:drop-shadow(0 0 7px rgba(255,201,77,.75))}
.nav span.on::before{content:"";position:absolute;top:-1px;width:20px;height:3px;border-radius:3px;
  background:var(--grad-gold);box-shadow:0 0 10px rgba(255,201,77,.8)}
.nav i{position:absolute;top:3px;left:calc(50% + 6px);min-width:17px;height:17px;padding:0 5px;border-radius:9px;
  background:var(--bad);color:#fff;font:800 10px/17px system-ui,sans-serif;font-style:normal;
  box-shadow:0 2px 8px rgba(255,107,107,.65);animation:pop .3s}

/* кортҳо */
.card{position:relative;background:var(--grad-card);border-radius:var(--r);
  padding:16px 16px 14px;margin-bottom:12px;cursor:pointer;
  border:1px solid var(--line);box-shadow:var(--sh);
  transition:transform .18s ease,box-shadow .25s,border-color .25s;
  overflow:hidden;animation:up .35s cubic-bezier(.2,.9,.3,1)}
.card::after{content:"";position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,rgba(255,255,255,.15),transparent)}
.card:active{transform:scale(.978);border-color:rgba(255,201,77,.4);
  box-shadow:0 6px 20px -6px rgba(255,201,77,.25)}
.row{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:3px 0}
.tag{font-size:11px;font-weight:800;padding:5px 11px;border-radius:9px;white-space:nowrap;
  background:rgba(255,255,255,.06);border:1px solid var(--line);letter-spacing:.2px}
.ic{width:46px;height:46px;border-radius:15px;flex:none;overflow:hidden;
  display:flex;align-items:center;justify-content:center;font-size:23px;
  background:linear-gradient(150deg,#242e4d,#161d33);
  border:1px solid var(--line);box-shadow:inset 0 1px 0 rgba(255,255,255,.08)}
.ic img{width:100%;height:100%;object-fit:cover}

/* прогресс */
.bar{height:9px;border-radius:7px;overflow:hidden;margin:12px 0 5px;
  background:rgba(0,0,0,.4);box-shadow:inset 0 1px 3px rgba(0,0,0,.5)}
.bar i{display:block;height:100%;border-radius:7px;
  background:linear-gradient(90deg,#ffb020,#ffd86b,#ffb020);
  background-size:200% 100%;animation:shine 2s linear infinite;
  box-shadow:0 0 14px rgba(255,201,77,.6);transition:width .7s}

/* хидматҳо */
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.grid>.card{margin-bottom:0}
.sv{position:relative;overflow:hidden;background:var(--grad-card);
  border-radius:var(--r);padding:18px 14px;cursor:pointer;
  border:1px solid var(--line);box-shadow:var(--sh);
  transition:transform .18s,border-color .25s;animation:up .35s cubic-bezier(.2,.9,.3,1)}
.sv::before{content:"";position:absolute;width:120px;height:120px;top:-50px;right:-50px;
  border-radius:50%;background:radial-gradient(circle,rgba(255,201,77,.22),transparent 70%);
  opacity:0;transition:opacity .3s}
.sv:active{transform:scale(.95);border-color:rgba(255,201,77,.45)}
.sv:active::before{opacity:1}
.sv b{font-size:14px;display:block;margin-top:10px;line-height:1.3}
.sv.x{background:transparent;border:1.5px dashed rgba(255,201,77,.5)}

/* чипҳо */
.chips{display:flex;gap:8px;overflow-x:auto;margin:4px 0 16px;padding-bottom:4px;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chip{flex:none;padding:9px 16px;border-radius:22px;cursor:pointer;font-size:13px;font-weight:700;
  color:var(--mut);background:rgba(255,255,255,.05);border:1px solid var(--line);
  transition:all .2s}
.chip:active{transform:scale(.94)}
.chip.on{color:#1a1206;background:var(--grad-gold);border-color:transparent;
  box-shadow:0 4px 14px -3px rgba(255,201,77,.5)}

/* форма */
label{display:block;font-size:12.5px;font-weight:700;color:var(--mut);
  margin:18px 0 7px;letter-spacing:.2px}
input,textarea{width:100%;padding:14px 16px;border-radius:15px;font:inherit;color:var(--tx);
  background:rgba(255,255,255,.04);border:1.5px solid var(--line);
  transition:border .2s,box-shadow .2s,background .2s}
input:focus,textarea:focus{outline:none;background:rgba(255,201,77,.05);
  border-color:rgba(255,201,77,.55);box-shadow:0 0 0 4px rgba(255,201,77,.12)}
textarea{min-height:92px;resize:vertical}
input[type=file]{padding:11px;font-size:13px}
input[type=checkbox]{padding:0}
input[type=number]{-moz-appearance:textfield;appearance:textfield}
input[type=number]::-webkit-inner-spin-button,input[type=number]::-webkit-outer-spin-button{-webkit-appearance:none;margin:0}

/* тугмаҳо */
.btn{width:100%;margin-top:18px;padding:16px;border:0;border-radius:17px;cursor:pointer;
  font-family:inherit;font-weight:800;font-size:15px;letter-spacing:.3px;color:#1a1206;
  background:var(--grad-gold);box-shadow:0 8px 24px -6px rgba(255,201,77,.55);
  transition:transform .15s,box-shadow .2s}
.btn:active{transform:scale(.97);box-shadow:0 4px 14px -4px rgba(255,201,77,.5)}
.btn.g{background:rgba(255,255,255,.06);color:var(--tx);box-shadow:none;border:1px solid var(--line)}
.btn.g:active{background:rgba(255,255,255,.1)}
.btn.ok{background:linear-gradient(135deg,#3ddc97,#22b57c);color:#04170f;
  box-shadow:0 8px 24px -6px rgba(61,220,151,.5)}

/* чекбокс */
.chk{display:flex;gap:11px;align-items:flex-start;font-size:13px;color:var(--mut);line-height:1.5}
.chk input{width:22px;height:22px;flex:none;margin:1px 0 0;accent-color:var(--gold)}

/* свитч */
input.sw{-webkit-appearance:none;appearance:none;width:48px;height:28px;padding:0;border-radius:15px;
  background:#333b58;position:relative;cursor:pointer;flex:none;transition:background .25s}
input.sw:checked{background:var(--ok)}
input.sw::after{content:"";position:absolute;top:3px;left:3px;width:22px;height:22px;border-radius:50%;
  background:#fff;transition:.28s cubic-bezier(.4,1.5,.6,1);box-shadow:0 2px 5px rgba(0,0,0,.35)}
input.sw:checked::after{left:23px}

.back{display:inline-flex;align-items:center;gap:5px;color:var(--mut);
  font-size:14px;font-weight:700;cursor:pointer;padding:8px 12px;margin:6px 0;
  border-radius:12px;transition:all .2s}
.back:active{background:rgba(255,255,255,.06);color:var(--tx)}
.err{color:var(--bad);font-size:13px;font-weight:600;min-height:1.2em;margin-top:8px}

/* чат */
.msgs{display:flex;flex-direction:column;gap:10px;min-height:45vh;margin-bottom:14px;padding-top:4px}
.m{max-width:84%;padding:12px 15px;font-size:14.5px;
  border-radius:20px 20px 20px 6px;align-self:flex-start;white-space:pre-wrap;word-break:break-word;
  background:var(--grad-card);border:1px solid var(--line);
  box-shadow:0 4px 14px -6px rgba(0,0,0,.5);animation:pop .22s}
.m.me{align-self:flex-end;border-radius:20px 20px 6px 20px;font-weight:600;
  background:var(--grad-gold);color:#1a1206;border:0;
  box-shadow:0 6px 18px -5px rgba(255,201,77,.5)}
.send{display:flex;gap:8px;position:sticky;bottom:10px;padding:8px 0;
  background:linear-gradient(rgba(7,9,18,0),var(--bg) 30%)}
.send input{margin:0}
.sb{width:52px;border:0;border-radius:15px;cursor:pointer;font-size:20px;color:#1a1206;
  background:var(--grad-gold);box-shadow:0 6px 18px -5px rgba(255,201,77,.55);
  transition:transform .15s}
.sb:active{transform:scale(.92)}

.pic{width:100%;border-radius:16px;margin:8px 0;display:block;
  box-shadow:var(--sh);border:1px solid var(--line)}
/* интихоби усули пардохт */
.pmg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:8px 0 14px}
.pmt{display:flex;align-items:center;gap:9px;padding:10px 10px;min-height:60px;border-radius:17px;cursor:pointer;
  background:rgba(255,255,255,.04);border:1.5px solid var(--line);transition:all .2s}
.pmt:active{transform:scale(.97)}
.pmt b{font-size:13px;line-height:1.2;word-break:break-word}
.pmt .rd{width:20px;height:20px;border-radius:50%;border:2px solid #4a5378;flex:none;position:relative;transition:all .2s}
.pmt .ic{width:36px;height:36px;font-size:19px;border-radius:12px}
.pmt.on{border-color:var(--gold);background:rgba(255,201,77,.08);box-shadow:0 0 0 3px rgba(255,201,77,.12)}
.pmt.on .rd{border-color:var(--gold);background:var(--gold)}
.pmt.on .rd::after{content:"";position:absolute;left:5px;top:1px;width:5px;height:10px;border:solid #1a1206;border-width:0 2px 2px 0;transform:rotate(45deg)}
.pmt.opt{border-left:4px solid var(--oc,#3ddc97)}
.pmt.opt.on{border-color:var(--oc,#3ddc97);background:rgba(255,255,255,.06);box-shadow:0 0 0 3px rgba(255,255,255,.07)}
.pmt.opt.on .rd{border-color:var(--oc,#3ddc97);background:var(--oc,#3ddc97)}
.ov{position:fixed;inset:0;z-index:70;background:rgba(3,5,12,.74);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);
  display:flex;align-items:center;justify-content:center;padding:20px}

/* огоҳии кӯтоҳ (toast) */
.toast{position:fixed;left:50%;bottom:calc(100px + env(safe-area-inset-bottom));transform:translate(-50%,16px);
  opacity:0;pointer-events:none;z-index:60;max-width:min(420px,calc(100% - 32px));padding:13px 18px;
  border-radius:16px;font-size:14px;font-weight:700;text-align:center;
  background:rgba(20,26,46,.96);border:1px solid rgba(255,201,77,.45);
  box-shadow:0 12px 30px -8px rgba(0,0,0,.85);transition:all .28s cubic-bezier(.2,.9,.3,1)}
.toast.show{opacity:1;transform:translate(-50%,0)}
.toast.bad{border-color:rgba(255,107,107,.65);color:#ffb8b8}
.m .tm{font-size:10.5px;opacity:.55;margin-top:3px;text-align:right;font-weight:500}

/* боркунии зебо */
@keyframes skel{0%{background-position:100% 0}100%{background-position:0 0}}
.sk{height:86px;border-radius:var(--r);margin-bottom:12px;border:1px solid var(--line);
  background:linear-gradient(90deg,#141a2e 25%,#222c4b 37%,#141a2e 63%);
  background-size:300% 100%;animation:skel 1.4s ease infinite}
.sk.l{height:140px}
.sk.s{height:42px;border-radius:15px}
</style></head>
<body><div id="app"></div>
<script>
const API="https://clash-service.onrender.com"; 
const DEBUG=false; // true = дар хато тафсилоти кӯтоҳ нишон медиҳад; баъди санҷиш false кунед
const tg=Telegram.WebApp;tg.ready();tg.expand();
try{tg.setHeaderColor("#070912");tg.setBackgroundColor("#070912")}catch(e){}
const A=document.getElementById("app"),g=id=>document.getElementById(id);
const hap=()=>{try{tg.HapticFeedback.impactOccurred("light")}catch(e){}};
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const errTxt=e=>{const m=String((e&&(e.msg||e.message))||"");return e&&e.message=="429"?t("tooFast"):m=="banned"?t("banned"):e&&e.name=="AbortError"?t("timeout"):e&&e.message=="img"?t("imgBad"):t("errRetry")+(e&&/^\d{3}$/.test(e.message)?" ("+e.message+")":"")+(DEBUG&&m?" ["+m.slice(0,160)+"]":"")};
const api=async(p,b={})=>{const c=new AbortController(),to=setTimeout(()=>c.abort(),60000);let r;try{r=await fetch(API+p,{method:"POST",signal:c.signal,headers:{"Content-Type":"application/json"},body:JSON.stringify({...b,initData:tg.initData})})}finally{clearTimeout(to)}if(!r.ok){const e=new Error(r.status);e.msg=await r.text().catch(()=>"");throw e}return r.json()};

/* ---------- забон ---------- */
let lang="tg";
try{lang=localStorage.getItem("lang")||((tg.initDataUnsafe.user||{}).language_code=="ru"?"ru":"tg")}catch(e){}
const T={
tg:{load:"Бор шуда истодааст…",err:"Хато шуд.",errOpen:"Хато шуд. Барномаро дубора кушоед.",errRetry:"Хато шуд. Дубора кӯшиш кунед.",
 back:"← Бозгашт",save:"Нигоҳ доштан",send:"Фиристодан",som:"сомонӣ",hrs:"соат",
 n_o:"Фармоиш",n_a:"Эълон",n_f:"Финанс",n_s:"Хидмат",n_p:"Профил",
 admin:"Панели шумо",hello:"Салом,",f_all:"Ҳама",f_new:"Нав",f_run:"Дар ҷараён",f_done:"Тайёр",
 noact:"Фармоиши фаъол нест. 🛡️",empty:"Ин ҷо холӣ аст.",others:"Дигар",hide:"Пинҳон кардан",newreq:"+ Дархости нав",
 pick:"Хидматро интихоб кунед",from:"аз",nego:"Нархро ман мегӯям",noprice:"Нарх мувофиқа",
 note:"Шарҳ",shot:"Скриншот",fill:"Пур кунед: ",opt:"(ихтиёрӣ)",consent:"Мефаҳмам, ки барои ин хидмат аккаунт лозим аст ва Supercell онро манъ мекунад. Хавфи бан бар души ман.",consentNeed:"Розигиро тасдиқ кунед",sending:"Фиристода истодааст…",est:"Нархи тахминӣ",
 st_new:"Нав",st_priced:"Нарх интизор",st_unpaid:"Пардохт интизор",st_checking:"Санҷиши пардохт",st_working:"Дар кор",st_done:"Тайёр",st_rejected:"Рад шуд",st_cancelled:"Бекор шуд",
 status:"Статус",client:"Клиент",price:"Нарх",term:"Муддат",about:"тақрибан",
 priceLbl:"Нарх, сомонӣ",hoursLbl:"Чанд соат кор мекашад (прогресс худаш пур мешавад)",priceBtn:"Нарх фиристодан",estHint:"Нархи тахминӣ:",
 accept:"Тасдиқ",decline:"Рад кардан",finish:"Тайёр шуд",resultLbl:"Скриншоти натиҷа (ихтиёрӣ)",chat:"💬 Чат",
 shotLoad:"Скриншот бор мешавад…",shotFail:"Скриншот кушода нашуд.",
 rate:"Баҳо диҳед",rateNeed:"Баҳо интихоб кунед.",reviewPh:"Шарҳ (ихтиёрӣ)",
 payTitle:"Пардохт",payEmpty:"Реквизитҳо ҳоло нест, дар чат пурсед.",receiptLbl:"Квитансияро бор кунед",receiptNeed:"Квитансияро интихоб кунед.",sendReceipt:"Квитансияро фиристодан",checkingMsg:"Квитансия санҷида истодааст. Интизор шавед.",payOk:"Пардохт гирифта шуд",payBad:"Квитансия нодуруст",receiptTitle:"Квитансия",resultTitle:"Натиҷа",addResult:"Илова кардани расми натиҷа",
 cancel:"Бекор кардан",cancelAsk:"Фармоиш бекор шавад?",reasonPh:"Сабаби бекор кардан (ихтиёрӣ)",reasonLbl:"Сабаб:",
 chatT:"Чат",msgPh:"Паём нависед",noMsgs:"Ҳоло паём нест.",q1:"Кор оғоз шуд",q2:"Имрӯз тайёр мешавад",q3:"Скриншоти нави базаро фиристед",
 a_new:"Эълони нав",a_title:"Сарлавҳа",a_text:"Матн",a_pin:"Пин кардан (дар боло мемонад)",a_send:"Ба ҳама фиристодан",a_imp:"📌 Муҳим",a_del:"🗑 Нест кардан",a_ask:"Нест карда шавад?",a_none:"Ҳоло эълон нест. 📢",
 f_week:"Даромади 7 рӯз",f_month:"Дар 30 рӯз",f_total:"Ҳамагӣ",f_work:"Дар кор (нарх)",f_cnt:"Фармоиши тайёр",
 p_my:"Профили ман",p_master:"Мутахассис",p_edit:"✏️ Таҳрири профил",p_editT:"Таҳрири профил",p_photo:"Расм",p_name:"Ном",p_about:"Дар бораи худ",p_rating:"Рейтинг",p_done:"Фармоиши тайёр",p_rev:"Шарҳҳо",p_norev:"Ҳоло шарҳ нест.",nameNeed:"Ном нависед",
 s_hint:"✏️ барои таҳрири ном, расм ва форма. Ҷевон барои фаъол ё хомӯш кардан.",s_new:"+ Хидмати нав",s_editT:"Таҳрири хидмат",s_newT:"Хидмати нав",s_photo:"Расми хидмат",s_emoji:"Эмоҷӣ (агар расм набошад)",
 s_name:"Ном (барои ду забон: Тоҷикӣ / Русӣ)",s_price:"Нарх \"аз ... сомонӣ\" (холӣ = мувофиқа)",s_unit:"Нарх барои 1 воҳид (ҳисобкунак; холӣ = ҳисобкунак нест)",
 s_fields:"Майдонҳои форма: ҳар сатр як майдон. Нишонаҳо дар охир: (ихтиёрӣ); (аз) = сатҳи ҳозира; (то) = сатҳи дилхоҳ; (шумора) = шумора. Барои ду забон: Тоҷикӣ / Русӣ",
 s_acc:"Барои ин хидмат аккаунти клиент лозим аст (огоҳии бан нишон дода мешавад)",s_act:"Фаъол (клиентон мебинанд)",s_delimg:"Расмро нест кардан",s_payT:"Реквизитҳои пардохт (клиент баъди тасдиқи нарх мебинад)",s_payPh:"Масалан: Alif 1234 5678 …, ном",s_saved:"Нигоҳ дошта шуд ✓",
 now:"ҳозир",m:" дақ пеш",h:" соат пеш",d:" рӯз пеш",left:"боқӣ: ",timeUp:"вақт тамом шуд",mn:"дақ",s_paycode:"Рамзи шарҳ (QY-рақам) дар пардохт: нишон додан (барои ҳамаи усулҳо)",pmCode:"Барои ин усул рамзи шарҳ лозим аст (хомӯш кунед, агар усул шарҳ надорад, масалан USDT)",fixedMode:"⚡ Нархи тайёр",calcMode:"📝 Ҳисоб бо сатҳ",pickOpt:"Яке аз интихобҳоро интихоб кунед.",orderPay:"Фармоиш ва пардохт",s_opts:"Нархномаи тайёр (барои як сатҳ): ҳар сатр як интихоб. Шакл: Ном = нарх | соат | ранг. Намуна: Девори 18 = 12 | 2 | сабз. Соат ва ранг ихтиёрӣ; рангҳо: тиллоӣ, сабз, кабуд, бунафш, сурх, фирӯза. Барои ду забон: Тоҷикӣ / Русӣ",yes:"Ҳа",no:"Не",payTo:"Реквизит (рақам):",copy:"📋 Нусха кардан",pmIcon:"Эмоҷӣ (агар расм набошад)",pmPhoto:"Расм ё логотип",payAmount:"Маблағи пардохт",pmT:"Усулҳои пардохт",pmNew:"+ Усули нав",pmEditT:"Усули пардохт",pmTitle:"Ном (масалан Alif, USDT TRC20)",pmCountry:"Кишвар (ихтиёрӣ)",pmCur:"Асъор (сомонӣ, USDT, USD ...)",pmRate:"1 воҳиди асъор = чанд сомонӣ",pmDet:"Реквизит (рақами корт, суроғаи ҳамён, ном, шабака)",pmDel:"Нест кардан",doneCnt:"фармоиши анҷомшуда",loyal:"Тахфифи доимӣ барои ин клиент, %",auditBtn:"📜 Журнали амалҳо",auditEmpty:"Журнал холӣ аст.",promoDays:"Чанд рӯз амал мекунад (ихтиёрӣ)",au_price:"Нарх гузошта шуд",au_pay_ok:"Пардохт тасдиқ шуд",au_pay_bad:"Квитансия рад шуд",au_finish:"Фармоиш анҷом ёфт",au_cancel:"Бекор шуд",au_ban:"Клиент манъ шуд",au_unban:"Клиент бозгардонида шуд",au_loyalty:"Тахфифи доимӣ",au_share:"Нашр дар канал",au_settings:"Танзимот иваз шуд",payCode:"Дар шарҳи пардохт ҳатман нависед:",payCodeA:"Рамзи пардохт ва маблағ (санҷед, ки дар бонк чунин омадааст):",tooFast:"Хеле зуд-зуд. Каме интизор шавед.",banned:"Дастрасии шумо маҳдуд аст.",timeout:"Алоқа суст аст. Дубора кӯшиш кунед.",banUser:"🚫 Манъ кардани клиент",unbanUser:"✅ Бозгардонидани клиент",banAsk:"Иҷро шавад?",offLbl:"Тахфифи шумо, сомонӣ (ихтиёрӣ)",finalP:"Нархи ниҳоӣ",s_store:"Гурӯҳи нигоҳдорӣ барои расмҳо (ID, масалан -1001234567890)",s_storeHint:"Гурӯҳи Telegram созед, мавзӯъҳоро (Topics) фаъол кунед, ботро админ кунед, дар гурӯҳ /id нависед ва рақамро ин ҷо гузоред. Танҳо фармоишҳои муваффақ ба гурӯҳ мераванд (до/после, шарҳ, чек). Бекоршудаҳо намераванд.",s_test:"Санҷиш",s_migr:"Фармоишҳои анҷомшударо ба архив гузоштан",s_ok:"Кор мекунад ✓",s_noForum:"Мавзӯъҳо фаъол нестанд, ҳештегҳо истифода мешаванд.",s_left:"Боқӣ монд:",s_done:"Ҳамааш интиқол ёфт ✓",imgBad:"Расм кушода нашуд. Расми дигар (JPG ё PNG) интихоб кунед.",busy:"Ҳоло қабули фармоиш баста аст. Баъдтар кӯшиш кунед.",queue:"Дар навбат:",limit:"Шумо аллакай фармоишҳои кушодаи зиёд доред. Аввал онҳо анҷом шаванд.",promoLbl:"Промокод (ихтиёрӣ)",promoBad:"Промокод нодуруст ё тамом шудааст.",rules:"📜 Қоидаҳо",rulesEmpty:"Қоидаҳо ҳоло нест.",workHrs:"Соатҳои корӣ:",disc:"Тахфиф",refT:"Дӯстонро даъват кунед",refTxt:"Дӯсти нав 10% тахфиф мегирад ва шумо ҳам 10% баъди аввалин фармоиши ӯ.",refCopy:"Нусха кардан",refShare:"Фиристодан",copied:"Нусха шуд ✓",tagP:"Теги бозингар",tagC:"Теги клан",repeat:"🔁 Такрор",search:"🔍 Ҷустуҷӯ: ном, #рақам",allowShare:"Иҷозат медиҳам, ки расми натиҷа бе ном дар канал нашр шавад",shareBtn:"📣 Ба канал фиристодан",shared:"Нашр шуд ✓",shareFail:"Нашр нашуд. Бот бояд админи канал бошад.",repSvc:"Аз рӯи хидмат",repTop:"Беҳтарин клиентон",export:"📤 Нусхаи база ба Telegram",exported:"Фиристода шуд ✓",s_busy:"Қабули фармоишро бастан",s_max:"Ҳадди фармоишҳои кушода барои як клиент",s_hours:"Соатҳои корӣ, масалан 09:00-22:00 (вақти Душанбе)",s_away:"Паёми худкор берун аз соатҳои корӣ (Тоҷикӣ / Русӣ)",s_chan:"Канал барои нашри натиҷаҳо (@ном; бот бояд админи канал бошад)",s_rules:"Қоидаҳо: матни тоҷикӣ, баъд сатри ---, баъд матни русӣ",promoT:"Промокодҳо",promoAdd:"Илова кардан",promoUses:"маротиба"},
fillProf:"⚡ Пур кардан аз профил",
  ru:{load:"Загрузка…",err:"Ошибка.",errOpen:"Ошибка. Откройте приложение заново.",errRetry:"Ошибка. Попробуйте ещё раз.",
 back:"← Назад",save:"Сохранить",send:"Отправить",som:"сомони",hrs:"ч",
 n_o:"Заказы",n_a:"Новости",n_f:"Финансы",n_s:"Услуги",n_p:"Профиль",
 admin:"Ваша панель",hello:"Привет,",f_all:"Все",f_new:"Новые",f_run:"В процессе",f_done:"Готово",
 noact:"Активных заказов нет. 🛡️",empty:"Здесь пусто.",others:"Остальные",hide:"Скрыть",newreq:"+ Новый заказ",
 pick:"Выберите услугу",from:"от",nego:"Цену назову я",noprice:"Цена договорная",
 note:"Комментарий",shot:"Скриншот",fill:"Заполните: ",opt:"(необяз.)",consent:"Я понимаю, что для этой услуги нужен аккаунт, а Supercell это запрещает. Риск бана на мне.",consentNeed:"Подтвердите согласие",sending:"Отправка…",est:"Примерная цена",
 st_new:"Новый",st_priced:"Ждёт цену",st_unpaid:"Ждёт оплату",st_checking:"Проверка оплаты",st_working:"В работе",st_done:"Готов",st_rejected:"Отклонён",st_cancelled:"Отменён",
 status:"Статус",client:"Клиент",price:"Цена",term:"Срок",about:"около",
 priceLbl:"Цена, сомони",hoursLbl:"Сколько часов займёт (прогресс заполнится сам)",priceBtn:"Отправить цену",estHint:"Примерно:",
 accept:"Принять",decline:"Отклонить",finish:"Готово",resultLbl:"Скриншот результата (необяз.)",chat:"💬 Чат",
 shotLoad:"Загрузка скриншота…",shotFail:"Не удалось открыть скриншот.",
 rate:"Оцените",rateNeed:"Выберите оценку.",reviewPh:"Отзыв (необяз.)",
 payTitle:"Оплата",payEmpty:"Реквизитов пока нет, спросите в чате.",receiptLbl:"Загрузите квитанцию",receiptNeed:"Выберите квитанцию.",sendReceipt:"Отправить квитанцию",checkingMsg:"Квитанция проверяется. Подождите.",payOk:"Оплата получена",payBad:"Квитанция не подходит",receiptTitle:"Квитанция",resultTitle:"Результат",addResult:"Добавить фото результата",
 cancel:"Отменить",cancelAsk:"Отменить заказ?",reasonPh:"Причина отмены (необяз.)",reasonLbl:"Причина:",
 chatT:"Чат",msgPh:"Напишите сообщение",noMsgs:"Сообщений пока нет.",q1:"Работа началась",q2:"Сегодня будет готово",q3:"Пришлите новый скриншот базы",
 a_new:"Новое объявление",a_title:"Заголовок",a_text:"Текст",a_pin:"Закрепить (останется вверху)",a_send:"Отправить всем",a_imp:"📌 Важно",a_del:"🗑 Удалить",a_ask:"Удалить?",a_none:"Объявлений пока нет. 📢",
 f_week:"Доход за 7 дней",f_month:"За 30 дней",f_total:"Всего",f_work:"В работе (сумма)",f_cnt:"Выполнено заказов",
 p_my:"Мой профиль",p_master:"Мастер",p_edit:"✏️ Изменить профиль",p_editT:"Изменить профиль",p_photo:"Фото",p_name:"Имя",p_about:"О себе",p_rating:"Рейтинг",p_done:"Выполнено",p_rev:"Отзывы",p_norev:"Отзывов пока нет.",nameNeed:"Введите имя",
 s_hint:"✏️ изменить название, фото и форму. Переключатель включает или выключает услугу.",s_new:"+ Новая услуга",s_editT:"Изменить услугу",s_newT:"Новая услуга",s_photo:"Фото услуги",s_emoji:"Эмодзи (если нет фото)",
 s_name:"Название (для двух языков: Тоҷикӣ / Русский)",s_price:"Цена «от … сомони» (пусто = договорная)",s_unit:"Цена за 1 единицу (для калькулятора; пусто = без калькулятора)",
 s_fields:"Поля формы: каждое с новой строки. Пометки в конце: (ихтиёрӣ) = необязательно; (аз) = текущий уровень; (то) = нужный уровень; (шумора) = количество. Для двух языков: Тоҷикӣ / Русский",
 s_acc:"Для этой услуги нужен аккаунт клиента (показывать предупреждение о бане)",s_act:"Включена (клиенты видят)",s_delimg:"Удалить фото",s_payT:"Реквизиты для оплаты (клиент увидит после подтверждения цены)",s_payPh:"Например: Alif 1234 5678 …, имя",s_saved:"Сохранено ✓",
 now:"только что",m:" мин назад",h:" ч назад",d:" дн назад",left:"осталось: ",timeUp:"время вышло",mn:"мин",s_paycode:"Код в комментарии к платежу (QY-номер): показывать (для всех способов)",pmCode:"Для этого способа нужен код в комментарии (выключите, если у способа нет комментария, например USDT)",fixedMode:"⚡ Фикс. цена",calcMode:"📝 Расчёт по уровням",pickOpt:"Выберите один из вариантов.",orderPay:"Заказать и оплатить",s_opts:"Готовые цены (для одного уровня): каждая строка — вариант. Формат: Название = цена | часы | цвет. Пример: Стена 18 = 12 | 2 | сабз. Часы и цвет необязательны; цвета: тиллоӣ, сабз, кабуд, бунафш, сурх, фирӯза (золотой, зелёный, синий, фиолетовый, красный, бирюзовый). Для двух языков: Тоҷикӣ / Русский",yes:"Да",no:"Нет",payTo:"Реквизиты:",copy:"📋 Копировать",pmIcon:"Эмодзи (если нет фото)",pmPhoto:"Фото или логотип",payAmount:"Сумма к оплате",pmT:"Способы оплаты",pmNew:"+ Новый способ",pmEditT:"Способ оплаты",pmTitle:"Название (например Alif, USDT TRC20)",pmCountry:"Страна (необяз.)",pmCur:"Валюта (сомони, USDT, USD ...)",pmRate:"1 единица валюты = сколько сомони",pmDet:"Реквизиты (номер карты, адрес кошелька, имя, сеть)",pmDel:"Удалить",doneCnt:"выполненных заказов",loyal:"Постоянная скидка этому клиенту, %",auditBtn:"📜 Журнал действий",auditEmpty:"Журнал пуст.",promoDays:"Сколько дней действует (необяз.)",au_price:"Назначена цена",au_pay_ok:"Оплата подтверждена",au_pay_bad:"Квитанция отклонена",au_finish:"Заказ завершён",au_cancel:"Отменён",au_ban:"Клиент заблокирован",au_unban:"Клиент разблокирован",au_loyalty:"Постоянная скидка",au_share:"Публикация в канале",au_settings:"Изменены настройки",payCode:"В комментарии к платежу обязательно укажите:",payCodeA:"Код платежа и сумма (проверьте, что в банке пришло так же):",tooFast:"Слишком часто. Подождите немного.",banned:"Доступ ограничен.",timeout:"Слабая связь. Попробуйте ещё раз.",banUser:"🚫 Заблокировать клиента",unbanUser:"✅ Разблокировать клиента",banAsk:"Выполнить?",offLbl:"Ваша скидка, сомони (необяз.)",finalP:"Итоговая цена",s_store:"Группа-хранилище для фото (ID, например -1001234567890)",s_storeHint:"Создайте группу в Telegram, включите темы (Topics), сделайте бота админом, напишите в группе /id и вставьте число сюда. В группу попадают только успешные заказы (до/после, отзыв, чек). Отменённые не попадают.",s_test:"Проверить",s_migr:"Отправить завершённые заказы в архив",s_ok:"Работает ✓",s_noForum:"Темы не включены, используются хештеги.",s_left:"Осталось:",s_done:"Всё перенесено ✓",imgBad:"Не удалось открыть фото. Выберите другое (JPG или PNG).",busy:"Приём заказов сейчас закрыт. Попробуйте позже.",queue:"В очереди:",limit:"У вас уже много открытых заказов. Дождитесь их завершения.",promoLbl:"Промокод (необяз.)",promoBad:"Промокод неверный или закончился.",rules:"📜 Правила",rulesEmpty:"Правил пока нет.",workHrs:"Рабочие часы:",disc:"Скидка",refT:"Пригласите друзей",refTxt:"Новый друг получает скидку 10%, и вы тоже 10% после его первого заказа.",refCopy:"Копировать",refShare:"Отправить",copied:"Скопировано ✓",tagP:"Тег игрока",tagC:"Тег клана",repeat:"🔁 Повторить",search:"🔍 Поиск: имя, #номер",allowShare:"Разрешаю опубликовать фото результата без имени в канале",shareBtn:"📣 Отправить в канал",shared:"Опубликовано ✓",shareFail:"Не опубликовано. Бот должен быть админом канала.",repSvc:"По услугам",repTop:"Лучшие клиенты",export:"📤 Резервная копия в Telegram",exported:"Отправлено ✓",s_busy:"Закрыть приём заказов",s_max:"Лимит открытых заказов на клиента",s_hours:"Рабочие часы, например 09:00-22:00 (время Душанбе)",s_away:"Автоответ вне рабочих часов (Тоҷикӣ / Русский)",s_chan:"Канал для публикации результатов (@имя; бот должен быть админом)",s_rules:"Правила: текст на тоҷикском, затем строка ---, затем текст на русском",promoT:"Промокоды",promoAdd:"Добавить",promoUses:"раз", fillProf:"⚡ Заполнить из профиля",} };
const WD={tg:["Яш","Дш","Сш","Чш","Пш","Ҷм","Шб"],ru:["Вс","Пн","Вт","Ср","Чт","Пт","Сб"]};
const t=k=>T[lang][k]??T.tg[k]??k;
const loc=s=>{const p=String(s).split(" / ");return p.length>1?(lang=="ru"?p[1]:p[0]).trim():String(s)};
function setLang(l){lang=l;try{localStorage.setItem("lang",l)}catch(e){}api("/api/me",{lang:l}).catch(()=>{});home()}

const LEG={th:"Town Hall",cur:"Сатҳи ҳозира / Текущий уровень",to:"Сатҳи дилхоҳ / Нужный уровень",tag:"Теги клан / Тег клана",what:"Чӣ / Что",times:"Чанд маротиба / Сколько раз",n:"Шумораи ҳамла / Кол-во атак",hall:"Capital Hall",title:"Чӣ мехоҳед / Что нужно",budget:"Буҷет / Бюджет"};
const COL={new:"#FF8A8A",priced:"#F5B83D",unpaid:"#F5B83D",checking:"#D9A8FF",working:"#9DBBFF",done:"#4CC38A",rejected:"#9AA0C0",cancelled:"#9AA0C0"};
const tag=s=>`<span class="tag" style="color:${COL[s]||COL.new}">${t("st_"+(COL[s]?s:"new"))}</span>`;
let me=null,orders=[],SVC={},SET={},poll=null,rate=0,flt="all",more=false,svImg=null,avImg=null,lastN=-1,qs="",chatImgs={},attImg=null,svcAt=0,sig="",UST={},PM=[],PMA=[],selPM=0,FM="opt",selOpt=-1;const B={};
const sv=k=>SVC[k]||{name:k,icon:"🛠️",fields:[]};
const ic=(s,z=40)=>`<div class="ic" style="width:${z}px;height:${z}px;font-size:${Math.round(z*.55)}px">${s.image?`<img src="${esc(s.image)}" alt="">`:esc(s.icon||"🛠️")}</div>`;
const ago=iso=>{const m=Math.floor((Date.now()-Date.parse(iso))/6e4);return m<1?t("now"):m<60?m+t("m"):m<1440?Math.floor(m/60)+t("h"):Math.floor(m/1440)+t("d")};
const cd='class="card" style="cursor:default"';
function prog(o){
 if(o.status!="working"||!o.started_at||!(+o.hours>0))return "";
 const tot=o.hours*36e5,el=Date.now()-Date.parse(o.started_at),p=Math.min(100,Math.max(0,el/tot*100)),left=Math.max(0,tot-el);
 const h=Math.floor(left/36e5),m=Math.floor(left%36e5/6e4);
 return `<div class="bar"><i style="width:${p.toFixed(1)}%"></i></div><div class="mut">${Math.floor(p)}% · ${p>=100?t("timeUp"):t("left")+(h?h+" "+t("hrs")+" ":"")+m+" "+t("mn")}</div>`;
}
const NI={
 o:'<svg viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="3.5"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
 a:'<svg viewBox="0 0 24 24"><path d="M6 9a6 6 0 0 1 12 0c0 6 2 7 2 7H4s2-1 2-7"/><path d="M10 20a2 2 0 0 0 4 0"/></svg>',
 f:'<svg viewBox="0 0 24 24"><path d="M5 20V11M12 20V4M19 20v-6"/></svg>',
 s:'<svg viewBox="0 0 24 24"><rect x="3" y="3" width="7.5" height="7.5" rx="2.2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2.2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2.2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2.2"/></svg>',
 p:'<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.5-6 8-6s8 2 8 6"/></svg>'};
const SK=(n=3)=>Array.from({length:n},(_,i)=>`<div class="sk${i==0?" l":""}"></div>`).join("");
function ask(m,cb){const d=document.createElement("div");d.className="ov";
 d.innerHTML=`<div class="card" style="cursor:default;max-width:340px;width:100%;animation:pop .2s"><div style="font-size:16px;font-weight:700;margin-bottom:16px;line-height:1.4">${esc(m)}</div><div class="grid"><button class="btn g" style="margin:0" id="ov_n">${t("no")}</button><button class="btn" style="margin:0" id="ov_y">${t("yes")}</button></div></div>`;
 document.body.appendChild(d);
 d.querySelector("#ov_n").onclick=()=>{d.remove();cb(false)};d.querySelector("#ov_y").onclick=()=>{d.remove();cb(true)}}
function toast(m,bad){let d=g("toast");if(!d){d=document.createElement("div");d.id="toast";document.body.appendChild(d)}
 d.textContent=m;d.className="toast show"+(bad?" bad":"");clearTimeout(d._t);d._t=setTimeout(()=>{d.className="toast"},2800)}
const tm=iso=>{try{return new Date(iso).toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"})}catch(e){return""}};
const slaTag=o=>{if(!me.admin||(o.status!="new"&&o.status!="checking"))return"";const h=(Date.now()-Date.parse(o.status_at||o.created_at))/36e5;
 return h>=2?` · <span style="color:${h>=6?"var(--bad)":"var(--gold)"}">⏰ ${Math.floor(h)} ${t("hrs")}</span>`:""};
const payCode=o=>"QY-"+(+o.id);
const clientCard=o=>{const s=UST[o.user_id]||{done:0,sum:0,bad:0},l=+(o.users&&o.users.loyalty_pct)||0;
 return `<div class="card" style="cursor:default;margin-top:10px"><div class="row"><b>${s.done>=5?"🎖 ":""}✔ ${s.done} ${t("doneCnt")}${s.bad?` · <span style="color:var(--bad)">✕ ${s.bad}</span>`:""}</b><span class="gold">${s.sum} ${t("som")}</span></div><label style="margin-top:10px">${t("loyal")}</label><div class="send" style="position:static;padding:0;background:none"><input id="lp" type="number" min="0" max="50" value="${l}"><button class="sb" style="width:auto;padding:0 18px;font-size:14px;font-weight:800" onclick="setLoyal(${+o.user_id})">OK</button></div></div>`};
const todo=o=>me.admin?(o.status=="new"||o.status=="checking"):(o.status=="priced"||o.status=="unpaid"||(o.status=="done"&&!o.reviewed));
const nav=k=>{
 const nb=orders.filter(o=>todo(o)||o.unread>0).length;
 const L=[["o","home",nb],["a","ann",0]];
 if(me.admin)L.push(["f","fin",0],["s","svc",0]);
 L.push(["p","prof",0]);
 return `<div class="lang"><span class="chip${lang=="tg"?" on":""}" onclick="setLang('tg')">ТҶ</span><span class="chip${lang=="ru"?" on":""}" onclick="setLang('ru')">РУ</span></div><div class="nav">`+
  L.map(([i,f,n])=>`<span class="${k==i?"on":""}" onclick="hap();${f}()">${NI[i]}${t("n_"+i)}${n?`<i>${n}</i>`:""}</span>`).join("")+"</div>"};
const wait=k=>{clearInterval(poll);A.innerHTML=nav(k)+SK(3)};
const fail=k=>{A.innerHTML=nav(k)+`<p>${t("err")}</p>`};
const run=async(p,b)=>{const k="run"+p+JSON.stringify(b);if(B[k])return;B[k]=1;try{await api(p,b);home()}catch(e){toast(errTxt(e),1)}finally{delete B[k]}};
const loadSvc=async()=>{const s=await api("/api/services");SVC={};s.items.forEach(x=>SVC[x.key]=x);svcAt=Date.now()};
const mkSig=()=>orders.map(x=>[x.id,x.status,x.price,x.unread,x.started_at,x.reviewed,x.hours,x.base_price,x.est_price,x.disc_pct,x.cancel_reason].join()).join("|")+"|"+SET.busy+SET.queue;

/* ---------- расмҳо ---------- */
const shrink=f=>new Promise((res,rej)=>{const i=new Image();i.onload=()=>{const k=Math.min(1,1280/Math.max(i.width,i.height)),c=document.createElement("canvas");c.width=i.width*k;c.height=i.height*k;c.getContext("2d").drawImage(i,0,0,c.width,c.height);res(c.toDataURL("image/jpeg",.75))};i.onerror=()=>rej(new Error("img"));i.src=URL.createObjectURL(f)});
const thumb=f=>new Promise((res,rej)=>{const i=new Image();i.onload=()=>{const c=document.createElement("canvas"),S=128;c.width=c.height=S;const x=c.getContext("2d");x.fillStyle="#262B55";x.fillRect(0,0,S,S);const m=Math.min(i.width,i.height);x.drawImage(i,(i.width-m)/2,(i.height-m)/2,m,m,0,0,S,S);res(c.toDataURL("image/jpeg",.8))};i.onerror=()=>rej(new Error("img"));i.src=URL.createObjectURL(f)});
function showPic(box,src){const im=new Image();im.src=src;im.className="pic";im.onclick=()=>zoom(src);box.appendChild(im)}
function zoom(src){const d=document.createElement("div");d.style.cssText="position:fixed;inset:0;background:#000;z-index:9;display:flex;align-items:center;justify-content:center";
 const im=new Image();im.src=src;im.style.cssText="max-width:100%;max-height:100%";d.appendChild(im);d.onclick=()=>d.remove();document.body.appendChild(d)}

/* ---------- ҳисобкунак ---------- */
function estimate(s,vals){
 if(!s.unit_price)return null;let fr=null,to=null,ct=null;
 s.fields.forEach((f,i)=>{const n=parseFloat(vals[i]),v=isNaN(n)?null:n;if(f.role=="from")fr=v;else if(f.role=="to")to=v;else if(f.role=="count")ct=v});
 if(fr!==null&&to!==null)return Math.max(0,to-fr)*s.unit_price;
 if(ct!==null)return Math.max(0,ct)*s.unit_price;
 return null;
}
function calcEst(k){const s=SVC[k],e=estimate(s,s.fields.map((f,i)=>g("f_"+i).value));g("est").textContent=e===null?"":t("est")+": "+e+" "+t("som")}

  function fillFromProf(k){
 const s=SVC[k];if(!s)return;
 s.fields.forEach((f,i)=>{
  const el=g("f_"+i);if(!el||f.type=="number")return;
  const L=f.label.toLowerCase();
  if(/клан|clan/.test(L)&&me.clan_tag)el.value=me.clan_tag.startsWith("#")?me.clan_tag:"#"+me.clan_tag;
  else if((/тег|tag|игрок|бозингар/.test(L))&&!/town|hall/.test(L)&&me.tag)el.value=me.tag.startsWith("#")?me.tag:"#"+me.tag;
 });
 toast(t("s_saved"));
}

/* ---------- рӯйхати фармоишҳо ---------- */
const grp=o=>o.status=="new"?"new":["priced","unpaid","checking","working"].includes(o.status)?"run":o.status=="done"?"done":"rej";

  function card(o){
 const s=sv(o.service);
 const pf=priceFmt(o);
 const delBtn=me.admin?`<span style="cursor:pointer;font-size:16px;padding:2px 4px;opacity:.75;flex:none" onclick="delOrder(${+o.id},event)">🗑️</span>`:"";
 return `<div class="card" style="border-left:4px solid ${COL[o.status]||COL.new}" onclick="detail(${+o.id})"><div class="row"><div style="display:flex;gap:10px;align-items:center">${ic(s)}<div><b>${esc(loc(s.name))}</b><div class="mut">#${+o.id} · ${ago(o.created_at)}${me.admin?" · @"+esc(o.users?.username||o.users?.name||o.user_id)+((UST[o.user_id]||{}).done?" · ✔"+UST[o.user_id].done:"")+slaTag(o):""}</div></div></div><div style="display:flex;flex-direction:column;align-items:flex-end;gap:6px">${o.unread?`<span class="tag" style="color:var(--gold)">💬 ${+o.unread}</span> `:""}${tag(o.status)}</div></div>${(pf||delBtn)?`<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:10px;margin-top:8px">${pf}<span></span>${delBtn}</div>`:""}${prog(o)}</div>`;
}
  
  async function home(){
 clearInterval(poll);
 A.innerHTML=(me?nav("o"):'<div class="sk s" style="width:55%;margin-top:34px"></div>')+SK(4);
 try{const [m,o,st]=await Promise.all([me?null:api("/api/me",{lang}),api("/api/orders"),api("/api/settings"),Object.keys(SVC).length&&Date.now()-svcAt<12e4?null:loadSvc()]);if(m)me=m;orders=o.orders;UST=o.stats||{};SET=st;sig=mkSig()}
 catch(e){if(e.msg=="banned"){A.innerHTML=`<p style="padding:30px 0">${t("banned")}</p>`;return}A.innerHTML=`<p style="padding:20px 0">${t("errOpen")}</p>`+(DEBUG?`<p class="mut">${esc(String(e.msg||e.message).slice(0,200))}</p>`:"");return}
 listView();
}
function lstHTML(){
 const q=qs.trim().toLowerCase();
 if(q){
  const m=orders.filter(o=>("#"+o.id+" "+loc(sv(o.service).name)+" "+(o.users?.username||"")+" "+(o.users?.name||"")+" "+(o.note||"")).toLowerCase().includes(q));
  return m.map(card).join("")||`<p class="mut">${t("empty")}</p>`;
 }
 if(flt=="all"){
  const act=orders.filter(o=>grp(o)=="new"||grp(o)=="run"),rest=orders.filter(o=>grp(o)=="done"||grp(o)=="rej");
  let b=act.map(card).join("")||`<p class="mut">${t("noact")}</p>`;
  if(rest.length)b+=`<div class="chip" style="display:inline-block;margin-bottom:10px" onclick="more=!more;listView()">${more?t("hide")+" ▴":t("others")+" ("+rest.length+") ▾"}</div>`+(more?rest.map(card).join(""):"");
  return b;
 }
 return orders.filter(o=>grp(o)==flt).map(card).join("")||`<p class="mut">${t("empty")}</p>`;
}
function listView(){
 const c=k=>orders.filter(o=>grp(o)==k).length;
 const chips=[["all",t("f_all"),orders.length],["new",t("f_new"),c("new")],["run",t("f_run"),c("run")],["done",t("f_done"),c("done")]];
 const bz=SET.busy=="1",qn=+SET.queue||0;
 const admBar=me.admin?`<div class="chips" style="margin-bottom:10px"><span class="chip" onclick="flt='new';listView()">🆕 Нав: ${orders.filter(o=>o.status=='new').length}</span><span class="chip" style="border-color:var(--gold)" onclick="flt='run';listView()">💳 Чек: ${orders.filter(o=>o.status=='checking').length}</span><span class="chip" onclick="flt='run';listView()">⚙️ Дар кор: ${orders.filter(o=>o.status=='working').length}</span></div>`:"";
A.innerHTML=nav("o")+luckBanner()+`<h2>${me.admin?t("admin"):t("hello")+" "+esc(me.name)}</h2>`+admBar+
 (!me.admin&&bz?`<div class="card" style="cursor:default;border-left:4px solid var(--bad)">${t("busy")}</div>`:"")+
 (!me.admin&&qn?`<p class="mut">${t("queue")} ${qn}</p>`:"")+
 `<input id="q" placeholder="${t("search")}" value="${esc(qs)}" oninput="qs=this.value;g('lst').innerHTML=lstHTML()" style="margin-bottom:10px">`+
 `<div class="chips">${chips.map(([k,l,n])=>`<span class="chip${flt==k?" on":""}" onclick="hap();flt='${k}';listView()">${l} ${n}</span>`).join("")}</div><div id="lst">${lstHTML()}</div>`+
 (me.admin||bz?"":`<button class="btn" onclick="pick()">${t("newreq")}</button>`);
}
function pick(){
 const it=Object.values(SVC).filter(x=>x.active);
 A.innerHTML=`<span class="back" onclick="home()">${t("back")}</span><h2>${t("pick")}</h2><div style="margin-bottom:12px"><span class="chip" onclick="rules()">${t("rules")}</span></div><div class="grid">`+
  it.map(s=>`<div class="sv${s.key=="custom"?" x":""}" onclick="openForm('${esc(s.key)}')">${ic(s,46)}<b style="display:block;margin-top:8px">${esc(loc(s.name))}</b><div class="mut">${s.price?t("from")+" "+(+s.price)+" "+t("som"):t("nego")}</div></div>`).join("")+"</div>";
}
function openForm(k){selOpt=-1;FM=(SVC[k].options||[]).length?"opt":"calc";form(k)}
function setFm(k,m){FM=m;selOpt=-1;form(k)}
function pickOpt(i,k){selOpt=i;document.querySelectorAll(".pmt.opt").forEach((el,j)=>el.classList.toggle("on",j==i));
 const x=SVC[k].options[i],d=Math.max(+me.discount||0,+me.loyalty||0),f=Math.floor((x.price*(100-d)+50)/100);
 g("optp").textContent=t("finalP")+": "+x.price+(d?" → −"+d+"% = "+f:"")+" "+t("som")}
function form(k){
 const s=SVC[k],ops=s.options||[],om=ops.length&&FM=="opt";
 A.innerHTML=`<span class="back" onclick="pick()">${t("back")}</span><div style="display:flex;gap:10px;align-items:center;margin:4px 0 4px">${ic(s,42)}<h2 style="margin:0">${esc(loc(s.name))}</h2></div>`+
  (ops.length?`<div class="chips" style="margin-top:12px"><span class="chip${om?" on":""}" onclick="setFm('${esc(k)}','opt')">${t("fixedMode")}</span><span class="chip${om?"":" on"}" onclick="setFm('${esc(k)}','calc')">${t("calcMode")}</span></div>`:"")+
  (om?`<div class="pmg">${ops.map((x,i)=>`<div class="pmt opt${i==selOpt?" on":""}" style="--oc:${OPH[x.color]||OPH.green}" onclick="pickOpt(${i},'${esc(k)}')"><span class="rd"></span><div><b>${esc(loc(x.label))}</b><div style="color:var(--oc);font-weight:700;font-size:13px;margin-top:2px">${+x.price} ${t("som")}${+x.hours?" · "+(+x.hours)+" "+t("hrs"):""}</div></div></div>`).join("")}</div><div class="gold" id="optp" style="margin-bottom:6px"></div>`
   :s.fields.map((f,i)=>`<label>${esc(loc(f.label))}${f.opt?" "+t("opt"):""}</label><input id="f_${i}" type="${f.type=="number"?"number":"text"}" inputmode="${f.type=="number"?"numeric":"text"}" oninput="calcEst('${esc(k)}')">`).join("")+`<div class="gold" id="est" style="margin-top:12px"></div>`)+
  (Math.max(+me.discount||0,+me.loyalty||0)?`<div class="mut">${t("disc")}: ${Math.max(+me.discount||0,+me.loyalty||0)}%</div>`:"")+
  `<label>${t("promoLbl")}</label><input id="promo" style="text-transform:uppercase"><label>${t("note")}</label><textarea id="note"></textarea><label>${t("shot")}</label><input id="img" type="file" accept="image/*">`+
  (s.acc?`<label class="chk" style="margin-top:14px"><input type="checkbox" id="ok">${t("consent")}</label>`:"")+
  `<p class="err" id="err"></p><button class="btn" id="go" onclick="send('${esc(k)}')">${om?t("orderPay"):t("send")}</button>`;
 if(!om)s.fields.forEach((f,i)=>{const L=f.label.toLowerCase(),v=/клан/.test(L)?me.clan_tag:(/тег|tag/.test(L)&&!/town/.test(L))?me.tag:"";if(v&&f.type!="number")g("f_"+i).value=v});
  if(!om&&(me.tag||me.clan_tag)&&s.fields.some(f=>f.type!="number"&&/клан|тег|tag|игрок|бозингар/i.test(f.label)&&!/town|hall/i.test(f.label))){
  const b=document.createElement("span");b.className="chip";b.style.cssText="display:inline-block;margin-bottom:8px";b.textContent=t("fillProf");b.onclick=()=>fillFromProf(k);
  const f0=g("f_0");if(f0&&f0.previousElementSibling)f0.previousElementSibling.before(b);
 }
}
async function send(k){
 const s=SVC[k],ops=s.options||[],om=ops.length&&FM=="opt",data={};
 if(om){if(selOpt<0){g("err").textContent=t("pickOpt");return}}
 else for(let i=0;i<s.fields.length;i++){const f=s.fields[i],v=g("f_"+i).value.trim();if(!v&&!f.opt){g("err").textContent=t("fill")+loc(f.label);return}if(v)data[f.label]=v}
 if(s.acc&&!g("ok").checked){g("err").textContent=t("consentNeed");return}
 g("go").disabled=true;g("err").textContent=t("sending");
 try{const f=g("img").files[0];
  const r=await api("/api/orders/create",{service:k,option:om?selOpt:null,data,note:g("note").value.trim(),promo:g("promo").value.trim(),image:f?await shrink(f):null});
  try{tg.HapticFeedback.notificationOccurred("success")}catch(e){}
  await home();if(om&&r&&r.id&&orders.find(x=>x.id==r.id))detail(r.id)}
 catch(e){const m=e.msg||"";g("err").textContent=m.includes("busy")?t("busy"):m.includes("limit")?t("limit"):m.includes("promo")?t("promoBad"):errTxt(e);g("go").disabled=false}
}
function detail(id){
 const o=orders.find(x=>x.id==id),s=sv(o.service),st=o.status,ad=me.admin;
 const rows=Object.entries(o.data||{}).map(([k,v])=>`<div class="row"><span class="mut">${esc(loc(LEG[k]||k))}</span><b>${esc(v)}</b></div>`).join("");
const priceCard=`<div ${cd}><div class="gold" style="font-size:26px">${+o.base_price&&+o.base_price!=+o.price?`<s class="mut" style="font-size:16px;font-weight:500">${+o.base_price} ${t("som")}</s><br>с скидка `:+""}${+o.price} ${t("som")}</div>${+o.disc_pct&&+o.base_price!=+o.price?`<div class="mut">${t("disc")}: −${+o.disc_pct}%</div>`:""}${+o.hours?`<div class="mut">${t("term")}: ${t("about")} ${+o.hours} ${t("hrs")}</div>`:""}</div>`;
 let act="";
 if(ad){
 if(st=="new"||st=="priced")act=`<label>${t("priceLbl")}${o.est_price?" · "+t("estHint")+" "+(+o.est_price):""}</label><input id="pr" type="number" min="0" value="${+o.base_price||+o.est_price||""}" oninput="pvUpd(${+o.disc_pct||0})"><label>${t("offLbl")}</label><input id="of" type="number" min="0" placeholder="0" oninput="pvUpd(${+o.disc_pct||0})"><div class="gold" id="pv" style="margin-top:12px"></div><label>${t("hoursLbl")}</label><input id="hr" type="number" min="0" step="0.5" value="${+o.hours||""}"><div class="chips" style="margin:8px 0 0">${[1,2,4,12,24].map(h=>`<span class="chip" onclick="g('hr').value=${h}">${h} ${t("hrs")}</span>`).join("")}</div><button class="btn" onclick="setPrice(${+o.id})">${t("priceBtn")}</button>`;
  else if(st=="checking")act=`<div class="card" style="cursor:default;border:1px solid var(--gold)"><div class="mut">${t("payCodeA")}</div><div class="gold" style="font-size:22px">${SET.pay_code!="0"?payCode(o)+" · ":""}${+o.price} ${t("som")}${o.pay_method?" · "+esc(o.pay_method):""}</div></div><p class="mut">${t("receiptTitle")}</p><div id="rc"></div><div class="grid"><button class="btn ok" onclick="run('/api/orders/paycheck',{id:${+o.id},ok:true})">${t("payOk")}</button><button class="btn g" onclick="run('/api/orders/paycheck',{id:${+o.id},ok:false})">${t("payBad")}</button></div>`;
  else if(st=="working")act=`<label>${t("resultLbl")}</label><input id="rs" type="file" accept="image/*"><button class="btn ok" onclick="finish(${+o.id})">${t("finish")}</button>`;
  else if(st=="done")act=`<p class="mut">${t("resultTitle")}</p><div id="rc"></div><label>${t("addResult")}</label><input id="rs" type="file" accept="image/*"><button class="btn g" onclick="addRes(${+o.id})">${t("send")}</button>`;
  if(!["done","cancelled","rejected"].includes(st))act+=`<label>${t("reasonPh")}</label><input id="cr"><button class="btn g" onclick="cancel(${+o.id})">${t("cancel")}</button>`;
 }else{
  if(st=="priced")act=priceCard+`<div class="grid"><button class="btn ok" onclick="run('/api/orders/confirm',{id:${+o.id},accept:true})">${t("accept")}</button><button class="btn g" onclick="run('/api/orders/confirm',{id:${+o.id},accept:false})">${t("decline")}</button></div>`;
  else if(st=="unpaid")act=priceCard+`<h2 style="font-size:17px;margin-top:16px">${t("payTitle")}</h2><div id="pm"></div><label>${t("receiptLbl")}</label><input id="rs" type="file" accept="image/*"><p class="err" id="err"></p><button class="btn" onclick="payRc(${+o.id})">${t("sendReceipt")}</button>`;
  else if(st=="checking")act=`<div ${cd}>${t("checkingMsg")}</div>`;
  else if(st=="done"){act=`<p class="mut">${t("resultTitle")}</p><div id="rc"></div>`;
   if(!o.reviewed)act+=`<label>${t("rate")}</label><div id="stars" style="font-size:34px;color:var(--gold)">${[1,2,3,4,5].map(i=>`<span onclick="star(${i})">☆</span>`).join("")}</div><textarea id="rt" placeholder="${t("reviewPh")}"></textarea><label class="chk" style="margin-top:10px"><input type="checkbox" id="al">${t("allowShare")}</label><button class="btn" onclick="rev(${+o.id})">${t("send")}</button>`}
  if(["new","priced","unpaid","checking"].includes(st))act+=`<button class="btn g" onclick="cancel(${+o.id})">${t("cancel")}</button>`;
  if(["done","cancelled","rejected"].includes(st))act+=`<button class="btn g" onclick="repeat(${+o.id})">${t("repeat")}</button>`;
 }
 if(ad&&o.user_id)act+=`<button class="btn g" onclick="banUser(${+o.user_id},${o.users&&o.users.banned?0:1})">${o.users&&o.users.banned?t("unbanUser"):t("banUser")}</button>`;
 if(ad&&st=="done"&&o.allow_share&&SET.channel)act+=o.shared?`<p class="mut">${t("shared")}</p>`:`<button class="btn g" onclick="shareCh(${+o.id})">${t("shareBtn")}</button>`;
 A.innerHTML=`<span class="back" onclick="home()">${t("back")}</span><span id="dtl" data-id="${+o.id}" style="display:none"></span><div style="display:flex;gap:10px;align-items:center;margin:4px 0 12px">${ic(s,48)}<div><h2 style="margin:0">${esc(loc(s.name))}</h2><div class="mut">#${+o.id} · ${ago(o.created_at)}</div></div></div><div class="row"><span class="mut">${t("status")}</span>${tag(st)}</div>`+
  (ad?`<div class="row"><span class="mut">${t("client")}</span><b>@${esc(o.users?.username||o.users?.name||o.user_id)}</b></div>`:"")+(ad?clientCard(o):"")+rows+
  (o.note?`<div ${cd} style="cursor:default;margin-top:10px">${esc(o.note)}</div>`:"")+
  (o.cancel_reason?`<div ${cd}>${t("reasonLbl")} ${esc(o.cancel_reason)}</div>`:"")+
  (o.has_image?`<div id="shot" class="sk l"></div>`:"")+
  (o.price&&st!="priced"&&st!="unpaid"?`<div class="row"><span class="mut">${t("price")}</span><span class="gold">${+o.price} ${t("som")}</span></div>`:"")+
  (+o.hours&&st!="priced"&&st!="unpaid"?`<div class="row"><span class="mut">${t("term")}</span><span>~${+o.hours} ${t("hrs")}</span></div>`:"")+
  prog(o)+act+`<button class="btn g" onclick="chat(${+o.id})">${t("chat")}</button>`;
 if(g("pv"))pvUpd(+o.disc_pct||0);
 if(o.has_image)loadShot(o.id);
 if(g("rc"))loadFiles(o.id,st=="checking"?"receipt":"result");
 if(g("pm"))loadPM(o);
}
async function loadShot(id){
 const b=g("shot");
 try{const r=await api("/api/orders/image",{id});if(!b)return;
  if(!r.image){b.remove();return}
  const w=document.createElement("div");showPic(w,r.image);b.replaceWith(w)}
 catch(e){if(b){b.className="mut";b.textContent=t("shotFail")}}
}
async function loadFiles(id,kind){
 const b=g("rc");if(!b)return;b.innerHTML="";
 try{const r=await api("/api/orders/files",{id,kind});r.files.forEach(f=>showPic(b,f))}catch(e){}
}
async function shareCh(id){try{await api("/api/orders/share",{id});home()}catch(e){toast(t("shareFail"),1)}}
function repeat(id){const o=orders.find(x=>x.id==id);if(!SVC[o.service]||!SVC[o.service].active){toast(t("err"),1);return}
 FM="calc";selOpt=-1;form(o.service);SVC[o.service].fields.forEach((f,i)=>{const v=(o.data||{})[f.label];if(v!==undefined)g("f_"+i).value=v});calcEst(o.service)}
function pvUpd(d){const p=+g("pr").value||0,x=+g("of").value||0,b=Math.max(0,p-x),f=Math.floor((b*(100-d)+50)/100);
 g("pv").textContent=!p?"":t("finalP")+": "+p+(x?" − "+x+" = "+b:"")+(d?" → −"+d+"% = "+f:"")+" "+t("som")}
async function loadPM(o){
 try{PM=(await api("/api/paymethods")).items}catch(e){PM=[]}
 selPM=0;drawPM(o.id)}
const codeOn=m=>SET.pay_code!="0"&&(!m||m.use_code!==false);
const codeCard=o=>`<div class="card" style="cursor:default;border:1px solid var(--gold)"><div class="mut">${t("payCode")}</div><div class="gold" style="font-size:26px;letter-spacing:1.5px">${payCode(o)}</div></div>`;
function drawPM(oid){
 const b=g("pm"),o=orders.find(z=>z.id==oid);if(!b||!o)return;
 if(!PM.length){b.innerHTML=(codeOn(null)?codeCard(o):"")+`<div class="card" style="cursor:default;white-space:pre-wrap">${esc(SET.pay_info||t("payEmpty"))}</div>`;return}
 const m=PM[selPM],r=+m.rate||1,a=+o.price/r,show=r==1?Math.round(a):a.toFixed(2);
 b.innerHTML=`<div class="pmg">${PM.map((x,i)=>`<div class="pmt${i==selPM?" on":""}" onclick="selPM=${i};drawPM(${+oid})"><span class="rd"></span>${ic(x,36)}<b>${esc(x.title)}</b></div>`).join("")}</div>`+(codeOn(m)?codeCard(o):"")+
  `<div class="card" style="cursor:default"><div class="row"><span class="mut">${t("payAmount")}${m.country?" · "+esc(m.country):""}</span></div><div class="gold" style="font-size:28px">${show} ${esc(m.currency)}</div><div class="mut" style="margin-top:12px">${t("payTo")}</div><div style="white-space:pre-wrap;word-break:break-all;font-size:16px;font-weight:700;letter-spacing:.3px;margin-top:4px">${esc(m.details)}</div><button class="btn g" style="margin-top:14px" onclick="copyDet()">${t("copy")}</button></div>`}
function copyDet(){const m=PM[selPM];if(!m)return;try{navigator.clipboard.writeText(m.details).then(()=>toast(t("copied")),()=>toast(m.details))}catch(e){toast(m.details)}}
function banUser(uid,on){ask(t("banAsk"),async ok=>{if(!ok)return;try{await api("/api/user/ban",{user_id:uid,banned:!!on});home()}catch(e){toast(errTxt(e),1)}})}
async function setLoyal(uid){const v=Math.min(50,Math.max(0,+g("lp").value||0));
 try{await api("/api/user/loyalty",{user_id:uid,pct:v});orders.forEach(x=>{if(x.user_id==uid&&x.users)x.users.loyalty_pct=v});toast(t("s_saved"))}catch(e){toast(errTxt(e),1)}}
function setPrice(id){const v=+g("pr").value;if(v>0)run("/api/orders/price",{id,price:v,off:+g("of").value||0,hours:+g("hr").value||0})}
async function payRc(id){
 const f=g("rs").files[0];if(!f){g("err").textContent=t("receiptNeed");return}
 try{await api("/api/orders/pay",{id,method:(PM[selPM]||{}).id||null,image:await shrink(f)});home()}catch(e){g("err").textContent=errTxt(e)}
}
async function finish(id){
 const f=g("rs").files[0];
 try{if(f)await api("/api/orders/result",{id,image:await shrink(f)});await api("/api/orders/finish",{id});home()}catch(e){toast(errTxt(e),1)}
}
async function addRes(id){
 const f=g("rs").files[0];if(!f)return;
 try{await api("/api/orders/result",{id,image:await shrink(f)});g("rs").value="";loadFiles(id,"result")}catch(e){toast(errTxt(e),1)}
}
function cancel(id){ask(t("cancelAsk"),ok=>{if(ok)run("/api/orders/cancel",{id,reason:g("cr")?g("cr").value.trim():""})})}
function delOrder(id,ev){
 if(ev)ev.stopPropagation();
 ask(t("a_ask"),async ok=>{
  if(!ok)return;
  try{
   await api("/api/orders/delete",{id});
   orders=orders.filter(x=>x.id!=id);
   toast(t("s_saved"));
   home();
  }catch(e){toast(errTxt(e),1)}
 });
}
  function star(i){rate=i;g("stars").innerHTML=[1,2,3,4,5].map(n=>`<span onclick="star(${n})">${n<=i?"★":"☆"}</span>`).join("")}
async function rev(id){if(!rate){toast(t("rateNeed"),1);return}
 try{await api("/api/review/create",{id,rating:rate,text:g("rt").value.trim(),allow_share:g("al").checked});rate=0;home()}catch(e){toast(t("err"),1)}}


async function lpSave(){
 try{await api("/api/luck/save",{items:LP});toast(t("s_saved"))}catch(e){toast(errTxt(e),1)}
}
  
/* ---------- чат ---------- */
const Q=()=>[t("q1"),t("q2"),t("q3")];
async function chat(id){
 clearInterval(poll);lastN=-1;attImg=null;
 const oo=orders.find(x=>x.id==id);if(oo)oo.unread=0;
 A.innerHTML=`<span class="back" onclick="clearInterval(poll);detail(${id})">${t("back")}</span><h2>💬 ${t("chatT")} · #${id}</h2>`+
  (SET.hours?`<div class="mut" style="margin:-8px 0 10px">${t("workHrs")} ${esc(SET.hours)}</div>`:"")+`<div id="msgs" class="msgs"></div>`+
  (me.admin?`<div class="chips">${Q().map((q,i)=>`<span class="chip" onclick="quick(${id},${i})">${esc(q)}</span>`).join("")}</div>`:"")+
  `<div id="ap" class="mut"></div><div class="send"><label class="sb" style="display:flex;align-items:center;justify-content:center;background:var(--card2);margin:0">📎<input id="mf" type="file" accept="image/*" style="display:none" onchange="attPick(this)"></label><input id="mt" placeholder="${t("msgPh")}" onkeydown="if(event.key=='Enter')say(${id})"><button class="sb" onclick="say(${id})">➤</button></div>`;
 await loadChat(id,true);poll=setInterval(()=>loadChat(id,false),5000);
}
async function attPick(i){if(i.files[0]){try{attImg=await shrink(i.files[0]);g("ap").textContent="📎 ✓"}catch(e){attImg=null;toast(errTxt(e),1)}}}
async function loadChat(id,first){
 try{const m=(await api("/api/chat/list",{id})).messages,box=g("msgs");
  if(!box||(!first&&m.length==lastN))return;lastN=m.length;
  box.innerHTML=m.length?m.map(x=>`<div class="m${x.mine?" me":""}"${x.sys?' style="background:var(--card2);color:var(--mut);align-self:center;font-size:13px"':""}>${x.img?`<div data-i="${+x.id}" class="mut">📷…</div>`:""}${esc(x.sys?loc(x.text):x.text)}${x.sys?"":`<div class="tm">${tm(x.t)}</div>`}</div>`).join(""):`<p class="mut">${t("noMsgs")}</p>`;
  window.scrollTo(0,document.body.scrollHeight);
  m.filter(x=>x.img).forEach(x=>loadImg(id,x.id))}catch(e){}
}
async function loadImg(id,mid){
 const put=src=>{const d=document.querySelector('[data-i="'+mid+'"]');if(d){const im=new Image();im.src=src;im.style.cssText="max-width:100%;border-radius:10px;display:block;margin-bottom:4px";im.onclick=()=>zoom(src);d.replaceWith(im)}};
 if(chatImgs[mid]){put(chatImgs[mid]);return}
 try{const r=await api("/api/chat/image",{id,mid});if(r.image){chatImgs[mid]=r.image;put(r.image)}}catch(e){}
}
async function say(id){const i=g("mt"),v=i.value.trim();if(!v&&!attImg)return;i.value="";const im=attImg;attImg=null;g("ap").textContent="";const mf=g("mf");if(mf)mf.value="";
 try{await api("/api/chat/send",{id,text:v,image:im});await loadChat(id,true)}catch(e){toast(errTxt(e),1)}}
const quick=(id,i)=>{g("mt").value=Q()[i];say(id)};

/* ---------- эълонҳо ---------- */
async function ann(){
 wait("a");let it;try{it=(await api("/api/ann/list")).items}catch(e){fail("a");return}
 A.innerHTML=nav("a")+(me.admin?`<div ${cd}><label style="margin-top:0">${t("a_new")}</label><input id="at" placeholder="${t("a_title")}"><label>${t("a_text")}</label><textarea id="ab"></textarea><label class="chk"><input type="checkbox" id="ap">${t("a_pin")}</label><button class="btn" onclick="annSend()">${t("a_send")}</button></div>`:"")+
  (it.length?it.map(x=>`<div ${cd}>${x.pinned?`<div class="gold">${t("a_imp")}</div>`:""}<b>${esc(x.title)}</b><p style="margin:6px 0 0;white-space:pre-wrap">${esc(x.text)}</p><div class="mut" style="margin-top:6px">${ago(x.created_at)}${me.admin?` · <span style="cursor:pointer" onclick="annDel(${+x.id})">${t("a_del")}</span>`:""}</div></div>`).join(""):`<p class="mut">${t("a_none")}</p>`);
}
async function annSend(){const v=g("at").value.trim();if(!v)return;
 try{await api("/api/ann/create",{title:v,text:g("ab").value.trim(),pinned:g("ap").checked});ann()}catch(e){toast(t("err"),1)}}
function annDel(id){ask(t("a_ask"),async ok=>{if(!ok)return;try{await api("/api/ann/delete",{id});ann()}catch(e){toast(t("err"),1)}})}

/* ---------- финанс ---------- */
async function fin(){
 wait("f");let d;try{d=await api("/api/finance")}catch(e){fail("f");return}
 const mx=Math.max(1,...d.days),W=WD[lang],now=Date.now();
 const lab=d.days.map((_,i)=>W[new Date(now-(6-i)*864e5).getDay()]);
 const box=(l,v)=>`<div ${cd}><div class="mut">${l}</div><b style="font-size:20px">${+v}</b></div>`;
 A.innerHTML=nav("f")+`<div class="card" style="cursor:default;border:1px solid var(--gold)"><div class="mut">${t("f_week")}</div><div class="gold" style="font-size:32px">${+d.week} <span class="mut" style="font-size:14px;font-weight:400">${t("som")}</span></div><div style="display:flex;align-items:flex-end;gap:6px;height:70px;margin-top:10px">${d.days.map(v=>`<div style="flex:1;border-radius:4px;background:${v==mx&&v>0?"var(--gold)":"#3A3F6B"};height:${Math.max(4,v/mx*100)}%"></div>`).join("")}</div><div style="display:flex;gap:6px;font-size:11px;color:var(--mut);text-align:center;margin-top:4px">${lab.map(l=>`<span style="flex:1">${l}</span>`).join("")}</div></div><div class="grid">${box(t("f_month"),d.month)}${box(t("f_total"),d.total)}${box(t("f_work"),d.wait)}${box(t("f_cnt"),d.count)}</div><p class="mut" style="margin-top:14px">${t("repSvc")}</p>${d.svc.map(x=>`<div ${cd}><div class="row"><b>${esc(loc(sv(x.key).name))}</b><span class="gold">${+x.sum} ${t("som")}</span></div><div class="mut">${+x.count}×</div></div>`).join("")}<p class="mut">${t("repTop")}</p>${d.top.map(x=>`<div ${cd}><div class="row"><b>@${esc(x.name)}</b><span class="gold">${+x.sum} ${t("som")}</span></div><div class="mut">${+x.count}×</div></div>`).join("")}<button class="btn g" onclick="exportDb()">${t("export")}</button><button class="btn g" onclick="auditView()">${t("auditBtn")}</button>`;
}

async function auditView(){
 clearInterval(poll);A.innerHTML=SK(4);let it=[];
 try{it=(await api("/api/audit")).items}catch(e){toast(errTxt(e),1);fin();return}
 A.innerHTML=`<span class="back" onclick="fin()">${t("back")}</span><h2>${t("auditBtn")}</h2>`+(it.length?it.map(x=>{const k="au_"+x.action,lb=t(k)==k?x.action:t(k);
  return `<div ${cd}><div class="row"><b>${esc(lb)}</b><span class="mut">${ago(x.at)}</span></div><div class="mut">${x.order_id?"#"+(+x.order_id)+" ":""}${esc(x.info||"")}</div></div>`}).join(""):`<p class="mut">${t("auditEmpty")}</p>`);
}
async function exportDb(){try{await api("/api/export");toast(t("exported"))}catch(e){toast(t("err"),1)}}

/* ---------- профил ---------- */
const av=(u,z)=>`<div class="ic" style="width:${z}px;height:${z}px;border-radius:${Math.round(z/3)}px;font-size:${Math.round(z/2.2)}px;background:var(--gold);color:#14172B;font-weight:600">${u.avatar?`<img src="${esc(u.avatar)}" alt="">`:esc((u.name||"?")[0])}</div>`;
async function prof(){
 wait("p");let d;try{d=await api("/api/profile")}catch(e){fail("p");return}
 const st=n=>"★".repeat(n)+"☆".repeat(5-n),m=d.master;
 const myDone=orders.filter(x=>x.user_id==d.me.id&&x.status=="done").length;
 const head=(u,sub,badge="")=>`<div style="text-align:center;margin:6px 0 14px"><div style="display:flex;justify-content:center;margin-bottom:8px">${av(u,72)}</div><h2 style="margin:0">${esc(u.name)}</h2><div class="mut">${sub}${badge?` · <span class="gold">${esc(badge)}</span>`:""}</div>${u.about?`<p style="margin:8px 0 0;white-space:pre-wrap">${esc(u.about)}</p>`:""}${u.tag||u.clan_tag?`<div class="mut" style="margin-top:6px">${u.tag?esc(u.tag):""}${u.tag&&u.clan_tag?" · ":""}${u.clan_tag?esc(u.clan_tag):""}</div>`:""}<span class="chip" style="display:inline-block;margin-top:10px" onclick="profEdit()">${t("p_edit")}</span></div>`;
 window._me=d.me;window._bot=d.bot;
 const refCard=me.admin?"":`<div ${cd}>${Math.max(+d.me.discount||0,+d.me.loyalty||0)?`<div class="gold">${t("disc")}: ${Math.max(+d.me.discount||0,+d.me.loyalty||0)}%</div>`:""}<b>${t("refT")}</b><p class="mut" style="margin:4px 0 8px">${t("refTxt")}</p><div class="grid"><button class="btn g" style="margin:0" onclick="refCopy()">${t("refCopy")}</button><button class="btn" style="margin:0" onclick="refShare()">${t("refShare")}</button></div><button class="btn g" style="margin-top:8px" onclick="spinLuck()">🎰 Санҷиши бахт</button></div><div ${cd}><span onclick="rules()" style="cursor:pointer">${t("rules")} ›</span></div>`;
 A.innerHTML=nav("p")+(me.admin?"":head(d.me,t("p_my"),vipBadge(myDone))+refCard+'<hr style="border:0;border-top:1px solid var(--card2);margin:16px 0">')+
  (me.admin?head(m,t("p_master")):`<div style="text-align:center;margin-bottom:12px;display:flex;flex-direction:column;align-items:center;gap:6px">${av(m,48)}<b>${esc(m.name)}</b><div class="mut">${t("p_master")}${m.about?" · "+esc(m.about):""}</div></div>`)+
  `<div class="grid"><div ${cd}><div class="gold" style="font-size:22px">${+m.avg||"—"}</div><div class="mut">${t("p_rating")}</div></div><div ${cd}><div style="font-size:22px">${+m.done}</div><div class="mut">${t("p_done")}</div></div></div><p class="mut">${t("p_rev")} (${+m.count})</p>`+
  (m.reviews.length?m.reviews.map(r=>`<div ${cd}><div class="row"><b>${esc(r.name)}</b><span class="gold">${st(+r.rating)}</span></div>${r.text?`<p style="margin:4px 0 0">${esc(r.text)}</p>`:""}</div>`).join(""):`<p class="mut">${t("p_norev")}</p>`);
}
  const vipBadge=n=>n>=10?"🥇VIP":n>=5?"🥈MASTER":n>=1?"🥉PRO":"🌱 Навкор";
async function spinLuck(){
 let r;
 try{r=await api("/api/luck")}
 catch(e){
  if(e.message=="429"){
   let h="";try{h=" ("+JSON.parse(e.msg).wait_hours+" "+t("hrs")+")"}catch(_){}
   toast("⏳ Баъдтар кӯшиш кунед"+h,1);
  }else toast(errTxt(e),1);
  return;
 }
 if(r&&r.ok&&r.luck){
  LUCK=r.luck;
  const m="🎉 "+r.luck.title;
  try{tg.showAlert(m)}catch(_){toast(m)}
  if(g("lst"))listView();
 }
}
  let LUCK = null;
function fmtTimer(expIso){
 if(!expIso)return "";
 const s=Math.max(0,Math.floor((Date.parse(expIso)-Date.now())/1000));
 const d=Math.floor(s/86400),h=Math.floor((s%86400)/3600),m=Math.floor((s%3600)/60),sc=s%60;
 const p=n=>String(n).padStart(2,"0");
 return (d?d+"р ":"")+p(h)+":"+p(m)+":"+p(sc);
}
function luckBanner(){
 if(me.admin||!LUCK)return "";
 if(LUCK.exp&&Date.parse(LUCK.exp)<=Date.now()){LUCK=null;return ""}
 const tmStr=LUCK.exp?fmtTimer(LUCK.exp):"";
 const txt=LUCK.kind=="free_gift"
  ?`🎁 ${esc(LUCK.title)}`
  :LUCK.kind=="discount_once"
   ?`🎰 −${+LUCK.pct}% скидка (1 фармоиш) · ${esc(LUCK.title)}`
   :`🎰 −${+LUCK.pct}% скидка · ${esc(LUCK.title)}`;
 return `<div class="card" id="luck_bar" style="cursor:default;border:1px solid var(--gold);margin-bottom:10px;padding:12px 14px"><div class="row"><div style="font-size:13px">${txt}</div>${tmStr?`<b id="luck_tm" style="color:var(--ok);font-variant-numeric:tabular-nums">${tmStr}</b>`:""}</div></div>`;
}
setInterval(()=>{
 const el=g("luck_tm");
 if(!el||!LUCK||!LUCK.exp)return;
 const left=Math.max(0,Math.floor((Date.parse(LUCK.exp)-Date.now())/1000));
 if(!left){LUCK=null;const b=g("luck_bar");if(b)b.remove();return}
 el.textContent=fmtTimer(LUCK.exp);
},1000);

const priceFmt=o=>{
 const p=+o.price||0,b=+o.base_price||0;
 if(!p)return "";
 if(b>p)return `<div style="margin-top:8px;line-height:1.25"><s class="mut" style="font-size:13px">${b} ${t("som")}</s><div class="gold" style="font-size:15px">с скидка ${p} ${t("som")}</div></div>`;
 return `<div class="gold" style="margin-top:8px">${p} ${t("som")}</div>`;
};
function profEdit(){
 const u=window._me;avImg=null;
 A.innerHTML=`<span class="back" onclick="prof()">${t("back")}</span><h2>${t("p_editT")}</h2><div style="display:flex;gap:12px;align-items:center"><div id="avp">${av(u,64)}</div><div style="flex:1"><label style="margin:0 0 4px">${t("p_photo")}</label><input type="file" accept="image/*" onchange="avPick(this)"></div></div><label>${t("p_name")}</label><input id="pn" maxlength="40" value="${esc(u.name)}"><label>${t("p_about")}</label><textarea id="pa" maxlength="300">${esc(u.about)}</textarea><label>${t("tagP")}</label><input id="pt" maxlength="30" value="${esc(u.tag)}"><label>${t("tagC")}</label><input id="pc" maxlength="30" value="${esc(u.clan_tag)}"><p class="err" id="err"></p><button class="btn" onclick="profSave()">${t("save")}</button>`;
}
async function avPick(i){if(i.files[0]){avImg=await thumb(i.files[0]);g("avp").innerHTML=av({avatar:avImg,name:"?"},64)}}
async function profSave(){
 const name=g("pn").value.trim();if(!name){g("err").textContent=t("nameNeed");return}
 try{await api("/api/profile/update",{name,about:g("pa").value.trim(),tag:g("pt").value.trim(),clan_tag:g("pc").value.trim(),avatar:avImg});me.name=name;me.tag=g("pt").value.trim();me.clan_tag=g("pc").value.trim();prof()}catch(e){g("err").textContent=t("err")}
}

const refLink=()=>"https://t.me/"+window._bot+"?start=ref_"+me.id;
function refCopy(){try{navigator.clipboard.writeText(refLink());toast(t("copied"))}catch(e){tg.showAlert(refLink())}}
function refShare(){tg.openTelegramLink("https://t.me/share/url?url="+encodeURIComponent(refLink())+"&text="+encodeURIComponent(t("refTxt")))}
async function rules(){
 clearInterval(poll);
 let r=SET.rules;if(r===undefined){try{r=(await api("/api/settings")).rules}catch(e){r=""}}
 const p=String(r||"").split(/\n-{3,}\n/),txt=(lang=="ru"&&p[1]?p[1]:p[0]).trim();
 A.innerHTML=`<span class="back" onclick="home()">${t("back")}</span><h2>${t("rules")}</h2><div class="card" style="cursor:default;white-space:pre-wrap">${txt?esc(txt):t("rulesEmpty")}</div>`;
}

/* ---------- идораи хидматҳо (админ) ---------- */
let SVC_TAB="menu";
let LP=[],pmImg=null;
async function loadLP(){try{LP=(await api("/api/luck/prizes")).items||[]}catch(e){LP=[]}}
function lpAdd(){LP.push({title:"",kind:"discount_days",val:5,dur:3,chance:20,qty:0});renderLP()}
function lpDel(i){LP.splice(i,1);renderLP()}
function renderLP(){
 const b=g("lp_box");if(!b)return;
 b.innerHTML=LP.map((x,i)=>`<div class="card" style="cursor:default;padding:12px;margin-bottom:8px">
  <input placeholder="Номи приз (масалан: 5% скидка 3руз)" value="${esc(x.title||"")}" oninput="LP[${i}].title=this.value" style="margin-bottom:8px">
  <div class="grid" style="grid-template-columns:1fr 1fr;gap:8px">
   <select onchange="LP[${i}].kind=this.value" style="padding:10px;border-radius:12px;background:var(--card2);color:var(--tx);border:1px solid var(--line)">
    <option value="discount_days"${x.kind=="discount_days"?" selected":""}>Скидка (рӯз)</option>
    <option value="discount_hours"${x.kind=="discount_hours"?" selected":""}>Скидка (соат)</option>
    <option value="discount_once"${x.kind=="discount_once"?" selected":""}>Скидка (1 фармоиш)</option>
    <option value="free_gift"${x.kind=="free_gift"?" selected":""}>Тӯҳфа / Бонус</option>
   </select>
   <input type="number" min="0" max="90" placeholder="%" value="${+x.val||0}" oninput="LP[${i}].val=+this.value">
  </div>
  <div class="grid" style="grid-template-columns:1fr 1fr 1fr auto;gap:6px;margin-top:8px;align-items:center">
   <input type="number" min="1" max="365" placeholder="Мӯҳлат" value="${+x.dur||1}" oninput="LP[${i}].dur=+this.value">
   <input type="number" min="0.1" step="any" placeholder="Шанс" value="${+x.chance||1}" oninput="LP[${i}].chance=+this.value">
   <input type="number" min="0" placeholder="Миқдор (0=∞)" value="${+x.qty||0}" oninput="LP[${i}].qty=+this.value">
   <span style="cursor:pointer;padding:0 4px" onclick="lpDel(${i})">🗑</span>
  </div>
  <div class="mut" style="font-size:11px;margin-top:4px">Мӯҳлат: рӯз/соат · Шанс: вазни баромадан · Миқдор: 0 = белимит</div>
 </div>`).join("")+`<div class="grid"><button class="btn g" onclick="lpAdd()">+ Приз</button><button class="btn" onclick="lpSave()">Нигоҳ доштани чарх</button></div>`;
}
async function lpSave(){
 try{await api("/api/luck/save",{items:LP});toast(t("s_saved"))}catch(e){toast(errTxt(e),1)}
}
function svcBack(title){
 return `<div class="row" style="margin-bottom:12px;gap:10px"><button class="btn g" style="width:auto;padding:8px 12px" onclick="SVC_TAB='menu';svc()">← Назад</button><h3 style="margin:0;font-size:17px">${title}</h3></div>`;
}
async function svc(){
 wait("s");let st={},pr=[],pm=[];
 try{
  st=await api("/api/settings");
  pr=(await api("/api/promos")).items||[];
  pm=(await api("/api/paymethods")).items||[];
  if(SVC_TAB==="menu"||SVC_TAB==="luck")await loadLP();
  SET=st;
 }catch(e){}
 PMA=pm;
 const pmList=pm.map(x=>`<div ${cd}><div class="row"><div style="display:flex;gap:10px;align-items:center">${ic(x)}<div><b>${esc(x.title)}</b><div class="mut">${esc(x.country||"")}${x.country?" · ":""}${esc(x.currency)}${+x.rate!=1?" · 1 = "+(+x.rate)+" "+t("som"):""}</div></div></div><div style="display:flex;gap:14px;align-items:center"><span style="font-size:20px;cursor:pointer" onclick="pmEdit(${+x.id})">✏️</span><input type="checkbox" class="sw" ${x.active?"checked":""} onchange="pmTog(${+x.id},this.checked)"></div></div></div>`).join("");
 const prList=pr.map(x=>`<div class="card" style="cursor:default"><div class="row"><b>${esc(x.code)}</b><span class="mut">${+x.pct}% · ${+x.uses_left} ${t("promoUses")}${x.expires_at?" · "+new Date(x.expires_at).toLocaleDateString():""} <span style="cursor:pointer;margin-left:8px" onclick="promoDel('${esc(x.code)}')">🗑</span></span></div></div>`).join("");
 const svcList=Object.values(SVC).map(x=>`<div ${cd}><div class="row"><div style="display:flex;gap:10px;align-items:center">${ic(x)}<div><b>${esc(loc(x.name))}</b><div class="mut">${x.price?t("from")+" "+(+x.price)+" "+t("som"):t("noprice")}</div></div></div><div style="display:flex;gap:14px;align-items:center"><span style="font-size:20px;cursor:pointer" onclick="svcEdit('${esc(x.key)}')">✏️</span><input type="checkbox" class="sw" ${x.active?"checked":""} onchange="svcTog('${esc(x.key)}',this.checked)"></div></div></div>`).join("");

 let body="";
 if(SVC_TAB==="menu"){
  body=`<h2>${t("s_title")||"Управление"}</h2>
  <div class="grid" style="grid-template-columns:1fr 1fr;gap:10px;margin-top:10px">
   <div class="card" style="padding:14px;margin:0" onclick="SVC_TAB='pay';svc()"><div style="font-size:20px">💳</div><b>${t("pmT")||"Оплата"}</b><div class="mut" style="font-size:12px">${pm.length}</div></div>
   <div class="card" style="padding:14px;margin:0" onclick="SVC_TAB='services';svc()"><div style="font-size:20px">🛠</div><b>Услуги</b><div class="mut" style="font-size:12px">${Object.keys(SVC).length}</div></div>
   <div class="card" style="padding:14px;margin:0" onclick="SVC_TAB='promos';svc()"><div style="font-size:20px">🎟</div><b>${t("promoT")||"Промокоды"}</b><div class="mut" style="font-size:12px">${pr.length}</div></div>
   <div class="card" style="padding:14px;margin:0" onclick="SVC_TAB='luck';svc()"><div style="font-size:20px">🎰</div><b>Чархи бонус</b><div class="mut" style="font-size:12px">${LP.length}</div></div>
  </div>
  <button class="btn g" style="margin-top:10px" onclick="SVC_TAB='settings';svc()">⚙️ Настройки и архив</button>`;
 }else if(SVC_TAB==="pay"){
  body=svcBack(`💳 ${t("pmT")||"Оплата"}`)+
   `<div class="card" style="cursor:default"><label style="margin-top:0">${t("s_payT")}</label><textarea id="pay" placeholder="${t("s_payPh")}">${esc(st.pay_info||"")}</textarea><label class="chk" style="margin-top:12px"><input type="checkbox" id="pcx" ${st.pay_code!="0"?"checked":""}>${t("s_paycode")}</label><button class="btn" onclick="savePayCfg()">${t("save")}</button></div>`+
   `<p class="mut">${t("pmT")}</p>${pmList}<button class="btn g" onclick="pmEdit(0)">${t("pmNew")}</button>`;
 }else if(SVC_TAB==="services"){
  body=svcBack("🛠 Услуги")+`${svcList}<button class="btn" onclick="svcEdit('')">${t("s_new")}</button>`;
 }else if(SVC_TAB==="promos"){
  body=svcBack(`🎟 ${t("promoT")||"Промокоды"}`)+
   `<div class="card" style="cursor:default"><div class="grid"><input id="pcc" placeholder="CODE"><input id="pcp" type="number" min="1" max="90" placeholder="%"></div><input id="pcu" type="number" min="1" placeholder="${t("promoUses")}" style="margin-top:8px"><input id="pcd" type="number" min="1" placeholder="${t("promoDays")}" style="margin-top:8px"><button class="btn g" onclick="promoAdd()">${t("promoAdd")}</button></div>`+
   prList;
 }else if(SVC_TAB==="luck"){
  body=svcBack("🎰 Чархи бонус")+`<div id="lp_box"></div>`;
 }else{
  body=svcBack("⚙️ Настройки и архив")+
   `<div class="card" style="cursor:default"><label style="margin-top:0">${t("s_rules")}</label><textarea id="rl" style="min-height:120px">${esc(st.rules||"")}</textarea><label>${t("s_hours")}</label><input id="hs" value="${esc(st.hours||"")}" placeholder="09:00-22:00"><label>${t("s_away")}</label><textarea id="aw">${esc(st.away||"")}</textarea><label>${t("s_max")}</label><input id="mo" type="number" min="1" value="${esc(st.max_open||3)}"><label>${t("s_chan")}</label><input id="ch" value="${esc(st.channel||"")}" placeholder="@channel"><label>${t("s_store")}</label><input id="sc" value="${esc(st.storage_chat||"")}" placeholder="-1001234567890"><div class="grid"><button class="btn g" onclick="storeTest()">${t("s_test")}</button><button class="btn g" onclick="storeMigrate()">${t("s_migr")}</button></div><p class="mut">${t("s_storeHint")}</p><label class="chk" style="margin-top:12px"><input type="checkbox" id="bz" ${st.busy=="1"?"checked":""}>${t("s_busy")}</label><button class="btn" onclick="setSave()">${t("save")}</button></div>`;
 }

 A.innerHTML=nav("s")+body;
 if(SVC_TAB==="luck")renderLP();
}
function pmEdit(id){
 const x=PMA.find(z=>z.id==id)||{title:"",country:"",currency:"сомонӣ",rate:1,details:"",active:true,icon:"💳"};
 pmImg=null;
 A.innerHTML=`<span class="back" onclick="svc()">${t("back")}</span><h2>${t("pmEditT")}</h2>
 <div style="display:flex;gap:12px;align-items:center"><div id="pmpv">${ic(x,58)}</div><div style="flex:1"><label style="margin:0 0 4px">${t("pmPhoto")}</label><input type="file" accept="image/*" onchange="pmPick(this)"></div></div>
 <label>${t("pmIcon")}</label><input id="pt7" maxlength="4" value="${esc(x.icon||"💳")}">
 <label>${t("pmTitle")}</label><input id="pt1" maxlength="40" value="${esc(x.title)}">
 <label>${t("pmCountry")}</label><input id="pt2" maxlength="30" value="${esc(x.country)}">
 <label>${t("pmCur")}</label><input id="pt3" maxlength="12" value="${esc(x.currency)}">
 <label>${t("pmRate")}</label><input id="pt4" type="number" min="0" step="any" value="${+x.rate||1}">
 <label>${t("pmDet")}</label><textarea id="pt5" style="min-height:110px">${esc(x.details)}</textarea>
 <label class="chk" style="margin-top:12px"><input type="checkbox" id="pt6" ${x.active?"checked":""}>${t("s_act")}</label>
 <label class="chk" style="margin-top:10px"><input type="checkbox" id="pt9" ${x.use_code===false?"":"checked"}>${t("pmCode")}</label>
 ${x.image?`<label class="chk" style="margin-top:10px"><input type="checkbox" id="pt8">${t("s_delimg")}</label>`:""}
 <p class="err" id="err"></p><button class="btn" onclick="pmSave(${+id})">${t("save")}</button>`+
 (id?`<button class="btn g" onclick="pmDel(${+id})">${t("pmDel")}</button>`:"");
}
async function pmPick(i){if(i.files[0]){try{pmImg=await thumb(i.files[0]);g("pmpv").innerHTML=ic({image:pmImg},58)}catch(e){toast(errTxt(e),1)}}}
async function pmSave(id){const title=g("pt1").value.trim();if(!title){g("err").textContent=t("nameNeed");return}
 try{await api("/api/paymethods/save",{id:id||null,title,icon:g("pt7").value,image:pmImg,clear_image:!!(g("pt8")&&g("pt8").checked),country:g("pt2").value,currency:g("pt3").value,rate:g("pt4").value,details:g("pt5").value,active:g("pt6").checked,use_code:g("pt9").checked});svc()}catch(e){g("err").textContent=errTxt(e)}}
async function pmTog(id,on){const x=PMA.find(z=>z.id==id);if(!x)return;try{const {image,...rest}=x;await api("/api/paymethods/save",{...rest,active:on});x.active=on}catch(e){toast(errTxt(e),1)}}
function pmDel(id){ask(t("banAsk"),async ok=>{if(!ok)return;try{await api("/api/paymethods/del",{id});svc()}catch(e){toast(errTxt(e),1)}})}
async function savePayCfg(){try{await api("/api/settings/save",{values:{pay_info:g("pay").value,pay_code:g("pcx").checked?"1":"0"}});toast(t("s_saved"))}catch(e){toast(t("err"),1)}}
async function setSave(){try{await api("/api/settings/save",{values:{rules:g("rl").value,hours:g("hs").value,away:g("aw").value,max_open:g("mo").value,channel:g("ch").value,storage_chat:g("sc").value,busy:g("bz").checked?"1":"0"}});toast(t("s_saved"))}catch(e){toast(t("err"),1)}}
async function storeTest(){try{await api("/api/settings/save",{values:{storage_chat:g("sc").value}});const r=await api("/api/storage/test");tg.showAlert(t("s_ok")+(r.forum?"":" "+t("s_noForum")))}catch(e){toast(errTxt(e),1)}}
async function storeMigrate(){let left=1,n=0;try{while(left>0&&n++<60){const r=await api("/api/migrate");left=r.left;if(!r.moved)break}tg.showAlert(left?t("s_left")+" "+left:t("s_done"))}catch(e){toast(errTxt(e),1)}}
async function promoAdd(){const code=g("pcc").value.trim();if(!code)return;try{await api("/api/promo/save",{code,pct:+g("pcp").value||10,uses:+g("pcu").value||1,days:+g("pcd").value||null});svc()}catch(e){toast(t("err"),1)}}
async function promoDel(code){try{await api("/api/promo/del",{code});svc()}catch(e){toast(t("err"),1)}}
async function svcTog(key,on){try{await api("/api/services/toggle",{key,active:on});SVC[key].active=on}catch(e){toast(t("err"),1)}}
const OPH={gold:"#ffc94d",green:"#3ddc97",blue:"#6aa7ff",purple:"#c58bff",red:"#ff6b6b",teal:"#3dd6d6"};
const OPC={"тиллоӣ":"gold","зард":"gold","gold":"gold","сабз":"green","green":"green","кабуд":"blue","blue":"blue","бунафш":"purple","purple":"purple","сурх":"red","red":"red","фирӯза":"teal","фирӯзагӣ":"teal","teal":"teal"};
const OPN={gold:"тиллоӣ",green:"сабз",blue:"кабуд",purple:"бунафш",red:"сурх",teal:"фирӯза"};
const optLine=o=>o.label+" = "+o.price+(o.hours||o.color?" | "+(o.hours||""):"")+(o.color?" | "+OPN[o.color]:"");
function parseOpts(txt){return txt.split("\n").map(x=>x.trim()).filter(Boolean).map(x=>{const p=x.split("|").map(z=>z.trim()),m=p[0].match(/^(.+?)\s*=\s*(\d+(?:[.,]\d+)?)$/);if(!m)return null;return{label:m[1].trim(),price:+m[2].replace(",","."),hours:p[1]?+p[1].replace(",","."):0,color:OPC[(p[2]||"").toLowerCase()]||""}}).filter(Boolean)}
function parseOptsOLD(txt){return txt.split("\n").map(x=>x.trim()).filter(Boolean).map(x=>{const m=x.match(/^(.+?)\s*=\s*(\d+(?:[.,]\d+)?)\s*(?:\|\s*(\d+(?:[.,]\d+)?))?\s*$/);return m?{label:m[1].trim(),price:+m[2].replace(",","."),hours:m[3]?+m[3].replace(",","."):0}:null}).filter(Boolean)}
const MK=/\((ихтиёрӣ|аз|то|шумора)\)\s*$/,RL={"аз":"from","то":"to","шумора":"count"},RB={from:"аз",to:"то",count:"шумора"};
function parseLine(x){let opt=false,role=null,l=x.trim(),m;while((m=l.match(MK))){if(m[1]=="ихтиёрӣ")opt=true;else role=RL[m[1]];l=l.replace(MK,"").trim()}return{label:l,opt,role}}
const fmtLine=f=>f.label+(f.role?" ("+RB[f.role]+")":"")+(f.opt?" (ихтиёрӣ)":"");
function svcEdit(key){
 const s=SVC[key]||{name:"",icon:"🛠️",price:"",unit_price:"",fields:[{label:"Тафсилот / Подробности",type:"text"}],active:true,acc:false};
 svImg=null;
 A.innerHTML=`<span class="back" onclick="svc()">${t("back")}</span><h2>${key?t("s_editT"):t("s_newT")}</h2>
 <div style="display:flex;gap:12px;align-items:center"><div id="svpv">${ic(s,58)}</div><div style="flex:1"><label style="margin:0 0 4px">${t("s_photo")}</label><input type="file" accept="image/*" onchange="svPick(this)"></div></div>
 <label>${t("s_emoji")}</label><input id="svi" maxlength="4" value="${esc(s.icon)}">
 <label>${t("s_name")}</label><input id="svn" maxlength="40" value="${esc(s.name)}">
 <label>${t("s_price")}</label><input id="svp" type="number" min="0" value="${+s.price||""}">
 <label>${t("s_unit")}</label><input id="svu" type="number" min="0" value="${+s.unit_price||""}">
 <label>${t("s_fields")}</label><textarea id="svl" style="min-height:120px">${esc(s.fields.map(fmtLine).join("\n"))}</textarea>
 <label>${t("s_opts")}</label><textarea id="svo" style="min-height:110px">${esc((s.options||[]).map(optLine).join("\n"))}</textarea>
 <label class="chk"><input type="checkbox" id="sva" ${s.acc?"checked":""}>${t("s_acc")}</label>
 <label class="chk" style="margin-top:10px"><input type="checkbox" id="svt" ${s.active?"checked":""}>${t("s_act")}</label>
 ${s.image?`<label class="chk" style="margin-top:10px"><input type="checkbox" id="svc2">${t("s_delimg")}</label>`:""}
 <p class="err" id="err"></p><button class="btn" onclick="svcSave('${esc(key)}')">${t("save")}</button>`;
}
async function svPick(i){if(i.files[0]){svImg=await thumb(i.files[0]);g("svpv").innerHTML=ic({image:svImg},58)}}
async function svcSave(key){
 const name=g("svn").value.trim();if(!name){g("err").textContent=t("nameNeed");return}
 const old=(SVC[key]||{fields:[]}).fields;
 const fields=g("svl").value.split("\n").map(x=>x.trim()).filter(Boolean).map(x=>{const p=parseLine(x),o=old.find(f=>f.label==p.label);return{label:p.label,opt:p.opt,role:p.role,type:p.role?"number":(o?o.type:"text")}});
 try{await api("/api/services/save",{key,name,icon:g("svi").value.trim(),price:g("svp").value,unit_price:g("svu").value,fields,options:parseOpts(g("svo").value),acc:g("sva").checked,active:g("svt").checked,image:svImg,clear_image:!!(g("svc2")&&g("svc2").checked)});
  await loadSvc();svc()}catch(e){g("err").textContent=t("err")}
}
["send","payRc","finish","addRes","rev","say","annSend","profSave","svcSave","promoAdd","promoDel","pmSave","savePayCfg","setSave","storeTest","storeMigrate","setLoyal","shareCh","annDel","lpSave"].forEach(n=>{
 const f=window[n];if(typeof f!="function")return;
 window[n]=function(...a){const k=n+JSON.stringify(a);if(B[k])return;B[k]=1;let r;try{r=f.apply(this,a)}catch(e){delete B[k];throw e}Promise.resolve(r).finally(()=>delete B[k]);return r}});
/* ---------- навсозии худкор: рӯйхат ва тафсилот бе пахши тугма нав мешаванд ---------- */
async function refresh(){
 if(document.hidden||!me)return;
 const onList=!!g("lst"),dt=g("dtl");
 if(!onList&&!dt)return;
 try{
  const [o,st]=await Promise.all([api("/api/orders"),api("/api/settings")]);
  const old=dt?orders.find(x=>x.id==dt.dataset.id):null;
  const ns=o.orders.map(x=>[x.id,x.status,x.price,x.unread,x.started_at,x.reviewed,x.hours,x.base_price,x.est_price,x.disc_pct,x.cancel_reason].join()).join("|")+"|"+st.busy+st.queue;
  if(ns==sig)return;
  sig=ns;orders=o.orders;UST=o.stats||{};SET=st;
  if(onList){const a=document.activeElement;if(a&&a.id=="q")g("lst").innerHTML=lstHTML();else listView()}
  else{const nw=orders.find(x=>x.id==dt.dataset.id);
   if(nw&&(!old||old.status!=nw.status||old.price!=nw.price||old.hours!=nw.hours||old.reviewed!=nw.reviewed))detail(+dt.dataset.id)}
 }catch(e){}
}
setInterval(refresh,15000);
document.addEventListener("visibilitychange",()=>{if(!document.hidden)refresh()});
home();
</script></body></html>
