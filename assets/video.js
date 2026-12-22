document.querySelectorAll('.video-start').forEach(button=>{
  button.addEventListener('click',()=>{
    const stage=button.closest('.video-stage');
    const id=button.dataset.video;
    if(!/^[A-Za-z0-9_-]{11}$/.test(id))return;
    const frame=document.createElement('iframe');
    frame.title=button.dataset.title;
    frame.src='https://www.youtube-nocookie.com/embed/'+id+'?rel=0';
    frame.allow='accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share';
    frame.referrerPolicy='strict-origin-when-cross-origin';
    frame.allowFullscreen=true;
    stage.replaceChildren(frame);
    frame.focus();
  });
});
