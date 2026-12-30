import React from 'react';
import {AbsoluteFill, Audio, Img, interpolate, Sequence, staticFile, useCurrentFrame, Easing} from 'remotion';
import './fonts';
import {C} from './theme';
import {Full, Win, Title, Rule, Dark, Sfx, Logo, Grade} from './FimDeAno';
import BEATS from './beats.json';

const B = BEATS as number[];
const bf = (k: number) => Math.round(B[k] * 30);
export const R2TOTAL = bf(78) + 10;
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const cl = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};

const Foto: React.FC<{id: string; dur: number; pan?: number; z0?: number; z1?: number; pos?: string}> = ({id, dur, pan = 0, z0 = 1.06, z1 = 1.16, pos = '50% 50%'}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, dur], [z0, z1], {easing: ease});
  const x = interpolate(f, [0, dur], [0, pan * 24]);
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: C.deep}}>
      <Img src={staticFile(`fotos/${id}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${z}) translateX(${x}px)`, transformOrigin: '50% 25%'}} />
    </AbsoluteFill>
  );
};

const Flash: React.FC<{at: number; color?: string; peak?: number}> = ({at, color = '#FFE9C7', peak = 0.85}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [at - 2, at, at + 9], [0, peak, 0], cl);
  return <AbsoluteFill style={{background: color, opacity: o, mixBlendMode: 'screen', pointerEvents: 'none'}} />;
};

const Low: React.FC = () => <AbsoluteFill style={{background: 'linear-gradient(rgba(6,21,50,0) 48%, rgba(6,21,50,.72) 64%, rgba(6,21,50,.96))'}} />;

// aula ao vivo: slide + Maria em "tela"
const Aula: React.FC<{dur: number}> = ({dur}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 18], [0.92, 1], {...cl, easing: ease});
  const o = interpolate(f, [0, 10], [0, 1], cl);
  const z = interpolate(f, [0, dur], [1, 1.05]);
  const m = interpolate(f, [8, 24], [60, 0], {...cl, easing: ease});
  const dot = Math.floor(f / 15) % 2 === 0 ? 1 : 0.35;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, ${C.navy}, ${C.deep} 75%)`}}>
      <AbsoluteFill style={{opacity: .25, filter: 'blur(40px)'}}><Img src={staticFile('fotos/aula_slide.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>
      <div style={{position: 'absolute', top: 560, left: 40, width: 1000, opacity: o, transform: `scale(${s})`}}>
        <div style={{borderRadius: 22, overflow: 'hidden', boxShadow: '0 40px 90px rgba(0,0,0,.6)', border: `2px solid rgba(235,225,191,.25)`}}>
          <Img src={staticFile('fotos/aula_slide.jpg')} style={{width: 1000, display: 'block', transform: `scale(${z})`}} />
        </div>
        <div style={{position: 'absolute', right: -10, bottom: -150, width: 360, borderRadius: 18, overflow: 'hidden', border: `3px solid ${C.laranja}`,
          boxShadow: '0 30px 60px rgba(0,0,0,.6)', transform: `translateY(${m}px)`}}>
          <Img src={staticFile('fotos/aula_maria.jpg')} style={{width: 360, display: 'block'}} />
        </div>
        <div style={{position: 'absolute', top: -70, left: 0, display: 'flex', alignItems: 'center', gap: 14, fontFamily: 'Mont', fontWeight: 700, fontSize: 30, letterSpacing: '.25em', color: C.creme}}>
          <span style={{width: 18, height: 18, borderRadius: 9, background: '#E5322D', opacity: dot}} />AO VIVO
        </div>
      </div>
    </AbsoluteFill>
  );
};

// depoimentos em balões (sem nome nem foto do aluno)
const Chat: React.FC<{bg: string; msgs: string[]; step: number}> = ({bg, msgs, step}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{filter: 'blur(14px) brightness(.55)', transform: 'scale(1.1)'}}>
        <Img src={staticFile(`fotos/${bg}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(rgba(6,21,50,.55), rgba(6,21,50,.8))'}} />
      <div style={{position: 'absolute', top: 360, left: 80, fontFamily: 'Mont', fontWeight: 700, fontSize: 26, letterSpacing: '.4em', color: C.areia,
        opacity: interpolate(f, [0, 12], [0, 1], cl)}}>O QUE OS ALUNOS DISSERAM</div>
      <div style={{position: 'absolute', top: 430, left: 80, width: 120, height: 3, background: C.laranja, opacity: interpolate(f, [4, 16], [0, 1], cl)}} />
      <div style={{position: 'absolute', top: 500, left: 70, right: 70, display: 'flex', flexDirection: 'column', gap: 30}}>
        {msgs.map((t, i) => {
          const a = 6 + i * step;
          const o = interpolate(f, [a, a + 8], [0, 1], cl);
          const y = interpolate(f, [a, a + 14], [30, 0], {...cl, easing: ease});
          const sc = interpolate(f, [a, a + 10], [0.9, 1], {...cl, easing: ease});
          return (
            <div key={i} style={{alignSelf: 'flex-start', maxWidth: 860, opacity: o, transform: `translateY(${y}px) scale(${sc})`, transformOrigin: 'left center',
              background: 'rgba(251,247,236,.96)', color: C.deep, borderRadius: '8px 30px 30px 30px', padding: '28px 38px',
              fontFamily: 'Lora', fontSize: 50, lineHeight: 1.25, boxShadow: '0 20px 50px rgba(0,0,0,.45)', borderLeft: `8px solid ${C.laranja}`}}>
              “{t}”
            </div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1500, left: 80, fontFamily: 'Lora', fontStyle: 'italic', fontSize: 36, color: C.areia,
        opacity: interpolate(f, [6 + msgs.length * step, 18 + msgs.length * step], [0, 1], cl)}}>alunos da Sarto Oficial</div>
    </AbsoluteFill>
  );
};

