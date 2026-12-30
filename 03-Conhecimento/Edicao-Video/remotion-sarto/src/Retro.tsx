import React from 'react';
import {AbsoluteFill, Audio, Img, interpolate, Sequence, staticFile, useCurrentFrame, Easing} from 'remotion';
import './fonts';
import {C} from './theme';
import {Full, Win, Title, Rule, Dark, Sfx, Logo, Grade} from './FimDeAno';

// grade de batidas da trilha (80,7 BPM) a partir de 13,31 s da faixa
const B = [0,0.71,1.46,2.2,2.94,3.66,4.41,5.15,5.89,6.61,7.36,8.1,8.84,9.56,10.3,11.02,11.77,12.51,13.23,13.97,14.72,15.44,16.18,16.92,17.67,18.39,19.13,19.87,20.61,21.33,22.08,22.82,23.56,24.28,25.03,25.75,26.51,27.23,27.98,28.69,29.46,30.18,30.92,31.64,32.39,33.13,33.87,34.59,35.34,36.06,36.82,37.54,38.28,39.0,39.75,40.49,41.23,41.95,42.7,43.42,44.18,44.9,45.65,46.37];
const bf = (k: number) => Math.round(B[k] * 30);
export const RTOTAL = bf(62) + 6;
const ease = Easing.bezier(0.16, 1, 0.3, 1);

type S = {id: string; a: number; b: number; kind: 'full' | 'win' | 'foto'; vol?: number; pan?: number};
const SH: S[] = [
  {id: 'A2', a: 0, b: 4, kind: 'full', vol: 0.12},
  {id: '5365', a: 4, b: 6, kind: 'foto', pan: 1},
  {id: 'C2', a: 6, b: 8, kind: 'full'},
  {id: 'B', a: 8, b: 14, kind: 'win'},
  {id: '5240', a: 14, b: 16, kind: 'foto', pan: -1},
  {id: 'R1', a: 16, b: 18, kind: 'full', vol: 0.1},
  {id: 'E', a: 18, b: 21, kind: 'win'},
  {id: '5340', a: 21, b: 23, kind: 'foto', pan: 1},
  {id: 'G', a: 23, b: 29, kind: 'win'},
  {id: 'J2', a: 29, b: 31, kind: 'full'},
  {id: '5391', a: 31, b: 33, kind: 'foto', pan: -1},
  {id: '5403', a: 33, b: 37, kind: 'foto', pan: 0},
  {id: 'K2', a: 37, b: 39, kind: 'full', vol: 0.1},
  {id: 'L', a: 39, b: 45, kind: 'win'},
  {id: 'M', a: 45, b: 53, kind: 'full', vol: 0.12},
];
const VOICE = SH.filter(s => s.kind === 'win');

const Foto: React.FC<{id: string; dur: number; pan: number}> = ({id, dur, pan}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, dur], [1.06, 1.16], {easing: ease});
  const x = interpolate(f, [0, dur], [0, pan * 24]);
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: C.deep}}>
      <Img src={staticFile(`fotos/${id}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z}) translateX(${x}px)`}} />
    </AbsoluteFill>
  );
};

const Flash: React.FC<{at: number; color?: string}> = ({at, color = '#FFE9C7'}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [at - 2, at, at + 10], [0, 0.85, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{background: color, opacity: o, mixBlendMode: 'screen'}} />;
};

// véu escuro só embaixo: rosto livre
const Low: React.FC = () => <AbsoluteFill style={{background: 'linear-gradient(rgba(6,21,50,0) 48%, rgba(6,21,50,.72) 64%, rgba(6,21,50,.96))'}} />;

