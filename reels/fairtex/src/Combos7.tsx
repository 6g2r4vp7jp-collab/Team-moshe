// Generated from tools/combos_v7.json: only 4+ strike sequences (gap<=0.6s, >=2.6 strikes/s, strong impacts),
// cut 0.3s before the first strike and 0.25s after the last - no waiting. Real speed.
import { Video } from "@remotion/media";
import { AbsoluteFill, Series, staticFile } from "remotion";

export const COMBOS7_TOTAL = 701;

export const Combos7: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Series>
      <Series.Sequence name="00 8 punches no pause (opener)" durationInFrames={63}>
        <Video name="2562 @138.29s" src={staticFile("combos7/c00.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="01 4 strikes @6.98/s" durationInFrames={30}>
        <Video name="2559 @126.58s" src={staticFile("combos7/c01.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="02 4 strikes @6.38/s" durationInFrames={31}>
        <Video name="2562 @164.88s" src={staticFile("combos7/c02.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="03 5 strikes @4.32/s" durationInFrames={44}>
        <Video name="2558 @108.69s" src={staticFile("combos7/c03.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="04 4 strikes @6.38/s" durationInFrames={31}>
        <Video name="2562 @26.9s" src={staticFile("combos7/c04.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="05 4 strikes @5.94/s" durationInFrames={32}>
        <Video name="2559 @186.32s" src={staticFile("combos7/c05.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="06 5 strikes @6.35/s" durationInFrames={36}>
        <Video name="2561 @60.27s" src={staticFile("combos7/c06.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="07 4 strikes @6.82/s" durationInFrames={30}>
        <Video name="2558 @151.52s" src={staticFile("combos7/c07.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="08 5 strikes @3.57/s" durationInFrames={50}>
        <Video name="2561 @50.44s" src={staticFile("combos7/c08.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="09 4 strikes @5.26/s" durationInFrames={34}>
        <Video name="2558 @115.67s" src={staticFile("combos7/c09.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="10 5 strikes @3.52/s" durationInFrames={51}>
        <Video name="2559 @115.24s" src={staticFile("combos7/c10.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="11 5 strikes @5.06/s" durationInFrames={41}>
        <Video name="2562 @30.98s" src={staticFile("combos7/c11.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="12 4 strikes @3.68/s" durationInFrames={41}>
        <Video name="2558 @89.02s" src={staticFile("combos7/c12.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="13 4 strikes @3.59/s" durationInFrames={42}>
        <Video name="2559 @188.93s" src={staticFile("combos7/c13.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="14 4 strikes @2.82/s" durationInFrames={49}>
        <Video name="2562 @61.33s" src={staticFile("combos7/c14.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="15 4 strikes @2.87/s" durationInFrames={48}>
        <Video name="2558 @35.97s" src={staticFile("combos7/c15.mp4")} objectFit="cover" />
      </Series.Sequence>
      <Series.Sequence name="16 knee + punch flurry (finale)" durationInFrames={48}>
        <Video name="2559 @191.13s" src={staticFile("combos7/c16.mp4")} objectFit="cover" />
      </Series.Sequence>
    </Series>
  </AbsoluteFill>
);
