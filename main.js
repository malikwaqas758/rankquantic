(function(){
"use strict";
var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/* Header shadow */
var header=document.querySelector(".site-header"),sticky=document.querySelector(".sticky-cta");
function onScroll(){if(header)header.classList.toggle("scrolled",window.scrollY>8);
  if(sticky)sticky.classList.toggle("show",window.scrollY>560);}
window.addEventListener("scroll",onScroll,{passive:true});onScroll();

/* Mega menu: hover intent + keyboard */
var items=document.querySelectorAll(".nav-item.has-mega");
items.forEach(function(item){
  var btn=item.querySelector(".nav-link"),timer=null;
  function open(){clearTimeout(timer);items.forEach(function(o){if(o!==item)closeItem(o);});item.classList.add("open");btn.setAttribute("aria-expanded","true");}
  function closeItem(o){o.classList.remove("open");var b=o.querySelector(".nav-link");if(b)b.setAttribute("aria-expanded","false");}
  function scheduleClose(){clearTimeout(timer);timer=setTimeout(function(){closeItem(item);},220);}
  item.addEventListener("mouseenter",function(){clearTimeout(timer);timer=setTimeout(open,90);});
  item.addEventListener("mouseleave",scheduleClose);
  btn.addEventListener("click",function(e){
    if(window.matchMedia("(hover: none)").matches){e.preventDefault();item.classList.contains("open")?closeItem(item):open();}
  });
  item.addEventListener("focusin",open);
  item.addEventListener("focusout",function(e){if(!item.contains(e.relatedTarget))closeItem(item);});
  item.addEventListener("keydown",function(e){if(e.key==="Escape"){closeItem(item);btn.focus();}});
});
document.addEventListener("click",function(e){
  if(!e.target.closest(".nav-item.has-mega"))items.forEach(function(o){o.classList.remove("open");var b=o.querySelector(".nav-link");if(b)b.setAttribute("aria-expanded","false");});
});

/* Mobile drawer */
var menuBtn=document.querySelector(".menu-btn"),drawer=document.querySelector(".drawer"),
    overlay=document.querySelector(".drawer-overlay"),closeBtn=document.querySelector(".drawer-close");
function openDrawer(){drawer.classList.add("open");overlay.classList.add("show");document.body.classList.add("no-scroll");menuBtn.setAttribute("aria-expanded","true");if(closeBtn)closeBtn.focus();}
function closeDrawer(){drawer.classList.remove("open");overlay.classList.remove("show");document.body.classList.remove("no-scroll");menuBtn.setAttribute("aria-expanded","false");}
if(menuBtn&&drawer){
  menuBtn.addEventListener("click",openDrawer);
  closeBtn.addEventListener("click",function(){closeDrawer();menuBtn.focus();});
  overlay.addEventListener("click",closeDrawer);
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&drawer.classList.contains("open")){closeDrawer();menuBtn.focus();}});
  drawer.querySelectorAll("a").forEach(function(a){a.addEventListener("click",closeDrawer);});
}
document.querySelectorAll(".drawer-toggle").forEach(function(t){
  t.addEventListener("click",function(){
    var sub=document.getElementById(t.getAttribute("aria-controls"));
    var open=sub.classList.toggle("open");
    t.setAttribute("aria-expanded",open?"true":"false");
  });
});

/* Scroll reveal */
var revealEls=document.querySelectorAll(".reveal");
if(reduced||!("IntersectionObserver" in window)){revealEls.forEach(function(el){el.classList.add("in");});}
else{
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target);}});
  },{threshold:.12,rootMargin:"0px 0px -40px 0px"});
  revealEls.forEach(function(el){io.observe(el);});
}

/* Counters in the stats band */
var counters=document.querySelectorAll("[data-count]");
function runCounter(el){
  var target=parseInt(el.getAttribute("data-count"),10),start=null,dur=1300;
  if(reduced){el.textContent=target;return;}
  function tick(ts){if(!start)start=ts;var p=Math.min((ts-start)/dur,1);
    el.textContent=Math.round(target*(1-Math.pow(1-p,3)));
    if(p<1)requestAnimationFrame(tick);}
  requestAnimationFrame(tick);
}
if("IntersectionObserver" in window){
  var cio=new IntersectionObserver(function(entries){
    entries.forEach(function(en){if(en.isIntersecting){runCounter(en.target);cio.unobserve(en.target);}});
  },{threshold:.5});
  counters.forEach(function(el){cio.observe(el);});
}else{counters.forEach(runCounter);}

/* Pricing toggle */
var toggleBtns=document.querySelectorAll(".price-toggle button");
toggleBtns.forEach(function(btn){
  btn.addEventListener("click",function(){
    toggleBtns.forEach(function(b){b.classList.toggle("active",b===btn);b.setAttribute("aria-pressed",b===btn?"true":"false");});
    var mode=btn.getAttribute("data-mode");
    document.querySelectorAll(".price-card").forEach(function(card){
      var type=card.getAttribute("data-type");
      card.classList.toggle("price-dim",mode!=="all"&&type!==mode);
    });
  });
});

/* FAQ: close others when one opens */
var faqs=document.querySelectorAll(".faq details");
faqs.forEach(function(d){d.addEventListener("toggle",function(){
  if(d.open)faqs.forEach(function(o){if(o!==d)o.open=false;});
});});

/* Contact form: sends to info@rankquantic.com (Forward Email mailbox) */
var form=document.getElementById("audit-form");
if(form){form.addEventListener("submit",function(e){
  e.preventDefault();
  var note=document.getElementById("form-note");
  var btn=form.querySelector("button[type=submit]");
  if(btn){btn.disabled=true;btn.textContent="Sending...";}
  fetch("https://formsubmit.co/ajax/info@rankquantic.com",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(Object.fromEntries(new FormData(form)))})
  .then(function(r){return r.json();})
  .then(function(d){
    if(d&&(d.success==="true"||d.success===true)){
      form.reset();
      if(note)note.textContent="Request sent. We reply within one business day from info@rankquantic.com.";
      if(btn)btn.textContent="Request sent";
    }else{throw new Error("send failed");}
  })
  .catch(function(){
    if(note)note.textContent="Sending failed. Please email info@rankquantic.com directly or call +1 (206) 638-5917.";
    if(btn){btn.disabled=false;btn.textContent="Send my free audit request";}
  });
});}
})();
