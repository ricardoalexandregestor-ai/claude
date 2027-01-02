import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, interpolate, Loop, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import './fonts';
import {C} from './theme';
import W from './r3words.json';

// Retrospectiva Sarto 2026 · v3 "Diário de bordo" — trilha original 76 BPM, cortes na batida
const BEAT = 60 / 76;
const bf = (k: number) => Math.round(k * BEAT * 30);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const inout = Easing.bezier(0.65, 0, 0.35, 1);
const r = (f: number, a: number, b: number, v0: number, v1: number, e = ease) => interpolate(f, [a, b], [v0, v1], {...cl, easing: e});
const env = (f: number, a: number, b: number, d = 10) => interpolate(f, [a, a + d, b - d, b], [0, 1, 1, 0], cl);
const src = (p: string) => staticFile(`r3/${p}`);
const words = W as Record<string, [number, number, string][]>;

// ---------- peças de base
const Photo: React.FC<{id: string; d: number; pos?: string; z0?: number; z1?: number; x0?: number; x1?: number; dim?: number; dimTo?: number}> =
  ({id, d, pos = '50% 35%', z0 = 1.02, z1 = 1.12, x0 = 0, x1 = 0, dim = 0, dimTo}) => {
    const f = useCurrentFrame();
    const z = interpolate(f, [0, d], [z0, z1], {...cl, easing: inout});
    const x = interpolate(f, [0, d], [x0, x1], cl);
    return (
      <AbsoluteFill style={{overflow: 'hidden', background: C.deep}}>
        <Img src={src(`f/${id}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `translateX(${x}px) scale(${z})`}} />
        {(dim > 0 || dimTo) && <AbsoluteFill style={{background: `rgba(3,9,24,${dimTo === undefined ? dim : interpolate(f, [0, d], [dim, dimTo], cl)})`}} />}
      </AbsoluteFill>
    );
  };
const Clip: React.FC<{id: string; d: number; vol?: number; z0?: number; z1?: number; dim?: number}> = ({id, d, vol = 0, z0 = 1.03, z1 = 1.1, dim = 0}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, d], [z0, z1], {...cl, easing: inout});
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: C.deep}}>
      <OffthreadVideo src={src(`c/${id}.mp4`)} volume={vol} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
      {dim > 0 && <AbsoluteFill style={{background: `rgba(3,9,24,${dim})`}} />}
    </AbsoluteFill>
  );
};
const Veil: React.FC<{from?: number; k?: number}> = ({from = 52, k = 0.92}) => (
  <AbsoluteFill style={{background: `linear-gradient(rgba(3,9,24,0) ${from}%, rgba(3,9,24,${k * 0.7}) ${from + 16}%, rgba(3,9,24,${k}))`}} />
);
const Kicker: React.FC<{t: string; f0: number; y: number; center?: boolean; color?: string}> = ({t, f0, y, center = true, color = C.areia}) => {
  const f = useCurrentFrame();
  const o = r(f, f0, f0 + 14, 0, 1);
  const ls = r(f, f0, f0 + 30, 0.7, 0.42);
  return (
    <div style={{position: 'absolute', top: y, left: 0, right: 0, textAlign: center ? 'center' : 'left', paddingLeft: center ? 0 : 90,
      fontFamily: 'Mont', fontWeight: 600, fontSize: 26, letterSpacing: `${ls}em`, color, opacity: o, textShadow: '0 2px 14px rgba(0,0,0,.6)'}}>{t}</div>
  );
};
const Rule: React.FC<{f0: number; y: number; w?: number; color?: string}> = ({f0, y, w = 160, color = C.laranja}) => {
  const f = useCurrentFrame();
  const s = r(f, f0, f0 + 20, 0, 1);
  return <div style={{position: 'absolute', top: y, left: 540 - w / 2, width: w, height: 2, background: color, transform: `scaleX(${s})`}} />;
};
// título que entra desfocado, subindo, com o espaçamento fechando
const Line: React.FC<{t: string; f0: number; f1?: number; y: number; size?: number; italic?: boolean; font?: string; weight?: number; color?: string; ls?: number}> =
  ({t, f0, f1 = 99999, y, size = 84, italic = false, font = 'Lora', weight = 500, color = C.creme, ls = 0.02}) => {
    const f = useCurrentFrame();
    const o = Math.min(r(f, f0, f0 + 16, 0, 1), r(f, f1 - 10, f1, 1, 0));
    const b = r(f, f0, f0 + 18, 14, 0);
    const yy = r(f, f0, f0 + 24, 26, 0);
    const sp = r(f, f0, f0 + 36, ls + 0.12, ls);
    return (
      <div style={{position: 'absolute', top: y, left: 60, right: 60, textAlign: 'center', fontFamily: font, fontStyle: italic ? 'italic' : 'normal',
        fontWeight: weight, fontSize: size, lineHeight: 1.12, color, letterSpacing: `${sp}em`, opacity: o, filter: `blur(${b}px)`,
        transform: `translateY(${yy}px)`, textShadow: '0 4px 30px rgba(0,0,0,.55)'}}>{t}</div>
    );
  };
const Chapter: React.FC<{n: string; t: string; f0: number; y?: number}> = ({n, t, f0, y = 1380}) => {
  const f = useCurrentFrame();
  const out = r(f, f0 + 70, f0 + 84, 1, 0);
  return (
    <AbsoluteFill style={{opacity: out}}>
      <Kicker t={`CAPÍTULO ${n}`} f0={f0} y={y} />
      <Rule f0={f0 + 6} y={y + 52} w={120} />
      <Line t={t} f0={f0 + 8} y={y + 76} size={78} italic />
    </AbsoluteFill>
  );
};
const Label: React.FC<{t: string; y?: number}> = ({t, y = 262}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: 'absolute', top: y, left: 0, right: 0, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 22, opacity: r(f, 0, 14, 0, 1)}}>
      <div style={{width: 46, height: 1.5, background: C.areia, opacity: .7}} />
      <span style={{fontFamily: 'Mont', fontWeight: 600, fontSize: 23, letterSpacing: '.42em', color: C.areia}}>{t}</span>
      <div style={{width: 46, height: 1.5, background: C.areia, opacity: .7}} />
    </div>
  );
};
// legenda da fala: frase atual, palavra falada em laranja
const Caption: React.FC<{id: string; y?: number}> = ({id, y = 1452}) => {
  const f = useCurrentFrame(); const t = f / 30;
  const ws = words[id] || [];
  const groups: [number, number, string][][] = [];
  let g: [number, number, string][] = [];
  ws.forEach((w, i) => { g.push(w); if (g.length >= 4 || /[.,!?]$/.test(w[2]) || i === ws.length - 1) { groups.push(g); g = []; } });
  const cur = groups.find((gg, i) => t >= gg[0][0] - 0.08 && (i === groups.length - 1 || t < groups[i + 1][0][0] - 0.08));
  if (!cur) return null;
  return (
    <div style={{position: 'absolute', top: y, left: 70, right: 70, textAlign: 'center', fontFamily: 'Mont', fontWeight: 800, fontSize: 56,
      lineHeight: 1.15, letterSpacing: '.01em', textShadow: '0 3px 0 rgba(3,9,24,.6), 0 8px 26px rgba(0,0,0,.6)'}}>
      {cur.map((w, i) => {
        const on = t >= w[0] - 0.05;
        const now = t >= w[0] - 0.05 && t < w[1] + 0.05;
        return <span key={i} style={{color: now ? C.laranja : C.creme, opacity: on ? 1 : 0.38, marginRight: 14}}>{w[2]}</span>;
      })}
    </div>
  );
};
// janela de luxo para os Reels dela
const Win: React.FC<{id: string; d: number; label?: string; cut?: number; cap?: boolean; punch?: number[]}> = ({id, d, label, cut = 99, cap = true, punch = []}) => {
  const f = useCurrentFrame();
  const np = punch.filter(t => f / 30 >= t).length;
  const z = interpolate(f, [0, d], [1.0, 1.06], {...cl, easing: inout}) * (np % 2 === 1 ? 1.16 : 1);
  const s = r(f, 0, 14, 0.96, 1);
  const v = src(`c/${id}.mp4`);
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <AbsoluteFill style={{opacity: 0.5, filter: 'blur(40px) saturate(.85)', transform: 'scale(1.35)'}}>
        <OffthreadVideo src={v} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(rgba(3,9,24,.7), rgba(6,21,50,.35) 35%, rgba(3,9,24,.9) 75%)'}} />
      <div style={{position: 'absolute', top: 330, left: 60, width: 960, height: 1083, borderRadius: 26, overflow: 'hidden', transform: `scale(${s})`,
        boxShadow: '0 50px 120px rgba(0,0,0,.65), 0 0 0 1.5px rgba(235,225,191,.55)'}}>
        <OffthreadVideo src={v} volume={(fr: number) => interpolate(fr / 30, [cut - 0.06, cut], [1, 0], cl)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
      </div>
      {label && <Label t={label} />}
      {cap && <Caption id={id} />}
    </AbsoluteFill>
  );
};
// mosaico de bastidores das aulas, só com a trilha
const Mosaic: React.FC<{d: number}> = ({d}) => {
  const f = useCurrentFrame();
  const M = [['C2', 0, 0, 0.2], ['D', 1, 0, 0.6], ['F', 0, 1, 0.3], ['J2', 1, 1, 0.1]] as const;
  const z = interpolate(f, [0, d], [1, 1.05], cl);
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <AbsoluteFill style={{filter: 'blur(40px) brightness(.55)', transform: 'scale(1.3)'}}>
        <OffthreadVideo src={src('c/C2.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      {M.map(([id, cx, cy, off], i) => {
        const a = i * 4; const o = r(f, a, a + 10, 0, 1); const y = r(f, a, a + 16, 60, 0);
        return (
          <div key={id} style={{position: 'absolute', left: 60 + cx * 490, top: 290 + cy * 545, width: 470, height: 525, borderRadius: 22, overflow: 'hidden', opacity: o,
            transform: `translateY(${y}px) scale(${z})`, boxShadow: '0 30px 70px rgba(0,0,0,.55), 0 0 0 1.5px rgba(235,225,191,.5)'}}>
            <OffthreadVideo src={src(`c/${id}.mp4`)} muted startFrom={Math.round(off * 30)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
const Aula: React.FC<{d: number}> = ({d}) => {
  const f = useCurrentFrame();
  const s = r(f, 0, 18, 0.94, 1); const z = interpolate(f, [0, d], [1, 1.05], cl);
  const m = r(f, 6, 24, 70, 0); const dot = Math.floor(f / 15) % 2 === 0 ? 1 : 0.35;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 40%, ${C.navy}, ${C.deep} 75%)`}}>
      <AbsoluteFill style={{opacity: .22, filter: 'blur(40px)'}}><Img src={staticFile('fotos/aula_slide.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>
            <div style={{position: 'absolute', top: 560, left: 40, width: 1000, transform: `scale(${s})`}}>
        <div style={{borderRadius: 22, overflow: 'hidden', boxShadow: '0 40px 90px rgba(0,0,0,.6), 0 0 0 1.5px rgba(235,225,191,.45)'}}>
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
      <Line t="Aulas ao vivo, do jeito" f0={10} y={1340} size={58} />
      <Line t="que se fala a bordo." f0={16} y={1410} size={58} italic color={C.areia} />
    </AbsoluteFill>
  );
};
// galeria dos posts feitos no ano
const Posts: React.FC<{d: number}> = ({d}) => {
  const f = useCurrentFrame();
  const P = [['p23', -318, -8], ['p22', -106, -2.5], ['p24', 106, 2.5], ['p25', 318, 8]] as const;
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <AbsoluteFill style={{filter: 'blur(30px) brightness(.45)', transform: 'scale(1.2)'}}><Img src={src('f/p33.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(11,36,87,.35), rgba(3,9,24,.9) 80%)'}} />
      <Line t="Bastidores" f0={0} y={290} size={76} italic />
      <Rule f0={8} y={392} w={120} />
      {P.map(([id, x, rot], i) => {
        const a = i * bf(1) * 0.85;
        const y = r(f, a, a + 22, 900, 0); const o = r(f, a, a + 10, 0, 1);
        const drift = interpolate(f, [0, d], [0, -18], cl);
        return (
          <div key={id} style={{position: 'absolute', top: 560 + drift + Math.abs(x) * 0.12, left: 540 + x - 190, width: 380, height: 676, borderRadius: 18, overflow: 'hidden', opacity: o,
            transform: `translateY(${y}px) rotate(${rot}deg)`, boxShadow: '0 40px 80px rgba(0,0,0,.6), 0 0 0 1.5px rgba(235,225,191,.4)', zIndex: i === 1 || i === 2 ? 2 : 1}}>
            <Img src={src(`f/${id}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </div>
        );
      })}
      <Line t="Cada post, pensado para quem vive o mar." f0={bf(2)} y={1480} size={44} italic color={C.areia} />
    </AbsoluteFill>
  );
};
// conversa contínua dos alunos (sem nome nem foto)
const MSG = [
  {t: 'Aula foi maravilhosa!', at: 0.3},
  {t: 'Está muito bem estruturada! Faltava isso para nós, marítimos.', at: 1.5},
  {t: 'A aula não foi corrida e passou muita coisa.', at: 4.2},
  {t: 'Deu para entender legal, agora é treinar!', at: 6.3},
  {t: 'Até nas entrevistas de emprego… safa muito!', at: 8.6},
];
const Thread: React.FC<{d: number}> = ({d}) => {
  const f = useCurrentFrame();
  const BG = ['p06', 'p46', 'p38'];
  const shown = MSG.filter(m => f >= bf(m.at));
  // rolagem: mantém as últimas 3 mensagens visíveis
  const scrollTo = Math.max(0, shown.length - 3);
  const lastAt = shown.length ? bf(shown[shown.length - 1].at) : 0;
  const prevScroll = Math.max(0, shown.length - 1 - 3);
  const sc = interpolate(f, [lastAt, lastAt + 14], [prevScroll, scrollTo], {...cl, easing: ease});
  return (
    <AbsoluteFill style={{background: C.deep}}>
      {BG.map((b, i) => {
        const a = i * bf(4); const o = i === 0 ? 1 : r(f, a - 8, a + 8, 0, 1, inout);
        return <AbsoluteFill key={b} style={{opacity: o, filter: 'blur(16px) brightness(.8)', transform: 'scale(1.12)'}}><Photo id={b} d={d} z0={1.05} z1={1.12} /></AbsoluteFill>;
      })}
      <AbsoluteFill style={{background: 'linear-gradient(rgba(3,9,24,.82), rgba(3,9,24,.55) 40%, rgba(3,9,24,.88))'}} />
      <Line t="A voz dos alunos" f0={0} y={290} size={76} italic />
      <Rule f0={8} y={392} w={120} />
      <div style={{position: 'absolute', top: 520, left: 0, right: 0, height: 1000, overflow: 'hidden'}}>
        <div style={{position: 'absolute', top: 0, left: 70, right: 70, transform: `translateY(${-sc * 300}px)`}}>
          {MSG.map((m, i) => {
            const a = bf(m.at); const o = r(f, a, a + 8, 0, 1); const y = r(f, a, a + 16, 40, 0); const s = r(f, a, a + 12, 0.92, 1);
            const right = i % 2 === 1;
            return (
              <div key={i} style={{height: 300, display: 'flex', alignItems: 'center', justifyContent: right ? 'flex-end' : 'flex-start'}}>
                <div style={{maxWidth: 840, opacity: o, transform: `translateY(${y}px) scale(${s})`, transformOrigin: right ? 'right center' : 'left center',
                  background: 'linear-gradient(135deg, rgba(251,247,236,.97), rgba(235,225,191,.93))', color: C.deep,
                  borderRadius: right ? '34px 8px 34px 34px' : '8px 34px 34px 34px', padding: '30px 42px', fontFamily: 'Lora', fontSize: 54, lineHeight: 1.22,
                  boxShadow: '0 24px 60px rgba(0,0,0,.5)', borderLeft: right ? 'none' : `7px solid ${C.laranja}`, borderRight: right ? `7px solid ${C.laranja}` : 'none'}}>
                  “{m.t}”
                </div>
              </div>
            );
          })}
        </div>
      </div>
      <div style={{position: 'absolute', top: 1540, left: 0, right: 0, textAlign: 'center', fontFamily: 'Mont', fontWeight: 600, fontSize: 22, letterSpacing: '.38em',
        color: C.areia, opacity: r(f, bf(1), bf(1) + 16, 0, .85)}}>MENSAGENS REAIS DE ALUNOS</div>
    </AbsoluteFill>
  );
};
const EndCard: React.FC<{d: number}> = ({d}) => {
  const f = useCurrentFrame();
  const lo = r(f, 2, 16, 0, 1);
  const ls = interpolate(f, [2, 14, 22, 30], [0.72, 1.05, 0.99, 1], {...cl, easing: ease});
  const pulse = 0.5 + 0.5 * Math.sin(f / 9);
  const sweep = interpolate(f, [18, 54], [-60, 160], cl);
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 38%, ${C.azul} 0%, ${C.navy} 34%, ${C.deep} 66%, #02060f 100%)`}}>
      <AbsoluteFill style={{mixBlendMode: 'screen', opacity: 0.5}}><Loop durationInFrames={180}><OffthreadVideo src={staticFile('fx/ouro.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Loop></AbsoluteFill>
      <Fireworks />
      <div style={{position: 'absolute', top: 300, left: 540 - 380, width: 760, opacity: lo, transform: `scale(${ls})`,
        filter: `drop-shadow(0 0 ${30 + 30 * pulse}px rgba(236,102,8,${0.35 + 0.2 * pulse})) drop-shadow(0 20px 40px rgba(0,0,0,.5))`}}>
        <Img src={staticFile('img/logo_v_areia.png')} style={{width: 760, display: 'block'}} />
        <div style={{position: 'absolute', inset: 0, background: `linear-gradient(100deg, transparent ${sweep - 8}%, rgba(255,255,255,.55) ${sweep}%, transparent ${sweep + 8}%)`,
          WebkitMaskImage: `url(${staticFile('img/logo_v_areia.png')})`, WebkitMaskSize: '100% 100%', mixBlendMode: 'screen'}} />
      </div>
      <Rule f0={30} y={1200} w={240} color={C.areia} />
      <Line t="FELIZ 2027" f0={30} y={1236} size={92} font="Lora" weight={600} ls={0.14} />
      <div style={{position: 'absolute', top: 1390, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: r(f, 46, 60, 0, 1), transform: `translateY(${r(f, 46, 66, 20, 0)}px)`}}>
        <div style={{background: C.laranja, color: '#fff', fontFamily: 'Mont', fontWeight: 800, fontSize: 32, letterSpacing: '.2em', padding: '22px 40px 22px 48px', borderRadius: 60,
          boxShadow: '0 16px 40px rgba(236,102,8,.4)'}}>NOVAS TURMAS EM BREVE</div>
      </div>
      <AbsoluteFill style={{background: '#000', opacity: r(f, d - 20, d, 0, 1, inout)}} />
    </AbsoluteFill>
  );
};
// ---------- camadas globais
const Leak: React.FC<{n: number; d?: number; k?: number}> = ({n, d = 44, k = 0.6}) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: interpolate(f, [0, 8, d - 16, d], [0, k, k * 0.6, 0], cl)}}>
      <OffthreadVideo src={staticFile(`fx/leak${n}.mp4`)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
    </AbsoluteFill>
  );
};
const Flash: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.creme, opacity: interpolate(f, [0, 2, 9], [0.85, 0.5, 0], cl), mixBlendMode: 'screen'}} />;
};
const Bars: React.FC<{lb: (f: number) => number}> = ({lb}) => {
  const f = useCurrentFrame(); const h = lb(f) * 250;
  return (<>
    <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: h, background: '#000'}} />
    <div style={{position: 'absolute', bottom: 0, left: 0, right: 0, height: h, background: '#000'}} />
  </>);
};

