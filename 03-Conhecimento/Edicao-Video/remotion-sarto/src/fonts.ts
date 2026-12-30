import {continueRender, delayRender, staticFile} from 'remotion';
const h = delayRender('fonts');
Promise.all([
  new FontFace('Lora', `url(${staticFile('fonts/Lora.ttf')})`, {weight:'400 700'}).load(),
  new FontFace('Lora', `url(${staticFile('fonts/LoraItalic.ttf')})`, {weight:'400 700', style:'italic'}).load(),
  new FontFace('Mont', `url(${staticFile('fonts/Montserrat.ttf')})`, {weight:'100 900'}).load(),
]).then(fs => {fs.forEach(f => document.fonts.add(f)); continueRender(h);});
