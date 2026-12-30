import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import './fonts';
import {C} from './theme';
import words from './words.json';

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const fade = (f: number, a: number, b: number, d = 12) =>
  interpolate(f, [a, a + d, b - d, b], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

type Shot = {id: string; from: number; dur: number; mode: 'full' | 'win'; vol?: number};
// timeline (30 fps)
export const SHOTS: Shot[] = [
  {id: 'A', from: 0, dur: 108, mode: 'full', vol: 0.25},
  {id: 'B', from: 108, dur: 128, mode: 'win'},
  {id: 'C', from: 236, dur: 63, mode: 'full', vol: 0},
  {id: 'D', from: 299, dur: 90, mode: 'win'},
  {id: 'E', from: 389, dur: 68, mode: 'win'},
  {id: 'F', from: 457, dur: 78, mode: 'win'},
  {id: 'G', from: 535, dur: 116, mode: 'win'},
  {id: 'I', from: 651, dur: 138, mode: 'win'},
  {id: 'J', from: 789, dur: 90, mode: 'full', vol: 0},
  {id: 'K1', from: 879, dur: 90, mode: 'full', vol: 0.15},
  {id: 'K2', from: 969, dur: 90, mode: 'full', vol: 0.2},
  {id: 'L', from: 1059, dur: 132, mode: 'win'},
  {id: 'M', from: 1191, dur: 180, mode: 'full', vol: 0.2},
];
export const TOTAL = 1371;

export const Grade: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(ellipse 85% 70% at 50% 45%, rgba(0,0,0,0) 55%, rgba(3,10,28,.55) 100%)'}} />
);

export const Full: React.FC<{id: string; dur: number; vol: number}> = ({id, dur, vol}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, dur], [1.04, 1.12], {easing: ease});
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: C.deep}}>
      <OffthreadVideo src={staticFile(`clips/${id}.mp4`)} volume={vol} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
    </AbsoluteFill>
  );
};

const WIN_TOP = 250, WIN_H = 1218;
export const Win: React.FC<{id: string; dur: number}> = ({id, dur}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, dur], [1.0, 1.05], {easing: ease});
  const src = staticFile(`clips/${id}.mp4`);
  return (
    <AbsoluteFill style={{background: `linear-gradient(${C.navy}, ${C.deep})`}}>
      <AbsoluteFill style={{opacity: 0.35, filter: 'blur(38px) saturate(.8)', transform: 'scale(1.3)'}}>
        <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(rgba(6,21,50,.55), rgba(6,21,50,.25) 40%, rgba(6,21,50,.85))'}} />
      <div style={{position: 'absolute', top: WIN_TOP, left: 0, width: 1080, height: WIN_H, overflow: 'hidden',
        boxShadow: '0 40px 90px rgba(0,0,0,.55)'}}>
        <OffthreadVideo src={src} volume={1} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
        <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(rgba(0,0,0,0) 78%, rgba(6,21,50,.35))'}} />
      </div>
      <div style={{position: 'absolute', top: WIN_TOP - 2, left: 0, right: 0, height: 2, background: C.laranja, opacity: .9}} />
      <div style={{position: 'absolute', top: WIN_TOP + WIN_H, left: 0, right: 0, height: 2, background: C.laranja, opacity: .9}} />
      <Caption id={id} />
    </AbsoluteFill>
  );
};

// legenda: frase inteira em areia, palavra falada em laranja
export const Caption: React.FC<{id: string}> = ({id}) => {
  const f = useCurrentFrame();
  const t = f / 30;
  const W = (words as Record<string, [number, number, string][]>)[id] || [];
  // agrupa em blocos de até 6 palavras
  const groups: [number, number, string][][] = [];
  W.forEach((w, i) => { if (i % 6 === 0) groups.push([]); groups[groups.length - 1].push(w); });
  const g = groups.find((gr, i) => t >= gr[0][0] - 0.15 && (i === groups.length - 1 || t < groups[i + 1][0][0] - 0.15));
  if (!g) return null;
  const op = interpolate(t - g[0][0], [-0.15, 0.05], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: WIN_TOP + WIN_H + 34, left: 70, right: 70, textAlign: 'center', opacity: op,
      fontFamily: 'Lora', fontWeight: 600, fontSize: 46, lineHeight: 1.25, color: C.areia, textShadow: '0 2px 12px rgba(0,0,0,.6)'}}>
      {g.map((w, i) => { const nx = g[i + 1] ? g[i + 1][0] : w[1] + 0.3; const on = t >= w[0] - 0.05 && t < nx - 0.05; return (
        <span key={i} style={{color: on ? C.laranja : C.areia}}>{w[2]} </span>
      );})}
    </div>
  );
};