type Kind = 'full' | 'win' | 'foto' | 'aula' | 'chat';
type S = {k: Kind; id: string; a: number; b: number; vol?: number; pan?: number; pos?: string; msgs?: string[]; step?: number};
const SH: S[] = [
  {k: 'full', id: 'A2', a: 0, b: 4, vol: 0.12},
  {k: 'foto', id: '5372', a: 4, b: 5, pos: '50% 20%', pan: 1},
  {k: 'foto', id: '5244', a: 5, b: 6, pos: '50% 20%', pan: -1},
  {k: 'foto', id: '5385', a: 6, b: 7, pos: '50% 20%', pan: 1},
  {k: 'foto', id: '5403', a: 7, b: 8, pan: -1},
  {k: 'win', id: 'B', a: 8, b: 14},
  {k: 'full', id: 'R1', a: 14, b: 16, vol: 0.1},
  {k: 'win', id: 'E', a: 16, b: 19},
  {k: 'aula', id: 'aula', a: 19, b: 23},
  {k: 'win', id: 'G', a: 23, b: 29},
  {k: 'full', id: 'C2', a: 29, b: 31},
  {k: 'full', id: 'b9457', a: 31, b: 33},
  {k: 'full', id: 'J2', a: 33, b: 35},
  {k: 'chat', id: '5328', a: 35, b: 41, step: 26, msgs: ['Aula foi maravilhosa!', 'Está muito bem estruturada! Faltava isso para nós, marítimos.']},
  {k: 'chat', id: '5285', a: 41, b: 47, step: 26, msgs: ['A aula não foi corrida e passou muita coisa.', 'Deu para entender legal, agora é treinar!']},
  {k: 'chat', id: '5356', a: 47, b: 51, step: 30, msgs: ['Até nas entrevistas de emprego… safa muito!']},
  {k: 'foto', id: '5231x', a: 0, b: 0},
];
const SH2: S[] = SH.filter(s => s.b > s.a).concat([
  {k: 'foto', id: '5403', a: 51, b: 55, pan: 0},
  {k: 'full', id: 'b9464', a: 55, b: 57},
  {k: 'win', id: 'L', a: 57, b: 61 + 2},
]);
// L tem 4,2 s: 57→63 (6 batidas); a virada vai para 63
const PLAN: S[] = SH2.map(s => s.id === 'L' ? {...s, b: 63} : s).concat([
  {k: 'full', id: 'M', a: 63, b: 67, vol: 0.12},
  {k: 'foto', id: '5342', a: 67, b: 69, pos: '50% 20%', pan: 1},
  {k: 'foto', id: '5328', a: 69, b: 71, pos: '50% 20%', pan: -1},
  {k: 'foto', id: '5244', a: 71, b: 73, pos: '50% 20%', pan: 1},
]);
const VOICE = PLAN.filter(s => s.k === 'win');

