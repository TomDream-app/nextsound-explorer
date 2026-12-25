(()=>{
'use strict';
if(location.hostname!=='nextsoundawards.com'||!/^\/explore\/?$/.test(location.pathname)){alert('Open NEXT SOUND Explore first.');return;}
const id='ns-page-jump';const old=document.getElementById(id);if(old){old.remove();return;}
function state(){
 const nav=document.querySelector('.catalogue-pagination');if(!nav)throw Error('Explore pagination not found.');
 const key=Object.keys(nav).find(k=>k.startsWith('__reactFiber$'));
 for(let f=nav[key];f;f=f.return){const h=[];for(let p=f.memoizedState;p&&h.length<14;p=p.next)h.push(p);
 if(h.length>=14&&['ALL','POP','ELECTRONIC','CINEMATIC','EXPERIMENTAL'].includes(h[0].memoizedState)&&['new','top-rated'].includes(h[1].memoizedState)&&Number.isSafeInteger(h[5].memoizedState)&&typeof h[5].queue?.dispatch==='function')return {nav,hook:h[5],category:h[0].memoizedState,mode:h[12].memoizedState?'SEARCH':h[1].memoizedState};}
 throw Error('Unsupported site version. Use native navigation.');
}
try{state();}catch(e){alert(e.message);return;}
const host=document.createElement('div');host.id=id;host.style.cssText='all:initial!important;position:fixed!important;top:100px!important;right:12px!important;z-index:99999!important;max-width:calc(100vw - 24px)!important';
const root=host.attachShadow({mode:'open'});root.innerHTML=`<style>:host{color-scheme:dark}form{box-sizing:border-box;width:240px;max-width:100%;background:#171717;color:#fff;border:1px solid #777;border-radius:10px;padding:12px;font:14px system-ui;box-shadow:0 4px 16px #0005}header,section{display:flex;align-items:center;gap:8px}header{justify-content:space-between;margin-bottom:8px}input,button{box-sizing:border-box;font:inherit;border:1px solid #888;border-radius:5px;padding:6px;color:#fff;background:#333}input{width:85px;background:#fff;color:#111}button{cursor:pointer}button:disabled{opacity:.5;cursor:default}small{display:block;margin:7px 0;color:#ddd;overflow-wrap:anywhere}button:focus-visible,input:focus-visible{outline:2px solid #8ddfff}</style><form><header><strong>Page Navigator 1.4</strong><button type="button" aria-label="Close navigator">×</button></header><small id="context"></small><section><label for="page">Page</label><input id="page" type="number" min="1" max="100000" step="1" required><button type="submit">GO</button></section><small id="status" role="status" aria-live="polite"></small></form>`;
const form=root.querySelector('form'),input=root.querySelector('input'),status=root.querySelector('#status'),context=root.querySelector('#context'),go=root.querySelector('button[type=submit]');
let signature='',timer;
function view(){const s=state(),section=s.nav.closest('.catalogue'),page=Number(s.nav.querySelector('span')?.textContent.match(/\d+/)?.[0]);if(!section||!page)throw Error('Pagination unavailable.');const scope=s.category+' · '+s.mode.toUpperCase(),key=JSON.stringify([scope,section.querySelector('.catalogue-search input')?.value.trim()||'']);return {...s,page,scope,key,empty:[...section.querySelectorAll('.catalogue-status')].some(x=>/^No tracks (on|found on) this page/i.test(x.textContent))};}
function sync(){if(!host.isConnected){clearInterval(timer);return;}try{const v=view(),sig=v.key+' · '+v.page;context.textContent=v.scope+' · PAGE '+v.page;go.disabled=false;if(sig!==signature){input.value=v.page;signature=sig;}status.textContent=v.empty?'No tracks on this page. Choose another page.':'';}catch(e){go.disabled=true;status.textContent=e.message;}}
function navigate(n){const v=view();if(!Number.isSafeInteger(n)||n<1||n>100000)throw Error('Enter a page from 1 to 100000.');v.hook.queue.dispatch(n);}
form.onsubmit=e=>{e.preventDefault();try{navigate(Number(input.value));}catch(err){status.textContent=err.message;}};
root.querySelector('header button').onclick=()=>{clearInterval(timer);host.remove();};document.body.appendChild(host);timer=setInterval(sync,250);sync();
})();
