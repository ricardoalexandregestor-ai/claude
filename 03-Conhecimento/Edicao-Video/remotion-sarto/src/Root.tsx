import React from 'react';
import {Composition} from 'remotion';
import {FimDeAno, TOTAL} from './FimDeAno';
import {Retro, RTOTAL} from './Retro';
import {Retro2, R2TOTAL} from './Retro2';
export const Root: React.FC = () => (<>
  <Composition id="FimDeAno" component={FimDeAno} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
  <Composition id="Retro" component={Retro} durationInFrames={RTOTAL} fps={30} width={1080} height={1920} />
  <Composition id="Retro2" component={Retro2} durationInFrames={R2TOTAL} fps={30} width={1080} height={1920} />
</>);
