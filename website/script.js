(function(){'use strict';
var CFG=@@CFG@@,EMAIL=CFG.email;
// The form goes to the owner's own Google Apps Script (website/contact-form.gs), which content
// blockers leave alone. FormSubmit is an optional second try, then the visitor's own email app.
var FORM_URL=CFG.formUrl,FORMSUBMIT='https://formsubmit.co/ajax/'+EMAIL;
var CASES=JSON.parse(document.getElementById('cases').textContent);
var root=document.documentElement,$=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var icon=function(n,c){return '<svg class="'+(c||'i')+'" aria-hidden="true"><use href="#i-'+n+'"/></svg>'};

/* theme */
$$('.tgl').forEach(function(b){b.addEventListener('click',function(){
  var dark=root.dataset.theme?root.dataset.theme==='dark':matchMedia('(prefers-color-scheme:dark)').matches;
  root.dataset.theme=dark?'light':'dark';try{localStorage.setItem('pf-theme',root.dataset.theme)}catch(e){}})});

/* hide and show the rail */
var rail=$('.rail'),rtog=$('.rtog');
function railState(){var off=root.classList.contains('rail-off');rtog.setAttribute('aria-expanded',String(!off));
  rtog.setAttribute('aria-label',off?'Keep the navigation open':'Hide the navigation');rtog.title=off?'Keep open':'Hide'}
rtog.addEventListener('click',function(e){var off=root.classList.toggle('rail-off');
  try{localStorage.setItem('pf-rail',off?'off':'on')}catch(x){}railState();
  rail.classList.remove('peek');if(off&&e.detail>0){rail.classList.add('shut');rtog.blur()}});
rail.addEventListener('mouseleave',function(){rail.classList.remove('shut')});railState();
var rpeek=$('.rpeek');
rpeek.addEventListener('click',function(e){e.stopPropagation();rail.classList.remove('shut');var on=rail.classList.toggle('peek');
  rpeek.setAttribute('aria-label',on?'Hide the navigation':'Show the navigation');if(!on){rail.classList.add('shut');rpeek.blur()}});
var scrollT;addEventListener('scroll',function(){root.classList.add('scrolling');clearTimeout(scrollT);scrollT=setTimeout(function(){root.classList.remove('scrolling')},650)},{passive:true});
document.addEventListener('click',function(e){if(rail.classList.contains('peek')&&(!rail.contains(e.target)||e.target.closest('a.n'))){rail.classList.remove('peek');rpeek.setAttribute('aria-label','Show the navigation')}});

/* toast */
var toastEl=$('#toast'),toastT;
function toast(m){toastEl.textContent=m;toastEl.classList.add('show');clearTimeout(toastT);toastT=setTimeout(function(){toastEl.classList.remove('show')},2400)}

/* reveal on scroll */
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});
  $$('.rv').forEach(function(el){io.observe(el)})}else{$$('.rv').forEach(function(el){el.classList.add('in')})}

/* the rail shows which section is on screen */
var navs=$$('.rail a.n'),marks=navs.map(function(a){return $(a.getAttribute('href'))}),tick=false;
function spy(){tick=false;var y=innerHeight*.4,on=0;marks.forEach(function(m,i){if(m&&m.getBoundingClientRect().top<=y)on=i});
  if(innerHeight+scrollY>=document.body.scrollHeight-4)on=marks.length-1;
  navs.forEach(function(a,i){a.classList.toggle('on',i===on);if(i===on)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(spy)}},{passive:true});spy();

