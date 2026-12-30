import * as Phaser from './node_modules/phaser/dist/phaser.esm.js';
import { initial, advance } from './simulation.js';
const status = document.querySelector('#status');
const keys = new Set();
window.addEventListener('keydown', e => { if (['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key)) e.preventDefault(); keys.add(e.key.toLowerCase()); });
window.addEventListener('keyup', e => keys.delete(e.key.toLowerCase()));
window.addEventListener('blur', () => keys.clear());
const axis = (a,b,c,d) => Number(keys.has(a)||keys.has(b))-Number(keys.has(c)||keys.has(d));
let state=initial();
new Phaser.Game({
  type: Phaser.AUTO, audio:{noAudio:true}, parent:'game', width:900,height:560,
  backgroundColor:'#162734', scale:{mode:Phaser.Scale.FIT,autoCenter:Phaser.Scale.CENTER_BOTH},
  scene:{
    create() {
      const board=this.add.graphics();
      board.fillStyle(0x243d4a); board.fillRoundedRect(50,30,800,500,12);
      board.lineStyle(1,0x365966);
      for(let x=50;x<=850;x+=80) board.lineBetween(x,30,x,530);
      for(let y=30;y<=530;y+=80) board.lineBetween(50,y,850,y);
      this.add.circle(750,280,32,0xf2c666).setStrokeStyle(3,0xffe5a2);
      this.player=this.add.rectangle(150,280,38,38,0x45d7a5).setStrokeStyle(3,0x126b60);
      status.textContent='Reach the gold beacon';
    },
    update(_,delta) {
      if(keys.has('r')) state=initial();
      state=advance(state,axis('arrowright','d','arrowleft','a'),axis('arrowup','w','arrowdown','s'),delta/1000);
      this.player.setPosition(450+100*state.x,280-100*state.y);
      status.textContent=state.won?'Goal reached!':'Reach the gold beacon';
    }
  }
});
