import React from 'react';
import {Composition} from 'remotion';
import {FimDeAno, TOTAL} from './FimDeAno';
export const Root: React.FC = () => (
  <Composition id="FimDeAno" component={FimDeAno} durationInFrames={TOTAL} fps={30} width={1080} height={1920} />
);