export const Retro2: React.FC = () => {
  const f = useCurrentFrame();
  const musicVol = (fr: number) => {
    const inVoice = VOICE.some(s => fr >= bf(s.a) - 6 && fr < bf(s.b));
    const base = inVoice ? 0.1 : 0.42;
    return base * interpolate(fr, [R2TOTAL - 70, R2TOTAL], [1, 0], cl) * interpolate(fr, [0, 8], [0, 1], cl);
  };
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <Audio src={staticFile('trilha.m4a')} startFrom={Math.round(13.31 * 30)} volume={musicVol} />
      {PLAN.map((s, i) => {
        const from = bf(s.a), dur = bf(s.b) - bf(s.a);
        return (
          <Sequence key={i} from={from} durationInFrames={dur}>
            {s.k === 'full' && <Full id={s.id} dur={dur} vol={s.vol ?? 0} />}
            {s.k === 'win' && <Win id={s.id} dur={dur} />}
            {s.k === 'foto' && <Foto id={s.id} dur={dur} pan={s.pan} pos={s.pos} />}
            {s.k === 'aula' && <Aula dur={dur} />}
            {s.k === 'chat' && <Chat bg={s.id} msgs={s.msgs!} step={s.step!} />}
          </Sequence>
        );
      })}
      <Grade />
      {[4, 5, 6, 7].map(k => <Flash key={k} at={bf(k)} peak={0.5} />)}

      {/* abertura */}
      <Sequence from={0} durationInFrames={bf(4)}><Dark a={0.5} /></Sequence>
      <Title text="RETROSPECTIVA" font="Mont" weight={600} size={24} spacing=".5em" color={C.areia} top={770} from={4} to={bf(4)} />
      <Title text="2026" size={220} top={812} from={14} to={bf(4)} />
      <Rule top={1072} from={24} to={bf(4)} />
      <Title text="Sarto Oficial" italic size={46} color={C.areia} top={1096} from={30} to={bf(4)} />

      <Sequence from={bf(4)} durationInFrames={bf(8) - bf(4)}><Low /></Sequence>
      <Title text="Um ano a bordo" italic size={80} top={1380} from={bf(4)} to={bf(8)} color={C.creme} />

      <Sequence from={bf(14)} durationInFrames={bf(16) - bf(14)}><Low /></Sequence>
      <Title text="Cada dúvida no rádio." italic size={70} top={1380} from={bf(14) + 2} to={bf(16)} />

      <Title text={<>Aulas ao vivo,<br/>do jeito que se fala a bordo.</>} italic size={52} top={1300} from={bf(19) + 10} to={bf(23)} color={C.creme} />

      <Sequence from={bf(29)} durationInFrames={bf(35) - bf(29)}><Low /></Sequence>
      <Title text="Bastidores." italic size={84} top={1380} from={bf(29) + 2} to={bf(35)} />
      <Title text="cada aula feita com carinho" size={40} top={1490} from={bf(31)} to={bf(35)} color={C.areia} />

      {/* gratidão */}
      <Sequence from={bf(51)} durationInFrames={bf(57) - bf(51)}><Low /></Sequence>
      <Title text="Obrigada." italic size={130} top={1290} from={bf(51) + 4} to={bf(55)} color={C.creme} />
      <Title text="por confiar e embarcar com a gente." size={44} top={1460} from={bf(52)} to={bf(55)} color={C.areia} />
      <Title text="Foi um ano incrível." italic size={72} top={1380} from={bf(55) + 2} to={bf(57)} />

      {/* virada: 2027 */}
      <Sequence from={bf(63)} durationInFrames={bf(67) - bf(63)}><AbsoluteFill style={{background: 'radial-gradient(ellipse 90% 30% at 50% 47%, rgba(6,21,50,.85), rgba(6,21,50,.55) 70%)'}} /></Sequence>
      <Flash at={bf(63)} />
      <Title text="E em 2027..." italic size={84} top={760} from={bf(63) + 2} to={bf(67)} color={C.areia} />
      <Title text="TEM MAIS." font="Mont" weight={800} size={128} spacing=".04em" top={880} from={bf(65)} to={bf(67)} color={C.laranja} />
      <Sequence from={bf(67)} durationInFrames={bf(73) - bf(67)}><Low /></Sequence>
      <Title text="Mais aulas." font="Mont" weight={800} size={88} top={1380} from={bf(67)} to={bf(69)} color={C.creme} />
      <Title text="Mais portos." font="Mont" weight={800} size={88} top={1380} from={bf(69)} to={bf(71)} color={C.creme} />
      <Title text="Mais conquistas." font="Mont" weight={800} size={88} top={1380} from={bf(71)} to={bf(73)} color={C.laranja} />

      {/* assinatura */}
      <Sequence from={bf(73)}><AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 45%, ${C.navy}, ${C.deep} 70%)`}} /></Sequence>
      <Sequence from={bf(73)}><Logo /></Sequence>
      <Title text="FELIZ 2027" font="Mont" weight={700} size={40} spacing=".38em" top={1470} from={bf(74)} to={R2TOTAL} color={C.creme} />
      <AbsoluteFill style={{background: '#000', opacity: interpolate(f, [R2TOTAL - 18, R2TOTAL], [0, 1], {extrapolateLeft: 'clamp'})}} />

      {/* som */}
      <Sfx at={2} s="sub_drop" v={0.7} />
      {[4, 8, 14, 16, 19, 23, 29, 31, 33, 35, 41, 47, 51, 55, 57, 67, 69, 71].map(k => <Sfx key={k} at={bf(k) - 5} s="whoosh_cinematico_grave" v={0.2} />)}
      {[5, 6, 7].map(k => <Sfx key={'i' + k} at={bf(k)} s="impacto_seco" v={0.22} />)}
      {PLAN.filter(s => s.k === 'chat').flatMap(s => s.msgs!.map((_, i) => <Sfx key={s.id + i} at={bf(s.a) + 6 + i * s.step!} s="pop" v={0.35} />))}
      <Sfx at={bf(63) - 120} s="riser_tensao_4s" v={0.35} />
      <Sfx at={bf(63)} s="impacto_seco" v={0.6} />
      <Sfx at={bf(65)} s="sub_drop" v={0.6} />
      <Sfx at={bf(73) + 4} s="brilho_shimmer" v={0.5} />
    </AbsoluteFill>
  );
};
