// Shared page behaviour: footer year, solid header on scroll, reveal-on-scroll,
// and the GHL chat widget opened from our own "Ask" buttons (its bubble is hidden).
(function(){
  var yr=document.getElementById('yr');if(yr)yr.textContent=new Date().getFullYear();
  var h=document.getElementById('hdr');if(h){var s=function(){h.classList.toggle('solid',scrollY>40)};s();addEventListener('scroll',s,{passive:true})}
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});document.querySelectorAll('.rv').forEach(function(el){io.observe(el)})}else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}
  var hide=function(){var w=document.querySelector('chat-widget');var sr=w&&w.shadowRoot;if(!sr)return false;if(!sr.getElementById('ou-hide')){var st=document.createElement('style');st.id='ou-hide';st.textContent='.lc_text-widget--bubble,.lc_text-widget_prompt--msg-bubble,.lc_text-widget_prompt--prompt-close{display:none!important}';sr.appendChild(st)}return true};
  var t=setInterval(function(){if(hide())clearInterval(t)},300);setTimeout(function(){clearInterval(t)},20000);
  document.addEventListener('click',function(e){var a=e.target.closest('.js-ask');if(!a)return;var cw=window.leadConnector&&window.leadConnector.chatWidget;if(cw&&cw.openWidget){e.preventDefault();hide();cw.openWidget()}});
})();