/* project filters */
$$('.filters button').forEach(function(b){b.addEventListener('click',function(){
  $$('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  var f=b.dataset.f;$$('.pcard').forEach(function(c){c.hidden=f!=='all'&&c.dataset.cat!==f})})});

/* case study dialog */
var dlg=$('#case');
function openCase(id){var p=CASES[id];if(!p)return;
  $('#m-head').className='m-head r-'+p.role;
  $('#m-icon').innerHTML=p.app?'<img src="'+p.app+'" alt="">':'<span class="badge"><svg class="cookie spin" aria-hidden="true"><use href="#ck"/></svg><span class="pop">'+icon(p.icon)+'</span></span>';
  $('#m-kicker').textContent=p.kicker;$('#m-title').textContent=p.title;$('#m-tag').textContent=p.tagline;$('#m-ov').textContent=p.overview;
  $('#m-hi').innerHTML=p.highlights.map(function(h){return '<li>'+icon('check')+'<span>'+esc(h)+'</span></li>'}).join('');
  $('#m-stack').innerHTML=p.stack.map(function(s){return '<span class="chip">'+esc(s)+'</span>'}).join('');
  $('#m-links').innerHTML=p.links.map(function(l,i){return '<a class="btn '+(i?'tonal':'filled')+'" href="'+esc(l[1])+'" target="_blank" rel="noopener">'+icon(l[2])+esc(l[0])+'</a>'}).join('');
  if(dlg.showModal){dlg.showModal();$('.m-body',dlg).scrollTop=0}else{location.href=p.links[0][1]}}
$$('[data-case]').forEach(function(b){b.addEventListener('click',function(){openCase(b.dataset.case)})});
$('#m-close').addEventListener('click',function(){dlg.close()});
dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});

/* copy email, local time */
$('#copy-mail').addEventListener('click',function(){
  if(navigator.clipboard)navigator.clipboard.writeText(EMAIL).then(function(){toast('Email address copied')},function(){toast(EMAIL)});else toast(EMAIL)});
function clock(){try{$('#local-time').textContent=new Intl.DateTimeFormat('en-GB',{hour:'numeric',minute:'2-digit',hour12:true,timeZone:CFG.timezone}).format(new Date())}catch(e){}}
clock();setInterval(clock,30000);

/* contact form: Apps Script, then FormSubmit, then a mailto fallback */
var form=$('#contact-form'),box=$('#form-msg'),btn=$('#f-submit'),lbl=$('.lbl',btn),success=$('#form-success'),count=$('#f-count');
var F={name:$('#f-name'),email:$('#f-email'),message:$('#f-msg')};
var RULES={name:function(v){return v.length>=2||'Please tell me your name.'},
  email:function(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)||"That email doesn't look quite right."},
  message:function(v){return v.length>=10||'A few more words, please (10+ characters).'}};
function check(k){var el=F[k],res=RULES[k](el.value.trim()),field=el.closest('.field'),err=$('.err',field);
  if(res===true){field.classList.remove('bad');el.removeAttribute('aria-invalid');if(err)err.remove();return true}
  field.classList.add('bad');el.setAttribute('aria-invalid','true');
  if(!err){err=document.createElement('span');err.className='err';err.id=el.id+'-err';field.appendChild(err);el.setAttribute('aria-describedby',err.id)}
  err.textContent=res;return false}
Object.keys(F).forEach(function(k){
  F[k].addEventListener('input',function(){if(F[k].closest('.field').classList.contains('bad'))check(k)});
  F[k].addEventListener('blur',function(){if(F[k].value.trim())check(k)})});
F.message.addEventListener('input',function(){count.textContent=F.message.value.length+' / 2000'});
function mailto(d){return 'mailto:'+EMAIL+'?subject='+encodeURIComponent('Project inquiry from '+d.name)+'&body='+encodeURIComponent(d.message+'\n\n'+d.name+' ('+d.email+')\nProject: '+d.project)}
function fail(d,serverMsg){box.innerHTML=(serverMsg?esc(serverMsg)+'<br>':"The message couldn't be sent from here right now. ")+
  '<a href="'+mailto(d)+'">Send it with your email app</a> (your text is already filled in), or write to <a href="mailto:'+EMAIL+'">'+EMAIL+'</a>.';box.hidden=false}
function done(name){form.hidden=true;success.hidden=false;$('#success-text').textContent='Thanks, '+name.split(' ')[0]+". I'll get back to you soon.";
  form.reset();count.textContent='0 / 2000';toast('Message sent. Talk soon!');$('#send-another').focus({preventScroll:true})}
form.addEventListener('submit',function(e){e.preventDefault();box.hidden=true;
  var d={name:F.name.value.trim(),email:F.email.value.trim(),message:F.message.value.trim(),
    project:(form.querySelector('input[name="project"]:checked')||{}).value||'Not specified'};
  if(form.elements._honey.value){done(d.name||'friend');return}
  var ok=['name','email','message'].map(check).every(Boolean);
  if(!ok){var bad=form.querySelector('[aria-invalid="true"]');if(bad)bad.focus();return}
  if(CFG.demo){box.textContent='This is the demo page, so nothing was sent. The form works once the profile is filled in.';box.hidden=false;return}
  btn.disabled=true;lbl.textContent='Sending…';
  var data={name:d.name,email:d.email,project:d.project,message:d.message};
  // text/plain keeps the request "simple": Apps Script does not answer a CORS preflight
  var tries=[];
  if(FORM_URL)tries.push([FORM_URL,{'Content-Type':'text/plain;charset=utf-8'},data]);
  if(CFG.formsubmit)tries.push([FORMSUBMIT,{'Content-Type':'application/json',Accept:'application/json'},
    {name:d.name,email:d.email,project:d.project,message:d.message,
      _subject:'New project inquiry from '+d.name+' (portfolio)',_replyto:d.email,_template:'table',_captcha:'false'}]);
  var serverMsg='';
  function attempt(i){
    if(i>=tries.length){fail(d,serverMsg);return Promise.resolve()}
    var t=tries[i],ctrl='AbortController' in window?new AbortController():null,timer=setTimeout(function(){if(ctrl)ctrl.abort()},15000);
    return fetch(t[0],{method:'POST',headers:t[1],body:JSON.stringify(t[2]),signal:ctrl?ctrl.signal:undefined})
      .then(function(res){return res.json().catch(function(){return {}}).then(function(j){
        clearTimeout(timer);if(res.ok&&String(j.success)==='true'){done(d.name);return}
        if(j&&j.message)serverMsg=j.message;return attempt(i+1)})},
      function(){clearTimeout(timer);return attempt(i+1)})}
  attempt(0).catch(function(){fail(d)}).then(function(){btn.disabled=false;lbl.textContent='Send message'})});
$('#send-another').addEventListener('click',function(){success.hidden=true;form.hidden=false;F.name.focus()});
$$('[data-quote]').forEach(function(a){a.addEventListener('click',function(){
  var r=form.querySelector('input[name="project"][value="'+a.dataset.quote+'"]');if(r)r.checked=true;
  if(success.hidden===false){success.hidden=true;form.hidden=false}})});
/* the frame's shape change is SVG animation: stop it for people who ask for less motion */
if(matchMedia('(prefers-reduced-motion:reduce)').matches){var ph=$('.avatar .ph');if(ph&&ph.pauseAnimations)ph.pauseAnimations()}
window.__pfOK=true;
})();