export const Title: React.FC<{text: React.ReactNode; size?: number; top: number; from: number; to: number; italic?: boolean; color?: string; spacing?: string; font?: string; weight?: number}> =
  ({text, size = 80, top, from, to, italic, color = C.creme, spacing = '0', font = 'Lora', weight = 400}) => {
  const f = useCurrentFrame();
  const o = fade(f, from, to, 18);
  const y = interpolate(f, [from, from + 30], [24, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const blur = interpolate(f, [from, from + 20], [10, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top, left: 60, right: 60, textAlign: 'center', opacity: o, transform: `translateY(${y}px)`, filter: `blur(${blur}px)`,
      fontFamily: font, fontStyle: italic ? 'italic' : 'normal', fontWeight: weight, fontSize: size, color, letterSpacing: spacing, lineHeight: 1.15,
      textShadow: '0 4px 30px rgba(0,0,0,.55)'}}>{text}</div>
  );
};

export const Rule: React.FC<{top: number; from: number; to: number}> = ({top, from, to}) => {
  const f = useCurrentFrame();
  const w = interpolate(f, [from, from + 24], [0, 140], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  return <div style={{position: 'absolute', top, left: 540 - w / 2, width: w, height: 2, background: C.laranja, opacity: fade(f, from, to, 10)}} />;
};

export const Dark: React.FC<{a: number}> = ({a}) => <AbsoluteFill style={{background: `linear-gradient(rgba(6,21,50,${a * .5}), rgba(6,21,50,${a}))`}} />;

export const Sfx: React.FC<{at: number; s: string; v?: number}> = ({at, s, v = 0.5}) => (
  <Sequence from={at} layout="none"><Audio src={staticFile(`sfx/${s}.wav`)} volume={v} /></Sequence>
);

export const FimDeAno: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: C.deep}}>
      {SHOTS.map(s => (
        <Sequence key={s.id} from={s.from} durationInFrames={s.dur}>
          {s.mode === 'full' ? <Full id={s.id} dur={s.dur} vol={s.vol ?? 0} /> : <Win id={s.id} dur={s.dur} />}
        </Sequence>
      ))}
      <Grade />

      {/* abertura: 2026 */}
      <Sequence from={0} durationInFrames={108}><Dark a={0.55} /></Sequence>
      <Title text="SARTO OFICIAL APRESENTA" font="Mont" weight={600} size={22} spacing=".42em" color={C.areia} top={760} from={8} to={100} />
      <Title text="2026" size={210} weight={400} top={810} from={22} to={104} />
      <Rule top={1060} from={34} to={104} />

      {/* boomerang: um ano a bordo */}
      <Sequence from={236} durationInFrames={63}><Dark a={0.6} /></Sequence>
      <Title text="Um ano inteiro" italic size={74} top={1180} from={240} to={299} color={C.areia} />
      <Title text="A BORDO COM VOCÊ" font="Mont" weight={700} size={52} spacing=".12em" top={1270} from={248} to={299} />

      {/* gratidão */}
      <Sequence from={789} durationInFrames={90}><Dark a={0.7} /></Sequence>
      <Title text="Obrigada" italic size={110} top={1080} from={795} to={879} color={C.creme} />
      <Title text="a cada aluno que embarcou com a gente." size={50} top={1230} from={808} to={879} color={C.areia} />

      {/* 2027 */}
      <Sequence from={879} durationInFrames={180}><Dark a={0.55} /></Sequence>
      <Title text="2027" size={210} top={780} from={890} to={1055} />
      <Rule top={1030} from={900} to={1055} />
      <Title text="Rumo aos próximos portos." italic size={62} top={1060} from={912} to={1055} color={C.areia} />

      {/* fechamento */}
      <Sequence from={1191} durationInFrames={180}><Dark a={0.8} /></Sequence>
      <Title text={<>O depois que você está esperando<br/>não aparece.</>} italic size={54} top={560} from={1196} to={1371} color={C.areia} />
      <Title text="Você cria ele." italic size={64} top={700} from={1218} to={1371} color={C.laranja} weight={600} />
      <Sequence from={1250}><Logo /></Sequence>
      <Title text="FELIZ 2027" font="Mont" weight={700} size={40} spacing=".38em" top={1470} from={1272} to={1371} color={C.creme} />

      {/* fade final */}
      <AbsoluteFill style={{background: '#000', opacity: interpolate(f, [TOTAL - 20, TOTAL], [0, 1], {extrapolateLeft: 'clamp'})}} />

      {/* som */}
      <Sfx at={6} s="sub_drop" v={0.8} />
      <Sfx at={98} s="whoosh_cinematico_grave" v={0.5} />
      <Sfx at={228} s="whoosh_cinematico_grave" v={0.4} />
      <Sfx at={238} s="impacto_seco" v={0.5} />
      <Sfx at={780} s="whoosh_cinematico_grave" v={0.4} />
      <Sfx at={872} s="whoosh_cinematico_grave" v={0.5} />
      <Sfx at={884} s="sub_drop" v={0.7} />
      <Sfx at={1185} s="whoosh_cinematico_grave" v={0.4} />
      <Sfx at={1250} s="brilho_shimmer" v={0.5} />
    </AbsoluteFill>
  );
};

export const Logo: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 24], [0, 1], {extrapolateRight: 'clamp'});
  const s = interpolate(f, [0, 60], [0.94, 1], {extrapolateRight: 'clamp', easing: ease});
  const sweep = interpolate(f, [10, 50], [-120, 220], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 930, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: o, transform: `scale(${s})`}}>
      <div style={{position: 'relative', width: 420}}>
        <Img src={staticFile('img/logo_v_areia.png')} style={{width: 420}} />
        <div style={{position: 'absolute', inset: 0, mixBlendMode: 'overlay',
          background: `linear-gradient(105deg, transparent ${sweep - 30}%, rgba(255,255,255,.9) ${sweep}%, transparent ${sweep + 30}%)`,
          WebkitMaskImage: `url(${staticFile('img/logo_v_areia.png')})`, WebkitMaskSize: '100% 100%'}} />
      </div>
    </div>
  );
};
