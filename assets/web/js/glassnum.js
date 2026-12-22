/* The glass number on Today (Duskfall 2.0). The drawing code is copied as is from Ev's standard: digits and ":" only.
   <span class="sk-gnum" data-sk-num="9" style="--sk-gn:168px"></span>, then Engram.glassNumber(element). */
(function () {
  'use strict';
  /* ---------- Glass number. Digits are placed by their ink, in ems. ---------- */
  var INK={0:[.04,.585],1:[.075,.354],2:[.02,.554],3:[.055,.537],4:[.018,.594],5:[.035,.557],6:[.05,.564],7:[.03,.553],8:[.054,.525],9:[.05,.564],':':[.084,.225]};
  var TINT=[['#E6FFFB','#8FE0DE','#3C7C93'],['#E2F2FF','#93B8F2','#3E5AA4'],['#E4E8FF','#A3AEF8','#4A52A8'],['#E6E4FF','#A29AF2','#4C4699'],['#FAEAFF','#CBA2EA','#64488F']];
  var SLOTS=[[],[1],[0,3],[0,1,4],[0,1,3,4],[0,1,2,3,4]],id=0;
  function number(el){
    var s=(el.getAttribute('data-sk-num')||'').replace(/[^0-9:]/g,'').slice(0,5),fs=parseFloat(getComputedStyle(el).getPropertyValue('--sk-gn'))||168;
    var n='skn'+id++,pad=3,e=0,slot=SLOTS[s.length]||SLOTS[5];
    var g=s.split('').map(function(c,i,a){var p=a[i-1],l=e+(!i?0:c===':'||p===':'?.032:p==='1'?.022:-.055);e=l+INK[c][1]-INK[c][0];return{c:c,x:(pad+(l-INK[c][0])*fs).toFixed(1),t:TINT[slot[i]],k:n+i,pair:i&&c!==':'&&p!==':'};});
    var W=Math.ceil(e*fs)+pad*2,H=Math.ceil(fs*.735)+pad*2,y=(pad+fs*.715).toFixed(1);
    var T=function(q,a){return '<text x="'+q.x+'" y="'+y+'" font-family="Jost,sans-serif" font-weight="500" font-size="'+fs+'" '+a+'>'+q.c+'</text>';};
    var M=function(m,k){return '<mask id="'+m+'" maskUnits="userSpaceOnUse" x="0" y="0" width="'+W+'" height="'+H+'"><rect width="'+W+'" height="'+H+'" fill="#fff"/>'+k.map(function(q){return T(q,'fill="#000"');}).join('')+'</mask>';};
    var box='width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'"';
    /* 1 shadow, 2 frost, 3 a tint for each digit, 4 a line around the outside only; a later digit covers the one before it */
    el.innerHTML='<svg aria-hidden="true" '+box+'><defs><filter id="'+n+'s" x="-20%" y="-20%" width="150%" height="150%"><feGaussianBlur stdDeviation="'+fs*.05+'"/></filter><clipPath id="'+n+'c">'+g.map(function(q){return T(q,'');}).join('')+'</clipPath></defs><g filter="url(#'+n+'s)">'+g.map(function(q){return T(q,'fill="#000103" fill-opacity=".8" transform="translate('+fs*.022+' '+fs*.05+')"');}).join('')+'</g></svg><i style="clip-path:url(#'+n+'c)"></i><svg role="img" aria-label="'+s+'" '+box+'><defs><linearGradient id="'+n+'e" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff"/><stop offset=".5" stop-color="#E3EAFF" stop-opacity=".8"/><stop offset="1" stop-color="#F3EBFF" stop-opacity=".92"/></linearGradient>'
      +g.map(function(q,i){var nx=g[i+1]&&g[i+1].pair?[g[i+1]]:[];return '<linearGradient id="'+q.k+'g" x1="0" y1="0" x2=".55" y2="1"><stop stop-color="'+q.t[0]+'" stop-opacity=".94"/><stop offset=".42" stop-color="'+q.t[1]+'" stop-opacity=".7"/><stop offset="1" stop-color="'+q.t[2]+'" stop-opacity=".55"/></linearGradient>'+M(q.k+'f',nx)+M(q.k+'o',[q].concat(nx));}).join('')+'</defs>'
      +g.map(function(q){return '<g mask="url(#'+q.k+'f)">'+T(q,'fill="url(#'+q.k+'g)"')+'</g>';}).join('')
      +g.map(function(q){return '<g mask="url(#'+q.k+'o)">'+T(q,'fill="none" stroke="url(#'+n+'e)" stroke-width="'+Math.max(1.8,fs*.0159)+'" stroke-linejoin="round"')+'</g>';}).join('')+'</svg>';
  }
  (window.Engram = window.Engram || {}).glassNumber = number;
})();