// "TEM MAIS." batendo no impacto: entra grande e assenta, sem desfoque
const Punch: React.FC<{t: string; y: number}> = ({t, y}) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, 5, 10], [1.35, 0.97, 1], cl);
  const o = interpolate(f, [0, 2], [0, 1], cl);
  const glow = interpolate(f, [0, 20], [1, 0.35], cl);
  return (
    <div style={{position: 'absolute', top: y, left: 0, right: 0, textAlign: 'center', fontFamily: 'Mont', fontWeight: 800, fontSize: 160, letterSpacing: '.04em',
      color: C.laranja, opacity: o, transform: `scale(${s})`, textShadow: `0 0 ${60 * glow}px rgba(236,102,8,${0.8 * glow}), 0 6px 30px rgba(0,0,0,.6)`}}>{t}</div>
  );
};
// os Reels mais vistos dela, como cartões de post
const ReelCards: React.FC<{d: number}> = ({d}) => {
  const f = useCurrentFrame();
  const K = [['K1', 0, -1], ['K2', 1, 1], ['K3', 2, -1], ['K4', 3, 1]] as const;
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <AbsoluteFill style={{filter: 'blur(36px) brightness(.4)', transform: 'scale(1.3)'}}>
        <OffthreadVideo src={src(f < bf(2) ? 'c/K1.mp4' : 'c/K3.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      {K.map(([id, k, side]) => {
        const a = bf(k); const pair = k < 2 ? 0 : 1; const vis = pair === 0 ? f < bf(2) + 4 : f >= bf(2) - 2;
        if (!vis) return null;
        const x = r(f, a - 2, a + 12, side * 700, 0); const o = r(f, a - 2, a + 6, 0, 1);
        const out = pair === 0 ? r(f, bf(2) - 4, bf(2) + 4, 1, 0) : 1;
        return (
          <div key={id} style={{position: 'absolute', top: 300, left: side < 0 ? 40 : 550, width: 490, height: 871, borderRadius: 30, overflow: 'hidden',
            opacity: o * out, transform: `translateX(${x}px) rotate(${side * 2}deg)`, boxShadow: '0 40px 90px rgba(0,0,0,.6), 0 0 0 1.5px rgba(235,225,191,.5)'}}>
            <Sequence from={a - 2} layout="none"><OffthreadVideo src={src(`c/${id}.mp4`)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Sequence>
          </div>
        );
      })}
      <Line t="Novas turmas" f0={4} f1={bf(2) + 2} y={1300} size={86} italic />
      <Line t="vêm aí." f0={bf(2) + 4} y={1300} size={86} italic color={C.areia} />
    </AbsoluteFill>
  );
};
// fogos de ano novo desenhados quadro a quadro
const BURSTS = [
  {t: 28, x: 300, y: 380, c: '#F2C46D'}, {t: 40, x: 800, y: 300, c: '#EC6608'}, {t: 52, x: 540, y: 220, c: '#FBF7EC'},
  {t: 66, x: 180, y: 640, c: '#EC6608'}, {t: 78, x: 900, y: 600, c: '#F2C46D'}, {t: 92, x: 420, y: 300, c: '#EBE1BF'},
  {t: 106, x: 720, y: 420, c: '#EC6608'}, {t: 122, x: 260, y: 260, c: '#F2C46D'}, {t: 136, x: 860, y: 280, c: '#FBF7EC'},
  {t: 150, x: 540, y: 360, c: '#F2C46D'},
];
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const Fireworks: React.FC = () => {
  const f = useCurrentFrame();
  const els: React.ReactNode[] = [];
  BURSTS.forEach((b, bi) => {
    const lt = f - b.t;
    // rastro de subida
    if (lt > -18 && lt < 0) {
      const p = (lt + 18) / 18; const yy = 1700 - (1700 - b.y) * (1 - Math.pow(1 - p, 2));
      els.push(<circle key={`r${bi}`} cx={b.x} cy={yy} r={4} fill={b.c} opacity={0.9} />);
      els.push(<circle key={`rg${bi}`} cx={b.x} cy={yy + 18} r={2.5} fill={b.c} opacity={0.4} />);
    }
    if (lt < 0 || lt > 70) return;
    const N = 84;
    if (lt < 6) els.push(<circle key={`c${bi}`} cx={b.x} cy={b.y} r={30 + lt * 14} fill={b.c} opacity={(1 - lt / 6) * 0.35} />);
    for (let i = 0; i < N; i++) {
      const ang = (i / N) * Math.PI * 2 + rnd(bi * 99 + i) * 0.2; const sp = 9 + rnd(bi * 7 + i) * 5;
      for (let k = 0; k < 4; k++) {
        const tt = Math.max(0, lt - k * 1.6);
        const dist = sp * 30 * (1 - Math.exp(-tt / 12));
        const x = b.x + Math.cos(ang) * dist; const y = b.y + Math.sin(ang) * dist + 0.045 * tt * tt;
        const life = 1 - lt / 70; const tw = 0.6 + 0.4 * Math.sin(lt * 0.9 + i);
        els.push(<circle key={`${bi}-${i}-${k}`} cx={x} cy={y} r={(5.2 - k * 1.0) * (0.6 + life * 0.6)} fill={k === 0 ? '#fff' : b.c} opacity={Math.max(0, life * tw * (1 - k * 0.22))} />);
      }
    }
  });
  return <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, mixBlendMode: 'screen', filter: 'drop-shadow(0 0 6px rgba(242,196,109,.9))'}}>{els}</svg>;
};
type Sh = {a: number; b: number; el: (d: number) => React.ReactNode};
const SH: Sh[] = [
  // PRÓLOGO
  {a: 0, b: 4, el: d => <><Photo id="p16" d={d} pos="50% 60%" z0={1.0} z1={1.1} /><Veil from={30} k={.6} />
    <Kicker t="SARTO OFICIAL" f0={14} y={760} /><Line t="2026" f0={22} y={800} size={230} weight={500} ls={0.06} /><Rule f0={40} y={1080} w={200} color={C.areia} /></>},
  {a: 4, b: 8, el: d => <><Clip id="A2" d={d} vol={0.15} /><Veil from={40} k={.75} />
    <Kicker t="UM ANO A BORDO" f0={6} y={1150} /><Line t="uma retrospectiva" f0={14} y={1196} size={62} italic color={C.areia} /></>},
  // I · A BORDO
  {a: 8, b: 10, el: d => <><Photo id="p17" d={d} pos="50% 30%" z0={1.1} z1={1.02} /><Veil /></>},
  {a: 10, b: 14, el: d => <><Clip id="R1" d={d} vol={0} z0={1.08} z1={1.0} /><Veil from={60} k={.5} /></>},
  {a: 14, b: 16, el: d => <Photo id="p15" d={d} pos="50% 30%" x0={-20} x1={20} />},
  {a: 16, b: 18, el: d => <><Photo id="p20" d={d} pos="40% 40%" /><Veil /><Line t="Antes da sala de aula," f0={4} y={1420} size={64} /></>},
  {a: 18, b: 20, el: d => <><Photo id="p19" d={d} pos="50% 30%" z0={1.12} z1={1.04} /><Veil /><Line t="Antes da sala de aula," f0={-60} y={1420} size={64} /><Line t="12 anos no mar." f0={2} y={1500} size={72} italic color={C.areia} /></>},
  {a: 20, b: 22, el: d => <><Photo id="p21" d={d} pos="50% 30%" /><Veil /><Line t="Hoje, ela ensina o inglês" f0={4} y={1420} size={60} /></>},
  {a: 22, b: 24, el: d => <><Photo id="p14" d={d} pos="50% 25%" z0={1.1} z1={1.02} /><Veil /><Line t="Hoje, ela ensina o inglês" f0={-60} y={1420} size={60} /><Line t="que se fala a bordo." f0={2} y={1496} size={66} italic color={C.areia} /></>},
  // II · EM AULA
  {a: 24, b: 28, el: d => <Win id="D" d={d} cut={3.12} />},
  {a: 28, b: 33.5, el: d => <Win id="B" d={d} cut={4.32} punch={[1.767, 2.267]} />},
  {a: 33.5, b: 36.25, el: d => <Win id="E" d={d} cut={2.2} />},
  {a: 36.25, b: 40, el: d => <Aula d={d} />},
  {a: 40, b: 44, el: d => <Win id="F" d={d} />},
  // III · BASTIDORES
  {a: 44, b: 48, el: d => <Posts d={d} />},
  {a: 48, b: 50, el: d => <><Clip id="C2" d={d} z0={1.12} z1={1.02} /><Veil /><Line t="Cada aula," f0={4} y={1430} size={70} /></>},
  {a: 50, b: 52, el: d => <><Clip id="J2" d={d} /><Veil /><Line t="Cada aula," f0={-60} y={1430} size={70} /><Line t="feita com carinho." f0={2} y={1510} size={70} italic color={C.areia} /></>},
  // IV · ALUNOS
  {a: 52, b: 64, el: d => <Thread d={d} />},
  // GRATIDÃO
  {a: 64, b: 68, el: d => <><Photo id="p02" d={d} pos="50% 22%" z0={1.04} z1={1.14} /><Veil from={46} />
    <AbsoluteFill style={{mixBlendMode: 'screen', opacity: .45}}><OffthreadVideo src={staticFile('fx/bokeh.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></AbsoluteFill>
    <Line t="Obrigada, 2026." f0={8} y={1340} size={116} italic /><Kicker t="POR EMBARCAR COM A GENTE" f0={30} y={1520} /></>},
  {a: 68, b: 72, el: d => <><Photo id="p34" d={d} pos="50% 18%" z0={1.0} z1={1.1} dim={0} dimTo={1} /><Veil from={46} />
    <Line t="2026 foi só o começo." f0={6} f1={bf(2.4)} y={1400} size={70} italic />
    <Line t="2027 já começou," f0={bf(2.6)} y={720} size={96} italic /></>},
  {a: 72, b: 76, el: d => <><Clip id="M" d={d} vol={0.1} dim={.45} /><Veil from={20} k={.7} />
    <Line t="2027 já começou," f0={-60} y={720} size={96} italic /><Punch t="COM TUDO." y={860} /></>},
  {a: 76, b: 80, el: d => <ReelCards d={d} />},
  {a: 80, b: 84, el: d => <><Mosaic d={d} />
    <Line t="Aguarde:" f0={6} y={1450} size={74} /><Line t="um ano de realizações." f0={18} y={1536} size={70} italic color={C.areia} /></>},
];
export const R3END = bf(88) + 120;
export const R3TOTAL = R3END;
const VOICE: [number, number][] = [[24, 36.25], [40, 44]];
const LEAKS: [number, number][] = [[4, 1], [8, 2], [24, 3], [44, 4], [52, 2], [64, 1], [72.2, 3]];
const FLASH = [8, 24, 44, 52, 72, 76, 80];

export const Retro3: React.FC = () => {
  const f = useCurrentFrame();
  const duck = VOICE.reduce((v, [a, b]) => Math.min(v, interpolate(f, [bf(a) - 6, bf(a) + 4, bf(b) - 4, bf(b) + 6], [1, 0.3, 0.3, 1], cl)), 1);
  const lb = (fr: number) => Math.max(
    interpolate(fr, [0, 1, bf(7.5), bf(8)], [1, 1, 1, 0], cl),
    interpolate(fr, [bf(68), bf(71.8), bf(72), bf(75.6), bf(76)], [0, 1, 1, 1, 0], {...cl, easing: inout}));
  const fadeIn = interpolate(f, [0, 18], [1, 0], cl);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {SH.map((s, i) => (
        <Sequence key={i} from={bf(s.a)} durationInFrames={(i === SH.length - 1 ? bf(s.b) : bf(s.b)) - bf(s.a)}>{s.el(bf(s.b) - bf(s.a))}</Sequence>
      ))}
      <Sequence from={bf(84)} durationInFrames={R3END - bf(84)}><EndCard d={R3END - bf(84)} /></Sequence>
      {LEAKS.map(([b, n], i) => <Sequence key={'l' + i} from={bf(b) - 6} durationInFrames={50}><Leak n={n} /></Sequence>)}
      {FLASH.map((b, i) => <Sequence key={'f' + i} from={bf(b)} durationInFrames={10}><Flash /></Sequence>)}
      {/* grão de filme e vinheta */}
      <AbsoluteFill style={{mixBlendMode: 'overlay', opacity: 0.32}}><Loop durationInFrames={60}><OffthreadVideo src={staticFile('fx/grao.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Loop></AbsoluteFill>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 80% 65% at 50% 46%, rgba(0,0,0,0) 58%, rgba(0,0,0,.5) 100%)'}} />
      <Bars lb={lb} />
      <AbsoluteFill style={{background: '#000', opacity: fadeIn}} />
      {/* som */}
      <Audio src={src('score.wav')} volume={() => 0.95 * duck} />
      <Sequence from={bf(4) - 8}><Audio src={staticFile('sfx/whoosh_cinematico_grave.wav')} volume={0.35} /></Sequence>
      <Sequence from={bf(24) - 8}><Audio src={staticFile('sfx/whoosh_cinematico_grave.wav')} volume={0.3} /></Sequence>
      <Sequence from={bf(44) - 6}><Audio src={staticFile('sfx/whoosh-air-swish-compact-01.wav')} volume={0.3} /></Sequence>
      {[0, 1, 2, 3].map(i => <Sequence key={'pw' + i} from={bf(44) + Math.round(i * bf(1) * 0.85)}><Audio src={staticFile('sfx/whoosh-short-low-01.wav')} volume={0.18} /></Sequence>)}
      {MSG.map((m, i) => <Sequence key={'m' + i} from={bf(52) + bf(m.at)}><Audio src={staticFile('sfx/ding-text-message-chime-01.wav')} volume={0.16} /></Sequence>)}
      <Sequence from={bf(72)}><Audio src={staticFile('sfx/impacto_seco.wav')} volume={0.6} /></Sequence>
      {[76, 77, 78, 79].map(b => <Sequence key={'s' + b} from={bf(b) - 4}><Audio src={staticFile('sfx/whoosh-air-swish-compact-01.wav')} volume={0.16} /></Sequence>)}
      {BURSTS.map((b, i) => <Sequence key={'fw' + i} from={bf(84) + b.t - 18}><Audio src={src('fogo.wav')} volume={0.22 + (i % 3) * 0.05} /></Sequence>)}
      <Sequence from={bf(84) + 20}><Audio src={staticFile('sfx/brilho_shimmer.wav')} volume={0.35} /></Sequence>
    </AbsoluteFill>
  );
};

// capa do Reels (1080×1920, título fora do rosto, dentro da área 4:5)
export const Capa3: React.FC = () => (
  <AbsoluteFill style={{background: C.deep}}>
    <Img src={src('f/p34.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 20%', transform: 'scale(1.06)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(rgba(3,9,24,0) 42%, rgba(3,9,24,.75) 60%, rgba(3,9,24,.96) 82%)'}} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse 80% 65% at 50% 46%, rgba(0,0,0,0) 58%, rgba(0,0,0,.5) 100%)'}} />
    <div style={{position: 'absolute', top: 1120, left: 0, right: 0, textAlign: 'center', fontFamily: 'Mont', fontWeight: 600, fontSize: 28, letterSpacing: '.45em', color: C.areia}}>SARTO OFICIAL</div>
    <div style={{position: 'absolute', top: 1162, left: 0, right: 0, textAlign: 'center', fontFamily: 'Lora', fontStyle: 'italic', fontSize: 96, color: C.creme}}>Retrospectiva</div>
    <div style={{position: 'absolute', top: 1268, left: 0, right: 0, textAlign: 'center', fontFamily: 'Lora', fontWeight: 600, fontSize: 210, letterSpacing: '.06em', color: C.creme, lineHeight: 1}}>2026</div>
    <div style={{position: 'absolute', top: 1500, left: 540 - 110, width: 220, height: 3, background: C.laranja}} />
    <div style={{position: 'absolute', top: 1530, left: 0, right: 0, textAlign: 'center', fontFamily: 'Mont', fontWeight: 700, fontSize: 26, letterSpacing: '.35em', color: C.laranja}}>E EM 2027, TEM MAIS</div>
  </AbsoluteFill>
);