export const Retro: React.FC = () => {
  const f = useCurrentFrame();
  const duck = VOICE.some(s => f >= bf(s.a) - 6 && f < bf(s.b));
  const musicVol = (fr: number) => {
    const inVoice = VOICE.some(s => fr >= bf(s.a) - 6 && fr < bf(s.b));
    const base = inVoice ? 0.1 : 0.42;
    const fin = interpolate(fr, [RTOTAL - 60, RTOTAL], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const fi = interpolate(fr, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
    return base * fin * fi;
  };
  void duck;
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <Audio src={staticFile('trilha.m4a')} startFrom={Math.round(13.31 * 30)} volume={musicVol} />
      {SH.map(s => {
        const from = bf(s.a), dur = bf(s.b) - bf(s.a);
        return (
          <Sequence key={s.id} from={from} durationInFrames={dur}>
            {s.kind === 'full' && <Full id={s.id} dur={dur} vol={s.vol ?? 0} />}
            {s.kind === 'win' && <Win id={s.id} dur={dur} />}
            {s.kind === 'foto' && <Foto id={s.id} dur={dur} pan={s.pan ?? 0} />}
          </Sequence>
        );
      })}
      <Grade />

      {/* abertura */}
      <Sequence from={0} durationInFrames={bf(4)}><Dark a={0.5} /></Sequence>
      <Title text="RETROSPECTIVA" font="Mont" weight={600} size={24} spacing=".5em" color={C.areia} top={770} from={4} to={bf(4)} />
      <Title text="2026" size={220} top={812} from={14} to={bf(4)} />
      <Rule top={1072} from={24} to={bf(4)} />
      <Title text="Sarto Oficial" italic size={46} color={C.areia} top={1096} from={30} to={bf(4)} />

      {/* frases da montagem, sempre na parte de baixo */}
      <Sequence from={bf(4)} durationInFrames={bf(8) - bf(4)}><Low /></Sequence>
      <Title text="Um ano a bordo" italic size={78} top={1360} from={bf(4) + 2} to={bf(8)} color={C.creme} />

      <Sequence from={bf(14)} durationInFrames={bf(18) - bf(14)}><Low /></Sequence>
      <Title text="Cada dúvida no rádio." italic size={70} top={1380} from={bf(14) + 2} to={bf(18)} />

      <Sequence from={bf(21)} durationInFrames={bf(23) - bf(21)}><Low /></Sequence>
      <Title text="Cada aula." italic size={78} top={1380} from={bf(21) + 2} to={bf(23)} />

      <Sequence from={bf(29)} durationInFrames={bf(33) - bf(29)}><Low /></Sequence>
      <Title text={<>Cada aluno<br/>que embarcou.</>} italic size={72} top={1330} from={bf(29) + 2} to={bf(33)} />

      {/* gratidão */}
      <Sequence from={bf(33)} durationInFrames={bf(39) - bf(33)}><Low /></Sequence>
      <Title text="Obrigada." italic size={130} top={1290} from={bf(33) + 4} to={bf(37)} color={C.creme} />
      <Title text="por confiar e embarcar com a gente." size={44} top={1460} from={bf(34)} to={bf(37)} color={C.areia} />
      <Title text="Foi um ano incrível." italic size={70} top={1380} from={bf(37) + 2} to={bf(39)} />

      {/* virada: 2027 */}
      <Sequence from={bf(45)} durationInFrames={bf(53) - bf(45)}><AbsoluteFill style={{background: 'radial-gradient(ellipse 90% 30% at 50% 47%, rgba(6,21,50,.85), rgba(6,21,50,.55) 70%)'}} /></Sequence>
      <Flash at={bf(45)} />
      <Title text="E em 2027..." italic size={84} top={760} from={bf(45) + 2} to={bf(53)} color={C.areia} />
      <Title text="TEM MAIS." font="Mont" weight={800} size={128} spacing=".04em" top={880} from={bf(47)} to={bf(53)} color={C.laranja} />
      <Rule top={1050} from={bf(47) + 6} to={bf(53)} />
      <Title text="Mais aulas. Mais portos. Mais conquistas." italic size={46} top={1076} from={bf(49)} to={bf(53)} color={C.creme} />

      {/* assinatura */}
      <Sequence from={bf(53)}><AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 45%, ${C.navy}, ${C.deep} 70%)`}} /></Sequence>
      <Sequence from={bf(53)}><Logo /></Sequence>
      <Title text="FELIZ 2027" font="Mont" weight={700} size={40} spacing=".38em" top={1470} from={bf(55)} to={RTOTAL} color={C.creme} />
      <AbsoluteFill style={{background: '#000', opacity: interpolate(f, [RTOTAL - 18, RTOTAL], [0, 1], {extrapolateLeft: 'clamp'})}} />

      {/* som */}
      <Sfx at={2} s="sub_drop" v={0.7} />
      {[4, 6, 8, 14, 16, 18, 21, 23, 29, 31, 33, 37, 39].map(k => <Sfx key={k} at={bf(k) - 5} s="whoosh_cinematico_grave" v={0.22} />)}
      <Sfx at={bf(45) - 120} s="riser_tensao_4s" v={0.35} />
      <Sfx at={bf(45)} s="impacto_seco" v={0.6} />
      <Sfx at={bf(47)} s="sub_drop" v={0.6} />
      <Sfx at={bf(53) + 4} s="brilho_shimmer" v={0.5} />
    </AbsoluteFill>
  );
};
